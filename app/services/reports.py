"""Reporting summaries (requirement 7)."""
from ..db import get_db
from .faults import SEVERITIES
from .maintenance import list_tasks
from .status import STATUSES


def availability_summary():
    counts = {s: 0 for s in STATUSES}
    for row in get_db().execute("SELECT status, COUNT(*) AS n FROM equipment GROUP BY status"):
        counts[row["status"]] = row["n"]
    total = sum(counts.values())
    return {
        "total": total,
        "by_status": counts,
        "availability_rate": round(counts["available"] / total * 100, 1) if total else 0.0,
    }


def outstanding_faults_summary():
    counts = {s: 0 for s in SEVERITIES}
    for row in get_db().execute(
        "SELECT severity, COUNT(*) AS n FROM faults WHERE status != 'resolved' GROUP BY severity"
    ):
        counts[row["severity"]] = row["n"]
    return {"total_outstanding": sum(counts.values()), "by_severity": counts}


def maintenance_summary():
    tasks = list_tasks()
    return {
        "scheduled": sum(1 for t in tasks if t["status"] == "scheduled"),
        "in_progress": sum(1 for t in tasks if t["status"] == "in_progress"),
        "completed": sum(1 for t in tasks if t["status"] == "completed"),
        "overdue": sum(1 for t in tasks if t["overdue"]),
    }


def full_report():
    return {
        "availability": availability_summary(),
        "faults": outstanding_faults_summary(),
        "maintenance": maintenance_summary(),
    }
