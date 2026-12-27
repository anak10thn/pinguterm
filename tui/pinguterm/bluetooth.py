"""Bluetooth lewat bluetoothctl (BlueZ)."""
import os
import re
import select
import subprocess
import time

from . import sh
from .ui import Item

MAC_RE = r"([0-9A-F]{2}(?::[0-9A-F]{2}){5})"


def btctl(*args, timeout=15):
    return sh.run(["bluetoothctl", *args], timeout)


def powered():
    return "Powered: yes" in btctl("show")[1]


def devices(which=""):
    """Daftar (mac, nama). which: "" semua, "Paired", "Connected"."""
    args = ["devices"] + ([which] if which else [])
    res = []
    for line in btctl(*args)[1].splitlines():
        m = re.match(rf"Device {MAC_RE} (.*)", line.strip())
        if m:
            res.append((m.group(1), m.group(2)))
    return res


def info(mac):
    d = {}
    for line in btctl("info", mac)[1].splitlines():
        s = line.strip()
        if ":" in s and not s.startswith("Device"):
            k, v = s.split(":", 1)
            d.setdefault(k.strip(), v.strip())
    return d


def kind(d):
    icon = d.get("Icon", "")
    return {"input-keyboard": "keyboard", "input-mouse": "mouse", "audio-headset": "headset",
            "audio-headphones": "headphone", "audio-card": "speaker", "phone": "HP",
            "input-gaming": "gamepad", "computer": "komputer"}.get(icon, icon or "")


