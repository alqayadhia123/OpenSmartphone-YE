# Transient Power Budget & Bench Measurement Protocol

**Scope:** CM5 IO Board and independently powered modem, after exact hardware selection.  
**Evidence state:** Planning thresholds only. No physical measurements are recorded by this document.

## 1. Candidate rail envelope

| Rail | Candidate nominal | Candidate range / constraint | Transient target | Measurement method | Status |
|---|---:|---|---|---|---|
| CM5 platform input | 5.00 V | Follow official CM5 IO Board supply requirements; CM5 input operating range is not a substitute for full-system PSU sizing | Determine from measured boot and load profile | Calibrated DMM, oscilloscope at board input, current measurement | TBD |
| Modem rail | 3.8 V candidate | Exact module datasheet governs; some modules require a different nominal/range | Derive from module TX burst profile and vendor reference design | Oscilloscope at module supply pins, short ground spring, current probe/shunt | TBD |
| 3.3 V I/O | 3.3 V candidate | Only where selected interface explicitly specifies 3.3 V | Based on connected load and regulator transient response | DMM and oscilloscope | TBD |
| 1.8 V I/O | 1.8 V candidate | Only where selected interface explicitly specifies 1.8 V | Based on connected load and regulator transient response | DMM and oscilloscope | TBD |

Do not use generic steady-state or burst-current numbers as a design specification. Modem peak current, pulse duration, allowed droop, bulk capacitance, ESR/ESL, regulator stability and PCB impedance must come from the exact module hardware design guide and be confirmed by measurement.

## 2. Bench measurement procedure

1. Record board/module SKUs, revisions, PSU model, cable, ambient temperature and instrument calibration identifiers.
2. Inspect polarity, connector pinout and unpowered resistance before applying power.
3. Begin with optional loads disconnected. Set a current limit appropriate to the defined test and hardware documentation; a 2 A limit is not approved for full CM5 boot.
4. Measure voltage at the load connector, not only at PSU terminals.
5. Capture boot, idle, CPU load, USB load, display/backlight and modem TX as separate controlled test cases.
6. For modem bursts, use the exact modem vendor prescribed test mode and a proper 50-ohm RF load/antenna arrangement. Do not transmit into an open RF port.
7. Record minimum voltage, ripple, average/peak current, temperature, throttling, resets and kernel warnings.
8. Repeat only within instrument, board and component ratings. Stop on unexpected heating, smell, smoke, instability or voltage outside vendor limits.

## 3. Pass / fail / blocked

- PASS: All measured rails remain within exact component datasheet limits for each defined load case; no brownout, unexpected reset, unsafe temperature or unexplained throttling; raw captures and metadata are archived.
- FAIL: Any limit violation, brownout, spontaneous reboot, connector/regulator overheating, or unexplained instability.
- BLOCKED: Missing exact hardware documentation, calibrated measurement equipment, safe RF load/antenna, instrument setup, or incomplete test metadata.

A software thermal-soak script or vcgencmd get_throttled result is supplementary evidence only; it does not replace oscilloscope rail measurements or establish electrical safety.
