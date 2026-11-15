# EXP-XX: <title>

**Quality attribute:** performance / reliability · **Risk:** R10 · **Owner:**
**Hypothesis:** e.g. "GET /api/equipment p95 stays below 300 ms with 20 users and 1,000 equipment rows."
**Independent variables:** users, data volume · **Dependent:** p50, p95, error rate, throughput
**Environment:** machine, Python version, commit SHA. Note this is a dev server, not production.
**Method:** commands run, number of repetitions (≥3), warm-up.

## Results
| Users | Rows | p50 ms | p95 ms | RPS | Errors |
|-------|------|--------|--------|-----|--------|

## Interpretation & threats to validity
## Actions (defects raised, risk-register update)
