#!/usr/bin/env bash
set -euo pipefail

APP_DIR=/opt/inkypic
DATA_DIR=/var/lib/inkypic
REPO_URL="https://github.com/KieranSunshine/inkypic.git"

[ "$EUID" -eq 0 ] || { echo "Run with sudo"; exit 1; }

apt-get update
apt-get install -y git python3-venv python3-dev

raspi-config nonint do_spi 0
raspi-config nonint do_i2c 0

CONFIG=/boot/firmware/config.txt
if ! grep -q '^dtoverlay=spi0-0cs' "$CONFIG"; then
  echo 'dtoverlay=spi0-0cs' >> "$CONFIG"
fi

id inkypic &>/dev/null || useradd --system --home "$DATA_DIR" --shell /usr/sbin/nologin inkypic
usermod -aG spi,i2c,gpio inkypic

if [ -d "$APP_DIR/.git" ]; then
  git -C "$APP_DIR" pull --ff-only
else
  git clone "$REPO_URL" "$APP_DIR"
fi

python3 -m venv --system-site-packages "$APP_DIR/.venv"
"$APP_DIR/.venv/bin/pip" install --upgrade pip
"$APP_DIR/.venv/bin/pip" install -r "$APP_DIR/requirements-pi.txt"

mkdir -p "$DATA_DIR/photos"
chown -R inkypic:inkypic "$DATA_DIR"

cp "$APP_DIR"/services/*.service /etc/systemd/system
systemctl daemon-reload
systemctl enable --now inkypic-display.service

echo "Done."