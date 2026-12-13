# Subsystem Interface Control Document (ICD) & Power Sequencing

**Project:** OpenSmartphone-YE (Prototype 0.1 / v0.4 architecture alignment)  
**Verification state:** Design specification only. Exact carrier, modem, display, and power components remain TBD.  
**Safety note:** Values below are interface hypotheses and review targets, not wiring instructions or approved electrical limits.

## 1. Subsystem interface matrix

| Subsystem | Candidate interface | Logic / signaling | Candidate power domain | Protection / isolation requirement | Validation gate |
|---|---|---|---|---|---|
| Compute core (CM5 evaluation candidate) | PCIe Gen 2 x1, USB, MIPI DSI, I2C, UART; exact ports depend on CM5 IO Board/carrier | Pin-specific; do not assume all GPIO are 1.8 V or 3.3 V tolerant | 5 V input to CM5 platform; board/module rails are implementation-dependent | Current-limited bench source; prevent UART/USB back-powering; verify pin mux and connector mapping against official schematics | Gate 1: Linux boot, serial console, stable supply |
| Cellular modem (replaceable) | USB 2.0/3.x or PCIe as selected; UART/AT and control GPIO only if exposed by exact SKU | Often 1.8 V UART/GPIO but SKU-specific; level-shift only after datasheet confirmation | Dedicated modem rail; 3.8 V is a candidate nominal only, not universal | Datasheet-derived transient response, bulk capacitance, ESD/TVS and level translation; do not choose values before SKU selection | Gate 2: enumeration, bands, registration and mmcli evidence |
| Display and touch | MIPI DSI lane count per panel; I2C/SPI touch; reset/interrupt/backlight control | DSI electrical interface is differential; control and touch levels are panel-specific | Logic and backlight rails per panel datasheet | ESD protection on external touch/control lines; controlled-impedance routing and EMI review for high-speed lanes | Gate 3: DRM/KMS, display modes and touch input events |
| SIM and RF front end | Modem SIM interface per module; U.FL/MHF/SMA connector and RF path per selected modem/antenna | SIM voltage selected by modem; RF coax/trace per vendor reference design | SIM_VCC sourced by modem; RF path is not a DC power rail | SIM ESD device selected for capacitance; RF path 50 ohm with connector/antenna approved for module bands | Gate 2: SIM provisioning, operator registration, SMS/voice/VoLTE |
| Debug and console | 3-wire UART (TX/RX/GND), if exposed | Match actual I/O voltage; no assumption of 3.3 V TTL | No VCC connection from USB-UART adapter | Common ground as required; current-limited adapter; series resistance/isolation only as justified by interface and safety review | Gate 0: safe bench bring-up |

## 2. Power-up sequencing — provisional state machine

1. Stage 0 — unpowered inspection: Confirm exact board revision, connector pinout, PSU/cable rating, polarity, and absence of shorts using an appropriate meter. Keep modem, display and other optional loads disconnected initially.
2. Stage 1 — compute input: Apply the approved 5 V source to the CM5 IO platform according to official board documentation. Do not assume a 2 A current limit is sufficient for a complete CM5 boot or peripheral load. Start with a conservative limit only for a specifically defined low-load test; raise it only after checking board and PSU requirements.
3. Stage 2 — verify compute: Observe input voltage/current, boot log and thermal status. Treat internal 3.3 V/1.8 V rails and power-good signals as inaccessible unless official documentation exposes safe test points. Do not impose a generic 50 ms PG requirement without the relevant datasheet.
4. Stage 3 — peripherals: Enable display logic and touch according to the panel sequence. Keep backlight disabled until display initialization is complete.
5. Stage 4 — modem: Enable modem supply only after its rail, connector, return path, transient response and control-line voltage are validated against the exact modem hardware design guide. Apply PWRKEY timing and reset sequencing only from that module's datasheet.
6. Power-down: Stop user data activity; request orderly modem deregistration/RF shutdown only if supported by exact firmware; then disable modem and display rails according to their datasheets. Shut down Linux cleanly before removing compute input.

## 3. Prohibited assumptions

- Proposed 3.8 V modem rail, 2.5 A burst, 470 uF capacitor, TVS selection, 100 ohm UART resistors, and logic-level conversion are not approved component values.
- Do not drive a modem GPIO or UART until its absolute maximum ratings and sequencing requirements are known.
- Do not cut power based only on a generic reverse-order sequence; modem firmware may require a controlled shutdown interval.
- No hardware connection, power sequencing, RF operation, or physical test is claimed by this document.
