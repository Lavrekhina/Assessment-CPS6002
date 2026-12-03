# Mutation evidence, 3 Dec 2026

## ci-nightly-commit-7931531/
Nightly CI run 47003696016 (00:30, 3 Dec). It reported validation.py with 86
survivors, which contradicted the 97.7% measured locally on 26 Nov.

Investigation: the CI log shows the run checked out commit 7931531 (27 Nov) and
collected 167 tests. test_validation_messages.py (commit 65ae4e3) only reached
develop at 09:16 on 3 Dec, when PR #43 was merged. So CI had not seen the new
tests. It was not a tool fault. The improvement sat in an unmerged PR for a week,
and CI evidence always describes the commit it ran on, not the work in progress.

## local-full-run/
Full `mutmut run` on develop + #69 tests, 3 Dec, before the status.py tests.
206 tests collected. Overall 873 killed / 1,496 tested (58%), 131 with no tests.
Per-module scores: see docs/evidence/mutation-services-analysis.md.

## ci-dispatch-run-47096218410/
Manual CI run (workflow_dispatch, run_slow=true) on develop at 11:28, 3 Dec, after
#43 was merged but before this PR. Result: 873 killed, 623 survived, 131 no tests,
validation.py 3 survivors. Identical to local-full-run/, so the baseline and the
validation.py result (125 / 128) are reproduced in two environments (macOS locally,
Linux in CI). The status.py and bookings.py improvements in this PR will appear in
the first CI run after it is merged.
