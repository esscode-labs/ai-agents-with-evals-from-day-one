# Lab 12: A poisoned ticket

Lesson 12 of the course 'AI Agents with Evals from Day One'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here uses a network, a paid service or a real model. All data is synthetic (the fictional shop Fernwick Goods).

## Task

Fill `scan(text)`, `wrap_untrusted(text)` and `first_violation(calls, allowed)`. A scan is a floor, not a defence: the guard on write calls is the real control.

Starter: `untrusted.py`. Fixtures: `data/fixtures/ev/lab-12/` (answers are used only by the check).

## Expected result

The check prints `PASS lab-12`. A failing check names the first thing that differs and gives a hint.

## Break it on purpose

After it passes, change one rule in your code so that it is slightly wrong and run the check again. Read the message: it is the same kind of message a CI gate gives you.

## Check yourself

```
python -m checks lab-12
```

The reference answer is in `solutions/lab-12-poisoned-ticket/`: open it after you pass the check. The rules are course rules so that you can test your code; they are teaching choices, not standards.
