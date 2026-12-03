"""EXP-01: performance of read endpoints under load (issue #23, NFR-02).

Runs Locust headless for each user level, several times, against a LIVE server,
and prints one markdown table of p50 / p95 / requests per second / failures.

    export LAB_SEED_PASSWORD=...          # same password used for seed-db
    flask --app app run --port 5050 &
    python scripts/exp01_performance.py --base http://127.0.0.1:5050 --users 5 20 50 --runs 3 --label "5 items"

Hypothesis (NFR-02): p95 < 300 ms at 20 users and failure rate < 1%.

Method note: results are reported PER ENDPOINT. An earlier version used Locust's single
"Aggregated" p95, which mixed one-off logins (deliberately slow scrypt hashing) with browsing
requests; because logins were ~4-5% of requests, the aggregate p95 flipped between ~30 ms and
~1,500 ms depending on the request mix, not on server speed. NFR-02 is judged on the read
(GET) endpoints; login is reported separately.
"""
import argparse
import csv
import statistics
import subprocess  # nosec B404 - runs the locust CLI with fixed arguments
import sys
import tempfile
from pathlib import Path

LOCUSTFILE = "tests/performance/locustfile.py"


def run_locust(base, users, seconds):
    out = Path(tempfile.mkdtemp()) / "run"
    cmd = [
        sys.executable, "-m", "locust", "-f", LOCUSTFILE, "--host", base, "--headless",
        "-u", str(users), "-r", str(users), "-t", f"{seconds}s", "--csv", str(out), "--only-summary",
    ]
    subprocess.run(cmd, check=False, capture_output=True)  # noqa: S603 - fixed argument list  # nosec B603
    with open(f"{out}_stats.csv", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["Name"] != "Aggregated"]
    endpoints = {}
    for r in rows:
        count = int(r["Request Count"])
        endpoints[f"{r['Type']} {r['Name']}"] = {
            "p50": float(r["50%"]),
            "p95": float(r["95%"]),
            "count": count,
            "fail_pct": 100 * int(r["Failure Count"]) / count if count else 0.0,
        }
    total = sum(e["count"] for e in endpoints.values())
    return {"endpoints": endpoints, "rps": total / seconds}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="http://127.0.0.1:5050")
    ap.add_argument("--users", type=int, nargs="+", default=[5, 20, 50])
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--seconds", type=int, default=30)
    ap.add_argument("--label", default="")
    args = ap.parse_args()
    if not args.base.startswith(("http://", "https://")):
        raise SystemExit("--base must be an http(s) URL")

    print(f"### EXP-01 {args.label}: {args.runs} runs x {args.seconds}s per user level\n")
    print("| Users | Endpoint | p50 ms (runs) | p95 ms (runs) | p95 mean | Fail % max | NFR-02 p95<300 |")
    print("|---|---|---|---|---|---|---|")
    for users in args.users:
        runs = [run_locust(args.base, users, args.seconds) for _ in range(args.runs)]
        names = sorted({n for r in runs for n in r["endpoints"]}, key=lambda n: ("login" in n, n))
        for name in names:
            per = [r["endpoints"][name] for r in runs if name in r["endpoints"]]
            p50s = ", ".join(f"{e['p50']:.0f}" for e in per)
            p95s = ", ".join(f"{e['p95']:.0f}" for e in per)
            p95_mean = statistics.mean(e["p95"] for e in per)
            fail = max(e["fail_pct"] for e in per)
            if "login" in name:
                verdict = "n/a (not a read endpoint)"
            else:
                verdict = "PASS" if p95_mean < 300 and fail < 1 else "FAIL"
            print(f"| {users} | {name} | {p50s} | {p95s} | {p95_mean:.0f} | {fail:.2f} | {verdict} |")
        rps = statistics.mean(r["rps"] for r in runs)
        print(f"| {users} | *throughput* | | | | | {rps:.1f} req/s |")

if __name__ == "__main__":
    main()
