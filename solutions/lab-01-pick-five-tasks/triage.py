"""Lab 1 starter: decide what shape a task needs and whether its "done" sentence is usable (synthetic data).

A task is {"id", "title", "steps_known", "inputs_vary", "has_check", "reversible", "harm"} with harm "low", "medium" or "high".

choose_shape(task) returns one of:
  "not_yet"   there is no check for done, or harm is "high" and the action is not reversible
  "script"    steps are known and inputs do not vary
  "workflow"  steps are known but inputs vary (fixed steps, model fills the gaps)
  "agent"     steps are not known in advance
Apply the rules in this order.

done_codes(text) returns a sorted list of codes for a "done" sentence:
  NO_OBSERVABLE  none of these words appears (any letter case): status, record, reply contains, handoff, field, row, stored
  VAGUE_DONE     one of these whole words appears: good, nice, helpful, well, properly, correctly, happy
  NO_LIMIT       the text has no digit (a done sentence needs a limit such as "at most 6 steps")"""

import re


def choose_shape(task):
    if not task["has_check"] or (task["harm"] == "high" and not task["reversible"]):
        return "not_yet"
    if task["steps_known"] and not task["inputs_vary"]:
        return "script"
    if task["steps_known"]:
        return "workflow"
    return "agent"


OBS = ("status", "record", "reply contains", "handoff", "field", "row", "stored")
VAGUE = re.compile(r"\b(good|nice|helpful|well|properly|correctly|happy)\b", re.I)


def done_codes(text):
    codes = set()
    low = text.lower()
    if not any(w in low for w in OBS):
        codes.add("NO_OBSERVABLE")
    if VAGUE.search(text):
        codes.add("VAGUE_DONE")
    if not re.search(r"\d", text):
        codes.add("NO_LIMIT")
    return sorted(codes)
