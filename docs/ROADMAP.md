# Roadmap

## v0.2.0 — software scaffold
- [x] Offline modem state simulator (mock only).
- [x] Read-only host tool doctor.
- [x] Standard-library tests and Windows/Linux test launchers.
- [x] Source provenance, licensing caveats and CI.
- [ ] Real ModemManager D-Bus adapter on a supported Linux host.

## v0.3 — board bring-up (blocked on board selection)
- [ ] Select ARM board using datasheets and support matrix.
- [ ] Boot reproducible Linux image; record kernel, DTB and bootloader.
- [ ] Validate display, touch, Wi-Fi and Bluetooth.

## v0.4 — cellular/peripherals (blocked on modem and carrier)
- [ ] LTE attach/data via ModemManager.
- [ ] GNSS and audio routing.
- [ ] Voice/SMS/VoLTE only after carrier/device profile confirmation.

## v0.5 — power/mechanical
- [ ] Reviewed battery/charger/PMIC design and protected bench tests.
- [ ] KiCad schematic/PCB after interfaces are frozen.
- [ ] FreeCAD enclosure after thermal and RF constraints are known.

## v1.0 — prototype validation
- [ ] Full test matrix, security, regulatory and repairability reviews.
