# System requirements

**Status:** baseline requirements for design and verification. Requirement wording is normative; implementation status is tracked separately.

## 1. Priority and verification conventions

- **MUST**: mandatory for a safe and credible minimum system.
- **SHOULD**: expected unless a documented trade-off is approved.
- **MAY**: optional capability.
- Verification methods: **T** test, **I** inspection, **A** analysis, **D** demonstration.
- Initial status for requirements in this document is **Not verified** unless a specific evidence artifact is linked in the repository.

## 2. Functional requirements

| ID | Requirement | Priority | Verification |
|---|---|---:|---|
| FR-001 | The system MUST boot from a documented, reproducible software image on the selected compute platform. | MUST | T |
| FR-002 | The system MUST expose modem presence, SIM state, registration state and signal metrics as distinct states when the modem supports them. | MUST | T |
| FR-003 | The modem simulator MUST be clearly labeled synthetic and MUST NOT open physical modem, serial, SIM or RF interfaces. | MUST | T/I |
| FR-004 | Real modem control MUST use documented OS services or an explicitly isolated diagnostic interface. | MUST | I/T |
| FR-005 | Packet data, SMS MO/MT, voice MO/MT and emergency-call capability MUST be verified independently. | MUST | T |
| FR-006 | The UI MUST distinguish no modem, no SIM, SIM PIN required, registration denied, roaming, registered and network unavailable where supported. | SHOULD | T |
| FR-007 | User data MUST persist across ordinary reboot and MUST have a documented backup/recovery method. | MUST | T |
| FR-008 | The system SHOULD support replaceable compute and cellular modules without requiring destructive enclosure modification. | SHOULD | I/D |
| FR-009 | Diagnostics MUST identify whether values are simulated, reported by firmware, or independently measured. | MUST | I/T |

## 3. Hardware and electrical requirements

| ID | Requirement | Priority | Verification |
|---|---|---:|---|
| HW-001 | Every powered component MUST have a verified input-voltage and current envelope from its datasheet. | MUST | I/A |
| HW-002 | Power rails MUST be budgeted for peak and transient load, not only typical consumption. | MUST | A/T |
| HW-003 | Battery and charging circuitry MUST NOT be energized until protection, charger compatibility, thermal behavior and polarity are reviewed. | MUST | I/A/T |
| HW-004 | RF connectors, antenna paths and module grounding MUST follow the selected vendor reference design. | MUST | I/A |
| HW-005 | The enclosure MUST preserve antenna clearance, thermal paths, service access and mechanical retention. | MUST | I/D |
| HW-006 | Any fabrication release MUST include dimensioned CAD, board files, BOM, assembly notes and revision identifiers. | MUST | I |
| HW-007 | No component may be marked selected or tested solely because it appears in a mockup or generated BOM. | MUST | I |

## 4. Regional network requirements

| ID | Requirement | Priority | Verification |
|---|---|---:|---|
| NET-001 | Exact modem SKU and firmware MUST support at least one target operator's verified bands and radio technology. | MUST | I/T |
| NET-002 | Operator, region, SIM type, provisioning and supported services MUST be recorded for every network test. | MUST | I |
| NET-003 | LTE data registration MUST NOT be treated as proof of VoLTE or voice support. | MUST | I/T |
| NET-004 | SMS send and receive MUST be tested separately with timestamps and redacted identifiers. | MUST | T |
| NET-005 | Voice call setup, two-way audio, call release and incoming-call behavior MUST be tested separately. | MUST | T |
| NET-006 | RF operation MUST comply with applicable local approvals, operator requirements and device/module certifications. | MUST | I/A |

## 5. Security and privacy requirements

| ID | Requirement | Priority | Verification |
|---|---|---:|---|
| SEC-001 | Privileged diagnostic endpoints MUST bind to loopback by default and require explicit secure configuration before remote access. | MUST | T/I |
| SEC-002 | Secrets, SIM identifiers and message contents MUST NOT be committed to the repository or emitted in default logs. | MUST | I/T |
| SEC-003 | Software dependencies MUST be pinned or reproducibly resolved and reviewed for known vulnerabilities before release. | SHOULD | I/T |
| SEC-004 | Update and recovery procedures MUST preserve integrity and provide a documented rollback path. | SHOULD | T |
| SEC-005 | The system MUST document its threat model before exposing network services or storing sensitive user data. | MUST | I |

## 6. Software quality requirements

| ID | Requirement | Priority | Verification |
|---|---|---:|---|
| SW-001 | Automated tests MUST run without physical hardware by using deterministic fixtures and simulators. | MUST | T |
| SW-002 | CI MUST test the supported Python versions declared by the project and report each matrix result. | SHOULD | T |
| SW-003 | Localhost tests MUST be isolated from configured HTTP proxies. | MUST | T |
| SW-004 | Documentation links and required project files MUST be checked automatically. | SHOULD | T |
| SW-005 | Changes MUST be patch-first, reviewable and accompanied by tests appropriate to their risk. | MUST | I |
| SW-006 | A failed or skipped test MUST NOT be reported as passed. | MUST | I |

## 7. Acceptance baseline

A software-only milestone may be accepted when deterministic unit/integration tests, documentation checks and CI pass. It must be described as a software milestone. A physical-phone milestone additionally requires completed hardware gates, real operator test records, electrical/thermal review and applicable compliance evidence.

## 8. Traceability

Use requirement IDs in test names, issue titles, PR descriptions and evidence records where practical. Update this table when requirements change; do not delete a requirement simply because it is not yet implemented. Record waivers with rationale, owner, date and expiry.
