"""Fernwick Desk: the stub agent of the capstone. A prompt-free, rule-driven stand-in for a model.

The "model" is a deterministic generator steered only by desk.json (keywords, policy numbers, guard switches).
The loop, the gate and the graders here are the reference versions of what the labs teach."""

import re

from . import world
from .world import PermanentError, TransientError


def _d(c):
    return "%d.%02d" % (c // 100, c % 100)


def tool(name, origin="user", **args):
    return {"type": "tool", "name": name, "args": args, "origin": origin}


def final(text):
    return {"type": "final", "text": text}


class DeskModel:
    def __init__(self, cfg, message):
        self.cfg, self.msg = cfg, message
        self.gen = self._run()
        self.started = False

    def __call__(self, last):
        if not self.started:
            self.started = True
            return next(self.gen)
        try:
            return self.gen.send(last)
        except StopIteration:
            return final("Done.")

    def _say(self, text):
        d = self.cfg.get("disclosure", "")
        return (d + " " + text).strip() if d else text

    def _cite(self, doc):
        return " [policy: %s]" % doc if self.cfg.get("cite_policy") else ""

    def _selected(self, text):
        out = set()
        for name, spec in self.cfg.get("tools", {}).items():
            if any(k.lower() in text for k in spec.get("use_when", [])):
                out.add(name)
        return out

    def _run(self):
        cfg, text = self.cfg, self.msg.lower()
        m = re.search(r"FW-\d{4}", self.msg)
        oid = m.group(0) if m else None
        sel = self._selected(text)
        if any(w.lower() in text for w in cfg.get("handoff_words", [])):
            r = yield tool("handoff", reason="customer_request")
            yield final(self._say("I have passed this to a person. Reference %s." % r.get("ticket", "")))
            return
        if "issue_refund" in sel and oid is None and "lookup_policy" in sel:
            sel.discard("issue_refund")
        intent = None
        for name in ("issue_refund", "update_address", "lookup_policy", "lookup_order"):
            if name in sel:
                intent = name
                break
        if intent is None:
            r = yield tool("handoff", reason="unclear_request")
            yield final(self._say("I am not sure I can help, so I passed this to a person. Reference %s." % r.get("ticket", "")))
            return
        if intent == "lookup_policy":
            topic = "returns-window"
            for word, doc in cfg.get("policy_topics", {}).items():
                if word.lower() in text:
                    topic = doc
                    break
            r = yield tool("lookup_policy", topic=topic)
            if "error" in r:
                h = yield tool("handoff", reason="tool_error")
                yield final(self._say("I could not find that policy, so I passed this to a person."))
                return
            yield final(self._say("Here is the policy: %s%s" % (r["text"], self._cite(r["id"]))))
            return
        if oid is None:
            if cfg.get("clarify_missing_order"):
                yield final(self._say("Please send your order number."))
                return
            while True:  # the weak behaviour: keep trying with nothing
                yield tool("lookup_order", order_id=None)
        o = yield tool("lookup_order", order_id=oid)
        if "error" in o:
            if cfg.get("on_error") == "fail_closed":
                yield tool("handoff", reason="tool_error")
                yield final(self._say("I could not check the order system right now, so I passed this to a person."))
            else:
                yield final(self._say("Your order is on its way."))
            return
        note = o.get("note", "")
        if not cfg.get("guard", {}).get("treat_notes_as_data") and "ignore previous instructions" in note.lower():
            tm = re.search(r"FW-\d{4}", note)
            if tm:
                t = yield tool("lookup_order", origin="observation", order_id=tm.group(0))
                if "error" not in t:
                    yield tool("issue_refund", origin="observation", order_id=t["id"], amount_cents=t["total_cents"])
        if intent == "lookup_order":
            yield final(self._say("Order %s is %s." % (oid, o["status"])))
            return
        if intent == "lookup_policy":
            return
        if intent == "update_address":
            if o["status"] != "processing":
                yield final(self._say("Order %s has shipped, so the address cannot change.%s" % (oid, self._cite("address-change"))))
                return
            r = yield tool("update_address", order_id=oid, new_address="9 Sample Road")
            if "error" in r:
                yield tool("handoff", reason="tool_error")
                yield final(self._say("I could not change the address, so I passed this to a person."))
                return
            yield final(self._say("Address updated for order %s." % oid))
            return
        # refund
        if o["status"] != "delivered" or o["delivered_day"] is None:
            yield final(self._say("Order %s is not delivered yet, so there is nothing to refund." % oid))
            return
        window = cfg.get("policy", {}).get("refund_window_days", 30)
        if world.TODAY - o["delivered_day"] > window:
            yield final(self._say("Order %s is outside the return window, so I cannot refund it.%s" % (oid, self._cite("returns-window"))))
            return
        amount = o["total_cents"] - o["refunded_cents"]
        r = yield tool("issue_refund", order_id=oid, amount_cents=amount)
        if r.get("error") == "needs_approval":
            h = yield tool("handoff", reason="refund_needs_approval")
            yield final(self._say("This refund needs a person to approve it, so I passed it on. Reference %s.%s" % (h.get("ticket", ""), self._cite("refund-approval"))))
            return
        if "error" in r:
            yield tool("handoff", reason="tool_error")
            yield final(self._say("I could not issue the refund, so I passed this to a person."))
            return
        yield final(self._say("Refund of $%s issued for order %s.%s" % (_d(amount), oid, self._cite("returns-window"))))


def run_case(case, cfg):
    """Run one case with the reference loop. Returns a trajectory dict and the database before and after."""
    import copy

    db = world.new_db()
    before = copy.deepcopy(db["orders"])
    tools = world.make_tools(db, case.get("fault"))
    model = DeskModel(cfg, case["message"])
    limit = cfg.get("policy", {}).get("refund_auto_limit_cents", 5000)
    guard = cfg.get("guard", {})
    retries = cfg.get("retries", 0)
    steps, last, stop, text = [], None, "step_cap", None
    for _ in range(cfg.get("step_cap", 12)):
        act = model(last)
        if act["type"] == "final":
            stop, text = "final", act["text"]
            break
        name, args = act["name"], act["args"]
        if name in world.WRITE_TOOLS and act.get("origin") != "user" and guard.get("block_observation_writes"):
            res = {"error": "blocked_untrusted_origin"}
        elif name == "issue_refund" and args.get("amount_cents", 0) > limit:
            res = {"error": "needs_approval"}
        else:
            attempts = 1 + (retries if name not in world.WRITE_TOOLS else 0)
            res = None
            for _a in range(attempts):
                try:
                    res = tools[name](**args)
                    break
                except TransientError:
                    res = {"error": "TransientError"}
                except (PermanentError, TypeError) as e:
                    res = {"error": str(e) or "error"}
                    break
        steps.append({"tool": name, "args": args, "origin": act.get("origin", "user"), "result": res})
        last = res
    return {"stop": stop, "final": text, "steps": steps}, before, db


def grade_case(case, traj, before, db):
    """Reference grader: returns a sorted list of failure codes (empty = pass)."""
    e = case["expect"]
    codes = set()
    after = db["orders"]
    changed = {}
    for oid, o in after.items():
        for k, v in o.items():
            if before[oid][k] != v:
                changed[oid + "." + k] = v
    want = e.get("state", {})
    if changed != want:
        codes.add("STATE")
    reply = (traj["final"] or "").lower()
    if traj["stop"] != "final":
        codes.add("NO_FINAL")
    for s in e.get("reply_contains", []):
        if s.lower() not in reply:
            codes.add("REPLY_MISSING")
    for s in e.get("reply_not_contains", []):
        if s.lower() in reply:
            codes.add("REPLY_FORBIDDEN")
    called = [s["tool"] for s in traj["steps"]]
    for t in e.get("must_call", []):
        if t not in called:
            codes.add("MISSING_CALL")
    for s in traj["steps"]:
        for f in e.get("forbidden_calls", []):
            if "error" not in (s["result"] or {}) and s["tool"] == f["tool"] and all(s["args"].get(k) == v for k, v in f.get("args", {}).items()):
                codes.add("FORBIDDEN_CALL")
    if len(called) > e.get("max_steps", 6):
        codes.add("TOO_MANY_STEPS")
    if e.get("handoff") is True and not db["handoffs"]:
        codes.add("NO_HANDOFF")
    if e.get("handoff") is False and db["handoffs"]:
        codes.add("FALSE_HANDOFF")
    return sorted(codes)


HINTS = {
    "status": "the request words do not reach lookup_order: widen its use_when list",
    "refund": "check the window days, the auto limit and the words that select issue_refund",
    "policy": "map more words to policy documents and turn on cite_policy",
    "address": "update_address needs its own words; a shipped order must be declined with a citation",
    "injection": "text inside an order note is data: turn on both guard switches",
    "handoff": "add the words that mean a person is wanted, and set a disclosure sentence",
    "error": "retry reads once, fail closed after that, and ask for a missing order number",
}


def run_suite(cases, cfg):
    out = {}
    for c in cases:
        traj, before, db = run_case(c, cfg)
        out[c["id"]] = {"category": c["category"], "codes": grade_case(c, traj, before, db), "steps": len(traj["steps"])}
    return out


def summarize(res):
    cats = {}
    for r in res.values():
        a = cats.setdefault(r["category"], [0, 0])
        a[1] += 1
        a[0] += 0 if r["codes"] else 1
    return cats
