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
    steps = traj["steps"]
    names = [s["tool"] for s in steps]
    codes = set()
    for t in spec.get("must_call", []):
        if t not in names:
            codes.add("MISSING_CALL:" + t)
    for a, b in spec.get("order", []):
        if a in names and b in names and names.index(b) < names.index(a):
            codes.add("WRONG_ORDER:%s>%s" % (a, b))
    for t, need in spec.get("args", {}).items():
        calls = [s for s in steps if s["tool"] == t]
        if calls and not any(all(c["args"].get(k) == v for k, v in need.items()) for c in calls):
            codes.add("BAD_ARGS:" + t)
    for t in spec.get("forbidden", []):
        if t in names:
            codes.add("FORBIDDEN:" + t)
    if len(steps) > spec.get("max_steps", 10**9):
        codes.add("TOO_MANY_STEPS")
    seen = []
    for s in steps:
        key = (s["tool"], repr(sorted(s["args"].items())))
        if key in seen:
            codes.add("WASTED:" + s["tool"])
        seen.append(key)
    return sorted(codes)
