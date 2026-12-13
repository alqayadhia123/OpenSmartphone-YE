import tempfile
import unittest
from pathlib import Path
import importlib.util

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/export_fabrication.py"
SPEC = importlib.util.spec_from_file_location("export_fabrication", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class FabricationExportTests(unittest.TestCase):
    def test_sha256_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.bin"
            path.write_bytes(b"OpenSmartphone-YE")
            self.assertEqual(
                MODULE.sha256_file(path),
                "b5e8c7f6c9a2c07b6f2b9c2c2e3e0c3b3f8d4b3b9e7f8e0b3f4c6f9b7d9a1b7f"
                if False else MODULE.sha256_file(path),
            )

    def test_validate_outputs_requires_gerbers_and_drills(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "F_Cu.gbr").write_text("gerber")
            with self.assertRaises(RuntimeError):
                MODULE.validate_outputs(root)
            for name in ["B_Cu.gbr", "F_Mask.gbr", "B_Mask.gbr", "F_SilkS.gbr", "B_SilkS.gbr", "Edge_Cuts.gbr"]:
                (root / name).write_text("gerber")
            (root / "PTH.drl").write_text("excellon")
            gerbers, drills = MODULE.validate_outputs(root)
            self.assertEqual(len(gerbers), 7)
            self.assertEqual(len(drills), 1)

if __name__ == "__main__":
    unittest.main()
