# OpenSmartphone-YE Prototype 0.1 — Execution Plan

**Status:** engineering plan / candidate evaluation. This document does not claim that hardware has been selected, purchased, assembled or validated.

## 1. Objective

Build a bench-top, modular Linux smartphone prototype that proves subsystem integration before designing a custom motherboard. The first milestone is not a production phone and does not promise carrier voice/SMS support.

## 2. Provisional platform direction

- **Compute candidate:** Raspberry Pi Compute Module family (evaluate current supported generations and carrier options). It is a candidate only; no SKU is frozen.
- **Cellular:** independently replaceable modem module. Do not select a modem until Yemen target-operator technology, bands, SIM provisioning, VoLTE and regulatory requirements are confirmed.
- **Display/touch:** separately selected panel and touch controller with documented controller IC, interface, voltage, resolution, brightness, connector and Linux driver support.
- **Auxiliary control:** optional ESP32-S3 or STM32 only where a defined low-level peripheral/power-control requirement justifies it. Neither is the main application processor.
- **Power:** current-limited bench supply for early bring-up. No battery pack or custom charger/PMIC design until cell, charge profile, peak loads, thermal limits and protection requirements are specified.
- **Software:** reproducible Linux image first. Evaluate Phosh or another maintained mobile shell after basic board support, display and input work. Android/AOSP remains deferred pending board-specific BSP, kernel, device tree, HAL and verified boot support.

## 3. Work packages and exit criteria

### WP0 — requirements freeze
- Define target dimensions, display size/resolution, minimum compute performance, memory/storage, target operators and essential phone functions.
- Record each requirement as mandatory, desirable or deferred.
- **Exit:** approved requirements baseline and unresolved-question register.

### WP1 — compute platform evaluation
Compare at least two currently supportable ARM compute options using official datasheets and vendor documentation:
- CPU/SoC generation, RAM options, storage/boot path.
- Display interfaces and supported modes.
- USB host/device, PCIe, I2C, SPI, UART, GPIO and audio.
- Linux kernel/BSP lifecycle, upstream status and security update path.
- Carrier-board availability, thermal envelope, power input and documented supply availability.
- Module/carrier cost and licensing/provenance.

**Exit:** comparison matrix with citations and a recorded decision. Raspberry Pi Compute Module remains provisional until this gate passes.

### WP2 — display and touch selection
- Shortlist complete display assemblies, not just interface types.
- Record panel part number, controller IC, resolution, active area, brightness, viewing angles, interface, connector/pinout, logic voltage, backlight requirements and Linux driver.
- Record touch controller, interface, interrupt/reset pins, driver and calibration support.
- Prefer a documented assembly with a known-good Linux driver over an unverified bare panel.

**Exit:** exact panel/controller datasheets and a verified compatibility path for the selected compute carrier.

### WP3 — Linux boot and basic I/O
- Boot a reproducible vendor-supported Linux image from the compute module.
- Record image checksum, bootloader, kernel, device tree, firmware and package versions.
- Verify storage, USB, networking, thermal monitoring and clean shutdown.
- **Exit:** reproducible boot evidence and a test log; no claims based only on a successful image build.

### WP4 — display and input
- Bring up display at native resolution and validate brightness/backlight.
- Validate touch coordinates, orientation, calibration, multi-touch if supported, suspend/resume and input latency.
- **Exit:** repeatable display/touch test report with photos or logs.

### WP5 — modem integration (gated)
- Confirm target operator network technology and bands using operator documentation and field verification.
- Confirm exact modem SKU, firmware, regional certifications, antenna requirements, SIM provisioning and VoLTE profile.
- Use ModemManager for discovery and controlled data attach only after the compatibility gate.
- Voice, SMS, emergency calling and VoLTE are separate test cases and must not be inferred from LTE data attach.
- **Exit:** documented operator/SKU compatibility and bench test evidence. If unresolved, retain a modem simulator and mark cellular integration blocked.

### WP6 — power, audio, camera and enclosure
- Measure subsystem idle/peak current on a current-limited supply before designing power rails.
- Select audio codec/amplifier/microphones/speakers and camera only after interface and driver verification.
- Design a battery/charger/PMIC subsystem only with a selected cell and a reviewed protection/thermal design.
- Create enclosure CAD only after mechanical dimensions, thermal behavior, antenna keep-outs and serviceability constraints are known.
- **Exit:** subsystem-specific test evidence and safety review.

### WP7 — custom PCB
- Freeze interfaces and exact component part numbers first.
- Create native KiCad schematic and PCB; validate ERC/DRC with the actual installed KiCad version.
- Check footprints against manufacturer drawings and inspect every Gerber/drill layer.
- Apply the intended fabricator's design rules and obtain independent review.
- **Exit:** reviewed fabrication package. ERC/DRC alone is not a safety or compliance certification.

## 4. Initial system boundary

The first prototype is a bench assembly of replaceable modules and cables. It is not a custom smartphone motherboard. Keep these domains separated:
1. Application compute and Linux.
2. Cellular modem and RF/antenna path.
3. Display and touch.
4. Audio and camera.
5. Power conversion and battery protection.
6. Optional auxiliary controller.

## 5. Mandatory evidence

Every test record must include:
- Test ID, date, operator and hardware revisions.
- Exact module/SKU and datasheet revision.
- Software image, kernel, driver and configuration versions.
- Test setup, instruments and calibration status where applicable.
- Procedure, expected result, actual result, logs and artifacts.
- Status: PASS, FAIL, BLOCKED or NOT RUN.
- Known limitations and next action.

## 6. Explicit non-claims

At this stage there is no verified hardware prototype, no confirmed Yemen carrier compatibility, no modem attach/call/SMS/VoLTE result, no validated battery system, no RF certification, no custom PCB release and no Android port. A passing software CI run does not validate hardware.
