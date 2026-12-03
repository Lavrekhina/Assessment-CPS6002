
"""Q3 accessibility audit – Issue #22.

Requirements: NFR-04, WCAG 2.2 AA.
Risk coverage: R11.
"""

import json
from urllib.parse import urlparse

import pytest

pytest.importorskip("playwright")

pytestmark = [pytest.mark.e2e, pytest.mark.a11y]

WCAG_TAGS = {
    "wcag2a",
    "wcag2aa",
    "wcag21a",
    "wcag21aa",
    "wcag22a",
    "wcag22aa",
}


@pytest.mark.parametrize(
    "username,path",
    [
        (None, "/login"),
        ("admin", "/"),
        ("admin", "/equipment"),
        ("admin", "/equipment/new"),
        ("admin", "/equipment/1"),
        ("admin", "/bookings"),
        ("admin", "/faults"),
        ("admin", "/maintenance"),
        ("admin", "/reports"),
        ("acad1", "/equipment/1"),
        ("acad1", "/bookings"),
        ("tech1", "/equipment/1"),
        ("tech1", "/faults"),
        ("tech1", "/maintenance"),
    ],
)
def test_wcag_accessibility(
    page, logged_in_page, live_server, username, path
):
    """Scan user-facing pages and role-specific interfaces."""

    axe_mod = pytest.importorskip(
        "axe_playwright_python.sync_playwright"
    )

    if username is not None:
        page = logged_in_page(username)

    response = page.goto(live_server + path)

    assert response is not None
    assert response.status == 200
    assert urlparse(page.url).path == path

    if username is None:
        assert page.get_by_label("Username").is_visible()

    results = axe_mod.Axe().run(page)
    report = results.response

    violations = [
        violation
        for violation in report["violations"]
        if WCAG_TAGS.intersection(violation.get("tags", []))
    ]

    summary = {
        "role": username or "unauthenticated",
        "page": path,
        "axe_version": report.get("testEngine", {}).get("version"),
        "total_violations": len(report["violations"]),
        "wcag_violations": len(violations),
        "violations": [
            {
                "rule": violation["id"],
                "impact": violation.get("impact"),
                "description": violation["description"],
                "help_url": violation["helpUrl"],
                "affected_elements": [
                    node["target"] for node in violation["nodes"]
                ],
            }
            for violation in violations
        ],
    }

    print(json.dumps(summary, indent=2))

    assert not violations, json.dumps(summary, indent=2)
