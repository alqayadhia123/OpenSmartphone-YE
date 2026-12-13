# Open Source Hub — source downloads

## Purpose

Open Source Hub is the project-source download area for OpenSmartphone-YE. It is separate from the end-user application store and from the operating-system package manager.

The first implementation is a host-side Python CLI and curated JSON catalog. It clones upstream Git repositories into `downloads/resources/<resource-id>`. It does not install packages, compile source, run downloaded code, copy APKs, or change the OS.

## Current commands

Requires Python 3.10+ and Git:

```sh
PYTHONPATH=src python -m opensmartphone.cli resource-list
PYTHONPATH=src python -m opensmartphone.cli resource-download libqmi
```

Available resource IDs are read from `data/resources/catalog.json`. The initial catalog covers Raspberry Pi Linux, NetworkManager, ModemManager, libqmi, libmbim, libcamera, Phosh and pmbootstrap, plus KiCad source. Large source trees are labeled with size warnings.

Downloaded repositories include `OPENSOURCE_HUB_PROVENANCE.json` with the upstream URL, resolved commit SHA, download method and license-review warning. Existing destinations are never overwritten. Git is invoked without a shell, downloads are shallow, and submodules are not fetched.

## Phone UI integration target

The future Application Center should expose an **Open Source Hub** tab with:
- categories: OS/kernel, mobile shell, networking, cellular, camera, hardware design, developer tools;
- project description, upstream maintainer, official repository page and source-download action;
- source-size warning, supported platform tags and license-review status;
- download progress, cancel/retry, available storage and destination;
- provenance record with exact commit SHA;
- no build/install/run action until the user explicitly chooses a reviewed build workflow.

## Security and licensing gates

- The catalog allowlists HTTPS GitHub/GitLab hosts and validates resource IDs.
- A successful clone proves only that Git downloaded a repository; it is not a security audit or license approval.
- Review the exact upstream license, notices, dependencies, signatures/releases and compatibility before reuse.
- Do not run build scripts or binaries automatically.
- Do not install system libraries with root privileges through this downloader. Use the selected distribution's signed package manager for supported packages.
- Do not use APKPure as a source for native Linux libraries.
- A source repository is not guaranteed to build on ARM64 or the CM5.
- The initial catalog is curated metadata; no source repository has been downloaded to the user's phone or CM5 by this commit.

## Verification

Run the project test suite:

```sh
sh scripts/run_tests.sh
```

The tests mock Git operations and do not perform network downloads.
