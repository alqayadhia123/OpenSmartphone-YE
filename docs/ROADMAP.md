# Roadmap

## v0.2.0 — software scaffold
- [x] Offline modem state simulator (mock only).
- [x] Read-only host tool doctor.
- [x] Standard-library tests and Windows/Linux test launchers.
- [x] Source provenance, licensing caveats and CI.

## v0.3.0 — KiCad and hardware design preparation
- [x] KiCad learning path and LED circuit brief/BOM/SPICE example.
- [x] Component catalogue CSV and SQLite generator.
- [x] KiCad project source/license review.
- [x] Conditional KiCad CLI validation helper.
- [x] Strict Gerber/Excellon export script with ERC/DRC gate, manifest, ZIP and SHA-256.
- [ ] Create native KiCad LED project and validate ERC/DRC on an installed KiCad version.
- [ ] Inspect all exported Gerber/drill layers in Gerber Viewer.
- [ ] Select and document the first real compute/modem carrier hardware.

## v0.4 — board bring-up (blocked on board selection)
- [ ] Select ARM board using datasheets and support matrix.
- [ ] Boot reproducible Linux image; record kernel, DTB and bootloader.
- [ ] Validate display, touch, Wi-Fi and Bluetooth.

## v0.5 — cellular/peripherals (blocked on modem and carrier)
- [ ] LTE attach/data via ModemManager.
- [ ] GNSS and audio routing.
- [ ] Voice/SMS/VoLTE only after carrier/device profile confirmation.

## v0.6 — power/mechanical
- [ ] Reviewed battery/charger/PMIC design and protected bench tests.
- [ ] KiCad schematic/PCB after interfaces are frozen.
- [ ] FreeCAD enclosure after thermal and RF constraints are known.

## v1.0 — prototype validation
- [ ] Full test matrix, security, regulatory and repairability reviews.
