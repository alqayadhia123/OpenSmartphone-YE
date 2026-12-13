#!/usr/bin/env bash
# Bounded CM5 thermal soak test. Does not alter firmware or power configuration.
set -Eeuo pipefail

DURATION_SECONDS="${1:-3600}"
OUT_BASE="${2:-artifacts/thermal-validation}"
CPU_WORKERS="${CPU_WORKERS:-1}"
MAX_TEMP_C="${MAX_TEMP_C:-80}"

fail() { printf 'ERROR: %s\n' "$*" >&2; exit 2; }
[[ "$DURATION_SECONDS" =~ ^[0-9]+$ ]] || fail "duration must be an integer number of seconds"
(( DURATION_SECONDS >= 60 && DURATION_SECONDS <= 86400 )) || fail "duration must be 60..86400 seconds"
[[ "$CPU_WORKERS" =~ ^[1-9][0-9]*$ ]] || fail "CPU_WORKERS must be a positive integer"
(( CPU_WORKERS <= 8 )) || fail "CPU_WORKERS is capped at 8"
[[ "$MAX_TEMP_C" =~ ^[0-9]+([.][0-9]+)?$ ]] || fail "MAX_TEMP_C must be numeric"
command -v stress-ng >/dev/null 2>&1 || fail "stress-ng is required; install it before running"
command -v vcgencmd >/dev/null 2>&1 || fail "vcgencmd is required on the CM5 test system"
command -v sha256sum >/dev/null 2>&1 || fail "sha256sum is required"
[[ "$(id -u)" -ne 0 ]] || fail "run as an unprivileged user; do not use sudo"

STAMP=$(date -u +%Y%m%dT%H%M%SZ)
OUT_DIR="$OUT_BASE/thermal-soak-$STAMP"
mkdir -p "$OUT_DIR" || fail "cannot create output directory: $OUT_DIR"
OUT_DIR=$(cd "$OUT_DIR" && pwd)
SAMPLES="$OUT_DIR/samples.csv"
SUMMARY="$OUT_DIR/summary.txt"
STRESS_LOG="$OUT_DIR/stress-ng.log"
printf 'elapsed_s,utc,temp_c,throttled_hex,throttled_decimal,cpu_workers\n' > "$SAMPLES"

TEMP_LIMIT_REACHED=0
TELEMETRY_ERROR=0
STRESS_PID=""
cleanup() {
  if [[ -n "$STRESS_PID" ]] && kill -0 "$STRESS_PID" 2>/dev/null; then
    kill -TERM "$STRESS_PID" 2>/dev/null || true
    wait "$STRESS_PID" 2>/dev/null || true
  fi
}
trap cleanup EXIT INT TERM

read_temp() {
  local raw
  raw=$(vcgencmd measure_temp 2>/dev/null || true)
  if [[ "$raw" =~ temp=([0-9]+([.][0-9]+)?) ]]; then
    printf '%s' "${BASH_REMATCH[1]}"
    return 0
  fi
  local zone
  for zone in /sys/class/thermal/thermal_zone*/temp; do
    [[ -r "$zone" ]] || continue
    raw=$(cat "$zone" 2>/dev/null || true)
    if [[ "$raw" =~ ^[0-9]+$ ]]; then
      awk -v v="$raw" 'BEGIN { printf "%.1f", v / 1000 }'
      return 0
    fi
  done
  return 1
}

{
  printf 'project=OpenSmartphone-YE\n'
  printf 'started_utc=%s\n' "$STAMP"
  printf 'duration_seconds=%s\n' "$DURATION_SECONDS"
  printf 'cpu_workers=%s\n' "$CPU_WORKERS"
  printf 'max_temp_c=%s\n' "$MAX_TEMP_C"
  printf 'host=%s\n' "$(hostname)"
  printf 'kernel=%s\n' "$(uname -a)"
  printf 'model=%s\n' "$(tr -d '\000' </proc/device-tree/model 2>/dev/null || echo unavailable)"
  printf 'collector_note=software telemetry only; no external surface temperature or rail/current measurement\n'
} > "$SUMMARY"

