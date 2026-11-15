#!/usr/bin/env bash
# One-off GitHub setup: labels, milestones, the team's task issues and branch protection.
#
# Prereqs: GitHub CLI installed and logged in (`gh auth login`), run from the repo root
# AFTER the repo has been pushed to GitHub (see README "GitHub setup").
#
# Usage:  ./scripts/setup_github.sh
# Optional: assign issues by passing GitHub usernames:
#         ./scripts/setup_github.sh <memberA> <memberB> <memberC>
set -euo pipefail

A="${1:-}"; B="${2:-}"; C="${3:-}"
REPO="$(gh repo view --json nameWithOwner -q .nameWithOwner)"
echo "Setting up $REPO"

assign() { [ -n "$1" ] && echo "--assignee $1" || true; }

# ---------- labels ----------
label() { gh label create "$1" --color "$2" --description "$3" --force >/dev/null; }
label defect          d73a4a "Confirmed or suspected defect"
label needs-triage    fbca04 "Not yet triaged"
label test-task       0e8a16 "Planned testing activity"
label requirement     1d76db "Requirement or dev task"
label shared          5319e7 "Group (shared) work"
label "stream:A"      c2e0c6 "Member A - unit, mutation, CI"
label "stream:B"      bfdadc "Member B - integration, security"
label "stream:C"      fef2c0 "Member C - exploratory, a11y, perf, reliability"
label "sev:critical"  b60205 ""; label "sev:high" d93f0b ""; label "sev:medium" fbca04 ""; label "sev:low" c5def5 ""
label regression      000000 "Has a regression test"

# ---------- milestones ----------
ms() { gh api "repos/$REPO/milestones" -f title="$1" -f due_on="$2" -f description="$3" >/dev/null 2>&1 || true; }
ms "M1 Setup & plan"     "2026-11-21T23:59:00Z" "Repo, CI green, risk register v1, first PR each"
ms "M2 Core testing"     "2026-11-30T23:59:00Z" "Main suites, >=2 defects each, coverage gate 75%"
ms "M3 Advanced"         "2026-12-06T23:59:00Z" "Mutation, perf, security, a11y, coverage 85%"
ms "M4 Report & release" "2026-12-10T23:59:00Z" "Release decision, report, zip, submit"

issue() { # title, body, labels, milestone, assignee
  # shellcheck disable=SC2046
  gh issue create --title "$1" --body "$2" --label "$3" --milestone "$4" $(assign "$5") >/dev/null
  echo "  + $1"
}

echo "Creating shared issues"
issue "Review AI-generated application code" "Each member reviews the services in their stream line by line, records problems in docs/ai-usage-log.md and raises defects. Evidence for the 'generated code is reviewed and validated' criterion." "shared" "M1 Setup & plan" ""
issue "Everyone runs the app and tests locally" "Follow README from a clean clone; fix any reproducibility gaps. Each member comments with their OS and Python version and the result." "shared" "M1 Setup & plan" ""
issue "Agree requirements & risk register v1" "Review docs/requirements.md and docs/risk-register.md, adjust scores, sign off." "shared" "M1 Setup & plan" ""
issue "Risk register v2 re-score (adaptive)" "Re-score using defects, coverage and early results. Add revision-log rows with evidence." "shared" "M2 Core testing" ""
issue "Risk register v3 re-score (adaptive)" "Re-score using mutation, perf and security results." "shared" "M3 Advanced" ""
issue "Release decision" "Complete docs/release-decision.md with evidence." "shared" "M4 Report & release" ""
issue "Report Part A (group, ~900 words)" "Split sections 1-6. Reference repo artefacts." "shared" "M4 Report & release" ""
issue "Prepare submission ZIP + PDF" "ZIP: source, tests, CI config, reports, defect records, evidence. PDF separate. Check no secrets." "shared" "M4 Report & release" ""

