# OpenSmartphone-YE

Evidence-first, modular, repairable smartphone engineering project.

> Status: v0.2.0 software scaffold. The modem simulator is synthetic only. No hardware prototype, cellular call path, Linux phone image, battery system, or Android port has been validated.

## Run checks

Requires Python 3.10+; no third-party Python dependencies are required.

```sh
sh scripts/run_tests.sh
# Windows:
scripts\run_tests.bat
# Mock modem only:
PYTHONPATH=src python -m opensmartphone.cli modem-sim registered
# Read-only host probe:
PYTHONPATH=src python -m opensmartphone.cli doctor
```

The simulator never accesses a modem, SIM, serial port, network or RF transmitter.

## Engineering documentation

The engineering baseline and verification plan are maintained in the [documentation index](docs/README.md). The documents distinguish implemented code from proposed design, candidate hardware and unverified regional capabilities.

## Architecture direction

ARM compute platform + touchscreen + independently selected cellular modem + Linux mobile stack. Board, modem, display, power and RF components remain TBD until datasheets, regional operator support and safety constraints are verified.

See:
- [Architecture](docs/ARCHITECTURE.md)
- [Requirements](docs/REQUIREMENTS.md)
- [Software stack](docs/SOFTWARE_STACK.md)
- [Hardware selection gate](docs/HARDWARE_SELECTION_GATE.md)
- [Regional cellular validation](docs/REGIONAL_NETWORK_VALIDATION.md)
- [Source and license register](docs/research/SOURCE_REGISTER.md)
- [License and provenance policy](docs/LICENSE_AND_PROVENANCE.md)
- [Test matrix](docs/TEST_MATRIX.md)
- [Roadmap](docs/ROADMAP.md)

## Safety

Do not connect unverified battery/charging circuits or transmit with uncertified RF designs. Validate operator bands, SIM provisioning, modem SKU/firmware, VoLTE profile and local approvals before purchase.

## License

Project-wide license is undecided. No third-party source code is copied in this scaffold. Do not redistribute combined derivative work until licensing is resolved.
