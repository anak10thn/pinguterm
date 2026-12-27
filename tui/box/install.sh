#!/bin/sh
# Pasang pinguterm di box (dijalankan sebagai root di Orange Pi). Dipanggil oleh deploy.sh.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
LIB=/usr/local/lib/pinguterm
mkdir -p "$LIB/app" /etc/pinguterm
rm -rf "$LIB/app/pinguterm"
cp -r "$HERE/../pinguterm" "$LIB/app/"
find "$LIB/app" -name __pycache__ -prune -exec rm -rf {} +
install -m 755 "$HERE/pinguterm" /usr/local/bin/pinguterm
install -m 755 "$HERE/build-yaft-fonts.sh" "$LIB/build-yaft-fonts.sh"
install -m 644 "$HERE/pinguterm-boot.service" /etc/systemd/system/pinguterm-boot.service
install -m 644 "$HERE/pinguterm-sleep.service" /etc/systemd/system/pinguterm-sleep.service
# --- tmux ala desktop ---
T="$HERE/tmux"
install -m 755 "$T/pinguterm-status" /usr/local/bin/pinguterm-status
install -m 644 "$T/tmux-menu.conf" /etc/pinguterm/tmux-menu.conf
install -m 644 "$T/CHEATSHEET.md" /etc/pinguterm/tmux-CHEATSHEET.md
install -m 644 "$T/keys.map" /etc/pinguterm/tmux-keys.map
install -m 644 "$T/autotmux.sh" /etc/pinguterm/autotmux.sh
if [ -f /root/.tmux.conf ] && ! grep -q "tmux.conf PinguTerm" /root/.tmux.conf && [ ! -f /root/.tmux.conf.bak-pinguterm ]; then
  cp /root/.tmux.conf /root/.tmux.conf.bak-pinguterm
fi
install -m 644 "$T/tmux.conf" /root/.tmux.conf
grep -q "pinguterm/autotmux.sh" /root/.bashrc 2>/dev/null || \
  printf '\n# PinguTerm: tmux otomatis di LCD\n[ -r /etc/pinguterm/autotmux.sh ] && . /etc/pinguterm/autotmux.sh\n' >> /root/.bashrc
loadkeys /etc/pinguterm/tmux-keys.map >/dev/null 2>&1 || true
tmux source-file /root/.tmux.conf >/dev/null 2>&1 || true

systemctl daemon-reload
systemctl enable pinguterm-boot.service >/dev/null 2>&1
systemctl enable pinguterm-sleep.service >/dev/null 2>&1
if [ "$(cat "$LIB/yaft/.stamp" 2>/dev/null)" != da2b ]; then
  echo "== build varian font yaft (sekali saja, +-1 menit) =="
  "$LIB/build-yaft-fonts.sh"
fi
python3 -m compileall -q "$LIB/app" >/dev/null
systemctl restart pinguterm-sleep.service
echo "pinguterm terpasang -> ketik: pinguterm"