echo "Creating Member A issues"
issue "Q1: Unit tests for validation.py (EP + BVA)" "String lengths 0/1/max/max+1, asset tag format partitions, date parsing. REQ-01, REQ-08." "test-task,stream:A" "M2 Core testing" "$A"
issue "Q1: Unit tests for booking window & overlap (BVA)" "29/30 min, 168h/168h+1m, start==now, touching intervals. REQ-02, R02." "test-task,stream:A" "M2 Core testing" "$A"
issue "Q1: Unit tests for is_overdue with injected clock" "Yesterday/today/tomorrow/completed. REQ-04, R06." "test-task,stream:A" "M2 Core testing" "$A"
issue "Q1: Property-based tests with hypothesis" "Overlap symmetry, non-overlapping schedules never conflict." "test-task,stream:A" "M2 Core testing" "$A"
issue "Q1: Mutation analysis with mutmut" "Baseline score, classify survivors, add tests, re-run, report before/after. R14." "test-task,stream:A" "M3 Advanced" "$A"
issue "CI: protect main + raise coverage gate 60->75->85" "Ratchet COVERAGE_MIN in ci.yml at M2 and M3." "test-task,stream:A" "M3 Advanced" "$A"

echo "Creating Member B issues"
issue "Q2: Booking decision table tests" "Status x overlap x role x time validity -> 201/403/409/422. REQ-02, R01." "test-task,stream:B" "M2 Core testing" "$B"
issue "Q2: End-to-end workflow integration tests" "Critical fault -> out_of_service -> booking rejected -> maintenance -> available. REQ-03/04/05, R05." "test-task,stream:B" "M2 Core testing" "$B"
issue "Q2: Persistence, integrity & error contract tests" "Restart persistence, FK cascade, delete blocked, JSON error shape, no stack traces. REQ-08." "test-task,stream:B" "M2 Core testing" "$B"
issue "Q4: Security tests for threats T01-T12" "Implement docs/threat-model.md rows as tests; raise defects. NFR-01, R03, R07, R08." "test-task,stream:B" "M3 Advanced" "$B"
issue "Q4: SAST/dependency review (+ optional ZAP)" "Interpret Bandit & pip-audit output; optional ZAP baseline." "test-task,stream:B" "M3 Advanced" "$B"

echo "Creating Member C issues"
issue "Q3: Exploratory testing charters (one per role)" "3+ timed sessions, notes in docs/exploratory/. R12." "test-task,stream:C" "M2 Core testing" "$C"
issue "Q3: Playwright user journeys (cross-browser)" "Book/cancel, report fault, complete maintenance, add equipment; chromium/firefox/webkit. NFR-05." "test-task,stream:C" "M2 Core testing" "$C"
issue "Q3: Accessibility audit (axe + keyboard)" "axe on all pages, keyboard-only walkthrough, WCAG 2.2 AA. NFR-04, R11." "test-task,stream:C" "M2 Core testing" "$C"
issue "Q4: Performance experiments with Locust" "Hypotheses, 5/20/50 users x 100/1k/10k rows, >=3 runs. NFR-02, R10." "test-task,stream:C" "M3 Advanced" "$C"
issue "Q4: Concurrency & reliability experiments + log-based RCA" "Parallel bookings of the same slot; investigate with JSON logs/request IDs. NFR-03, NFR-07, R01, R09." "test-task,stream:C" "M3 Advanced" "$C"

echo "Creating develop branch"
git push origin HEAD:develop 2>/dev/null || true
gh api "repos/$REPO" -X PATCH -f default_branch=develop >/dev/null || true

echo "Protecting main and develop (needs a public repo or GitHub Pro / Student Pack for private repos)"
for br in main develop; do
  gh api -X PUT "repos/$REPO/branches/$br/protection" --input - >/dev/null 2>&1 <<JSON || echo "  ! could not protect $br (plan limitation) - enforce the PR rule manually"
{"required_status_checks":{"strict":true,"contexts":["Stage 1 · Static analysis"]},
 "enforce_admins":false,
 "required_pull_request_reviews":{"required_approving_review_count":1},
 "restrictions":null}
JSON
done
echo "Done. Next: create a Project board (Projects -> New -> Board) and add these issues."
