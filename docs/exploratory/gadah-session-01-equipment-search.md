# Exploratory Session 01 – Equipment Search

**Charter:** Explore the LEMMS equipment search functionality to assess whether users can locate equipment accurately using full names, partial names, different letter cases and invalid search terms. Investigate usability issues and unexpected behaviour.

**Tester:** Gadah Bengalha
**Date:** 19 November 2026
**Duration:** 45 minutes (planned)
**Session start time:** 11:48 GMT
**Session end time:** To be recorded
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

## Bugs raised
## Issues / usability concerns (Nielsen heuristic violated)
## Coverage achieved & what's left to explore
## Metrics: % time on test design and execution / bug investigation / setup
