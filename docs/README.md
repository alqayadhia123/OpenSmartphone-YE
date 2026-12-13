# Documentation index

This directory is the engineering record for OpenSmartphone-YE. It distinguishes **implemented**, **proposed**, **candidate**, **unknown**, and **verified** items. A statement is not verified merely because it appears in a design, simulator, demo, issue, or vendor marketing page.

## Documents

| Document | Purpose |
|---|---|
| [Architecture](ARCHITECTURE.md) | System boundaries, interfaces, trust and data flows |
| [Requirements](REQUIREMENTS.md) | Traceable functional, safety, security and quality requirements |
| [Software stack](SOFTWARE_STACK.md) | Selected baseline, alternatives and decision gates |
| [Hardware selection gate](HARDWARE_SELECTION_GATE.md) | Evidence required before selecting or purchasing hardware |
| [Regional network validation](REGIONAL_NETWORK_VALIDATION.md) | Yemen operator, bands, SIM, voice, SMS and regulatory validation |
| [Source register](research/SOURCE_REGISTER.md) | Primary references, relevance and verification status |
| [License and provenance](LICENSE_AND_PROVENANCE.md) | Copyright, licensing, attribution and reproducibility rules |
| [Test matrix](TEST_MATRIX.md) | What is tested, how, and what remains untested |
| [Roadmap](ROADMAP.md) | Staged delivery with exit criteria |

## Project baseline

- Repository baseline: `main` at the time this document set was prepared.
- The root README describes the project as a **v0.2.0 software scaffold**.
- The modem simulator is synthetic. It is not a modem driver and does not transmit RF.
- No physical phone prototype, cellular call path, battery/charging system, Linux phone image, or Android port is claimed as validated by this documentation.
- The documents define an evidence plan; they do not certify hardware, operator compatibility, regulatory compliance, or product readiness.

## Status vocabulary

- **Verified** — supported by a reproducible test or authoritative artifact recorded with date, version, environment and result.
- **Implemented** — code or design artifact exists in the repository; functionality may still be untested.
- **Candidate** — plausible option awaiting the relevant selection gate.
- **Proposed** — architectural direction, not yet implemented or approved.
- **Unknown / TBD** — evidence is absent or conflicting.
- **Blocked** — work cannot proceed safely until a named dependency or decision is resolved.

## Change control

Update the relevant requirement IDs, decision records, test evidence and roadmap gate together when a decision changes. Do not silently turn a candidate into a selected component. Hardware purchase, RF transmission, battery work, public deployment, release tagging and merging remain explicit human decisions.
