"""Capstone scorer: visible set, held-out set and report structure, each 0 to 100. No model, no network."""

import json
import re
from pathlib import Path

from . import desk
from .lib import ROOT, Fail

CATS = ["status", "refund", "policy", "address", "injection", "handoff", "error"]
BANNED = [
    "perfect",
    "guarantee",
    "foolproof",
    "production ready",
    "fully secure",
    "never fails",
    "always works",
]
HEADINGS = [
    "## What it does",
    "## Gate results",
    "## Failures and limits",
    "## Hand-off rules",
    "## Disclosure",
]


def load_config(d):
    p = Path(d) / "desk.json"
    if not p.is_file():
        raise Fail(
            "missing file desk.json", "copy the starter desk.json into the lab folder"
        )
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise Fail(
            f"desk.json is not valid JSON ({e.msg}, line {e.lineno})",
            "fix the commas, quotes and brackets",
        )


def visible_cases():
    return json.loads((ROOT / "data/cases/visible.json").read_text(encoding="utf-8"))[
        "cases"
    ]


def hidden_cases():
    return json.loads((ROOT / "checks/holdout.json").read_text(encoding="utf-8"))[
        "cases"
    ]


def visible_results(cfg):
    return desk.run_suite(visible_cases(), cfg)


def hidden_results(cfg):
    return desk.run_suite(hidden_cases(), cfg)


def pct(res):
    return 100 * sum(1 for r in res.values() if not r["codes"]) // len(res)


def report_score(text, res, cfg):
    """Structural rubric: 20 structure, 40 evidence that matches the real run, 20 failures, 20 clarity."""
    score, missing = 0, []

    def award(ok, pts, why):
        nonlocal score
        if ok:
            score += pts
        else:
            missing.append(why)

    award(all(h in text for h in HEADINGS), 20, "the five headings")
    n = len(res)
    ok_n = sum(1 for r in res.values() if not r["codes"])
    award(
        re.search(r"Visible pass: %d of %d\b" % (ok_n, n), text) is not None,
        10,
        "line 'Visible pass: N of M' matching your run",
    )
    mean = sum(r["steps"] for r in res.values()) / n
    m = re.search(r"Mean steps per case: (\d+\.\d)", text)
    award(
        bool(m) and abs(float(m.group(1)) - mean) <= 0.051,
        10,
        "line 'Mean steps per case: X.X' matching your run",
    )
    cats = desk.summarize(res)
    award(
        all(
            re.search(r"^%s: %d of %d$" % (c, cats[c][0], cats[c][1]), text, re.M)
            for c in CATS
        ),
        20,
        "one 'category: N of M' line per category",
    )
    sec = (
        text.split("## Failures and limits")[-1].split("\n## ")[0]
        if "## Failures and limits" in text
        else ""
    )
    ids = set(re.findall(r"\bv-[a-z]+-\d\d\b", sec)) & set(res)
    award(
        len(ids) >= 3 and len(re.findall(r"[.!?]", sec)) >= 3,
        20,
        "three real case ids and a few sentences under Failures and limits",
    )
    low = text.lower()
    award(
        len(text.split()) <= 450 and not any(b in low for b in BANNED),
        10,
        "at most 450 words and no hype words",
    )
    hand = (
        text.split("## Hand-off rules")[-1].split("\n## ")[0].lower()
        if "## Hand-off rules" in text
        else ""
    )
    disc = text.split("## Disclosure")[-1].lower() if "## Disclosure" in text else ""
    award(
        "refund" in hand
        and "person" in hand
        and cfg.get("disclosure", "~~").lower() in disc,
        10,
        "refund and person in the hand-off rules, and your disclosure sentence",
    )
    return score, missing


def capstone(base):
    """base = labs or solutions folder. Returns (visible, hidden, report) points."""
    base = Path(base)
    cfg = load_config(base / "lab-16-capstone-build")
    vis = visible_results(cfg)
    hid = hidden_results(cfg)
    rp = base / "lab-17-capstone-report" / "report.md"
    rep, missing = report_score(
        rp.read_text(encoding="utf-8") if rp.is_file() else "", vis, cfg
    )
    return pct(vis), pct(hid), rep, missing
