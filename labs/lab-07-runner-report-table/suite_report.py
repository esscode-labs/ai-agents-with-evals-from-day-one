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
    # TODO: the seven fields above, integer division
    return {}
