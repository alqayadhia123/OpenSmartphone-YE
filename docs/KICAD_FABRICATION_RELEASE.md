# KiCad ERC, DRC and fabrication release procedure

## Required pre-export checks
- ERC in Schematic Editor, with all severities reviewed.
- DRC in PCB Editor, with all severities reviewed.
- 3D Viewer review for component orientation and mechanical collisions.
- Manufacturer capability review: layer stack-up, copper weight, min trace/space, annular ring, drill sizes, board thickness and finish.
- Electrical review of all nets and component ratings; safety review for power/battery circuits.

## CLI release workflow
The repository script `scripts/export_fabrication.py` performs strict ERC/DRC and exports separate Gerber layers plus Excellon drill files. It uses the documented KiCad CLI commands:
- `kicad-cli sch erc --severity-all --exit-code-violations`
- `kicad-cli pcb drc --severity-all --exit-code-violations`
- `kicad-cli pcb export gerbers`
- `kicad-cli pcb export drill --format excellon`

The script blocks on any ERC/DRC violation. It writes a candidate folder first. After the operator inspects every output in KiCad Gerber Viewer, they may rerun with `--confirm-visual-review` to create a ZIP and SHA-256 file.

Official CLI reference: https://docs.kicad.org/9.0/en/cli/cli.html

## Output layers
- F.Cu / B.Cu: front/back copper.
- F.Mask / B.Mask: solder mask.
- F.SilkS / B.SilkS: component legends.
- Edge.Cuts: board perimeter.
- Excellon: plated/non-plated drill data as emitted by KiCad.

Copper inner layers must be added to the requested layer list if the selected board is multilayer. The current default is deliberately a two-layer training board.

## Important distinction
A zero-violation ERC/DRC report and visually correct Gerbers are necessary release checks, not proof that the circuit is electrically correct, safe, compliant or guaranteed to manufacture. Never submit a package until the exact board revision, fabricator rules and engineering reviews are signed off.
