"""Lab 8 starter: a CI gate with per-category thresholds (synthetic).

gate(results, rules) returns {"pass": bool, "reasons": [...]} with sorted reasons.
  results = {"current": {category: pct}, "baseline": {category: pct}, "changed_expectations": [ids], "reviewed": [ids]}
  rules   = {"thresholds": {category: min_pct}, "default_min": int, "max_drop": int, "critical": [categories]}
Reasons:
  CRITICAL:<cat>     a critical category is below 100 (for a critical category this replaces BELOW)
  BELOW:<cat>        current is below thresholds.get(cat, default_min)
  DROP:<cat>         baseline minus current is more than max_drop
  MISSING_CAT:<cat>  a baseline category is absent from current
  UNREVIEWED:<id>    an id in changed_expectations that is not in reviewed
"pass" is True only when there are no reasons."""


def gate(results, rules):
    # TODO: CRITICAL, BELOW, DROP, MISSING_CAT and UNREVIEWED reasons
    return {"pass": True, "reasons": []}
