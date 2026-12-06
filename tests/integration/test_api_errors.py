"""Integration tests for consistent API error responses."""

import pytest


@pytest.mark.parametrize(
    "scenario, expected_status, expected_code",
    [
        ("unauthenticated", 401, "unauthenticated"),
        ("forbidden", 403, "forbidden"),
        ("not_found", 404, "not_found"),
        ("conflict", 409, "conflict"),
        ("validation", 422, "validation_error"),
    ],
)
def test_api_error_format(
    client, as_academic, as_tech,
    scenario, expected_status, expected_code
):
    """Verify consistent JSON error responses across API failures."""

    booking = {
        "equipment_id": 1,
        "start_time": "2026-12-05T10:00",
        "end_time": "2026-12-05T12:00",
    }

    if scenario == "unauthenticated":
        response = client.get("/api/bookings")

    elif scenario == "forbidden":
        response = as_tech.post("/api/bookings", json=booking)

    elif scenario == "not_found":
        response = as_academic.get("/api/equipment/999999")

    elif scenario == "conflict":
        first = as_academic.post("/api/bookings", json=booking)
        assert first.status_code == 201

        response = as_academic.post("/api/bookings", json=booking)

    elif scenario == "validation":
        response = as_academic.post("/api/bookings", json={})

    assert response.status_code == expected_status
    assert response.is_json

    body = response.get_json()

    assert "error" in body
    assert isinstance(body["error"], dict)
    assert body["error"]["code"] == expected_code
    assert isinstance(body["error"]["message"], str)
    assert body["error"]["message"].strip()

    # Internal debugging information must not be exposed.
    assert "traceback" not in response.get_data(as_text=True).lower()



