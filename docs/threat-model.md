# Threat Model (STRIDE): owner Member B

**Assets:** user accounts, booking schedule integrity, equipment status (safety-relevant, since faulty kit must not be used), fault and maintenance records.
**Trust boundaries:** browser ↔ Flask app (HTTP), app ↔ SQLite file, role boundary (academic < technician < admin).
**Entry points:** `/login`, `/api/login`, every `/api/*` endpoint, HTML forms, query strings (`q`, `status`, `limit`, `offset`, `next`).

| ID | STRIDE | Threat | Entry point | Existing control | Test(s) to write | Result |
|----|--------|--------|-------------|------------------|------------------|--------|
| T01 | Spoofing | Password brute force / credential stuffing | `/api/login` | Hashed passwords, generic error | Repeated failed logins: is there lockout or rate limit? | PASS (local, 6 Dec 2026) - Previously XFAIL: 20 failed attempts returned HTTP 401 without throttling. DEF-011 (#64) now has a five-failure threshold and a 60-second restriction with HTTP 429. All 11 targeted regression cases passed. Original T01 passes without XFAIL. CI and peer review pending; in-memory protection leaves residual deployment risk. |
| T02 | Spoofing | Session fixation | `/login` | `session.clear()` on login | Session cookie value changes after login | PASS – Session fixation checks passed under the tested conditions. |
| T03 | Tampering | SQL injection in search / filters | `GET /api/equipment?q=` | Parameterised queries | Payloads like `' OR 1=1--`, `%`, `_` | PASS locally - SQL injection and wildcard data-integrity checks passed. Both original literal wildcard regressions and 19 extended regression cases passed after DEF-012 remediation (#76). CI and peer review pending. |
| T04 | Tampering | Stored XSS in fault description / equipment name | `POST /api/faults` | Jinja autoescape | Submit `<script>` and check rendered HTML is escaped | PASS – Stored XSS checks passed for the tested inputs. |
| T05 | Tampering | CSRF on state-changing forms | HTML forms, `/api/*` | CSRF token on forms. API requires JSON | Cross-origin form post without token | PASS – Tested CSRF protection scenarios passed. |
| T06 | Repudiation | Actions not attributable | All writes | JSON logs with request ID and user ID | Verify log entries for writes include user_id | PASS – Automated audit logging checks passed. |
| T07 | Info disclosure | Stack traces / internal errors leaked | Malformed input | Generic 500 handler | Fuzz malformed JSON, huge numbers, wrong types | PASS – Tested malformed inputs did not expose internal errors. |
| T08 | Info disclosure | IDOR: view or cancel another user's booking | `/api/bookings/<id>/cancel` | Owner check | Academic A cancels Academic B's booking | PASS – Unauthorised booking cancellation rejected; booking remained unchanged. |
| T09 | Info disclosure | Open redirect after login | `/login?next=` | Allows local paths only | `next=//evil.example`, `next=https://...` | PASS – Tested external redirects rejected and legitimate local redirect permitted. All 3 cases passed. |
| T10 | DoS | Unbounded queries | `limit`, `offset` | limit capped at 200 | `limit=999999`, `offset=-1`, non-numeric | PASS – Pagination limit, negative offset and invalid input checks passed. All 4 cases passed. |
| T11 | Elevation | Technician starts a task assigned to someone else | `/api/maintenance/<id>/start` | BR-M5 check | Decision table | PASS – Maintenance permissions enforced according to BR-M5 in all 4 tested decision-table cases. |
| T12 | Elevation | Academic changes equipment status | `/api/equipment/<id>/status` | Permission matrix | Decision table | PASS – Equipment status permissions enforced; unauthorised modification rejected. All 3 cases passed. |

Tools: pytest security tests, Bandit (SAST, in CI), pip-audit (dependency CVEs, in CI), optional OWASP ZAP baseline scan against the running app.