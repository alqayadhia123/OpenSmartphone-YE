# KiCad Manufacturing Export Gate

This folder is reserved for generated, board-specific manufacturing candidates and reviewed ZIP packages. Do not commit empty/placeholder Gerbers.

## Prerequisites
- KiCad installed and `kicad-cli` available on PATH.
- A complete native project: matching `.kicad_pro`, `.kicad_sch`, and `.kicad_pcb`.
- Project ERC/DRC rules configured for the intended fabrication house.

## Windows
```powershell
python scripts/export_fabrication.py hardware/kicad/<project>/<board>.kicad_pcb
```

## Linux
```sh
python3 scripts/export_fabrication.py hardware/kicad/<project>/<board>.kicad_pcb
```

First run:
1. Runs schematic ERC with all severities enabled; any violation blocks export.
2. Runs PCB DRC with all severities enabled; any violation blocks export.
3. Exports separate Gerbers for F.Cu, B.Cu, F.Mask, B.Mask, F.SilkS, B.SilkS and Edge.Cuts.
4. Exports Excellon drill files.
5. Creates a candidate folder and a manifest. It deliberately does not create the final ZIP yet.

Then open the candidate Gerbers and drill files in KiCad Gerber Viewer. Review all layers, drill files, polarity, board outline and alignment. Review the 3D board view separately. Once this review has actually been completed, rerun:

```sh
python scripts/export_fabrication.py path/to/board.kicad_pcb --confirm-visual-review
```

This second run repeats ERC/DRC and export, then creates `<board>-fabrication.zip` and a SHA-256 sidecar.

## Required contents
- Separate Gerber files for all requested layers.
- Excellon drill file(s).
- ERC and DRC reports.
- Exact source `.kicad_pro`, `.kicad_sch`, `.kicad_pcb`.
- `FABRICATION_MANIFEST.json` with source hashes and review state.
- `REVIEW_REQUIRED.txt` with release limitations.

## Release caveats
- ERC/DRC passing does not prove electrical correctness, safe battery charging, thermal performance, RF/EMC compliance or regulatory approval.
- A KiCad Gerber Viewer visual check is mandatory; the script cannot honestly automate human visual inspection.
- Fabricators have different stack-up, minimum trace/space, annular ring, drill and panelization capabilities. Confirm these against the selected manufacturer's current rules.
- The current repository has no native board project; this tool is infrastructure only. No fabrication ZIP exists until a reviewed board is supplied.
