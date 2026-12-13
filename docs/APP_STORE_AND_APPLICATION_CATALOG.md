# Application Center and App Catalog

## Status

Design specification only. This document does not install applications, add APK binaries, or claim Android runtime support.

The current project direction is Linux-first on Raspberry Pi CM5. Linux packages and Android APKs are different application formats and runtimes. APK installation is therefore gated on a validated Android/AOSP-compatible platform or a separately validated Android runtime. Do not present APK installation as available on the current Linux image.

## Product decision

Add an **Application Center** to the phone UX with two distinct catalogs:

1. **Linux applications**: packages supported by the selected Linux distribution and its configured repositories.
2. **Android applications (future platform capability)**: APK installation only after Android package management, signing verification, runtime permissions, updates, and rollback behavior have been implemented and tested.

APKPure is an optional external discovery/download source, not the system package manager and not a trusted system repository. Link to its official website: https://apkpure.com/ . Do not mirror APKPure APKs, scrape its catalog, bundle its client, or silently install downloaded packages. Before enabling APKPure downloads on-device, verify the publisher, package identity, signing certificate continuity, file hash, supported Android version/ABI, and user consent. A successful download is not proof that an APK is safe.

## Store/source policy

| Source | Intended role | Default policy |
|---|---|---|
| Distribution repositories (APT) | Linux system and desktop applications | Preferred for Linux packages; signed repository metadata |
| Flathub (if Flatpak is adopted and supported) | Sandboxed Linux desktop apps | Optional; review permissions and runtime support |
| F-Droid | Free/open-source Android apps | Preferred Android catalog candidate; verify repository signatures and app metadata |
| Obtainium | Track releases from upstream project sources | Optional advanced Android source; verify upstream and release signatures |
| APKPure | Third-party Android app discovery/download | Optional external source; explicit warning and manual confirmation |
| Google Play | Proprietary Android app ecosystem | Not assumed available; requires separate compatibility and licensing assessment |

No source is implicitly trusted merely because it appears in the catalog. Never bypass Android's package signature checks or permit silent installation.

## Initial Linux application set

These are candidates, not an assertion that they are installed or available in every image. Check the exact OS release, ARM64 package availability, dependencies, and UI compatibility before adding packages.

| User need | Candidate | Notes |
|---|---|---|
| Phone shell / home screen | Phosh | Primary mobile-shell candidate |
| Calls UI | GNOME Calls | Requires a compatible telephony stack and modem backend |
| SMS UI | Chatty | Requires ModemManager support and a working SMS-capable modem |
| Contacts | GNOME Contacts | Validate integration with the chosen address-book service |
| Web browser | Firefox ESR | Check ARM64 package availability and memory use |
| File management | GNOME Files | Check GTK/desktop dependency footprint |
| Terminal / diagnostics | GNOME Console or a distribution terminal | Keep a recovery/admin path |
| Maps | GNOME Maps or a browser-based map | Offline navigation needs a separate data strategy |
| Camera | Distribution-supported camera application | Depends on camera sensor, CSI driver, and V4L2 pipeline |
| Media | VLC | Check ARM64 build and codec licensing implications |
| Documents | LibreOffice | Heavy for a small device; optional, not part of the base image |
| Passwords | KeePassXC (Linux) | Optional; protect database backups and unlock flow |

### Android application categories for a future Android-capable build

The future Android catalog should offer user-selected installation of apps in these categories, not preinstall every app:

- Communication: phone, SMS, contacts, email, secure messaging.
- Web: browser and password manager.
- Navigation: maps, navigation, offline maps.
- Productivity: calendar, notes, documents, PDF reader.
- Media: camera, gallery, audio/video player.
- Device utilities: files, backup, authenticator, accessibility.
- Security: system updates, permission manager, app integrity/status view.

Each catalog entry must record: display name, package ID, publisher, source URL, license, supported Android API range, supported ABI, version, signing-certificate fingerprint, permissions, update channel, and verification status. Unknown values must be shown as unknown rather than inferred.

## Required Application Center behavior

- Search, categories, app detail page, source label, version, publisher, permissions, and storage estimate.
- Separate Linux and Android tabs; hide/disable Android installation until Android support is proven.
- Explicit confirmation before opening an external store or installing a package.
- Verify repository metadata for Linux packages and APK signing identity for Android packages.
- Display permission changes on updates; do not silently grant permissions.
- No root installation path for ordinary apps.
- Record install/update/remove events locally without collecting app content or subscriber identifiers.
- Support uninstall and a documented recovery path.
- Do not bundle proprietary apps or APK binaries in the OS image without redistribution rights.
- Provide a minimal base image; apps remain optional installs to control storage, RAM, and update burden.

## Acceptance gates

### Gate A — Linux catalog
- Confirm the exact OS image and package manager.
- Confirm ARM64 package availability for every proposed package.
- Install on a test image, not the user's live system.
- Verify launcher visibility, startup, suspend/resume, and removal.
- Confirm telephony apps remain clearly marked unavailable until a real compatible modem is tested.

### Gate B — Android/APK support
- Select and validate an Android/AOSP-capable platform and boot chain.
- Prove Package Installer operation on the target device.
- Verify APK signatures, package identity, ABI, API level, and update-signature continuity.
- Test install, update, downgrade rejection, uninstall, permission prompts, and recovery.
- Only then enable APKPure and other external APK sources.

## Explicit non-claims

At this stage there is no implemented graphical app store, no APKPure client integration, no Android runtime, no APK installer, and no verified application installation on CM5 hardware. This document records the architecture and acceptance criteria only.
