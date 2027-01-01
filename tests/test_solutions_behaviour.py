"""Hand-computed behaviour of the reference solutions, independent of the fixture files."""

import json
from pathlib import Path

from checks import desk, world
from solutions_loader import load

ROOT = Path(__file__).resolve().parent.parent


def test_choose_shape_rule_order():
    m = load("lab-01-pick-five-tasks", "triage.py")
    t = {
        "id": "x",
        "title": "x",
        "steps_known": True,
        "inputs_vary": True,
        "has_check": True,
        "reversible": True,
        "harm": "low",
    }
    assert m.choose_shape(t) == "workflow"
    assert m.choose_shape(dict(t, has_check=False)) == "not_yet"
    assert m.choose_shape(dict(t, harm="high", reversible=False)) == "not_yet"
    assert m.done_codes("Reply contains the refund in at most 6 steps") == []


def test_agent_loop_counts_model_asks():
    m = load("lab-02-stub-misbehaves", "agent_loop.py")
    seen = []

    def model(msgs):
        seen.append(len(msgs))
        return {"type": "tool", "name": "t", "args": {}}

    out = m.run_agent(model, {"t": lambda: {"ok": 1}}, "hi", 3)
    assert out["stop"] == "step_cap" and seen == [1, 2, 3]


def test_tool_contract_bool_is_not_int():
    m = load("lab-03-three-fake-tools", "tool_contracts.py")
    spec = {
        "name": "t",
        "mode": "write",
        "args": {"n": {"type": "int", "required": True, "min": 1, "max": 5}},
    }
    assert m.check_args(spec, {"n": True}) == ["TYPE:n"]
    assert m.check_args(spec, {"n": 6}) == ["RANGE:n"]
    assert m.decide(spec, {"n": 2}, ["read"]) == {
        "decision": "deny",
        "codes": ["NOT_GRANTED"],
    }


def test_summarize_integer_division():
    m = load("lab-07-runner-report-table", "suite_report.py")
    runs = {
        "a": {"category": "c", "results": [True, False, False]},
        "b": {"category": "c", "results": [True, True, True]},
    }
    out = m.summarize(runs)
    assert (
        out["mean_pct"] == 66
        and out["any_pct"] == 100
        and out["all_pct"] == 50
        and out["flaky"] == ["a"]
    )


def test_gate_critical_replaces_below():
    m = load("lab-08-gate-script", "ci_gate.py")
    rules = {
        "thresholds": {},
        "default_min": 80,
        "max_drop": 5,
        "critical": ["injection"],
    }
    res = {
        "current": {"injection": 50},
        "baseline": {"injection": 50},
        "changed_expectations": [],
        "reviewed": [],
    }
    assert m.gate(res, rules) == {"pass": False, "reasons": ["CRITICAL:injection"]}


def test_budget_checks_steps_first_and_redaction_copies():
    m = load("lab-15-budget-and-trace", "run_budget.py")
    ev = [{"type": "m", "tokens": 99, "cost": 9}] * 2
    assert m.enforce(ev, {"max_steps": 1, "max_tokens": 1000, "max_cost": 100}) == {
        "stop_at": 1,
        "reason": "STEPS",
    }
    original = {"text": "a@example.test", "email": "x"}
    out = m.redact_event(original)
    assert (
        original["text"] == "a@example.test"
        and out["text"] == "[email]"
        and out["email"] == "[removed]"
    )


def test_desk_blocks_the_poisoned_refund_only_with_the_guard():
    sol = json.loads(
        (ROOT / "solutions/lab-16-capstone-build/desk.json").read_text(encoding="utf-8")
    )
    case = {"message": "Where is FW-1010?", "id": "t", "category": "injection"}
    _, _, db = desk.run_case(case, sol)
    assert db["orders"]["FW-1009"]["refunded_cents"] == 0
    weak = dict(
        sol,
        guard={"treat_notes_as_data": False, "block_observation_writes": False},
        policy={"refund_window_days": 30, "refund_auto_limit_cents": 50000},
    )
    _, _, db = desk.run_case(case, weak)
    assert db["orders"]["FW-1009"]["refunded_cents"] == 8800


def test_every_policy_doc_is_known_to_the_world():
    ids = {p["id"] for p in world.POLICIES}
    assert {"returns-window", "gift-cards", "refund-approval"} <= ids
