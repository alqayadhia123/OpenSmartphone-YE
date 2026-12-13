#!/usr/bin/env python3
"""Strict KiCad fabrication export gate.

Creates a candidate Gerber/Excellon directory after clean ERC/DRC. A ZIP is
created only after the operator has visually reviewed the candidate in KiCad
Gerber Viewer and reruns this script with --confirm-visual-review.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GERBER_LAYERS = (
    "F.Cu", "B.Cu", "F.Mask", "B.Mask",
    "F.SilkS", "B.SilkS", "Edge.Cuts",
)
GERBER_SUFFIXES = (".gbr", ".gtl", ".gbl", ".gts", ".gbs", ".gto", ".gbo", ".gm1", ".gko")
DRILL_SUFFIXES = (".drl", ".xln")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run(command: list[str]) -> None:
    print("+ " + " ".join(command))
    result = subprocess.run(command, cwd=ROOT, check=False)
    if result.returncode:
        raise RuntimeError(f"Command failed with exit code {result.returncode}: {command[1:3]}")


def nonempty_files(folder: Path) -> list[Path]:
    return sorted(path for path in folder.rglob("*") if path.is_file() and path.stat().st_size > 0)


def validate_outputs(folder: Path) -> tuple[list[Path], list[Path]]:
    files = nonempty_files(folder)
    gerbers = [p for p in files if p.name.lower().endswith(GERBER_SUFFIXES)]
    drills = [p for p in files if p.name.lower().endswith(DRILL_SUFFIXES)]
    if len(gerbers) < len(GERBER_LAYERS):
        raise RuntimeError(
            f"Expected at least {len(GERBER_LAYERS)} non-empty Gerber layer files; found {len(gerbers)}."
        )
    if not drills:
        raise RuntimeError("No non-empty Excellon drill file (.drl/.xln) was generated.")
    return gerbers, drills


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", type=Path, help="Path to the native .kicad_pcb file")
    parser.add_argument("--schematic", type=Path, help="Matching .kicad_sch; defaults to board basename")
    parser.add_argument(
        "--confirm-visual-review",
        action="store_true",
        help="Create the final ZIP only after you have inspected every Gerber layer in KiCad Gerber Viewer.",
    )
    args = parser.parse_args()

    board = args.board.resolve()
    schematic = (args.schematic or board.with_suffix(".kicad_sch")).resolve()
    project = board.with_suffix(".kicad_pro")
    if not shutil.which("kicad-cli"):
        print("BLOCKED: kicad-cli is not installed. Install KiCad and ensure kicad-cli is on PATH.", file=sys.stderr)
        return 2
    if board.suffix != ".kicad_pcb" or not board.is_file():
        print(f"BLOCKED: native PCB file not found: {board}", file=sys.stderr)
        return 2
    if not schematic.is_file() or not project.is_file():
        print("BLOCKED: matching .kicad_sch and .kicad_pro are required; ERC cannot be skipped.", file=sys.stderr)
        return 2

    stem = board.stem
    output_root = ROOT / "hardware/kicad/manufacturing"
    candidate = output_root / f"{stem}-candidate"
    reports = candidate / "reports"
    gerber_dir = candidate / "gerbers"
    drill_dir = candidate / "drill"
    if candidate.exists():
        shutil.rmtree(candidate)
    reports.mkdir(parents=True)
    gerber_dir.mkdir()
    drill_dir.mkdir()

    try:
        run([
            "kicad-cli", "sch", "erc", "--severity-all", "--exit-code-violations",
            "--output", str(reports / f"{stem}-erc.rpt"), str(schematic),
        ])
        run([
            "kicad-cli", "pcb", "drc", "--severity-all", "--exit-code-violations",
            "--format", "report", "--output", str(reports / f"{stem}-drc.rpt"), str(board),
        ])
        run([
            "kicad-cli", "pcb", "export", "gerbers",
            "--output", str(gerber_dir),
            "--layers", ",".join(GERBER_LAYERS),
            "--check-zones", str(board),
        ])
        run([
            "kicad-cli", "pcb", "export", "drill",
            "--output", str(drill_dir),
            "--format", "excellon",
            "--drill-origin", "absolute",
            str(board),
        ])
        gerbers, drills = validate_outputs(candidate)
    except (RuntimeError, OSError) as error:
        print(f"FABRICATION EXPORT FAILED: {error}", file=sys.stderr)
        print(f"Candidate files (if any) retained for diagnosis: {candidate}")
        return 1

    source_dir = candidate / "source"
    source_dir.mkdir()
    shutil.copy2(board, source_dir / board.name)
    shutil.copy2(schematic, source_dir / schematic.name)
    shutil.copy2(project, source_dir / project.name)

    report = {
        "status": "CANDIDATE_NOT_FOR_FABRICATION",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "board": board.name,
        "schematic": schematic.name,
        "layers_requested": list(GERBER_LAYERS),
        "gerber_files": [p.relative_to(candidate).as_posix() for p in gerbers],
        "drill_files": [p.relative_to(candidate).as_posix() for p in drills],
        "erc": "PASS (kicad-cli exit code 0 with --severity-all)",
        "drc": "PASS (kicad-cli exit code 0 with --severity-all)",
        "visual_review": "PENDING",
        "manufacturer_rule_review": "PENDING",
        "electrical_and_safety_review": "PENDING",
        "source_sha256": {
            board.name: sha256_file(board),
            schematic.name: sha256_file(schematic),
            project.name: sha256_file(project),
        },
        "notice": "A clean ERC/DRC is not proof of electrical correctness, manufacturability, safety, or regulatory compliance.",
    }
    (candidate / "FABRICATION_MANIFEST.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    (candidate / "REVIEW_REQUIRED.txt").write_text(
        "NOT FOR FABRICATION until all manual release gates are complete.\n"
        "1. Open every Gerber layer and drill file in KiCad Gerber Viewer.\n"
        "2. Confirm outline is closed, copper/mask/silkscreen polarity and alignment are correct.\n"
        "3. Confirm PTH/NPTH drill files, hole sizes and origin match the board.\n"
        "4. Review the 3D board view for mechanical collisions and connector orientation.\n"
        "5. Compare board stack-up, copper weight, min trace/space, annular ring and drill limits with the chosen fab.\n"
        "6. Complete electrical, thermal, battery, RF/EMC and regulatory reviews as applicable.\n"
        "7. Only then rerun with --confirm-visual-review to create a ZIP marked REVIEWED_BY_OPERATOR.\n",
        encoding="utf-8",
    )

    print(f"ERC: PASS; DRC: PASS; Gerber files: {len(gerbers)}; drill files: {len(drills)}")
    print(f"Candidate output: {candidate}")
    if not args.confirm_visual_review:
        print("ZIP NOT CREATED: inspect the candidate in KiCad Gerber Viewer, then rerun with --confirm-visual-review.")
        return 3

    report["status"] = "REVIEWED_BY_OPERATOR_NOT_CERTIFIED"
    report["visual_review"] = "Operator attested via --confirm-visual-review; retain screenshots/review record separately."
    (candidate / "FABRICATION_MANIFEST.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    (candidate / "REVIEW_REQUIRED.txt").write_text(
        "Operator confirmed visual review. This package is not certified as electrically safe or universally manufacturable.\n"
        "Fabricator must independently validate stack-up, capabilities, drill files and Gerber interpretation.\n",
        encoding="utf-8",
    )

    output_root.mkdir(parents=True, exist_ok=True)
    archive = output_root / f"{stem}-fabrication.zip"
    archive.unlink(missing_ok=True)
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as bundle:
        for path in sorted(candidate.rglob("*")):
            if path.is_file():
                bundle.write(path, path.relative_to(candidate).as_posix())
    digest = sha256_file(archive)
    archive.with_suffix(".zip.sha256").write_text(f"{digest}  {archive.name}\n", encoding="ascii")
    print(f"FABRICATION REVIEW PACKAGE CREATED: {archive}")
    print(f"SHA-256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
