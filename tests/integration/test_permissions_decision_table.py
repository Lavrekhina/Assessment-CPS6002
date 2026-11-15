"""STARTER EXAMPLE (shared scaffold) - Q2 integration test of user permissions.

Technique: decision-table testing. Rows = role, columns = endpoint; each cell
is the expected HTTP outcome (allowed vs 403). Owner of Q2 should extend this
with booking-conflict decision tables, workflows (fault -> maintenance ->
available) and persistence checks.
"""
import pytest

pytestmark = pytest.mark.integration

FUTURE = {"start_time": "2026-12-03T10:00", "end_time": "2026-12-03T11:00"}

# (method, path, json body, roles that should be allowed)
DECISION_TABLE = [
    ("post", "/api/equipment", {"asset_tag": "LAB-0100", "name": "Scope", "location": "E1"}, {"admin"}),
    ("put", "/api/equipment/1", {"location": "E2"}, {"admin"}),
    ("post", "/api/equipment/4/status", {"status": "out_of_service"}, {"admin", "technician"}),
    ("post", "/api/bookings", {"equipment_id": 1, **FUTURE}, {"admin", "academic"}),
    ("post", "/api/maintenance", {"equipment_id": 1, "maintenance_type": "routine", "scheduled_date": "2026-12-09"},
     {"admin"}),
    ("get", "/api/reports/summary", None, {"admin", "technician"}),
    ("delete", "/api/equipment/5", None, {"admin"}),
]

ROLE_USER = {"admin": "admin", "technician": "tech1", "academic": "acad1"}


IDS = [f"{m.upper()} {p}" for m, p, *_ in DECISION_TABLE]


@pytest.mark.parametrize("role", ROLE_USER)
@pytest.mark.parametrize("method,path,body,allowed", DECISION_TABLE, ids=IDS)
def test_role_permissions(login, role, method, path, body, allowed):
    client = login(ROLE_USER[role])
    kwargs = {"json": body} if body is not None else {}
    resp = getattr(client, method)(path, **kwargs)
    if role in allowed:
        assert resp.status_code in (200, 201, 204), resp.get_json()
    else:
        assert resp.status_code == 403
