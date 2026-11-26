"""SQLite persistence layer (standard-library sqlite3, no ORM)."""
import os
import sqlite3

import click
from flask import current_app, g
from werkzeug.security import generate_password_hash

SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    full_name TEXT NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('admin', 'technician', 'academic'))
);

CREATE TABLE IF NOT EXISTS equipment (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    asset_tag TEXT NOT NULL UNIQUE,
    name TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    location TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'available'
        CHECK (status IN ('available', 'booked', 'under_maintenance', 'out_of_service')),
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    equipment_id INTEGER NOT NULL REFERENCES equipment(id) ON DELETE CASCADE,
    user_id INTEGER NOT NULL REFERENCES users(id),
    start_time TEXT NOT NULL,
    end_time TEXT NOT NULL,
    purpose TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'cancelled')),
    created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS faults (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    equipment_id INTEGER NOT NULL REFERENCES equipment(id) ON DELETE CASCADE,
    reported_by INTEGER NOT NULL REFERENCES users(id),
    description TEXT NOT NULL,
    severity TEXT NOT NULL CHECK (severity IN ('low', 'medium', 'high', 'critical')),
    status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'in_progress', 'resolved')),
    resolution_notes TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL,
    resolved_at TEXT
);

CREATE TABLE IF NOT EXISTS maintenance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    equipment_id INTEGER NOT NULL REFERENCES equipment(id) ON DELETE CASCADE,
    technician_id INTEGER REFERENCES users(id),
    maintenance_type TEXT NOT NULL CHECK (maintenance_type IN ('routine', 'repair', 'calibration')),
    scheduled_date TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'scheduled'
        CHECK (status IN ('scheduled', 'in_progress', 'completed')),
    notes TEXT NOT NULL DEFAULT '',
    completed_at TEXT
);

CREATE INDEX IF NOT EXISTS idx_bookings_equipment ON bookings(equipment_id, status);
CREATE INDEX IF NOT EXISTS idx_faults_status ON faults(status);
CREATE INDEX IF NOT EXISTS idx_maintenance_status ON maintenance(status, scheduled_date);
"""


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(_exc=None):
    conn = g.pop("db", None)
    if conn is not None:
        conn.close()


def init_db():
    conn = get_db()
    conn.executescript(SCHEMA)
    conn.commit()


def seed_db(password, hash_method=None):
    """Insert synthetic demo data. The password is supplied by the caller
    (environment variable or test fixture) and is never stored in the repo."""
    from .services import equipment as equipment_svc

    conn = get_db()

    def _hash(pw):
        # Tests pass a fast method (DEF-005); production uses werkzeug's default.
        return generate_password_hash(pw, method=hash_method) if hash_method else generate_password_hash(pw)

    users = [
        ("admin", "Ada Admin", "admin"),
        ("tech1", "Tom Technician", "technician"),
        ("tech2", "Tara Technician", "technician"),
        ("acad1", "Dr Alice Academic", "academic"),
        ("acad2", "Prof Bob Academic", "academic"),
    ]
    for username, full_name, role in users:
        conn.execute(
            "INSERT OR IGNORE INTO users (username, full_name, password_hash, role) VALUES (?, ?, ?, ?)",
            (username, full_name, _hash(password), role),
        )
    conn.commit()

    samples = [
        ("LAB-0001", "Oscilloscope", "4-channel 200MHz digital oscilloscope", "Room E101"),
        ("LAB-0002", "Centrifuge", "Benchtop centrifuge, 15,000 rpm", "Room B204"),
        ("LAB-0003", "3D Printer", "FDM printer, 250mm build volume", "Maker Lab"),
        ("LAB-0004", "Spectrophotometer", "UV-Vis spectrophotometer", "Room B210"),
        ("LAB-0005", "Raspberry Pi Kit", "Pi 5 with sensor pack", "Room E105"),
    ]
    existing = {r["asset_tag"] for r in conn.execute("SELECT asset_tag FROM equipment")}
    for tag, name, desc, loc in samples:
        if tag not in existing:
            equipment_svc.create_equipment(
                {"asset_tag": tag, "name": name, "description": desc, "location": loc}
            )


@click.command("init-db")
def init_db_command():
    """Create tables."""
    init_db()
    click.echo("Initialised the database.")


@click.command("seed-db")
def seed_db_command():
    """Create tables and load synthetic demo data (needs LAB_SEED_PASSWORD)."""
    password = os.environ.get("LAB_SEED_PASSWORD")
    if not password:
        raise click.UsageError("Set LAB_SEED_PASSWORD to choose the demo users' password.")
    init_db()
    seed_db(password)
    click.echo("Seeded demo data.")


def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)
    app.cli.add_command(seed_db_command)
