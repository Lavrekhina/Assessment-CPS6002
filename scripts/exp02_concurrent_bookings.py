"""EXP-02: do simultaneous booking requests for the same slot cause double booking? (issue #24)

Run against a LIVE server (not the Flask test client), so requests really overlap:

    export LAB_SEED_PASSWORD=...            # same password used for `flask --app app seed-db`
    flask --app app run --port 5000 &       # threaded dev server
    python scripts/exp02_concurrent_bookings.py --users 20 --rounds 10

Each round: N logged-in clients wait at a barrier, then POST the SAME slot at once.
Expected (BR-B5): exactly 1 request gets 201, all others 409.
Every request carries an X-Request-ID, so suspicious rounds can be traced in the server's JSON log.
"""
import argparse
import http.cookiejar
import json
import os
import threading
import urllib.error
import urllib.request
from datetime import datetime, timedelta

USERS = ["acad1", "acad2", "admin"]  # roles allowed to book


def client(base, username, password):
    jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    req = urllib.request.Request(  # noqa: S310 - scheme checked in main() (http/https only)
        base + "/api/login",
        data=json.dumps({"username": username, "password": password}).encode(),
        headers={"Content-Type": "application/json"},
    )
    opener.open(req, timeout=10).read()
    return opener


def post_json(opener, url, body, request_id):
    req = urllib.request.Request(  # noqa: S310 - scheme checked in main() (http/https only)
        url, data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "X-Request-ID": request_id},
    )
    try:
        with opener.open(req, timeout=30) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code


def run_round(base, openers, slot_start, equipment_id, round_no):
    body = {
        "equipment_id": equipment_id,
        "start_time": slot_start.strftime("%Y-%m-%dT%H:%M"),
        "end_time": (slot_start + timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M"),
    }
    barrier = threading.Barrier(len(openers))
    results = [None] * len(openers)

    def worker(i):
        barrier.wait()  # release all threads together
        results[i] = post_json(openers[i], base + "/api/bookings", body, f"exp02-r{round_no}-u{i}")

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(len(openers))]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="http://127.0.0.1:5000")
    ap.add_argument("--users", type=int, default=20)
    ap.add_argument("--rounds", type=int, default=10)
    ap.add_argument("--equipment", type=int, default=2)
    args = ap.parse_args()
    if not args.base.startswith(("http://", "https://")):
        raise SystemExit("--base must be an http(s) URL")
    password = os.environ["LAB_SEED_PASSWORD"]

    openers = [client(args.base, USERS[i % len(USERS)], password) for i in range(args.users)]
    first = (datetime.now() + timedelta(days=30)).replace(minute=0, second=0, microsecond=0)

    print(f"EXP-02 concurrent bookings | users={args.users} rounds={args.rounds} equipment={args.equipment}")
    print("| Round | Slot start | 201 created | 409 conflict | other | Result |")
    print("|---|---|---|---|---|---|")
    double = 0
    for r in range(1, args.rounds + 1):
        slot = first + timedelta(hours=2 * r)  # fresh slot each round
        res = run_round(args.base, openers, slot, args.equipment, r)
        created, conflict = res.count(201), res.count(409)
        other = len(res) - created - conflict
        ok = created == 1 and other == 0
        double += created > 1
        print(f"| {r} | {slot:%Y-%m-%d %H:%M} | {created} | {conflict} | {other} | {'PASS' if ok else 'FAIL'} |")
    print(f"\nRounds with double booking: {double}/{args.rounds}")


if __name__ == "__main__":
    main()
