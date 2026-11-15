# Test Plan: LEMMS

## 1. Objectives
1. Verify every functional requirement (REQ-01…08) and its business rules.
2. Validate the system against non-functional targets (NFR-01…07).
3. Prioritise effort by risk (see risk-register.md) and re-prioritise as evidence comes in.
4. Find, investigate and fix defects, and protect each fix with a regression test.
5. Make an evidence-based release decision (release-decision.md).

## 2. Scope
**In scope:** service layer, REST API, HTML UI, persistence, security, performance, accessibility.
**Out of scope:** production deployment, email notifications, multi-site and timezone support. These are documented as residual risks.

## 3. Test levels, techniques and tools

| Area | Level | Techniques | Tools | Location | Owner |
|------|-------|-----------|-------|----------|-------|
| Q1 | Unit / component | BVA, equivalence partitioning, state transition, property-based, mocking the clock | pytest, hypothesis, coverage.py, mutmut | `tests/unit/` | A |
| Q2 | Functional / integration | Decision tables, use-case / workflow testing, negative testing, persistence checks | pytest + Flask test client | `tests/integration/` | B |
| Q3 | Exploratory / usability / a11y | Session-based exploratory charters, Nielsen heuristics, WCAG 2.2 AA, keyboard-only testing | Playwright, axe-core, manual | `tests/e2e/`, `docs/exploratory/` | C |
| Q4a | Security | STRIDE threat-based tests, SAST, dependency scanning | pytest, Bandit, pip-audit, (ZAP) | `tests/security/` | B |
| Q4b | Performance / reliability | Load experiments with hypotheses, concurrency tests, fault injection | Locust, pytest + threads | `tests/performance/`, `docs/experiments/` | C |
| Regression | All | Every fixed defect gets a `@pytest.mark.regression` test naming the DEF ID | pytest, CI on every PR | alongside the related tests | Whoever fixes it |

## 4. Entry and exit criteria
**Entry:** app runs from README instructions, smoke tests pass, CI green on `develop`.
**Exit (release):** all High risks have passing mitigating tests. No open critical or high defects. Branch coverage ≥85%. Mutation score ≥70% on `app/services`. Zero serious axe violations. Perf gate passes. Any remaining risks are accepted explicitly in release-decision.md.

## 5. Quality gates in CI (see `.github/workflows/ci.yml`)
Ruff lint → Bandit → pip-audit → tests on 3 Python versions with a coverage gate → E2E + axe → (nightly) mutation + performance with a p95 gate.
**Coverage ratchet:** gate starts at 60% (baseline from starter tests), goes up to 75% at M2 and 85% at M3. Each increase is its own commit, which is evidence of improvement over time.

## 6. Milestones (hand-in 11 Dec 2026, internal deadline 9 Dec)

| Milestone | Dates | Exit |
|-----------|-------|------|
| M1 Setup & plan | 15–21 Nov | Repo, CI green, everyone has run the app, risk register v1, each member's first PR merged |
| M2 Core testing | 22–30 Nov | Main test suites written, ≥2 defects per member logged and investigated, coverage gate at 75%, risk register v2 |
| M3 Advanced | 1–6 Dec | Mutation analysis, performance and reliability experiments, security testing, a11y audit, coverage gate at 85%, risk register v3 |
| M4 Report & release | 7–10 Dec | Release decision, report Parts A/B/C, evidence zip, submit by 10 Dec |

## 7. Defect management
GitHub Issues with the **Defect** template → label `defect` + severity → branch `fix/DEF-xxx-short-name` → failing test first → fix → PR reviewed by another member → regression test kept. Long investigations go in `docs/defects/DEF-xxx.md` (template provided).

## 8. Evidence
CI artifacts (JUnit, HTML test reports, coverage, Bandit, mutmut, Locust CSVs), issues, PRs with reviews, `docs/evidence/` for screenshots and logs. Every report claim should point to one of these.
