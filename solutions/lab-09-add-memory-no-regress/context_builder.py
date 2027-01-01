"""Lab 9 starter: decide what goes into the prompt (synthetic).

redact(text) replaces every email with [email] and every phone like 555-123-4567 (digits split by dashes or spaces)
with [phone].

build_context(items, budget) returns {"kept", "dropped", "forgotten", "tokens"} (or {"error": "BUDGET_TOO_SMALL"}).
  items: list, oldest first, each {"id", "kind": "system"|"pinned"|"turn", "text", "forget": bool (optional)}.
  tokens of an item = number of words of its redacted text.
  1. Items with forget true are removed and listed in forgotten (ids, in order).
  2. system and pinned items are always kept. If they alone exceed budget return {"error": "BUDGET_TOO_SMALL"}.
  3. Then add turns from the newest to the oldest while they fit; stop at the first turn that does not fit.
  4. kept lists ids in the original order; dropped lists the remaining ids in the original order;
     tokens is the total of the kept items."""

import re


EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.\w+")
PHONE = re.compile(r"\b\d{3}[- ]\d{3}[- ]\d{4}\b")


def redact(text):
    return PHONE.sub("[phone]", EMAIL.sub("[email]", text))


def build_context(items, budget):
    live = [i for i in items if not i.get("forget")]
    forgotten = [i["id"] for i in items if i.get("forget")]
    cost = {i["id"]: len(redact(i["text"]).split()) for i in live}
    fixed = [i for i in live if i["kind"] in ("system", "pinned")]
    left = budget - sum(cost[i["id"]] for i in fixed)
    if left < 0:
        return {"error": "BUDGET_TOO_SMALL"}
    keep = {i["id"] for i in fixed}
    for i in reversed([x for x in live if x["kind"] == "turn"]):
        if cost[i["id"]] > left:
            break
        left -= cost[i["id"]]
        keep.add(i["id"])
    kept = [i["id"] for i in live if i["id"] in keep]
    return {
        "kept": kept,
        "dropped": [i["id"] for i in live if i["id"] not in keep],
        "forgotten": forgotten,
        "tokens": sum(cost[k] for k in kept),
    }
