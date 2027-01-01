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


def lint_cases(cases):
    # TODO: one string "CODE:id" per finding, sorted
    return []


def coverage(cases):
    # TODO: counts per category, thin categories and missing required categories
    return {"counts": {}, "thin": [], "missing": []}
