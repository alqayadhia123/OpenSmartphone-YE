# OpenSmartphone-YE

Evidence-first, modular, repairable smartphone engineering project.

> Status: v0.3.0 development branch. Prototype 0.1 is an approved engineering direction, not a built device. The modem simulator is synthetic only. No hardware prototype, cellular call path, Linux phone image, battery system, or Android port has been validated.

## Run checks

Requires Python 3.10+; no third-party Python dependencies are required.

```sh
sh scripts/run_tests.sh
# Windows:
scripts\\run_tests.bat
# Mock modem only:
PYTHONPATH=src python -m opensmartphone.cli modem-sim registered
# Read-only host tool inventory:
PYTHONPATH=src python -m opensmartphone.cli doctor
# Optional read-only ModemManager discovery:
PYTHONPATH=src python -m opensmartphone.cli modem-probe
# Generate local component SQLite database:
python scripts/build_component_db.py
# Check KiCad CLI availability / run ERC and DRC when native projects exist:
python scripts/check_kicad.py
```

The simulator never accesses a modem, SIM, serial port, network or RF transmitter. The optional modem probe calls only `mmcli -L`; it does not register, connect, send SMS or transmit.

## Prototype 0.1 direction

The approved sequence is a modular bench prototype: ARM compute candidate + independent replaceable cellular modem + separately validated display/touch + peripherals. Raspberry Pi Compute Module is an evaluation candidate only, not a frozen hardware choice. Cellular selection is blocked on Yemen operator/network confirmation. Early bring-up uses documented carrier power with a current-limited bench supply; no custom battery/charger circuit is approved.

- [Prototype 0.1 execution plan](docs/PROTOTYPE_V0_1_PLAN.md)
- [Subsystem interface matrix](docs/PROTOTYPE_INTERFACE_MATRIX.md)
- [Engineering decision log](docs/DECISION_LOG.md)

Linux boot and basic I/O come before display/touch integration, cellular data, voice/SMS, battery design, custom PCB and enclosure. Android/AOSP is deferred until board-specific BSP, kernel, device tree, HAL and boot-chain support are proven.

## CM5 power validation

The first bench power-validation platform is the official CM5 IO Board with CM5. The protocol covers safe 5 V rail probing, oscilloscope capture, read-only software evidence collection, repeatable test records and explicit PASS/FAIL/BLOCKED criteria. The unified [evidence schema](docs/EVIDENCE_SCHEMA.md), [measurement template](hardware/power-validation/MEASUREMENT_TEMPLATE.csv), [requirements-to-test traceability matrix](docs/TRACEABILITY_MATRIX.csv), and [stage exit gates](docs/VERIFICATION_GATES.md) are checked by scripts/validate_evidence.py. No physical power measurements have been performed yet. See [CM5 power validation](hardware/power-validation/README.md), [test protocol](hardware/power-validation/TEST_PROTOCOL.md), and [measurement CSV template](hardware/power-validation/MEASUREMENT_TEMPLATE.csv). Run python scripts/validate_evidence.py to validate record structure and artifact hashes; this does not certify hardware. The bounded USB filesystem/power-observation script is [scripts/usb_power_test.sh](scripts/usb_power_test.sh); see [how to interpret its logs and identify a flash drive with lsusb](hardware/power-validation/USB_TEST_RESULTS.md). The one-hour thermal screening script is [scripts/thermal_soak_test.sh](scripts/thermal_soak_test.sh), with separate [thermal and 24-hour stability instructions](hardware/power-validation/THERMAL_STABILITY.md). Neither script replaces physical instrumentation or proves hardware stability. A clean software result is not electrical certification and does not measure source current.

## CM5 connectivity and phone bring-up

The [connectivity bring-up guide](docs/PHONE_CONNECTIVITY_BRINGUP.md) defines isolated Wi-Fi, Bluetooth, cellular-data, voice/SMS, contacts, phone UI and combined-load gates. The read-only inventory script is [scripts/phone_connectivity_diagnostics.sh](scripts/phone_connectivity_diagnostics.sh); it discovers host interfaces and saves a report with a SHA-256 manifest but does not enable radios, connect, pair or transmit. Physical radio, SIM, voice and application validation remain NOT TESTED until evidence is collected on the CM5IO and exact peripherals. Do not assume the CM5 SKU includes wireless, or that LTE data support implies voice/VoLTE support. See the [mmcli SIM PIN/PUK, SMS and voice test procedure](docs/MMCLI_SIM_SMS_VOICE_TEST.md) for guarded local commands and evidence criteria.

## ModemManager read-only integration

The read-only Python adapter provides `modem-probe` and `modem-inspect INDEX` commands. It normalizes selected ModemManager JSON fields while omitting common SIM/device identifiers. A single snapshot is labeled `BENCH_PARTIAL`; it does not prove packet data, SMS, voice, VoLTE or RF compliance. See [ModemManager adapter documentation](docs/MODEMMANAGER_ADAPTER.md). Example:

```sh
PYTHONPATH=src python -m opensmartphone.cli modem-probe
PYTHONPATH=src python -m opensmartphone.cli modem-inspect 0\n# Store a privacy-minimized BENCH_PARTIAL observation in SQLite:\nPYTHONPATH=src python -m opensmartphone.cli modem-record 0 --db artifacts/modem-observations.sqlite3
```

## Open-source references and LTE benchmark

