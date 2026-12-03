### EXP-01 5 equipment items: 3 runs x 30s per user level

| Users | Endpoint | p50 ms (runs) | p95 ms (runs) | p95 mean | Fail % max | NFR-02 p95<300 |
|---|---|---|---|---|---|---|
| 5 | GET /api/bookings | 8, 10, 7 | 25, 13, 11 | 16 | 0.00 | PASS |
| 5 | GET /api/equipment | 7, 7, 7 | 58, 14, 13 | 28 | 0.00 | PASS |
| 5 | GET /api/equipment?q | 7, 7, 7 | 39, 18, 16 | 24 | 0.00 | PASS |
| 5 | POST /api/login | 130, 120, 97 | 130, 130, 100 | 120 | 0.00 | n/a (not a read endpoint) |
| 5 | *throughput* | | | | | 4.0 req/s |
| 20 | GET /api/bookings | 6, 6, 7 | 9, 14, 10 | 11 | 0.00 | PASS |
| 20 | GET /api/equipment | 6, 6, 7 | 11, 13, 11 | 12 | 0.00 | PASS |
| 20 | GET /api/equipment?q | 6, 6, 7 | 11, 11, 10 | 11 | 0.00 | PASS |
| 20 | POST /api/login | 970, 490, 920 | 1000, 490, 960 | 817 | 0.00 | n/a (not a read endpoint) |
| 20 | *throughput* | | | | | 16.1 req/s |
| 50 | GET /api/bookings | 6, 5, 5 | 10, 10, 10 | 10 | 0.00 | PASS |
| 50 | GET /api/equipment | 5, 5, 6 | 11, 10, 10 | 10 | 0.00 | PASS |
| 50 | GET /api/equipment?q | 6, 6, 6 | 10, 11, 11 | 11 | 0.00 | PASS |
| 50 | POST /api/login | 1100, 1400, 1100 | 1200, 1400, 1100 | 1233 | 0.00 | n/a (not a read endpoint) |
| 50 | *throughput* | | | | | 39.7 req/s |
