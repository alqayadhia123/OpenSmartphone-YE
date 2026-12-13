# CM5 Power Validation

**Status:** test procedure and software collector only. No physical CM5/CM5IO measurements have been performed.

## Unified evidence records

Use the extended [measurement template](MEASUREMENT_TEMPLATE.csv) with one row per metric. The common contract defines ASSUMED, SIMULATED, BENCH_PARTIAL and VERIFIED_PHYSICAL levels, mandatory metadata, relative evidence paths and SHA-256 verification. The repository validator is `python scripts/validate_evidence.py`. It checks record structure and hashes only; it does not certify electrical performance or approve a gate. See [evidence schema](../../docs/EVIDENCE_SCHEMA.md), [traceability matrix](../../docs/TRACEABILITY_MATRIX.csv), and [verification gates](../../docs/VERIFICATION_GATES.md).

## Selected first-test platform

Use a Raspberry Pi Compute Module 5 (CM5) fitted to the official Compute Module 5 IO Board (CM5IO). For the initial baseline, power CM5IO through its USB-C power input (J11) using a compatible, known-good 5 V / 5 A USB-PD supply. A 5 V / 3 A source is supported with a reduced peripheral-current allowance; do not treat it as equivalent when testing peripheral loads.

This choice is for bench validation, not the final handset architecture. Do not substitute a custom carrier, battery pack, charger, or PMIC during the baseline test.

## Electrical acceptance reference

The CM5 main 5 V input operating range is **4.75 V to 5.25 V**. The rail should rise monotonically to at least 4.75 V and remain above that level during operation. Measure the rail on the board, not only at the PSU output.

CM5IO's USB-C input negotiates 5 V / 5 A with a compatible supply. Actual current depends on CM5 workload and attached peripherals. Start with the official PSU and a minimal peripheral set.

## Instrumentation

Required:
- Oscilloscope with a properly rated ×10 probe.
- Short ground spring or very short ground connection.
- DMM for a static cross-check.
- CM5IO and CM5, with exact module variant and board revision recorded.

Recommended:
- A current probe around the USB-C cable, or a reputable USB-PD analyzer explicitly rated for the negotiated 5 A profile. An inline analyzer can affect negotiation; verify that it preserves the required PD profile before relying on it.
- Ambient temperature measurement.

### Safe probe points

For an initial board-rail observation, use the CM5IO 40-pin GPIO header's 5 V pin (physical pin 2 or 4) and a nearby GND pin (for example physical pin 6), after checking the board revision's official pinout. This observes the board's 5 V rail, not the voltage drop at the PSU end of the cable.

- Connect the probe tip to 5 V and the ground spring to GND only.
- Never attach the oscilloscope ground clip to 5 V.
- Confirm the oscilloscope input and probe are rated for the voltage and transient environment.
- Keep the probe ground loop short to avoid false ringing.
- Do not probe exposed fine-pitch connectors or modify the board to create a test point for this baseline.

Use DC coupling first to capture startup level and droop. Then use AC coupling or an appropriate vertical offset/range to inspect ripple and transient noise. Record probe attenuation, bandwidth limit, sample rate, timebase, vertical scale and instrument model.

## Software evidence

Run the read-only collector after each boot:

```sh
sudo sh scripts/collect_power_status.sh
```

The collector stores:
- `vcgencmd get_throttled`, when available;
- PMIC ADC readings, when the firmware exposes the requested channel;
- kernel and boot logs;
- OS, kernel, board and device information;
- optional thermal/sensor readings;
- a SHA-256 manifest for the captured files.

A missing command or unavailable ADC channel is recorded as unavailable; it is not interpreted as a pass. The collector does not change GPIO, power state, clock settings, or system configuration.

## Initial pass/fail rules

**PASS for the measured configuration only** when:
1. Board 5 V rail remains within 4.75–5.25 V during startup and the defined operating test.
2. No captured transient crosses below 4.75 V at the measurement point.
3. `get_throttled` reports `0x0` after the test and no historical undervoltage flag is present for the test boot.
4. No unexplained reset, brownout, or undervoltage kernel event appears.
5. Instrument settings, setup, artifacts and exact hardware/software revisions are recorded.

Any missing evidence is **NOT RUN** or **BLOCKED**, not PASS. A software status of `0x0` cannot rule out short transients below the firmware's detection window. Oscilloscope evidence remains necessary.

## Test stages

1. CM5IO + CM5 only, no optional peripherals.
2. Add storage/network peripherals one at a time.
3. Add display/touch.
4. Add camera/audio.
5. Test a cellular modem only after its supply and peak-current requirements are documented.

Repeat the full capture after every configuration change. Do not design a battery/charger/PMIC from these measurements alone; cell selection, charging profile, protection, thermal design and load transients require a separate engineering review.

## References

- [CM5 datasheet — power-up sequencing and 5 V input](https://pip-assets.raspberrypi.com/categories/944-raspberry-pi-compute-module-5/documents/RP-008180-DS-8-cm5-datasheet.pdf)
- [CM5IO datasheet — PSU input and power distribution](https://pip-assets.raspberrypi.com/categories/1097-raspberry-pi-compute-module-5-io-board/documents/RP-008182-DS-3-cm5io-datasheet.pdf)
- [Official Compute Module documentation](https://www.raspberrypi.com/documentation/computers/compute-module.html)
