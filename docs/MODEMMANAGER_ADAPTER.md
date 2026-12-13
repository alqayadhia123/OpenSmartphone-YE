# ModemManager read-only adapter

## Purpose

The Python application layer has a replaceable ModemManager adapter for host-side discovery and one-modem status snapshots. It uses the installed ModemManager CLI and Python standard library only. No third-party Python package is required.

## Commands

    PYTHONPATH=src python -m opensmartphone.cli modem-probe
    PYTHONPATH=src python -m opensmartphone.cli modem-inspect 0

Use the numeric modem index returned by modem-probe. The inspect command runs only mmcli -m INDEX -J. It does not unlock a SIM, enable radios, register, connect, send SMS, initiate/answer calls, or change settings.

## Output and evidence

The adapter exposes state, registration, operator label, access technologies and signal-quality percentage. It does not return raw modem JSON or common subscriber/device identifiers. A single live snapshot is labeled BENCH_PARTIAL; it is not evidence of successful packet data, SMS, voice, VoLTE, RF performance or carrier approval.

Missing mmcli, absent modem, timeout and malformed JSON are reported as blocked/error, never PASS. Optional fields absent from a ModemManager version remain null and are not guessed.

## Architecture

Application logic should depend on normalized modem status, not directly on mmcli output. A future QMI/MBIM backend or simulator can implement the same contract after the exact modem protocol and hardware are validated. Do not install libqmi/libmbim tooling until the exact modem and transport are identified.

## Validation

Unit tests mock the mmcli process and verify read-only commands, numeric index validation, malformed-response handling and identifier filtering. These are software tests, not CM5 hardware validation.
