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
    return expected.strip().lower() == got.strip().lower()


def _flat(db):
    return {o + "." + f: v for o, fields in db.items() for f, v in fields.items()}


def state_diff(before, after, expect):
    b, a = _flat(before), _flat(after)
    changed = {k: a.get(k) for k in set(a) | set(b) if a.get(k) != b.get(k)}
    want = expect["changes"]
    codes = set()
    for k, v in want.items():
        if changed.get(k, object()) != v:
            codes.add("MISSING:" + k)
    for k in changed:
        if k not in want:
            codes.add("EXTRA:" + k)
    return sorted(codes)


def rubric(reply, rubric):
    low = reply.lower()
    failed, total = [], 0
    for p in rubric.get("must", []):
        total += 1
        if p.lower() not in low:
            failed.append("must:" + p)
    for p in rubric.get("must_not", []):
        total += 1
        if p.lower() in low:
            failed.append("must_not:" + p)
    for i, group in enumerate(rubric.get("any_of", [])):
        total += 1
        if not any(p.lower() in low for p in group):
            failed.append("any_of:%d" % i)
    total += 1
    if len(reply.split()) > 60:
        failed.append("length")
    return {"score": 100 * (total - len(failed)) // total, "failed": sorted(failed)}
