# Lab 09: Add memory without regressions

Lesson 09 of the course 'AI Agents with Evals from Day One'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here uses a network, a paid service or a real model. All data is synthetic (the fictional shop Fernwick Goods).

## Task

Fill `redact(text)` and `build_context(items, budget)`: keep system and pinned items, drop what a person asked to forget, then fit the newest turns into the budget.

Starter: `context_builder.py`. Fixtures: `data/fixtures/ev/lab-09/` (answers are used only by the check).

## Expected result

The check prints `PASS lab-09`. A failing check names the first thing that differs and gives a hint.

## Break it on purpose

After it passes, change one rule in your code so that it is slightly wrong and run the check again. Read the message: it is the same kind of message a CI gate gives you.

## Check yourself

```
python -m checks lab-09
```

The reference answer is in `solutions/lab-09-add-memory-no-regress/`: open it after you pass the check. The rules are course rules so that you can test your code; they are teaching choices, not standards.
