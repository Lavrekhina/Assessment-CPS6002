# Exploratory Session 01 – Equipment Search

**Charter:** Explore the LEMMS equipment search functionality to assess whether users can locate equipment accurately using full names, partial names, different letter cases and invalid search terms. Investigate usability issues and unexpected behaviour.

**Tester:** Gadah Bengalha
**Date:** 19 November 2026
**Duration:** 49 minutes (actual)
**Session end time:** 12:37 GMT
**Session status:** Completed
**Session status:** In progress
**Build/commit:** 15d61f0766852cb5c7aab18df7b37d22b7e58143
**Role used:** Admin
**Browser:** Safari (macOS)

## Session notes (timestamped)
| Time | Action / observation | Bug? | Question? |
|------|----------------------|------|-----------|
| 11:50 | Q3-EXP-001: Searched "Oscilloscope" with status "Any". Expected one matching record (LAB-0001, Room E101, available). Actual: one correct record returned. PASS. Evidence: Q3-EXP-001-Full-Name-Search.png | No | No |
| 11:53 | Q3-EXP-002: Searched "Oscillo" with status "Any". Expected one matching record: Oscilloscope (LAB-0001, Room E101, available). Actual: One correct matching record returned. PASS. Evidence: Q3-EXP-002-Partial-Name-Search.png | No | No |
| 11:56 | Q3-EXP-003: Searched "oscilloscope" (lowercase) with status "Any". Expected one matching record despite different capitalisation: Oscilloscope (LAB-0001, Room E101, available). Actual: One correct matching record returned. PASS. Evidence: Q3-EXP-003-Case-Insensitive-Search.png | No | No |
| 12:01 | Q3-EXP-004: Searched "XYZNONEXISTENT999" with status "Any". Expected zero matching records and a clear no-results message. Actual: 0 item(s) displayed with "No equipment matches your search." PASS. Evidence: Q3-EXP-004-Invalid-Search.png | No | No |
| 12:03 | Q3-EXP-005: Submitted an empty search field with status "Any". Expected all five equipment records to be displayed. Actual: all five records (LAB-0001 to LAB-0005) displayed correctly without errors. PASS. Evidence: Q3-EXP-005-Empty-Search.png | No | No |
| 12:05 | Q3-EXP-006: Searched for equipment tag "LAB-0001" with status "Any". Expected one matching record: Oscilloscope (LAB-0001, Room E101, available). Actual: exactly one correct matching record displayed. PASS. Evidence: Q3-EXP-006-Equipment-Tag-Search.png | No | No |
| 12:06 | Q3-EXP-007: Applied the "available" status filter with an empty search field. Expected all five available equipment records (LAB-0001 to LAB-0005) to appear. Actual: all five records displayed with "available" status. PASS. Evidence: Q3-EXP-007-Available-Status-Filter.png | No | No |
| 12:09 | Q3-EXP-008: Applied the "booked" status filter with an empty search field. Expected zero matching records because all five existing equipment records were marked "available". Actual: 0 item(s) displayed with the message "No equipment matches your search." PASS. Evidence: Q3-EXP-008-Booked-Status-Filter.png | No | No |
| 12:10 | Q3-EXP-009: Applied the "under maintenance" status filter with an empty search field. Expected zero matching records because all five existing equipment records were marked "available". Actual: 0 item(s) displayed with the message "No equipment matches your search." PASS. Evidence: Q3-EXP-009-Under-Maintenance-Filter.png | No | No |
| 12:13 | Q3-EXP-010: Applied the "out of service" status filter with an empty search field. Expected zero matching records because all five existing equipment records were marked "available". Actual: 0 item(s) displayed with the message "No equipment matches your search." PASS. Evidence: Q3-EXP-010-Out-of-Service-Filter.png | No | No |
| 12:19 | Q3-EXP-011: Searched "Oscilloscope" with the "available" status filter selected. Expected exactly one matching equipment record (LAB-0001, Room E101, available). Actual: One correct matching record displayed. PASS. Evidence: Q3-EXP-011-Combined-Search-Available.png | No | No |
| 12:25 | Q3-EXP-012: Searched for "  Oscilloscope  " with two leading and two trailing spaces and status "Any". Expected the system to ignore surrounding whitespace and return the matching Oscilloscope record (LAB-0001, Room E101, available). Actual: One correct matching record displayed. PASS. Evidence: Q3-EXP-012-Whitespace-Search.png | No | No |







## Bugs raised
## Issues / usability concerns (Nielsen heuristic violated)
## Coverage achieved & what's left to explore
## Metrics: % time on test design and execution / bug investigation / setup
