"""Tampilan: ukuran huruf (= resolusi teks), rotasi layar, driver LCD, layar mati otomatis."""
import os
import re

from . import screensleep, sh
from .ui import Item

DTS = "/root/pinguterm/uno-tft.dts"
YAFT_LINK = "/usr/local/bin/yaft"
YAFT_DIR = "/usr/local/lib/pinguterm/yaft"
CONSOLE_SETUP = "/etc/default/console-setup"

# (nama varian yaft, lebar px, tinggi px, ukuran console-setup Terminus)
FONTS = [
    ("ter-u12", 6, 12, "6x12"),
    ("ter-u14", 8, 14, "8x14"),
    ("ter-u16", 8, 16, "8x16"),
    ("ter-u18", 10, 18, "10x18"),
    ("ter-u20", 10, 20, "10x20"),
    ("ter-u24", 12, 24, "12x24"),
]
ROTATIONS = [
    (90, "Landscape (normal)"),
    (270, "Landscape terbalik 180"),
    (0, "Portrait"),
    (180, "Portrait terbalik"),
]


def fb_size():
    s = sh.read("/sys/class/graphics/fb0/virtual_size").strip()
    try:
        w, h = (int(x) for x in s.split(","))
        return w, h
    except ValueError:
        return 480, 320


def _lcd_node(txt):
    """Bagian DTS mulai dari node LCD (melewati compatible milik root overlay)."""
    i = txt.find("uno-tft {")
    return (i if i >= 0 else 0), txt[i:] if i >= 0 else txt


def dts_get(key):
    _, node = _lcd_node(sh.read(DTS))
    m = re.search(rf"^\s*{key}\s*=\s*(.+?);", node, re.M)
    return m.group(1) if m else None


def rotation():
    v = dts_get("rotate")
    return int(v.strip("<> ")) if v else None


def driver():
    """Driver yang dipilih di overlay (berlaku setelah reboot)."""
    c = dts_get("compatible") or ""
    return "cepat" if "ili9486f" in c else "standar"


def driver_live():
    return "cepat" if sh.read("/sys/class/graphics/fb0/name").strip() == "fb_ili9486f" else "standar"


def current_font():
    try:
        tgt = os.path.basename(os.readlink(YAFT_LINK))
    except OSError:
        tgt = "yaft"
    m = re.match(r"yaft-(ter-u\d+)([nb])$", tgt)
    if m:
        return m.group(1), m.group(2) == "b"
    # biner bawaan (dibuild manual pertama kali) = Terminus 12 normal
    return "ter-u12", False


def grid(fw, fh, rot=None):
    w, h = fb_size()
    rot = rotation() if rot is None else rot
    cur_rot = rotation()
    if rot is not None and cur_rot is not None and (rot - cur_rot) % 180:
        w, h = h, w
    return w // fw, h // fh


def variants_ok():
    return os.path.isdir(YAFT_DIR) and any(f.startswith("yaft-ter") for f in os.listdir(YAFT_DIR))


def set_font(ui, name, bold):
    f = next(x for x in FONTS if x[0] == name)
    binary = os.path.join(YAFT_DIR, f"yaft-{name}{'b' if bold else 'n'}")
    if not os.path.exists(binary):
        ui.message("Belum ada", f"Varian {os.path.basename(binary)} belum dibuild.\n"
                   "Jalankan dulu: /usr/local/lib/pinguterm/build-yaft-fonts.sh", "bad")
        return
    # simpan biner asli sekali
    if os.path.exists(YAFT_LINK) and not os.path.islink(YAFT_LINK):
        orig = os.path.join(YAFT_DIR, "yaft-original")
        if not os.path.exists(orig):
            os.replace(YAFT_LINK, orig)
        else:
            os.remove(YAFT_LINK)
    tmp = YAFT_LINK + ".new"
    if os.path.lexists(tmp):
        os.remove(tmp)
    os.symlink(binary, tmp)
    os.replace(tmp, YAFT_LINK)
    # console biasa (sebelum yaft jalan / kalau yaft dimatikan) ikut berubah
    sh.kv_set(CONSOLE_SETUP, "FONTFACE", "TerminusBold" if bold else "Terminus")
    sh.kv_set(CONSOLE_SETUP, "FONTSIZE", f[3])
    sh.run("setupcon --force </dev/null", 60)
    cols, rows = grid(f[1], f[2])
    ui.message("Ukuran huruf", f"Dipilih {f[1]}x{f[2]}{' tebal' if bold else ''} = {cols} x {rows} karakter.\n\n"
               "Berlaku di layar LCD setelah login ulang di LCD (ketik exit), "
               "atau pilih 'Restart sesi LCD' di menu Tampilan.")


def restart_lcd(ui):
    if os.environ.get("YAFT"):
        msg = "pinguterm sedang jalan di LCD. Sesi ini akan ditutup dan kembali ke layar login. Lanjut?"
    else:
        msg = "Sesi di layar LCD (tty1) akan ditutup (program yang jalan di sana ikut berhenti) lalu login ulang. Lanjut?"
    if ui.confirm("Restart sesi LCD", msg):
        sh.run("setupcon --force </dev/null", 60)
        sh.run("systemctl restart getty@tty1", 20)


