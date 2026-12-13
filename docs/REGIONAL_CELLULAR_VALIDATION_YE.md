# Regional Cellular Validation Protocol — Yemen

**Status:** BLOCKED pending operator, regulatory, RF and field evidence.  
**Procurement rule:** Do not select a modem SKU or design an RF matching network from unverified band assumptions.

## 1. Operator verification matrix

| Operator / brand label | Network technologies | Bands | Voice path | SMS / USSD | Provisioning / regulatory | Status |
|---|---|---|---|---|---|---|
| Yemen Mobile | Verify current deployed technologies with operator/primary evidence | TBD by region and date | Verify CSFB/VoLTE/legacy voice availability | Test with authorized SIM | Verify SIM profile, IMEI rules and import/type approval | UNVERIFIED |
| SABAFON | Verify current deployed technologies with operator/primary evidence | TBD | Verify | Test | Verify | UNVERIFIED |
| YOU (formerly MTN Yemen branding) | Verify current deployed technologies with operator/primary evidence | TBD | Verify | Test | Verify | UNVERIFIED |
| Y Telecom | Verify current deployed technologies with operator/primary evidence | TBD | Verify | Test | Verify | UNVERIFIED |

Do not copy historical frequency/band claims into procurement baseline without a dated primary source or repeatable field observation. Operator branding, network technology and service availability may vary by location and over time.

## 2. Evidence collection

1. Record test date/time, governorate/city, indoor/outdoor context and handset/modem model.
2. Use a legally operated reference handset or modem to record serving technology, band, EARFCN/ARFCN where available, PCI/cell identity where lawful, signal metrics and SIM/operator.
3. Verify exact modem regional variant, firmware, supported bands, antenna requirements and vendor certification.
4. Check whether voice requires VoLTE/IMS provisioning or whether a supported fallback exists; a successful LTE data session does not prove voice service.
5. Test outgoing/incoming calls, SMS send/receive and USSD separately using authorized test endpoints.
6. Verify APN and data session behavior independently from voice and SMS.
7. Check local import, type-approval and antenna requirements before procurement or public use.
8. Preserve privacy: redact IMSI, ICCID, IMEI, MSISDN and personal cell identifiers from public evidence.

## 3. Modem selection gate

A candidate Quectel, SIMCom, Fibocom or other modem SKU remains a candidate only. Lock the exact part number and regional suffix after:
- dated primary operator evidence for required bands and services;
- modem datasheet and hardware design guide review;
- local SIM registration and provisioning test;
- data, SMS, voice and VoLTE/CSFB test as applicable;
- antenna and regulatory review.

No Yemen carrier compatibility is established by the software simulator, imported public datasets, or a successful mmcli enumeration alone.
