"""Q3 cross-browser end-to-end user journeys (Issue #21)."""

from datetime import datetime, timedelta

import pytest

pytest.importorskip("playwright")

from playwright.sync_api import expect

pytestmark = pytest.mark.e2e


def test_academic_book_and_cancel(logged_in_page, live_server):
    """Academic user books equipment and cancels their booking."""
    page = logged_in_page("acad1")

    start = datetime.now() + timedelta(days=7)
    end = start + timedelta(hours=1)

    page.goto(live_server + "/equipment/1")

    page.locator("#start_time").fill(
        start.strftime("%Y-%m-%dT%H:%M")
    )
    page.locator("#end_time").fill(
        end.strftime("%Y-%m-%dT%H:%M")
    )
    page.locator("#purpose").fill("Q3 automated booking test")

    page.get_by_role("button", name="Book", exact=True).click()

    page.goto(live_server + "/bookings")

    booking = page.get_by_role("row").filter(
        has_text="LAB-0001"
    )

    expect(booking).to_have_count(1)
    expect(booking).to_be_visible()

    booking.get_by_role("button", name="Cancel").click()

    expect(booking).to_have_count(0)


def test_academic_report_fault(
    logged_in_page, live_server, browser_name
):
    """Academic user reports a fault and verifies its appearance."""
    page = logged_in_page("acad1")

    description = (
        f"Q3 automated fault report using {browser_name}"
    )

    page.goto(live_server + "/equipment/2")

    page.locator("#severity").select_option(index=0)
    page.locator("#fault-description").fill(description)

    page.get_by_role(
        "button", name="Report fault", exact=True
    ).click()

    page.goto(live_server + "/equipment/2")

    expect(
        page.get_by_text(description, exact=False)
    ).to_be_visible()

def test_technician_complete_maintenance(
    logged_in_page, live_server, browser_name
):
    """Administrator schedules maintenance and technician completes it."""
    page = logged_in_page("admin")

    browser_offsets = {
        "chromium": 10,
        "firefox": 11,
        "webkit": 12,
    }

    scheduled_date = (
        datetime.now()
        + timedelta(days=browser_offsets[browser_name])
    ).strftime("%Y-%m-%d")

    page.goto(live_server + "/maintenance")

    page.locator("#m-eq").select_option(
        label="LAB-0003 3D Printer"
    )
    page.locator("#m-type").select_option(index=0)
    page.locator("#m-date").fill(scheduled_date)
    page.locator("#m-tech").select_option(
        label="Tom Technician"
    )

    page.get_by_role(
        "button", name="Schedule", exact=True
    ).click()

    task = page.get_by_role("row").filter(
        has_text="LAB-0003"
    ).filter(has_text=scheduled_date)

    expect(task).to_have_count(1)
    expect(task.get_by_role(
        "cell", name="scheduled", exact=True
    )).to_be_visible()

    page.context.clear_cookies()
    page = logged_in_page("tech1")

    page.goto(live_server + "/maintenance")

    expect(task).to_be_visible()

    task.get_by_role(
        "button", name="Start", exact=True
    ).click()

    expect(task.get_by_role(
        "cell", name="in progress", exact=True
    )).to_be_visible()

    task.get_by_role(
        "button", name="Complete", exact=True
    ).click()

    expect(task.get_by_role(
        "cell", name="completed", exact=True
    )).to_be_visible()

    expect(task.get_by_role(
        "button", name="Complete", exact=True
    )).to_have_count(0)

def test_admin_add_equipment(
    logged_in_page, live_server, browser_name
):
    """Administrator adds equipment and verifies its appearance."""
    page = logged_in_page("admin")

    asset_tags = {
        "chromium": "LAB-9001",
        "firefox": "LAB-9002",
        "webkit": "LAB-9003",
    }

    asset_tag = asset_tags[browser_name]
    equipment_name = f"Q3 Test Equipment {browser_name}"

    page.goto(live_server + "/equipment/new")

    page.locator("#asset_tag").fill(asset_tag)
    page.locator("#name").fill(equipment_name)
    page.locator("#location").fill("Test Laboratory")
    page.locator("#description").fill(
        "Equipment created during Q3 cross-browser testing."
    )

    page.get_by_role(
        "button", name="Save", exact=True
    ).click()

    page.goto(live_server + "/equipment")

    expect(
        page.get_by_text(equipment_name, exact=True)
    ).to_be_visible()

    expect(
        page.get_by_text(asset_tag, exact=True)
    ).to_be_visible()
