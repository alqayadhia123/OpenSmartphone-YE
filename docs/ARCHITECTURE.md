# System architecture

**Status:** proposed architecture for a modular, repairable smartphone.  
**Baseline:** software scaffold; no end-to-end physical system has been validated.

## 1. Design intent

OpenSmartphone-YE explores a modular ARM/Linux handset with replaceable compute, cellular, display/input, power, audio and camera subsystems. The architecture prioritizes repairability, documented interfaces, safe failure modes, reproducible software and regional network evidence.

The architecture is intentionally **platform-neutral** until the hardware selection gates pass. A Raspberry Pi Compute Module 5 (CM5) may be evaluated as a development compute platform; this does not make it the final phone compute module or prove that the CM5 I/O carrier is a handset motherboard.

## 2. Logical architecture

```text
┌─────────────────────────────────────────────────────┐
│ User experience                                     │
│ Dialer / Contacts / SMS UI / Settings / Diagnostics │
└───────────────────────┬─────────────────────────────┘
                        │ documented app/service APIs
┌───────────────────────▼─────────────────────────────┐
│ Mobile OS and system services                       │
│ Linux distribution + compositor + audio + policy    │
│ NetworkManager / ModemManager (where supported)     │
└───────────────┬───────────────────┬─────────────────┘
                │                   │
┌───────────────▼────────┐  ┌───────▼─────────────────┐
│ Compute subsystem     │  │ Cellular subsystem       │
│ ARM SoC / RAM / boot  │  │ modem / SIM / antennas   │
│ storage / security    │  │ USB or UART control      │
└───────────────┬────────┘  └───────┬─────────────────┘
                │                   │
┌───────────────▼───────────────────▼─────────────────┐
│ Board-level interfaces and power domains            │
│ display / touch / audio / camera / sensors / GPIO    │
│ regulated rails / thermal / ESD / mechanical frame  │
└─────────────────────────────────────────────────────┘
```

This is a logical decomposition, not a wiring diagram. Exact buses, connectors, voltages, pin assignments, thermal limits and RF layout must come from selected component datasheets and validated schematics.

## 3. Subsystem boundaries

| Subsystem | Responsibility | Interface candidates | Current state |
|---|---|---|---|
| Compute | Boot, application execution, storage and system security | SoC module, carrier, USB, PCIe, I²C, SPI, UART | CM5 is an evaluation candidate only |
| Cellular | Registration, packet data, SMS and voice capabilities | USB, UART, SIM interface, RF ports | Modem SKU and carrier compatibility TBD |
| Display/input | Touch display, buttons and status indicators | DSI, HDMI, USB, I²C, GPIO | TBD |
| Power | Input protection, charging, battery management and regulated rails | USB-C input, PMIC, battery fuel gauge | Not designed or validated |
| Audio | Earpiece, microphone, speaker and headset path | I²S, PCM, USB audio, analog codec | TBD |
| Camera/sensors | Imaging and optional motion/environment sensing | CSI, I²C, SPI, USB | TBD |
| Mechanical | Enclosure, mounting, antenna clearance and serviceability | CAD-defined mechanical interfaces | Concept only; not fabrication-ready |

## 4. Cellular control and data flow

Expected Linux integration path, subject to modem support:

1. Modem firmware exposes documented control/data interfaces.
2. ModemManager discovers and manages the modem where the plugin supports its chipset and firmware.
3. NetworkManager manages packet-data connectivity where configured.
4. Applications consume OS-level services; they should not directly manipulate modem AT ports during normal operation.
5. Diagnostics may use `mmcli` and vendor-documented AT commands in a controlled lab session.

A successful registration indication is not proof of packet data, SMS, emergency calling, or voice/VoLTE. Each capability has a separate requirement and test case. Do not infer voice support from LTE data support.

## 5. Trust and safety boundaries

- Keep modem control, application UI and privileged system services separated.
- Do not expose modem AT ports or diagnostic APIs to untrusted network clients.
- Do not store SIM PINs, carrier credentials or private keys in source control.
- Require explicit operator action for RF transmission and real-network tests.
- Power, battery, charging, thermal and RF designs require independent review before energizing or transmitting.
- Treat simulator output and synthetic signal metrics as test fixtures, never as measured radio conditions.

## 6. Failure and recovery principles

- A modem disconnect must not crash the UI or corrupt user data.
- Network loss must be represented distinctly from modem absence, SIM rejection and registration denial.
- Persistent state must be versioned and recoverable; destructive reset must be explicit.
- Logs must redact phone numbers, IMSI/ICCID, authentication material and message bodies by default.
- Watchdog, thermal shutdown and low-battery behavior must be defined before hardware integration.

## 7. Architecture decisions still open

| Decision | Current disposition | Evidence needed |
|---|---|---|
| Final compute module | Open | Performance, power, thermal, lifecycle, carrier design and availability |
| Cellular modem SKU | Open | Exact SKU/firmware, supported bands, interfaces, regional operator tests |
| Linux mobile distribution | Evaluation required | Device support, maintenance, security updates and telephony integration |
| Voice path | Open | Operator IMS/VoLTE profile, audio routing and successful call tests |
| Battery and charger | Blocked | Cell datasheet, protection, charger/PMIC design, thermal and safety review |
| Antenna design | Blocked | Band coverage, matching, isolation, SAR/EMC and regulatory assessment |

## 8. Related requirements and verification

See [Requirements](REQUIREMENTS.md), [Hardware selection gate](HARDWARE_SELECTION_GATE.md), [Regional network validation](REGIONAL_NETWORK_VALIDATION.md), and [Test matrix](TEST_MATRIX.md). An architecture block is not considered implemented until its interfaces, implementation revision and test evidence are recorded.
