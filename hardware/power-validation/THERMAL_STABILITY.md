# CM5 thermal soak and stability screening

**Status:** procedure and script only. No thermal soak or 24-hour hardware run is claimed.

## Thermal soak

Run on the CM5/CM5IO baseline only after the idle power check passes. Keep the board unobstructed, use the intended heatsink/fan configuration, record ambient temperature, and do not place the board on an insulating or flammable surface.

Install `stress-ng` using the OS package manager, then run as a normal user (not root):

```sh
bash scripts/thermal_soak_test.sh 3600 artifacts/thermal-validation
```

Optional environment controls:

- `CPU_WORKERS=1` (default; maximum 8).
- `MAX_TEMP_C=80` (default conservative stop threshold; this is a test stop setting, not a claim about the CM5 silicon's absolute maximum).

The script samples `vcgencmd measure_temp` and `vcgencmd get_throttled` approximately once per second, runs a bounded `stress-ng` CPU workload, stops if the configured temperature limit is reached, and creates a SHA-256 manifest. It does not measure surface temperature, 5 V rail transients, input current, fan RPM, or ambient temperature. Measure surface temperature separately with a suitable external instrument and record the instrument/location.

A non-zero `get_throttled` value containing undervoltage or throttling bits is a failure signal for this screening run. Preserve the full hexadecimal value and correlate it with the timestamps. A missing sensor/telemetry value is not a pass.

## 24-hour stability soak

Do not treat the one-hour CPU test as a substitute for the 24-hour stability run. For the 24-hour run:

1. Return to a known-good configuration and record the OS image/kernel, CM5 SKU, CM5IO revision, PSU/cable, storage and cooling.
2. Use a defined moderate workload representative of the intended Linux phone workload; document the exact commands and duty cycle.
3. Capture power status at start and end with `scripts/collect_power_status.sh`.
4. Log temperature, `get_throttled`, uptime, memory pressure and kernel errors throughout; preserve journal output after the run.
5. Record any reboot, hang, USB reset, I/O error, thermal throttle or undervoltage event. Any unexplained event means FAIL/INVESTIGATE, not PASS.
6. Keep raw logs and SHA-256 manifests. Do not commit device identifiers, credentials, IP addresses or unredacted system logs.

## Storage endurance and integrity

Do not perform destructive write tests against the boot/root filesystem. First identify the exact storage medium and make a backup. Use a dedicated disposable test filesystem or a file-based workload with a strict size/time cap. Check free space, SMART/NVMe health where supported, filesystem errors and `dmesg`. eMMC lifetime/health attributes may not be exposed by the CM5 interface; mark unavailable as BLOCKED rather than assuming healthy.

## Acceptance record

For each stage, record exact hardware/software configuration, start/end UTC, ambient temperature, workload, max/mean temperature, full throttled bitmask, any kernel errors, reset count, storage health, artifact paths and SHA-256. PASS applies only to that exact configuration and workload. Software telemetry cannot certify electrical rail integrity; retain oscilloscope/DMM evidence from the power-validation protocol.
