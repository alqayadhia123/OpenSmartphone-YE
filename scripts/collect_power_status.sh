#!/usr/bin/env sh
# Read-only CM5 power/boot evidence collector. Does not change system state.
set -u

STAMP=$(date -u +%Y%m%dT%H%M%SZ 2>/dev/null || printf 'unknown-time')
OUT_BASE=${1:-artifacts/power-validation}
OUT_DIR="$OUT_BASE/cm5-power-$STAMP"
mkdir -p "$OUT_DIR" || {
    printf 'Cannot create output directory: %s\n' "$OUT_DIR" >&2
    exit 1
}
OUT_DIR=$(CDPATH= cd -- "$OUT_DIR" && pwd)
SUMMARY="$OUT_DIR/summary.txt"

{
    printf 'OpenSmartphone-YE CM5 power status capture\n'
    printf 'timestamp_utc=%s\n' "$STAMP"
    printf 'hostname=%s\n' "$(hostname 2>/dev/null || printf unavailable)"
    printf 'collector_read_only=true\n'
    printf 'hardware_validation_performed=false\n'
} > "$SUMMARY"

capture() {
    label=$1
    shift
    file="$OUT_DIR/$label.txt"
    if command -v "$1" >/dev/null 2>&1; then
        "$@" > "$file" 2>&1
        rc=$?
        printf '%s_exit_code=%s\n' "$label" "$rc" >> "$SUMMARY"
    else
        printf 'unavailable: command not found: %s\n' "$1" > "$file"
        printf '%s_available=false\n' "$label" >> "$SUMMARY"
    fi
}

capture os_release cat /etc/os-release
capture uname uname -a
capture cpuinfo cat /proc/cpuinfo
capture meminfo cat /proc/meminfo
capture cmdline cat /proc/cmdline
capture device_tree_model sh -c 'tr -d "\000" </proc/device-tree/model 2>/dev/null || true'
capture throttled vcgencmd get_throttled
capture pmic_ext5v vcgencmd pmic_read_adc EXT5V_V
capture pmic_adc vcgencmd pmic_read_adc
capture kernel_log dmesg
capture current_boot_journal journalctl -k -b --no-pager
capture previous_boot_journal journalctl -k -b -1 --no-pager
capture sensors sensors
capture thermal_zones sh -c 'for f in /sys/class/thermal/thermal_zone*/temp; do [ -r "$f" ] && printf "%s=%s\n" "$f" "$(cat "$f")"; done'

{
    printf '\n## Storage and mount information\n'
    if command -v lsblk >/dev/null 2>&1; then lsblk -o NAME,TYPE,SIZE,FSTYPE,MOUNTPOINTS 2>&1; else echo 'lsblk unavailable'; fi
    if command -v findmnt >/dev/null 2>&1; then findmnt 2>&1; else echo 'findmnt unavailable'; fi
    printf '\n## Power status interpretation\n'
    echo 'Review throttled.txt as a hexadecimal bitmask; preserve both current and historical flags.'
    echo 'PMIC ADC readings are supplemental and do not detect every short transient.'
    echo 'No oscilloscope, DMM, or current measurement is performed by this script.'
} >> "$SUMMARY"

if command -v sha256sum >/dev/null 2>&1; then
    (cd "$OUT_DIR" && find . -maxdepth 1 -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)
elif command -v shasum >/dev/null 2>&1; then
    (cd "$OUT_DIR" && find . -maxdepth 1 -type f ! -name SHA256SUMS -exec shasum -a 256 {} \; > SHA256SUMS)
else
    echo 'WARNING: neither sha256sum nor shasum is available; no manifest created.' >> "$SUMMARY"
fi

printf 'Capture directory: %s\n' "$OUT_DIR"
printf 'Review summary: %s\n' "$SUMMARY"
printf 'Reminder: software logs do not replace oscilloscope measurements.\n'
