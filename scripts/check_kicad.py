#!/usr/bin/env python3
"""Run KiCad ERC/DRC where CLI and native design files are available."""
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
KICAD = shutil.which("kicad-cli")
PROJECTS = list((ROOT / "hardware/kicad").rglob("*.kicad_pro"))
if not KICAD:
    print("BLOCKED: kicad-cli is not installed; native ERC/DRC cannot run here.")
    sys.exit(2)
if not PROJECTS:
    print("BLOCKED: no native .kicad_pro project exists yet; learning exercise is a circuit brief/BOM/SPICE netlist.")
    sys.exit(2)
failed = False
for project in PROJECTS:
    stem = project.with_suffix("")
    sch = stem.with_suffix(".kicad_sch")
    pcb = stem.with_suffix(".kicad_pcb")
    if sch.exists():
        report = project.parent / f"{project.stem}-erc.rpt"
        result = subprocess.run([KICAD, "sch", "erc", "--exit-code-violations", "--output", str(report), str(sch)], check=False)
        print(f"ERC {sch.relative_to(ROOT)}: exit={result.returncode}; report={report.relative_to(ROOT)}")
        failed |= result.returncode != 0
    if pcb.exists():
        report = project.parent / f"{project.stem}-drc.rpt"
        result = subprocess.run([KICAD, "pcb", "drc", "--exit-code-violations", "--output", str(report), str(pcb)], check=False)
        print(f"DRC {pcb.relative_to(ROOT)}: exit={result.returncode}; report={report.relative_to(ROOT)}")
        failed |= result.returncode != 0
sys.exit(1 if failed else 0)