printf 'Starting stress-ng: duration=%ss workers=%s max_temp=%sC\n' "$DURATION_SECONDS" "$CPU_WORKERS" "$MAX_TEMP_C"
stress-ng --cpu "$CPU_WORKERS" --timeout "${DURATION_SECONDS}s" --metrics-brief >"$STRESS_LOG" 2>&1 &
STRESS_PID=$!
START_EPOCH=$(date +%s)
ELAPSED=0
while kill -0 "$STRESS_PID" 2>/dev/null; do
  NOW=$(date +%s)
  ELAPSED=$((NOW - START_EPOCH))
  UTC=$(date -u +%Y-%m-%dT%H:%M:%SZ)
  TEMP=$(read_temp) || { TELEMETRY_ERROR=1; TEMP="NA"; }
  THROTTLED=$(vcgencmd get_throttled 2>/dev/null | sed -n 's/^throttled=//p' | tail -n 1 || true)
  if [[ "$THROTTLED" =~ ^0x[0-9a-fA-F]+$ ]]; then
    THROTTLED_DEC=$((THROTTLED))
    if (( (THROTTLED_DEC & 0x50005) != 0 )); then
      printf 'Power/thermal flag detected at %ss: %s\n' "$ELAPSED" "$THROTTLED" | tee -a "$SUMMARY"
      TELEMETRY_ERROR=1
    fi
  else
    THROTTLED="NA"
    THROTTLED_DEC="NA"
    TELEMETRY_ERROR=1
  fi
  printf '%s,%s,%s,%s,%s,%s\n' "$ELAPSED" "$UTC" "$TEMP" "$THROTTLED" "$THROTTLED_DEC" "$CPU_WORKERS" >> "$SAMPLES"
  if [[ "$TEMP" != "NA" ]] && awk -v t="$TEMP" -v lim="$MAX_TEMP_C" 'BEGIN { exit !(t >= lim) }'; then
    TEMP_LIMIT_REACHED=1
    printf 'Safety stop: temperature %sC reached configured limit %sC at %ss\n' "$TEMP" "$MAX_TEMP_C" "$ELAPSED" | tee -a "$SUMMARY"
    cleanup
    STRESS_PID=""
    break
  fi
  sleep 1
done

STRESS_RC=0
if [[ -n "$STRESS_PID" ]]; then
  wait "$STRESS_PID" || STRESS_RC=$?
  STRESS_PID=""
fi
END_EPOCH=$(date +%s)
ACTUAL_SECONDS=$((END_EPOCH - START_EPOCH))
{
  printf 'actual_duration_seconds=%s\n' "$ACTUAL_SECONDS"
  printf 'stress_ng_exit_code=%s\n' "$STRESS_RC"
  printf 'temperature_limit_reached=%s\n' "$TEMP_LIMIT_REACHED"
  printf 'telemetry_error_or_power_thermal_flag=%s\n' "$TELEMETRY_ERROR"
  if (( TEMP_LIMIT_REACHED == 1 || TELEMETRY_ERROR == 1 || STRESS_RC != 0 || ACTUAL_SECONDS + 3 < DURATION_SECONDS )); then
    printf 'RESULT=FAIL_OR_INCOMPLETE\n'
  else
    printf 'RESULT=SOFTWARE_SOAK_COMPLETED\n'
  fi
} >> "$SUMMARY"

(cd "$OUT_DIR" && sha256sum samples.csv summary.txt stress-ng.log > SHA256SUMS)
printf 'Artifacts: %s\n' "$OUT_DIR"
printf 'This is software thermal screening, not a physical temperature or electrical certification.\n'
if (( TEMP_LIMIT_REACHED == 1 || TELEMETRY_ERROR == 1 || STRESS_RC != 0 || ACTUAL_SECONDS + 3 < DURATION_SECONDS )); then
  exit 1
fi