def pair(ui, mac, name):
    """Pairing interaktif: jalankan bluetoothctl lewat pipe, tangkap passkey/PIN."""
    p = subprocess.Popen(["bluetoothctl"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT, bufsize=0)
    os.set_blocking(p.stdout.fileno(), False)

    def send(cmd):
        try:
            p.stdin.write((cmd + "\n").encode())
            p.stdin.flush()
        except OSError:
            pass

    log, banner, buf = [], "", b""
    state = "pair"
    send("agent KeyboardDisplay")
    send("default-agent")
    send(f"pair {mac}")
    deadline = time.time() + 60
    result = None
    while time.time() < deadline and result is None:
        r, _, _ = select.select([p.stdout], [], [], 0.3)
        if r:
            buf += p.stdout.read() or b""
        lines = re.split(rb"[\r\n]", buf)
        buf = lines.pop()
        # prompt tanpa newline (mis. "Enter PIN code:")
        if re.search(rb"(PIN code|passkey).*: ?$", buf, re.I) or re.search(rb"\(yes/no\): ?$", buf):
            lines.append(buf)
            buf = b""
        for raw in lines:
            line = sh.ANSI.sub("", raw.decode(errors="replace")).strip()
            line = re.sub(r"^\[[^\]]*\]\s*[#>]?\s*", "", line)  # buang prompt "[bluetooth]# "
            if not line:
                continue
            log.append(line)
            m = re.search(r"Passkey:?\s*(\d{4,6})", line, re.I)
            if m:
                banner = f"Ketik {m.group(1)} di keyboard {name}, lalu Enter"
                if "Confirm" in line or "yes/no" in line:
                    send("yes")
            elif "yes/no" in line or "Authorize service" in line:
                send("yes")
            elif re.search(r"Enter (PIN|passkey)", line, re.I):
                pin = ui.prompt("PIN", f"Masukkan PIN untuk {name} (biasanya 0000 / 1234):", "0000")
                send(pin or "0000")
            elif "Pairing successful" in line or ("AlreadyExists" in line and state == "pair"):
                banner = "Pairing berhasil, trust + connect..."
                state = "connect"
                send(f"trust {mac}")
                send(f"connect {mac}")
            elif state == "connect" and ("Connection successful" in line or "Connected: yes" in line):
                result = True
            elif "Failed to pair" in line or "not available" in line:
                result = False
            elif state == "connect" and "Failed to connect" in line:
                result = True  # sudah paired + trusted, nanti konek sendiri
                banner = "Paired, tapi belum tersambung (coba nyalakan ulang perangkat)"
        ui._draw_log(f"Pairing {name}", log, banner, "Esc = batal", None)
        ui.scr.timeout(0)
        if ui.scr.getch() == 27:
            break
    send("quit")
    try:
        p.wait(3)
    except subprocess.TimeoutExpired:
        p.kill()
    if result:
        ui.message("Bluetooth", f"{name} siap dipakai.")
    else:
        ui.message("Bluetooth", f"Pairing {name} gagal / dibatalkan.\n\nTips: pastikan perangkat dalam mode "
                   "pairing (lampu berkedip), lalu pindai ulang.\n\n" + "\n".join(log[-6:]))


def page_scan(ui):
    if not powered():
        btctl("power", "on")
    before = {m for m, _ in devices("Paired")}
    proc = subprocess.Popen(["bluetoothctl", "--timeout", "12", "scan", "on"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ui.progress("Pindai Bluetooth", "Nyalakan mode pairing di perangkat...", 12)
    proc.terminate()
    found = []
    for mac, name in devices():
        if mac in before:
            continue
        d = info(mac)
        rssi = d.get("RSSI", "")
        m = re.search(r"-?\d+", rssi.split("(")[-1]) if rssi else None
        found.append((mac, name, kind(d), int(m.group()) if m else -127))
    named = lambda x: x[1].replace("-", ":") != x[0]
    found.sort(key=lambda x: (not named(x), -x[3]))
    items = [Item(f"{len(found)} perangkat (yang punya nama di atas)", None)]
    for mac, name, k, rssi in found:
        lbl = name if named((mac, name)) else f"(tanpa nama) {mac}"
        items.append(Item(lbl, (mac, name), f"{k} {rssi if rssi > -127 else ''}".strip(), mac))
    if not found:
        items.append(Item("(tidak ada - pastikan perangkat dalam mode pairing)", None))
    v = ui.menu("Bluetooth - Pindai", items, hint="Enter pairing  Esc kembali")
    if v:
        pair(ui, *v)


def page_device(ui, mac):
    while True:
        d = info(mac)
        name = d.get("Alias") or d.get("Name") or mac
        con = d.get("Connected") == "yes"
        items = [
            Item(f"{name} ({kind(d)})", None),
            Item("Tersambung", "con", "ya" if con else "tidak", "Enter = sambung / putus", "good" if con else "warn"),
            Item("Dipercaya (auto-connect)", "trust", d.get("Trusted", "?"),
                 "Trusted = otomatis tersambung lagi setelah reboot."),
        ]
        if "Battery Percentage" in d:
            items.append(Item("Baterai", "bat", d["Battery Percentage"].split("(")[-1].rstrip(")") + "%"))
        items += [Item("Detail", "detail", mac), Item("Lupakan perangkat ini", "remove", "", "Unpair.")]
        v = ui.menu(name, items, key=f"bt:{mac}")
        if v is None:
            return
        if v == "con":
            ui.busy(("Memutus " if con else "Menyambung ") + name + " ...")
            rc, o = btctl("disconnect" if con else "connect", mac, timeout=25)
            if rc:
                ui.message("Bluetooth", o.strip().splitlines()[-1] if o.strip() else "gagal")
        elif v == "trust":
            btctl("untrust" if d.get("Trusted") == "yes" else "trust", mac)
        elif v == "detail":
            ui.textview(name, btctl("info", mac)[1])
        elif v == "remove":
            warn = "\n\nIni keyboard! Kalau satu-satunya keyboard, kamu tidak bisa mengetik di LCD sampai pairing ulang." \
                if kind(d) == "keyboard" else ""
            if ui.confirm("Lupakan", f"Hapus {name}?{warn}"):
                btctl("remove", mac)
                return


def page(ui):
    if not sh.have("bluetoothctl"):
        ui.message("Bluetooth", "bluetoothctl tidak ada (apt install bluez).")
        return
    while True:
        on = powered()
        items = [Item("Bluetooth", "power", "nyala" if on else "mati", "Nyala/matikan adaptor Bluetooth.",
                      "good" if on else "bad"),
                 Item("Cari perangkat baru & pairing", "scan", "", "Keyboard, mouse, headset, speaker...")]
        paired = devices("Paired")
        items.append(Item("Perangkat terpasang", None))
        for mac, name in paired:
            d = info(mac)
            con = d.get("Connected") == "yes"
            bat = d.get("Battery Percentage", "")
            bat = (" " + bat.split("(")[-1].rstrip(")") + "%") if bat else ""
            items.append(Item(name, mac, ("tersambung" if con else "putus") + bat, f"{kind(d)}  {mac}",
                              "good" if con else "dim"))
        if not paired:
            items.append(Item("(belum ada)", None))
        v = ui.menu("Bluetooth", items)
        if v is None:
            return
        if v == "power":
            btctl("power", "off" if on else "on")
        elif v == "scan":
            page_scan(ui)
        else:
            page_device(ui, v)
