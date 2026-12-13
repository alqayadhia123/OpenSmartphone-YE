# Software stack proposal

| Layer | Candidate | Role | Adoption gate |
|---|---|---|---|
| Base OS | postmarketOS / Alpine or Debian ARM64 | Linux userspace | Exact board port, bootloader and kernel support |
| Mobile shell | Phosh + Phoc | Wayland phone shell | Supported GPU, display and touch |
| Network | NetworkManager | Wi-Fi and network policy | Driver and distro integration |
| Cellular | ModemManager + libqmi/libmbim | Modem control | Exact modem protocol and firmware |
| Applications | GTK/libadwaita or Qt/QML | Native mobile apps | UI decision and hardware acceleration |
| Embedded UI | LVGL | Optional MCU display | Only if a separate controller is added |
| PCB | KiCad | Schematic and PCB | Datasheets, ERC/DRC and manufacturer rules |
| Enclosure | FreeCAD | Mechanical design | Thermal, antenna and mechanical constraints |

## Exclusions
- No AOSP image until board-specific BSP, kernel, device tree, HALs and boot chain exist.
- No Google Mobile Services or Play Store bundling without applicable agreements and certification.
- The Python modem simulator is test tooling only; it does not implement AT/QMI/MBIM and never transmits.
- The optional ModemManager probe is read-only (`mmcli -L`) and does not initiate a connection.
- KiCad learning materials and generic BOM data are not a production phone PCB or an approved component list.
