# USB and Power Test: Result Interpretation

## Scope and safety

Run this test only with a backed-up, non-critical USB storage device. It creates a uniquely named temporary directory on the selected mounted filesystem, writes a bounded 32 MiB test file for each requested round, reads it back, compares SHA-256 digests, and removes only that temporary directory on exit. It never opens a raw block device.

The test samples `vcgencmd get_throttled`, PMIC `EXT5V_V` and temperature while a single CPU worker (when `stress-ng` is installed) and the bounded USB filesystem workload run. The workload is intentionally limited; it is not a qualification test for every USB device or every peripheral combination.

**It does not measure USB-C input current, USB-port current, PD contract details, or short voltage transients.** A clean software result is not an electrical PASS. Use a suitable USB-C PD analyzer/current instrument and an oscilloscope/DMM for those measurements. Inline analyzers can alter PD negotiation, so validate the instrument and cable path.

## Run

Install optional CPU stress tool if desired, then identify the USB filesystem mount point with `lsblk -f` and `findmnt`. Confirm that it is the intended removable device and that at least 64 MiB is free.

```sh
sudo bash scripts/usb_power_test.sh 300 /media/usb-test 3
```

Arguments:
- Duration: 30–3600 seconds.
- USB mount path: required; must resolve to a separate mounted filesystem (not `/`).
- Write rounds: optional, 1–20; default 3. Each round writes and reads 32 MiB.

Exit codes: 0 = software checks clean (not electrical certification); 1 = observed failure; 2 = blocked/invalid setup. Artifacts are written to `usb-power-test-<UTC timestamp>/` in the current working directory. The temporary data directory on the USB filesystem is removed on exit.

## Read the artifacts in this order

### 1. summary.txt

- `RESULT=SOFTWARE_CHECKS_CLEAN`: none of the script's software screening conditions fired. This is not a hardware certification and does not prove current capacity.
- `RESULT=FAIL`: inspect each `failure=` line, then correlate the timestamp in `samples.csv` with `kernel_usb.log`.
- `BLOCKED`: prerequisites or required telemetry were unavailable; do not reinterpret it as PASS.

`min_pmic_ext5v_v` is the lowest sampled PMIC reading. Compare it with the CM5 5 V input operating range (4.75–5.25 V), but remember the PMIC ADC is sampled slowly and can miss short droops. Confirm the rail at the board with an oscilloscope. The 4.75 V lower operating bound is not the same thing as a universal firmware undervoltage trip threshold; do not infer a precise 4.63 V trigger from this report.

### 2. samples.csv

Columns:
- `elapsed_s`: elapsed seconds from test start.
- `ext5v_v`: PMIC 5 V rail reading, or NA.
- `throttled_hex`: complete hexadecimal bitmask from `vcgencmd get_throttled`.
- `undervoltage_now`: bit 0.
- `undervoltage_since_boot`: bit 16.
- `temp_c`: firmware temperature reading, or NA.

For the undervoltage flags:
- `0x1`: undervoltage currently detected.
- `0x10000`: undervoltage occurred earlier in this boot.
- `0x10001`: both current and historical undervoltage flags are set.
- `0x50005`: bits 0, 2, 16 and 18 are set; it includes current and historical undervoltage plus current and historical throttling.

The high historical flags remain set for the boot session; rebooting starts a new observation interval but does not repair a power problem. Record the boot boundary and do not mix samples from different boots.

### 3. kernel_usb.log and kernel_since_start.log

Use the full `kernel_since_start.log` for context; `kernel_usb.log` is a filtered subset. Look for USB disconnect/re-enumeration, reset, over-current, UAS abort/reset and I/O error messages. A matching log line is an investigation signal, not proof that the PSU caused it. Correlate timestamps with voltage samples and check the device, cable, hub, enclosure bridge and kernel driver.

### 4. baseline.txt, lsusb_after.txt, io.log, stress.log, SHA256SUMS

- `baseline.txt`: boot/kernel, source/mount, USB topology and starting telemetry.
- `lsusb_after.txt`: topology after the run; compare with baseline.
- `io.log`: write/read/checksum workload errors.
- `stress.log`: CPU stress status; if `stress-ng` was unavailable, CPU load was omitted.
- `SHA256SUMS`: verify with `cd usb-power-test-<timestamp> && sha256sum -c SHA256SUMS`.

## Correlation guide

| Observation | Next investigation |
|---|---|
| PMIC rail falls below 4.75 V and USB resets follow | Verify PSU/cable/connector voltage drop with scope at the board; measure current and PD contract independently. |
| USB resets occur but sampled rail is stable | Inspect USB cable, connector, hub, storage bridge, UAS driver and device health; ADC may miss transients. |
| Undervoltage bit is set but no USB errors appear | Treat as a power integrity failure signal; reduce peripherals and instrument the rail. |
| I/O checksum or read/write fails | Stop; inspect media, filesystem, enclosure and cable before repeating. |
| ADC is NA or script is BLOCKED | No valid software voltage conclusion; resolve telemetry support or mark measurement NOT RUN. |
| Software checks are clean | Proceed only to instrumented voltage/current verification and additional controlled peripheral stages. |

## Important configuration distinction

Do not interpret `PSU_MAX_CURRENT=5000` as a USB port current limit or as a way to increase PSU capacity. It concerns the firmware's assumed/declared source capability and power-warning behavior on supported configurations. It is not equivalent to `usb_max_current_enable`, which concerns USB peripheral power availability. Do not compare these settings as if they were a 600 mA versus 5 A USB port test. Confirm CM5/CM5IO-specific firmware support and the actual supply/cable capability before changing EEPROM settings.

## Test record

For every run, record the exact CM5 variant, CM5IO revision, PSU model, cable, EEPROM/bootloader version, OS/kernel, USB device model and filesystem, mount point, duration, write rounds, attached peripherals, ambient temperature, analyzer/scope models and probe settings. Change one hardware variable per run.
