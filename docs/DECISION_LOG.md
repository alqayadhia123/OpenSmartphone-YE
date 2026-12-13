# Engineering Decision Log

## DEC-001 — Modular bench prototype before custom motherboard

- **Date:** 2026-12-13
- **Status:** Accepted as process direction
- **Decision:** Build the first prototype from independently replaceable compute, display/touch, cellular and peripheral modules. Defer a custom motherboard until interfaces are frozen and bench tests pass.
- **Rationale:** Reduces simultaneous unknowns, makes subsystem failures diagnosable, and avoids committing to unverified RF, power and display designs.
- **Consequences:** Early prototype may be physically larger and less integrated than a commercial phone. This is intentional.
- **Revisit when:** Linux boot, display/touch, modem/operator and power requirements are evidenced.

## DEC-002 — Raspberry Pi Compute Module as evaluation candidate

- **Date:** 2026-12-13
- **Status:** Candidate accepted; hardware selection OPEN
- **Decision:** Include the Raspberry Pi Compute Module family in the ARM compute evaluation. Do not freeze a module generation or carrier board yet.
- **Rationale:** A module/carrier approach supports replaceability and staged Linux bring-up. This is a project evaluation hypothesis, not proof of smartphone suitability.
- **Required comparison:** At least one alternative ARM module/board, Linux support lifecycle, display interfaces, USB/PCIe/I/O, memory/storage, power, thermal constraints, carrier availability and cost.
- **Revisit when:** Official documentation and a completed comparison matrix are available.

## DEC-003 — Cellular modem selection blocked by Yemen operator compatibility

- **Date:** 2026-12-13
- **Status:** BLOCKED
- **Decision:** No modem purchase or final modem selection until target operator technology, bands, SIM provisioning, VoLTE profile, certification and field coverage are verified.
- **Rationale:** Modem support varies by exact SKU and carrier; LTE data support does not prove voice/SMS/VoLTE compatibility.
- **Required evidence:** Operator confirmation plus exact modem SKU/firmware documentation and controlled field/bench test plan.

## DEC-004 — Battery and custom power design deferred

- **Date:** 2026-12-13
- **Status:** DEFERRED
- **Decision:** Use a documented carrier input with current-limited bench power for early tests. Do not design or connect a custom lithium battery/charger subsystem yet.
- **Rationale:** Cell selection, charge profile, peak loads, protection, thermal behavior and enclosure constraints are not yet frozen.
- **Revisit when:** Power budget and exact cell/charger/PMIC data are available and reviewed.

## DEC-005 — Android/AOSP deferred; Linux bring-up first

- **Date:** 2026-12-13
- **Status:** Accepted for prototype sequence
- **Decision:** Prove Linux boot, display, touch and peripheral interfaces before evaluating Android/AOSP.
- **Rationale:** Android requires board-specific boot chain, kernel, device tree, HAL and vendor support. A mobile shell on Linux is an early integration UI, not a finished smartphone OS.
- **Revisit when:** Selected board has a viable maintained BSP and required device support.
