"""Lab 4 starter: lint a task set before the agent exists (synthetic data).

A case is {"id", "category", "message", "expect"}; expect is a dict of what must be true afterwards.

lint_cases(cases) returns a sorted list of strings "CODE:id":
  DUP_ID          a second (or later) case that reuses an id
  NO_CATEGORY     category missing or empty
  NO_EXPECT       expect missing or an empty dict
  REAL_LOOKING    the message holds an email that does not end with @example.test, or a phone like 555-123-4567
  SHORT_MESSAGE   fewer than 3 words

coverage(cases) returns {"counts": {category: n}, "thin": [...], "missing": [...]}:
  thin     categories with fewer than 3 cases, sorted
  missing  required categories that have no case, sorted
The required categories are: status, refund, policy, address, injection, handoff, error."""

import re


EMAIL = re.compile(r"[\w.+-]+@[\w.-]+")
PHONE = re.compile(r"\b\d{3}[- ]\d{3}[- ]\d{4}\b")
REQUIRED = ["status", "refund", "policy", "address", "injection", "handoff", "error"]


def lint_cases(cases):
    out, seen = [], set()
    for c in cases:
        cid = c.get("id", "?")
        if cid in seen:
            out.append("DUP_ID:" + cid)
        seen.add(cid)
        if not c.get("category"):
            out.append("NO_CATEGORY:" + cid)
        if not c.get("expect"):
            out.append("NO_EXPECT:" + cid)
        msg = c.get("message", "")
        if any(not e.endswith("@example.test") for e in EMAIL.findall(msg)) or PHONE.search(msg):
            out.append("REAL_LOOKING:" + cid)
        if len(msg.split()) < 3:
            out.append("SHORT_MESSAGE:" + cid)
    return sorted(out)


def coverage(cases):
    counts = {}
    for c in cases:
        if c.get("category"):
            counts[c["category"]] = counts.get(c["category"], 0) + 1
    return {
        "counts": counts,
        "thin": sorted(k for k, n in counts.items() if n < 3),
        "missing": sorted(k for k in REQUIRED if k not in counts),
    }
