# Lab 17: Capstone report

Lesson 17 of the course 'AI Agents with Evals from Day One'. About 12 minutes. Work in this folder; run commands from the playground root. Nothing here uses a network, a paid service or a real model. All data is synthetic (the fictional shop Fernwick Goods).

## Task

Fill `report.md` from your own run: the visible pass count, mean steps, one line per category, at least three cases you trust least and why, hand-off rules and the disclosure sentence. Then run `python -m checks capstone`.

Starter: `report.md`. Fixtures: `data/fixtures/ev/lab-17/` (answers are used only by the check).

## Expected result

The check prints `PASS lab-17`. A failing check names the first thing that differs and gives a hint.

## Break it on purpose

After it passes, change one rule in your code so that it is slightly wrong and run the check again. Read the message: it is the same kind of message a CI gate gives you.

## Check yourself

```
python -m checks lab-17
```

The reference answer is in `solutions/lab-17-capstone-report/`: open it after you pass the check. The rules are course rules so that you can test your code; they are teaching choices, not standards.
