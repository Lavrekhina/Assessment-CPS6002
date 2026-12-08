# STRIDE Security Testing – Findings and Evaluation

## 1. Testing Overview

- Tester: Gadah Bengalha
- Assessment: CPS6002 Assessment 2
- Scope: Q4 – Security Testing
- GitHub issue: #18
- Requirement: NFR-01
- Associated risks: R03, R07, R08
- Test environment: macOS, Python 3.11.18
- Testing framework: pytest
- Branch: test/18-security-threats

## 2. Testing Methodology

Security tests were derived from the 12 threats identified
in docs/threat-model.md using the STRIDE framework.

The investigation combined automated security testing,
boundary value analysis, decision-table testing, negative
testing and manual source-code inspection.

Tests used isolated test data to avoid modifying the
application's operational database.

## 3. Execution Results

| Metric | Result |
|---|---|
| STRIDE threats investigated | 12/12 |
| New automated test cases | 32 |
| Existing baseline tests | 4 |
| Total tests executed | 36 |
| Passed | 35 |
| Failed | 1 |
| Pass rate | 97.2% |
| Execution time | 0.58 seconds |
| Ruff validation | Passed |

Execution command:

    python -m pytest tests/security/ -v

Detailed threat-level results are recorded in
docs/threat-model.md.

## 4. Security Defect Investigation

### Q4-SEC-001 – Missing Brute-Force Protection

- Threat: T01
- GitHub defect: #64
- Classification: Spoofing
- Weakness classification: CWE-307
- Status: Unresolved

Twenty consecutive unsuccessful authentication attempts
were submitted to the API login endpoint using a
controlled test account.

All twenty requests returned HTTP 401. No HTTP 429 or
423 response was observed.

Manual inspection of app/auth.py and app/api.py found
no application-level rate-limiting or failed-attempt
tracking mechanism in the inspected authentication code.

This creates a residual risk of repeated password
guessing and credential-stuffing attempts.

### Recommended Remediation

Introduce server-side authentication rate limiting,
temporary throttling and monitoring of repeated
authentication failures.

Retain the failing automated test as regression
evidence and repeat the investigation following
remediation.

## 5. Access Control and Data Integrity

The T08, T11 and T12 investigations extended access
control testing beyond HTTP response validation.

The tests also checked whether rejected requests left
booking, maintenance and equipment records unchanged.

This provides stronger evidence that the tested
authorisation controls protect application data
integrity.

## 6. Limitations

- Passing tests do not establish that the application
  is free from security vulnerabilities.
- Testing was limited to selected STRIDE scenarios
  within an isolated local environment.
- Production infrastructure and external security
  controls were not assessed.
- The T01 test detects specific rate-limiting or
  lockout response codes and does not measure every
  possible authentication defence.
- Pagination testing verifies record limits rather
  than resistance to sustained denial-of-service attacks.
- Static analysis and dependency vulnerability
  assessment are addressed separately under issue #19.

## 7. Conclusion

All twelve identified STRIDE threats were investigated
through automated security testing.

The combined security suite achieved a 97.2% pass rate.
However, the unresolved authentication weakness
identified in T01 demonstrates that a high pass rate
does not establish complete security.

Defect #64 remains an open residual risk and requires
remediation and regression testing before the affected
control can be considered verified.
## Follow-up investigation – 3 December 2026

Following peer review of PR #65, the security tests were
strengthened and the combined security suite was re-executed.

| Metric | Updated result |
|---|---|
| Total tests | 36 |
| Passed | 33 |
| Failed | 2 |
| Expected failures (XFAIL) | 1 |
| Actual pass rate | 91.7% |
| Execution time | 0.62 seconds |

### DEF-011 (#64) – Brute-force protection

T01 is now marked as a strict expected failure. The
underlying absence of detected rate limiting or account
lockout remains unresolved. An unexpected pass will fail
the test suite until the marker is reviewed.

Evidence: `DEF-011-xfail.txt`.

### DEF-012 (#76) – SQL wildcard handling

The strengthened T03 tests confirmed that searches using
percentage and underscore characters returned all five
seeded equipment records rather than an empty list.

The root cause was identified in
`app/services/equipment.py`, lines 95–98, where user input
is incorporated into a SQL LIKE pattern without escaping
wildcard characters.

Parameter binding remains in use. This finding demonstrates
incorrect wildcard handling rather than confirmed SQL
injection or unauthorised data access.

The response status, response type and data integrity
assertions passed before the search-result assertion failed.

Evidence:

