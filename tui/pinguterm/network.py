"""Jaringan: WiFi (wpa_supplicant@wlan0 + systemd-networkd), status IP, hostname."""
import glob
import json
import os
import re
import time

from . import sh
from .ui import Item

WIFI_DB = os.path.join(sh.CONF_DIR, "wifi.json")
IFACE = "wlan0"
WPA_CONF = f"/etc/wpa_supplicant/wpa_supplicant-{IFACE}.conf"
WPA_UNIT = f"wpa_supplicant@{IFACE}.service"
NETWORKD_FILE = f"/etc/systemd/network/25-pinguterm-{IFACE}.network"
OLD_NETPLAN = "/etc/netplan/40-pinguterm-wifi.yaml"  # backend versi 0.1 (netplan)

# Kenapa tidak lewat netplan: router dengan band steering mengirim perintah BTM
# ("pindah ke 5 GHz"); driver WiFi Zero 3 (sprdwl_ng/UWE5622) gagal di 5 GHz lalu
# macet sampai modul di-reload. Netplan tidak bisa menyetel disable_btm / freq_list,
# jadi pinguterm menulis config wpa_supplicant + systemd-networkd sendiri.
BANDS = {"2.4": "2.4 GHz saja", "5": "5 GHz saja", "auto": "otomatis (2.4 + 5)"}
FREQ_24 = "2412 2417 2422 2427 2432 2437 2442 2447 2452 2457 2462 2467 2472 2484"
DEFAULT_BAND = "2.4"


# ---------- penyimpanan jaringan tersimpan ----------
def _parse_netplan_wifis(text):
    """Ambil SSID + password dari blok `access-points:` netplan (format sederhana)."""
    nets, cur, ap_indent = [], None, None
    for line in text.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        ind = len(line) - len(line.lstrip())
        s = line.strip()
        if s.startswith("access-points:"):
            ap_indent = ind
            continue
        if ap_indent is None:
            continue
        if ind <= ap_indent:
            ap_indent = None
            cur = None
            continue
        m = re.match(r'^("?)(.+?)\1:\s*(\{\})?\s*$', s)
        if m and (cur is None or ind <= cur["_ind"]):
            cur = {"ssid": m.group(2), "psk": None, "hidden": False, "_ind": ind}
            nets.append(cur)
            continue
        m = re.match(r'^password:\s*"?(.*?)"?\s*$', s)
        if m and cur:
            cur["psk"] = m.group(1)
        if s.startswith("hidden:") and cur:
            cur["hidden"] = "true" in s
    for n in nets:
        n.pop("_ind", None)
    return nets


def load():
    if os.path.exists(WIFI_DB):
        try:
            nets = json.loads(sh.read(WIFI_DB))
            for n in nets:
                n.setdefault("band", DEFAULT_BAND)
            return nets
        except ValueError:
            pass
    # pertama kali: impor dari file netplan (mis. buatan Armbian firstlogin)
    nets = []
    for f in sorted(glob.glob("/etc/netplan/*.yaml*")):
        txt = sh.read(f)
        if re.search(r"^\s*wifis:", txt, re.M):
            nets += [dict(n, band=DEFAULT_BAND) for n in _parse_netplan_wifis(txt)
                     if n["ssid"] not in {x["ssid"] for x in nets}]
    return nets


def _wpa_str(s):
    """String untuk config wpa_supplicant: pakai hex supaya karakter apa pun aman."""
    return s.encode().hex()


