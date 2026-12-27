"""Suara: pilih output (ALSA), volume, mute, tes."""
import curses
import re

from . import sh
from .ui import Item

ASOUND = "/etc/asound.conf"


def cards():
    res = []
    for line in sh.read("/proc/asound/cards").splitlines():
        m = re.match(r"\s*(\d+) \[(\S+)\s*\]: (.*)", line)
        if m:
            res.append((int(m.group(1)), m.group(2), m.group(3).split(" - ")[-1].strip()))
    return res


def default_card():
    m = re.search(r"defaults\.pcm\.card\s+(\d+)", sh.read(ASOUND))
    return int(m.group(1)) if m else 0


def set_default(n):
    sh.backup_once(ASOUND)
    sh.write(ASOUND, f"# dibuat oleh pinguterm\ndefaults.pcm.card {n}\ndefaults.ctl.card {n}\n", 0o644)


def mixer_control(card):
    ctrls = re.findall(r"'([^']+)',0", sh.out(["amixer", "-c", str(card), "scontrols"]))
    order = [c for c in ("Master", "PCM", "Line Out", "Headphone", "DAC", "Speaker") if c in ctrls]
    order += [c for c in ctrls if c not in order]
    for c in order:  # pilih kontrol pertama yang punya volume (pvolume)
        if "pvolume" in sh.out(["amixer", "-c", str(card), "sget", c]):
            return c
    return order[0] if order else None


def volume(card, ctrl):
    o = sh.out(["amixer", "-c", str(card), "sget", ctrl])
    pct = re.findall(r"\[(\d+)%\]", o)
    mute = "[off]" in o
    return (int(pct[0]) if pct else None), mute


def slider(ui, card, ctrl):
    while True:
        vol, mute = volume(card, ctrl)
        if vol is None:
            ui.message("Volume", f"Kontrol {ctrl} tidak punya volume.")
            return
        h, w = ui.size
        win, bh, bw = ui._box(4, f"Volume - {ctrl}", 50)
        barw = bw - 10
        fill = vol * barw // 100
        ui.put(win, 1, 2, "Kiri/Kanan ubah 5%  m mute  Esc selesai", ui.C["box"])
        ui.put(win, 3, 2, "[" + "#" * fill + "." * (barw - fill) + f"] {vol:3d}%", ui.C["boxhi"])
        ui.put(win, 4, 2, "MUTE" if mute else "    ", ui.C["boxsel"] if mute else ui.C["box"])
        win.refresh()
        k = ui._getkey(win)
        c = ["amixer", "-q", "-c", str(card), "sset", ctrl]
        if k in (curses.KEY_RIGHT, ord("l"), ord("+"), curses.KEY_UP):
            sh.run(c + [f"{min(100, vol + 5)}%"])
        elif k in (curses.KEY_LEFT, ord("h"), ord("-"), curses.KEY_DOWN):
            sh.run(c + [f"{max(0, vol - 5)}%"])
        elif k == ord("m"):
            sh.run(c + ["toggle"])
        elif k in (27, 10, 13, ord("q")):
            sh.run(["alsactl", "store"])
            return


def page(ui):
    while True:
        cs = cards()
        dc = default_card()
        cur = next((c for c in cs if c[0] == dc), None)
        ctrl = mixer_control(dc) if cur else None
        vol, mute = volume(dc, ctrl) if ctrl else (None, False)
        items = [
            Item("Output suara", "out", cur[2][:24] if cur else "-", "Kartu suara default (ALSA)."),
            Item("Volume", "vol", ("MUTE " if mute else "") + (f"{vol}%" if vol is not None else "-"),
                 f"Kontrol mixer: {ctrl or '-'}", "warn" if mute else "dim"),
            Item("Mute / unmute", "mute", "mute" if mute else "bunyi"),
            Item("Tes suara (bip 2 detik)", "test"),
            Item("Mixer lengkap (alsamixer)", "alsamixer", "", "Buka alsamixer. Esc untuk keluar."),
        ]
        v = ui.menu("Suara", items)
        if v is None:
            return
        if v == "out":
            ch = ui.choose("Output suara", [(n, f"{n}: {desc} [{name}]") for n, name, desc in cs], dc)
            if ch is not None:
                set_default(ch)
        elif v == "vol" and ctrl:
            slider(ui, dc, ctrl)
        elif v == "mute" and ctrl:
            sh.run(["amixer", "-q", "-c", str(dc), "sset", ctrl, "toggle"])
            sh.run(["alsactl", "store"])
        elif v == "test":
            ui.busy("Bip... (speaker-test)")
            sh.run("speaker-test -c 2 -t sine -f 660 -l 1 -p 50000", 10)
        elif v == "alsamixer":
            ui.external(["alsamixer", "-c", str(dc)], pause=False)
