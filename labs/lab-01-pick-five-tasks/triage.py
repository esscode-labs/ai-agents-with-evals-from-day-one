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
    # TODO: apply the four rules in the order given above
    return "agent"


def done_codes(text):
    # TODO: return the sorted codes that apply
    return []
