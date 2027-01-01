"""Lab 5 starter: three outcome graders (synthetic).

exact(expected, got) is True when both strings are equal after stripping spaces and lower-casing.

state_diff(before, after, expect) compares two databases {order_id: {field: value}}.
  expect is {"changes": {"FW-1001.refunded_cents": 4200}}: the only changes allowed.
  Return a sorted list of codes:
    MISSING:<order.field>  an expected change did not happen, or the value differs
    EXTRA:<order.field>    a field changed that the expect does not list
  An empty list means the end state is exactly right.

rubric(reply, rubric) returns {"score": int, "failed": [...]}. rubric is {"must": [...], "must_not": [...], "any_of": [[...]]}.
  Every check is case-insensitive substring matching. Checks: each must phrase present, each must_not phrase absent,
  each any_of group has at least one phrase present, and a length check: the reply has at most 60 words.
  failed lists "must:<phrase>", "must_not:<phrase>", "any_of:<group index>" and "length"; sorted.
  score = 100 * passed_checks // total_checks (the length check counts as one check)."""


def exact(expected, got):
    # TODO: compare after strip and lower
    return False


def state_diff(before, after, expect):
    # TODO: MISSING and EXTRA codes, sorted
    return []


def rubric(reply, rubric):
    # TODO: must, must_not, any_of and the length check
    return {"score": 0, "failed": []}
