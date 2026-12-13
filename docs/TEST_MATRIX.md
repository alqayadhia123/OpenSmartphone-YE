# Test matrix

| ID | Scope | Method | Status | Evidence |
|---|---|---|---|---|
| SW-PY | Python package | unittest discovery | PASS locally | Test log |
| SW-DOC | Required docs and local links | scripts/check_docs.py | PASS locally | stdout |
| SIM-MODEM | Mock states | CLI modem-sim | PASS locally | JSON output |
| HOST-TOOLS | Host tool discovery | CLI doctor | Informational | JSON report |
| MODEM-PROBE | ModemManager enumeration | CLI modem-probe (`mmcli -L` only) | BLOCKED here: mmcli absent | Host output required |
| HW-BOOT | Board boot | Physical target | NOT TESTED | Board logs |
| NET-LTE | Modem attach/data | Certified modem + SIM | NOT TESTED | ModemManager logs |
| TEL-VOLTE | Voice over LTE | Carrier-provisioned modem/SIM | NOT TESTED | Call/audio evidence |
| PWR-SAFE | Battery/charging | Reviewed design + instruments | BLOCKED | Electrical/thermal report |

Simulator output must never be used as evidence that physical tests passed.
