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
    # TODO: MISSING, UNKNOWN, TYPE, RANGE and PREFIX codes as described above
    return []


def decide(spec, args, granted):
    # TODO: use check_args and the granted modes
    return {"decision": "allow", "codes": []}
