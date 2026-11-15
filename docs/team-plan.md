# Team Plan and Task Allocation

70% of the mark is individual, so **each member owns a distinct testing stream** with their own test files, defects, experiments and report section. Shared work is labelled `shared` in issues.

| | Member A | Member B | Member C |
|---|---|---|---|
| **Stream** | Q1 Unit & component + mutation analysis + CI quality gates | Q2 Functional & integration + security & threat analysis | Q3 Exploratory, usability & accessibility + Q4 performance, reliability & observability |
| **Owns folders** | `tests/unit/`, `.github/workflows/`, mutmut config | `tests/integration/`, `tests/security/`, `docs/threat-model.md` | `tests/e2e/`, `tests/performance/`, `docs/exploratory/`, `docs/experiments/` |
| **Risks owned** | R02, R04, R06, R14 | R01, R03, R05, R07, R08 | R09, R10, R11, R12 |
| **Advanced items** | Systematic mutation analysis, advanced CI pipeline, coverage ratchet | Threat analysis (STRIDE) and security testing | Performance and reliability experiments, observability-driven root-cause analysis |
| **Reviews PRs from** | B | C | A |

## Individual tasks (each becomes a GitHub issue, see `scripts/setup_github.sh`)

### Member A: Q1 unit/component, mutation, CI
1. Unit tests for `validation.py`: EP + BVA on string lengths (0, 1, max, max+1), asset-tag format, date parsing.
2. Unit tests for `bookings.intervals_overlap` and `validate_booking_window`: BVA at 29/30 min, 168h/168h+1min, start == now, touching intervals.
3. Unit tests for `maintenance.is_overdue` with the injected clock (yesterday, today, tomorrow, completed).
4. Property-based tests (hypothesis), e.g. overlap is symmetric, and a non-overlapping schedule never raises.
5. Run mutmut, classify surviving mutants (equivalent vs test gap), add tests, re-run, report score before/after.
6. Own CI: raise the coverage gate (60 → 75 → 85), add any extra quality checks, protect `main`.
7. Log and investigate ≥2 defects with root cause and regression tests.

### Member B: Q2 functional/integration + security
1. Booking decision table: equipment status × overlap × role × time validity → expected code (201/403/409/422).
2. Workflow tests: critical fault → out_of_service → booking rejected → maintenance start/complete → available → booking accepted.
3. Persistence and data-integrity checks: data survives app restart. FK cascade on delete. Delete blocked with upcoming bookings.
4. Error-handling contract: every error returns `{error:{code,message}}`, no stack traces leaked.
5. Turn every threat T01–T12 in `docs/threat-model.md` into tests. Record failures as defects.
6. Review Bandit and pip-audit results, and optionally run an OWASP ZAP baseline scan.
7. Log and investigate ≥2 defects with root cause and regression tests.

### Member C: Q3 exploratory/usability/a11y + Q4 perf/reliability
1. Write 3+ exploratory charters (one per role), run timed sessions, record notes in `docs/exploratory/`.
2. Playwright journeys: academic books and cancels, academic reports a fault, technician completes maintenance, admin adds equipment. Run on chromium, firefox and webkit for compatibility.
3. axe scans on all pages, keyboard-only walkthrough, error-message usability review (Nielsen heuristics).
4. Performance experiments: hypothesis → Locust runs at 5 / 20 / 50 users and 100 / 1,000 / 10,000 equipment rows → interpret p50/p95.
5. Reliability: concurrent booking requests for the same slot (threads). Does a double booking happen? Investigate using the JSON logs and request IDs (observability).
6. Log and investigate ≥2 defects with root cause and regression tests.

## Shared tasks (everyone, labelled `shared`)
- Review and sign off requirements and risk register v1 (M1).
- Re-score the risk register at M2 and M3, with a revision-log entry each time (adaptive risk modelling).
- Code-review each other's PRs (rota above). Review comments are marked evidence.
- Keep `docs/ai-usage-log.md` up to date whenever you use AI tools.
- Release decision meeting (M4): fill in `docs/release-decision.md`.
- Report Part A (~900 words): split sections 1–6 across members.
- Each member writes their own Part B section (~700 words each). Write this yourself, since it's individually assessed.
