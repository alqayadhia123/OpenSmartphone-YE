# Hardware selection gate

No BOM is frozen in v0.3.0. Before selecting a compute platform, obtain:
1. Manufacturer datasheet and carrier-board schematic.
2. Mainline or maintained vendor kernel and device-tree status.
3. Bootloader, secure-boot update path and recovery method.
4. Display, touch, camera CSI and audio support.
5. USB/PCIe availability for the exact modem SKU.
6. PMIC/BMS telemetry, charger limits and battery protection.
7. Thermal budget under sustained CPU/modem load.
8. Antenna placement, RF keep-outs and regulatory path.
9. Supply availability and lifecycle.
10. KiCad schematic/PCB source and exact license for any reused carrier-board or power design.

A generic ARM SBC is a bench bring-up candidate, not automatically a phone-ready board. A development board with a LiPo charger is not automatically a safe phone battery design.
