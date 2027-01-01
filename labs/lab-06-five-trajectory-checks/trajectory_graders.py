"""Lab 6 starter: grade how the agent got there, not only where it ended (synthetic).

A trajectory is {"steps": [{"tool", "args"}, ...]}. A spec is
{"must_call": [tool], "order": [[a, b]], "args": {tool: {arg: value}}, "forbidden": [tool], "max_steps": n}
(every key is optional).

grade_trajectory(traj, spec) returns a sorted list of codes:
  MISSING_CALL:<tool>    a must_call tool was never called
  WRONG_ORDER:<a>><b>    a and b were both called but the first call of b came before the first call of a
  BAD_ARGS:<tool>        the tool was called but no single call had every required arg value
  FORBIDDEN:<tool>       a forbidden tool was called
  TOO_MANY_STEPS         more steps than max_steps
  WASTED:<tool>          the same tool with identical args was called a second time (once per tool)"""


def grade_trajectory(traj, spec):
    # TODO: six kinds of code, see the list above
    return []
