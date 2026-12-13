# Prototype 0.1 — Subsystem Interface Matrix

**Status:** preliminary planning matrix. Values marked TBD must be resolved from exact manufacturer documentation before wiring or schematic capture.

| Subsystem | Candidate / direction | Interface to verify | Required evidence | Current state |
|---|---|---|---|---|
| Main compute | Raspberry Pi Compute Module family; candidate only | Carrier-specific display, USB, PCIe, I2C, SPI, UART, GPIO, audio, power | Exact module + carrier datasheets, pinout, Linux support matrix, power/thermal data | Not selected |
| Carrier board | Existing supported carrier for bench bring-up | Module connector, power input, exposed I/O, storage/boot | Schematic, connector pinout, revision, availability | Not selected |
| Display | Complete panel assembly | DSI / HDMI / SPI / eDP as supported by chosen compute | Panel P/N, controller, resolution, brightness, pinout, voltage, driver | TBD |
| Touch | Controller matched to panel | I2C / USB / SPI / integrated interface | Touch IC, interrupt/reset, Linux driver, calibration path | TBD |
| Cellular modem | Replaceable certified module | USB / PCIe / UART; SIM interface; antenna ports | Exact SKU/firmware, supported RAT/bands, carrier acceptance, certifications, antenna design | Blocked on operator validation |
| Wi-Fi / Bluetooth | Prefer compute/carrier-supported module initially | SDIO / PCIe / USB / UART | Chipset, firmware, kernel support, regulatory status | TBD |
| Audio | Codec + amp + mic/speaker modules | I2S / PCM / USB / analog | Codec P/N, pinout, audio routing, driver and acoustic test | Deferred |
| Camera | Optional later subsystem | CSI / USB | Sensor P/N, lane mapping, driver, optics and mechanical data | Deferred |
| Power input | Current-limited bench supply | Carrier input and documented rails | Input range, polarity, transient/peak current, thermal limits | Bench-only first |
| Battery / charger | No design yet | Cell, charger, PMIC, protection, fuel gauge | Selected cell datasheet, charge profile, protection and thermal review | Blocked |
| Auxiliary MCU | ESP32-S3 / STM32 only if needed | UART / I2C / SPI / GPIO | Defined function, voltage domains, firmware and fault behavior | Optional |
| Enclosure | FreeCAD or equivalent after board freeze | Mechanical stack-up, antenna keep-outs, thermal path | Dimensioned drawings, service access, thermal/RF review | Deferred |

## Interface freeze rules

1. Do not wire modules based on connector shape or a generic interface label alone.
2. Confirm signal voltage, direction, pin mapping, pull-ups, timing, current and connector orientation from the exact revision datasheet.
3. Do not connect a display until its controller, pinout, logic voltage and backlight requirements are known.
4. Do not connect or transmit through a cellular RF path until module, antenna, bands, operator and regulatory constraints are reviewed.
5. Do not connect a lithium cell to an unreviewed charger or power circuit.
6. Record level shifting, power sequencing, reset, interrupt and shutdown behavior for each interface.
7. Keep compute, modem and power domains separable so modules can be replaced without redesigning the whole prototype.

## Minimum bring-up test sequence

| ID | Test | Pass condition | Status |
|---|---|---|---|
| IF-001 | Compute power-on | Stable boot within documented input range; no thermal/power fault | NOT RUN |
| IF-002 | Linux identity capture | Image, bootloader, kernel, DTB and firmware versions recorded | NOT RUN |
| IF-003 | Storage and USB | Read/write and device enumeration pass | NOT RUN |
| IF-004 | Display | Native mode stable; no artifacts during a defined soak test | BLOCKED |
| IF-005 | Touch | Coordinates, orientation and calibration pass | BLOCKED |
| IF-006 | Wi-Fi/Bluetooth | Scan/connect and basic transfer tests pass where supported | NOT RUN |
| IF-007 | Modem discovery | Exact modem enumerates and is identified without initiating registration | BLOCKED |
| IF-008 | Cellular data | Operator-approved test SIM attaches and transfers data | BLOCKED |
| IF-009 | Voice/SMS/VoLTE | Each feature independently verified with target carrier | BLOCKED |
| IF-010 | Power profile | Idle/peak current and thermal profile recorded under repeatable loads | NOT RUN |
| IF-011 | Battery safety | Reviewed protection/charging tests pass on selected hardware | BLOCKED |
