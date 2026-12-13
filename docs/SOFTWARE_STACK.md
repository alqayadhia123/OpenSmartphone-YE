# Software stack and adoption plan

| Layer | Development baseline | Candidate technology / library | Adoption gate |
|---|---|---|---|
| Compute | Raspberry Pi CM5 + official CM5IO for bench only | ARM64 Linux | Boot and power evidence; not final phone motherboard |
| OS | Linux-first | Debian ARM64 or postmarketOS | Exact CM5 kernel/BSP/device-tree support |
| Mobile shell | Deferred | Phosh + Phoc | Display, touch, GPU and suspend/resume validated |
| Network management | Candidate baseline | NetworkManager | Wi-Fi/Bluetooth chipset and drivers confirmed |
| Cellular control | ModemManager | mmcli / D-Bus; libqmi or libmbim only when transport is identified | Exact modem SKU, firmware and protocol |
| UI toolkit | Candidate | GTK4 + libadwaita | Mobile shell and hardware acceleration |
| System tooling | Python 3.10+ | Standard library, unittest, JSON, CSV, SQLite | Host tests; add dependencies only with a demonstrated need |
| Cellular KPI analysis | Offline benchmark | Altair/NEMO sample; bias, MAE, RMSE, Pearson r | External dataset is method validation only; local field data required |
| Hardware design | KiCad | ERC/DRC, Gerber, Excellon | Native schematic/PCB and manufacturer rules |
| Mechanical | FreeCAD | STEP assemblies and enclosure checks | Exact board/module geometry and thermal/RF constraints |

## Layered software contract

1. UI must not invoke mmcli directly.
2. Application services consume normalized modem/network status.
3. Hardware adapters isolate ModemManager, NetworkManager and later QMI/MBIM specifics.
4. Simulator implements the same normalized contract for deterministic host tests.
5. Live adapter outputs are evidence snapshots; registration alone does not prove packet data, voice or SMS.

## Deliberate deferrals

- AOSP / Android: wait for a stable board BSP, kernel, device tree, HAL and boot chain.
- Final modem: wait for Yemen operator bands, SIM, APN, IMS/VoLTE and certification evidence.
- Battery and custom PMIC: wait for load budget, cell selection, protection and reviewed charger architecture.
- Custom PCB: wait for validated interface contracts, exact footprints and power transient measurements.
