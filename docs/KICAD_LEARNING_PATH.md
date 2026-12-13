# KiCad Learning Path and Project Integration

## Goal
Learn the complete electronic-design workflow and prepare a disciplined hardware-design workspace for OpenSmartphone-YE. This is a training path, not a claim that the phone PCB has been designed.

## Official learning sequence
1. Install a supported stable KiCad release from https://www.kicad.org/download/.
2. Start with the official Getting Started guide: https://docs.kicad.org/master/en/getting_started_in_kicad/getting_started_in_kicad.html
3. Create a project and understand .kicad_pro, .kicad_sch, and .kicad_pcb.
4. Draw the LED indicator schematic in hardware/kicad/learning/led_indicator/README.md.
5. Annotate symbols, wire nets, run Electrical Rules Checker (ERC), and resolve every unexplained violation.
6. Assign footprints from the installed KiCad libraries; verify package dimensions and pin numbering against each component datasheet.
7. Update PCB from schematic, define stack-up and manufacturer rules, place components, route, add copper zones and silkscreen.
8. Run Design Rules Checker (DRC), inspect 3D view, then export Gerber, drill, BOM and position files.
9. Compare generated outputs with the source project and archive the KiCad version, library revision and design-rule settings.

## Automated fabrication workflow
Use [the strict release procedure](KICAD_FABRICATION_RELEASE.md) and [manufacturing instructions](../hardware/kicad/manufacturing/README.md). The exporter:
- Requires matching .kicad_pro, .kicad_sch and .kicad_pcb files.
- Runs ERC and DRC with all severities enabled; any reported violation blocks export.
- Exports F.Cu, B.Cu, F.Mask, B.Mask, F.SilkS, B.SilkS and Edge.Cuts as separate Gerber files.
- Exports Excellon drill data.
- Produces a candidate directory first; the final ZIP is gated by a separate operator visual-review confirmation.
- Writes a manifest and SHA-256 sidecar for traceability.

## Recommended supplementary learning
- Phil's Lab full KiCad STM32 PCB walkthrough: https://www.youtube.com/watch?v=aVUqaB0IMh4 (KiCad 6-era UI; principles remain useful, but menu names may differ).
- Phil's Lab courses: https://www.phils-lab.net/courses (schematic, footprints, stack-up, layout, DRC and fabrication topics).
- KiCad CLI reference: https://docs.kicad.org/9.0/en/cli/cli.html
- KiCad Like a Pro: optional book; verify edition and KiCad version before purchase. Do not treat a book or course as a substitute for datasheets and ERC/DRC.

## Practical sequence for this repository
| Stage | Deliverable | Exit criterion |
|---|---|---|
| Beginner | LED indicator schematic | ERC reviewed; no unexplained errors |
| Beginner | Footprint assignment | Pin/pad mapping checked against datasheets |
| Beginner | 2-layer PCB | Board outline, placement and routing complete |
| Beginner | DRC and manufacturing export | Zero unapproved ERC/DRC violations; Gerbers inspected |
| Intermediate | ESP32 development board study | Power, USB, reset/boot and RF keep-out reviewed |
| Advanced | Phone subsystem schematics | Interfaces, power budget and selected datasheets frozen |

## Important limitations
- The current repository has no native KiCad project/board; ERC/DRC and Gerber export have not been run.
- The LED project currently provides a circuit brief, BOM data and SPICE netlist; it is not yet a native .kicad_pro/.kicad_sch/.kicad_pcb project.
- The component catalogue contains generic training parts, not an approved purchasing BOM.
- Never fabricate a PCB from a tutorial design without electrical review, footprint verification, manufacturer design-rule checks and prototype testing.
