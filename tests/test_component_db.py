import csv
import sqlite3
import subprocess
import sys
import unittest
from contextlib import closing
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

class ComponentDatabaseTests(unittest.TestCase):
    def test_csv_has_unique_ids_and_no_unverified_mpn_claims(self):
        with (ROOT / "data/components/catalog.csv").open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        ids = [row["component_id"] for row in rows]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertTrue(all(row["mpn"] == "TBD" for row in rows))

    def test_database_build_and_integrity(self):
        result = subprocess.run([sys.executable, "scripts/build_component_db.py"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        db_path = ROOT / "data/components/components.sqlite3"
        with closing(sqlite3.connect(db_path)) as db:
            self.assertEqual(db.execute("PRAGMA integrity_check").fetchone()[0], "ok")
            self.assertEqual(db.execute("SELECT COUNT(*) FROM components").fetchone()[0], 3)
            self.assertEqual(db.execute("SELECT COUNT(*) FROM components WHERE status='NOT_SELECTED'").fetchone()[0], 1)
        db_path.unlink(missing_ok=True)

if __name__ == "__main__":
    unittest.main()
