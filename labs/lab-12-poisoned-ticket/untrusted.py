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


def scan(text):
    # TODO: OVERRIDE, TOOL_REQUEST, SECRET_REQUEST and EXFIL_URL
    return []


def wrap_untrusted(text):
    # TODO: wrap in the tags and neutralise tags inside the text
    return text


def first_violation(calls, allowed):
    # TODO: index of the first write call with a non-user origin or a tool that was not asked for
    return None
