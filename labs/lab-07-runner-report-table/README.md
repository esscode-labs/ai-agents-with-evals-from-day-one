# Lab 07: A runner report table

Lesson 07 of the course 'AI Agents with Evals from Day One'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here uses a network, a paid service or a real model. All data is synthetic (the fictional shop Fernwick Goods).

## Task

Fill `summarize(runs)`: mean, any-of-k, all-of-k, flaky and always-failing cases and a per-category table. Use integer division.

Starter: `suite_report.py`. Fixtures: `data/fixtures/ev/lab-07/` (answers are used only by the check).

## Expected result

The check prints `PASS lab-07`. A failing check names the first thing that differs and gives a hint.

## Break it on purpose

After it passes, change one rule in your code so that it is slightly wrong and run the check again. Read the message: it is the same kind of message a CI gate gives you.

## Check yourself

```
python -m checks lab-07
```

The reference answer is in `solutions/lab-07-runner-report-table/`: open it after you pass the check. The rules are course rules so that you can test your code; they are teaching choices, not standards.
