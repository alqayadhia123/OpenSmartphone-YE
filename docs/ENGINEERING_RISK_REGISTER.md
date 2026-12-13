# Engineering Risk Register & Safety Gate

**Severity:** S1 (minor) to S4 (critical)  
**Likelihood:** L1 (rare) to L4 (likely without controls)

| Risk ID | Domain | Hazard / failure mode | Severity | Likelihood | Mandatory control | Closure evidence |
|---|---|---|---:|---:|---|---|
| RSK-01 | Power / battery | Thermal runaway, fire or over-discharge from unverified battery/charger | S4 | L3 | No custom battery/charger circuit in Prototype 0.1. Use an appropriately rated, current-limited bench source for controlled bench tests only. | Safety review and certified component datasheets |
| RSK-02 | RF / regulatory | PA damage, spurious emissions or regulatory non-compliance | S4 | L3 | Do not transmit without vendor-compliant antenna or 50-ohm load; use approved modules and test procedures. | RF measurement and regulatory evidence |
| RSK-03 | Electrical / I/O | SoC/modem damage from logic mismatch or back-powering | S3 | L4 | Enforce datasheet-based voltage compatibility, sequencing and level translation; inspect schematic before connection. | Schematic review and oscilloscope captures |
| RSK-04 | Cellular / BOM | Modem incompatible with Yemen operator bands, SIM or voice services | S3 | L3 | Block procurement until regional validation is complete. | Completed operator evidence matrix and field tests |
| RSK-05 | Architecture / repository | Drift between historical project packs and active branch | S2 | L4 | Maintain SSOT index and automated repository audit. | Passing audit and reviewed migration record |
| RSK-06 | Legal / IP | Redistribution of mixed-license schematics, footprints or code | S3 | L3 | Maintain provenance register; do not redistribute until project license is approved. | Approved license decision and notices |
| RSK-07 | Supply sequencing | Back-powering, latch-up or brownout during staged power transitions | S4 | L3 | Validate each interface and rail against exact board/module documents before connecting loads. | Bench captures and signed test record |

Risk scores are qualitative engineering judgments, not measured failure probabilities.
