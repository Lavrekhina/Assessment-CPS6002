"""STARTER EXAMPLE (shared scaffold) - Q4 performance/load test with Locust.

Run against a seeded local server:
    LAB_SEED_PASSWORD=... locust -f tests/performance/locustfile.py --host http://127.0.0.1:5000 \
        --headless -u 20 -r 5 -t 1m --csv reports/perf

The performance owner should define hypotheses and thresholds first (e.g.
"p95 of GET /api/equipment < 200 ms at 20 users"), run repeated experiments,
and record results in docs/experiments/.
"""
import os
import random

from locust import HttpUser, between, task

PASSWORD = os.environ.get("LAB_SEED_PASSWORD", "")


class AcademicUser(HttpUser):
    wait_time = between(0.5, 2)

    def on_start(self):
        username = random.choice(["acad1", "acad2"])  # noqa: S311 - not security sensitive
        self.client.post("/api/login", json={"username": username, "password": PASSWORD})

    @task(5)
    def browse_equipment(self):
        self.client.get("/api/equipment")

    @task(3)
    def search(self):
        term = random.choice(["scope", "LAB-00", "printer"])  # noqa: S311 - not security sensitive
        self.client.get("/api/equipment", params={"q": term}, name="/api/equipment?q")

    @task(1)
    def my_bookings(self):
        self.client.get("/api/bookings")
