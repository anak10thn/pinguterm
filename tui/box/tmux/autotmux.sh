# PinguTerm: di layar LCD (yaft), langsung masuk tmux session "lcd".
# Dari SSH bisa ikut lihat/ketik di sesi yang sama: tmux attach -t lcd
# Matikan: touch /etc/pinguterm-no-tmux   (atau lewat pinguterm > Tampilan)
if [ -n "$YAFT" ] && [ -z "$TMUX" ] && [ ! -e /etc/pinguterm-no-tmux ] && command -v tmux >/dev/null; then
    exec tmux new-session -A -s lcd
fi
