from src.core.mas_lab import demonstrate, run_network
import pytest

def test_messages_and_negotiation():
    r = run_network("conflict")
    assert len(r["messages"]) == 36
    assert r["history"][-1]["spread"] < r["history"][0]["spread"]
    assert all(m["sender"] != m["receiver"] for m in r["messages"])

def test_sensitivity_threshold():
    r = demonstrate("sensitivity", 0.01)
    assert r["decision_changed"]
    assert r["score_delta"] == pytest.approx(0.01 / 3)

def test_peer_reorganization():
    r = run_network("agent_failure")
    assert len(r["history"][0]["active"]) == 3
    assert len(r["history"][1]["active"]) == 2
    assert all(m["sender"] != "Prediction" and m["receiver"] != "Prediction" for m in r["messages"] if m["round"] >= 2)

def test_feedback_adaptation():
    r = demonstrate("adaptation")
    assert r["baseline"]["changes"]
    assert r["baseline"]["collective"] < r["comparison"]["collective"]
    assert all(a["trust"] < 1 for a in r["baseline"]["agents"])

def test_deterministic_and_invalid_input():
    assert run_network("agreement") == run_network("agreement")
    with pytest.raises(ValueError):
        run_network("unknown")
    with pytest.raises(ValueError):
        run_network("agreement", float("nan"))