def apply_dts(ui, key, value):
    txt = sh.read(DTS)
    if not txt:
        ui.message("Error", f"{DTS} tidak ditemukan.")
        return False
    sh.backup_once(DTS)
    off, node = _lcd_node(txt)
    node, n = re.subn(rf"(^\s*{key}\s*=\s*)(.+?)(;)", lambda m: m.group(1) + value + m.group(3), node, count=1, flags=re.M)
    new = txt[:off] + node
    if not n:
        ui.message("Error", f"Baris '{key}' tidak ada di {DTS}.")
        return False
    sh.write(DTS, new)
    ui.busy("Compile overlay (armbian-add-overlay)...")
    rc, o = sh.run(["armbian-add-overlay", DTS], 120)
    if rc:
        sh.write(DTS, txt)
        ui.message("Gagal", "Overlay gagal dicompile, perubahan dibatalkan:\n\n" + o[-600:])
        return False
    if ui.confirm("Perlu reboot", "Tersimpan. Perubahan layar baru berlaku setelah reboot. Reboot sekarang?"):
        sh.run("systemctl reboot")
    return True


def page(ui):
    while True:
        fname, bold = current_font()
        f = next((x for x in FONTS if x[0] == fname), FONTS[0])
        cols, rows = grid(f[1], f[2])
        rot = rotation()
        rot_lbl = dict(ROTATIONS).get(rot, f"{rot}")
        yaft_on = not os.path.exists("/etc/pinguterm-no-yaft")
        items = [
            Item("Layar LCD 480x320 (ILI9486)", None),
            Item("Ukuran huruf / resolusi teks", "font", f"{f[1]}x{f[2]}{' tebal' if bold else ''} = {cols}x{rows}",
                 "Huruf kecil = lebih banyak kolom & baris di layar."),
            Item("Huruf tebal", "bold", "ya" if bold else "tidak", "Lebih mudah dibaca di LCD kecil."),
            Item("Rotasi layar", "rot", rot_lbl, "Putar tampilan (perlu reboot)."),
            Item("Driver LCD", "drv", driver() + ("" if driver() == driver_live() else " (setelah reboot)"), "cepat = fb_ili9486f (+-10 fps). standar = bawaan kernel, lambat tapi aman."),
            Item("Terminal grafis yaft di LCD", "yaft", "aktif" if yaft_on else "mati",
                 "yaft: 256 warna + gambar (sixel). Mati = console Linux biasa."),
            Item("tmux otomatis di LCD", "tmux", "mati" if os.path.exists("/etc/pinguterm-no-tmux") else "aktif",
                 "Layar LCD langsung masuk tmux 'lcd' (status bar ala desktop). Dari SSH: tmux attach -t lcd"),
            Item("Layar mati otomatis", "sleep", screensleep.label(screensleep.minutes()),
                 "Layar dimatikan kalau tidak ada ketikan selama waktu ini. Tekan tombol apa saja untuk menyalakan."),
            Item("Matikan layar sekarang", "sleepnow", "", "Tekan tombol apa saja untuk menyalakan lagi."),
            Item("Restart sesi LCD", "restart", "", "Terapkan ukuran huruf sekarang tanpa reboot."),
        ]
        v = ui.menu("Tampilan", items)
        if v is None:
            return
        if v == "font":
            opts = []
            for name, fw, fh, _ in FONTS:
                c, r = grid(fw, fh)
                opts.append((name, f"{fw}x{fh}  ->  {c} kolom x {r} baris"))
            ch = ui.choose("Ukuran huruf", opts, fname, "Huruf Terminus. Default PinguTerm 6x12 = 80x26.")
            if ch:
                set_font(ui, ch, bold)
        elif v == "bold":
            set_font(ui, fname, not bold)
        elif v == "rot":
            ch = ui.choose("Rotasi layar", [(r, f"{lbl} ({r} deg)") for r, lbl in ROTATIONS], rot)
            if ch is not None and ch != rot:
                apply_dts(ui, "rotate", f"<{ch}>")
        elif v == "drv":
            ch = ui.choose("Driver LCD", [("cepat", "cepat  - fb_ili9486f (modul PinguTerm)"),
                                          ("standar", "standar - ilitek,ili9486 (fbtft bawaan)")], driver())
            if ch and ch != driver():
                apply_dts(ui, "compatible", '"pinguterm,ili9486f"' if ch == "cepat" else '"ilitek,ili9486"')
        elif v == "yaft":
            if yaft_on:
                open("/etc/pinguterm-no-yaft", "w").close()
            else:
                os.remove("/etc/pinguterm-no-yaft")
            ui.message("yaft", "Berlaku saat login berikutnya di LCD.")
        elif v == "tmux":
            f = "/etc/pinguterm-no-tmux"
            if os.path.exists(f):
                os.remove(f)
            else:
                open(f, "w").close()
            ui.message("tmux", "Berlaku saat login berikutnya di LCD.")
        elif v == "restart":
            restart_lcd(ui)
        elif v in ("sleep", "sleepnow") and not screensleep.service_active():
            ui.message("Layar mati otomatis", "Service pinguterm-sleep belum jalan.\n"
                       "Jalankan: systemctl enable --now pinguterm-sleep", "bad")
        elif v == "sleep":
            cur = screensleep.minutes()
            ch = ui.choose("Layar mati otomatis", [(m, screensleep.label(m)) for m in screensleep.CHOICES], cur,
                           "Setelah tidak ada ketikan selama ...")
            if ch is not None and ch != cur:
                sh.conf_set(screensleep.CONF_KEY, ch)
        elif v == "sleepnow":
            screensleep.sleep_now()
