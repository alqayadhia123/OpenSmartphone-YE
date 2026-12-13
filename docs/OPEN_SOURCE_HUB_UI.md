# Open Source Hub — graphical phone interface

## Delivery scope

The first graphical integration is a responsive Arabic RTL web interface served by a local Python service. It reuses the existing curated catalog and source-download rules. The UI assets are included in the Python package. This is a practical Linux bring-up interface, not yet a native Phosh/GTK application and not a claim of verified CM5 deployment.

## Run on the development device

From the repository root:

```sh
PYTHONPATH=src python -m opensmartphone.hub_server --host 127.0.0.1 --port 8765
```

Then open http://127.0.0.1:8765/ on the same device. Stop the service with Ctrl+C.

## Add a launcher icon (Linux phone image)

On a systemd-based Linux phone image, run this one-time, unprivileged installer from the repository root:

```sh
sh scripts/install_hub_user.sh
```

It creates a dedicated Python virtual environment under the current user, installs the project there, copies a hardened user-level systemd unit and a desktop launcher into the user profile, then enables the service. No sudo/root operation is used. The Open Source Hub icon opens the local web UI in the device browser; the service starts at user login. Use the user service manager to stop or inspect it:

```sh
systemctl --user status opensmartphone-hub.service
systemctl --user stop opensmartphone-hub.service
```

The installer requires Python venv support, pip/build access for the local project, and systemd user services. On images without systemd, use the manual module command above or package a native service for that init system.

After installing the Python package, the CLI entry point is also available:

```sh
osye hub-ui --host 127.0.0.1 --port 8765
```

Requires Python 3.10+ and Git. Source downloads require network access and free storage.

## User-facing functions

- Search projects by name, category, purpose and supported platform tags.
- Filter by catalog category.
- Inspect project purpose, official upstream page, size warning and license-review status.
- Start a source download, see Git progress and cancel an active job.
- Review completed downloads, source commit, provenance metadata and disk usage.
- Delete only a managed download with a matching provenance manifest.

The interface manages Open Source Hub downloads only. It is not an unrestricted file manager and does not expose arbitrary paths.

## Local API

| Method | Path | Function |
|---|---|---|
| GET | /api/resources?q=&category= | Search catalog |
| POST | /api/downloads | Start a source download |
| GET | /api/jobs/{job_id} | Read progress/state |
| POST | /api/jobs/{job_id}/cancel | Cancel a job |
| GET | /api/downloads | List managed downloads and storage |
| DELETE | /api/downloads/{resource_id} | Delete one managed download |

## Security boundaries

- The server refuses non-loopback bind addresses and validates Host and Origin.
- No CORS is enabled. UI requests remain same-origin.
- Request bodies are capped; no arbitrary filesystem path is accepted from the browser.
- Download paths derive only from validated catalog IDs and remain under the configured download root.
- Symlink download paths are rejected.
- Git is invoked with an argument vector, never through a shell.
- A downloaded repository is never built, installed, imported or executed by this service.
- Deletion is limited to catalog-managed folders with a matching provenance manifest.
- Downloads do not grant license clearance, compatibility, or security assurance.
- Job state is in memory; active downloads are not resumable after service restart. Failed/cancelled partial folders are cleaned so a fresh clone can be attempted.

## Production hardening still required

Before shipping as a phone system component:
1. Package the service as a least-privilege systemd user service or native application service.
2. Integrate a native Phosh/GTK4/libadwaita frontend or a reviewed trusted WebView shell.
3. Add persistent job metadata, resumable downloads, storage quotas, and lifecycle cleanup.
4. Add upstream license metadata snapshots and optional checksum/signature verification for release artifacts.
5. Test on the actual CM5 image, touch display, ARM64 storage, and poor/offline network conditions.
6. Conduct security review and API fuzzing before any network-interface exposure.

## Verification

```sh
sh scripts/run_tests.sh
PYTHONPATH=src python -m opensmartphone.hub_server --help
```

Unit tests use temporary directories and mocks. They do not perform real network downloads or establish device compatibility.
