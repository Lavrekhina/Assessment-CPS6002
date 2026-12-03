### EXP-01 1,005 equipment items: 3 runs x 30s per user level

| Users | p50 ms (runs) | p95 ms (runs) | p95 mean | Req/s mean | Fail % max | NFR-02 p95<300 |
|---|---|---|---|---|---|---|
| 5 | 8, 8, 9 | 31, 15, 94 | 47 | 4.2 | 0.00 | PASS |
| 20 | 7, 5, 7 | 34, 26, 680 | 247 | 17.2 | 0.00 | PASS |
| 50 | 7, 7, 7 | 1400, 1400, 1500 | 1433 | 40.9 | 0.00 | FAIL |
