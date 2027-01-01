"""Lab 2 starter: the agent loop with a hard step cap (synthetic stub models, no network).

run_agent(model, tools, request, max_steps) returns {"stop", "final", "steps"}.
  model(messages) returns one action: {"type": "tool", "name": str, "args": dict} or {"type": "final", "text": str}.
  messages starts as [{"role": "user", "content": request}]; after each tool call append
  {"role": "tool", "name": name, "content": result}.
  tools is a dict name -> function; call it as tools[name](**args).
Rules:
  - Ask the model at most max_steps times.
  - A "final" action ends the run: stop = "final", final = its text.
  - An action that is not a dict, or whose type is neither "tool" nor "final": stop = "bad_action", final = None.
  - A tool name that is not in tools: the result is {"error": "unknown_tool"}; the run goes on.
  - A tool that raises: the result is {"error": "<ExceptionClassName>"}; the run goes on.
  - Every tool action adds {"tool": name, "args": args, "result": result} to steps.
  - If max_steps asks are used up without a final: stop = "step_cap", final = None."""


def run_agent(model, tools, request, max_steps):
    # TODO: loop at most max_steps times: ask the model, end on final, run the tool, record the step
    return {"stop": "final", "final": "", "steps": []}
