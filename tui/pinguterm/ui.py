"""Widget TUI sederhana di atas curses.

Didesain untuk layar kecil (LCD 480x320 -> 80x26 s/d 40x13 karakter),
semua bisa dipakai pakai keyboard saja:
  Atas/Bawah (j/k)  pindah      Enter/Kanan (l)  pilih
  Esc/Kiri (h)/q    kembali     1-9              lompat ke item
"""
import curses
import os
import select
import subprocess
import textwrap
import time

from . import sh

KEY_BACK = {27, curses.KEY_LEFT, ord("q"), ord("h"), curses.KEY_BACKSPACE, 127, 8}
KEY_OK = {10, 13, curses.KEY_ENTER, curses.KEY_RIGHT, ord("l"), ord(" ")}
KEY_UP = {curses.KEY_UP, ord("k")}
KEY_DOWN = {curses.KEY_DOWN, ord("j"), 9}


class Item:
    def __init__(self, label, value=None, info="", desc="", color=None):
        self.label = label
        self.value = value      # None = judul/pemisah (tidak bisa dipilih)
        self.info = info        # teks kecil di kanan (status)
        self.desc = desc        # penjelasan, tampil di bawah saat item dipilih
        self.color = color      # warna info: good/bad/warn/dim


def header_status():
    ips = sh.ipv4s()
    ip = next((v[0].split("/")[0] for k, v in sorted(ips.items()) if v), "offline")
    t = sh.cpu_temp()
    temp = f" {t:.0f}C" if t else ""
    return f"{sh.hostname()} {ip}{temp} {time.strftime('%H:%M')}"


