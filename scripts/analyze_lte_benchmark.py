#!/usr/bin/env python3
"""Compare anonymized Altair LTE measurements with aligned NEMO references.

Uses only the Python standard library. This is an offline benchmark tool; it
never accesses a modem, SIM, network, GPS receiver, or RF hardware.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Iterable

METRICS = ("rsrp_mean", "rsrq_mean", "rssi_mean")
REQUIRED_PHONE = {"deviceModel", "interval", *METRICS}
REQUIRED_REFERENCE = {"interval", *METRICS}


def read_rows(path: Path, required: set[str]) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        fields = set(reader.fieldnames or [])
        missing = required - fields
        if missing:
            raise ValueError(f"{path}: missing columns: {', '.join(sorted(missing))}")
        rows = list(reader)
    if not rows:
        raise ValueError(f"{path}: no data rows")
    return rows


def number(row: dict[str, str], key: str, source: str) -> float:
    try:
        value = float(row[key])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError(f"{source}: invalid numeric value for {key}") from exc
    if not math.isfinite(value):
        raise ValueError(f"{source}: non-finite numeric value for {key}")
    return value


def pearson(xs: list[float], ys: list[float]) -> float | None:
    if len(xs) < 2:
        return None
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    dx, dy = [x - mx for x in xs], [y - my for y in ys]
    denom = math.sqrt(sum(x*x for x in dx) * sum(y*y for y in dy))
    return sum(a*b for a, b in zip(dx, dy)) / denom if denom else None


def compare(phone_rows: Iterable[dict[str, str]],
            reference_rows: Iterable[dict[str, str]]) -> list[dict[str, object]]:
    reference: dict[str, dict[str, str]] = {}
    for row in reference_rows:
        key = row["interval"]
        if key in reference:
            raise ValueError(f"duplicate reference interval: {key}")
        reference[key] = row

    grouped: dict[str, list[dict[str, str]]] = {}
    for row in phone_rows:
        grouped.setdefault(row["deviceModel"], []).append(row)

    results: list[dict[str, object]] = []
    for device, rows in sorted(grouped.items()):
        for metric in METRICS:
            pairs = [(number(row, metric, device),
                      number(reference[row["interval"]], metric, "reference"))
                     for row in rows if row["interval"] in reference]
            if not pairs:
                continue
            observed = [pair[0] for pair in pairs]
            expected = [pair[1] for pair in pairs]
            errors = [a - b for a, b in pairs]
            results.append({
                "device": device,
                "metric": metric,
                "n_intervals": len(pairs),
                "bias": sum(errors) / len(errors),
                "mae": sum(abs(error) for error in errors) / len(errors),
                "rmse": math.sqrt(sum(error * error for error in errors) / len(errors)),
                "pearson_r": pearson(observed, expected),
            })
    if not results:
        raise ValueError("no matching intervals between phone and reference datasets")
    return results


def write_results(results: list[dict[str, object]], out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    csv_path = out_dir / "lte_benchmark_metrics.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)
    (out_dir / "lte_benchmark_metrics.json").write_text(
        json.dumps({
            "evidence_level": "SIMULATED",
            "source_scope": "external aggregated LTE benchmark; not CM5/Yemen field evidence",
            "results": results,
        }, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phone", type=Path, default=Path("data/benchmarks/altair_lte/Altair_measurements_aligned.csv"))
    parser.add_argument("--reference", type=Path, default=Path("data/benchmarks/altair_lte/nemo_measurements_aligned.csv"))
    parser.add_argument("--out", type=Path, default=Path("artifacts/lte-benchmark"))
    args = parser.parse_args()
    try:
        phone = read_rows(args.phone, REQUIRED_PHONE)
        reference = read_rows(args.reference, REQUIRED_REFERENCE)
        results = compare(phone, reference)
        write_results(results, args.out)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"wrote {len(results)} comparison rows to {args.out}")
    print("evidence_level=SIMULATED; external dataset only; no local modem was tested")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
