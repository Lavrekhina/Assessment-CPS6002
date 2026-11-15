"""Performance quality gate: fail CI if Locust results break the thresholds.

Usage: python scripts/check_perf.py reports/perf_stats.csv --p95-ms 300 --max-fail-ratio 0.01
"""
import argparse
import csv
import sys


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("stats_csv")
    parser.add_argument("--p95-ms", type=float, default=300)
    parser.add_argument("--max-fail-ratio", type=float, default=0.01)
    args = parser.parse_args(argv)

    with open(args.stats_csv, newline="") as f:
        rows = list(csv.DictReader(f))
    agg = next((r for r in rows if r["Name"] == "Aggregated"), None)
    if agg is None:
        print("No aggregated row found in Locust stats")
        return 1
    requests = int(agg["Request Count"])
    failures = int(agg["Failure Count"])
    p95 = float(agg["95%"])
    fail_ratio = failures / requests if requests else 1.0
    print(f"requests={requests} failures={failures} fail_ratio={fail_ratio:.4f} p95_ms={p95}")
    ok = p95 <= args.p95_ms and fail_ratio <= args.max_fail_ratio
    print("PERF GATE:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
