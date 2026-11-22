# AI Usage Log

The brief requires us to acknowledge AI use and critically review its output. Add a row **every time** an AI tool produces code, tests, data or text that we keep.

| Date | Who | Tool | What was generated | How we reviewed/validated it | Problems found in AI output | Commit/PR |
|------|-----|------|--------------------|------------------------------|-----------------------------|-----------|
| 2026-11-15 | Member A | Claude (Anthropic) | Initial application scaffold (Flask app, services, templates), test fixtures, starter example tests (1 per stream), CI workflow, planning doc templates | Ran 58 starter tests (all pass). **Code still needs full team review: see issue "Review AI-generated code"** | Lint violations (DEF-001, #30); mutation CI config silently tested nothing (DEF-002, #31); parse_datetime accepted trailing junk (DEF-003, #35); asset tag accepted non-ASCII digits (DEF-004, #37). All found by our testing, not by the AI | initial commits |
| 2026-11-22 | Sofia | Claude (Anthropic) | Guidance on EP/BVA partitions for validation.py (#9); draft unit tests test_booking_rules.py (#10) and test_overdue.py (#11) | Checked each boundary against the source code (< vs <=, start == now, 23:59 vs 00:00), ran tests locally and in CI, confirmed asserted rule IDs | None in these tests. The AI-generated app itself contained DEF-003 and DEF-004, exposed by my partition tests | #34, #36, #38, #39 |
