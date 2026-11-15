# LEMMS: Laboratory Equipment & Maintenance Management System

CPS6002 Software Testing & QA, Assessment 2 (group project). The application is the **system under test**. The focus of this repository is the testing workflow and its evidence.

[![CI](../../actions/workflows/ci.yml/badge.svg)](../../actions/workflows/ci.yml)

## Features
Equipment inventory (CRUD + search) · bookings with conflict prevention · fault reporting · maintenance scheduling, technician assignment and overdue detection · equipment status state machine · role-based access (admin / technician / academic) · reports · SQLite persistence, validation and consistent JSON errors · structured JSON logging with request IDs.

JSON API under `/api/*` and an accessible HTML UI at `/`.

## Quick start
Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt

export LAB_SEED_PASSWORD=pick-a-local-password   # Windows PowerShell: $env:LAB_SEED_PASSWORD="..."
flask --app app seed-db              # creates instance/lemms.sqlite with synthetic data
flask --app app run --debug          # http://127.0.0.1:5000
```
Demo users (synthetic): `admin`, `tech1`, `tech2`, `acad1`, `acad2`. They all use the password you set in `LAB_SEED_PASSWORD`. No passwords are stored in the repository.

## Running tests
```bash
pytest                                   # unit + integration + security + smoke (e2e excluded)
pytest -m unit                           # one level only (unit | integration | security | regression)
pytest --cov=app --cov-branch --cov-report=html    # coverage -> htmlcov/index.html
playwright install chromium && pytest tests/e2e -m e2e   # browser + accessibility
mutmut run && mutmut results             # mutation testing
ruff check . && bandit -c pyproject.toml -r app && pip-audit -r requirements.txt
```
Performance: see `tests/performance/locustfile.py`.

## Repository layout
```
app/                 application (services/ hold the business rules)
tests/unit           Q1 unit/component             (Member A)
tests/integration    Q2 functional/integration     (Member B)
tests/security       Q4 security                   (Member B)
tests/e2e            Q3 Playwright + axe           (Member C)
tests/performance    Q4 Locust                     (Member C)
docs/                requirements, test plan, risk register, traceability, threat model,
                     defects, exploratory sessions, experiments, release decision, AI log
.github/workflows    5-stage CI pipeline
scripts/             GitHub setup, perf gate
```

## Team workflow
See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/team-plan.md](docs/team-plan.md).

## AI use
Initial scaffold generated with AI assistance and documented in [docs/ai-usage-log.md](docs/ai-usage-log.md). The team is responsible for reviewing and validating all of it.
