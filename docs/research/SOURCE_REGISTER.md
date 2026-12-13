# Source Register — v0.3.0

Review date: 2026-12-13. GitHub repository metadata and selected root files were inspected. This is not a complete code audit. No third-party source code or KiCad project files were copied.

| Project | Source | Inspected evidence | License status | Decision |
|---|---|---|---|---|
| SPIRIT smartphone | https://github.com/SPIRIT-org/SPIRIT | GitHub lookup of V3lectronics/SPIRIT resolves to SPIRIT-org/SPIRIT; README references V3lectronics wiki/contribution material. Root LICENSE lookup returned 404. | NOASSERTION | Reference only; no copying. |
| OURS Project | https://github.com/evanman83/OURS-project | README says v1 completed in 2024 and v2 in progress; root LICENSE is GNU GPL version 3. | GPL-3.0 | Build reference; no files copied. |
| MobileLinux | https://github.com/d4rks1d33/MobileLinux | README describes device definitions and mainline-kernel focus; root LICENSE is GPL version 3. | GPL-3.0 | Reference only; no files copied. |
| Phosh | https://github.com/PhoshMobi/phosh | README describes Wayland mobile shell, states GPL-3.0-or-later; COPYING fetched. | GPL-3.0-or-later | Candidate shell on supported board. |
| ModemManager | https://github.com/linux-mobile-broadband/ModemManager | README describes D-Bus modem abstraction, SPDX GPL-2.0-or-later; COPYING fetched. | GPL-2.0-or-later | Candidate modem control layer. |
| OLIMEX ESP32-DevKit-LiPo | https://github.com/OLIMEX/ESP32-DevKit-LiPo | README and root LICENSE inspected; README separates hardware, software and documentation terms. | Hardware Apache-2.0; software GPL-3.0; docs CC BY-SA 3.0 | Power/charging reference only; not a phone power design. |
| BrijModi ESP32 Dev Kit Clone | https://github.com/BrijModi/ESP32-Dev-Kit-Clone | README lists KiCad 9 project, schematic, PCB, STEP and BOM; root LICENSE returned 404. | NOASSERTION | Reference only; no copying. |
| rhammell ESP32 Dev Board | https://github.com/rhammell/esp32-dev-board | README and root LICENSE inspected; ESP32-S3 design with BOM. | GPL-3.0 | Reference only; review file-level notices before reuse. |
| PCB Design Learning | https://github.com/chethandr2428-sketch/PCB-Design-Learning. | README documents LED-to-Gerber workflow; LICENSE returned 404. | NOASSERTION | Learning reference only; no copying. |
| KiCad symbols/footprints | https://gitlab.com/kicad/libraries | GitHub mirrors redirect to official GitLab library repositories. Official KiCad license page reviewed. | CC-BY-SA 4.0 for official libraries | Use official library distribution; pin exact revision. |
| PinePhone | https://pine64.org/documentation/PinePhone/Software/ | Official software docs list mobile Linux systems and incomplete features. | Per component | Integration reference, not BOM. |
| postmarketOS | https://postmarketos.org/ | Official project/device support and package metadata required; package licenses vary. | Per package | Check exact board port. |
| LVGL | https://lvgl.io/docs/open/introduction/license | Official license page. | MIT (recheck selected version) | Optional MCU UI, not full phone shell. |
| KiCad | https://www.kicad.org/about/licenses/ | Official license page. | Program GPL-3.0-or-later (majority); docs GPL-3.0-or-later or CC-BY 3.0-or-later; libraries CC-BY-SA 4.0 | Keep license boundaries separate. |

## Learning resources
- Official Getting Started: https://docs.kicad.org/master/en/getting_started_in_kicad/getting_started_in_kicad.html
- Official CLI documentation: https://docs.kicad.org/master/en/cli/cli.html
- Phil's Lab #65: https://www.youtube.com/watch?v=aVUqaB0IMh4
- Phil's Lab courses: https://www.phils-lab.net/courses

## Reuse policy
Before vendoring code or design files, inspect exact commit, file-level SPDX/copyright, submodules, transitive dependencies, hardware documentation license, datasheet redistribution terms and license compatibility. Keep a third-party notices inventory.
