"""Helper kecil untuk menjalankan perintah & baca/tulis file sistem."""
import os
import re
import shutil
import subprocess

ANSI = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]|\x01|\x02|\r")
CONF_DIR = "/etc/pinguterm"


def run(cmd, timeout=30, input=None):
    """Jalankan perintah, kembalikan (rc, output gabungan stdout+stderr)."""
    try:
        p = subprocess.run(
            cmd, shell=isinstance(cmd, str), input=input, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout,
        )
        return p.returncode, ANSI.sub("", p.stdout or "")
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode(errors="replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        return 124, ANSI.sub("", out) + "\n(timeout)"
    except FileNotFoundError as e:
        return 127, str(e)


def out(cmd, timeout=30):
    return run(cmd, timeout)[1].strip()


def ok(cmd, timeout=30):
    return run(cmd, timeout)[0] == 0


def have(prog):
    return shutil.which(prog) is not None


def read(path, default=""):
    try:
        with open(path) as f:
            return f.read()
    except OSError:
        return default


def write(path, content, mode=None):
    tmp = path + ".tmp-pinguterm"
    with open(tmp, "w") as f:
        f.write(content)
    if mode is not None:
        os.chmod(tmp, mode)
    elif os.path.exists(path):
        os.chmod(tmp, os.stat(path).st_mode & 0o7777)
    os.replace(tmp, path)


def backup_once(path):
    """Salin file ke <path>.bak-pinguterm sekali saja (backup asli)."""
    bak = path + ".bak-pinguterm"
    if os.path.exists(path) and not os.path.exists(bak):
        shutil.copy2(path, bak)


def kv_file(path):
    """Baca file gaya KEY=value (shell)."""
    d = {}
    for line in read(path).splitlines():
        m = re.match(r'\s*([A-Za-z_][A-Za-z0-9_]*)=(.*)$', line)
        if m:
            d[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return d


def kv_set(path, key, value, quote=True):
    """Ganti / tambah KEY=value di file gaya shell."""
    val = f'"{value}"' if quote else str(value)
    lines = read(path).splitlines()
    done = False
    for i, line in enumerate(lines):
        if re.match(rf"\s*{re.escape(key)}=", line):
            lines[i] = f"{key}={val}"
            done = True
    if not done:
        lines.append(f"{key}={val}")
    backup_once(path)
    write(path, "\n".join(lines) + "\n")


def conf_get(key, default=None):
    return kv_file(os.path.join(CONF_DIR, "pinguterm.conf")).get(key, default)


def conf_set(key, value):
    os.makedirs(CONF_DIR, exist_ok=True)
    path = os.path.join(CONF_DIR, "pinguterm.conf")
    if not os.path.exists(path):
        write(path, "# Pengaturan PinguTerm (ditulis oleh perintah pinguterm)\n", 0o644)
    kv_set(path, key, value)


def hostname():
    return read("/etc/hostname").strip() or out("hostname")


def ipv4s():
    """{iface: [ip/prefix,...]} untuk semua interface selain lo."""
    import json
    res = {}
    try:
        for it in json.loads(out(["ip", "-j", "addr"]) or "[]"):
            if it.get("ifname") == "lo":
                continue
            res[it["ifname"]] = [f'{a["local"]}/{a["prefixlen"]}' for a in it.get("addr_info", [])
                                 if a.get("family") == "inet"]
    except ValueError:
        pass
    return res


def cpu_temp():
    temps = []
    for z in sorted(os.listdir("/sys/class/thermal")) if os.path.isdir("/sys/class/thermal") else []:
        t = read(f"/sys/class/thermal/{z}/temp").strip()
        if t.isdigit():
            temps.append(int(t) / 1000)
    return max(temps) if temps else None


def sysfs(path, value):
    """Tulis langsung (sysfs/procfs tidak bisa lewat file sementara)."""
    with open(path, "w") as f:
        f.write(str(value))
