# Requirements — Draft 0.2

## Product intent
A repairable, modular smartphone prototype for engineering validation.

## Functional requirements
- Boot maintained Linux on an ARM application processor.
- Provide touch display and a mobile-appropriate shell.
- Provide Wi-Fi/Bluetooth through supported hardware.
- Provide LTE packet data through a replaceable modem.
- Evaluate voice/SMS/VoLTE only after exact modem and carrier support is proven.
- Provide GNSS, microphone, speaker and camera where selected hardware supports them.
- Expose battery/charging state through supported PMIC/BMS interfaces.

## Non-functional requirements
- Component provenance and licenses documented.
- Replaceable compute and modem modules where feasible.
- Secure boot and encrypted storage assessed for selected platform.
- Reproducible builds and automated software tests.
- No unverified battery or RF design.

## Acceptance
Mark PASS only with dated evidence, exact hardware/software revisions and reproducible method. Otherwise use NOT TESTED, BLOCKED or FAIL.
