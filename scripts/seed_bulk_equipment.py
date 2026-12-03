"""Add N synthetic equipment rows for performance experiments (EXP-01).

    LAB_DATABASE=/tmp/exp01.sqlite python scripts/seed_bulk_equipment.py 1000
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # run from anywhere

from app import create_app  # noqa: E402
from app.db import get_db  # noqa: E402

count = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
app = create_app()
with app.app_context():
    db = get_db()
    names = ["Oscilloscope", "Centrifuge", "Microscope", "Spectrometer", "3D Printer", "Multimeter"]
    rows = [
        (f"LAB-{i:04d}", f"{names[i % len(names)]} {i}", "Synthetic load-test item", f"Room {100 + i % 40}",
         "2026-11-26T00:00", "2026-11-26T00:00")
        for i in range(1000, 1000 + count)
    ]
    db.executemany(
        "INSERT OR IGNORE INTO equipment (asset_tag, name, description, location, status, created_at, updated_at)"
        " VALUES (?, ?, ?, ?, 'available', ?, ?)",
        rows,
    )
    db.commit()
    total = db.execute("SELECT COUNT(*) FROM equipment").fetchone()[0]
    print(f"equipment rows: {total}")
