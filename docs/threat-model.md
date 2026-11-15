# Threat Model (STRIDE): owner Member B

**Assets:** user accounts, booking schedule integrity, equipment status (safety-relevant, since faulty kit must not be used), fault and maintenance records.
**Trust boundaries:** browser ↔ Flask app (HTTP), app ↔ SQLite file, role boundary (academic < technician < admin).
**Entry points:** `/login`, `/api/login`, every `/api/*` endpoint, HTML forms, query strings (`q`, `status`, `limit`, `offset`, `next`).

| ID | STRIDE | Threat | Entry point | Existing control | Test(s) to write | Result |
|----|--------|--------|-------------|------------------|------------------|--------|
| T01 | Spoofing | Password brute force / credential stuffing | `/api/login` | Hashed passwords, generic error | Repeated failed logins: is there lockout or rate limit? | |
| T02 | Spoofing | Session fixation | `/login` | `session.clear()` on login | Session cookie value changes after login | |
| T03 | Tampering | SQL injection in search / filters | `GET /api/equipment?q=` | Parameterised queries | Payloads like `' OR 1=1--`, `%`, `_` | |
| T04 | Tampering | Stored XSS in fault description / equipment name | `POST /api/faults` | Jinja autoescape | Submit `<script>` and check rendered HTML is escaped | |
| T05 | Tampering | CSRF on state-changing forms | HTML forms, `/api/*` | CSRF token on forms. API requires JSON | Cross-origin form post without token | |
| T06 | Repudiation | Actions not attributable | All writes | JSON logs with request ID and user ID | Verify log entries for writes include user_id | |
| T07 | Info disclosure | Stack traces / internal errors leaked | Malformed input | Generic 500 handler | Fuzz malformed JSON, huge numbers, wrong types | |
| T08 | Info disclosure | IDOR: view or cancel another user's booking | `/api/bookings/<id>/cancel` | Owner check | Academic A cancels Academic B's booking | |
| T09 | Info disclosure | Open redirect after login | `/login?next=` | Allows local paths only | `next=//evil.example`, `next=https://...` | |
| T10 | DoS | Unbounded queries | `limit`, `offset` | limit capped at 200 | `limit=999999`, `offset=-1`, non-numeric | |
| T11 | Elevation | Technician starts a task assigned to someone else | `/api/maintenance/<id>/start` | BR-M5 check | Decision table | |
| T12 | Elevation | Academic changes equipment status | `/api/equipment/<id>/status` | Permission matrix | Decision table | |

Tools: pytest security tests, Bandit (SAST, in CI), pip-audit (dependency CVEs, in CI), optional OWASP ZAP baseline scan against the running app.
