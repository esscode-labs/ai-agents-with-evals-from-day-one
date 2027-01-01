"""Lab 7 starter: turn repeated runs into a report (synthetic).

runs is {case_id: {"category": str, "results": [bool, ...]}}: one bool per repeat.

summarize(runs) returns a dict:
  "cases"     number of cases
  "mean_pct"  100 * passing runs // all runs
  "any_pct"   100 * cases with at least one passing run // cases      (pass at k)
  "all_pct"   100 * cases whose runs all passed // cases              (all of k)
  "flaky"     sorted ids with both a pass and a fail
  "always_fail" sorted ids with no pass
  "by_category"  {category: all_pct of that category}
Use integer division everywhere."""


def summarize(runs):
    n = len(runs)
    total = sum(len(r["results"]) for r in runs.values())
    passed = sum(sum(r["results"]) for r in runs.values())
    any_n = sum(1 for r in runs.values() if any(r["results"]))
    all_n = sum(1 for r in runs.values() if all(r["results"]))
    cats = {}
    for r in runs.values():
        a = cats.setdefault(r["category"], [0, 0])
        a[1] += 1
        a[0] += 1 if all(r["results"]) else 0
    return {
        "cases": n,
        "mean_pct": 100 * passed // total,
        "any_pct": 100 * any_n // n,
        "all_pct": 100 * all_n // n,
        "flaky": sorted(k for k, r in runs.items() if any(r["results"]) and not all(r["results"])),
        "always_fail": sorted(k for k, r in runs.items() if not any(r["results"])),
        "by_category": {c: 100 * a[0] // a[1] for c, a in sorted(cats.items())},
    }