- `DEF-012-before.txt`
- `DEF-012-root-cause.txt`
- `DEF-012-seed-data.txt`
- `updated-security-results.txt`

### Revised evaluation

The reduction in pass rate reflects stronger test assertions,
rather than a demonstrated deterioration in application code.
Both defects remain open. Remediation and subsequent regression
testing are required before the associated risks can be
considered resolved.

The original results above are retained as historical evidence.

## 4 December 2026 — Peer review follow-up

Following Sofia's review of PR #65, the original T03
wildcard test retains its response and data-integrity checks.
A separate parameterised regression test,
test_t03_wildcards_are_literal, records DEF-012 (#76)
using strict XFAIL for both % and _.

### Verification results

- Targeted T03 tests: 5 passed, 2 xfailed, 27 deselected.
- Security suite: 35 passed, 3 xfailed in 0.63 seconds.
- Post-merge regression: 321 passed, 3 xfailed,
  24 deselected in 2.93 seconds.
- Ruff: all checks passed.

### Evidence

- DEF-012-split-regression.txt
- updated-strict-xfail-results.txt
- post-merge-strict-xfail-results.txt

DEF-011 and DEF-012 remain open. T03 remains a partial
pass because literal wildcard handling is not yet correct.
DEF-012 remediation will be undertaken in a separate PR,
including the location filter and normal-search regression
checks, as agreed with Sofia.

## 6 December 2026 — DEF-011 remediation and regression verification

DEF-011 (#64) was locally remediated through a shared authentication rate limiter in app/auth.py. Five failed login attempts trigger a temporary 60-second restriction, with subsequent attempts returning HTTP 429. Successful authentication resets the failure counter.

### Verification results

| Test scope | Local result |
|---|---|
| Extended DEF-011 regression | 11 passed in 0.24 seconds |
| Original T01 without XFAIL | 1 passed in 0.12 seconds |
| Security suite | 47 passed, 2 xfailed in 0.81 seconds |
| Default regression suite | 346 passed, 24 deselected, 2 xfailed in 3.22 seconds |
| Ruff | All checks passed |
| Unexpected failures | 0 |

The extended regression tests cover the restriction threshold, expiry, successful-login counter reset, username isolation, malformed credentials, application-instance isolation and shared protection between API and browser login routes.

The original T01 strict XFAIL marker was removed after remediation. Its original assertions were retained and the test passed normally.

### Critical evaluation and residual risk

The results demonstrate improved brute-force protection under the tested local conditions. However, the in-memory implementation does not provide shared protection across multiple production workers or persist across server restarts. Temporary username restrictions may also introduce account availability risks.

R08 remains at 20 pending team reassessment. DEF-011 is locally remediated but remains pending CI verification and peer review.

The two remaining strict XFAIL cases relate to DEF-012 (#76), which remains unresolved and requires separate remediation. The 24 deselected tests were not verified by the default regression run.

Historical findings and pre-remediation results are retained above.

## 6 December 2026 — DEF-012 remediation

DEF-012 (#76) was remediated on the separate branch
`fix/76-wildcard-search`.

The original extended regression suite reproduced six
failures across name, description and location searches.
The failing tests were committed in `0fb416b` before
implementing the correction.

A shared SQLite LIKE escaping helper was introduced,
using `!` as the explicit escape character while retaining
parameterised queries and ordinary substring matching.

### Verification results

- Before remediation: 6 failed, 4 passed.
- After remediation: 10 passed in 0.23 seconds.
- Expanded regression: 19 passed in 0.29 seconds.
- Original T03 regression: 2 passed in 0.16 seconds.
- Full security suite: 56 passed, 1 xfailed in 0.91 seconds.
- Full default regression: 355 passed, 24 deselected,
  1 xfailed in 3.46 seconds.
- Ruff and Git whitespace checks passed.

The DEF-012 strict XFAIL marker was removed without
weakening the original assertions. T03 now passes locally.

The remaining expected failure relates to DEF-011 (#64),
whose remediation is being handled separately in PR #94.

### Critical evaluation

The correction addresses incorrect wildcard matching,
not a confirmed SQL injection vulnerability.

The expanded tests cover literal percentage, underscore,
backslash and escape-character sequences across three
equipment fields, alongside ordinary partial searching.

Asset-tag-specific matching and combined search filters
were not independently exercised by the new tests.
The default regression suite excludes 24 tests.

R07 remains provisionally at 5 pending team reassessment.
DEF-012 is locally remediated, with CI and peer review
still required before official closure.
