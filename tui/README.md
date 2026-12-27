# pinguterm – PinguTerm settings TUI

**English** · [Bahasa Indonesia](README.id.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

`pinguterm` is a text-mode settings menu for PinguTerm. It uses curses and the built-in Python 3, with no extra dependencies. It was tested on an Orange Pi Zero 3 running Armbian, with both the 3.5" UNO LCD and the 5" HDMI LCD.
- Fits screens from 80×26 down to 40×13.
- Everything works with the keyboard alone.
- Menu labels are currently in Indonesian.

```
pinguterm            # main menu
pinguterm wifi       # open one menu directly: layar, wifi, bt, suara, keyboard, waktu, daya, sistem
pinguterm --boot     # apply settings at boot (run by pinguterm-boot.service)
pinguterm --sleepd   # auto screen-off daemon (run by pinguterm-sleep.service)
```

| Keys | Action |
|---|---|
| ↑↓ / j k | move |
| Enter / → | select |
| Esc / ← / q | back |
| 1–9 | jump |
| r | refresh |

## Install

From your computer:

```sh
./deploy.sh root@<device-ip>
```

This copies `pinguterm/` and `box/` over SSH and runs `box/install.sh` on the device. The default host in `deploy.sh` is the author's device, so pass your own.

## Menus

| Menu (Indonesian label) | Contents | Stored in |
|---|---|---|
| Display (*Tampilan*) | Font size (= text resolution 80×26 … 40×13), bold font, screen rotation, fast/standard LCD driver, yaft on/off, auto-tmux on/off, **auto screen-off** (never / 1–60 min), turn screen off now, restart LCD session | `SCREEN_SLEEP` in `/etc/pinguterm/pinguterm.conf`; symlink `/usr/local/bin/yaft` → variant; `/etc/default/console-setup`; `/root/pinguterm/uno-tft.dts` (+ `armbian-add-overlay`, needs reboot) |
| Network (*Jaringan*) | Wi-Fi on/off, scan and connect, saved networks (priority, band, password, WPA2/WPA3, delete), reset Wi-Fi driver, IP/DNS status, internet test, hostname | `/etc/pinguterm/wifi.json` → `/etc/wpa_supplicant/wpa_supplicant-wlan0.conf` (`wpa_supplicant@wlan0`) + `/etc/systemd/network/25-pinguterm-wlan0.network` |
| Bluetooth | Power, scan and pair (passkey shown, PIN asked), connect/disconnect, trust, battery, remove | BlueZ |
| Sound (*Suara*) | Output (ALSA card), volume slider, mute, test beep, alsamixer | `/etc/asound.conf`, `alsactl store` |
| Keyboard | Layout, Caps Lock → Ctrl, key repeat rate | `/etc/default/keyboard`, `pinguterm.conf` |
| Date & time (*Tanggal & Waktu*) | Time zone (searchable), NTP, manual clock | timedatectl |
| Power & CPU (*Daya & CPU*) | Governor, max frequency limit, temperature | `/etc/pinguterm/pinguterm.conf` (applied at boot) |
| System (*Sistem*) | Info, SSH on/off, root password, LCD autologin, kernel hold, apt upgrade, reboot, shutdown | |

## Files

- `pinguterm/` – Python source: `ui.py` widgets, `sh.py` helpers, one module per menu.
- `box/install.sh` – installs on the device:
  - app → `/usr/local/lib/pinguterm/app`
  - command → `/usr/local/bin/pinguterm`
  - `pinguterm-boot.service` and `pinguterm-sleep.service`
- `box/build-yaft-fonts.sh` – builds yaft for Terminus 12/14/16/18/20/24, normal and bold, into `/usr/local/lib/pinguterm/yaft/`.
  - The font is compiled into the yaft binary. The original binary is kept as `yaft-original`.
  - It also patches yaft's DA2/DA3 replies. Before the patch, a stray "6c" was typed when tmux started.
- `box/tmux/` – desktop-style tmux:
  - `tmux.conf` → `/root/.tmux.conf`. Prefix is Ctrl+Q. Clipboard goes through the tmux buffer and OSC 52.
  - `pinguterm-status` → `/usr/local/bin/`. Status-bar indicators that adapt to the screen width:
    - CPU %, temperature, volume;
    - Bluetooth and device battery;
    - Wi-Fi SSID and signal, LAN, or offline;
    - battery, if `/sys/class/power_supply` or `/run/pinguterm-battery` exists.
  - `tmux-menu.conf` – start menu (Ctrl+Q Space or click ≡), settings popup (Ctrl+Q g or click an indicator), htop (Ctrl+Q t), cheat sheet (Ctrl+Q ?, `CHEATSHEET.md`).
  - `keys.map` – loadkeys map that turns Shift/Alt+arrows on the console into xterm codes. Alt+Left/Right no longer switch VTs; use Ctrl+Alt+F1..F6 instead.
  - `autotmux.sh` – runs from `/root/.bashrc`. On the LCD (yaft) it starts `tmux new -A -s lcd`. Over SSH, use `tmux attach -t lcd`. To disable it, create `/etc/pinguterm-no-tmux`.
- `pinguterm/screensleep.py` + `box/pinguterm-sleep.service` – auto screen-off daemon:
  - Watches every `/dev/input/event*`. It rescans every 3 s, so newly connected Bluetooth keyboards are included.
  - After `SCREEN_SLEEP` idle minutes, it writes `4` to every `/sys/class/graphics/fb*/blank`. On HDMI this is DPMS off.
  - Any input turns the screen back on. The wake key is also typed.
  - "Turn screen off now": the TUI creates `/run/pinguterm-sleep-now`. The daemon waits 0.8 s so Enter can be released, then blanks.
  - Stopping the service turns the screen back on.

Automatic backups: the first time the TUI changes a system file, it copies it to `<file>.bak-pinguterm`. Other netplan files with a `wifis:` block are renamed to `*.off-pinguterm`.
