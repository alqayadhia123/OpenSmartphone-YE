# Test matrix

| ID | Scope | Method | Status | Evidence |
|---|---|---|---|---|
| SW-PY | Python package | unittest discovery | PASS locally | 11 tests previously; new fabrication helper tests added and pending CI |
| SW-DOC | Required docs and local links | scripts/check_docs.py | PASS locally before fabrication docs | Re-run CI |
| SIM-MODEM | Mock states | CLI modem-sim | PASS locally | JSON output |
| DB-CATALOG | Component CSV to SQLite and integrity check | scripts/build_component_db.py + unittest | PASS locally | SQLite integrity_check=ok; 3 records |
| FAB-HELPERS | SHA-256 and Gerber/Excellon output gate | tests/test_fabrication.py | Added; pending CI | Unit tests |
| KICAD-ERC | Native schematic validation | kicad-cli sch erc --severity-all | BLOCKED: no native schematic / CLI | No ERC report |
| KICAD-DRC | Native PCB validation | kicad-cli pcb drc --severity-all | BLOCKED: no native board / CLI | No DRC report |
| GERBER | Copper/mask/silkscreen/outline export | scripts/export_fabrication.py | BLOCKED: no native board / CLI | No Gerber files |
| EXCELLON | Drill export | scripts/export_fabrication.py | BLOCKED: no native board / CLI | No drill files |
| GERBER-VIEW | Visual inspection | KiCad Gerber Viewer | NOT RUN | No exported layers |
| HW-BOOT | Board boot | Physical target | NOT TESTED | Board logs |
| NET-LTE | Modem attach/data | Certified modem + SIM | NOT TESTED | ModemManager logs |
| PWR-SAFE | Battery/charging | Reviewed design + instruments | BLOCKED | Electrical/thermal report |
| EVIDENCE-SCHEMA | Measurement records, evidence hashes, traceability and gate registers | scripts/validate_evidence.py | CI validation | Validator output; no hardware certification |

Simulator output must never be used as evidence that physical tests passed. Passing KiCad ERC/DRC also does not prove electrical functionality or manufacturing yield.
