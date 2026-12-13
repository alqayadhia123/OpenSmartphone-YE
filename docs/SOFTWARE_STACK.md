# Software stack and implementation policy

**Status:** baseline direction; component choices remain conditional on platform support and reproducible tests.

## 1. Current repository reality

The root README identifies the repository as a **v0.2.0 software scaffold**, requiring Python 3.10+ and no third-party Python dependencies for its documented checks. The modem simulator is synthetic and must remain isolated from physical hardware.

Do not describe a proposed framework or package as already integrated unless its files, dependency declaration and tests exist on the target branch.

## 2. Proposed layers

| Layer | Preferred direction | Selection condition |
|---|---|---|
| Host development | Linux, Python 3.10+ for existing scaffold | Match declared CI matrix and local test script |
| Core utilities / CLI | Python standard library initially | Add dependencies only for a demonstrated need |
| Mobile OS | Linux mobile distribution with active device support | Verify kernel, compositor, modem and update support for chosen hardware |
| Modem management | ModemManager / `mmcli` where modem plugin supports exact device | Verify USB IDs, firmware, control ports and feature support |
| Packet networking | NetworkManager where supported | Verify bearer setup, APN handling and reconnection |
| UI | Native mobile shell/toolkit selected after target platform | Validate accessibility, input, packaging and lifecycle |
| Persistent data | SQLite for local structured state when needed | Define schema migrations, backup, encryption and concurrency |
| Build and CI | GitHub Actions; Python unittest initially | Reproducible, hardware-independent jobs |
| Hardware diagnostics | Read-only probes by default; explicit opt-in for writes/transmission | Permission review and safe test procedure |

This table is a decision baseline, not a declaration that all listed components are present in the current codebase.

## 3. Modem integration rules

- Prefer ModemManager's D-Bus API for normal system integration when the modem is supported.
- Use `mmcli` for controlled inspection and documented operations.
- Treat vendor AT commands as model/firmware-specific; keep them in a tested modem profile, not generic assumptions.
- Never infer supported commands from a different SKU in the same product family.
- Separate control channel, packet-data interface, GNSS and diagnostic interfaces.
- Require an explicit test mode and operator-owned SIM for real SMS/call testing.

## 4. Dependency policy

1. Start with the standard library when it meets the requirement.
2. Before adding a package, record purpose, supported versions, license, maintenance state, transitive dependencies and security posture.
3. Pin exact versions in a lock or constraints file for applications; use hashes where the tooling supports them.
4. Generate an SBOM for release candidates.
5. Do not vendor source code without recording its origin, license and modification history.
6. Keep CI deterministic and independent of paid APIs or real cellular networks.

## 5. Build and release profiles

- **Unit profile:** no hardware, no network access, deterministic fixtures.
- **Integration profile:** local services or test doubles, isolated temporary state.
- **Lab profile:** physical modem and SIM, operator-approved test conditions, explicit human authorization.
- **Release profile:** pinned dependencies, provenance, SBOM, tests, security review and reproducible build record.

## 6. Not selected yet

The final compute module, mobile distribution, UI framework, modem SKU, voice/IMS stack, battery/PMIC, database schema and update mechanism remain open until the relevant architecture and hardware gates pass. Android is a possible later port, not a current implementation claim.
