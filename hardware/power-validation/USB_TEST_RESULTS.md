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


## Identify the USB flash drive with lsusb

Perform this identification before running the filesystem workload. Do not assume the first new USB line is the storage device if a hub or another peripheral was connected at the same time.

1. Save the current USB device list **before** inserting the flash drive:

   ```sh
   lsusb | sort > /tmp/usb-before.txt
   ```

2. Insert the flash drive, wait a few seconds, then save the second list:

   ```sh
   lsusb | sort > /tmp/usb-after.txt
   diff -u /tmp/usb-before.txt /tmp/usb-after.txt
   ```

3. The newly appearing line usually has this form:

   ```text
   Bus 002 Device 003: ID 0781:5581 Example Manufacturer Flash Drive
   ```

   In this illustrative example, `0781` is the Vendor ID (VID), `5581` is the Product ID (PID), and `0781:5581` is the USB VID:PID pair. These example values are not a prediction of your device's ID. Record the actual line from your board.

4. Inspect the USB topology and the kernel's block-device mapping:

   ```sh
   lsusb -t
   lsblk -o NAME,TRAN,SIZE,FSTYPE,LABEL,UUID,MOUNTPOINTS,MODEL
   sudo dmesg --ctime | tail -n 40
   ```

   Confirm that the new device is associated with the intended storage block device and that `TRAN` is `usb`. The block device (for example `/dev/sda`) and its mounted partition (for example `/dev/sda1`) are not the same as the USB VID:PID.

5. For a detailed descriptor report, use the actual bus and device numbers from `lsusb`:

   ```sh
   sudo lsusb -v -s 002:003
   ```

   Replace `002:003` with the values shown on your board. Bus/device numbers can change after reconnecting; VID:PID is generally the more stable device identifier.

### Interpreting lsusb -t

- `Driver=usb-storage`: the kernel's conventional USB mass-storage driver is bound.
- `Driver=uas`: USB Attached SCSI is in use for that storage bridge.
- `480M`, `5000M`, or `10000M`: negotiated USB bus speed shown by the topology; this is not a power/current measurement.
- A flash drive may use `usb-storage`; many USB-SATA/NVMe enclosures may use `uas`. Do not add a UAS quirk just because a device is USB storage.

**Do not change `cmdline.txt` or add `usb-storage.quirks=VID:PID:u` at this stage.** Consider that workaround only if the exact device is shown with `Driver=uas`, repeatable UAS-related resets/errors are present, and a controlled A/B test is planned. Record the original boot command line and keep a recovery path before changing boot configuration.

### Evidence to capture

Save these outputs with the test record:

```sh
{
  date --iso-8601=seconds
  lsusb
  lsusb -t
  lsblk -o NAME,TRAN,SIZE,FSTYPE,LABEL,UUID,MOUNTPOINTS,MODEL
  sudo dmesg --ctime | tail -n 40
} > usb-device-identification.txt 2>&1
sha256sum usb-device-identification.txt > usb-device-identification.txt.sha256
```

Only after the VID:PID, USB topology, block device, filesystem and mount point agree should you pass the confirmed mount point to `scripts/usb_power_test.sh`. Never pass a raw device path such as `/dev/sda`; the test accepts a mounted filesystem path.
