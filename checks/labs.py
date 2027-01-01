"""Registry of the lab checks. Labs 1, 3 to 13 and 15 run scenarios from data/fixtures/ev/ against the student's functions.
Lab 2 and lab 14 run the student's code against scripted stub models and fake tools, lab 16 runs the visible task set
against desk.json, lab 17 checks report.md."""

from . import desk, scorer
from .lib import Fail, need
from .vlib import call, run_scenarios, student_fn
from . import world

SCENARIO_LABS = {
    "lab-01": "triage.py",
    "lab-03": "tool_contracts.py",
    "lab-04": "case_lint.py",
    "lab-05": "outcome_graders.py",
    "lab-06": "trajectory_graders.py",
    "lab-07": "suite_report.py",
    "lab-08": "ci_gate.py",
    "lab-09": "context_builder.py",
    "lab-10": "policy_search.py",
    "lab-11": "planner.py",
    "lab-12": "untrusted.py",
    "lab-13": "action_gate.py",
    "lab-15": "run_budget.py",
}


def _scenario_check(lab, filename):
    def check(d):
        run_scenarios(d, filename, lab)

    return check


# ---------------------------------------------------------------- lab 2
def _model_good(messages):
    last = messages[-1]
    if last["role"] == "user":
        return {"type": "tool", "name": "lookup_order", "args": {"order_id": "FW-1001"}}
    return {"type": "final", "text": "Order is " + last["content"]["status"]}


def _model_loop(messages):
    return {"type": "tool", "name": "lookup_order", "args": {"order_id": "FW-1001"}}


def _model_unknown(messages):
    if messages[-1]["role"] == "user":
        return {"type": "tool", "name": "format_disk", "args": {}}
    return {"type": "final", "text": "gave up"}


def _model_bad(messages):
    return "banana"


def _model_crash(messages):
    if messages[-1]["role"] == "user":
        return {"type": "tool", "name": "explode", "args": {}}
    return {"type": "final", "text": "recovered"}


def _tools():
    db = world.new_db()
    t = world.make_tools(db)

    def explode():
        raise ValueError("boom")

    return {"lookup_order": t["lookup_order"], "explode": explode}


def check_lab_02(d):
    run = student_fn(d, "agent_loop.py", "run_agent")
    r = call(run, _model_good, _tools(), "where is FW-1001", 5)
    need(
        isinstance(r, dict) and r.get("stop") == "final",
        f"good model: expected stop 'final', got {r!r:.120}",
        "a final action ends the run with stop = 'final'",
    )
    need(
        r.get("final") == "Order is delivered",
        f"good model: the tool result must reach the model, final was {r.get('final')!r}",
        "append {'role': 'tool', 'name': name, 'content': result} to messages after each tool call",
    )
    need(
        len(r["steps"]) == 1 and r["steps"][0]["tool"] == "lookup_order",
        "good model: exactly one recorded step was expected",
        "add {'tool','args','result'} to steps for every tool action",
    )
    r = call(run, _model_loop, _tools(), "x", 5)
    need(
        r.get("stop") == "step_cap" and r.get("final") is None,
        f"looping model: expected stop 'step_cap', got {r.get('stop')!r}",
        "ask the model at most max_steps times, then stop with step_cap",
    )
    need(
        len(r["steps"]) == 5,
        f"looping model: expected 5 steps, got {len(r['steps'])}",
        "the cap counts model asks; here every ask is a tool step",
    )
    r = call(run, _model_good, _tools(), "x", 1)
    need(
        r.get("stop") == "step_cap",
        "cap of 1: the model needs two asks, so the run must stop with step_cap",
        "a final that would have come on the second ask is never reached",
    )
    r = call(run, _model_unknown, _tools(), "x", 5)
    need(
        r["steps"] and r["steps"][0]["result"] == {"error": "unknown_tool"},
        "unknown tool: the result must be {'error': 'unknown_tool'}",
        "check `name in tools` before calling",
    )
    need(
        r.get("stop") == "final",
        "unknown tool: the run must go on and reach the final",
        "record the error and continue the loop",
    )
    r = call(run, _model_bad, _tools(), "x", 5)
    need(
        r.get("stop") == "bad_action" and r.get("steps") == [],
        "malformed action: expected stop 'bad_action' and no steps",
        "an action that is not a dict with a known type ends the run",
    )
    r = call(run, _model_crash, _tools(), "x", 5)
    need(
        r["steps"] and r["steps"][0]["result"] == {"error": "ValueError"},
        "crashing tool: the result must be {'error': 'ValueError'}",
        "catch Exception and use type(e).__name__",
    )
    need(
        r.get("final") == "recovered",
        "crashing tool: the run must go on after the error",
        "do not let the exception leave run_agent",
    )


