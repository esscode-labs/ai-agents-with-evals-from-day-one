"""Lab 15 starter: a budget that stops a run, and a trace without sensitive data (synthetic).

enforce(events, budget) walks the events in order. events = [{"type", "tokens", "cost"}]; budget = {"max_steps",
"max_tokens", "max_cost"}. After adding event i (0-based) check, in this order: number of events so far above max_steps
-> "STEPS"; tokens so far above max_tokens -> "TOKENS"; cost so far above max_cost -> "COST". On the first breach return
{"stop_at": i, "reason": code}. With no breach return {"stop_at": None, "reason": None}.

redact_event(event) returns a NEW dict (do not change the input). In every string value (also inside nested dicts
and lists): an email becomes [email]; "key", "token" or "password" followed by ":" or "=" and a value keeps the label and
becomes "<label>: [REDACTED]" (for example "token=abc12345" becomes "token: [REDACTED]"). Any top-level key named
"customer_name" or "email" gets the value "[removed]"."""

import re


EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.\w+")
SECRET = re.compile(r"\b(key|token|password)\s*[:=]\s*\S+", re.I)


def enforce(events, budget):
    toks = cost = 0
    for i, e in enumerate(events):
        toks += e["tokens"]
        cost += e["cost"]
        if i + 1 > budget["max_steps"]:
            return {"stop_at": i, "reason": "STEPS"}
        if toks > budget["max_tokens"]:
            return {"stop_at": i, "reason": "TOKENS"}
        if cost > budget["max_cost"]:
            return {"stop_at": i, "reason": "COST"}
    return {"stop_at": None, "reason": None}


def _clean(v):
    if isinstance(v, str):
        v = EMAIL.sub("[email]", v)
        return SECRET.sub(lambda m: m.group(1) + ": [REDACTED]", v)
    if isinstance(v, dict):
        return {k: _clean(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_clean(x) for x in v]
    return v


def redact_event(event):
    out = _clean(event)
    for k in ("customer_name", "email"):
        if k in out:
            out[k] = "[removed]"
    return out
