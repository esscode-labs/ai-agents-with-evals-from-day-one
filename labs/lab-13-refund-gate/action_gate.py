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
    # TODO: auto, approve, human or deny
    return "auto"


def gate(call, limits, approval):
    # TODO: run, wait, refuse or handoff
    return "run"


def rubber_stamp(decisions):
    # TODO: ALL_APPROVED, TOO_FAST and NO_REASONS
    return []
