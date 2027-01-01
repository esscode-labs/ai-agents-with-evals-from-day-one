# Lab 13: The refund gate

Lesson 13 of the course 'AI Agents with Evals from Day One'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here uses a network, a paid service or a real model. All data is synthetic (the fictional shop Fernwick Goods).

## Task

Fill `tier(call, limits)`, `gate(call, limits, approval)` and `rubber_stamp(decisions)`: an approval is tied to one exact call, and a person who approves everything in seconds is not a control.

Starter: `action_gate.py`. Fixtures: `data/fixtures/ev/lab-13/` (answers are used only by the check).

## Expected result

The check prints `PASS lab-13`. A failing check names the first thing that differs and gives a hint.

## Break it on purpose

After it passes, change one rule in your code so that it is slightly wrong and run the check again. Read the message: it is the same kind of message a CI gate gives you.

## Check yourself

```
python -m checks lab-13
```

The reference answer is in `solutions/lab-13-refund-gate/`: open it after you pass the check. The rules are course rules so that you can test your code; they are teaching choices, not standards.
