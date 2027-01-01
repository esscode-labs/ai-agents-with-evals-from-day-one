"""Lab 14 starter: call a tool that can fail, and fail closed (synthetic fake tools).

safe_call(tool, args, kind, retries) calls tool(**args) and returns a dict.
  kind is "read" or "write". An exception named TransientError may go away on a retry; any other exception will not.
  - Success: {"ok": True, "result": value, "attempts": n}. A result of None counts as a failure named "EmptyResult".
  - Reads retry a TransientError up to `retries` extra times (attempts is at most retries + 1).
  - Writes are never retried, unless args contains "idempotency_key"; then they follow the read rule.
  - Any other exception is not retried.
  - Failure: {"ok": False, "error": "<ExceptionClassName>", "attempts": n, "fail_closed": True}.
    A failure dict never has a "result" key: never invent a result."""


def safe_call(tool, args, kind, retries):
    # TODO: retry only transient read failures, never invent a result
    return {"ok": True, "result": tool(**args), "attempts": 1}
