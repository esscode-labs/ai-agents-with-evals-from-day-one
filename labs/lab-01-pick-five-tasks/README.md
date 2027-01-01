# Lab 01: Pick five tasks

Lesson 01 of the course 'AI Agents with Evals from Day One'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here uses a network, a paid service or a real model. All data is synthetic (the fictional shop Fernwick Goods).

## Task

Fill `choose_shape(task)` (script, workflow, agent or not yet) and `done_codes(text)` (what is wrong with a done sentence). The rules are in the docstring of the starter.

Starter: `triage.py`. Fixtures: `data/fixtures/ev/lab-01/` (answers are used only by the check).

## Expected result

The check prints `PASS lab-01`. A failing check names the first thing that differs and gives a hint.

## Break it on purpose

After it passes, change one rule in your code so that it is slightly wrong and run the check again. Read the message: it is the same kind of message a CI gate gives you.

## Check yourself

```
python -m checks lab-01
```

The reference answer is in `solutions/lab-01-pick-five-tasks/`: open it after you pass the check. The rules are course rules so that you can test your code; they are teaching choices, not standards.
