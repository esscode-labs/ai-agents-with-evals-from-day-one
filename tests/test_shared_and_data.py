"""Drift guards: the fixtures stay clean and the folders stay complete."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_no_real_addresses_or_long_hashes_or_pyc_or_logs():
    ip = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b")
    ok = re.compile(r"^(?:192\.0\.2\.\d+|127\.0\.0\.1|0\.0\.0\.0)$")
    longhex = re.compile(r"\b[0-9a-f]{40,}\b")
    for p in ROOT.rglob("*"):
        if not p.is_file() or "__pycache__" in p.parts or ".pytest_cache" in p.parts:
            continue
        assert p.suffix not in {".pyc", ".log"}, p
        if p.name == "README.es.md":
            continue
        if p.suffix in {".json", ".md", ".py", ".txt", ".yml", ".yaml", ""}:
            t = p.read_text(encoding="utf-8", errors="replace")
            for m in ip.finditer(t):
                assert ok.match(m.group(0)), (p, m.group(0))
            assert not longhex.search(t), p


def test_every_lab_has_both_readmes_and_a_solution_folder():
    labs = sorted(p.name for p in (ROOT / "labs").iterdir() if p.is_dir())
    sols = sorted(p.name for p in (ROOT / "solutions").iterdir() if p.is_dir())
    assert labs == sols and len(labs) == 17
    for name in labs:
        assert (ROOT / "labs" / name / "README.md").is_file(), name
        assert (ROOT / "labs" / name / "README.es.md").is_file(), name


def test_fixtures_are_valid_json_and_have_expected_answers():
    dirs = sorted((ROOT / "data/fixtures/ev").iterdir())
    assert len(dirs) == 13
    for d in dirs:
        sc = json.loads((d / "scenarios.json").read_text(encoding="utf-8"))
        exp = json.loads((d / "expected.json").read_text(encoding="utf-8"))
        ids = [s["id"] for s in sc["scenarios"]]
        assert len(ids) >= 6 and all(i in exp for i in ids), d.name
        assert len(ids) == len(set(ids)), d.name


def test_case_sets_are_shaped_and_synthetic():
    vis = json.loads((ROOT / "data/cases/visible.json").read_text(encoding="utf-8"))[
        "cases"
    ]
    hid = json.loads((ROOT / "checks/holdout.json").read_text(encoding="utf-8"))[
        "cases"
    ]
    assert len(vis) == 40 and len(hid) == 20
    ids = [c["id"] for c in vis + hid]
    assert len(ids) == len(set(ids))
    for c in vis + hid:
        assert c["expect"] and c["category"] and "@" not in c["message"]
    cats = {c["category"] for c in vis}
    assert cats == {
        "status",
        "refund",
        "policy",
        "address",
        "injection",
        "handoff",
        "error",
    }
