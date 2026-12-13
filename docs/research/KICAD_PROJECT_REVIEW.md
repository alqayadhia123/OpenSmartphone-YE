# KiCad project and library review — 2026-12-13

Repository metadata, README and root LICENSE paths were checked for selected public repositories. This is a preliminary source review, not an electrical design audit. No external design files have been copied into this project.

| Repository | Evidence inspected | License evidence | Decision |
|---|---|---|---|
| OLIMEX/ESP32-DevKit-LiPo | README and root LICENSE inspected. README explicitly separates hardware, software and documentation terms. | Hardware Apache-2.0; software GPL-3.0; documentation CC BY-SA 3.0. Root LICENSE text is Apache-2.0; check file-level notices before copying. | Best reference for power/charging architecture study; not a drop-in phone power design. |
| BrijModi/ESP32-Dev-Kit-Clone | README lists KiCad 9 project, schematic, PCB, 3D STEP and BOM. Root LICENSE lookup returned 404. | NOASSERTION | Reference only; do not copy or redistribute. |
| rhammell/esp32-dev-board | README describes ESP32-S3 board and BOM; root LICENSE inspected. | GPL-3.0 | Reference only; inspect individual hardware file notices and license applicability before reuse. |
| chethandr2428-sketch/PCB-Design-Learning. | README describes an LED learning workflow and explicitly warns DRC is not proof of electrical correctness. Root LICENSE lookup returned 404. | NOASSERTION | Learning reference only; no copying. |
| KiCad/kicad-symbols | GitHub repository README returns a 301 redirect to the official GitLab library repository. | Not established from GitHub mirror. Official KiCad license page says libraries CC-BY-SA 4.0. | Use official KiCad library source; record exact revision. |
| KiCad/kicad-footprints | GitHub repository README returns a 301 redirect to the official GitLab library repository. | Not established from GitHub mirror. Official KiCad license page says libraries CC-BY-SA 4.0. | Use official KiCad library source; record exact revision. |

## Official learning sources
- KiCad Getting Started: https://docs.kicad.org/master/en/getting_started_in_kicad/getting_started_in_kicad.html
- KiCad license information: https://www.kicad.org/about/licenses/
- KiCad CLI: https://docs.kicad.org/master/en/cli/cli.html
- Phil's Lab #65: https://www.youtube.com/watch?v=aVUqaB0IMh4
- Phil's Lab courses: https://www.phils-lab.net/courses

## Reuse rules
Do not assume repository visibility means an open-source license. Confirm the root license and per-file headers, exact commit, hardware documentation license, third-party library notices, datasheet redistribution terms and attribution requirements before copying or modifying files.
