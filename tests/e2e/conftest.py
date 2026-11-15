"""E2E fixtures: start the real app on a free port with a fresh seeded DB,
then drive it with Playwright. Skipped automatically if Playwright browsers
are not installed (run `playwright install chromium`)."""
import os
import secrets
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


@pytest.fixture(scope="session")
def e2e_password():
    return secrets.token_urlsafe(12)


@pytest.fixture(scope="session")
def live_server(e2e_password):
    port = _free_port()
    tmp = tempfile.mkdtemp()
    env = {
        **os.environ,
        "LAB_DATABASE": os.path.join(tmp, "e2e.sqlite"),
        "LAB_SEED_PASSWORD": e2e_password,
        "LAB_SECRET_KEY": secrets.token_hex(16),
    }
    subprocess.run([sys.executable, "-m", "flask", "--app", "app", "seed-db"], cwd=ROOT, env=env, check=True)
    proc = subprocess.Popen(
        [sys.executable, "-m", "flask", "--app", "app", "run", "--port", str(port)],
        cwd=ROOT, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    base = f"http://127.0.0.1:{port}"
    for _ in range(50):
        try:
            urllib.request.urlopen(base + "/health", timeout=1)  # noqa: S310 - local test server
            break
        except OSError:
            time.sleep(0.2)
    yield base
    proc.terminate()
    proc.wait(timeout=10)


@pytest.fixture
def logged_in_page(page, live_server, e2e_password):
    def _login(username="admin"):
        page.goto(live_server + "/login")
        page.get_by_label("Username").fill(username)
        page.get_by_label("Password").fill(e2e_password)
        page.get_by_role("button", name="Log in").click()
        return page

    return _login
