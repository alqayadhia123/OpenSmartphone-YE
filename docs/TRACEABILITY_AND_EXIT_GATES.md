# Requirements Traceability Matrix (RTM) & Phase Exit Gates

## 1. Requirements traceability matrix

| Req ID | Requirement | Architecture / ICD reference | Verification method | Test / evidence artifact | Current status |
|---|---|---|---|---|---|
| REQ-01 | Modular separation of compute, modem, display and power | SUBSYSTEM_INTERFACE_MATRIX.md | Design inspection and ICD review | ICD and interface pinout review | DESIGN SPECIFICATION; no hardware |
| REQ-02 | Offline software simulation has no hardware/RF side effects | SOFTWARE_STACK.md | Unit tests and mocked CLI | tests/test_modem.py, tests/test_modem_manager.py | SOFTWARE TESTS ONLY |
| REQ-03 | Deterministic component database generation | Component catalog documentation | Schema and reproducibility tests | Component DB build/test when present | VERIFY CURRENT TREE |
| REQ-04 | Safe compute/modem rail stability under load | TRANSIENT_POWER_AND_BENCH_PROTOCOL.md | DMM/scope/current/thermal bench capture | data/measurements/ | NOT STARTED; no physical runs |
| REQ-05 | Yemen cellular band, SIM, SMS, voice and VoLTE compatibility | REGIONAL_CELLULAR_VALIDATION_YE.md | Primary-source review and field tests | Modem/field test records | BLOCKED |
| REQ-06 | Native KiCad ERC/DRC and fabrication output review | KiCad project review | ERC/DRC and visual Gerber audit | Native KiCad project and exported files | PENDING; no production PCB asserted |
| REQ-07 | Repository SSOT and governance checks | REPOSITORY_GOVERNANCE_AND_SSOT.md | Automated path/consistency audit | scripts/audit_repo_consistency.py | IMPLEMENTATION PENDING |

## 2. Sequential phase exit gates

### Gate 0 — safe bench preparation
- [ ] Exact CM5 IO Board revision and official supply requirements recorded.
- [ ] PSU, cable, current limit and instrument calibration identified.
- [ ] Unpowered inspection and polarity/short checks documented.
- [ ] UART voltage and pinout confirmed; adapter VCC not connected.

### Gate 1 — compute and Linux bring-up
- [ ] CM5 boots with stable input voltage and captured serial log.
- [ ] Kernel/thermal/undervoltage logs archived.
- [ ] USB and thermal tests completed with raw evidence and no electrical claims beyond measurements.

### Gate 2 — modem and regional cellular proof
- [ ] Exact modem SKU and hardware design guide reviewed.
- [ ] Correct power rail and RF load/antenna validated.
- [ ] Modem enumerates via USB/PCIe and mmcli state is recorded.
- [ ] Local SIM registration, data, SMS and voice verified independently.

### Gate 3 — display, touch and system integration
- [ ] Exact panel and touch controller documentation reviewed.
- [ ] MIPI DSI display and touch input verified on target hardware.
- [ ] UI connects to real ModemManager backend without leaking subscriber identifiers.

### Gate 4 — custom carrier and battery system
- [ ] Native KiCad schematic/PCB passes ERC/DRC with review evidence.
- [ ] Gerber/drill output inspected.
- [ ] Certified battery charger, fuel gauge and protection path validated independently before integration.

No gate is considered passed by a design document, simulator, or CI result alone.
