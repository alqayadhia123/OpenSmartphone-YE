#!/usr/bin/env python3
"""Offline checks for required docs and relative Markdown links."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md",
    "docs/ARCHITECTURE.md",
    "docs/REQUIREMENTS.md",
    "docs/research/SOURCE_REGISTER.md",
    "tests/README.md",
    "docs/KICAD_LEARNING_PATH.md",
    "docs/research/KICAD_PROJECT_REVIEW.md",
    "hardware/kicad/learning/led_indicator/BOM.csv",
    "data/components/catalog.csv",
)

def main() -> int:
    errors = []
    for name in REQUIRED:
        path = ROOT / name
        if not path.is_file() or path.stat().st_size == 0:
            errors.append(f"Missing or empty required document: {name}")
    pattern = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    for path in ROOT.rglob("*.md"):
        content = path.read_text(encoding="utf-8")
        for target in pattern.findall(content):
            target = target.strip()
            if target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            local = target.split("#", 1)[0].split("?", 1)[0]
            if local:
                if not (path.parent / local).exists():
                    errors.append(f"Broken local link in {path.relative_to(ROOT)}: {target}")
    if errors:
        print("Documentation checks: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Documentation checks: PASS ({len(REQUIRED)} required files; local links resolved)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
