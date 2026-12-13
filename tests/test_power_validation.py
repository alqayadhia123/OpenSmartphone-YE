import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PowerValidationTests(unittest.TestCase):
    def test_power_validation_documents_and_template_exist(self):
        for name in (
            "hardware/power-validation/README.md",
            "hardware/power-validation/TEST_PROTOCOL.md",
            "hardware/power-validation/MEASUREMENT_TEMPLATE.csv",
            "scripts/collect_power_status.sh",
        ):
            with self.subTest(name=name):
                path = ROOT / name
                self.assertTrue(path.is_file())
                self.assertGreater(path.stat().st_size, 0)

    def test_protocol_does_not_claim_hardware_validation(self):
        readme = (ROOT / "hardware/power-validation/README.md").read_text(encoding="utf-8")
        self.assertIn("No physical CM5/CM5IO measurements have been performed", readme)
        self.assertIn("4.75 V to 5.25 V", readme)


if __name__ == "__main__":
    unittest.main()
