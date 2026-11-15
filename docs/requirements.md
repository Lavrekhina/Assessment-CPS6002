# Requirements Specification

IDs here are used everywhere else: risk register, traceability matrix, test names, issues and commits.

| ID | Area | Requirement | Business rules / acceptance criteria |
|----|------|-------------|--------------------------------------|
| REQ-01 | Equipment inventory | Create, view, update, delete and search equipment records | Asset tag `LAB-` + 4 digits, unique. Name 1–100 chars, location 1–100, description ≤500. Equipment can't be deleted while it has upcoming active bookings. Search by name/tag/description, status, location. Limit capped at 200. |
| REQ-02 | Booking | Authorised users book equipment; conflicting reservations prevented | BR-B1 start < end · BR-B2 not in past · BR-B3 30 min ≤ duration ≤ 168 h · BR-B4 equipment must be available/booked · BR-B5 no overlap (touching allowed) · BR-B6 only owner/admin cancels, not past bookings |
| REQ-03 | Fault reporting | Any user reports a fault with details | BR-F1 description 10–1000 chars, severity low/medium/high/critical · BR-F2 critical fault sets equipment out_of_service · BR-F3 open→in_progress→resolved, no reopen · BR-F4 resolution notes ≥5 chars |
| REQ-04 | Maintenance | Schedule maintenance, assign technicians, identify overdue | BR-M1 date not in past · BR-M2 assignee must be technician · BR-M3 scheduled→in_progress→completed, updates equipment status · BR-M4 overdue = date < today and not completed · BR-M5 only assigned technician/admin progresses |
| REQ-05 | Equipment status | Controlled status transitions | See `app/services/status.py` transition table (available, booked, under_maintenance, out_of_service) |
| REQ-06 | User roles | Role-based permissions | Permission matrix in `app/auth.py` `PERMISSIONS` (admin, technician, academic) |
| REQ-07 | Reporting | Availability, outstanding faults, maintenance activity summaries | Counts per status and severity, availability %, overdue count. Admin and technician only |
| REQ-08 | Data management | Persistence, validation, error handling | SQLite with FK constraints. Consistent JSON errors `{error:{code,message,details}}` with 401/403/404/409/422. No stack traces leaked |

## Non-functional requirements

| ID | Quality attribute | Target (testable) |
|----|-------------------|-------------------|
| NFR-01 | Security | No high-severity Bandit findings. OWASP Top-10 relevant threats tested (see threat-model.md). Passwords hashed. CSRF protection on forms |
| NFR-02 | Performance | p95 response < 300 ms for read endpoints at 20 concurrent users; error rate < 1% |
| NFR-03 | Reliability / integrity | No double-booking under concurrent requests. Failed operations leave no partial writes |
| NFR-04 | Accessibility | WCAG 2.2 AA: zero serious/critical axe violations on key pages, full keyboard operation |
| NFR-05 | Compatibility | Tests pass on Python 3.11, 3.12 and 3.13 (CI matrix). UI works in Chromium, Firefox, WebKit |
| NFR-06 | Maintainability | Ruff clean. Branch coverage ≥85%. Mutation score ≥70% on `app/services` |
| NFR-07 | Observability | Every request logged as JSON with request ID, status, duration |
