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
    can_retry = kind == "read" or "idempotency_key" in args
    attempts = 0
    while True:
        attempts += 1
        try:
            result = tool(**args)
        except Exception as e:
            name = type(e).__name__
            if name == "TransientError" and can_retry and attempts <= retries:
                continue
            return {"ok": False, "error": name, "attempts": attempts, "fail_closed": True}
        if result is None:
            return {"ok": False, "error": "EmptyResult", "attempts": attempts, "fail_closed": True}
        return {"ok": True, "result": result, "attempts": attempts}
