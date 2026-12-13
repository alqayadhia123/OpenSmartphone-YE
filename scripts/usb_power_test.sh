#!/usr/bin/env bash
# Conservative CM5IO USB + software power-observation test.
# Exit: 0 software checks clean (NOT electrical certification), 1 observed failure, 2 blocked/invalid setup.
set -Eeuo pipefail
usage() {
  cat <<'EOF'
Usage: sudo bash scripts/usb_power_test.sh DURATION_SECONDS USB_MOUNT_PATH [WRITE_ROUNDS]
Example: sudo bash scripts/usb_power_test.sh 300 /media/test-usb 3
The target must be a mounted USB filesystem with enough free space.
Only a uniquely-created test directory is written; it is removed on exit.
This tool does not measure USB-C current or replace an oscilloscope.
EOF
}
blocked() { echo "RESULT=BLOCKED: $*" >&2; exit 2; }
[[ $# -ge 2 && $# -le 3 ]] || { usage; exit 2; }
DURATION=$1
USB_PATH=$(realpath -e -- "$2") || blocked "USB mount path does not exist"
ROUNDS=${3:-3}
[[ $DURATION =~ ^[0-9]+$ && $DURATION -ge 30 && $DURATION -le 3600 ]] || blocked "duration must be 30..3600 seconds"
[[ $ROUNDS =~ ^[0-9]+$ && $ROUNDS -ge 1 && $ROUNDS -le 20 ]] || blocked "write rounds must be 1..20"
(( EUID == 0 )) || blocked "run with sudo"
for c in vcgencmd journalctl findmnt df realpath sha256sum lsblk; do command -v "$c" >/dev/null || blocked "$c is unavailable"; done
[[ -d $USB_PATH ]] || blocked "USB path is not a directory"
MOUNT_TARGET=$(findmnt -n -o TARGET -T "$USB_PATH" 2>/dev/null || true)
MOUNT_SOURCE=$(findmnt -n -o SOURCE -T "$USB_PATH" 2>/dev/null || true)
[[ -n $MOUNT_TARGET && $MOUNT_TARGET != "/" ]] || blocked "path is not on a separate mounted filesystem"
[[ $USB_PATH == "$MOUNT_TARGET" || $USB_PATH == "$MOUNT_TARGET/"* ]] || blocked "resolved path is outside mount target"
[[ -n $MOUNT_SOURCE ]] || blocked "cannot identify mounted filesystem"
USB_TRANSPORT=$(lsblk -s -n -o TRAN "$MOUNT_SOURCE" 2>/dev/null | awk 'NF {print; exit}')
[[ $USB_TRANSPORT == "usb" ]] || blocked "mount source does not resolve to a USB transport (reported: ${USB_TRANSPORT:-unknown}); refusing to write"
FREE_KB=$(df -Pk "$USB_PATH" | awk 'NR==2 {print $4}')
[[ $FREE_KB =~ ^[0-9]+$ ]] && (( FREE_KB >= 65536 )) || blocked "need at least 64 MiB free on target"
STAMP=$(date -u +%Y%m%dT%H%M%SZ)
OUT="usb-power-test-$STAMP"
mkdir -m 0755 "$OUT" || blocked "cannot create output directory $OUT"
OUT=$(realpath "$OUT")
TEST_DIR=$(mktemp -d "$USB_PATH/.opensmartphone-usbtest.XXXXXX") || blocked "cannot create isolated test directory"
STRESS_PID=""
IO_PID=""
START_ISO=$(date --iso-8601=seconds)
cleanup() {
  if [[ -n $STRESS_PID ]]; then kill "$STRESS_PID" 2>/dev/null || true; wait "$STRESS_PID" 2>/dev/null || true; fi
  if [[ -n $IO_PID ]]; then kill "$IO_PID" 2>/dev/null || true; wait "$IO_PID" 2>/dev/null || true; fi
  [[ -n $TEST_DIR && -d $TEST_DIR ]] && rm -rf -- "$TEST_DIR"
}
trap cleanup EXIT INT TERM
{
  echo "started_utc=$STAMP"
  echo "duration_seconds=$DURATION"
  echo "write_rounds=$ROUNDS"
  echo "usb_mount_target=$MOUNT_TARGET"
  echo "usb_mount_source=$MOUNT_SOURCE"
  echo "kernel=$(uname -r)"
  echo "model=$(tr -d '\000' </proc/device-tree/model 2>/dev/null || echo unavailable)"
  echo "collector_note=software observations only; no direct current measurement"
  echo "--- EEPROM PSU setting (if exposed) ---"
  vcgencmd bootloader_config 2>&1 | grep -i 'PSU_MAX_CURRENT' || true
  echo "--- USB topology before ---"
  lsusb -t 2>&1 || true
  echo "--- throttled before ---"
  vcgencmd get_throttled 2>&1
  echo "--- PMIC EXT5V_V before ---"
  vcgencmd pmic_read_adc EXT5V_V 2>&1 || true
} > "$OUT/baseline.txt"
INITIAL_THROTTLED=$(vcgencmd get_throttled | sed -n 's/^throttled=//p' | tail -n1)
[[ $INITIAL_THROTTLED =~ ^0x[0-9a-fA-F]+$ ]] || blocked "cannot parse initial get_throttled value"
INITIAL_ADC=$(vcgencmd pmic_read_adc EXT5V_V 2>/dev/null || true)
[[ $INITIAL_ADC =~ [0-9]+\.[0-9]+V ]] || blocked "EXT5V_V ADC channel unavailable; cannot apply software voltage screen"
TEST_FILE="$TEST_DIR/io-test.bin"
IO_ERROR=0
(
  set -e
  for round in $(seq 1 "$ROUNDS"); do
    dd if=/dev/zero of="$TEST_FILE" bs=1M count=32 conv=fsync status=none
    sync -f "$TEST_FILE"
    sha256sum "$TEST_FILE" | awk '{print $1}' > "$TEST_DIR/write.sha256"
    dd if="$TEST_FILE" of=/dev/null bs=1M iflag=direct status=none
    sha256sum "$TEST_FILE" | awk '{print $1}' > "$TEST_DIR/read.sha256"
    cmp -s "$TEST_DIR/write.sha256" "$TEST_DIR/read.sha256"
  done
) >"$OUT/io.log" 2>&1 &
IO_PID=$!
if command -v stress-ng >/dev/null 2>&1; then
  stress-ng --cpu 1 --timeout "${DURATION}s" --quiet >"$OUT/stress.log" 2>&1 &
  STRESS_PID=$!
else
  echo "stress-ng unavailable; CPU stress omitted (no uncontrolled busy loop)." > "$OUT/stress.log"
fi
CSV="$OUT/samples.csv"
echo "elapsed_s,ext5v_v,throttled_hex,undervoltage_now,undervoltage_since_boot,temp_c" > "$CSV"
MIN_V=""
UNDER_NOW=0
UNDER_PAST=0
ADC_MISSING=0
for ((t=0; t<DURATION; t++)); do
  ADC=$(vcgencmd pmic_read_adc EXT5V_V 2>/dev/null || true)
  V=$(printf '%s\n' "$ADC" | sed -nE 's/.*([0-9]+\.[0-9]+)V.*/\1/p' | tail -n1)
  TH=$(vcgencmd get_throttled 2>/dev/null | sed -n 's/^throttled=//p' | tail -n1)
  TEMP=$(vcgencmd measure_temp 2>/dev/null | sed -nE 's/.*=([0-9]+\.[0-9]+).*/\1/p' | tail -n1)
  [[ $TH =~ ^0x[0-9a-fA-F]+$ ]] || blocked "invalid get_throttled sample at ${t}s"
  if [[ $V =~ ^[0-9]+\.[0-9]+$ ]]; then
    if [[ -z $MIN_V ]] || awk -v a="$V" -v b="$MIN_V" 'BEGIN{exit !(a<b)}'; then MIN_V=$V; fi
  else
    ADC_MISSING=1
  fi
  TH_VALUE=$((TH))
  NOW=$(( (TH_VALUE & 1) != 0 ? 1 : 0 ))
  PAST=$(( (TH_VALUE & 65536) != 0 ? 1 : 0 ))
  (( NOW )) && UNDER_NOW=1
  (( PAST )) && UNDER_PAST=1
  printf '%s,%s,%s,%s,%s,%s\n' "$t" "${V:-NA}" "$TH" "$NOW" "$PAST" "${TEMP:-NA}" >> "$CSV"
  sleep 1
done
wait "$IO_PID" || IO_ERROR=1
IO_PID=""
END_ISO=$(date --iso-8601=seconds)
journalctl -k -b --since "$START_ISO" --until "$END_ISO" --no-pager > "$OUT/kernel_since_start.log" 2>&1 || true
grep -iE 'usb|over.?current|under.?voltage|under.?volt|I/O error|uas.*(reset|abort)|reset (high|full|super)-speed|USB disconnect' "$OUT/kernel_since_start.log" > "$OUT/kernel_usb.log" || true
lsusb -t > "$OUT/lsusb_after.txt" 2>&1 || true
USB_EVENTS=$(grep -ciE 'USB disconnect|reset (high|full|super)-speed|over.?current|I/O error|uas.*(reset|abort)' "$OUT/kernel_usb.log" || true)
USB_EVENTS=${USB_EVENTS:-0}
FAILURES=()
[[ -n $MIN_V ]] || blocked "no valid EXT5V_V samples were collected"
awk -v v="$MIN_V" 'BEGIN{exit !(v<4.75)}' && FAILURES+=("PMIC EXT5V_V sample below 4.75 V (screening only)")
(( UNDER_NOW )) && FAILURES+=("undervoltage-current bit set")
(( UNDER_PAST )) && FAILURES+=("undervoltage-since-boot bit set")
(( USB_EVENTS > 0 )) && FAILURES+=("USB/kernel error-pattern events detected: $USB_EVENTS")
(( IO_ERROR )) && FAILURES+=("bounded USB filesystem write/read/checksum workload failed")
(( ADC_MISSING )) && FAILURES+=("one or more PMIC voltage samples unavailable")
{
  echo "duration_seconds=$DURATION"
  echo "usb_mount_source=$MOUNT_SOURCE"
  echo "min_pmic_ext5v_v=$MIN_V"
  echo "undervoltage_now=$UNDER_NOW"
  echo "undervoltage_since_boot=$UNDER_PAST"
  echo "usb_error_pattern_count=$USB_EVENTS"
  echo "filesystem_io_test_error=$IO_ERROR"
  echo "missing_adc_samples=$ADC_MISSING"
  if (( ${#FAILURES[@]} == 0 )); then
    echo "RESULT=SOFTWARE_CHECKS_CLEAN"
    echo "LIMITATION=not electrical certification; USB-C current and short rail transients were not measured"
  else
    echo "RESULT=FAIL"
    printf 'failure=%s\n' "${FAILURES[@]}"
  fi
} | tee "$OUT/summary.txt"
(cd "$OUT" && find . -maxdepth 1 -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)
echo "Artifacts: $OUT"
(( ${#FAILURES[@]} == 0 ))
