"""Fault status lifecycle (REQ-03, BR-F3 / BR-F4) - previously untested (coverage gap, #14).

BR-F3: open -> in_progress -> resolved (open -> resolved also allowed); no reopening.
BR-F4: resolving requires resolution notes of at least 5 characters.
Technique: state-transition testing over every (from, to) pair, plus BVA on note length.
"""
import pytest

pytestmark = pytest.mark.integration

FAULT = {"equipment_id": 3, "description": "Print head clicks loudly", "severity": "low"}
ALLOWED = {("open", "in_progress"), ("open", "resolved"), ("in_progress", "resolved")}
STATES = ["open", "in_progress", "resolved"]


def _fault_in_state(as_academic, as_tech, state):
    fault_id = as_academic.post("/api/faults", json=FAULT).get_json()["id"]
    if state in ("in_progress", "resolved"):
        as_tech.patch(f"/api/faults/{fault_id}", json={"status": "in_progress"})
    if state == "resolved":
        as_tech.patch(f"/api/faults/{fault_id}", json={"status": "resolved", "resolution_notes": "Replaced belt"})
    return fault_id


@pytest.mark.parametrize("current", STATES)
@pytest.mark.parametrize("target", STATES)
def test_fault_status_transition_table(as_academic, as_tech, current, target):
    fault_id = _fault_in_state(as_academic, as_tech, current)
    body = {"status": target, "resolution_notes": "Replaced belt"}
    resp = as_tech.patch(f"/api/faults/{fault_id}", json=body)
    if (current, target) in ALLOWED:
        assert resp.status_code == 200, resp.get_json()
        assert resp.get_json()["status"] == target
        if target == "resolved":
            assert resp.get_json()["resolved_at"] is not None
    else:
        assert resp.status_code == 422
        assert resp.get_json()["error"]["details"]["rule"] == "BR-F3"


@pytest.mark.parametrize("notes, ok", [("", False), ("abcd", False), ("abcde", True)])
def test_resolution_notes_minimum_length(as_academic, as_tech, notes, ok):
    """BR-F4 boundary: 4 characters rejected, 5 accepted."""
    fault_id = _fault_in_state(as_academic, as_tech, "open")
    resp = as_tech.patch(f"/api/faults/{fault_id}", json={"status": "resolved", "resolution_notes": notes})
    assert resp.status_code == (200 if ok else 422)


def test_academic_cannot_update_fault(as_academic):
    fault_id = as_academic.post("/api/faults", json=FAULT).get_json()["id"]
    assert as_academic.patch(f"/api/faults/{fault_id}", json={"status": "in_progress"}).status_code == 403


def test_unknown_fault_returns_404(as_tech):
    assert as_tech.patch("/api/faults/9999", json={"status": "resolved"}).status_code == 404


def test_fault_list_filter_by_status(as_academic, as_tech):
    open_id = _fault_in_state(as_academic, as_tech, "open")
    done_id = _fault_in_state(as_academic, as_tech, "resolved")
    ids = [f["id"] for f in as_tech.get("/api/faults?status=open").get_json()]
    assert open_id in ids and done_id not in ids
    assert as_tech.get("/api/faults?status=broken").status_code == 422
