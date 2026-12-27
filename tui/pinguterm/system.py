"""Keyboard, tanggal & waktu, daya/CPU, sistem (info, SSH, password, update, reboot)."""
import glob
import os
import re
import time

from . import sh
from .ui import Item

KBD = "/etc/default/keyboard"
AUTOLOGIN = "/etc/systemd/system/getty@tty1.service.d/pinguterm-autologin.conf"


# ================= Keyboard =================
LAYOUTS = [("us", "US (QWERTY)"), ("gb", "Inggris UK"), ("de", "Jerman (QWERTZ)"), ("fr", "Prancis (AZERTY)"),
           ("es", "Spanyol"), ("it", "Italia"), ("pt", "Portugal"), ("br", "Brasil"), ("jp", "Jepang"),
           ("us:dvorak", "US Dvorak"), ("us:colemak", "US Colemak")]


def page_keyboard(ui):
    while True:
        k = sh.kv_file(KBD)
        lay = k.get("XKBLAYOUT", "us") + (":" + k["XKBVARIANT"] if k.get("XKBVARIANT") else "")
        opts = k.get("XKBOPTIONS", "")
        caps = "ctrl:nocaps" in opts
        items = [
            Item("Layout keyboard", "layout", lay, "Berlaku untuk console & yaft (keymap kernel)."),
            Item("Caps Lock jadi Ctrl", "caps", "ya" if caps else "tidak",
                 "Enak untuk terminal/vim/emacs di keyboard kecil."),
            Item("Kecepatan ulang tombol", "rate", sh.conf_get("KBD_RATE", "bawaan"),
                 "Seberapa cepat huruf berulang kalau tombol ditahan."),
            Item("Keyboard Bluetooth", "bt", "", "Pairing keyboard -> menu Bluetooth."),
        ]
        v = ui.menu("Keyboard", items)
        if v is None:
            return
        if v == "layout":
            ch = ui.choose("Layout", [(a, f"{b} [{a}]") for a, b in LAYOUTS], lay)
            if ch:
                l, _, var = ch.partition(":")
                sh.kv_set(KBD, "XKBLAYOUT", l)
                sh.kv_set(KBD, "XKBVARIANT", var)
                apply_keymap(ui)
        elif v == "caps":
            parts = [p for p in opts.split(",") if p and p != "ctrl:nocaps"]
            if not caps:
                parts.append("ctrl:nocaps")
            sh.kv_set(KBD, "XKBOPTIONS", ",".join(parts))
            apply_keymap(ui)
        elif v == "rate":
            ch = ui.choose("Ulang tombol", [("bawaan", "bawaan kernel"), ("250/30", "cepat (tunda 250 ms, 30/dtk)"),
                                            ("400/20", "sedang (400 ms, 20/dtk)"), ("600/10", "pelan (600 ms, 10/dtk)")],
                           sh.conf_get("KBD_RATE", "bawaan"))
            if ch:
                sh.conf_set("KBD_RATE", ch)
                if ch != "bawaan":
                    d, r = ch.split("/")
                    sh.run(f"kbdrate -s -d {d} -r {r} </dev/tty1")
                ui.message("Ulang tombol", "Tersimpan (diterapkan lagi tiap boot oleh pinguterm-boot).")
        elif v == "bt":
            from . import bluetooth
            bluetooth.page(ui)


def load_tmux_keys():
    """Shift/Alt+panah di console -> kode xterm (untuk tmux). setupcon -k menimpanya, jadi muat ulang."""
    if os.path.exists("/etc/pinguterm/tmux-keys.map"):
        sh.run("loadkeys /etc/pinguterm/tmux-keys.map", 20)


def apply_keymap(ui):
    ui.busy("Menerapkan keymap...")
    sh.run("setupcon --force -k </dev/null", 60)
    load_tmux_keys()
    sh.run("udevadm trigger --subsystem-match=input --action=change", 10)


# ================= Tanggal & waktu =================
def timedate():
    d = {}
    for line in sh.out("timedatectl show").splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            d[k] = v
    return d


