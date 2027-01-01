"""python -m checks lab-NN        check one lab (your files in labs/)
python -m checks all              check every lab
python -m checks capstone         score the capstone: visible set, held-out set, report
python -m checks lab-NN --solutions / all --solutions / capstone --solutions   check the reference solutions"""

import sys

from . import labs, scorer
from .lib import ROOT, Fail


def lab_dir(lab, solutions):
    base = ROOT / ("solutions" if solutions else "labs")
    for p in sorted(base.iterdir()):
        if p.is_dir() and p.name.startswith(lab + "-"):
            return p
    raise Fail(f"no folder for {lab} in {base.name}/", "check the lab number")


def run_one(lab, solutions):
    try:
        d = lab_dir(lab, solutions)
        labs.CHECKS[lab](d)
    except Fail as e:
        print(f"FAIL {lab}: {e}")
        if e.hint:
            print(f"     hint: {e.hint}")
        return False
    print(f"PASS {lab}")
    return True


def run_capstone(solutions):
    try:
        vis, hid, rep, missing = scorer.capstone(ROOT / ("solutions" if solutions else "labs"))
    except Fail as e:
        print(f"FAIL capstone: {e}")
        print(f"     hint: {e.hint}")
        return False
    print(f"visible set {vis}/100, held-out set {hid}/100, report {rep}/100")
    if (vis, hid, rep) != (100, 100, 100):
        print("FAIL capstone: not 100/100/100")
        if missing:
            print("     report missing: " + "; ".join(missing))
        return False
    print("PASS capstone")
    return True


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    solutions = "--solutions" in args
    args = [a for a in args if a != "--solutions"]
    if len(args) != 1 or (args[0] not in ("all", "capstone") and args[0] not in labs.CHECKS):
        print(__doc__)
        return 2
    if args[0] == "capstone":
        return 0 if run_capstone(solutions) else 1
    names = list(labs.CHECKS) if args[0] == "all" else [args[0]]
    results = [run_one(n, solutions) for n in names]
    if len(names) > 1:
        print(f"{sum(results)} of {len(results)} passed")
    return 0 if all(results) else 1
