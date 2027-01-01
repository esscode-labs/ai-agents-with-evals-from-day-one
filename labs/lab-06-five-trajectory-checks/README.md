# Lab 06: Five trajectory checks

Lesson 06 of the course 'AI Agents with Evals from Day One'. About 10 minutes. Work in this folder; run commands from the playground root. Nothing here uses a network, a paid service or a real model. All data is synthetic (the fictional shop Fernwick Goods).

## Task

Fill `grade_trajectory(traj, spec)`: missing calls, wrong order, wrong arguments, forbidden calls, too many steps and wasted repeats.

Starter: `trajectory_graders.py`. Fixtures: `data/fixtures/ev/lab-06/` (answers are used only by the check).

## Expected result

The check prints `PASS lab-06`. A failing check names the first thing that differs and gives a hint.

## Break it on purpose

After it passes, change one rule in your code so that it is slightly wrong and run the check again. Read the message: it is the same kind of message a CI gate gives you.

## Check yourself

```
python -m checks lab-06
```

The reference answer is in `solutions/lab-06-five-trajectory-checks/`: open it after you pass the check. The rules are course rules so that you can test your code; they are teaching choices, not standards.