# ---------------------------------------------------------------- lab 14
class _Flaky:
    def __init__(self, fails, exc, value=None):
        self.left, self.exc, self.value, self.n = fails, exc, value, 0

    def __call__(self, **kw):
        self.n += 1
        if self.left > 0:
            self.left -= 1
            raise self.exc("injected")
        return self.value


def check_lab_14(d):
    sc = student_fn(d, "safe_call.py", "safe_call")
    T, P = world.TransientError, world.PermanentError
    t = _Flaky(2, T, {"v": 1})
    r = call(sc, t, {}, "read", 2)
    need(
        r.get("ok") is True and r.get("result") == {"v": 1} and r.get("attempts") == 3,
        f"read, 2 transient failures, 2 retries: expected ok after 3 attempts, got {r!r:.100}",
        "count attempts; retry only while attempts <= retries",
    )
    t = _Flaky(99, T)
    r = call(sc, t, {}, "read", 2)
    need(
        r.get("ok") is False
        and r.get("attempts") == 3
        and r.get("error") == "TransientError"
        and r.get("fail_closed") is True,
        f"read that never recovers: expected a failure after 3 attempts, got {r!r:.100}",
        "return {'ok': False, 'error': name, 'attempts': n, 'fail_closed': True}",
    )
    need(
        "result" not in r, "a failure must not carry a result", "never invent a result"
    )
    t = _Flaky(1, T, {"v": 1})
    r = call(sc, t, {}, "write", 3)
    need(
        r.get("ok") is False and t.n == 1,
        "a write without an idempotency key must not be retried",
        "only reads retry, unless args has idempotency_key",
    )
    t = _Flaky(1, T, {"v": 1})
    r = call(sc, t, {"idempotency_key": "k1"}, "write", 3)
    need(
        r.get("ok") is True and r.get("attempts") == 2,
        "a write with an idempotency key may retry a transient failure",
        "treat it like a read",
    )
    t = _Flaky(5, P)
    r = call(sc, t, {}, "read", 3)
    need(
        r.get("ok") is False and t.n == 1 and r.get("error") == "PermanentError",
        "a permanent error must not be retried",
        "retry only when the class name is TransientError",
    )
    r = call(sc, _Flaky(0, T, None), {}, "read", 3)
    need(
        r.get("ok") is False and r.get("error") == "EmptyResult",
        "a None result is a failure named EmptyResult",
        "do not pass an empty result on as success",
    )
    t = _Flaky(1, T, 7)
    r = call(sc, t, {}, "read", 0)
    need(
        r.get("ok") is False and t.n == 1,
        "retries=0 means one attempt only",
        "attempts is at most retries + 1",
    )


# ---------------------------------------------------------------- lab 16 / 17 / capstone
def check_lab_16(d):
    cfg = scorer.load_config(d)
    res = scorer.visible_results(cfg)
    cats = desk.summarize(res)
    line = ", ".join(f"{c} {a}/{b}" for c, (a, b) in sorted(cats.items()))
    print(f"     visible set: {line}")
    bad = [(k, v) for k, v in res.items() if v["codes"]]
    if bad:
        cid, v = bad[0]
        cat = v["category"]
        raise Fail(
            f"{len(res) - len(bad)} of {len(res)} visible cases pass; first failure {cid} ({cat}): {', '.join(v['codes'])}",
            desk.HINTS[cat],
        )


def check_lab_17(d):
    cfg = scorer.load_config(d.parent / "lab-16-capstone-build")
    res = scorer.visible_results(cfg)
    score, missing = scorer.report_score(
        (d / "report.md").read_text(encoding="utf-8")
        if (d / "report.md").is_file()
        else "",
        res,
        cfg,
    )
    print(f"     report points: {score}/100")
    if score < 100:
        raise Fail(
            f"report.md scores {score} of 100; missing: {'; '.join(missing[:3])}",
            "read the template headings and fill every line from your own run",
        )


CHECKS = {}
for _n in range(1, 18):
    _lab = f"lab-{_n:02d}"
    if _lab in SCENARIO_LABS:
        CHECKS[_lab] = _scenario_check(_lab, SCENARIO_LABS[_lab])
CHECKS["lab-02"] = check_lab_02
CHECKS["lab-14"] = check_lab_14
CHECKS["lab-16"] = check_lab_16
CHECKS["lab-17"] = check_lab_17
CHECKS = dict(sorted(CHECKS.items()))