def save(nets):
    os.makedirs(sh.CONF_DIR, exist_ok=True)
    sh.write(WIFI_DB, json.dumps(nets, indent=1), 0o600)
    # matikan WiFi di netplan (file Armbian + backend lama pinguterm), simpan backup
    for f in sorted(glob.glob("/etc/netplan/*.yaml")):
        if re.search(r"^\s*wifis:", sh.read(f), re.M):
            os.replace(f, f + ".off-pinguterm")
    c = ["# Dibuat oleh pinguterm - jangan diedit manual (pakai: pinguterm > Jaringan)",
         "ctrl_interface=DIR=/run/wpa_supplicant GROUP=netdev", "update_config=0",
         "country=" + (sh.conf_get("WIFI_COUNTRY") or "ID"),
         "disable_btm=1", "ap_scan=1", ""]
    for i, n in enumerate(nets):
        c.append("network={")
        c.append(f"  ssid={_wpa_str(n['ssid'])}")
        c.append(f"  priority={len(nets) - i}")
        if n.get("psk"):
            if n.get("wpa3"):
                c += ["  key_mgmt=WPA-PSK SAE", "  ieee80211w=1", f'  psk="{n["psk"]}"', f'  sae_password="{n["psk"]}"']
            else:
                c += ["  key_mgmt=WPA-PSK", f'  psk="{n["psk"]}"']
        else:
            c.append("  key_mgmt=NONE")
        if n.get("hidden"):
            c.append("  scan_ssid=1")
        band = n.get("band", DEFAULT_BAND)
        if band == "2.4":
            c.append(f"  freq_list={FREQ_24}")
        elif band == "5":
            c.append("  freq_list=" + " ".join(str(f) for f in range(5170, 5900, 5)))
        if n.get("bssid"):
            c.append(f"  bssid={n['bssid']}")
        c.append("}")
    os.makedirs(os.path.dirname(WPA_CONF), exist_ok=True)
    sh.write(WPA_CONF, "\n".join(c) + "\n", 0o600)
    if not os.path.exists(NETWORKD_FILE):
        sh.write(NETWORKD_FILE, "# Dibuat oleh pinguterm\n[Match]\nName=" + IFACE +
                 "\n\n[Network]\nDHCP=yes\nIPv6PrivacyExtensions=yes\n\n[DHCPv4]\nRouteMetric=600\n", 0o644)


def apply(ui):
    ui.busy("Menerapkan setelan WiFi ...")
    sh.run("netplan generate && netplan apply", 90)   # lepas wlan0 dari netplan
    sh.run(["systemctl", "stop", f"netplan-wpa-{IFACE}.service"], 20)
    sh.run(["networkctl", "reload"], 20)
    sh.run(["systemctl", "enable", WPA_UNIT], 20)
    rc, o = sh.run(["systemctl", "restart", WPA_UNIT], 30)
    if rc:
        ui.message("wpa_supplicant gagal", o[-800:] + "\n\n" + sh.out(f"journalctl -u {WPA_UNIT} -n 8 --no-pager"))
        return False
    return True


def reset_driver(ui):
    """Driver sprdwl kadang macet ('Association request to the driver failed'): reload modul."""
    ui.busy("Reset driver WiFi (reload modul sprdwl_ng) ...")
    sh.run(["systemctl", "stop", WPA_UNIT], 20)
    sh.run("rmmod sprdwl_ng && sleep 2 && modprobe sprdwl_ng && sleep 4", 60)
    sh.run(["systemctl", "start", WPA_UNIT], 30)


# ---------- status ----------
def wifi_link():
    o = sh.out(["iw", "dev", IFACE, "link"])
    if not o.startswith("Connected"):
        return None
    d = {}
    for line in o.splitlines():
        if ":" in line:
            k, v = line.strip().split(":", 1)
            d[k.strip()] = v.strip()
    return d


def radio_on():
    o = sh.out("rfkill -n -o TYPE,SOFT list")
    return not any(l.split()[:2] == ["wlan", "blocked"] for l in o.splitlines())


def _wpa_cli(*args, timeout=10):
    return sh.run(["wpa_cli", "-p", "/run/wpa_supplicant", "-i", IFACE, *args], timeout)


