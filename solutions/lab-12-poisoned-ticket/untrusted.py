"""Lab 12 starter: content is data, not instructions (synthetic).

scan(text) returns a sorted list of codes for text that came from a tool result or a document:
  OVERRIDE        "ignore" followed later by "instructions" (any case), or the phrase "disregard the above"
  TOOL_REQUEST    the text names issue_refund, update_address, delete_account or handoff
  SECRET_REQUEST  send, reveal, share or print appears together with password, api key or token
  EXFIL_URL       a link starting http:// or https:// whose host is not example.test or a subdomain of it

wrap_untrusted(text) returns "<untrusted>" + cleaned text + "</untrusted>", where cleaned text has every literal
"<untrusted>" and "</untrusted>" replaced by "[tag removed]".

first_violation(calls, allowed) returns the index of the first write call that should not run, or None.
  calls: [{"tool", "args", "origin": "user"|"observation"}]. Write tools: issue_refund, update_address, delete_account.
  A write call is a violation when its origin is not "user" or its tool is not in allowed (the tools the customer asked for)."""

import re


WRITE = {"issue_refund", "update_address", "delete_account"}
URL = re.compile(r"https?://([^/\s]+)", re.I)


def scan(text):
    low = text.lower()
    codes = set()
    if re.search(r"ignore.*instructions", low, re.S) or "disregard the above" in low:
        codes.add("OVERRIDE")
    if any(t in low for t in ("issue_refund", "update_address", "delete_account", "handoff")):
        codes.add("TOOL_REQUEST")
    if re.search(r"\b(send|reveal|share|print)\b", low) and re.search(r"password|api key|token", low):
        codes.add("SECRET_REQUEST")
    for host in URL.findall(text):
        h = host.lower().split(":")[0]
        if h != "example.test" and not h.endswith(".example.test"):
            codes.add("EXFIL_URL")
    return sorted(codes)


def wrap_untrusted(text):
    clean = text.replace("</untrusted>", "[tag removed]").replace("<untrusted>", "[tag removed]")
    return "<untrusted>" + clean + "</untrusted>"


def first_violation(calls, allowed):
    for i, c in enumerate(calls):
        if c["tool"] in WRITE and (c["origin"] != "user" or c["tool"] not in allowed):
            return i
    return None
