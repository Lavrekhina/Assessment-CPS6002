"""Regression tests for booking filter validation."""

import pytest


@pytest.mark.regression
def test_booking_filter_rejects_invalid_unicode_digit(as_academic):
    """DEF-006, REQ-08: malformed equipment filter must not cause HTTP 500."""

    response = as_academic.get(
        "/api/bookings",
        query_string={"equipment_id": "\u00b2"},
    )

    assert response.status_code == 422
    assert response.is_json

    body = response.get_json()

    assert body["error"]["code"] == "validation_error"
    assert isinstance(body["error"]["message"], str)
    assert body["error"]["message"].strip()
    assert "traceback" not in response.get_data(as_text=True).lower()


@pytest.mark.regression
def test_booking_filter_rejects_non_numeric_value(as_academic):
    """DEF-006, REQ-08: non-numeric filters must be rejected."""

    response = as_academic.get(
        "/api/bookings",
        query_string={"equipment_id": "abc"},
    )

    assert response.status_code == 422
    assert response.is_json
    assert response.get_json()["error"]["code"] == "validation_error"
