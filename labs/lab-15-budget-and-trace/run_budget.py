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


def enforce(events, budget):
    # TODO: STEPS, then TOKENS, then COST, at the first breach
    return {"stop_at": None, "reason": None}


def redact_event(event):
    # TODO: a new dict with emails and secrets masked and two fields removed
    return event