Reference-project review and reuse boundaries are documented in [REFERENCE_PROJECT_COMPARISON.md](docs/REFERENCE_PROJECT_COMPARISON.md). An anonymized, aggregated LTE dataset from the MIT-licensed [Altair project](https://github.com/jbejart/Altair) is included under [data/benchmarks/altair_lte](data/benchmarks/altair_lte/README.md), with upstream attribution and license. It is external reference data, not CM5 or Yemen field evidence.

Run the offline comparison (Python 3.10+, standard library only):

```sh
python scripts/analyze_lte_benchmark.py
```

The tool compares RSRP, RSRQ and RSSI means per anonymized device against aligned NEMO reference intervals, producing bias, MAE, RMSE and Pearson r in `artifacts/lte-benchmark/`. Results are explicitly labeled `SIMULATED`. No modem, SIM, RF transmitter, GPS, or network is accessed. Do not use this dataset to claim Yemen coverage or carrier compatibility.

## KiCad hardware design and fabrication

See [KiCad learning path](docs/KICAD_LEARNING_PATH.md), [hardware workspace](hardware/kicad/README.md), [LED exercise](hardware/kicad/learning/led_indicator/README.md), [component catalogue](data/components/README.md), and [fabrication release procedure](docs/KICAD_FABRICATION_RELEASE.md).

A strict export tool is available at `scripts/export_fabrication.py`. It requires matching native KiCad project, schematic and board files; runs ERC and DRC with all severities; exports Gerber copper/mask/silkscreen/outline layers and Excellon drill files; and creates a ZIP only after the operator confirms a Gerber Viewer inspection. See [manufacturing instructions](hardware/kicad/manufacturing/README.md).

The current repository still has no native KiCad board project, so no actual Gerber/Drill manufacturing archive has been generated. The catalogue is generic training data, not an approved purchasing BOM.

## Architecture direction

ARM compute platform + touchscreen + independently selected cellular modem + Linux mobile stack. Board, modem, display, power and RF components remain TBD until datasheets, regional operator support and safety constraints are verified.

See:
- [Architecture](docs/ARCHITECTURE.md)
- [Requirements](docs/REQUIREMENTS.md)
- [Software stack](docs/SOFTWARE_STACK.md)
- [Hardware selection gate](docs/HARDWARE_SELECTION_GATE.md)
- [Regional cellular validation](docs/REGIONAL_NETWORK_VALIDATION.md)
- [Source and license register](docs/research/SOURCE_REGISTER.md)
- [KiCad project/license review](docs/research/KICAD_PROJECT_REVIEW.md)
- [License and provenance policy](docs/LICENSE_AND_PROVENANCE.md)
- [Test matrix](docs/TEST_MATRIX.md)
- [Roadmap](docs/ROADMAP.md)

## Safety

Do not connect unverified battery/charging circuits or transmit with uncertified RF designs. Validate operator bands, SIM provisioning, modem SKU/firmware, VoLTE profile and local approvals before purchase.

## License

Project-wide license is undecided. No third-party source code or KiCad board files have been copied in this scaffold. Do not redistribute combined derivative work until licensing is resolved.


## Application Center and APK support

The proposed [Application Center and application catalog](docs/APP_STORE_AND_APPLICATION_CATALOG.md) separates Linux packages from Android APKs. APKPure is documented as an optional external Android source, not a trusted system repository. The current Linux-first CM5 direction does not yet provide a validated Android runtime or APK installer; Android app installation remains gated on platform validation. No APKPure client, APK binaries, graphical store, or application installations are included at this stage.


## Open Source Hub — downloadable libraries and projects

The curated [Open Source Hub catalog](data/resources/catalog.json) and [download workflow](docs/OPEN_SOURCE_HUB.md) let a developer list and shallow-clone selected upstream source repositories from the project CLI. Downloads go to `downloads/resources/<resource-id>`; each clone records its resolved commit SHA and provenance. This downloads source only: it does not install packages, build code, run scripts, or prove license clearance or CM5 compatibility.

```sh
PYTHONPATH=src python -m opensmartphone.cli resource-list
PYTHONPATH=src python -m opensmartphone.cli resource-download libqmi
```


## v0.4 architecture and hardware evidence pack

- [Repository governance and SSOT](docs/REPOSITORY_GOVERNANCE_AND_SSOT.md)
- [Subsystem ICD and power sequencing](docs/SUBSYSTEM_INTERFACE_MATRIX.md)
- [Transient power and bench protocol](docs/TRANSIENT_POWER_AND_BENCH_PROTOCOL.md)
- [Yemen regional cellular validation](docs/REGIONAL_CELLULAR_VALIDATION_YE.md)
- [Engineering risk register](docs/ENGINEERING_RISK_REGISTER.md)
- [Requirements traceability and exit gates](docs/TRACEABILITY_AND_EXIT_GATES.md)
- [Blank CM5 power measurement template](data/measurements/cm5_bench_power_template.csv)

All hardware values are provisional until matched to exact board/module datasheets and physical measurement. No hardware gate is passed by these documents alone.

## Graphical Open Source Hub

A responsive Arabic RTL phone UI is now available through a loopback-only local service. It supports catalog search/filtering, project details, source-download progress and cancellation, managed-download listing, provenance review, storage usage and safe deletion of managed downloads.

See [Graphical Open Source Hub documentation](docs/OPEN_SOURCE_HUB_UI.md).

Run from the repository root:

```sh
PYTHONPATH=src python -m opensmartphone.hub_server --host 127.0.0.1 --port 8765
```

Open http://127.0.0.1:8765/ on the same device. On a systemd-based Linux phone, run `sh scripts/install_hub_user.sh` once to install the user service and application-launcher icon; afterwards the hub opens from the phone app grid without a terminal. The UI opens in the browser and is not yet a native Phosh/GTK application. CM5 touch-device validation remains pending. Downloads are source-only and are never installed or executed.
