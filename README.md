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
Use `python -m pytest` rather than plain `pytest`: it always runs the active virtual environment's pytest, even if your shell has cached another one (zsh does this when you activate and install on the same line).
```bash
python -m pytest                         # unit + integration + security + smoke (e2e excluded)
python -m pytest -m unit                 # one level only (unit | integration | security | regression)
python -m pytest --cov=app --cov-branch --cov-report=html    # coverage -> htmlcov/index.html
playwright install chromium && python -m pytest tests/e2e -m e2e   # browser + accessibility
mutmut run && mutmut results             # mutation testing (about 2 min)
ruff check . && bandit -c pyproject.toml -r app && pip-audit -r requirements.txt
```

API regression with Postman/Newman (needs Node.js and a running seeded server, see Quick start):
```bash
npx newman run postman/lemms.postman_collection.json -e postman/lemms.postman_environment.json \
    --env-var "password=$LAB_SEED_PASSWORD"
```
The environment file stores no password; it is passed in at run time.

Experiments (run against a live server, see each script's docstring):
`scripts/exp01_performance.py` (Locust, EXP-01), `scripts/exp02_concurrent_bookings.py` (EXP-02),
`scripts/exp03_login_burst.py` (EXP-03). Results and write-ups are in `docs/experiments/`.

## Repository layout
```
app/                 application (services/ hold the business rules)
tests/unit           Q1 unit, property-based and mutation-driven tests        (Sofia)
tests/integration    Q2 functional/integration tests                          (Melisa; contract tests by Sofia)
tests/reliability    Q4 concurrency regression (DEF-007)                      (Sofia)
tests/security       Q4 STRIDE security tests and DEF-011/012 regressions     (Gadah)
tests/e2e            Q3 Playwright journeys + axe accessibility               (Gadah)
tests/performance    Q4 Locust load test                                      (Sofia)
postman/             Q2 Postman API collection, run by Newman in CI           (Melisa)
docs/                requirements, test plan, risk register, traceability, threat model,
                     defects (DEF-001..012), exploratory sessions, experiments (EXP-01..03),
                     evidence, release decision, reflection log, AI usage log
.github/workflows    6-stage CI pipeline (static analysis, tests on Python 3.11-3.13, E2E + axe,
                     Postman/Newman API, nightly mutation, nightly performance)
scripts/             experiments, bulk data seeding, perf gate, GitHub setup
```

## Team workflow
See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/team-plan.md](docs/team-plan.md).

## Release
See [docs/release-decision.md](docs/release-decision.md) for the release decision, exit criteria and accepted residual risks.

## AI use
The initial scaffold and parts of the tests and documentation were generated with AI assistance. Every use is recorded, with how it was reviewed, in [docs/ai-usage-log.md](docs/ai-usage-log.md). The team is responsible for reviewing and validating all of it.
