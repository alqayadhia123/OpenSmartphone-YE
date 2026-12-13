# Test matrix

| ID | Scope | Method | Status | Evidence |
|---|---|---|---|---|
| SW-PY | Python package | unittest discovery | PASS locally | 11 tests |
| SW-DOC | Required docs and local links | scripts/check_docs.py | PASS locally | stdout |
| SIM-MODEM | Mock states | CLI modem-sim | PASS locally | JSON output |
| DB-CATALOG | Component CSV to SQLite and integrity check | scripts/build_component_db.py + unittest | PASS locally | SQLite integrity_check=ok; 3 records |
| HOST-TOOLS | Host tool discovery | CLI doctor | Informational | JSON report |
| KICAD-ERC/DRC | Native schematic/PCB validation | scripts/check_kicad.py | BLOCKED: KiCad CLI and native project absent | No ERC/DRC report |
| MODEM-PROBE | ModemManager enumeration | CLI modem-probe (mmcli -L only) | BLOCKED here: mmcli absent | Host output required |
| HW-BOOT | Board boot | Physical target | NOT TESTED | Board logs |
| NET-LTE | Modem attach/data | Certified modem + SIM | NOT TESTED | ModemManager logs |
| TEL-VOLTE | Voice over LTE | Carrier-provisioned modem/SIM | NOT TESTED | Call/audio evidence |
| PWR-SAFE | Battery/charging | Reviewed design + instruments | BLOCKED | Electrical/thermal report |

Simulator output must never be used as evidence that physical tests passed. Passing KiCad ERC/DRC also does not prove electrical functionality or manufacturing yield.
