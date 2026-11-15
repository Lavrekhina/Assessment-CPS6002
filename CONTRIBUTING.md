# Contributing: team workflow

## Branches
- `main`: protected, release-ready. Changes only arrive through PRs from `develop`.
- `develop`: integration branch. Changes arrive through PRs that need **1 approving review** and **green CI**.
- Work branches from `develop`:
  - `test/<issue#>-<short-name>`, e.g. `test/12-booking-bva`
  - `fix/DEF-<n>-<short-name>`, e.g. `fix/DEF-3-touching-bookings`
  - `feat/<issue#>-...`, `ci/...`, `docs/...`

## Commits (Conventional Commits, reference the issue)
```
test(bookings): add BVA for 30-min minimum duration (#12)
fix(bookings): allow back-to-back bookings, DEF-3 (#18)
ci: raise coverage gate to 75% (#25)
```
Make small, frequent commits. Never commit `.env`, real names or passwords.

## Definition of done for a PR
CI green · reviewed by your rota partner (A→B, B→C, C→A) · linked issue · traceability matrix updated.

## Defect workflow
1. Open a **Defect** issue. 2. Write a failing test on a `fix/` branch and push it so CI shows it failing (evidence).
3. Fix. 4. Mark the test `@pytest.mark.regression` with `DEF-n` in its docstring. 5. PR → review → merge. 6. Update `docs/defects/README.md`.