def page_time(ui):
    while True:
        td = timedate()
        ntp = td.get("NTP") == "yes"
        items = [
            Item("Waktu sekarang", "now", time.strftime("%a %d-%m-%Y %H:%M:%S"),
                 "Sinkron NTP: " + ("ya" if td.get("NTPSynchronized") == "yes" else "belum")),
            Item("Zona waktu", "tz", td.get("Timezone", "?"), "WIB = Asia/Jakarta, WITA = Asia/Makassar, WIT = Asia/Jayapura"),
            Item("Sinkron otomatis (NTP)", "ntp", "ya" if ntp else "tidak", "Ambil jam dari internet.",
                 "good" if ntp else "warn"),
            Item("Atur jam manual", "set", "", "Hanya bisa kalau NTP dimatikan (mis. tanpa internet)."),
        ]
        v = ui.menu("Tanggal & Waktu", items)
        if v is None:
            return
        if v == "tz":
            zones = sh.out("timedatectl list-timezones").splitlines()
            fav = ["Asia/Jakarta", "Asia/Makassar", "Asia/Jayapura", "UTC"]
            opts = [(z, z) for z in fav] + [(z, z) for z in zones if z not in fav]
            ch = ui.choose("Zona waktu", opts, td.get("Timezone"), filterable=True)
            if ch:
                sh.run(["timedatectl", "set-timezone", ch])
        elif v == "ntp":
            sh.run(["timedatectl", "set-ntp", "false" if ntp else "true"])
        elif v == "set":
            if ntp:
                if not ui.confirm("NTP aktif", "Matikan sinkron otomatis dulu?"):
                    continue
                sh.run(["timedatectl", "set-ntp", "false"])
            s = ui.prompt("Atur jam", "Format: YYYY-MM-DD HH:MM:SS", time.strftime("%Y-%m-%d %H:%M:%S"))
            if s:
                rc, o = sh.run(["timedatectl", "set-time", s])
                if rc:
                    ui.message("Gagal", o)


# ================= Daya & CPU =================
def cpu_policies():
    return sorted(glob.glob("/sys/devices/system/cpu/cpufreq/policy*"))


def page_power(ui):
    while True:
        pol = cpu_policies()
        p0 = pol[0] if pol else ""
        gov = sh.read(p0 + "/scaling_governor").strip()
        cur = sh.read(p0 + "/scaling_cur_freq").strip()
        mx = sh.read(p0 + "/scaling_max_freq").strip()
        t = sh.cpu_temp()
        items = [
            Item("Profil CPU (governor)", "gov", gov, "powersave = hemat baterai, performance = cepat, schedutil/ondemand = otomatis"),
            Item("Batas frekuensi maks", "max", f"{int(mx) // 1000} MHz" if mx.isdigit() else "?",
                 "Turunkan supaya lebih dingin & hemat."),
            Item("Frekuensi sekarang", "info", f"{int(cur) // 1000} MHz" if cur.isdigit() else "?"),
            Item("Suhu CPU", "info", f"{t:.1f} C" if t else "?", "", "warn" if t and t > 70 else "dim"),
        ]
        v = ui.menu("Daya & CPU", items)
        if v is None:
            return
        if v == "gov":
            avail = sh.read(p0 + "/scaling_available_governors").split()
            desc = {"powersave": "paling hemat (frek. terendah)", "performance": "selalu maksimal",
                    "schedutil": "otomatis (disarankan)", "ondemand": "otomatis (klasik)",
                    "conservative": "otomatis, naik pelan", "userspace": "manual"}
            ch = ui.choose("Governor", [(g, f"{g:13} {desc.get(g, '')}") for g in avail if g != "userspace"], gov)
            if ch:
                for p in pol:
                    sh.sysfs(p + "/scaling_governor", ch)
                persist_cpufreq(governor=ch)
        elif v == "max":
            freqs = sorted({int(x) for x in sh.read(p0 + "/scaling_available_frequencies").split() if x.isdigit()})
            if not freqs:
                ui.message("CPU", "Daftar frekuensi tidak tersedia.")
                continue
            ch = ui.choose("Frek. maks", [(f, f"{f // 1000} MHz") for f in freqs], int(mx) if mx.isdigit() else None)
            if ch:
                for p in pol:
                    sh.sysfs(p + "/scaling_max_freq", str(ch))
                persist_cpufreq(max_speed=ch)


def persist_cpufreq(governor=None, max_speed=None):
    """Disimpan di /etc/pinguterm/pinguterm.conf, diterapkan saat boot oleh pinguterm-boot.service."""
    if governor:
        sh.conf_set("CPU_GOVERNOR", governor)
    if max_speed:
        sh.conf_set("CPU_MAX", max_speed)


def boot_apply():
    """Dipanggil `pinguterm --boot` saat boot: terapkan setelan yang tidak persisten sendiri."""
    gov, mx = sh.conf_get("CPU_GOVERNOR"), sh.conf_get("CPU_MAX")
    for p in cpu_policies():
        try:
            if gov:
                sh.sysfs(p + "/scaling_governor", gov)
            if mx:
                sh.sysfs(p + "/scaling_max_freq", mx)
        except OSError:
            pass
    load_tmux_keys()
    rate = sh.conf_get("KBD_RATE")
    if rate and rate != "bawaan":
        d, r = rate.split("/")
        sh.run(f"kbdrate -s -d {d} -r {r} </dev/tty1")


