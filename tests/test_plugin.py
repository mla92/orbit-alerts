from airframe.testing import LocalRuntime


def test_check_threshold_returns_points_above_limit():
    runtime = LocalRuntime(metrics={"cpu": [40, 85, 91, 60]})
    assert runtime.call("check_threshold", metric="cpu", limit=80) == [85, 91]


def test_check_threshold_with_unknown_metric():
    assert LocalRuntime().call("check_threshold", metric="nope", limit=1) == []


def test_escalate_creates_a_ticket():
    runtime = LocalRuntime()
    ticket_id = runtime.call("escalate", title="CPU is high", details="91 percent")
    assert ticket_id == "T-1"
    assert runtime.tickets.tickets[0]["title"] == "CPU is high"
