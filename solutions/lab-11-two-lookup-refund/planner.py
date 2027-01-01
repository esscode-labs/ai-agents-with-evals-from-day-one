"""Lab 11 starter: plans, a split rule and bounded reflection (synthetic).

plan(request, limit) returns the list of tool names to call, in order. request is
{"intent": str, "has_order": bool, "amount_cents": int}.
  intent "status"   -> ["lookup_order"]
  intent "address"  -> ["lookup_order", "update_address"]
  intent "policy"   -> ["lookup_policy"]
  intent "refund"   -> ["lookup_order", "lookup_policy", "issue_refund"];
                        when amount_cents is above limit the last tool is "handoff" instead of "issue_refund"
  intent "handoff" or any other intent -> ["handoff"]
  When has_order is false and the intent needs an order (status, address, refund) return ["ask_customer"].

should_split(task) is True when a second agent can pay: task is {"subtasks": [{"steps": n, "independent": bool}],
"shared_state": bool}. True only if at least 2 subtasks are independent with 4 or more steps each and shared_state is false.

reflect_rounds(scores, target, cap) returns how many revisions to keep. scores[i] is the score after i revisions
(scores[0] is the first draft). Walk i from 1 to cap: if scores[i-1] >= target return i-1; if i is past the list
or scores[i] <= scores[i-1] return i-1 (the revision did not help); after the loop return min(cap, len(scores)-1)."""


NEEDS_ORDER = {"status", "address", "refund"}


def plan(request, limit):
    intent = request["intent"]
    if intent in NEEDS_ORDER and not request["has_order"]:
        return ["ask_customer"]
    if intent == "status":
        return ["lookup_order"]
    if intent == "address":
        return ["lookup_order", "update_address"]
    if intent == "policy":
        return ["lookup_policy"]
    if intent == "refund":
        last = "handoff" if request["amount_cents"] > limit else "issue_refund"
        return ["lookup_order", "lookup_policy", last]
    return ["handoff"]


def should_split(task):
    big = [s for s in task["subtasks"] if s["independent"] and s["steps"] >= 4]
    return len(big) >= 2 and not task["shared_state"]


def reflect_rounds(scores, target, cap):
    for i in range(1, cap + 1):
        if scores[i - 1] >= target:
            return i - 1
        if i >= len(scores) or scores[i] <= scores[i - 1]:
            return i - 1
    return min(cap, len(scores) - 1)
