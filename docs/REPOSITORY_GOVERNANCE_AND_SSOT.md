# Repository Governance & Single Source of Truth (SSOT)

**Status:** Proposed integration policy for Prototype 0.1 / v0.4 alignment  
**Current working PR:** research/altair-lte-benchmark → work/v0.3-kicad  
**Policy:** Evidence-first; no unverified claims. This document does not promote or merge a branch.

## 1. Authoritative artifact hierarchy

| Layer | Authoritative path | Role | Evidence state |
|---|---|---|---|
| Core software and CLI | src/opensmartphone/ | Host diagnostics, simulator, read-only ModemManager adapter, source-download CLI | Software; hardware interaction unverified |
| Hardware and KiCad | hardware/kicad/ | Learning circuits and future native design artifacts | No production carrier PCB claimed |
| Component data | data/components/ | Component catalog and training/evaluation metadata | Not a procurement BOM |
| Architecture and gates | docs/ | Requirements, ICD, safety, cellular and verification records | Design specification unless evidence attached |
| Physical measurements | data/measurements/ | Standardized CM5 bench logs | Zero physical runs unless a signed measurement record is added |
| UI prototype | prototype/ui/index.html | Browser-only RTL prototype | Simulation only |

The current branch and PR are integration work, not the release SSOT. Resolve duplicate artifacts only through reviewed changes; do not delete historical files based on filename similarity alone.

## 2. Deprecated or superseded artifacts

- prototype/ui/main.html is deprecated if present; prototype/ui/index.html is the intended UI entry point.
- Legacy flat software/ scripts are superseded by src/opensmartphone/ when equivalent functionality is verified.
- Historical archives are provenance inputs, not authoritative live source trees.

## 3. Licensing and provenance gate

Project-wide license state: UNDECIDED until a documented decision is approved.

- Do not redistribute combined derivative work containing third-party schematics, footprints, code, fonts, icons, or datasets until LICENSE and docs/LICENSE_AND_PROVENANCE.md are reviewed.
- Candidate software licenses: Apache-2.0 or MIT.
- Candidate hardware licenses: CERN-OHL-S v2 or CC-BY-SA 4.0.
- These are candidates, not an adopted license. Preserve upstream notices and record exact source revisions.

## 4. Pull-request promotion rules

Every PR targeting an integration or release branch must:
1. Pass sh scripts/run_tests.sh.
2. Pass python scripts/audit_repo_consistency.py.
3. Build component data deterministically when the component database tool is present.
4. Run KiCad ERC/DRC only when native project files exist.
5. Label evidence as [SIMULATION], [DOCS-ONLY], [SOFTWARE-TESTED], or [BENCH-VERIFIED].
6. State hardware tests not performed and list remaining blockers.

Merge, release, deployment, procurement, and public fabrication outputs require explicit human approval.
