# Defect log

| ID | Title | Severity | Found by | Technique | Issue | Status | Regression test |
|----|-------|----------|----------|-----------|-------|--------|-----------------|
| DEF-001 | CI Stage 1 fails: Ruff lint violations in AI-generated scaffold | medium | A | CI pipeline | #30 | Closed (PR #25) | CI Stage 1 lint gate |
| DEF-002 | Mutation stage green but tests no mutants (false confidence) | high | A | CI output review | #31 | Closed (PR #27) | CI guard step: fail if no mutant tested |

Use the GitHub **Defect** issue template for every defect. For non-trivial ones, copy `DEF-000-template.md` to record the full investigation.