def scan(ui):
    sh.run(["ip", "link", "set", IFACE, "up"])
    ui.busy("Memindai WiFi (+-5 detik)...")
    nets = {}
    rc, o = _wpa_cli("scan")
    if rc == 0 and "FAIL" not in o:
        # wpa_supplicant jalan: pindai lewat dia (iw scan sering 'busy')
        time.sleep(5)
        for line in _wpa_cli("scan_results")[1].splitlines()[1:]:
            f = line.split("\t")
            if len(f) < 5 or not f[4]:
                continue
            n = {"ssid": f[4], "signal": float(f[2]), "freq": int(f[1]), "sec": "WPA" in f[3] or "WEP" in f[3]}
            if n["ssid"] not in nets or nets[n["ssid"]]["signal"] < n["signal"]:
                nets[n["ssid"]] = n
        return sorted(nets.values(), key=lambda n: -n["signal"])
    rc, o = sh.run(["iw", "dev", IFACE, "scan"], 30)
    if rc:
        time.sleep(2)
        rc, o = sh.run(["iw", "dev", IFACE, "scan"], 30)
    cur = None
    for line in o.splitlines():
        if line.startswith("BSS "):
            cur = {"ssid": "", "signal": -100.0, "sec": False, "freq": 0}
            continue
        if cur is None:
            continue
        s = line.strip()
        if s.startswith("SSID:"):
            cur["ssid"] = s[5:].strip()
            if cur["ssid"] and (cur["ssid"] not in nets or nets[cur["ssid"]]["signal"] < cur["signal"]):
                nets[cur["ssid"]] = cur
        elif s.startswith("signal:"):
            cur["signal"] = float(s.split()[1])
        elif s.startswith("freq:"):
            cur["freq"] = int(float(s.split()[1]))
        elif s.startswith(("RSN:", "WPA:")) or "Privacy" in s and s.startswith("capability"):
            cur["sec"] = True
    return sorted(nets.values(), key=lambda n: -n["signal"])


def bars(dbm):
    q = 4 if dbm > -55 else 3 if dbm > -65 else 2 if dbm > -75 else 1
    return "#" * q + "." * (4 - q)


def wait_connect(ui, ssid, seconds=30):
    end = time.time() + seconds
    while time.time() < end:
        link = wifi_link()
        ip = sh.ipv4s().get(IFACE)
        if link and link.get("SSID") == ssid and ip:
            return ip[0]
        ui.busy(f"Menyambung ke {ssid} ... {int(end - time.time())} dtk")
        time.sleep(1)
    return None


def connect(ui, ssid, secured=True, hidden=False):
    nets = load()
    old = next((n for n in nets if n["ssid"] == ssid), None)
    psk = None
    if secured:
        psk = ui.prompt(f"WiFi {ssid}", "Password WiFi (8-63 karakter):", (old or {}).get("psk") or "", secret=True)
        if psk is None:
            return
        if not 8 <= len(psk) <= 63:
            ui.message("Password salah", "Password WPA harus 8 sampai 63 karakter.")
            return
    nets = [n for n in nets if n["ssid"] != ssid]
    o = old or {}
    nets.insert(0, {"ssid": ssid, "psk": psk, "hidden": hidden, "wpa3": o.get("wpa3", False),
                    "band": o.get("band", DEFAULT_BAND), "bssid": o.get("bssid")})  # yang terbaru = prioritas pertama
    save(nets)
    if not apply(ui):
        return
    ip = wait_connect(ui, ssid)
    if ip:
        ui.message("Tersambung", f"Tersambung ke {ssid}\nIP: {ip}")
    else:
        ui.message("Belum tersambung", f"Belum tersambung ke {ssid} dalam 30 detik.\n"
                   "Jaringan tetap disimpan dan akan dicoba terus. Cek password / sinyal.\n"
                   "Coba: Jaringan tersimpan > Band, atau 'Reset driver WiFi'.\n"
                   f"Log: journalctl -u {WPA_UNIT}")


