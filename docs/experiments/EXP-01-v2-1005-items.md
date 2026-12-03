### EXP-01 1,005 equipment items: 3 runs x 30s per user level

| Users | Endpoint | p50 ms (runs) | p95 ms (runs) | p95 mean | Fail % max | NFR-02 p95<300 |
|---|---|---|---|---|---|---|
| 5 | GET /api/bookings | 7, 8, 7 | 20, 11, 10 | 14 | 0.00 | PASS |
| 5 | GET /api/equipment | 8, 8, 8 | 35, 11, 12 | 19 | 0.00 | PASS |
| 5 | GET /api/equipment?q | 8, 8, 8 | 32, 10, 12 | 18 | 0.00 | PASS |
| 5 | POST /api/login | 120, 95, 130 | 130, 97, 130 | 119 | 0.00 | n/a (not a read endpoint) |
| 5 | *throughput* | | | | | 4.1 req/s |
| 20 | GET /api/bookings | 7, 6, 7 | 12, 12, 26 | 17 | 0.00 | PASS |
| 20 | GET /api/equipment | 7, 7, 7 | 23, 14, 19 | 19 | 0.00 | PASS |
| 20 | GET /api/equipment?q | 7, 7, 7 | 14, 12, 21 | 16 | 0.00 | PASS |
| 20 | POST /api/login | 420, 630, 510 | 440, 650, 530 | 540 | 0.00 | n/a (not a read endpoint) |
| 20 | *throughput* | | | | | 16.3 req/s |
| 50 | GET /api/bookings | 6, 5, 6 | 71, 16, 86 | 58 | 0.00 | PASS |
| 50 | GET /api/equipment | 6, 6, 6 | 58, 54, 140 | 84 | 0.00 | PASS |
| 50 | GET /api/equipment?q | 6, 6, 7 | 63, 56, 150 | 90 | 0.00 | PASS |
| 50 | POST /api/login | 1700, 1600, 8700 | 1800, 1700, 8800 | 4100 | 0.00 | n/a (not a read endpoint) |
| 50 | *throughput* | | | | | 36.0 req/s |
