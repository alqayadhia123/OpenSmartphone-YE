# System Architecture — Prototype 0.1 Draft

## Design principles
- Modular, replaceable subsystems with documented and verified interfaces.
- Linux-first bring-up; Android is deferred until board BSP, kernel, device tree, HAL and boot-chain support are proven.
- Keep modem control, application processing, power management and RF design separable.
- Prefer upstream kernel drivers and maintained mobile Linux stacks.
- Record exact component revisions, licenses, datasheets and test evidence.
- Do not freeze components based on connector shape or generic interface names.

## Logical blocks
```text
Touch display + touch controller / camera / audio
                    |
         ARM compute module candidate
              Linux + mobile shell
                    |
       USB / PCIe / UART (exact interface TBD)
                    |
       Replaceable cellular modem + SIM
                    |
          certified RF antennas

Documented bench supply (initial bring-up)
                    |
         compute/carrier power input

Battery + protection + charger + PMIC -> regulated rails
        (deferred until cell and load budget are defined)
```

This is a logical diagram only. It is not an electrical schematic. Electrical interfaces, pin assignments, voltage levels, sequencing and current limits must be verified against exact selected datasheets before connection or schematic capture.

## Provisional compute direction
Raspberry Pi Compute Module family is included as a candidate for evaluation, not a final selection. Compare at least one alternative ARM platform for Linux support lifecycle, I/O, display path, memory/storage, power, thermal behavior, carrier availability, documentation and cost. Freeze the exact module and carrier only after a documented decision.

ESP32-S3 or STM32 may be used as auxiliary controllers for a defined peripheral or low-level control task; neither is the main application processor for this smartphone architecture.

## Software direction
- Reproducible Linux image and documented boot chain first.
- Validate kernel, device tree, firmware, storage and basic I/O.
- Evaluate a maintained mobile shell (for example, Phosh) after display/input support is established.
- ModemManager is a candidate for modem discovery and controlled data integration.
- Android/AOSP remains a later phase requiring board-specific BSP, kernel, device tree, HAL and verified boot support.

## Engineering gates
1. Regional operator and network survey, especially Yemen target-operator technology, bands, SIM provisioning and VoLTE.
2. Compute module/carrier comparison with official datasheets and support evidence.
3. Exact display/touch assembly selection with controller, pinout, voltage and driver verified.
4. Bench prototype using documented carrier power and a current-limited supply.
5. Linux boot, display, touch, Wi-Fi, modem data, GNSS and audio validation.
6. Voice/SMS/VoLTE verification with target carrier/SIM as separate tests.
7. Power budget, battery protection and thermal review.
8. Custom PCB and enclosure only after bench validation and interface freeze.
9. Reliability, security, regulatory and repairability review.

## Current limitations
No compute module, carrier, display, modem, battery or final RF design is selected. No physical prototype, cellular attach/call/SMS test, battery validation, custom PCB or regulatory certification is claimed. See [Prototype 0.1 execution plan](PROTOTYPE_V0_1_PLAN.md), [interface matrix](PROTOTYPE_INTERFACE_MATRIX.md) and [decision log](DECISION_LOG.md).
