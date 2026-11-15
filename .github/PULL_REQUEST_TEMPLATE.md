## What & why
Closes #

## Type
- [ ] Tests  - [ ] Defect fix (DEF-___)  - [ ] Feature / app change  - [ ] CI / docs

## Traceability
Requirements / risks: REQ-__, R__

## Evidence
- [ ] New/changed tests pass locally (`pytest`) and in CI
- [ ] For a fix: test failed **before** the fix (link the CI run or paste the output) and is marked `@pytest.mark.regression`
- [ ] Traceability matrix / risk register updated if needed
- [ ] AI use recorded in `docs/ai-usage-log.md` (if any)

## Reviewer checklist
- [ ] Assertions are meaningful (would a wrong result fail this test?)
- [ ] Test names describe behaviour
- [ ] No secrets or personal data
