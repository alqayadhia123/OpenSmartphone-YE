# CM5 / CM5IO Power Stability Test Protocol

**Protocol status:** ready for bench execution; no measurements have been performed.

## A. Record the configuration

Record before powering on:
- CM5 SKU (RAM, eMMC/Wi-Fi variant) and module revision if available.
- CM5IO board revision.
- PSU manufacturer/model, USB-PD capability and cable identifier/length.
- Connected peripherals and their power source.
- OS image filename and SHA-256, bootloader/EEPROM version, kernel version.
- Oscilloscope and probe model, calibration status, attenuation and bandwidth settings.
- DMM/current instrument model and calibration status.
- Ambient temperature.

## B. Safe setup

1. Place CM5 in the official CM5IO and inspect for damage, loose screws or conductive debris.
2. Disconnect optional peripherals for the baseline.
3. Use the CM5IO USB-C power input and a known-good compatible 5 V / 5 A USB-PD supply for the initial full-current baseline.
4. With power disconnected, connect the oscilloscope probe to the 5 V and GND pins on the 40-pin header using the official pinout for the board revision. Physical pin 2 or 4 is 5 V; physical pin 6 is GND.
5. Verify probe attenuation and scope input configuration. Connect ground only to board GND.
6. Keep the DMM/current measurement setup independent and correctly rated. Do not insert an unverified USB-C meter into the PD path.
7. Power on normally. Do not hot-plug probe ground leads or short adjacent header pins.

## C. Oscilloscope capture

Capture two views:
- **Startup/DC view:** DC coupling, rising-edge trigger, single acquisition, enough pre-trigger and post-trigger memory to show rail ramp and early boot.
- **Ripple/transient view:** AC coupling or suitable offset, shorter timebase and vertical scale appropriate to the measured ripple.

Record:
- Minimum and maximum measured rail voltage.
- Rise time to 4.75 V.
- Any overshoot, ringing, droop or repeated restart.
- Time and duration of any excursion outside 4.75–5.25 V.
- Sample rate, bandwidth limit, probe factor, timebase, vertical scale and trigger settings.
- Screenshot/native waveform file path and SHA-256.

A 10 MS/s sample rate is a practical starting point, not a universal guarantee; increase it when investigating short transients and ensure the scope's analogue bandwidth is appropriate.

## D. Software capture

After the system is up, run:

```sh
sudo sh scripts/collect_power_status.sh
```

Review `vcgencmd get_throttled`:
- bit 0: undervoltage currently detected;
- bit 16: undervoltage has occurred since boot;
- other bits indicate frequency capping, throttling or soft-temperature-limit states.

Require `0x0` for a clean run. Preserve the raw value; do not discard historical flags. Inspect kernel logs for voltage/undervoltage messages. PMIC ADC values are supplemental and do not replace oscilloscope capture.

## E. Repetition and load progression

For each hardware configuration:
1. Perform 10 normal cold boots. Shut down cleanly before removing power; do not pull power while storage writes are active.
2. Capture the startup waveform for every cycle where practical. At minimum, capture representative cycles and any anomalous cycle; document which cycles have no waveform.
3. Run the software collector after every boot.
4. Perform a defined steady-state workload only after the idle baseline passes; record workload and duration.
5. Add one peripheral at a time and repeat.

Do not combine cold-boot results with warm reboots. Do not perform uncontrolled power-loss tests as part of this protocol.

## F. Decision

- **PASS:** every required electrical and software criterion in the README is satisfied for this exact setup.
- **FAIL:** any confirmed excursion outside the CM5 input range, undervoltage flag, unexplained reset, or repeatable instability.
- **BLOCKED:** required instrument, hardware identification, or source evidence is unavailable.
- **NOT RUN:** no physical test has been performed.

A passing result applies only to the tested CM5 SKU, CM5IO revision, PSU, cable, software image and peripheral configuration. It is not a phone power-system certification.

## G. Data files

Use `MEASUREMENT_TEMPLATE.csv` for one row per cycle. Keep raw scope captures and collector output outside Git unless deliberately sanitized and approved. Do not commit serial numbers, MAC addresses, Wi-Fi credentials, public IPs or other secrets.
