import csv
import tempfile
import unittest
from pathlib import Path

from scripts.analyze_lte_benchmark import compare, read_rows, write_results


class LteBenchmarkTests(unittest.TestCase):
    def test_metrics_are_computed_against_matching_intervals(self):
        phone = [
            {"deviceModel": "Phone A", "interval": "I1", "rsrp_mean": "-90", "rsrq_mean": "-10", "rssi_mean": "-60"},
            {"deviceModel": "Phone A", "interval": "I2", "rsrp_mean": "-92", "rsrq_mean": "-12", "rssi_mean": "-62"},
        ]
        ref = [
            {"interval": "I1", "rsrp_mean": "-91", "rsrq_mean": "-11", "rssi_mean": "-61"},
            {"interval": "I2", "rsrp_mean": "-90", "rsrq_mean": "-10", "rssi_mean": "-60"},
        ]
        results = compare(phone, ref)
        rsrp = next(item for item in results if item["metric"] == "rsrp_mean")
        self.assertEqual(rsrp["n_intervals"], 2)
        self.assertEqual(rsrp["bias"], -0.5)
        self.assertEqual(rsrp["mae"], 1.5)
        self.assertAlmostEqual(rsrp["rmse"], (2.5 ** 0.5))

    def test_duplicate_reference_interval_is_rejected(self):
        phone = [{"deviceModel": "A", "interval": "I1", "rsrp_mean": "-90", "rsrq_mean": "-10", "rssi_mean": "-60"}]
        ref = [{"interval": "I1", "rsrp_mean": "-91", "rsrq_mean": "-11", "rssi_mean": "-61"},
               {"interval": "I1", "rsrp_mean": "-92", "rsrq_mean": "-12", "rssi_mean": "-62"}]
        with self.assertRaisesRegex(ValueError, "duplicate reference interval"):
            compare(phone, ref)

    def test_actual_imported_dataset_has_matching_rows(self):
        root = Path(__file__).resolve().parents[1]
        data = root / "data/benchmarks/altair_lte"
        phone = read_rows(data / "Altair_measurements_aligned.csv",
                          {"deviceModel", "interval", "rsrp_mean", "rsrq_mean", "rssi_mean"})
        ref = read_rows(data / "nemo_measurements_aligned.csv",
                        {"interval", "rsrp_mean", "rsrq_mean", "rssi_mean"})
        results = compare(phone, ref)
        self.assertGreater(len(results), 0)
        self.assertTrue(all(item["n_intervals"] > 0 for item in results))

    def test_output_is_labeled_as_simulated(self):
        results = [{"device": "A", "metric": "rsrp_mean", "n_intervals": 1,
                    "bias": 0.0, "mae": 0.0, "rmse": 0.0, "pearson_r": None}]
        with tempfile.TemporaryDirectory() as temp:
            write_results(results, Path(temp))
            text = (Path(temp) / "lte_benchmark_metrics.json").read_text()
            self.assertIn('"evidence_level": "SIMULATED"', text)


if __name__ == "__main__":
    unittest.main()
