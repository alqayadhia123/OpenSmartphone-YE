import re
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

class DocumentationTests(unittest.TestCase):
    def test_required_docs_exist(self):
        for name in (
            "README.md",
            "docs/ARCHITECTURE.md",
            "docs/REQUIREMENTS.md",
            "docs/research/SOURCE_REGISTER.md",
            "tests/README.md",
            "docs/KICAD_LEARNING_PATH.md",
            "docs/KICAD_FABRICATION_RELEASE.md",
            "docs/research/KICAD_PROJECT_REVIEW.md",
            "hardware/kicad/learning/led_indicator/BOM.csv",
            "hardware/kicad/manufacturing/README.md",
            "data/components/catalog.csv",
            "scripts/export_fabrication.py",
        ):
            with self.subTest(name=name):
                self.assertTrue((ROOT / name).is_file())

    def test_local_markdown_links_resolve(self):
        pattern = re.compile(r"\\[[^\\]]*\\]\\(([^)]+)\\)")
        for path in ROOT.rglob("*.md"):
            for target in pattern.findall(path.read_text(encoding="utf-8")):
                if target.startswith(("https://", "http://", "mailto:", "#")):
                    continue
                local = target.split("#", 1)[0].split("?", 1)[0]
                if local:
                    self.assertTrue((path.parent / local).exists(), f"{path.relative_to(ROOT)} -> {target}")

if __name__ == "__main__":
    unittest.main()
