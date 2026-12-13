# System Architecture — Draft 0.2

## Design principles
- Modular subsystems with documented interfaces.
- Linux-first bring-up; Android is deferred until board BSP, kernel, device tree and HAL support are proven.
- Keep modem control, application processing, power management and RF design separable.
- Prefer upstream kernel drivers and maintained mobile Linux stacks.
- Record exact component revisions, licenses, datasheets and test evidence.

## Logical blocks
```text
Touch display / touch controller / camera / audio
                    |
              ARM compute module
              Linux + mobile shell
                    |
       NetworkManager / ModemManager
                    |
      Replaceable cellular modem + SIM
                    |
          certified RF antennas

Battery + protection + charger + PMIC -> regulated rails
```

This is a logical diagram only. Electrical interfaces and voltage levels must be verified against selected datasheets before schematic capture.

## Engineering gates
1. Regional operator and network survey.
2. Component shortlist with datasheets and license/provenance review.
3. Bench prototype using current-limited external power.
4. Linux boot, display, touch, Wi-Fi, modem data, GNSS and audio validation.
5. Voice/SMS/VoLTE verification with target carrier/SIM.
6. Power architecture, battery protection and thermal tests.
7. Custom PCB and enclosure only after bench validation.
8. Reliability, security and regulatory review.
