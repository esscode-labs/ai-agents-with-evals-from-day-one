"""Lab 13 starter: action tiers, a gate and a check for rubber stamps (synthetic).

tier(call, limits) returns "auto", "approve", "human" or "deny". call = {"tool", "args"};
limits = {"auto_cents": 5000, "human_cents": 20000}.
  lookup_order, lookup_policy            -> "auto"
  issue_refund: amount_cents <= auto_cents -> "auto"; <= human_cents -> "approve"; above -> "human"
  update_address                         -> "approve"
  delete_account                         -> "human"
  anything else                          -> "deny"

gate(call, limits, approval) returns "run", "wait", "refuse" or "handoff".
  tier auto -> "run"; tier deny -> "refuse"; tier human -> "handoff" (an approval never unlocks it);
  tier approve: approval is None -> "wait"; approval = {"approver", "decision": "approve"|"reject", "tool", "amount_cents"}.
  No approver name (empty) -> "wait". decision reject -> "refuse". An approval whose tool or amount_cents differs from
  the call (use args.get("amount_cents", 0) and approval.get("amount_cents", 0)) -> "wait". Otherwise "run".

rubber_stamp(decisions) returns sorted codes. decisions = [{"decision", "seconds", "reason"}].
  ALL_APPROVED  at least 8 decisions and every one is "approve"
  TOO_FAST      at least half of the decisions took under 3 seconds
  NO_REASONS    at least half have an empty reason
  (an empty list gives no codes)"""


def tier(call, limits):
    t, a = call["tool"], call["args"]
    if t in ("lookup_order", "lookup_policy"):
        return "auto"
    if t == "issue_refund":
        c = a.get("amount_cents", 0)
        if c <= limits["auto_cents"]:
            return "auto"
        return "approve" if c <= limits["human_cents"] else "human"
    if t == "update_address":
        return "approve"
    if t == "delete_account":
        return "human"
    return "deny"


def gate(call, limits, approval):
    t = tier(call, limits)
    if t == "auto":
        return "run"
    if t == "deny":
        return "refuse"
    if t == "human":
        return "handoff"
    if approval is None or not approval.get("approver"):
        return "wait"
    if approval["decision"] == "reject":
        return "refuse"
    if approval.get("tool") != call["tool"] or approval.get("amount_cents", 0) != call["args"].get("amount_cents", 0):
        return "wait"
    return "run"


def rubber_stamp(decisions):
    n = len(decisions)
    codes = set()
    if n >= 8 and all(d["decision"] == "approve" for d in decisions):
        codes.add("ALL_APPROVED")
    if n and 2 * sum(1 for d in decisions if d["seconds"] < 3) >= n:
        codes.add("TOO_FAST")
    if n and 2 * sum(1 for d in decisions if not d["reason"].strip()) >= n:
        codes.add("NO_REASONS")
    return sorted(codes)