class UI:
    def __init__(self, scr):
        self.scr = scr
        self._sel = {}
        self._status = ""
        self._status_t = 0
        curses.curs_set(0)
        scr.keypad(True)
        self.C = {}
        if curses.has_colors():
            curses.start_color()
            try:
                curses.use_default_colors()
                bg = -1
            except curses.error:
                bg = curses.COLOR_BLACK
            pairs = {
                "head": (curses.COLOR_BLACK, curses.COLOR_CYAN),
                "sel": (curses.COLOR_BLACK, curses.COLOR_GREEN),
                "dim": (curses.COLOR_CYAN, bg),
                "good": (curses.COLOR_GREEN, bg),
                "bad": (curses.COLOR_RED, bg),
                "warn": (curses.COLOR_YELLOW, bg),
                "box": (curses.COLOR_WHITE, curses.COLOR_BLUE),
                "boxsel": (curses.COLOR_BLACK, curses.COLOR_CYAN),
                "boxhi": (curses.COLOR_YELLOW, curses.COLOR_BLUE),
                "title": (curses.COLOR_YELLOW, bg),
            }
            for i, (name, (fg, b)) in enumerate(pairs.items(), 1):
                curses.init_pair(i, fg, b)
                self.C[name] = curses.color_pair(i)
        for name in ("head", "sel", "boxsel"):
            self.C.setdefault(name, curses.A_REVERSE)
        for name in ("dim", "good", "bad", "warn", "box", "boxhi", "title"):
            self.C.setdefault(name, curses.A_NORMAL)
        self.C["title"] |= curses.A_BOLD

    # ---------- dasar ----------
    @property
    def size(self):
        return self.scr.getmaxyx()

    def put(self, win, y, x, text, attr=0, width=None):
        h, w = win.getmaxyx()
        if y < 0 or y >= h or x >= w:
            return
        maxw = w - x - (1 if y == h - 1 else 0)
        if width is not None:
            maxw = min(maxw, width)
        if maxw <= 0:
            return
        try:
            win.addnstr(y, x, text, maxw, attr)
        except curses.error:
            pass

    def frame(self, title, hint):
        h, w = self.size
        self.scr.erase()
        if time.time() - self._status_t > 4:
            self._status = header_status()
            self._status_t = time.time()
        left = f" PinguTerm > {title}"
        right = self._status + " "
        if len(left) + len(right) > w:
            right = time.strftime("%H:%M") + " "
        bar = left + " " * max(0, w - len(left) - len(right)) + right
        self.put(self.scr, 0, 0, bar.ljust(w), self.C["head"])
        self.put(self.scr, h - 1, 0, (" " + hint)[:w].ljust(w), self.C["head"])

    def _getkey(self, win=None, timeout=-1):
        win = win or self.scr
        win.keypad(True)
        win.timeout(timeout)
        self._ch = None
        try:
            k = win.get_wch()
        except curses.error:
            return None
        if isinstance(k, str):
            self._ch = k
            return ord(k) if len(k) == 1 else None
        return k

    # ---------- menu ----------
    def menu(self, title, build, hint=None, key=None):
        """Tampilkan daftar; kembalikan value item yang dipilih, atau None (kembali).
        build = list Item atau fungsi yang mengembalikan list Item."""
        key = key or title
        hint = hint or "Enter pilih  Esc kembali  j/k gerak  r segarkan"
        items = build() if callable(build) else build
        sel = self._sel.get(key, 0)
        top = 0
        jump = False
        while True:
            selectable = [i for i, it in enumerate(items) if it.value is not None]
            if selectable and sel not in selectable:
                sel = min(selectable, key=lambda i: abs(i - sel))
            h, w = self.size
            self.frame(title, hint)
            has_desc = any(it.desc for it in items)
            body_h = h - 2 - (2 if has_desc else 0)
            if sel < top:
                top = sel
            if sel >= top + body_h:
                top = sel - body_h + 1
            top = max(0, min(top, max(0, len(items) - body_h)))
            num = {}
            n = 0
            for i, it in enumerate(items):
                if it.value is not None:
                    n += 1
                    if n <= 9:
                        num[i] = n
            for row, i in enumerate(range(top, min(len(items), top + body_h))):
                it = items[i]
                y = 1 + row
                if it.value is None:
                    self.put(self.scr, y, 1, it.label, self.C["title"])
                    continue
                prefix = f"{num[i]} " if i in num else "  "
                info = it.info or ""
                label_w = w - 2 - len(prefix) - (len(info) + 2 if info else 0)
                label = it.label if len(it.label) <= label_w else it.label[: max(0, label_w - 1)] + "~"
                if i == sel:
                    self.put(self.scr, y, 0, " " * w, self.C["sel"])
                    self.put(self.scr, y, 1, prefix + label, self.C["sel"])
                    if info:
                        self.put(self.scr, y, w - len(info) - 1, info, self.C["sel"])
                else:
                    self.put(self.scr, y, 1, prefix, self.C["dim"])
                    self.put(self.scr, y, 1 + len(prefix), label)
                    if info:
                        self.put(self.scr, y, w - len(info) - 1, info, self.C.get(it.color or "dim"))
            if top > 0:
                self.put(self.scr, 1, w - 2, "^", self.C["dim"])
            if top + body_h < len(items):
                self.put(self.scr, body_h, w - 2, "v", self.C["dim"])
            if has_desc and 0 <= sel < len(items):
                self.put(self.scr, h - 3, 0, "-" * w, self.C["dim"])
                self.put(self.scr, h - 2, 1, items[sel].desc or "", self.C["dim"], w - 2)
            self.scr.refresh()
            if jump:  # dipilih lewat angka: sorotan sudah digambar, langsung kembali
                self._sel[key] = sel
                return items[sel].value

            k = self._getkey(timeout=5000)
            if k is None or k == curses.KEY_RESIZE:
                continue
            if k in KEY_UP or k in KEY_DOWN:
                d = -1 if k in KEY_UP else 1
                cand = [i for i in selectable if (i - sel) * d > 0]
                if cand:
                    sel = min(cand, key=lambda i: abs(i - sel))
            elif k == curses.KEY_PPAGE:
                sel = max([i for i in selectable if i <= sel - body_h] or selectable[:1] or [0])
            elif k == curses.KEY_NPAGE:
                sel = min([i for i in selectable if i >= sel + body_h] or selectable[-1:] or [0])
            elif k in (curses.KEY_HOME, ord("g")):
                sel = selectable[0] if selectable else 0
            elif k in (curses.KEY_END, ord("G")):
                sel = selectable[-1] if selectable else 0
            elif ord("1") <= k <= ord("9"):
                tgt = [i for i, n in num.items() if n == k - ord("0")]
                if tgt:
                    sel = tgt[0]
                    jump = True
            elif k == ord("r"):
                items = build() if callable(build) else build
            elif k in KEY_OK:
                if selectable:
                    self._sel[key] = sel
                    return items[sel].value
            elif k in KEY_BACK:
                self._sel[key] = sel
                return None

    def choose(self, title, options, current=None, desc=None, filterable=False):
        """options: list (value, label) -> value atau None."""
        if filterable:
            return self._choose_filter(title, options, current)
        items = []
        for v, lbl in options:
            items.append(Item(lbl, v, "<- sekarang" if v == current else "", desc or "", "good"))
        k = f"choose:{title}"
        if current is not None:
            for i, it in enumerate(items):
                if it.value == current:
                    self._sel[k] = i
        return self.menu(title, items, key=k)

    def _choose_filter(self, title, options, current=None):
        q = ""
        sel = 0
        top = 0
        while True:
            h, w = self.size
            ql = q.lower()
            flt = [(v, l) for v, l in options if ql in l.lower()]
            self.frame(title, "ketik untuk cari  Enter pilih  Esc kembali")
            self.put(self.scr, 1, 1, "Cari: " + q + "_", self.C["title"])
            body_h = h - 3
            sel = max(0, min(sel, len(flt) - 1))
            if sel < top:
                top = sel
            if sel >= top + body_h:
                top = sel - body_h + 1
            for row, (v, l) in enumerate(flt[top: top + body_h]):
                i = top + row
                attr = self.C["sel"] if i == sel else 0
                mark = "  <- sekarang" if v == current else ""
                self.put(self.scr, 2 + row, 0, (" " + l + mark).ljust(w), attr)
            if not flt:
                self.put(self.scr, 2, 1, "(tidak ada yang cocok)", self.C["dim"])
            self.scr.refresh()
            k = self._getkey()
            if k is None:
                continue
            if k == 27:
                return None
            if k in (10, 13, curses.KEY_ENTER):
                if flt:
                    return flt[sel][0]
            elif k == curses.KEY_UP:
                sel -= 1
            elif k == curses.KEY_DOWN:
                sel += 1
            elif k == curses.KEY_PPAGE:
                sel -= body_h
            elif k == curses.KEY_NPAGE:
                sel += body_h
            elif k in (curses.KEY_BACKSPACE, 127, 8):
                q = q[:-1]
                sel = top = 0
            elif self._ch and self._ch.isprintable():
                q += self._ch
                sel = top = 0

    # ---------- dialog ----------
    def _box(self, lines_needed, title, width=None):
        h, w = self.size
        bw = min(w - 2, max(width or 0, 30))
        bh = min(h - 2, lines_needed + 2)
        win = curses.newwin(bh, bw, max(0, (h - bh) // 2), max(0, (w - bw) // 2))
        win.bkgd(" ", self.C["box"])
        win.erase()
        win.box()
        if title:
            self.put(win, 0, 2, f" {title} "[: bw - 4], self.C["boxhi"] | curses.A_BOLD)
        return win, bh, bw

    def _wrap(self, text, width):
        out = []
        for para in str(text).split("\n"):
            out.extend(textwrap.wrap(para, width) or [""])
        return out

    def message(self, title, text, color=None):
        h, w = self.size
        bw = min(w - 2, max(36, min(64, max((len(l) for l in str(text).split("\n")), default=0) + 4)))
        lines = self._wrap(text, bw - 4)
        top = 0
        while True:
            win, bh, bw = self._box(len(lines) + 2, title, bw)
            view = bh - 4
            for i, ln in enumerate(lines[top: top + view]):
                self.put(win, 1 + i, 2, ln, self.C["box"])
            more = " (j/k gulir)" if len(lines) > view else ""
            self.put(win, bh - 2, 2, f"[ OK - Enter ]{more}", self.C["boxsel"])
            win.refresh()
            k = self._getkey(win)
            if k in KEY_UP and top > 0:
                top -= 1
            elif k in KEY_DOWN and top + view < len(lines):
                top += 1
            elif k is not None and k != curses.KEY_RESIZE and k not in KEY_UP and k not in KEY_DOWN:
                return

    def confirm(self, title, text, default=False):
        h, w = self.size
        bw = min(w - 2, 56)
        lines = self._wrap(text, bw - 4)
        yes = default
        while True:
            win, bh, bw = self._box(len(lines) + 2, title, bw)
            for i, ln in enumerate(lines[: bh - 4]):
                self.put(win, 1 + i, 2, ln, self.C["box"])
            self.put(win, bh - 2, 2, "[ Ya ]", self.C["boxsel"] if yes else self.C["box"])
            self.put(win, bh - 2, 10, "[ Tidak ]", self.C["box"] if yes else self.C["boxsel"])
            self.put(win, bh - 2, 21, "y/n", self.C["boxhi"])
            win.refresh()
            k = self._getkey(win)
            if k in (ord("y"), ord("Y")):
                return True
            if k in (ord("n"), ord("N"), 27):
                return False
            if k in (curses.KEY_LEFT, curses.KEY_RIGHT, 9, ord("h"), ord("l")):
                yes = not yes
            elif k in (10, 13, curses.KEY_ENTER):
                return yes

    def prompt(self, title, label, default="", secret=False):
        """Input satu baris. Kembalikan string, atau None kalau Esc."""
        h, w = self.size
        bw = min(w - 2, 60)
        lines = self._wrap(label, bw - 4)
        buf = list(default)
        pos = len(buf)
        show = not secret
        curses.curs_set(1)
        try:
            while True:
                win, bh, bw = self._box(len(lines) + 4, title, bw)
                for i, ln in enumerate(lines[: bh - 6]):
                    self.put(win, 1 + i, 2, ln, self.C["box"])
                fw = bw - 4
                txt = "".join(buf) if show else "*" * len(buf)
                off = max(0, pos - fw + 1)
                y = bh - 4
                self.put(win, y, 2, txt[off: off + fw].ljust(fw), self.C["boxsel"])
                hint = "Enter simpan  Esc batal" + ("  Tab lihat" if secret else "")
                self.put(win, bh - 2, 2, hint, self.C["boxhi"])
                win.move(y, 2 + pos - off)
                win.refresh()
                k = self._getkey(win)
                if k is None or k == curses.KEY_RESIZE:
                    continue
                if k == 27:
                    return None
                if k in (10, 13, curses.KEY_ENTER):
                    return "".join(buf)
                if k == 9 and secret:
                    show = not show
                elif k in (curses.KEY_BACKSPACE, 127, 8):
                    if pos > 0:
                        del buf[pos - 1]
                        pos -= 1
                elif k == curses.KEY_DC:
                    if pos < len(buf):
                        del buf[pos]
                elif k == curses.KEY_LEFT:
                    pos = max(0, pos - 1)
                elif k == curses.KEY_RIGHT:
                    pos = min(len(buf), pos + 1)
                elif k in (curses.KEY_HOME, 1):
                    pos = 0
                elif k in (curses.KEY_END, 5):
                    pos = len(buf)
                elif k == 21:  # Ctrl-U
                    buf, pos = [], 0
                elif self._ch and self._ch.isprintable():
                    buf.insert(pos, self._ch)
                    pos += 1
        finally:
            curses.curs_set(0)

    def busy(self, text, title="Tunggu"):
        win, bh, bw = self._box(3, title, min(self.size[1] - 2, len(text) + 6))
        self.put(win, 2, 2, text, self.C["box"])
        win.refresh()

    def progress(self, title, text, seconds):
        """Tunggu `seconds` detik sambil menampilkan hitung mundur (Esc = berhenti)."""
        end = time.time() + seconds
        while True:
            left = end - time.time()
            if left <= 0:
                return True
            n = int(seconds - left)
            win, bh, bw = self._box(4, title, 44)
            self.put(win, 1, 2, text, self.C["box"])
            barw = bw - 4
            fill = int(barw * (seconds - left) / seconds)
            self.put(win, 3, 2, "#" * fill + "." * (barw - fill), self.C["boxhi"])
            self.put(win, 4, 2, f"{n}/{seconds} detik   Esc = stop", self.C["box"])
            win.refresh()
            k = self._getkey(win, timeout=500)
            if k == 27:
                return False

    def stream(self, title, cmd, watch=None, done_text="Selesai."):
        """Jalankan perintah & tampilkan outputnya langsung (log bergulir).
        watch(line) boleh mengembalikan teks untuk disorot di baris atas."""
        h, w = self.size
        p = subprocess.Popen(cmd, shell=isinstance(cmd, str), stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        log, banner, buf = [], "", b""
        os.set_blocking(p.stdout.fileno(), False)
        rc = None
        while True:
            r, _, _ = select.select([p.stdout], [], [], 0.3)
            if r:
                chunk = p.stdout.read() or b""
                buf += chunk
                while b"\n" in buf or b"\r" in buf:
                    i = min(x for x in (buf.find(b"\n"), buf.find(b"\r")) if x >= 0)
                    line = sh.ANSI.sub("", buf[:i].decode(errors="replace"))
                    buf = buf[i + 1:]
                    if line.strip():
                        log.append(line)
                        if watch:
                            banner = watch(line) or banner
                if not chunk and p.poll() is not None:
                    rc = p.wait()
            elif p.poll() is not None and not r:
                rc = p.wait()
            self._draw_log(title, log, banner, "jalan... (Ctrl-C = batal)" if rc is None else
                           (f"{done_text} (kode {rc})  - tekan tombol" if rc else f"{done_text} - tekan tombol"),
                           rc)
            if rc is not None:
                if buf.strip():
                    log.append(buf.decode(errors="replace"))
                self._getkey()
                return rc, log
            self.scr.timeout(0)
            try:
                k = self.scr.getch()
            except KeyboardInterrupt:
                k = 3
            if k == 3:
                p.terminate()

    def _draw_log(self, title, log, banner, status, rc):
        h, w = self.size
        self.frame(title, status)
        y0 = 1
        if banner:
            self.put(self.scr, 1, 0, (" " + banner).ljust(w), self.C["boxsel"] | curses.A_BOLD)
            y0 = 2
        lines = []
        for ln in log:
            lines.extend(textwrap.wrap(ln, w - 1) or [""])
        view = h - 1 - y0
        for i, ln in enumerate(lines[-view:]):
            self.put(self.scr, y0 + i, 0, ln)
        if rc is not None:
            self.put(self.scr, h - 1, 0, (" " + status).ljust(w), self.C["sel"] if rc == 0 else self.C["head"])
        self.scr.refresh()

    def textview(self, title, text):
        top = 0
        while True:
            h, w = self.size
            lines = []
            for ln in str(text).split("\n"):
                lines.extend(textwrap.wrap(ln, w - 1, replace_whitespace=False, drop_whitespace=False) or [""])
            self.frame(title, "j/k PgUp/PgDn gulir  Esc kembali")
            view = h - 2
            top = max(0, min(top, len(lines) - view))
            for i, ln in enumerate(lines[top: top + view]):
                self.put(self.scr, 1 + i, 0, ln)
            self.scr.refresh()
            k = self._getkey()
            if k in KEY_UP:
                top -= 1
            elif k in KEY_DOWN:
                top += 1
            elif k == curses.KEY_PPAGE:
                top -= view
            elif k in (curses.KEY_NPAGE, ord(" ")):
                top += view
            elif k in KEY_BACK or k in (10, 13):
                return

    def external(self, cmd, pause=True):
        """Keluar dari TUI sebentar, jalankan perintah interaktif di terminal biasa."""
        curses.def_prog_mode()
        curses.endwin()
        print("\033[2J\033[H", end="", flush=True)
        try:
            rc = subprocess.call(cmd, shell=isinstance(cmd, str))
        except KeyboardInterrupt:
            rc = 130
        if pause:
            try:
                input(f"\n[kode {rc}] Tekan Enter untuk kembali ke pinguterm...")
            except (EOFError, KeyboardInterrupt):
                pass
        curses.reset_prog_mode()
        self.scr.clear()
        self.scr.refresh()
        return rc
