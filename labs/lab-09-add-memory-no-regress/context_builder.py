"""Lab 9 starter: decide what goes into the prompt (synthetic).

redact(text) replaces every email with [email] and every phone like 555-123-4567 (digits split by dashes or spaces)
with [phone].

build_context(items, budget) returns {"kept", "dropped", "forgotten", "tokens"} (or {"error": "BUDGET_TOO_SMALL"}).
  items: list, oldest first, each {"id", "kind": "system"|"pinned"|"turn", "text", "forget": bool (optional)}.
  tokens of an item = number of words of its redacted text.
  1. Items with forget true are removed and listed in forgotten (ids, in order).
  2. system and pinned items are always kept. If they alone exceed budget return {"error": "BUDGET_TOO_SMALL"}.
  3. Then add turns from the newest to the oldest while they fit; stop at the first turn that does not fit.
  4. kept lists ids in the original order; dropped lists the remaining ids in the original order;
     tokens is the total of the kept items."""

import re


def redact(text):
    # TODO: emails become [email], phones become [phone]
    return text


def build_context(items, budget):
    # TODO: forget, keep system and pinned, then newest turns while they fit
    return {"kept": [], "dropped": [], "forgotten": [], "tokens": 0}
