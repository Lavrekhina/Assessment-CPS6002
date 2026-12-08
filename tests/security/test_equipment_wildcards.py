"""DEF-012: Regression tests for literal equipment search."""

import pytest

from app.services.equipment import create_equipment, search_equipment

pytestmark = pytest.mark.security


@pytest.mark.parametrize("character", ["%", "_", "\\", "!", "!%", "!_"])
@pytest.mark.parametrize("field", ["name", "description", "location"])
def test_def012_literal_character_matching(app, character, field):
    """DEF-012: Match literal characters without unrelated results."""
    with app.app_context():
        data = {
            "asset_tag": "LAB-9999",
            "name": "Regression equipment",
            "description": "Regression description",
            "location": "Regression room",
        }
        data[field] = f"Regression{character}sample"
        item = create_equipment(data)

        if field == "location":
            results = search_equipment(location=character)
        else:
            results = search_equipment(query=character)

        assert {row["id"] for row in results} == {item["id"]}


def test_def012_normal_partial_search(as_admin):
    """DEF-012: Ordinary partial searches remain functional."""
    response = as_admin.get(
        "/api/equipment",
        query_string={"q": "Oscillo"},
    )
    assert response.status_code == 200
    results = response.get_json()
    assert results
    assert all("oscillo" in row["name"].lower() for row in results)
