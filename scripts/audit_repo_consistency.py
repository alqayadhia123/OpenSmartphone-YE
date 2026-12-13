#!/usr/bin/env python3
"""Read-only repository consistency and evidence-gate checker."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "docs/REPOSITORY_GOVERNANCE_AND_SSOT.md",
    "docs/SUBSYSTEM_INTERFACE_MATRIX.md",
    "docs/TRANSIENT_POWER_AND_BENCH_PROTOCOL.md",
    "docs/REGIONAL_CELLULAR_VALIDATION_YE.md",
    "docs/ENGINEERING_RISK_REGISTER.md",
    "docs/TRACEABILITY_AND_EXIT_GATES.md",
    "data/measurements/cm5_bench_power_template.csv",
    "docs/OPEN_SOURCE_HUB_UI.md",
    "src/opensmartphone/hub_service.py",
    "src/opensmartphone/hub_server.py",
    "src/opensmartphone/ui/index.html",
    "src/opensmartphone/ui/app.css",
    "src/opensmartphone/ui/app.js",
    "prototype/ui/index.html",
    "prototype/ui/app.css",
    "prototype/ui/app.js",
    "tests/test_hub_service.py",
    "scripts/install_hub_user.sh",
    "packaging/systemd/user/opensmartphone-hub.service",
    "packaging/desktop/opensmartphone-hub.desktop",
    "pyproject.toml",
)

def main() -> int:
    missing = [name for name in REQUIRED_FILES if not (ROOT / name).is_file()]
    errors = []
    for name in REQUIRED_FILES:
        path = ROOT / name
        if path.is_file() and path.stat().st_size == 0:
            errors.append(f"Empty required artifact: {name}")
    if missing or errors:
        print("FAIL: repository governance artifacts incomplete")
        for name in missing:
            print(f"  missing: {name}")
        for error in errors:
            print(f"  {error}")
        return 1
    for asset in ("index.html", "app.css", "app.js"):
        packaged = ROOT / "src/opensmartphone/ui" / asset
        prototype = ROOT / "prototype/ui" / asset
        if packaged.is_file() and prototype.is_file() and packaged.read_bytes() != prototype.read_bytes():
            errors.append(f"UI asset mirror drift: {asset}")
    if errors:
        print("FAIL: repository consistency errors")
        for error in errors:
            print(f"  {error}")
        return 1
    template = (ROOT / "data/measurements/cm5_bench_power_template.csv").read_text(encoding="utf-8")
    if "TEMPLATE_ONLY" not in template:
        print("FAIL: measurement template must be explicitly marked TEMPLATE_ONLY")
        return 1
    print(f"PASS: {len(REQUIRED_FILES)} governance and measurement artifacts present")
    print("NOTE: presence checks do not validate electrical design or physical hardware.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