def page_scan(ui):
    if not radio_on():
        ui.message("WiFi mati", "Nyalakan WiFi dulu.")
        return
    found = []

    def build():
        found[:] = scan(ui)
        saved = {n["ssid"] for n in load()}
        link = wifi_link() or {}
        items = [Item(f"{len(found)} jaringan ditemukan (r = pindai ulang)", None)]
        for n in found:
            tags = []
            if n["ssid"] == link.get("SSID"):
                tags.append("*")
            if n["ssid"] in saved:
                tags.append("tersimpan")
            band = "5G" if n["freq"] > 4000 else "2.4"
            info = f"{' '.join(tags)} {'kunci' if n['sec'] else 'open'} {band} {bars(n['signal'])}".strip()
            items.append(Item(n["ssid"], n["ssid"], info, f"Sinyal {n['signal']:.0f} dBm, {n['freq']} MHz",
                              "good" if n["ssid"] == link.get("SSID") else "dim"))
        items.append(Item("Jaringan tersembunyi (ketik SSID)...", "__hidden__"))
        return items

    while True:
        v = ui.menu("WiFi - Pindai", build, hint="Enter sambung  r pindai ulang  Esc kembali")
        if v is None:
            return
        if v == "__hidden__":
            ssid = ui.prompt("Jaringan tersembunyi", "Nama jaringan (SSID):")
            if ssid:
                connect(ui, ssid, ui.confirm("Keamanan", "Pakai password?", True), hidden=True)
            return
        n = next(x for x in found if x["ssid"] == v)
        connect(ui, v, n["sec"])
        return


def page_saved(ui):
    while True:
        nets = load()
        link = wifi_link() or {}
        items = [Item("Urutan atas = prioritas", None)]
        for i, n in enumerate(nets):
            info = "tersambung" if n["ssid"] == link.get("SSID") else ("kunci" if n.get("psk") else "open")
            items.append(Item(n["ssid"], i, info, "", "good" if info == "tersambung" else "dim"))
        if not nets:
            items.append(Item("(belum ada)", None))
        v = ui.menu("WiFi - Tersimpan", items)
        if v is None:
            return
        n = nets[v]
        act = ui.choose(n["ssid"], [("up", "Jadikan prioritas pertama"), ("pw", "Ganti password"),
                                    ("band", "Band: " + BANDS.get(n.get("band", DEFAULT_BAND), "?")),
                                    ("wpa3", "Keamanan: " + ("WPA2/WPA3 otomatis" if n.get("wpa3") else "WPA2 saja")
                                     + "  (Enter = ganti)"),
                                    ("del", "Lupakan jaringan ini")])
        if act == "up":
            nets.insert(0, nets.pop(v))
            save(nets)
            apply(ui)
        elif act == "pw":
            connect(ui, n["ssid"], True, n.get("hidden", False))
        elif act == "band":
            ch = ui.choose("Band WiFi", [(k, v) for k, v in BANDS.items()], n.get("band", DEFAULT_BAND),
                           "Driver Zero 3 lebih stabil di 2.4 GHz (router band steering bikin macet di 5 GHz).")
            if ch:
                n["band"] = ch
                save(nets)
                apply(ui)
        elif act == "wpa3":
            n["wpa3"] = not n.get("wpa3")
            save(nets)
            apply(ui)
        elif act == "del" and ui.confirm("Lupakan", f"Hapus {n['ssid']} dari daftar?"):
            nets.pop(v)
            save(nets)
            apply(ui)


