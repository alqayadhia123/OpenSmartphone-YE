# Test matrix

| ID | Scope | Method | Status | Evidence |
|---|---|---|---|---|
| SW-PY | Python package | unittest discovery | Run in CI/local | Test log |
| SW-DOC | Required docs and local links | scripts/check_docs.py | Run in CI/local | stdout |
| SIM-MODEM | Mock states | CLI modem-sim | Run in CI/local | JSON output |
| HOST-TOOLS | Host tool discovery | CLI doctor | Informational | JSON report |
| HW-BOOT | Board boot | Physical target | NOT TESTED | Board logs |
| NET-LTE | Modem attach/data | Certified modem + SIM | NOT TESTED | ModemManager logs |
| TEL-VOLTE | Voice over LTE | Carrier-provisioned modem/SIM | NOT TESTED | Call/audio evidence |
| PWR-SAFE | Battery/charging | Reviewed design + instruments | BLOCKED | Electrical/thermal report |

Simulator output must never be used as evidence that physical tests passed.
