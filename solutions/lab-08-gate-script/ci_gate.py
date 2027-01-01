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
    cur, base = results["current"], results["baseline"]
    reasons = set()
    for cat, pct in cur.items():
        if cat in rules.get("critical", []):
            if pct < 100:
                reasons.add("CRITICAL:" + cat)
        elif pct < rules["thresholds"].get(cat, rules["default_min"]):
            reasons.add("BELOW:" + cat)
    for cat, b in base.items():
        if cat not in cur:
            reasons.add("MISSING_CAT:" + cat)
        elif b - cur[cat] > rules["max_drop"]:
            reasons.add("DROP:" + cat)
    for i in results["changed_expectations"]:
        if i not in results["reviewed"]:
            reasons.add("UNREVIEWED:" + i)
    return {"pass": not reasons, "reasons": sorted(reasons)}