# ================= Sistem =================
def sysinfo():
    model = sh.read("/proc/device-tree/model").strip("\x00\n") or "?"
    osr = sh.kv_file("/etc/os-release").get("PRETTY_NAME", "?")
    up = float(sh.read("/proc/uptime", "0").split()[0])
    mem = {l.split(":")[0]: int(l.split()[1]) for l in sh.read("/proc/meminfo").splitlines() if l.split()[1:2]}
    ips = sh.ipv4s()
    t = sh.cpu_temp()
    lines = [
        f"Perangkat : {model}",
        f"Hostname  : {sh.hostname()}",
        f"OS        : {osr}",
        f"Kernel    : {os.uname().release}",
        f"Uptime    : {int(up // 86400)}h {int(up % 86400 // 3600)}j {int(up % 3600 // 60)}m",
        f"Beban     : {sh.read('/proc/loadavg').split()[:3]}",
        f"Suhu CPU  : {t:.1f} C" if t else "Suhu CPU  : ?",
        f"RAM       : {(mem['MemTotal'] - mem['MemAvailable']) // 1024} / {mem['MemTotal'] // 1024} MB terpakai",
        "Disk /    : " + sh.out("df -h / | awk 'NR==2{print $3\" / \"$2\" terpakai (\"$5\")\"}'"),
        "",
    ]
    for k, v in sorted(ips.items()):
        lines.append(f"{k:10}: {', '.join(v) or '-'}")
    return "\n".join(lines)


def kernel_held():
    return "linux-image" in sh.out("apt-mark showhold")


def kernel_pkgs():
    return [l.split()[1] for l in sh.out("dpkg -l 'linux-image-*' 'linux-dtb-*' 2>/dev/null").splitlines()
            if l.startswith("ii")]


def page_system(ui):
    while True:
        ssh_on = sh.ok("systemctl is-enabled ssh")
        auto = os.path.exists(AUTOLOGIN)
        held = kernel_held()
        items = [
            Item("Info sistem", "info", os.uname().release[:22]),
            Item("Akses", None),
            Item("SSH server", "ssh", "aktif" if ssh_on else "mati", "Login dari komputer lain: ssh root@<ip>",
                 "good" if ssh_on else "warn"),
            Item("Ganti password root", "passwd"),
            Item("Login otomatis di LCD", "auto", "ya" if auto else "tidak",
                 "Langsung masuk sebagai root tanpa password di layar LCD."),
            Item("Pembaruan", None),
            Item("Kunci versi kernel", "hold", "terkunci" if held else "tidak",
                 "WAJIB terkunci: driver LCD cepat dibuild untuk kernel ini saja.", "good" if held else "bad"),
            Item("Update software (apt)", "update", "", "apt update + upgrade. Perlu internet."),
            Item("Daya", None),
            Item("Reboot", "reboot"),
            Item("Matikan", "poweroff", "", "Tunggu LED mati sebelum cabut baterai."),
        ]
        v = ui.menu("Sistem", items)
        if v is None:
            return
        if v == "info":
            ui.textview("Info sistem", sysinfo())
        elif v == "ssh":
            if ssh_on:
                warn = "\n\nKamu sedang login lewat SSH! Sesi ini bisa terputus." if os.environ.get("SSH_CONNECTION") else ""
                if ui.confirm("SSH", "Matikan SSH server?" + warn):
                    sh.run("systemctl disable --now ssh")
            else:
                sh.run("systemctl enable --now ssh")
        elif v == "passwd":
            ui.external(["passwd", "root"])
        elif v == "auto":
            if auto:
                os.remove(AUTOLOGIN)
            else:
                os.makedirs(os.path.dirname(AUTOLOGIN), exist_ok=True)
                sh.write(AUTOLOGIN, "[Service]\nExecStart=\nExecStart=-/sbin/agetty --autologin root --noclear %I $TERM\n", 0o644)
            sh.run("systemctl daemon-reload")
            ui.message("Login otomatis", "Berlaku setelah reboot / restart sesi LCD.")
        elif v == "hold":
            pk = kernel_pkgs()
            sh.run(["apt-mark", "unhold" if held else "hold", *pk])
            if held:
                ui.message("Kernel", "Kunci dibuka. Kalau kernel ter-upgrade, modul fb_ili9486f harus dibuild ulang "
                           "(lihat /root/pinguterm/fastdrv), kalau tidak LCD pakai driver standar / blank.")
        elif v == "update":
            if not held and not ui.confirm("Kernel tidak dikunci",
                                           "Kernel belum dikunci, update bisa memasang kernel baru dan driver LCD "
                                           "cepat berhenti jalan. Tetap lanjut?"):
                continue
            ui.external("apt update && apt -y upgrade")
        elif v == "reboot" and ui.confirm("Reboot", "Reboot sekarang?"):
            sh.run("sync; systemctl reboot")
        elif v == "poweroff" and ui.confirm("Matikan", "Matikan PinguTerm sekarang?"):
            sh.run("sync; systemctl poweroff")
