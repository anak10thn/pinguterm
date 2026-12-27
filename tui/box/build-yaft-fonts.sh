#!/bin/sh
# Build varian yaft untuk tiap ukuran huruf Terminus (font dikompilasi ke dalam biner yaft).
# Hasil: /usr/local/lib/pinguterm/yaft/yaft-ter-uNN{n,b}
set -e
SRC=${YAFT_SRC:-/root/pinguterm/yaft}
OUT=/usr/local/lib/pinguterm/yaft
PCF=/usr/share/fonts/X11/misc
[ -f "$SRC/yaft.c" ] || { echo "source yaft tidak ada di $SRC"; exit 1; }
command -v pcf2bdf >/dev/null || apt-get install -y pcf2bdf
mkdir -p "$OUT"
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
cp -r "$SRC"/. "$W/src"
cd "$W/src"
[ -x mkfont_bdf ] || make mkfont_bdf
# Patch PinguTerm: yaft menjawab semua query DA (CSI c, CSI > c, CSI = c) dengan "ESC[?6c".
# tmux mengirim DA2/DA3 -> jawaban format DA1 tidak dikenali dan bocor jadi ketikan ("6c").
python3 - <<'PY'
p = "ctrlseq/csi.h"
s = open(p).read()
old = """	(void) parm;
	ewrite(term->fd, "\\033[?6c", 5); /* "I am a VT102" */"""
new = """	(void) parm;
	if (term->esc.buf[1] == '>') {        /* DA2 (pinguterm patch) */
		ewrite(term->fd, "\\033[>0;0;0c", 9);
		return;
	}
	if (term->esc.buf[1] == '=')          /* DA3: abaikan */
		return;
	ewrite(term->fd, "\\033[?6c", 5); /* "I am a VT102" */"""
if "pinguterm patch" not in s:
    assert old in s, "patch DA yaft tidak cocok"
    open(p, "w").write(s.replace(old, new))
PY
for sz in 12 14 16 18 20 24; do
  for wt in n b; do
    f="$PCF/ter-u${sz}${wt}_unicode.pcf.gz"
    [ -f "$f" ] || { echo "lewati $f (tidak ada)"; continue; }
    pcf2bdf -o "$W/font.bdf" "$f"
    ./mkfont_bdf table/alias "$W/font.bdf" > glyph.h
    gcc -o "$OUT/yaft-ter-u${sz}${wt}" yaft.c -std=c99 -pedantic -O3 -s -pipe
    echo "ok yaft-ter-u${sz}${wt}"
  done
done
echo da2b > "$OUT/.stamp"
