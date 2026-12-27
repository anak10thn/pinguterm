"""Layar mati otomatis (sleep) setelah tidak ada input keyboard/mouse.

Daemon `pinguterm --sleepd` (pinguterm-sleep.service) memantau semua /dev/input/event*
(keyboard Bluetooth yang baru tersambung ikut terpantau). Kalau diam selama SCREEN_SLEEP menit
(/etc/pinguterm/pinguterm.conf, 0 = tidak pernah), semua framebuffer di-blank
(HDMI: sinyal dimatikan / DPMS off). Tombol apa saja menyalakan lagi.
"""
import glob
import os
import select
import signal
import time

from . import sh

CONF_KEY = "SCREEN_SLEEP"
NOW_FILE = "/run/pinguterm-sleep-now"     # dibuat TUI: "matikan layar sekarang"
CHOICES = [0, 1, 2, 5, 10, 15, 30, 60]    # menit


def minutes():
    try:
        return max(0, int(sh.conf_get(CONF_KEY, "0")))
    except ValueError:
        return 0


def label(m):
    return "tidak pernah" if m == 0 else f"{m} menit"


def set_blank(on):
    """on=True: matikan semua layar. Error diabaikan (fbtft tanpa backlight menolak blank)."""
    for p in glob.glob("/sys/class/graphics/fb[0-9]*/blank"):
        try:
            with open(p, "w") as f:
                f.write("4" if on else "0")
        except OSError:
            pass


def sleep_now():
    open(NOW_FILE, "w").close()


def service_active():
    return sh.ok("systemctl is-active --quiet pinguterm-sleep.service")


def daemon():
    fds = {}
    blanked = False
    last = time.monotonic()
    next_scan = 0.0

    def stop(*_):
        set_blank(False)
        raise SystemExit(0)

    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)

    def drain(sec):
        end = time.monotonic() + sec
        while (left := end - time.monotonic()) > 0:
            r, _, _ = select.select(list(fds.values()), [], [], left)
            for fd in r:
                try:
                    os.read(fd, 4096)
                except OSError:
                    pass

    while True:
        now = time.monotonic()
        if now >= next_scan:                       # perangkat input baru (BT keyboard reconnect)
            for p in glob.glob("/dev/input/event*"):
                if p not in fds:
                    try:
                        fds[p] = os.open(p, os.O_RDONLY | os.O_NONBLOCK)
                    except OSError:
                        pass
            next_scan = now + 3
        timeout = minutes() * 60
        r, _, _ = select.select(list(fds.values()), [], [], 1.0)
        active = False
        for fd in r:
            try:
                if os.read(fd, 4096):
                    active = True
            except OSError:                        # perangkat dicabut / BT putus
                for p, f in list(fds.items()):
                    if f == fd:
                        os.close(fd)
                        del fds[p]
        now = time.monotonic()
        if active:
            last = now
            if blanked:
                set_blank(False)
                blanked = False
        if os.path.exists(NOW_FILE):
            os.remove(NOW_FILE)
            drain(0.8)                             # lepas tombol Enter dulu, jangan langsung bangun
            set_blank(True)
            blanked = True
        elif timeout and not blanked and now - last >= timeout:
            set_blank(True)
            blanked = True
