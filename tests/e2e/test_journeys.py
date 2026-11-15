"""STARTER EXAMPLE (shared scaffold) - Q3 end-to-end and accessibility tests.

Owner of Q3 should add user journeys for each role (book equipment, report a
fault, technician completes maintenance), run axe on every page, and keep
exploratory-testing session notes in docs/exploratory/.
"""
import pytest

pytest.importorskip("playwright")

pytestmark = pytest.mark.e2e


def test_login_and_see_dashboard(logged_in_page, live_server):
    page = logged_in_page("admin")
    assert page.get_by_role("heading", name="Dashboard").is_visible()


@pytest.mark.a11y
@pytest.mark.parametrize("path", ["/login", "/equipment", "/equipment/1", "/maintenance", "/reports"])
def test_pages_have_no_serious_axe_violations(logged_in_page, live_server, path):
    axe_mod = pytest.importorskip("axe_playwright_python.sync_playwright")
    page = logged_in_page("admin")
    page.goto(live_server + path)
    results = axe_mod.Axe().run(page)
    serious = [v for v in results.response["violations"] if v["impact"] in ("serious", "critical")]
    assert not serious, "\n".join(f"{v['id']}: {v['help']}" for v in serious)
