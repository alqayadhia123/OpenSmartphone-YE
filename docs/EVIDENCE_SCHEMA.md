# Unified engineering evidence schema

**Purpose:** one evidence contract for requirements, tests, measurements, and stage gates. It distinguishes software verification from physical validation; it does not promote results automatically.

## Evidence levels

| Level | Meaning | Allowed interpretation |
|---|---|---|
| ASSUMED | Datasheet, design assumption, or unverified statement | Input to a test; never a test pass |
| SIMULATED | Unit/integration test, mock, emulator, or synthetic dataset | Software/model behavior only |
| BENCH_PARTIAL | Physical measurement with incomplete coverage or conditions | Partial bench evidence only; not a full gate pass |
| VERIFIED_PHYSICAL | Physical test meets its approved method, limits, coverage, and evidence requirements | Valid only for the recorded DUT/configuration and tested conditions |

Evidence level describes the strongest evidence actually attached to that record. It is not a confidence score. Never infer VERIFIED_PHYSICAL from clean CI, a successful CLI command, a datasheet, or a simulator.

## Measurement record contract

hardware/power-validation/MEASUREMENT_TEMPLATE.csv remains the common CSV template. One row represents one metric from one test execution. Repeat run_id and test_id for multiple metrics from the same run. Use UTC timestamps in ISO-8601 form (YYYY-MM-DDTHH:MM:SSZ).

Required for every populated row: test_id, req_id, run_id, timestamp_utc, dut, metric, value, unit, result, evidence_level, operator. Use empty fields only where genuinely inapplicable; explain material omissions in notes.

Allowed result: PASS, FAIL, BLOCKED, NOT_RUN. BLOCKED requires blocked_reason. PASS requires an existing evidence_file under the supplied evidence root and a matching SHA-256 in evidence_sha256. ASSUMED cannot be marked PASS. A physical power/thermal/RF measurement marked VERIFIED_PHYSICAL must identify the instrument and relevant setup fields.

Keep evidence_file as a relative path beneath the evidence root. Absolute paths, parent traversal (..), missing files, and hash mismatches are rejected. Keep raw scope files and logs outside Git unless reviewed and sanitized. Do not store PIN/PUK, passwords, IMSI, IMEI, full ICCID, phone numbers, private keys, or unredacted personal data in evidence.

## Traceability contract

docs/TRACEABILITY_MATRIX.csv maps each requirement to one or more tests and a gate. Every row has a status and evidence level. A requirement may be NOT_TESTED or BLOCKED without being misrepresented as failed. A PASS row requires a concrete evidence reference and a level other than ASSUMED; physical acceptance requires VERIFIED_PHYSICAL.

## Gate policy

docs/VERIFICATION_GATES.csv defines exit criteria. Gate states are NOT_OPEN, OPEN, PASS, FAIL, BLOCKED. A gate is eligible for PASS only when every mandatory criterion has linked traceability evidence at the required level. BENCH_PARTIAL is not sufficient where VERIFIED_PHYSICAL is required. No script auto-approves a gate or authorizes the next stage; a named human reviewer must record the decision.

## Validator

Run from repository root:

    python scripts/validate_evidence.py

To validate a collected evidence bundle outside the repository:

    python scripts/validate_evidence.py --measurements path/to/measurements.csv --traceability docs/TRACEABILITY_MATRIX.csv --evidence-root path/to/evidence

A successful validator run means only that the CSV structure, references, and supplied file hashes satisfy the schema. It does not mean the hardware passed.

## Change control

Update requirements, tests, traceability rows, gate criteria, and evidence together in one reviewed change. Changes to limits require a cited datasheet/design decision and approval before a new test is run. Preserve prior raw evidence; do not rewrite historical results to match new criteria.
