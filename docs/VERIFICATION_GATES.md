# Verification gates and stage exit criteria

Gate definitions live in VERIFICATION_GATES.csv; requirement-to-test links live in TRACEABILITY_MATRIX.csv. G0 is an administrative/document-control gate, not a physical test; its ASSUMED level is an explicit N/A sentinel and must never be cited as evidence for a hardware requirement. G1-G6 require physical evidence for hardware exit.

## Gate state semantics
- NOT_OPEN: prerequisites not met or stage not authorized.
- OPEN: test execution is authorized; this is not a pass.
- PASS: every mandatory criterion has evidence at the required level, reviewed and signed by a named human reviewer.
- FAIL: a required criterion failed.
- BLOCKED: execution or decision is prevented by a missing dependency, instrument, operator confirmation, or safety approval.

NOT_TESTED is neither FAIL nor PASS. BLOCKED is not a successful waiver. Any exception requires a written, scoped decision with owner, date, rationale, affected requirement IDs and residual risk.

## Exit criteria

| Gate | Stage | Minimum exit evidence |
|---|---|---|
| G0 | Configuration baseline | Canonical source-of-truth record, archive disposition, license decision/status, and reviewed requirements/test/traceability baseline. |
| G1 | Linux boot/base I/O | 10 cold boots and 10 warm reboots, image SHA-256, kernel/DTB/bootloader versions, per-cycle logs, no unexplained failures. |
| G2 | Power integrity | Oscilloscope capture at board rail across startup and defined loads; 4.75-5.25 V; get_throttled=0x0; no unexplained reset or kernel undervoltage. |
| G3 | USB/storage | Bounded read/write/read and checksum test on identified mounted USB storage; no filesystem/USB errors; preserve hashes and logs. |
| G4 | Display/input | Exact panel/controller and brightness/input load recorded; display and touch work; G2 criteria remain satisfied. |
| G5 | Cellular/telephony | Exact modem SKU/firmware/operator/SIM context; registration and data; SMS send/receive; voice call and two-way audio where supported, otherwise documented scope exclusion approved by product owner. |
| G6 | Battery/charging safety | Independent review of cell, charger, protection, thermal, mechanical, fault and regulatory assumptions before battery energization. |

## Sampling and claims

10/10 cycles are an initial defect-screening threshold, not statistical reliability proof. Report sample size and exact tested configuration. A result applies only to that DUT, software image, power source, cable, peripherals, environment and procedure.

VERIFIED_PHYSICAL is required for hardware gate closure. SIMULATED is acceptable for software design iteration but cannot close a physical gate. BENCH_PARTIAL records partial progress and cannot close a mandatory physical gate.

## Execution commands

    python scripts/validate_evidence.py
    python -m unittest discover -s tests -v
    python scripts/check_docs.py

The validator checks evidence record structure and file hashes. Gate approval remains a human review decision; the validator does not set gate state or approve progression.
