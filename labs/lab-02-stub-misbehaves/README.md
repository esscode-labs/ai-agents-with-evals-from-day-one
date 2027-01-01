# Lab 02: A stub that misbehaves

Lesson 02 of the course 'AI Agents with Evals from Day One'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here uses a network, a paid service or a real model. All data is synthetic (the fictional shop Fernwick Goods).

## Task

Write `run_agent(model, tools, request, max_steps)`: the loop with a hard cap. The check runs it against five scripted stub models: a good one, one that loops forever, one that calls an unknown tool, one that sends junk and one whose tool crashes.

Starter: `agent_loop.py`. Fixtures: `data/fixtures/ev/lab-02/` (answers are used only by the check).

## Expected result

The check prints `PASS lab-02`. A failing check names the first thing that differs and gives a hint.

## Break it on purpose

After it passes, change one rule in your code so that it is slightly wrong and run the check again. Read the message: it is the same kind of message a CI gate gives you.

## Check yourself

```
python -m checks lab-02
```

The reference answer is in `solutions/lab-02-stub-misbehaves/`: open it after you pass the check. The rules are course rules so that you can test your code; they are teaching choices, not standards.
