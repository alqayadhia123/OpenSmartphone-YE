#!/usr/bin/env python3
"""Validate OpenSmartphone-YE evidence records and SHA-256 references.

This checks record integrity only. It never certifies hardware or promotes gates.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEVELS = {"ASSUMED", "SIMULATED", "BENCH_PARTIAL", "VERIFIED_PHYSICAL"}
RESULTS = {"PASS", "FAIL", "BLOCKED", "NOT_RUN"}
STATUSES = {"NOT_TESTED", "BLOCKED", "FAIL", "PASS"}
GATE_STATES = {"NOT_OPEN", "OPEN", "PASS", "FAIL", "BLOCKED"}
MEASUREMENT_REQUIRED = {
    "test_id", "req_id", "run_id", "timestamp_utc", "dut", "metric",
    "value", "unit", "result", "evidence_level", "operator",
}
TRACE_REQUIRED = {
    "req_id", "requirement", "test_id", "gate_id", "verification_method",
    "acceptance_criteria", "status", "evidence_level", "evidence_ref", "owner",
}
GATE_REQUIRED = {
    "gate_id", "stage", "mandatory", "exit_criteria", "required_evidence_level",
    "linked_test_ids", "status", "reviewer", "reviewed_utc", "decision_record",
}
SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")
UTC_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")


def read_csv(path: Path) -> tuple[list[dict[str, str]], set[str]]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError(f"{path}: missing CSV header")
        return list(reader), set(reader.fieldnames)


def safe_evidence_path(root: Path, relative: str) -> Path:
    rel = Path(relative)
    if rel.is_absolute() or ".." in rel.parts:
        raise ValueError("evidence_file must be relative and cannot contain '..'")
    resolved_root = root.resolve()
    target = (resolved_root / rel).resolve()
    if target != resolved_root and resolved_root not in target.parents:
        raise ValueError("evidence_file escapes evidence root")
    return target


def validate_measurements(path: Path, evidence_root: Path) -> list[str]:
    errors: list[str] = []
    rows, headers = read_csv(path)
    missing = sorted(MEASUREMENT_REQUIRED - headers)
    if missing:
        return [f"{path}: missing required columns: {', '.join(missing)}"]
    for line, row in enumerate(rows, start=2):
        if not any((value or "").strip() for value in row.values()):
            continue
        tag = f"{path}:{line}"
        for field in MEASUREMENT_REQUIRED:
            if not (row.get(field) or "").strip():
                errors.append(f"{tag}: required field '{field}' is empty")
        timestamp = (row.get("timestamp_utc") or "").strip()
        if timestamp and not UTC_RE.fullmatch(timestamp):
            errors.append(f"{tag}: timestamp_utc must use YYYY-MM-DDTHH:MM:SSZ")
        level = (row.get("evidence_level") or "").strip()
        result = (row.get("result") or "").strip()
        if level and level not in LEVELS:
            errors.append(f"{tag}: invalid evidence_level '{level}'")
        if result and result not in RESULTS:
            errors.append(f"{tag}: invalid result '{result}'")
        if result == "BLOCKED" and not (row.get("blocked_reason") or "").strip():
            errors.append(f"{tag}: BLOCKED requires blocked_reason")
        if result == "PASS":
            if level == "ASSUMED":
                errors.append(f"{tag}: ASSUMED evidence cannot be PASS")
            evidence_file = (row.get("evidence_file") or "").strip()
            expected = (row.get("evidence_sha256") or "").strip()
            if not evidence_file or not expected:
                errors.append(f"{tag}: PASS requires evidence_file and evidence_sha256")
            elif not SHA256_RE.fullmatch(expected):
                errors.append(f"{tag}: evidence_sha256 must be 64 hex characters")
            else:
                try:
                    artifact = safe_evidence_path(evidence_root, evidence_file)
                    if not artifact.is_file():
                        errors.append(f"{tag}: evidence file not found: {evidence_file}")
                    else:
                        actual = hashlib.sha256(artifact.read_bytes()).hexdigest()
                        if actual.lower() != expected.lower():
                            errors.append(f"{tag}: SHA-256 mismatch for {evidence_file}")
                except ValueError as exc:
                    errors.append(f"{tag}: {exc}")
        if level == "VERIFIED_PHYSICAL":
            for field in ("instrument", "instrument_cal_date"):
                if field in headers and not (row.get(field) or "").strip():
                    errors.append(f"{tag}: VERIFIED_PHYSICAL requires {field}")
    return errors


def validate_traceability(path: Path) -> list[str]:
    errors: list[str] = []
    rows, headers = read_csv(path)
    missing = sorted(TRACE_REQUIRED - headers)
    if missing:
        return [f"{path}: missing required columns: {', '.join(missing)}"]
    seen: set[tuple[str, str, str]] = set()
    for line, row in enumerate(rows, start=2):
        tag = f"{path}:{line}"
        key = (row.get("req_id", "").strip(), row.get("test_id", "").strip(), row.get("gate_id", "").strip())
        if key in seen:
            errors.append(f"{tag}: duplicate req_id/test_id/gate_id mapping")
        seen.add(key)
        status = (row.get("status") or "").strip()
        level = (row.get("evidence_level") or "").strip()
        if status not in STATUSES:
            errors.append(f"{tag}: invalid status '{status}'")
        if level not in LEVELS:
            errors.append(f"{tag}: invalid evidence_level '{level}'")
        if status == "PASS":
            if level == "ASSUMED":
                errors.append(f"{tag}: PASS cannot use ASSUMED evidence")
            if not (row.get("evidence_ref") or "").strip():
                errors.append(f"{tag}: PASS requires evidence_ref")
    return errors


def validate_gates(path: Path) -> list[str]:
    errors: list[str] = []
    rows, headers = read_csv(path)
    missing = sorted(GATE_REQUIRED - headers)
    if missing:
        return [f"{path}: missing required columns: {', '.join(missing)}"]
    seen: set[str] = set()
    for line, row in enumerate(rows, start=2):
        tag = f"{path}:{line}"
        gate_id = (row.get("gate_id") or "").strip()
        if not gate_id:
            errors.append(f"{tag}: gate_id is empty")
        if gate_id in seen:
            errors.append(f"{tag}: duplicate gate_id '{gate_id}'")
        seen.add(gate_id)
        if (row.get("mandatory") or "").strip() not in {"yes", "no"}:
            errors.append(f"{tag}: mandatory must be yes or no")
        if (row.get("status") or "").strip() not in GATE_STATES:
            errors.append(f"{tag}: invalid gate status")
        required_level = (row.get("required_evidence_level") or "").strip()
        if required_level not in LEVELS:
            errors.append(f"{tag}: invalid required_evidence_level")
        if gate_id in {"G1", "G2", "G3", "G4", "G5", "G6"} and required_level != "VERIFIED_PHYSICAL":
            errors.append(f"{tag}: hardware gate {gate_id} must require VERIFIED_PHYSICAL")
        if (row.get("status") or "").strip() == "PASS":
            for field in ("reviewer", "reviewed_utc", "decision_record"):
                if not (row.get(field) or "").strip():
                    errors.append(f"{tag}: PASS gate requires {field}")
            if not UTC_RE.fullmatch((row.get("reviewed_utc") or "").strip()):
                errors.append(f"{tag}: PASS gate reviewed_utc must be UTC ISO-8601")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--measurements", type=Path, default=ROOT / "hardware/power-validation/MEASUREMENT_TEMPLATE.csv")
    parser.add_argument("--traceability", type=Path, default=ROOT / "docs/TRACEABILITY_MATRIX.csv")
    parser.add_argument("--gates", type=Path, default=ROOT / "docs/VERIFICATION_GATES.csv")
    parser.add_argument("--evidence-root", type=Path, default=ROOT)
    args = parser.parse_args()
    errors: list[str] = []
    try:
        errors.extend(validate_measurements(args.measurements, args.evidence_root))
        errors.extend(validate_traceability(args.traceability))
        errors.extend(validate_gates(args.gates))
    except (OSError, ValueError, csv.Error) as exc:
        errors.append(str(exc))
    if errors:
        print("EVIDENCE_SCHEMA_VALIDATION=FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("EVIDENCE_SCHEMA_VALIDATION=PASS")
    print("NOTE=record structure and referenced hashes only; no hardware or gate certification")
    return 0


if __name__ == "__main__":
    sys.exit(main())
