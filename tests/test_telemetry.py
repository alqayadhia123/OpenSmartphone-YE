import sqlite3, tempfile, unittest
from pathlib import Path
from opensmartphone.telemetry import record_modem_observation

class ModemTelemetryTests(unittest.TestCase):
    def test_records_only_normalized_partial_observation(self):
        snapshot={"status":"ok","evidence_level":"BENCH_PARTIAL","modem_index":"0",
                  "state":"registered","registration":"home","operator":"Example",
                  "access_technologies":"lte","signal_quality_percent":72}
        with tempfile.TemporaryDirectory() as tmp:
            db=Path(tmp)/"nested"/"observations.sqlite3"
            result=record_modem_observation(db,snapshot,run_id="test-run")
            self.assertEqual(result["run_id"],"test-run")
            with sqlite3.connect(db) as connection:
                row=connection.execute("SELECT modem_index,registration,signal_quality_percent,evidence_level FROM modem_observations").fetchone()
                self.assertEqual(row,("0","home",72,"BENCH_PARTIAL"))
                self.assertEqual(connection.execute("PRAGMA integrity_check").fetchone()[0],"ok")
    def test_refuses_failed_snapshot(self):
        with self.assertRaisesRegex(ValueError,"only successful"):
            record_modem_observation("unused.db",{"status":"error"})
    def test_refuses_invalid_modem_index(self):
        snapshot={"status":"ok","evidence_level":"BENCH_PARTIAL","modem_index":"../0"}
        with self.assertRaisesRegex(ValueError,"valid modem index"):
            record_modem_observation("unused.db",snapshot)

if __name__=="__main__":
    unittest.main()
