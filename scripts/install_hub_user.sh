#!/usr/bin/env sh
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
VENV="$HOME/.local/share/opensmartphone-hub/venv"
UNIT_DIR="$HOME/.config/systemd/user"
APP_DIR="$HOME/.local/share/applications"

if ! command -v python3 >/dev/null 2>&1; then
  echo "ERROR: python3 is required." >&2
  exit 1
fi
if ! command -v systemctl >/dev/null 2>&1; then
  echo "ERROR: systemd user services are unavailable. Run the module manually as documented." >&2
  exit 1
fi

mkdir -p "$(dirname "$VENV")" "$UNIT_DIR" "$APP_DIR"
python3 -m venv "$VENV"
"$VENV/bin/python" -m pip install --no-deps "$ROOT"

install -m 0644 "$ROOT/packaging/systemd/user/opensmartphone-hub.service" "$UNIT_DIR/opensmartphone-hub.service"
install -m 0644 "$ROOT/packaging/desktop/opensmartphone-hub.desktop" "$APP_DIR/opensmartphone-hub.desktop"

systemctl --user daemon-reload
systemctl --user enable --now opensmartphone-hub.service

if command -v update-desktop-database >/dev/null 2>&1; then
  update-desktop-database "$APP_DIR" >/dev/null 2>&1 || true
fi

echo "Open Source Hub installed for the current user."
echo "Open the Open Source Hub icon from the phone application launcher."
echo "Service status: systemctl --user status opensmartphone-hub.service"
echo "Stop service:   systemctl --user stop opensmartphone-hub.service"
echo "Downloads:      $HOME/downloads/resources"
