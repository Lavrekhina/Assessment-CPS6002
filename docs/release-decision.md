# Release Decision (M4)

**Status: FINAL** (8 Dec 2026). Decided by Sofia as release owner; the team was informed in the group chat. Based on `develop` at commit `8c1851b`: 400 tests passed, 0 failed, 0 expected failures (also reproduced from a fresh clone).

**Decision: GO WITH CONDITIONS** for release on a single application server. **NO-GO** for a multi-worker or multi-server deployment until the login rate limiter uses shared storage.

Five of the six exit criteria are fully met and the sixth is partly met. All 12 logged defects are closed, including the only high-severity security defect (DEF-011, brute-force login, fixed in #94). The core business rules are strongly protected: bookings, the status state machine and validation reach 90-100% mutation scores, and concurrent double booking (DEF-007) is fixed. The services mutation score now meets its 70% target (75.4%). "High risks mitigated" is partly met: R08 fell from 20 to 12 after the DEF-011 fix and is no longer high, but R13 (AI code defects) stays at 20 by design. R13 is mitigated by review and testing, not removed, so it is accepted below with a condition.

## Exit criteria (test-plan section 4)

| Exit criterion | Target | Actual | Evidence | Met? |
|---|---|---|---|---|
| High risks mitigated | all | R08 20 → 12 after DEF-011 fix; R12 8 → 4; only R13 (AI code defects) stays high (20), mitigated by review + tests | `risk-register.md` v3 (8 Dec revisions) | Partly |
| Open critical/high defects | 0 | 0: all 12 defects closed (DEF-011 in #94) | `defects/README.md`, `DEF-011.md` | Yes |
| Branch coverage | 85% or more | 90% (statement + branch); 85% gate enforced on every PR | PR #69 CI, CI stage 2 | Yes |
| Mutation score on `app/services` | 70% or more | 75.4% (1,067 / 1,416); status 100%, maintenance 92%, bookings 90%, faults 72% | `evidence/mutation-services-analysis.md` | Yes |
| Serious axe violations | 0 | 0 WCAG violations of any impact across 14 page/role scenarios | `tests/e2e/test_accessibility.py`, accessibility audit | Yes |
| Perf p95 at 20 users | under 300 ms | 90 ms or less at 50 users with 1,005 items, 0 failures; nightly gate passes | `experiments/EXP-01-performance.md` | Yes |

Also relevant: no double bookings under concurrency (NFR-03), 0 of 30 rounds after the DEF-007 fix (EXP-02); API regression (Postman/Newman, 72 assertions) and security regression run in CI on every PR.

## Residual risks accepted (with justification)

| Risk | Score | Accepted because | Condition / not accepted for |
|---|---|---|---|
| R08 brute-force login | 12 | DEF-011 fixed: 429 after 5 failures, temporary 60 s restriction, 11 regression cases | The limiter is in memory: it does not protect across several workers or servers and resets on restart. Single-server deployment only |
| R13 AI-generated code defects | 20 | Every change is reviewed and tested; DEF-006, DEF-007, DEF-008 were caught before release | Skipping review on future changes |
| R14 tests give false confidence | 8 | Services mutation 75.4%; all killable survivors in status, bookings and maintenance killed | equipment.py (50%) and reports.py (33%) still weak |
| R09 partial writes on failure | 4 | Bookings atomic (DEF-007); fault-injection tests show a failed maintenance update leaves equipment unchanged | Fault reporting not fault-injected |
| R11 accessibility | 8 | Automated axe checks and a keyboard-only journey passed | No screen-reader testing yet |
| R10 capacity and login latency | 6 | Read endpoints fast; login burst p95 1,256 → 413 ms after the lock fix (EXP-03) | Server never saturated, so maximum capacity unknown |

## Conditions / recommendations

1. **Deployment:** one application server only, until rate-limit state moves to shared storage (database or cache).
2. Done: login rate-limit lock no longer held during password hashing (EXP-03: p95 1,256 → 413 ms for 20 simultaneous logins).
3. **R13:** keep the rule that every change is reviewed and tested before merge.
4. **Next test work, by risk:** mutation analysis of equipment.py and reports.py (R14); fault injection for fault reporting (R09); screen-reader testing (R11); a load test to saturation on a production server (R10).

## Decision record

- **8 Dec:** the M4 meeting did not take place. As release owner, Sofia made the decision on the evidence above and re-scored R08 and R12 (risk owner Gadah informed; see the risk-register revision log).
- The team was informed in the group chat on 8 Dec.

## Sign-off

| Role | Name | Date |
|---|---|---|
| Release owner (decision) | Sofia | 8 Dec 2026 |
| Team informed | Melisa, Gadah | 8 Dec 2026 (group chat) |
