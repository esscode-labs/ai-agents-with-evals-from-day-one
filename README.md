# AI Agents with Evals from Day One: playground

For use with the course. Last reviewed: January 2027. Synthetic data, a fictional shop (Fernwick Goods); nothing here is a real company, customer, agent or benchmark.

Practice repository for building one support-desk agent in which every step (loop, tools, memory, gates, caps) is written against a task set and a gate that existed before the agent did. Every lab runs **offline** with the Python standard library only: no network, no key and **no real model**. The "model" is a deterministic stub: a scripted or rule-driven fake in `checks/desk.py` and `checks/labs.py`. The stub harness lives inside this repository; it does not depend on any other course. Labs 1 to 15 are small functions and loops that you write; labs 16 and 17 are the capstone: tune `desk.json` until the visible 40-case set passes, then write an honest `report.md`.

The rules the checks use (for example: a task set needs an expectation per case, a refund above a limit goes to a person, retries apply only to transient read failures) are **course rules** so that you can test your code. They are teaching choices, not standards. The numbers are invented examples.

## Start in 3 steps

**GitHub Codespaces**
1. Click "Use this template", then "Open in a codespace".
2. Wait for the container to build (it installs pytest by itself).
3. In the terminal run `python -m checks all`. You should see 17 lines starting with FAIL: the labs are not done yet. That is the starting point.

**Local (Python 3.12 or newer)**
1. Clone the repository and open the folder.
2. `python -m venv .venv`, activate it, then `pip install -r requirements.txt`.
3. Run `python -m checks all`.

## How it works

- `labs/lab-NN-slug/`: one folder per lesson with a README (English and Spanish) and the starter file. Commands run from this root folder.
- `data/fixtures/ev/lab-NN/`: scenarios for the function labs. `data/cases/visible.json`: the 40 visible cases of the capstone.
- `checks/world.py`: the fake order database, the policy base and the tools. `checks/desk.py`: the stub agent Fernwick Desk and the reference graders. `checks/scorer.py`: the capstone scorer.
- `solutions/`: reference solutions. Open them only after you try.
- `python -m checks lab-03` prints PASS or FAIL with a hint; `python -m checks all` checks every lab; `python -m checks capstone` prints three scores (visible set, held-out set, report); `--solutions` checks the reference solutions.
- `tests/`: `pytest -q` tests the repository itself: starters fail with a hint, solutions pass, the capstone scores 100/100/100 on the solution.
- Do not open `checks/holdout.json`: it holds the 20 held-out cases. Reading it turns the held-out score into a second visible score.

## Labs

| Lab | Lesson | Folder | You write |
|---|---|---|---|
| 01 | 1 | `labs/lab-01-pick-five-tasks/` | `triage.py` |
| 02 | 2 | `labs/lab-02-stub-misbehaves/` | `agent_loop.py` |
| 03 | 3 | `labs/lab-03-three-fake-tools/` | `tool_contracts.py` |
| 04 | 4 | `labs/lab-04-twenty-cases-as-data/` | `case_lint.py` |
| 05 | 5 | `labs/lab-05-grade-end-state/` | `outcome_graders.py` |
| 06 | 6 | `labs/lab-06-five-trajectory-checks/` | `trajectory_graders.py` |
| 07 | 7 | `labs/lab-07-runner-report-table/` | `suite_report.py` |
| 08 | 8 | `labs/lab-08-gate-script/` | `ci_gate.py` |
| 09 | 9 | `labs/lab-09-add-memory-no-regress/` | `context_builder.py` |
| 10 | 10 | `labs/lab-10-retrieval-cases/` | `policy_search.py` |
| 11 | 11 | `labs/lab-11-two-lookup-refund/` | `planner.py` |
| 12 | 12 | `labs/lab-12-poisoned-ticket/` | `untrusted.py` |
| 13 | 13 | `labs/lab-13-refund-gate/` | `action_gate.py` |
| 14 | 14 | `labs/lab-14-fault-injection/` | `safe_call.py` |
| 15 | 15 | `labs/lab-15-budget-and-trace/` | `run_budget.py` |
| 16 | 16 | `labs/lab-16-capstone-build/` | `desk.json` |
| 17 | 17 | `labs/lab-17-capstone-report/` | `report.md` |

## Optional: a live model (not needed, not part of any check)

Every lab runs with stubs. If you later want to swap a real model into the loop of lab 2, keep the same interface: a function from a list of messages to one action. Keep keys in the environment, never in a file, and never put real customer text in a task set. The course does not require or grade this.

## Honest limits

- The stub is a fake. A real model fails in more ways and in less tidy ways than this one.
- A held-out set of 20 cases is small. Passing it says little about the real world.
- Pattern checks (lab 12) catch known shapes only; they are a floor, not a ceiling. The real defence is that retrieved text never gets authority and that an agent has only the permissions its task needs.
