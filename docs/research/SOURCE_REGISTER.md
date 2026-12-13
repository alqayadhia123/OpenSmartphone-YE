# Source Register — v0.2.0

Review date: 2026-12-13. GitHub repository metadata and selected root files were inspected. This is not a complete code audit. No third-party source code was copied.

| Project | Source | Inspected evidence | License status | Decision |
|---|---|---|---|---|
| SPIRIT smartphone | https://github.com/SPIRIT-org/SPIRIT | GitHub lookup of V3lectronics/SPIRIT resolves to SPIRIT-org/SPIRIT, consistent with a repository rename/redirect. README describes a smartphone in development and links to V3lectronics wiki/contribution material. Root LICENSE lookup returned 404. | NOASSERTION | Architecture reference only; no copying until maintainers clarify license. |
| OURS Project | https://github.com/evanman83/OURS-project | README says v1 completed in 2024 and v2 in progress; root LICENSE is GNU GPL version 3. | GPL-3.0 | Build reference; no files copied. |
| MobileLinux | https://github.com/d4rks1d33/MobileLinux | README describes declarative device definitions, mainline kernel, distribution/desktop separation and hardware testing; root LICENSE is GNU GPL version 3. | GPL-3.0 | Strong reference for device manifest and test pipeline; no files copied. |
| Phosh | https://github.com/PhoshMobi/phosh | README describes Wayland mobile shell, states GPL-3.0-or-later; COPYING fetched. | GPL-3.0-or-later | Candidate shell on supported board. |
| ModemManager | https://github.com/linux-mobile-broadband/ModemManager | README describes DBus modem abstraction, SPDX GPL-2.0-or-later; COPYING fetched. | GPL-2.0-or-later | Candidate modem control layer. |
| PinePhone | https://pine64.org/documentation/PinePhone/Software/ | Official software docs list several Linux/mobile systems and note incomplete features. | Per component | Integration reference, not BOM. |
| postmarketOS | https://postmarketos.org/ | Official project/device support and package metadata are required; package licenses vary. | Per package | Check exact board port. |
| LVGL | https://lvgl.io/docs/open/introduction/license | Official license page. | MIT (recheck selected version) | Optional MCU UI, not full phone shell. |
| KiCad | https://www.kicad.org/about/licenses/ | Official license page. | Tool/library terms differ | PCB design tool. |
| FreeCAD | https://github.com/FreeCAD/FreeCAD | Official source repository. | Application/docs/assets terms differ | Enclosure design tool. |

## Reuse policy
Before vendoring code or design files, inspect exact commit, file-level SPDX/copyright, submodules, transitive dependencies and license compatibility. Keep a third-party notices inventory.
