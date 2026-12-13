# SIM unlock, SMS and voice-call tests with ModemManager

**Scope:** command-line bring-up procedure for a modem/SIM physically connected to CM5IO. This document is not evidence that any modem, operator, SIM, voice path or audio route has been tested.

## Safety rules
- Use only a SIM you own or are authorized to test, and a test number/device you control.
- Never guess PIN or PUK. Stop if the SIM requests PUK and the correct PUK is unavailable; obtain it from the operator.
- PUK attempts are limited. A permanently blocked SIM may require operator replacement.
- Run PIN/PUK commands locally, not in shared logs, recordings, screenshots or chat. Command-line arguments may be visible briefly to privileged local processes and may be captured by shell history.
- Do not disable SIM PIN as a convenience default.
- Replace all example indexes and numbers with values discovered on the device. Do not assume modem index or SIM index is zero.

## 1. Discover modem and SIM
```sh
mmcli -L
mmcli -m MODEM_INDEX
mmcli -m MODEM_INDEX -K | grep -i sim
mmcli -i SIM_INDEX
```
Use the modem index from mmcli -L. Read the SIM object path/index from modem details and use that SIM index with -i. Check the reported unlock requirement before entering a code. If output is ambiguous, stop and inspect the complete local output; do not infer the required code from a generic locked label.

Check messaging support and voice calls separately:
```sh
mmcli -m MODEM_INDEX --messaging-status
mmcli -m MODEM_INDEX --voice-list-calls
```
A modem may support data but not voice calls. An empty call list is not proof that voice is supported.

## 2. Enter the SIM PIN
Only when the SIM explicitly requests PIN and the correct PIN is known:
```sh
sudo mmcli -i SIM_INDEX --pin=CORRECT_PIN
```
Then inspect the SIM and modem again:
```sh
mmcli -i SIM_INDEX
mmcli -m MODEM_INDEX
```
Unlocking the SIM does not guarantee network registration. Wait for registration and confirm the operator/status in modem details before testing network services.

## 3. Recover a PIN-locked SIM with PUK
Only when the SIM explicitly requests PUK and the correct PUK was obtained from the operator. Choose a new PIN:
```sh
sudo mmcli -i SIM_INDEX --puk=CORRECT_PUK --pin=NEW_PIN
```
Here --pin is the **new PIN** being set while --puk supplies the recovery code. Do not retry with guessed values. After the command, inspect mmcli -i SIM_INDEX again. If the result is not clearly successful, stop and contact the operator.

Changing an existing PIN is a different operation:
```sh
sudo mmcli -i SIM_INDEX --pin=OLD_PIN --change-pin=NEW_PIN
```
The CLI also exposes --disable-pin and --enable-pin; these are intentionally not part of normal bring-up. Keep SIM PIN protection enabled unless a separately reviewed lab security decision justifies a change.

## 4. Verify network registration before SMS/calls
```sh
mmcli -m MODEM_INDEX
mmcli -m MODEM_INDEX --messaging-status
mmcli -m MODEM_INDEX --voice-list-calls
```
Check modem registration state, signal, messaging support and voice capability. A data bearer/APN does not enable SMS, IMS or VoLTE. Voice service depends on the exact modem/firmware, supported radio technology, operator provisioning and local coverage.

## 5. Send and receive an SMS
Use a test number you control, in international format:
```sh
sudo mmcli -m MODEM_INDEX --messaging-create-sms="number='+967TEST_NUMBER',text='OpenSmartphone-YE SMS test'"
```
The command returns an SMS object path such as /org/freedesktop/ModemManager1/SMS/21. Use the actual index from that path:
```sh
sudo mmcli -s SMS_INDEX --send
mmcli -m MODEM_INDEX --messaging-list-sms
mmcli -s SMS_INDEX
```
A successful --send means ModemManager accepted the send operation; it does not by itself prove delivery. Confirm receipt on the other device. If supported, request a delivery report when creating the SMS using delivery-report-request='yes', and inspect the resulting report/status. Operator support varies.

For inbound SMS, send a test message from the other device, then:
```sh
mmcli -m MODEM_INDEX --messaging-list-sms
mmcli -s RECEIVED_SMS_INDEX
```
Test short ASCII and Arabic Unicode messages separately. Long UTF-8 messages may be split into multiple SMS segments by the modem/network; verify complete reassembly and receipt on the other device. Do not publish message bodies or subscriber identifiers in logs.

## 6. Outgoing voice call
Only proceed if the modem exposes voice-call support and the operator has provisioned voice service. Use a number/device you control:
```sh
sudo mmcli -m MODEM_INDEX --voice-create-call="number='+967TEST_NUMBER'"
```
Read the returned call object path and use its actual index:
```sh
mmcli -m MODEM_INDEX --voice-list-calls
sudo mmcli -o CALL_INDEX --start
mmcli -o CALL_INDEX
```
Verify that the other phone rings, answer it, check call state, then test two-way audio (microphone to far end and far end to speaker/earpiece). End the call:
```sh
sudo mmcli -o CALL_INDEX --hangup
```
The mmcli call state controls the modem call; it does not prove the CM5 audio codec, microphone, speaker, ALSA/PulseAudio/PipeWire routing or handset acoustic path works.

## 7. Incoming call
Call the test SIM from the other phone. In a second local terminal:
```sh
mmcli -m MODEM_INDEX --voice-list-calls
mmcli -o INCOMING_CALL_INDEX
sudo mmcli -o INCOMING_CALL_INDEX --accept
```
Check two-way audio and then end the call:
```sh
sudo mmcli -o INCOMING_CALL_INDEX --hangup
```
If the call never appears, record modem model/firmware, supported capabilities, registration state, operator, RAT and whether the operator has provisioned VoLTE/IMS or a compatible fallback. Do not infer that LTE data proves voice support.

## 8. Evidence record
Record each case as PASS, FAIL, BLOCKED or NOT TESTED:

| Test | Evidence required |
|---|---|
| SIM PIN | SIM unlock result; no PIN value in report |
| SIM PUK recovery | Operator-confirmed PUK used; new PIN set; SIM no longer requests PUK |
| SMS outgoing | Modem send result and receipt on controlled second device |
| SMS incoming | Message appears in ModemManager and on CM5 phone UI |
| Arabic SMS | Exact test length/encoding class and complete receipt |
| Call outgoing | Remote phone rings, call state transitions, call ends |
| Call incoming | Incoming call appears, answer works, call ends |
| Two-way audio | Both directions independently verified |
| Reboot persistence | SIM/network returns to expected state after reboot |

Redact phone numbers, IMEI, IMSI, ICCID, SMS contents and exact location before sharing evidence.

## Official references
- [ModemManager mmcli manual](https://www.freedesktop.org/software/ModemManager/man/latest/mmcli.1.html)
- [Debian ModemManager mmcli manual](https://manpages.debian.org/bookworm/modemmanager/mmcli.1.en.html)
