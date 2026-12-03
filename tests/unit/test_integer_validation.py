"""Unit tests for shared integer validation introduced for DEF-008."""

import pytest

from app.errors import ValidationError
from app.validation import validate_int

pytestmark = pytest.mark.unit


@pytest.mark.parametrize("value", [1, "1", 1.0])
def test_validate_int_accepts_valid_values(value):
    result = validate_int(value, "equipment_id")

    assert result == 1
    assert type(result) is int


@pytest.mark.parametrize(
    "value", [1.9, True, False, "abc", None, ""]
)
def test_validate_int_rejects_invalid_values(value):
    with pytest.raises(ValidationError) as exc:
        validate_int(value, "equipment_id")

    assert exc.value.message == "equipment_id must be an integer."
    assert exc.value.details == {"field": "equipment_id"}
