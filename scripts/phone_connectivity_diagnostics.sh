#!/usr/bin/env bash
# Read-only inventory for Wi-Fi, Bluetooth, ModemManager and phone stack.
# Redacts common subscriber/device identifiers before saving output.
set -u
STAMP=$(date -u +%Y%m%dT%H%M%SZ)
OUT_BASE="${1:-artifacts/connectivity}"
OUT_DIR="$OUT_BASE/connectivity-$STAMP"
mkdir -p "$OUT_DIR" || { echo "Cannot create $OUT_DIR" >&2; exit 1; }
OUT_DIR=$(cd "$OUT_DIR" && pwd)
REPORT="$OUT_DIR/report.txt"
: > "$REPORT"

run() {
  printf '\n$' >> "$REPORT"; printf ' %q' "$@" >> "$REPORT"; printf '\n' >> "$REPORT"
  if command -v "$1" >/dev/null 2>&1; then
    "$@" 2>&1 | sed -E \
      -e 's/([Ii][Mm][Ee][Ii]|[Ii][Mm][Ss][Ii]|[Ii][Cc][Cc][Ii][Dd]|[Ss][Ii][Mm)[^[:alnum:]]*([0-9]{6,})/\1=[REDACTED]/g' \
      -e 's/\b[0-9]{15,16}\b/[REDACTED-LONG-ID]/g' >> "$REPORT"
    printf 'exit=%s\n' "${PIPESTATUS[0]}" >> "$REPORT"
  else
    echo "NOT_INSTALLED" >> "$REPORT"
  fi
}

{
  echo "OpenSmartphone-YE connectivity inventory"
  echo "timestamp_utc=$STAMP"
  echo "This is discovery only; it does not enable radios, connect networks, pair devices, or transmit."
  echo "host=$(hostname)"
  echo "kernel=$(uname -a)"
  echo "model=$(tr -d '\000' </proc/device-tree/model 2>/dev/null || echo unavailable)"
  echo "os_release:"
  cat /etc/os-release 2>/dev/null || true
} >> "$REPORT"

run rfkill list
run nmcli general status
run nmcli radio all
run nmcli device status
run nmcli -f IN-USE,SSID,BSSID,CHAN,RATE,SIGNAL,SECURITY device wifi list
run bluetoothctl list
run systemctl is-active bluetooth
run mmcli -L
run lsusb
run lsusb -t
run ip -brief address
run ip route
run vcgencmd get_throttled
run vcgencmd measure_temp
run journalctl -k -b --no-pager -n 250

if command -v sha256sum >/dev/null 2>&1; then
  (cd "$OUT_DIR" && sha256sum report.txt > SHA256SUMS)
fi
echo "REPORT_DIR=$OUT_DIR"
echo "Review and redact SSIDs, MAC addresses, IP addresses and any remaining identifiers before sharing."
