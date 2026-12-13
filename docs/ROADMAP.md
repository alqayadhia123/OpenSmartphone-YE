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
- [x] Modular prototype 0.1 execution plan, interface matrix and engineering decision log.
- [ ] Create native KiCad LED project and validate ERC/DRC on an installed KiCad version.
- [ ] Inspect all exported Gerber/drill layers in Gerber Viewer.
- [ ] Complete compute candidate comparison and record the selected module/carrier.
- [ ] Confirm Yemen target-operator network compatibility before modem selection.

## v0.4 — Linux board bring-up (blocked on compute selection)
- [ ] Select ARM board/module using official datasheets and support matrix.
- [ ] Boot reproducible Linux image; record kernel, DTB, bootloader and firmware.
- [ ] Validate storage, USB, networking and thermal behavior.
- [ ] Select and validate exact display/touch assembly and drivers.

## v0.5 — cellular/peripherals (blocked on modem and carrier)
- [ ] Confirm target operator technology, bands, SIM provisioning, VoLTE profile and regulatory constraints.
- [ ] Select exact modem SKU/firmware only after operator compatibility gate.
- [ ] LTE attach/data via ModemManager.
- [ ] GNSS and audio routing.
- [ ] Voice/SMS/VoLTE as independent verified tests.

## v0.6 — power/mechanical
- [ ] Measure idle/peak subsystem loads using current-limited bench power.
- [ ] Reviewed battery/charger/PMIC design and protected bench tests.
- [ ] KiCad schematic/PCB only after interfaces and exact components are frozen.
- [ ] FreeCAD enclosure after thermal, mechanical and RF constraints are known.

## v1.0 — prototype validation
- [ ] Full test matrix, security, regulatory and repairability reviews.
- [ ] Publish evidence bundle only after human review and license decision.
