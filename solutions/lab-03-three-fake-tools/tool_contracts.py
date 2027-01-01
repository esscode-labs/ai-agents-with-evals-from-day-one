"""Lab 3 starter: tools as contracts (synthetic).

A spec is {"name", "mode": "read"|"write", "args": {arg: {"type": "str"|"int", "required": bool, "min": n, "max": n,
"prefix": str}}}. Keys other than type are optional.

check_args(spec, args) returns a sorted list of codes (empty when the call is valid):
  MISSING:<arg>   a required argument is absent
  UNKNOWN:<arg>   an argument the spec does not list
  TYPE:<arg>      wrong type (a bool is not an int)
  RANGE:<arg>     an int below min or above max
  PREFIX:<arg>    a str that does not start with the prefix
A wrong type skips the RANGE and PREFIX checks for that argument.

decide(spec, args, granted) returns {"decision": "allow"|"deny", "codes": [...]}.
  granted is the list of modes the agent may use, for example ["read"].
  Add NOT_GRANTED when the tool mode is not granted. decision is "allow" only when codes is empty."""


def check_args(spec, args):
    codes = set()
    for name, rule in spec["args"].items():
        if name not in args:
            if rule.get("required"):
                codes.add("MISSING:" + name)
            continue
        v = args[name]
        if rule["type"] == "int":
            ok = isinstance(v, int) and not isinstance(v, bool)
        else:
            ok = isinstance(v, str)
        if not ok:
            codes.add("TYPE:" + name)
            continue
        if rule["type"] == "int":
            if ("min" in rule and v < rule["min"]) or ("max" in rule and v > rule["max"]):
                codes.add("RANGE:" + name)
        elif "prefix" in rule and not v.startswith(rule["prefix"]):
            codes.add("PREFIX:" + name)
    for name in args:
        if name not in spec["args"]:
            codes.add("UNKNOWN:" + name)
    return sorted(codes)


def decide(spec, args, granted):
    codes = set(check_args(spec, args))
    if spec["mode"] not in granted:
        codes.add("NOT_GRANTED")
    return {"decision": "deny" if codes else "allow", "codes": sorted(codes)}