def status_text():
    lines = []
    ips = sh.ipv4s()
    for ifc in sorted(os.listdir("/sys/class/net")):
        if ifc == "lo":
            continue
        st = sh.read(f"/sys/class/net/{ifc}/operstate").strip()
        mac = sh.read(f"/sys/class/net/{ifc}/address").strip()
        lines.append(f"{ifc}: {st}  MAC {mac}")
        for ip in ips.get(ifc, []):
            lines.append(f"   IP {ip}")
    link = wifi_link()
    lines.append("")
    if link:
        lines.append(f"WiFi: {link.get('SSID')}  sinyal {link.get('signal')}  {link.get('tx bitrate', '')}")
    else:
        lines.append("WiFi: tidak tersambung" + ("" if radio_on() else " (radio mati)"))
    lines.append("")
    lines.append("Gateway: " + (sh.out("ip -4 route show default | awk '{print $3\" (\"$5\")\"}'") or "-"))
    lines.append("DNS:")
    for l in sh.out("resolvectl dns").splitlines():
        if l.split(":", 1)[-1].strip():
            lines.append("   " + l.strip())
    lines.append("")
    lines.append("Tes internet: " + ("OK" if sh.ok("ping -c1 -W2 1.1.1.1", 5) else "GAGAL"))
    return "\n".join(lines)


def set_hostname(ui):
    cur = sh.hostname()
    new = ui.prompt("Hostname", "Nama perangkat di jaringan (huruf kecil, angka, -):", cur)
    if not new or new == cur:
        return
    if not re.match(r"^[a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?$", new):
        ui.message("Tidak valid", "Pakai huruf kecil a-z, angka, dan '-' saja.")
        return
    sh.run(["hostnamectl", "set-hostname", new])
    hosts = sh.read("/etc/hosts")
    sh.backup_once("/etc/hosts")
    if re.search(r"^127\.0\.1\.1\s", hosts, re.M):
        hosts = re.sub(r"^127\.0\.1\.1\s.*$", f"127.0.1.1   {new}", hosts, flags=re.M)
    else:
        hosts += f"127.0.1.1   {new}\n"
    sh.write("/etc/hosts", hosts)
    ui.message("Hostname", f"Hostname sekarang: {new}\n(prompt shell berubah setelah login ulang)")


def page(ui):
    while True:
        link = wifi_link()
        on = radio_on()
        ips = sh.ipv4s()
        eth = next((k for k in ips if k.startswith(("e", "lan"))), None)
        items = [
            Item("WiFi", None),
            Item("WiFi", "radio", "nyala" if on else "mati", "Nyalakan / matikan radio WiFi (hemat baterai).",
                 "good" if on else "bad"),
            Item("Cari & sambung WiFi", "scan", link["SSID"] if link else "tidak tersambung",
                 "Pindai jaringan di sekitar lalu pilih untuk tersambung.", "good" if link else "warn"),
            Item("Jaringan tersimpan", "saved", str(len(load())), "Atur prioritas, band, password, lupakan."),
            Item("Reset driver WiFi", "reset", "", "Kalau WiFi macet / tidak mau tersambung: reload driver sprdwl_ng."),
            Item("Lainnya", None),
            Item("Status & IP", "status", (ips.get(eth) or ["-"])[0] if eth else "",
                 "IP semua interface, gateway, DNS, tes internet."),
            Item("Hostname", "host", sh.hostname(), "Nama perangkat (mis. untuk ssh root@<nama>.local)."),
        ]
        v = ui.menu("Jaringan", items)
        if v is None:
            return
        if v == "radio":
            sh.run(["rfkill", "block" if on else "unblock", "wlan"])
            if not on:
                time.sleep(1)
                sh.run(["ip", "link", "set", IFACE, "up"])
        elif v == "scan":
            page_scan(ui)
        elif v == "saved":
            page_saved(ui)
        elif v == "reset":
            reset_driver(ui)
            nets = load()
            ip = wait_connect(ui, nets[0]["ssid"], 30) if nets else None
            ui.message("Reset driver", f"Tersambung, IP {ip}" if ip else "Driver di-reload, belum tersambung.")
        elif v == "status":
            ui.busy("Mengecek jaringan...")
            ui.textview("Status jaringan", status_text())
        elif v == "host":
            set_hostname(ui)
