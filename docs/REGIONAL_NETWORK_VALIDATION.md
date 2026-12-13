# Regional cellular validation — Yemen-first plan

**Status:** operator compatibility is **unverified**. This document defines the evidence needed; it does not assert current coverage, band plans, service availability or regulatory approval.

## 1. Scope

Validate a specific modem SKU and firmware against a specific operator, SIM/account type, location and service. Results are time- and location-dependent. A result for one operator, governorate, modem variant or firmware must not be generalized to another.

## 2. Operators and evidence collection

Create one record per operator/brand actually available to the test team. Do not assume corporate relationships, radio technologies, bands or service support from historical information or a brand name.

Obtain current evidence from:
1. Operator technical/support channels or published official documentation.
2. Regulator publications and applicable national frequency/allocation documents.
3. Modem manufacturer datasheet, firmware release notes and carrier certification.
4. Direct controlled tests using a valid SIM and permitted equipment.

For every operator, record the legal operator name, consumer brand, test location, date, SIM type, subscription/provisioning, roaming status and source of each technical claim. If an operator does not provide a band or IMS profile in writing, mark it **Unknown**, not inferred.

## 3. Required compatibility fields

| Field | Required evidence |
|---|---|
| Radio access technology | Operator confirmation or regulator evidence, plus modem support |
| Frequency bands | Exact uplink/downlink band and duplex mode; compare against exact modem SKU |
| Channel bandwidth / CA | Needed only where performance targets depend on it |
| SIM and provisioning | SIM form factor, PIN state, APN, data plan, VoLTE/IMS provisioning |
| Packet data | Attach, PDP/PDN/PDU session, DNS, routing and sustained data |
| SMS | Mobile-originated and mobile-terminated SMS; transport mode and encoding |
| Voice | Circuit-switched fallback or IMS/VoLTE support, as applicable |
| Emergency calling | Applicable local requirements and approved test method; never improvise a live emergency call |
| Roaming | Explicitly tested and separately recorded |
| Antenna | Band coverage, connector, gain, matching and placement |
| Regulatory | Device/module approvals and local authorization for operation |

## 4. Capability is not transitive

These are independent outcomes:

- SIM recognized ≠ network registered.
- Registered ≠ packet data working.
- Packet data working ≠ SMS working.
- LTE data working ≠ VoLTE provisioned.
- VoLTE profile present ≠ successful two-way voice call.
- Outgoing SMS/call working ≠ incoming SMS/call working.
- One successful test location ≠ nationwide coverage.
- Modem certification ≠ certification of the assembled handset.

## 5. Lab test procedure

1. Record exact modem SKU, hardware revision, firmware and USB IDs.
2. Record host OS/kernel, ModemManager and NetworkManager versions.
3. Record operator, SIM type, redacted SIM/account reference, APN and test location.
4. Inspect modem and SIM state using read-only diagnostics first.
5. Test registration and signal reporting without changing radio configuration unnecessarily.
6. Test packet data with a controlled endpoint and record latency, throughput and disconnect/recovery.
7. Test SMS MO and MT using a consenting test endpoint; redact phone numbers and message contents.
8. Test voice MO and MT only when the operator confirms provisioning and the test is lawful; verify two-way audio and teardown.
9. Do not place a real emergency call as a test. Use an operator/regulator-approved test procedure.
10. Repeat at multiple times and locations before making coverage or reliability statements.

## 6. Test record template

```yaml
test_id: NET-YYYYMMDD-###
date_utc:
operator_legal_name:
brand:
location_general:
modem_exact_sku:
modem_hw_revision:
modem_firmware:
host_os_kernel:
modemmanager_version:
networkmanager_version:
sim_type:
apn_profile:
radio_technology:
bands_observed_or_confirmed: []
registration: not_tested
packet_data: not_tested
sms_mo: not_tested
sms_mt: not_tested
voice_mo: not_tested
voice_mt: not_tested
volte_ims: unknown
roaming: not_tested
signal_metrics_and_method:
test_equipment:
evidence_files: []
privacy_redactions_checked: false
limitations: []
reviewer:
```

## 7. Yemen-specific open questions

The following remain **TBD until supported by current primary evidence**:
- Which operators and brands are available at each intended test location.
- Exact RATs and frequency bands in use at those locations.
- Whether the target operator provisions the selected modem/firmware for IMS/VoLTE.
- Whether SMS and voice are supported on the chosen modem's firmware and carrier profile.
- Local authorization and certification requirements for the assembled device and its RF configuration.
- Availability of operator test SIMs, lab support and approved emergency-call test arrangements.

## 8. Release criteria

A regional compatibility statement must name the exact modem SKU, firmware, operator, service, location class, test date and evidence. Avoid broad wording such as “works in Yemen” unless the test scope truly supports it. Publish only redacted records and do not expose IMSI, ICCID, phone numbers, credentials or message content.
