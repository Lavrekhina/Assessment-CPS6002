# Release Decision (M4)

**Status: DRAFT v2** for the team meeting on 8 Dec. Scores and defects as on `develop` at commit `c451bb5` (5 Dec 2026).

**Decision (proposed): GO WITH CONDITIONS for a supervised internal pilot. NO-GO for an internet-facing release until DEF-011 is fixed.**

Three of the six exit criteria are met. The core business rules are well protected: bookings, the status state machine and validation reach 90-100% mutation scores, and concurrent double booking (DEF-007) is fixed. The blocker for a public release is the open high-severity defect DEF-011: the login has no brute-force protection.

## Exit criteria (test-plan section 4)

| Exit criterion | Target | Actual | Evidence | Met? |
|---|---|---|---|---|
| High risks mitigated | all | R01 lowered 20 → 10 (DEF-007 fixed, 0/30 in EXP-02); R08 = 20 and R13 = 20 still open; R03 and R05 v3 pending | `risk-register.md` v3 | No |
| Open critical/high defects | 0 | 1 high open: DEF-011 (tracked by a strict xfail) | `defects/README.md`, `DEF-011.md` | No |
| Branch coverage | 85% or more | 90% (statement + branch), CI gate set to 85% | PR #69 CI run | Yes |
| Mutation score on `app/services` | 70% or more | 64% (66% excluding equivalent mutants); bookings 90%, status 100%, validation.py 98% | `evidence/mutation-services-analysis.md` | No |
| Serious axe violations | 0 | 0 WCAG violations of any impact across 14 page/role scenarios | `tests/e2e/test_accessibility.py`, accessibility audit | Yes |
| Perf p95 at 20 users | under 300 ms | 90 ms or less at 50 users with 1,005 items, 0 failures; nightly gate passes | `experiments/EXP-01-performance.md` | Yes |

Also relevant: no double bookings under concurrency (NFR-03) after the DEF-007 fix, 0 of 30 rounds (EXP-02).

## Residual risks accepted (with justification)

| Risk | Score | Accepted for the pilot because | Not accepted for |
|---|---|---|---|
| R08 / DEF-011 brute-force login | 20 | Pilot runs only inside the university network, with a small known user group; passwords are hashed with scrypt | Any internet-facing release |
| R13 AI-generated code defects | 20 | Every change is reviewed and tested; DEF-006, DEF-007 and DEF-008 were all caught before release | Skipping review on future changes |
| R14 tests give false confidence | 12 | The highest-risk modules (bookings, status, validation) were mutation-analysed and strengthened; the rest is lower risk | Claiming the 70% target was met |
| R09 partial writes on failure | 8 | Bookings are atomic (DEF-007 fix with rollback); other modules have no fault-injection test | |
| R11 accessibility | 8 | Automated axe checks and a keyboard-only journey passed; no screen-reader testing yet | |
| R12 usability (DEF-009, low) | 8 | Technical wording in one error message; no data impact | |
| DEF-012 wildcard search (low) | | `%` and `_` return all equipment: wrong results, but no data exposure or injection | |
| R10 capacity | 6 | Reads are fast; the server was never saturated, so maximum capacity is unknown and logins take 1-9 s in bursts | |

## Conditions / recommendations

1. **Before any internet-facing release:** fix DEF-011 (rate limiting, e.g. HTTP 429 after 5 failed logins) and remove the T01 strict xfail.
2. Done: DEF-008 closed in #75 (shared integer validation in bookings, faults and maintenance).
3. Fix DEF-012 (escape LIKE wildcards in search and the location filter) and DEF-009.
4. Next test work, by risk: mutation analysis of maintenance.py and equipment.py; fault-injection tests for R09; screen-reader testing for R11; a load test to saturation on a production server for R10.

## Sign-off

To be confirmed by all three members at the M4 meeting (8 Dec): Sofia, Melisa, Gadah.

If DEF-011 is fixed and merged before submission, this decision changes to **GO WITH CONDITIONS** for release generally, with conditions 3 and 4 remaining.
