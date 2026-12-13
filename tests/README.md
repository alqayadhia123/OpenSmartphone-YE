# Validation plan

Record test ID, date, operator, board revision, modem SKU/firmware, OS/kernel, SIM/operator, environment, procedure, expected/actual result, logs and PASS/FAIL/BLOCKED.

Initial physical suites:
- SW-BOOT: boot, reboot, shutdown, suspend/resume.
- SW-DISPLAY: resolution, brightness, touch accuracy, rotation.
- NET-WIFI: association, throughput, reconnect.
- NET-LTE: registration, APN, packet data, reconnect.
- TEL-VOICE/SMS: only with authorized test SIM/network and verified carrier support.
- GNSS/AUDIO: fix, microphone, earpiece, speaker and routing.
- PWR: idle/load current, charging limits, thermal rise and low-battery shutdown.
- SEC: boot chain, storage encryption and update verification.

Do not run battery abuse, RF compliance or cellular transmission tests without proper equipment, safe procedures and legal authorization.
