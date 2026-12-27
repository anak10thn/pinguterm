"""pinguterm - pengaturan PinguTerm (Orange Pi Zero 3 + LCD 3.5") dalam mode TUI.

Pakai:
  pinguterm              menu utama
  pinguterm wifi         langsung ke menu Jaringan   (juga: layar, bt, suara, keyboard, waktu, daya, sistem)
  pinguterm --boot       terapkan setelan saat boot (dipanggil pinguterm-boot.service)
  pinguterm --sleepd     daemon layar mati otomatis (dipanggil pinguterm-sleep.service)
"""
import curses
import os
import sys

__version__ = "0.1"

from . import audio, bluetooth, display, network, screensleep, sh, system  # noqa: E402
from .ui import UI, Item  # noqa: E402

PAGES = [
    ("layar", "Tampilan", "Ukuran huruf, rotasi, layar mati otomatis", display.page),
    ("wifi", "Jaringan & WiFi", "Sambung WiFi, IP, hostname", network.page),
    ("bt", "Bluetooth", "Pairing keyboard, mouse, headset", bluetooth.page),
    ("suara", "Suara", "Output, volume, mute", audio.page),
    ("keyboard", "Keyboard", "Layout, Caps->Ctrl, ulang tombol", system.page_keyboard),
    ("waktu", "Tanggal & Waktu", "Zona waktu, NTP", system.page_time),
    ("daya", "Daya & CPU", "Profil hemat baterai, suhu", system.page_power),
    ("sistem", "Sistem", "Info, SSH, password, update, reboot", system.page_system),
]
ALIASES = {"network": "wifi", "net": "wifi", "jaringan": "wifi", "display": "layar", "tampilan": "layar",
           "bluetooth": "bt", "audio": "suara", "sound": "suara", "kb": "keyboard", "time": "waktu",
           "power": "daya", "cpu": "daya", "system": "sistem"}


def main_menu(ui):
    while True:
        items = [Item(f"{label}", key, "", desc) for key, label, desc, _ in PAGES]
        items.append(Item("Keluar", "quit", "", "Keluar dari pinguterm (atau tekan Esc / q)"))
        v = ui.menu("Pengaturan", items, hint="Enter pilih  1-8 lompat  Esc keluar")
        if v in (None, "quit"):
            return
        run_page(ui, v)


def run_page(ui, key):
    fn = next(p[3] for p in PAGES if p[0] == key)
    try:
        fn(ui)
    except Exception as e:  # jangan sampai TUI mati gara-gara satu perintah gagal
        import traceback
        ui.textview("Error", f"Terjadi error di menu {key}:\n\n{e}\n\n" + traceback.format_exc())


def tui(scr, start=None):
    ui = UI(scr)
    if start:
        run_page(ui, start)
    else:
        main_menu(ui)


def main():
    args = sys.argv[1:]
    if args and args[0] in ("-h", "--help", "help"):
        print(__doc__)
        return
    if args and args[0] in ("-V", "--version"):
        print("pinguterm", __version__)
        return
    if os.geteuid() != 0:
        if sh.have("sudo"):
            os.execvp("sudo", ["sudo", "-E", sys.executable, "-m", "pinguterm", *args])
        sys.exit("pinguterm perlu root (jalankan sebagai root / pakai sudo).")
    if args and args[0] == "--boot":
        system.boot_apply()
        return
    if args and args[0] == "--sleepd":
        screensleep.daemon()
        return
    start = None
    if args:
        start = ALIASES.get(args[0], args[0])
        if start not in [p[0] for p in PAGES]:
            sys.exit(f"Menu tidak dikenal: {args[0]}\nPilihan: " + ", ".join(p[0] for p in PAGES))
    os.environ.setdefault("ESCDELAY", "25")
    try:
        curses.wrapper(tui, start)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
