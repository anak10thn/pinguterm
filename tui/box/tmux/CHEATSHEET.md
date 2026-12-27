# tmux Cheat Sheet – PinguTerm  (q = keluar)

Prefix = Ctrl+Q   (sama dengan Termux courbet)

## Ala desktop
  Start menu ............................ Ctrl+Q Spasi   / klik ≡ kiri bawah
  Pengaturan (pinguterm) ................ Ctrl+Q g       / klik indikator kanan bawah
  Task manager (htop) ................... Ctrl+Q t
  Cheat sheet ini ....................... Ctrl+Q ?

  Status bar kanan:  cpu % │ suhu │ ♪ volume │ ● Bluetooth + baterai │ WiFi ▂▄▆█ │ bat │ jam
  (bat muncul kalau ada sensor baterai; belum ada di hardware sekarang)

## Pane
  Pindah pane (tanpa prefix) ............ Shift+Panah
  Pindah pane ........................... Ctrl+Q h / j / k / l
  Split kanan / bawah ................... Ctrl+Q v / s
  Resize (bisa diulang) ................. Ctrl+Q H / J / K / L
  Zoom fullscreen pane .................. Ctrl+Q z
  Toggle pane terakhir .................. Ctrl+Q o
  Tukar posisi pane ..................... Ctrl+Q > / <
  Tutup pane ............................ Ctrl+Q x

## Window
  Window baru (ikut folder) ............. Ctrl+Q c
  Prev / next window .................... Alt+Kiri / Alt+Kanan
  Window ke-N ........................... Alt+1 .. Alt+9
  Toggle 2 window terakhir .............. Ctrl+Q Tab
  Next window ........................... Ctrl+Q n
  Tutup window .......................... Ctrl+Q &

## Session
  Pilih / pindah session ................ Ctrl+Q S
  Detach ................................ Ctrl+Q d
  Sesi LCD dari SSH ..................... tmux attach -t lcd
  List session .......................... tmux ls

## Copy / paste
  Masuk copy mode (tombol vim) .......... F2
  Mulai seleksi / salin ................. v / y
  Keluar copy mode ...................... q / Esc
  Paste ................................. Ctrl+Q p
  Pilih dari riwayat salinan ............ Ctrl+Q P
  (lewat SSH, y juga masuk clipboard komputer via OSC 52)

## Lain-lain
  Reload config ......................... Ctrl+Q r
  Lihat nomor pane ...................... Ctrl+Q q
  Perintah tmux ......................... Ctrl+Q :
  Pindah console (VT) ................... Ctrl+Alt+F1..F6
  tmux otomatis di LCD on/off ........... pinguterm > Tampilan
