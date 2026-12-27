# pinguterm – TUI pengaturan PinguTerm

[English](README.md) · **Bahasa Indonesia** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

Menu pengaturan berbasis teks (curses, Python 3 bawaan, tanpa dependensi) untuk PinguTerm (Orange Pi Zero 3 + Armbian; diuji dengan LCD 3.5" UNO dan LCD 5" HDMI).
Muat di layar 80×26 sampai 40×13, semuanya bisa pakai keyboard saja.

```
pinguterm            # menu utama
pinguterm wifi       # langsung ke satu menu: layar, wifi, bt, suara, keyboard, waktu, daya, sistem
pinguterm --boot     # terapkan setelan saat boot (dipanggil pinguterm-boot.service)
pinguterm --sleepd   # daemon layar mati otomatis (dipanggil pinguterm-sleep.service)
```
Tombol: ↑↓ / j k gerak · Enter / → pilih · Esc / ← / q kembali · 1–9 lompat · r segarkan.

## Pasang
Dari komputer: `./deploy.sh root@<ip-perangkat>` → salin `pinguterm/` + `box/` lewat SSH lalu jalankan `box/install.sh` di perangkat.

## Isi menu
| Menu | Isi | Disimpan di |
|---|---|---|
| Tampilan | ukuran huruf (= resolusi teks 80×26 … 40×13), huruf tebal, rotasi layar, driver LCD cepat/standar, yaft on/off, tmux otomatis on/off, **layar mati otomatis** (tidak pernah / 1–60 menit) + matikan layar sekarang, restart sesi LCD | `SCREEN_SLEEP` di `/etc/pinguterm/pinguterm.conf`, symlink `/usr/local/bin/yaft` → varian, `/etc/default/console-setup`, `/root/pinguterm/uno-tft.dts` (+ `armbian-add-overlay`, perlu reboot) |
| Jaringan | WiFi nyala/mati, pindai & sambung, jaringan tersimpan (prioritas, band, password, WPA2/WPA3, hapus), reset driver WiFi, status IP/DNS/tes internet, hostname | `/etc/pinguterm/wifi.json` → `/etc/wpa_supplicant/wpa_supplicant-wlan0.conf` (`wpa_supplicant@wlan0`) + `/etc/systemd/network/25-pinguterm-wlan0.network` |
| Bluetooth | power, pindai + pairing (passkey ditampilkan, PIN ditanya), sambung/putus, trust, baterai, hapus | BlueZ |
| Suara | output (kartu ALSA), volume (slider), mute, tes bip, alsamixer | `/etc/asound.conf`, `alsactl store` |
| Keyboard | layout, Caps Lock → Ctrl, kecepatan ulang tombol | `/etc/default/keyboard`, `pinguterm.conf` |
| Tanggal & Waktu | zona waktu (bisa dicari), NTP, atur jam manual | timedatectl |
| Daya & CPU | governor, batas frekuensi maks, suhu | `/etc/pinguterm/pinguterm.conf` (diterapkan saat boot) |
| Sistem | info, SSH on/off, password root, login otomatis LCD, kunci kernel, apt upgrade, reboot, matikan | |

## File
- `pinguterm/` – source Python (`ui.py` widget, `sh.py` helper, satu modul per menu).
- `box/install.sh` – pasang di box: app ke `/usr/local/lib/pinguterm/app`, perintah `/usr/local/bin/pinguterm`, `pinguterm-boot.service` + `pinguterm-sleep.service`.
- `box/build-yaft-fonts.sh` – build yaft untuk Terminus 12/14/16/18/20/24 normal & tebal (font dikompilasi ke biner yaft) → `/usr/local/lib/pinguterm/yaft/`. Biner yaft asli disimpan sebagai `yaft-original`.
- `box/tmux/` – tmux ala desktop (diadaptasi dari config tmux pribadi di Termux):
  - `tmux.conf` → `/root/.tmux.conf` (prefix Ctrl+Q, binding sama; clipboard Termux diganti buffer tmux + OSC 52).
  - `pinguterm-status` → `/usr/local/bin/`: indikator status bar (cpu %, suhu, volume, Bluetooth + baterai perangkat, WiFi SSID + sinyal / lan / offline, baterai kalau ada `/sys/class/power_supply` atau file `/run/pinguterm-battery`), menyesuaikan lebar layar.
  - `tmux-menu.conf` – start menu (Ctrl+Q Spasi / klik ≡), popup pengaturan (Ctrl+Q g / klik indikator), htop (Ctrl+Q t), cheat sheet (Ctrl+Q ?, `CHEATSHEET.md`).
  - `keys.map` – loadkeys: Shift/Alt+panah di console → kode xterm (Alt+Kiri/Kanan tidak lagi ganti VT; pakai Ctrl+Alt+F1..F6).
  - `autotmux.sh` – dari `/root/.bashrc`: di LCD (yaft) langsung `tmux new -A -s lcd`. Dari SSH: `tmux attach -t lcd`. Matikan: `/etc/pinguterm-no-tmux`.
- yaft dipatch saat build (`build-yaft-fonts.sh`): jawaban DA2/DA3 diperbaiki, sebelumnya "6c" bocor jadi ketikan saat tmux start.
- `deploy.sh` – dari Mac: `./deploy.sh [root@ip]` (default = IP Zero 3 milik pembuat, ganti dengan IP perangkatmu).
- `pinguterm/screensleep.py` + `box/pinguterm-sleep.service` (2026-12-26) – daemon `pinguterm --sleepd`: pantau semua `/dev/input/event*` (dipindai ulang tiap 3 dtk, jadi keyboard BT yang baru tersambung ikut), diam `SCREEN_SLEEP` menit → tulis `4` ke semua `/sys/class/graphics/fb*/blank` (HDMI = DPMS off, sinyal mati). Input apa saja → nyala lagi (tombol pembangun ikut terketik). "Matikan layar sekarang" = TUI membuat `/run/pinguterm-sleep-now`, daemon menunggu 0.8 dtk (lepas Enter) lalu blank. Service berhenti → layar dinyalakan. Dites 2026-12-26 lewat event palsu (REL_X ke `event0`): matikan sekarang / bangun / auto 1 menit OK (DPMS Off ↔ On).

Backup otomatis: file sistem yang diubah pertama kali disalin ke `<file>.bak-pinguterm`; file netplan lain yang punya blok `wifis:` diganti nama jadi `*.off-pinguterm`.
