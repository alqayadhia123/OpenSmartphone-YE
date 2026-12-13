#!/usr/bin/env python3
"""Build the local SQLite component catalogue from the reviewed CSV seed."""
import csv
import sqlite3
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data/components/catalog.csv"
SCHEMA_PATH = ROOT / "data/components/schema.sql"
DB_PATH = ROOT / "data/components/components.sqlite3"
FIELDS = ["component_id", "category", "reference", "description", "value", "manufacturer", "mpn", "footprint_candidate", "datasheet_url", "license_or_provenance", "status", "project_use"]

def build():
    rows = list(csv.DictReader(CSV_PATH.open(encoding="utf-8", newline="")))
    if not rows:
        raise ValueError("component catalogue is empty")
    if len({row["component_id"] for row in rows}) != len(rows):
        raise ValueError("duplicate component_id")
    for row in rows:
        if set(row) != set(FIELDS):
            raise ValueError(f"unexpected CSV fields: {sorted(row)}")
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()
    with closing(sqlite3.connect(DB_PATH)) as db:
        with db:
            db.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
            db.executemany(
                "INSERT INTO components VALUES (" + ",".join("?" for _ in FIELDS) + ")",
                [[row[field] for field in FIELDS] for row in rows],
            )
            count = db.execute("SELECT COUNT(*) FROM components").fetchone()[0]
            integrity = db.execute("PRAGMA integrity_check").fetchone()[0]
    if integrity != "ok" or count != len(rows):
        raise RuntimeError(f"database validation failed: integrity={integrity}, rows={count}")
    print(f"SQLite catalogue built: {count} records; integrity={integrity}; path={DB_PATH.relative_to(ROOT)}")

if __name__ == "__main__":
    build()
