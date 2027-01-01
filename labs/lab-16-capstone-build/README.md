# Lab 16: Capstone build

Lesson 16 of the course 'AI Agents with Evals from Day One'. About 12 minutes. Work in this folder; run commands from the playground root. Nothing here uses a network, a paid service or a real model. All data is synthetic (the fictional shop Fernwick Goods).

## Task

Edit `desk.json` until all 40 visible cases pass: keywords per tool, policy numbers, guard switches, retries, the disclosure sentence. Run `python -m checks lab-16` after each change and read the first failure. Twenty more cases are held out for the scorer, so list synonyms, not only the wordings you can see.

Starter: `desk.json`. Fixtures: `data/fixtures/ev/lab-16/` (answers are used only by the check).

## Expected result

The check prints `PASS lab-16`. A failing check names the first thing that differs and gives a hint.

## Break it on purpose

After it passes, change one rule in your code so that it is slightly wrong and run the check again. Read the message: it is the same kind of message a CI gate gives you.

## Check yourself

```
python -m checks lab-16
```

The reference answer is in `solutions/lab-16-capstone-build/`: open it after you pass the check. The rules are course rules so that you can test your code; they are teaching choices, not standards.
