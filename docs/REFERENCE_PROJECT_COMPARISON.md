# Open-source reference projects and integration decision

## Audited references

| Reference | What was inspected | License | Reuse decision |
|---|---|---|---|
| [PulsePhone](https://github.com/pulseopen/PulsePhone) | Modular SoM/mainboard and DF40 subsystem architecture; display, camera and audio modules | GPL-3.0 | Architecture reference only in this change. No source, PCB, or CAD files copied. Any future derivative must undergo GPL compatibility review. |
| [embedded-linux](https://github.com/ambrosiobing/embedded-linux) | Reproducible embedded Linux workflow, hardware-vs-host test separation, LTE router/ModemManager patterns | MIT | Adapt concepts and independently written tests/scripts; no source files copied in this change. Preserve MIT notice if future code is copied. |
| [VRP](https://github.com/roach350/VRP) | Feature-phone stack design using ModemManager/libmm-glib and mmsd-tng; voice capability depends on modem and carrier support | GPL-2.0 | Architecture reference only; no code copied. |
| [Altair](https://github.com/jbejart/Altair) | LTE KPI collection and validation workflow against aligned NEMO measurements | MIT | Imported the two anonymized, aggregated CSV benchmark files with upstream MIT attribution and license. |

## Compatibility and scope

OpenSmartphone-YE currently targets a CM5IO bench platform and a Linux-first bring-up sequence. Altair is an Android application and is not installable as a CM5 Linux package. Its processed CSV data can validate an offline analysis pipeline, but cannot validate the CM5 modem, Yemen operators, RF performance, calls, SMS, or VoLTE.

PulsePhone uses a different compute module and connector scheme. Its DF40 pinout and PCB files must not be applied to CM5IO. VRP is a software architecture reference, not evidence that any particular modem/carrier pair supports voice.

## Comparison dimensions for later physical validation

- LTE KPI reporting: RSRP (dBm), RSRQ (dB), RSSI (dBm), plus source and timestamp.
- Reference alignment: compare the same interval and location; do not compare unrelated routes.
- Error metrics: bias, MAE, RMSE, and Pearson correlation, reported per anonymized device and KPI.
- Hardware provenance: modem model/firmware, carrier, SIM profile, antenna, band, location, ambient conditions, tool and calibration status.
- Evidence label: imported reference dataset results remain SIMULATED for this project's acceptance gates. CM5 field records must be collected independently and stored as BENCH_PARTIAL or VERIFIED_PHYSICAL only after the applicable criteria are met.

## Reproduction

From the repository root with Python 3.10+:

```sh
python scripts/analyze_lte_benchmark.py
PYTHONPATH=. python -m unittest tests.test_lte_benchmark -v
```

Outputs are written to `artifacts/lte-benchmark/`. They are generated results and should not be committed as physical evidence.

## Source references

- PulsePhone: https://github.com/pulseopen/PulsePhone
- embedded-linux: https://github.com/ambrosiobing/embedded-linux
- VRP: https://github.com/roach350/VRP
- Altair: https://github.com/jbejart/Altair
