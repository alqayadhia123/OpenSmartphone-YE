"""Append-only, privacy-minimized SQLite store for modem observations."""
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

SCHEMA = """
CREATE TABLE IF NOT EXISTS modem_observations (
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 run_id TEXT NOT NULL,
 timestamp_utc TEXT NOT NULL,
 modem_index TEXT NOT NULL,
 modem_state TEXT,
 registration TEXT,
 operator_label TEXT,
 access_technologies TEXT,
 signal_quality_percent INTEGER,
 evidence_level TEXT NOT NULL CHECK (evidence_level = 'BENCH_PARTIAL'),
 source TEXT NOT NULL CHECK (source = 'ModemManager/mmcli-read-only')
);
CREATE INDEX IF NOT EXISTS idx_modem_observations_time ON modem_observations(timestamp_utc);
"""

def record_modem_observation(db_path, snapshot, run_id=None):
    """Persist only a successful normalized snapshot; never raw mmcli JSON."""
    if snapshot.get("status") != "ok":
        raise ValueError("only successful modem snapshots can be recorded")
    if snapshot.get("evidence_level") != "BENCH_PARTIAL":
        raise ValueError("unexpected evidence level")
    modem_index = str(snapshot.get("modem_index", ""))
    if not modem_index.isdecimal():
        raise ValueError("snapshot has no valid modem index")
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    run_id = run_id or str(uuid4())
    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    with sqlite3.connect(path) as connection:
        connection.executescript(SCHEMA)
        cursor = connection.execute(
            """INSERT INTO modem_observations
            (run_id,timestamp_utc,modem_index,modem_state,registration,operator_label,
             access_technologies,signal_quality_percent,evidence_level,source)
            VALUES (?,?,?,?,?,?,?,?,?,?)""",
            (run_id,timestamp,modem_index,snapshot.get("state"),snapshot.get("registration"),
             snapshot.get("operator"),
             str(snapshot.get("access_technologies")) if snapshot.get("access_technologies") is not None else None,
             snapshot.get("signal_quality_percent"),"BENCH_PARTIAL","ModemManager/mmcli-read-only"),
        )
        return {"record_id":cursor.lastrowid,"run_id":run_id,"timestamp_utc":timestamp,
                "database":str(path),"evidence_level":"BENCH_PARTIAL"}
