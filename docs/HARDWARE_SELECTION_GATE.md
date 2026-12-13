# Hardware selection and procurement gate

**Status:** no final handset hardware selection is approved by this document. CM5 is an evaluation candidate only.

## 1. Purpose

Prevent a prototype mockup, product listing or unverified compatibility claim from becoming a purchase or fabrication decision. Each candidate must have an evidence packet and pass the gates below.

## 2. Candidate record

For every candidate, record:

- Manufacturer, exact product name, full SKU/variant and hardware revision.
- Datasheet and official product page, document revision/date and archived copy where permitted.
- Operating voltage, peak/typical current, startup/transient behavior and thermal limits.
- Interfaces, pinout, connector type, logic levels and required host drivers.
- Dimensions, mounting, mass, antenna keep-outs and service access.
- Lifecycle, supply chain, country of origin where relevant, price/date and availability.
- Software support, firmware update path, security advisories and license terms.
- Known incompatibilities, assumptions and unresolved questions.

## 3. Gate sequence

| Gate | Evidence required | Pass condition |
|---|---|---|
| G0 — Identity | Exact SKU/revision and manufacturer documentation | No ambiguity between similar variants |
| G1 — Electrical | Datasheet limits, power budget, startup and protection analysis | All rails and transients within verified limits |
| G2 — Interface | Pinout, voltage levels, bus topology, connector and driver support | No undocumented wiring assumptions |
| G3 — Regional radio | Bands, RATs, antenna ports, SIM and operator requirements | At least one target network path is evidence-backed |
| G4 — Thermal/mechanical | Thermal data, dimensions, CAD fit, antenna and service clearances | No unresolved critical interference |
| G5 — Safety/compliance | Battery/charger protections, RF approvals, EMC/SAR and local requirements | Qualified review and applicable evidence complete |
| G6 — Lab validation | Bring-up record, measurements, firmware, test scripts and results | Repeatable tests pass on the exact revision |
| G7 — Release selection | Signed decision record, BOM revision and change impact | Human approval recorded |

A candidate cannot skip a gate. A gate may be marked **Not applicable** only with written rationale.

## 4. Current candidate posture

| Item | Current posture | What is still needed |
|---|---|---|
| Raspberry Pi Compute Module 5 | Evaluation candidate, not final selection | Exact CM5 variant, carrier design, thermal/power evaluation, boot and workload tests |
| CM5 IO Board | Development/evaluation carrier only | Confirm dimensions, connectors, power configuration and suitability for bench use |
| Official Raspberry Pi 27W USB-C PSU | Previously identified as the selected bench supply in project discussion; verify exact regional model and operating envelope before use | Official datasheet/product evidence, cable and load compatibility; this is not a battery/charging design |
| LTE modem | No SKU selected | Exact module SKU/firmware, regional bands, interface, antenna requirements, certifications |
| Display/touch | TBD | Panel/controller datasheet, interface compatibility, brightness and power |
| Battery/charger/PMIC | Blocked / not designed | Cell selection, protection, charger design, thermal and safety review |
| Antennas | TBD | Bands, matching, efficiency, isolation, placement and compliance |

Do not label a component **tested** because a simulator, mock BOM or web demo displays it. Use **candidate**, **selected for bench evaluation**, or **validated on revision X** as appropriate.

## 5. Power and battery safety

- Never connect a lithium cell to a development board or custom circuit based on nominal voltage alone.
- Verify cell chemistry, charge profile, protection, current limits, temperature sensing, connector polarity and fault behavior.
- Calculate worst-case simultaneous compute, modem transmit, display, audio and peripheral loads.
- Evaluate inrush, brownout, thermal rise and cable/connector ratings.
- Do not fabricate or energize a custom battery/charger board without qualified review and controlled test equipment.

## 6. RF and antenna safety

- Use only approved module configurations and antennas within documented limits.
- Verify antenna connector, feed loss, ground plane, keep-out, isolation and simultaneous-radio constraints.
- Do not transmit until local regulatory and operator conditions are confirmed.
- Record module firmware, antenna model, cable, test location and network/operator for every RF result.

## 7. Decision record template

```yaml
candidate_id: HW-CANDIDATE-###
manufacturer:
exact_sku:
hardware_revision:
datasheet_url:
datasheet_revision:
gates:
  G0_identity: pending
  G1_electrical: pending
  G2_interface: pending
  G3_regional_radio: pending
  G4_thermal_mechanical: pending
  G5_safety_compliance: pending
  G6_lab_validation: pending
  G7_release_selection: pending
decision: candidate
decision_owner:
decision_date:
evidence_files: []
open_risks: []
```

## 8. Approval rule

Passing the technical gates makes a candidate eligible for approval; it does not authorize spending, public claims, fabrication or release by itself. The project owner must approve the final selection and its recorded BOM revision.
