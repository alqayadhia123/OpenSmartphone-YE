# Verification and test matrix

**Status:** test plan. A row marked “planned” or “not run” is not a pass. Test results must be tied to a commit, environment and artifact.

## 1. Evidence record minimum

For each run record: test ID, commit SHA, date/time UTC, OS/runner, runtime versions, command, exit code, pass/fail/skip counts, log/artifact URL and known limitations. For hardware tests also record exact board/module revisions, firmware, instruments, calibration status, operator/SIM and test location as appropriate.

## 2. Software test matrix

| ID | Area | Method / command | Environment | Current baseline status |
|---|---|---|---|---|
| T-SW-001 | Python unit tests | `sh scripts/run_tests.sh` | Python 3.10+ per README | Not independently executed while preparing these docs |
| T-SW-002 | Modem simulator CLI | `PYTHONPATH=src python -m opensmartphone.cli modem-sim registered` | No hardware/network | Documented command; execution not verified here |
| T-SW-003 | Read-only host diagnostics | `PYTHONPATH=src python -m opensmartphone.cli doctor` | Linux host; inspect permissions | Documented command; execution not verified here |
| T-SW-004 | Python version matrix | GitHub Actions on declared supported versions | Ubuntu runner | Verify actual workflow and run record |
| T-SW-005 | Docs links/consistency | Repository-specific checker, if present | CI | Checker existence and result TBD |
| T-SW-006 | Security/static checks | Dependency audit, secret scan, static analysis | CI | Not established by README |
| T-SW-007 | Persistence/recovery | Unit and fault-injection tests | Temporary filesystem | Not established |
| T-SW-008 | Web/API prototype | Unit, integration and security tests | Isolated test server | Prototype is not the current software baseline unless integrated |

## 3. Hardware and cellular matrix

| ID | Test | Required setup | Acceptance evidence | Status |
|---|---|---|---|---|
| T-HW-001 | Compute boot and stability | Exact compute + carrier + power supply | Boot logs, uptime, thermal and revision record | Not tested |
| T-HW-002 | Power characterization | Rated supply, calibrated meter/scope, safe load | Idle/peak/transient measurements | Not tested |
| T-HW-003 | Thermal characterization | Enclosure and ambient record | Temperature over defined workload/time | Not tested |
| T-HW-004 | Display/touch | Selected panel and driver | Resolution, touch accuracy, suspend/resume | Not tested |
| T-MODEM-001 | Modem enumeration | Exact modem and host | USB IDs, kernel logs, ModemManager state | Not tested |
| T-MODEM-002 | SIM and registration | Valid operator SIM | Redacted state and operator/location/date | Not tested |
| T-NET-001 | Packet data | Confirmed APN and operator provisioning | DNS, route, transfer and recovery logs | Not tested |
| T-NET-002 | SMS MO/MT | Two consenting endpoints | Send/receive results, redacted record | Not tested |
| T-NET-003 | Voice MO/MT | Operator-confirmed voice profile | Two-way audio, setup and teardown evidence | Not tested |
| T-NET-004 | VoLTE/IMS | Exact modem firmware and provisioned SIM | IMS registration and successful controlled call | Not tested |
| T-SAFE-001 | Battery/charging protections | Reviewed battery/charger design | Qualified review and controlled test report | Blocked; no design validated |
| T-RF-001 | RF/regulatory | Approved lab/configuration | Applicable certification and measured evidence | Not tested |

## 4. Test safety

- Unit and simulator tests must not open physical modem ports or transmit RF.
- Real SMS and voice tests require consenting endpoints and lawful operator service.
- Never use a real emergency call as an improvised test.
- Do not energize unreviewed battery/charging circuits.
- Redact phone numbers, IMSI/ICCID, credentials, message content and precise personal location from public artifacts.

## 5. CI interpretation

A green CI run proves only the jobs and commit that actually ran. It does not prove hardware operation, cellular compatibility, safety certification or end-to-end phone behavior. Record skipped jobs and missing matrix legs explicitly.

## 6. Release acceptance

A software milestone requires its declared software tests and CI checks to pass. A hardware milestone additionally requires the relevant hardware, thermal, power, modem, operator and safety evidence. Any unmet critical test blocks the corresponding claim.
