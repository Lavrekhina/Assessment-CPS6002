"""EXP-03: latency of simultaneous logins (follow-up to DEF-011 / PR #94, risk R10).

The DEF-011 rate limiter holds a global lock. If the lock is held while the password
hash is checked (scrypt, deliberately slow), simultaneous logins are processed one at
a time. This script measures it against a LIVE server with real password hashing:

    export LAB_SEED_PASSWORD=...  LAB_DATABASE=/tmp/exp03.sqlite
    flask --app app seed-db
    flask --app app run --port 5000 &       # threaded dev server
    python scripts/exp03_login_burst.py --users 20 --rounds 5

Each round, N clients wait at a barrier and then log in at the same moment with the
correct password. Successful logins reset the failure counter, so no client is locked out.
"""

import argparse
import json
import os
import statistics
import threading
import time
import urllib.error
import urllib.request

SEED_USERS = ["admin", "tech1", "acad1", "acad2"]


def login(base, username, password):
    req = urllib.request.Request(  # noqa: S310 - scheme checked in main() (http/https only)
        base + "/api/login",
        data=json.dumps({"username": username, "password": password}).encode(),
        headers={"Content-Type": "application/json"},
    )
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=60) as r:  # noqa: S310
            status = r.status
    except urllib.error.HTTPError as e:
        status = e.code
    return status, (time.perf_counter() - start) * 1000


def run_round(base, password, n):
    barrier = threading.Barrier(n)
    results = [None] * n

    def worker(i):
        barrier.wait()
        results[i] = login(base, SEED_USERS[i % len(SEED_USERS)], password)

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(n)]
    t0 = time.perf_counter()
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return results, (time.perf_counter() - t0) * 1000


def p95(values):
    return sorted(values)[max(0, int(round(0.95 * len(values))) - 1)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="http://127.0.0.1:5000")
    ap.add_argument("--users", type=int, default=20)
    ap.add_argument("--rounds", type=int, default=5)
    ap.add_argument("--label", default="")
    args = ap.parse_args()
    if not args.base.startswith(("http://", "https://")):
        raise SystemExit("--base must be an http(s) URL")
    password = os.environ.get("LAB_SEED_PASSWORD")
    if not password:
        raise SystemExit("Set LAB_SEED_PASSWORD (the password used for seed-db).")

    login(args.base, "admin", password)  # warm-up, not measured
    print(f"EXP-03 login burst {args.label} | users={args.users} rounds={args.rounds} cpus={os.cpu_count()}")
    print("| Round | OK | Other | p50 ms | p95 ms | max ms | burst ms |")
    print("|---|---|---|---|---|---|---|")
    all_lat = []
    for r in range(1, args.rounds + 1):
        results, burst = run_round(args.base, password, args.users)
        lat = [ms for _, ms in results]
        ok = sum(1 for s, _ in results if s == 200)
        all_lat += lat
        print(
            f"| {r} | {ok} | {args.users - ok} | {statistics.median(lat):.0f} | {p95(lat):.0f} "
            f"| {max(lat):.0f} | {burst:.0f} |"
        )
    print(
        f"\nAll rounds: p50 {statistics.median(all_lat):.0f} ms, p95 {p95(all_lat):.0f} ms, "
        f"max {max(all_lat):.0f} ms over {len(all_lat)} logins"
    )


if __name__ == "__main__":
    main()
