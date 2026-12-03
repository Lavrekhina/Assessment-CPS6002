# Q4 – SAST and Dependency Vulnerability Review

## 1. Review Overview

- Tester: Gadah Bengalha
- Assessment: CPS6002 Assessment 2
- GitHub issue: #19
- Requirement: NFR-01
- Review date: 2 December 2026
- CI workflow: #85
- Scan date: 1 December 2026
- Branch scanned: develop
- Commit scanned: 7931531
- Tools: Bandit and pip-audit

## 2. Testing Methodology

The existing GitHub Actions security checks were reviewed
to evaluate application source code and third-party
dependency security.

The review included inspection of CI execution logs,
the original Bandit JSON report and manual source-code
inspection of a suppressed security check.

## 3. Bandit Static Analysis Results

| Metric | Result |
|---|---|
| Lines of code scanned | 1266 |
| High severity findings | 0 |
| Medium severity findings | 0 |
| Low severity findings | 0 |
| Scan errors | 0 |
| Skipped security checks | 1 |
| CI status | Passed |

Bandit reported no unsuppressed security findings.
However, one skipped check was identified in
app/services/equipment.py and required manual investigation.

## 4. Manual Investigation of B608

- File: app/services/equipment.py
- Function: update_equipment()
- Relevant lines: 50–74
- Suppression location: line 68
- Classification: Potential SQL injection

Bandit B608 identifies potentially unsafe SQL statement
construction involving dynamically constructed strings.

Manual inspection established that:

- SQL column names originate from predefined dictionary keys.
- User-supplied values undergo input validation.
- SQL values are represented using parameter placeholders.
- Values and equipment identifiers are passed separately
  to db.execute().

The dynamic SQL construction therefore uses a fixed
allow-list of column names rather than accepting arbitrary
column names from user input.

The suppression is considered justified for the reviewed
query. No SQL injection vulnerability was identified
through this manual inspection.

This conclusion applies only to the inspected function
and does not establish application-wide protection.

## 5. Dependency Vulnerability Review

The pip-audit CI step examined dependencies associated
with requirements.txt.

The output reported:

    No known vulnerabilities found

No known dependency vulnerabilities were reported at
the time of scanning.

However, dependency vulnerability databases are updated
regularly. A successful audit does not guarantee that
dependencies are free from undiscovered vulnerabilities.

Continued automated dependency auditing is recommended.

## 6. Critical Evaluation

Bandit and pip-audit provide complementary security
assurance. Bandit examines Python source code for
potentially insecure patterns, while pip-audit identifies
known vulnerabilities in third-party dependencies.

Neither tool establishes that application-specific
business logic and security controls operate correctly.

This limitation was demonstrated during STRIDE testing
under issue #18. Despite the successful static analysis
and dependency checks, behavioural testing identified
missing detected brute-force protection on the API
login endpoint, recorded under defect #64.

This demonstrates the importance of combining static
analysis, dependency auditing, manual code inspection
and automated behavioural security testing.

## 7. Evidence Register

| Evidence | Description |
|---|---|
| Q4-SAST-001-CI-Baseline.png | CI execution evidence |
| Q4-SAST-002-Bandit-Results.png | Bandit scan results |
| Q4-SAST-003-Pip-Audit-Results.png | Dependency audit results |
| Q4-SAST-004-B608-Manual-Code-Review.png | Manual SQL security investigation |
| bandit.json | Original machine-generated Bandit report |

CI workflow:
https://github.com/Lavrekhina/Assessment-CPS6002/actions/runs/46724635629

## 8. Limitations

- The review represents a specific source-code revision
  and point in time.
- Static analysis cannot detect every security weakness.
- Dependency auditing relies on known vulnerability data.
- Suppressed checks require continued manual review.
- The downloaded artifact contains Bandit results only;
  pip-audit results were verified through CI logs.
- Production infrastructure was not assessed.
- Dynamic application security scanning is outside
  the scope of this completed review.

## 9. Recommendations

- Continue running Bandit and pip-audit within CI.
- Periodically review security suppressions.
- Re-audit dependencies following version changes.
- Combine static analysis with behavioural security tests.
- Investigate and remediate outstanding defect #64.
- Consider an OWASP ZAP baseline scan for additional
  dynamic security assurance.

## 10. Conclusion

The reviewed CI run reported no unsuppressed Bandit
findings and no known dependency vulnerabilities.

The single skipped Bandit check was manually investigated
and its suppression was considered justified for the
specific SQL query.

Although these results provide positive security evidence,
they do not establish complete application security.
Outstanding behavioural security risks must continue
to be tracked and investigated.