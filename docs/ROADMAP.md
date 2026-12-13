# Project roadmap

**Baseline:** software scaffold. Dates are intentionally omitted until capacity, hardware availability and regional dependencies are known.

## Principles

- Deliver evidence-backed increments; do not optimize for feature count.
- Keep the simulator useful but visibly separate from physical modem behavior.
- Resolve safety, power and network unknowns before purchasing or fabricating.
- Every stage has a reviewable artifact, test evidence and explicit exit gate.
- A completed software stage does not imply a working physical handset.

## Stage 0 — Repository and evidence foundation

**Work**
- Establish architecture, requirements, software stack, hardware gates, regional validation, source register, license/provenance, test matrix and roadmap.
- Audit broken links, duplicate prototypes, branch drift and existing CI definitions.
- Decide how the supported code line is identified; avoid claiming that inactive branches are part of `main`.

**Exit criteria**
- Documentation links resolve on the reviewed branch.
- Requirements have IDs and verification methods.
- Unknowns and non-verified claims are explicit.
- Project license decision is recorded or the repository remains clearly unlicensed/undecided.

## Stage 1 — Reproducible software scaffold

**Work**
- Establish one canonical Python package and test entry point.
- Make CI run the documented test suite on declared Python versions.
- Add deterministic fixtures and simulator safety tests.
- Add repository consistency and documentation checks only when scripts exist and are tested.

**Exit criteria**
- Clean checkout can run tests using documented commands.
- CI results are green for the exact reviewed commit.
- Simulator is proven not to access physical modem/RF interfaces.
- No hardware capability is claimed from software-only tests.

## Stage 2 — Compute platform bench evaluation

**Work**
- Evaluate CM5 or another candidate against G0–G6.
- Confirm exact compute variant, carrier, PSU, thermal solution, boot media and kernel support.
- Build a repeatable power/thermal/boot test procedure.

**Exit criteria**
- Candidate selection record completed.
- Bench tests pass on identified hardware revisions.
- Power and thermal margins documented.
- Human approval before purchase or design freeze.

## Stage 3 — Cellular module and regional proof

**Work**
- Select exact modem SKU only after datasheet and regional evidence.
- Validate host interface, drivers, SIM, registration and packet data.
- Separately investigate SMS, voice, IMS/VoLTE and emergency requirements.

**Exit criteria**
- Exact operator/SIM/location test records exist.
- Required bands and service provisioning are evidenced.
- SMS and voice results are independently tested.
- Regulatory and antenna constraints are reviewed.

## Stage 4 — Integrated Linux handset prototype

**Work**
- Integrate selected compute, modem, display, input, audio and enclosure.
- Define secure diagnostics, logging redaction, recovery and update strategy.
- Validate suspend/resume, thermal behavior and serviceability.

**Exit criteria**
- Reproducible system image and bill of materials.
- End-to-end test records for each claimed capability.
- Safety review completed for power and RF configuration.
- No unresolved critical mechanical/electrical issues.

## Stage 5 — Productization and release readiness

**Work**
- Resolve project license and third-party notices.
- Produce SBOM, provenance manifest, manufacturing files and assembly/service documentation.
- Conduct security, reliability, usability and compliance review.
- Define support and update lifecycle.

**Exit criteria**
- Release checklist approved by project owner.
- Required compliance and operator evidence complete.
- Reproducible build and rollback procedure documented.
- Release artifacts signed and versioned.

## Backlog — deferred or optional

- Android port: deferred until compute, modem and driver platform are stable.
- Custom PCB: blocked until interface and power requirements are frozen.
- Custom battery pack/charger: blocked pending qualified safety engineering.
- Public compatibility claims: blocked until repeatable operator evidence exists.
- Additional app ecosystem and cloud services: out of scope until core handset functions are validated.

## Change log

| Revision | Change |
|---|---|
| 1.0 | Initial evidence-first roadmap and stage gates |
