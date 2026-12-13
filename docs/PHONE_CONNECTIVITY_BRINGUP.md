# CM5 connectivity and phone-function bring-up

**Status:** bring-up procedure only. Wi-Fi, Bluetooth, cellular data, voice, SMS, contacts and phone applications have not been validated on physical hardware.

## 0. Preconditions and isolation

- Confirm the CM5 SKU actually includes Wi-Fi/Bluetooth, or connect a known-compatible external adapter. CM5 variants without wireless do not gain radios through software.
- Record Raspberry Pi OS release, kernel, CM5/CM5IO revisions, adapter/modem model, firmware, antenna arrangement and PSU.
- Keep the official, known-good power source connected. Do not run simultaneous radio stress until each radio passes independently.
- Use local console for isolation tests. Do not disable the interface carrying your SSH session.
- Run the read-only inventory:
  ```sh
  bash scripts/phone_connectivity_diagnostics.sh
  ```
  It saves a report and SHA-256 manifest. It does not turn radios on or transmit. Review for SSIDs, MAC/IP addresses and identifiers before sharing.

## 1. Wi-Fi

Check `rfkill list`, `nmcli radio all`, `nmcli device status` and available devices. If Wi-Fi is soft-blocked, unblock it; if the hardware switch/firmware blocks it, investigate the actual module/adapter.

On a local console, enable Wi-Fi:
```sh
sudo rfkill unblock wifi
nmcli radio wifi on
nmcli device wifi list
nmcli --ask device wifi connect "YOUR_SSID"
nmcli -f GENERAL.STATE,GENERAL.CONNECTION,IP4.ADDRESS device show
```

Set the regulatory domain to the country where the device is physically being tested using the OS-supported configuration method. Do not copy a country code from a different test location. Test HTTPS reachability and reconnect after reboot. To prove Wi-Fi specifically, disconnect Ethernet and disable mobile data only when not relying on those links for remote access. Record interface, SSID (redact before sharing), signal, route, DNS and HTTPS result.

## 2. Bluetooth

```sh
sudo systemctl enable --now bluetooth
bluetoothctl
```

Inside bluetoothctl:
```text
list
show
power on
agent on
default-agent
scan on
```
Pair only a device you own/control:
```text
pair AA:BB:CC:DD:EE:FF
trust AA:BB:CC:DD:EE:FF
connect AA:BB:CC:DD:EE:FF
info AA:BB:CC:DD:EE:FF
scan off
quit
```

Replace the example address with the discovered device address. Acceptance requires the intended function to work (keyboard input or bidirectional headset audio); `Connected: yes` alone is not sufficient. Test headset microphone separately from media playback. Do not pair an unknown device.

## 3. Cellular modem discovery and data

Raspberry Pi OS uses ModemManager (when installed and enabled) to expose supported cellular modem control through `mmcli`; NetworkManager can manage the data connection. Confirm both services and the modem driver are present before configuring a profile.

First identify exact modem model, firmware, USB IDs, antenna requirements, SIM form factor and operator compatibility. Do not buy or select a modem based on LTE band tables alone. Yemen operator technology, bands, SIM provisioning, APN, VoLTE/IMS and voice fallback must be confirmed with each operator and tested using that operator's SIM at the target location.

Discovery only:
```sh
mmcli -L
mmcli -m 0
nmcli device status
```
Use the modem index actually returned by `mmcli -L`. Do not share raw output without redacting IMEI, IMSI, ICCID, phone number, APN credentials and location.

Only after the operator supplies the correct APN and credentials, create a NetworkManager profile. Example (replace placeholders; do not literally type angle brackets):
```sh
sudo nmcli connection add type gsm ifname "*" con-name "Mobile-4G" apn "OPERATOR_APN"
sudo nmcli connection up "Mobile-4G"
nmcli connection show --active
ip route get 1.1.1.1
```
If authentication is required, use NetworkManager's supported secret prompt/secret flags rather than putting passwords in shell history. Interface names vary by modem/driver; do not assume `cdc-wdm0` is the data interface. Verify the selected route and test HTTPS with Wi-Fi and Ethernet disconnected at a local console. Record LTE access technology, registration, signal metrics, DNS, HTTPS, reconnect after reboot and 60-minute stability. Data success is not voice/SMS success.

## 4. Calls, SMS, contacts and phone UI

A data-only modem is not a phone. Before installing applications, establish that the chosen Linux image has a supported phone stack and that the modem exposes supported voice/SMS interfaces.

For a Debian image specifically built/tested for Phosh, candidate packages include `phosh`, `gnome-calls`, `chatty`, and `gnome-contacts`; package availability and version vary by Debian release and repository. Inspect before installing:
```sh
cat /etc/os-release
apt-cache policy phosh gnome-calls chatty gnome-contacts
```
Do not install these packages blindly on Raspberry Pi OS Desktop; they do not create missing modem voice, audio routing, telephony integration or hardware support. Use an image/desktop combination documented for the exact board and release.

Acceptance tests:
- Voice: outgoing and incoming calls, ring, answer/reject, two-way earpiece/speaker/microphone, mute, call end and screen-lock behavior.
- SMS: send/receive plain text and Arabic Unicode, verify multipart behavior, timestamps and notifications.
- Contacts: create a synthetic test contact (not a real person's data), dial from contact, inbound caller-name resolution, persistence after reboot and backup/export.
- Settings: Wi-Fi, Bluetooth, mobile-data and airplane-mode controls; confirm radio state and recovery after airplane mode.
- Apps: browser HTTPS, keyboard with Arabic/English layout, notifications, audio playback/recording, camera/GPS only if corresponding hardware exists.

If LTE data works but calls fail, mark telephony BLOCKED/FAIL. Verify modem voice support, carrier IMS/VoLTE provisioning and operator certification, or a supported fallback RAT. An APN setting cannot enable VoLTE by itself.

## 5. Combined-load and acceptance

After each subsystem passes independently, test Wi-Fi only, Bluetooth only, cellular data only, then display + Wi-Fi + Bluetooth + cellular together. Capture power/thermal status before and after; monitor kernel logs for USB resets, modem disconnects, undervoltage and thermal throttling. Repeat a controlled incoming/outgoing call only if voice service has already passed independently.

Report each item as PASS / FAIL / BLOCKED / NOT TESTED. Include exact device models and software versions, test location at coarse granularity, operator, timestamps, route/interface and evidence. Redact subscriber and device identifiers. Do not mark the phone ready for assembly until voice/SMS, thermal, power and battery safety gates are independently closed.
