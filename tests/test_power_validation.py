import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PowerValidationTests(unittest.TestCase):
    def test_power_validation_documents_and_template_exist(self):
        for name in (
            "hardware/power-validation/README.md",
            "hardware/power-validation/TEST_PROTOCOL.md",
            "hardware/power-validation/MEASUREMENT_TEMPLATE.csv",
            "hardware/power-validation/USB_TEST_RESULTS.md",
            "scripts/collect_power_status.sh",
            "scripts/usb_power_test.sh",
            "scripts/thermal_soak_test.sh",
            "scripts/phone_connectivity_diagnostics.sh",
            "hardware/power-validation/THERMAL_STABILITY.md",
            "docs/PHONE_CONNECTIVITY_BRINGUP.md",
            "docs/MMCLI_SIM_SMS_VOICE_TEST.md",
        ):
            with self.subTest(name=name):
                path = ROOT / name
                self.assertTrue(path.is_file())
                self.assertGreater(path.stat().st_size, 0)

    def test_protocol_does_not_claim_hardware_validation(self):
        readme = (ROOT / "hardware/power-validation/README.md").read_text(encoding="utf-8")
        self.assertIn("No physical CM5/CM5IO measurements have been performed", readme)
        self.assertIn("4.75 V to 5.25 V", readme)

    @unittest.skipUnless(shutil.which("bash"), "bash is unavailable")
    def test_thermal_soak_script_has_valid_bash_syntax(self):
        script = ROOT / "scripts/thermal_soak_test.sh"
        result = subprocess.run(
            ["bash", "-n", str(script)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_thermal_protocol_states_limits_and_non_certification(self):
        protocol = (ROOT / "hardware/power-validation/THERMAL_STABILITY.md").read_text(encoding="utf-8")
        script = (ROOT / "scripts/thermal_soak_test.sh").read_text(encoding="utf-8")
        self.assertIn("24-hour", protocol)
        self.assertIn("MAX_TEMP_C", script)
        self.assertIn("stress-ng", script)
        self.assertIn("get_throttled", script)

    def test_usb_test_script_is_bounded_and_not_a_raw_device_writer(self):
        script = ROOT / "scripts/usb_power_test.sh"
        content = script.read_text(encoding="utf-8")
        self.assertIn("RESULT=SOFTWARE_CHECKS_CLEAN", content)
        self.assertIn("DURATION -le 3600", content)
        self.assertIn("bs=1M count=32", content)
        self.assertNotIn("of=/dev/sd", content)
        self.assertIn("not electrical certification", content)

    @unittest.skipUnless(shutil.which("bash"), "bash is unavailable")
    def test_connectivity_diagnostics_script_has_valid_bash_syntax(self):
        result = subprocess.run(
            ["bash", "-n", str(ROOT / "scripts/phone_connectivity_diagnostics.sh")],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_connectivity_guide_covers_radio_and_telephony_gates(self):
        guide = (ROOT / "docs/PHONE_CONNECTIVITY_BRINGUP.md").read_text(encoding="utf-8")
        for term in ("Wi-Fi", "Bluetooth", "ModemManager", "NetworkManager", "VoLTE", "SMS", "contacts", "BLOCKED"):
            with self.subTest(term=term):
                self.assertIn(term, guide)

    @unittest.skipUnless(shutil.which("bash"), "bash is unavailable")
    def test_usb_test_script_has_valid_bash_syntax(self):
        result = subprocess.run(
            ["bash", "-n", str(ROOT / "scripts/usb_power_test.sh")],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_mmcli_guide_covers_pin_puk_sms_and_voice_safety(self):
        guide = (ROOT / "docs/MMCLI_SIM_SMS_VOICE_TEST.md").read_text(encoding="utf-8")
        for term in ("--puk", "--pin", "--messaging-create-sms", "--voice-create-call", "--accept", "two-way audio", "Never guess PIN or PUK"):
            with self.subTest(term=term):
                self.assertIn(term, guide)
        self.assertIn("NOT TESTED", guide)

    def test_unified_evidence_validator_passes_empty_templates(self):
        result = subprocess.run(
            ["python", str(ROOT / "scripts/validate_evidence.py")],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("EVIDENCE_SCHEMA_VALIDATION=PASS", result.stdout)
        self.assertIn("no hardware or gate certification", result.stdout)

    def test_unified_evidence_schema_and_registers_exist(self):
        for name in (
            "docs/EVIDENCE_SCHEMA.md",
            "docs/TRACEABILITY_MATRIX.csv",
            "docs/VERIFICATION_GATES.csv",
            "docs/VERIFICATION_GATES.md",
            "scripts/validate_evidence.py",
        ):
            with self.subTest(name=name):
                path = ROOT / name
                self.assertTrue(path.is_file())
                self.assertGreater(path.stat().st_size, 0)
        schema = (ROOT / "docs/EVIDENCE_SCHEMA.md").read_text(encoding="utf-8")
        for level in ("ASSUMED", "SIMULATED", "BENCH_PARTIAL", "VERIFIED_PHYSICAL"):
            self.assertIn(level, schema)


if __name__ == "__main__":
    unittest.main()
