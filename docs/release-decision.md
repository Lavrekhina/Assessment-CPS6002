# Release Decision (M4)

**Status: DRAFT v3** for the team meeting on 8 Dec. Based on `develop` at commit `2bd474f` (8 Dec 2026): 370 tests passed, 0 failed, 0 expected failures.

**Decision (proposed): GO WITH CONDITIONS** for release on a single application server. **NO-GO** for a multi-worker or multi-server deployment until the login rate limiter uses shared storage.

Five of the six exit criteria are met. All 12 logged defects are closed, including the only high-severity security defect (DEF-011, brute-force login, fixed in #94). The core business rules are strongly protected: bookings, the status state machine and validation reach 90-100% mutation scores, and concurrent double booking (DEF-007) is fixed. The services mutation score now meets its 70% target (75.4%). The one criterion still not met is "high risks mitigated": R08 awaits re-scoring after the DEF-011 fix, and R13 (AI code defects) stays at 20 by design; both are accepted below with conditions.

## Exit criteria (test-plan section 4)

| Exit criterion | Target | Actual | Evidence | Met? |
|---|---|---|---|---|
| High risks mitigated | all | DEF-011 fixed, but R08 still scored 20 pending team reassessment; R13 (AI code defects) = 20 | `risk-register.md` v3 | No |
| Open critical/high defects | 0 | 0: all 12 defects closed (DEF-011 in #94) | `defects/README.md`, `DEF-011.md` | Yes |
| Branch coverage | 85% or more | 90% (statement + branch); 85% gate enforced on every PR | PR #69 CI, CI stage 2 | Yes |
| Mutation score on `app/services` | 70% or more | 75.4% (1,067 / 1,416); status 100%, maintenance 92%, bookings 90%, faults 72% | `evidence/mutation-services-analysis.md` | Yes |
| Serious axe violations | 0 | 0 WCAG violations of any impact across 14 page/role scenarios | `tests/e2e/test_accessibility.py`, accessibility audit | Yes |
| Perf p95 at 20 users | under 300 ms | 90 ms or less at 50 users with 1,005 items, 0 failures; nightly gate passes | `experiments/EXP-01-performance.md` | Yes |

Also relevant: no double bookings under concurrency (NFR-03), 0 of 30 rounds after the DEF-007 fix (EXP-02); API regression (Postman/Newman, 72 assertions) and security regression run in CI on every PR.

## Residual risks accepted (with justification)

| Risk | Score | Accepted because | Condition / not accepted for |
|---|---|---|---|
| R08 brute-force login | 20 (to re-score) | DEF-011 fixed: 429 after 5 failures, temporary 60 s restriction, 11 regression cases | The limiter is in memory: it does not protect across several workers or servers and resets on restart. Single-server deployment only |
| R13 AI-generated code defects | 20 | Every change is reviewed and tested; DEF-006, DEF-007, DEF-008 were caught before release | Skipping review on future changes |
| R14 tests give false confidence | 8 | Services mutation 75.4%; all killable survivors in status, bookings and maintenance killed | equipment.py (50%) and reports.py (33%) still weak |
| R09 partial writes on failure | 4 | Bookings atomic (DEF-007); fault-injection tests show a failed maintenance update leaves equipment unchanged | Fault reporting not fault-injected |
| R11 accessibility | 8 | Automated axe checks and a keyboard-only journey passed | No screen-reader testing yet |
| R10 capacity and login latency | 6 | Read endpoints fast; server never saturated | The DEF-011 lock is held during password hashing, so logins are processed one at a time; follow-up below |

## Conditions / recommendations

1. **Deployment:** one application server only, until rate-limit state moves to shared storage (database or cache).
2. **Login performance follow-up (Sofia):** hold the rate-limit lock only while reading and updating the counter, not during `check_password_hash`; re-measure login latency with EXP-01.
3. **R13:** keep the rule that every change is reviewed and tested before merge.
4. **Next test work, by risk:** mutation analysis of equipment.py and reports.py (R14); fault injection for fault reporting (R09); screen-reader testing (R11); a load test to saturation on a production server (R10).

## Open points for the meeting

- **R08 v3 score** after the DEF-011 fix (Gadah's risk): the fix lowers likelihood, but the single-server limitation remains.
- **R12** after the DEF-009 fix (Gadah's risk).
- Agree the decision and sign off.

## Sign-off

To be confirmed by all three members at the M4 meeting (8 Dec): Sofia, Melisa, Gadah.
