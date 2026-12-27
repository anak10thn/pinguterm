# PinguTerm – log pengembangan (Bahasa Indonesia)

Catatan kronologis semua prototipe, pengukuran, dan keputusan desain. Dokumentasi rapi ada di [README](../README.md). Path di bawah relatif ke root repo kecuali disebut lain.

## Hardware (status 2026-12-11)
| Komponen | Status | Catatan |
|---|---|---|
| Orange Pi Zero 3 (H618) | ✅ punya | RAM 4 GB |
| LCD 3.5" | ✅ punya | "3.5 inch LCD UNO module" = shield Arduino UNO, 8-bit paralel (bukan SPI/HDMI), 480×320, touch resistif. Mirip "LCD TFT Shield 3.5 Inch 480x320 for Arduino Uno Mega with Touchscreen – AIFRobotic". Chip controller belum dicek (biasanya ILI9486/ILI9488/ST7796S, gaya MCUFRIEND) |
| Baterai | ✅ punya | LiPo 1S 3.7 V (sejenis PocketTerm, kapasitas belum dicatat) + ada juga pack 7.4 V (2S) |
| Keyboard | ❌ belum (TR-MWK dari deck HP bisa dipinjam untuk prototipe) | lihat research/03 |
| Charger/boost board | ? | lihat research/03 |

## Isi folder
- `research/01-pocketterm35.md` – desain referensi PocketTerm35 (BOM, ukuran, software, alternatif)
- `research/02-orangepi-zero3-lcd.md` – Orange Pi Zero 3 + LCD 3.5": dimensi, OS, driver
- `research/03-keyboard-power.md` – pilihan keyboard + baterai/power
- `wiring.md` – skema kabel baterai → IP5306 → Zero 3 → LCD, daftar belanja
- `wiring.html` – diagram kabel interaktif: (1) daya baterai → charger → saklar → Zero 3 + checklist 11 langkah, (2) data Zero 3 → LCD (sorot kabel, checklist, overlay siap salin)
- `tui/` – source TUI pengaturan `pinguterm` (Python curses) + skrip install/deploy
- `research/00-ringkasan.md` – kesimpulan & rekomendasi (dibuat setelah 01–03 selesai)

## Prototipe v0 (2026-12-11) – `pinguterm_7in_proto.scad`
Arah baru dari user: **LCD 7"** (bukan 3.5" UNO), Zero 3 di belakang LCD, keyboard TR-MWK/Rii X1, baterai **9V rechargeable**.
- Bentuk lipat seperti deck HP (engsel & outline keyboard sama dengan `../xiaomi11lite_deck_v2.2.scad`).
- LCD dari `ref/lcd7_dummy.stl` (Desktop `Screen+(1)_stls.zip`): badan 165×100×9, kuping 13×9×1 di 4 sudut (tinggi total 126), papan driver 65×20×6 di belakang satu ujung. Area tampil 155×87 = asumsi.
- Ukuran: **169.6 × 130.6 mm**, tertutup **50.4 mm** (base 19.3 + tutup 31.1). Varian `zero3_in="base"` → 39.3 mm.
- Base: kantong keyboard di depan, ruang 2× baterai 9V (48.5×26.5×17.5) + step-down 9V→5V di belakang, tutup pelat `cover`, lubang USB-C/saklar di kiri, celah kabel ke tutup di engsel.
- Tutup: kantong LCD + bibir 1.5, standoff Zero 3 di punggung, port Zero 3 di dinding kanan, ventilasi.
- Preview: `preview/1_depan.png`, `2_belakang.png`, `3_tertutup.png`, `4_dalam_tutup.png`, `5_varian_zero3_di_base.png`.
- Catatan 9V: Li-ion USB 9V umumnya ±5–9 Wh/buah → ±1 jam per baterai pada beban ±5 W (LCD 7" + Zero 3). Belum diukur.

## Prototipe v0.1 (2026-12-11, revisi dari user)
- LCD 7" terasa berat → **Zero 3 pindah ke base** (`zero3_in="base"`), tutup cuma LCD (19 mm) → tidak jungkir.
- Baterai 9V diganti **2× 18650 di holder milik user** (1S2P) + **IP5306** (charger USB-C + boost 5V). Holder diasumsikan 77×41×21 [UKUR]. 4 sel tidak muat tanpa memperdalam/menebalkan base.
- Tata letak base (belakang keyboard): Zero 3 **kiri** (port keluar dinding kiri) | sekat 1.6 mm | baterai + IP5306 **kanan** (USB-C charger + saklar di dinding kanan).
- Kabel **micro-HDMI → HDMI LCD**: celah 22 mm di engsel kiri (x 20–42) untuk kabel HDMI pita FPC (adaptor micro-HDMI siku + pita 20 cm + adaptor HDMI), juga dilewati kabel daya USB LCD. Papan driver LCD ada di ujung kiri tutup → jalur pendek.
- Ukuran: 169.6 × 130.6, tertutup **41.8 mm** (base 22.8 + tutup 19).
- Preview: `preview/1_depan.png`, `2_dalam_base.png`, `3_tertutup.png`, `4_belakang.png`, `5_kiri_port.png`.
- **Daya LCD = micro-USB 5V** (info user). Kabel micro-USB siku lewat celah engsel kiri bareng pita HDMI.
  - Kalau LCD **touch**: micro-USB itu juga jalur data touch → colok ke USB Zero 3 (USB-A atau USB di header 13-pin), bukan ke IP5306.
  - Kalau tanpa touch: ambil 5V dari output IP5306. Total beban Zero 3 (±1–1.5 A puncak) + LCD 7" (±0.4–0.6 A) ≈ 2 A → IP5306 (2.4 A) mepet; lebih aman **IP5310 (3.1 A)**. Belum diukur.

## Prototipe 3.5" (2026-12-11) – `pinguterm_35_proto.scad` (`version = "A"` / `"B"`)
LCD TFT shield UNO 3.5" dan Zero 3 **bersebelahan** (LCD kiri, Zero 3 kanan, port keluar dinding kanan). Keyboard TR-MWK, 2×18650 + IP5306.
- **A – lipat:** tutup = LCD + Zero 3 (kabel LCD↔Zero 3 pendek, di dalam tutup; engsel cuma dilewati kabel 5V), base = keyboard + baterai. **165 × 114 mm, tertutup 44.9** (base 22.8 + tutup 22.1).
- **B – slab ala PocketTerm:** satu badan, atas LCD + Zero 3 (ventilasi), bawah keyboard, baterai di bawah keyboard, pelat bawah terpisah. **165 × 129 × 34.4 mm** (PocketTerm 168.5 × 93.5 × 37).
- Asumsi [UKUR]: tebal shield = kaca 3.7 + PCB 1.6 + 12 ruang pin/kabel di belakang; posisi area tampil di PCB; holder 77×41×21.
- Preview: `preview/35_A_1_depan.png`, `35_A_2_dalam_tutup.png`, `35_A_3_tertutup.png`, `35_B_1_depan.png`, `35_B_2_dalam.png`.

## Power final (2026-12-11): 2× 18650 3.7 V 2500 mAh, paralel (1S2P)
- Energi 2 × 2.5 Ah × 3.7 V = 18.5 Wh; terpakai ±15.5 Wh (efisiensi boost ±85%). Perkiraan, belum diukur.
- Runtime 3.5" (LCD ±0.5–0.75 W): ringan ±1.5–2 W → **8–10 jam**, normal ±2.5 W → **±6 jam**, berat ±4 W → **±4 jam**. Dengan LCD 7" (+±2–2.5 W): ±3.5–4.5 jam.
- Modul: holder 2×18650 (paralel), sel sama merek/kapasitas + disamakan tegangannya dulu, sel ber-proteksi atau BMS 1S ≥3 A, IP5306 USB-C (IP5310 untuk 7"), saklar geser di jalur 5V (≥2 A), elco 470–1000 µF 10 V di output 5V, kabel AWG 20–22, polyfuse 3 A (opsional), heatsink Zero 3. 5V masuk Zero 3 via USB-C pendek atau pin 5V/GND header (pin 2/4 + 6).

## STL versi B (v0, 2026-12-11) – dipilih user
- `stl/pinguterm35_B_body.stl` – badan, sudah terbalik (muka di bed). 165 × 129.3 × 34.9 mm. **Support: from build plate only** (rak keyboard 155 mm menjembatani kantong keyboard).
- `stl/pinguterm35_B_bottom.stl` – pelat bawah 1.2 mm + 4 tiang penahan LCD + ventilasi Zero 3; 4× sekrup M3 (self-tap ke boss Ø2.5, kepala countersunk).
- Tambahan v0: boss sekrup pojok (tinggi 12), rangka posisi LCD (3 mm) di balik kulit atas, kelonggaran baterai +0.5 (B_T 34.9).
- Masih asumsi [UKUR]: tebal shield LCD + pin (17.3), posisi area tampil, holder 77×41×21, posisi port IP5306 (dinding kiri) & port keyboard (dinding kanan). → cetak tes dulu sebelum final.
- Charge sambil jalan: colok charger ke USB-C **IP5306** (dinding kiri), JANGAN ke USB-C Zero 3 (bentrok dengan output 5V IP5306).

## Versi T – slab TIPIS (v1, 2026-12-11) ← versi aktif
- Baris: keyboard (depan) | LCD + Zero 3 | baterai 2×18650 + IP5306 (belakang). Tidak ada tumpukan → tebal = komponen tertinggi.
- **165 × 173.3 × 24.2 mm** dengan holder 2×18650 milik user (versi B: 35 mm). Opsi `bat_layout="inline"` (2 sel sejajar ujung-ke-ujung / 2 holder 1-sel): **165 × 153.3 × 23.7**.
- Keyboard ditopang 3 rusuk di pelat bawah → badan dicetak **tanpa support** (muka di bed).
- USB-C charger + saklar di dinding kiri (baris baterai), port Zero 3 + port keyboard di kanan. Sekat baterai|elektronik dengan celah kabel 20 mm.
- STL: `stl/pinguterm35_T_body.stl`, `stl/pinguterm35_T_bottom.stl` (4× M3 countersunk). Preview `preview/35_T_*.png`.
- Penentu tebal sekarang: holder 21 mm / sel 18.6, Zero 3 (RJ45 13.8 + standoff), LCD + pin 17.3. Lebih tipis lagi (±18–19 mm) hanya kalau RJ45/USB-A Zero 3 dilepas dan sel 18650 diganti LiPo pipih.

## Versi P – slab tipis + LiPo pipih (v2, 2026-12-11) ← versi aktif
- Baterai user ternyata **LiPo pouch 55 × 35 × 10 mm** (3.7 V), bukan 18650. Default 2 buah paralel di BAWAH keyboard (di antara 2 rusuk pelat bawah), IP5306 di kiri bawah keyboard.
- v1: **165 × 129.3 × 23.0 mm**, v2: 23.8 mm (versi T 165 × 173 × 24.2). Badan tanpa support.
- Penentu tebal: baterai 10 + keyboard 10 + lantai/kelonggaran. Tanpa baterai di bawah keyboard, batasnya Zero 3 (21.8 mm).
- Catatan kapasitas: pouch 55×35×10 biasanya ±2000–2500 mAh (bukan 5000; sel PocketTerm 5000 mAh ±67×55×12). Cek label.
- STL: `stl/pinguterm35_P_body.stl`, `stl/pinguterm35_P_bottom.stl`. Preview `preview/35_P_*.png`.
- LCD dijepit: 4 klip snap-fit di sisi panjang (di luar area pin header), kait 0.6 mm, lidah 1.2 × 8 mm. LCD ditekan masuk dari belakang. Tiang di pelat bawah tetap ada sebagai cadangan (boleh dipotong). Preview `preview/35_P_5_klip_lcd.png`.

### Revisi P v2 (2026-12-11, setelah cetak pertama)
Hasil cetak pertama (foto user): klip LCD oke, tapi
1. **Zero 3 salah putar 90°** → port menghadap ke keyboard. Sekarang sisi port 55 mm menghadap **dinding kanan** (USB-C power, micro-HDMI, LAN keluar samping). Header 26-pin di sisi atas (jauh dari keyboard), pin menghadap ke bawah, jadi kabel Dupont lurus tidak muat; pakai kabel solder atau Dupont siku.
2. **Keyboard tidak pas**: v1 hanya punya kulit atas 1.5 mm + rusuk (tanpa dinding kantong), dan bibir kantong ada di sisi bed (elephant foot). Sekarang kantong berdinding 2 mm + bibir dalam 1.2 mm (tanpa lantai penuh supaya body tetap tanpa support; keyboard tetap ditopang 2 rusuk pelat bawah) dengan outline sama seperti `stl_xiaomi/base_v2.2.stl` (yang sudah pas), `P_kb_clr=0.15`, dan bibir dilebarkan 0.4 mm.
3. **Tutup bawah ringkih**: pelat 1.2 → **2.0 mm** + bingkai kaku keliling 2.5 mm. Boss sekrup sekarang duduk di atas pelat (v1 boss mulai z=0 dan bertabrakan dengan pelat).
4. **Modul charger** (IP5306 Type-C, foto user) punya dudukan pagar-U di pelat bawah, kiri, di bawah keyboard di antara rusuk baterai. Modul diukur user: **25 × 20 mm**, USB-C di tengah sisi 20 mm dan sedikit menonjol (`P_usbc_out=1.0` [UKUR]). USB-C keluar dinding kiri lewat lubang oval 12.5 × 6.5 mm (muat kepala kabel, colokan masuk penuh). Preview `preview/35_P_9_dudukan_charger.png`.
- Ukuran baru **165 × 129.3 × 23.8 mm**. Lebar kantong terukur di STL 59.3 mm (= 59 + 2×0.15). Cek tabrakan badan/pelat/komponen: kosong.
- Preview `preview/35_P_3_stl_body.png`, `35_P_6_dalam_v2.png`, `35_P_7_port_kanan.png`, `35_P_8_charger_kiri.png`.

### Revisi P v3 (2026-12-11, body saja – pelat bawah v2 tetap dipakai)
- LCD tidak masuk: PCB asli **86 × 57 mm** (bukan 85.5 × 55.7). Bingkai klip sekarang 86.6 × 57.6. Jendela layar **75 × 53**: tepi 2 mm di 3 sisi, 9 mm di sisi kanan (dilihat dari depan) – ukuran user.
- Keyboard masih sedikit longgar dengan `P_kb_clr=0.15` → sekarang **0** (sama dengan base_v2.2). Lebar kantong terukur di STL 59.0 mm.
- `P_row=55.7` dikunci supaya pelat bawah identik (sudah dicek: volume & bounds sama). Cek tabrakan body/pelat/LCD/Zero 3/keyboard: kosong.

## Status software (2026-12-11)
- Orange Pi Zero 3 (akses lewat SSH root, IP/hostname di catatan lokal `NOTES.local.md`): Armbian 26.2 trixie, kernel 6.18.18-current-sunxi64.
- **LCD jalan**: controller **ILI9486** (tes `/dev/urandom` → bintik warna-warni). Overlay `/root/pinguterm/uno-tft.dts` (isi = `wiring.html`), dipasang via `armbian-add-overlay` → `user_overlays=uno-tft` di `/boot/armbianEnv.txt` (backup `armbianEnv.txt.bak-pinguterm`). `/dev/fb0` 480×320 16 bpp, fps 31, console tty1 di LCD.
- **Driver cepat `fb_ili9486f`** (2026-12-12): fbtft bawaan bit-bang per bit = **391 kB/s** (layar penuh ±0.8 s, berbayang). Driver sendiri menulis D0–D7 sekaligus ke register data port H (PH2–PH9 berurutan) + toggle /WR (PC8) lewat `ioremap(0x0300B000)` = **±3.2 MB/s** (layar penuh ±0.1 s, ±10 fps). Source `/root/pinguterm/fastdrv/` (salinan `fb_ili9486.c` + `write_fast`), modul di `/lib/modules/6.18.18-current-sunxi64/extra/`. Dibuild dari source vanilla 6.18.18 + `/proc/config.gz` (header Armbian yang cocok tidak ada di repo; kernel tanpa MODVERSIONS/MODULE_SIG). **Kalau kernel di-upgrade, modul harus dibuild ulang.**
  - Overlay sekarang `compatible = "pinguterm,ili9486f"`, `fps = <60>`. Cadangan driver lama: `/root/pinguterm/uno-tft-slow.dts`.
  - **Layar aktif 2026-12-26: HDMI 800×480 (LCD 5" Waveshare) = `fb0` (yaft jalan di sini), LCD UNO = `fb1`.** Layar mati otomatis: menu Tampilan → "Layar mati otomatis" (`SCREEN_SLEEP=5` menit, `pinguterm-sleep.service`, lihat `tui/README.md`). Blank HDMI = DPMS off; apakah backlight Waveshare ikut padam [UKUR].
  - **Percobaan rotasi 180° (2026-12-25) – DIBATALKAN:** `rotate=<270>` + `extraargs=fbcon=map:1` bikin LCD tidak tampil → dikembalikan ke `rotate=<90>` dan armbianEnv asli (backup `*.bak-rot90`, `armbianEnv.txt.bak-fbcon` masih ada). User memilih cetak casing baru (LCD dipasang terbalik) daripada rotasi software. Catatan: dmesg menunjukkan sun4i-drm (HDMI) = `fb0`, LCD = `fb1`.
  - Parameter `wr_hold` (sysfs `/sys/module/fb_ili9486f/parameters/wr_hold`) untuk memperlambat /WR kalau gambar rusak.
  - Kedip kursor fbcon dimatikan (`/etc/tmpfiles.d/pinguterm-fbcon.conf`) – tiap kedip memicu update layar.
  - Batas fisik bus 8-bit GPIO ±3 MB/s. Lebih cepat lagi = LCD SPI (±6 MB/s) atau LCD HDMI.
- Font console **Terminus 6x12 → 80×26** (`/etc/default/console-setup`, backup `.bak-pinguterm`; awalnya 8x16 = 60×20). Lebih kecil lagi tidak ada di Terminus; opsi lain huruf 8x8 = 60×40.
- **Keyboard Bluetooth "A8"** (BLE HID: keyboard + consumer control + mouse/touchpad) sudah paired, bonded, trusted (2026-12-12). Muncul di `/proc/bus/input/devices`. Trusted → otomatis tersambung lagi setelah reboot.
- **Keyboard Bluetooth "M7"** (2026-12-26): paired, bonded, trusted, muncul sebagai "M7 Keyboard" (event1). Alamat BLE berubah tiap reset pairing (alamat terakhir di catatan lokal). Pairing butuh konfirmasi kode ("User Confirm") → agent `KeyboardDisplay` + jawab `yes`; agent `NoInputNoOutput` gagal (AuthenticationTimeout). Skrip bantu `/root/btpair-m7.sh` (cari otomatis perangkat bernama M7).
- **Gambar di terminal (2026-12-12)**: terminal framebuffer **yaft** (build dari github uobikiemukot/yaft, font Terminus 6x12 → 80×26, 256 warna, sixel) di `/usr/local/bin/yaft`, terminfo `yaft-256color`. Otomatis jalan saat login di tty1 (`/etc/profile.d/zz-pinguterm-yaft.sh`; matikan dengan `touch /etc/pinguterm-no-yaft`). Perintah `lihat gambar.jpg` (chafa sixel). Terpasang juga `fbi` (gambar layar penuh), `img2sixel`.
- **TUI pengaturan `pinguterm`** (2026-12-12): source di `tui/` (lihat `tui/README.md`), deploy `tui/deploy.sh`. Menu: Tampilan (ukuran huruf = varian yaft per ukuran Terminus, rotasi, driver), Jaringan/WiFi (netplan), Bluetooth, Suara, Keyboard, Waktu, Daya/CPU, Sistem. Teruji via SSH (tmux 80×26 & 40×13) dan di LCD (screenshot `/dev/fb0`).
  - **WiFi (2026-12-12, sudah jalan):** router rumah pakai band steering. Zero 3 sempat tersambung di 2.4 GHz, lalu router mengirim BTM "pindah ke 5 GHz". Di 5 GHz (ch 149) asosiasi selalu gagal (auth timeout / status 1), setelah itu driver `sprdwl_ng` macet ("Association request to the driver failed") sampai modulnya di-reload. Solusi: pinguterm tidak lagi lewat netplan, tapi menulis `wpa_supplicant-wlan0.conf` sendiri dengan `disable_btm=1`, band **2.4 GHz saja** (`freq_list`, default per jaringan), dan WPA2-PSK. Hasilnya tersambung, dapat IP, ping OK. Netplan WiFi lama → `*.off-pinguterm`. Menu Jaringan punya "Reset driver WiFi" (rmmod/modprobe `sprdwl_ng`).
  - **tmux ala desktop** (2026-12-12): config tmux pribadi + status bar (cpu, suhu, volume, BT + baterai keyboard, WiFi, jam), start menu, popup pengaturan, cheat sheet. Di LCD otomatis masuk tmux `lcd`. **Baterai sistem belum bisa tampil**: hardware tidak punya fuel gauge/ADC (`/sys/class/power_supply` kosong); perlu modul seperti INA219/ADS1115 (I2C) atau IP5306 versi I2C, lalu tulis persen ke `/run/pinguterm-battery`.
  - Kernel belum di-hold → sebaiknya kunci (menu Sistem > Kunci versi kernel) supaya modul `fb_ili9486f` tidak rusak saat apt upgrade.

## PinguTerm v2 (2026-12-20, layout diubah 2026-12-25) – LCD 5" HDMI + keyboard M7
File: `pinguterm_v2.scad` → `stl-v2/<board>/pinguterm_v2_<board>_{body,bottom,clamp}.stl` (board: `opiz3` Zero 3, `opiz3w` Zero 3W, `rpi5` Raspberry Pi 5, `opi4pro` Orange Pi 4 Pro; pilih `-D 'board="..."'`, 2026-12-26) (**semua ukuran & lubang: [`stl-v2/README.md`](../stl-v2/README.md)**), preview `preview/v2_1_depan.png`, `v2_2_dalam.png`, `v2_3_atas_port.png`, `v2_4_bawah.png`, `v2_5_bawah_luar.png`.
Render: `openscad --backend=manifold -D 'part="body"' -o stl-v2/pinguterm_v2_body.stl pinguterm_v2.scad` (part: body | bottom | clamp | assembly | inside).
- Ukuran **150 × 168.2 × 28.9 mm**, kotak rata (tutup samping/cap sudah DIHAPUS 2026-12-25). Tutup bawah 3 mm.
- LCD Waveshare 5inch HDMI LCD (B): ukuran dari STEP resmi (`ref/waveshare_5in_hdmi_b.stp/.stl`, gambar `ref/waveshare_5in_hdmi_b_size.jpg`). PCB+kuping 121.2 × 89.4, panel 120.8 × 76, area aktif 108 × 64.8 (geser 2.2 ke atas), lubang 115 × 84, muka touch → punggung PCB 7.85, PCB 1.6 (ikut STEP; ukuran tangan user 8 / 1, user pilih ikut STEP 2026-12-25). Tiang LCD berhenti 0.1 mm di atas PCB, jadi saat sekrup dikencangkan muka LCD ditekan rapat ke pelat muka. Port HDMI-A + 2 micro-USB + saklar backlight di tepi KANAN. **LCD di tengah** (celah kiri/kanan ±12.4 mm): kanan cukup untuk adapter FPC A3 (±10 mm, diukur user) + micro-USB siku. Dipegang 4 tiang dari pelat muka, sekrup 3×5 dari belakang lewat lubang kuping.
- Keyboard Mini M7 132×67×9: kantong sama dengan `base_v2.1` (clr 0.3, r3, 1.5 mm di bawah muka), celah port/saklar keyboard di kanan tembus dinding.
- **Orange Pi Zero 3 di belakang LCD** (ide user, foto 2026-12-25): komponen menghadap punggung LCD, port (RJ45, USB-A, USB-C, micro-HDMI) menghadap **dinding atas**, RJ45 di kiri, micro-HDMI di kanan. Posisi OPi **x 32.5..87.5** (2026-12-26: digeser ke tengah atas permintaan user; x 39.5..94.5 ternyata RJ45 kena IC punggung LCD ±1 mm – ghost RJ45 sebelumnya 1.3 mm terlalu pendek, sudah diperbaiki; aman x_kanan ≤ 88 atau 123.5..124), tepi port 0.2 di dalam tepi atas LCD. Dipilih supaya RJ45/USB-A (13.8) tidak menimpa komponen di punggung LCD (chip/konektor setinggi 1.2–4 mm, dicek dari STEP) dan header 26-pin (kalau pin terpasang, 8.7) tidak kena konektor HDMI LCD (sisa ±0.4 mm).
  - Tumpukan muka LCD → bawah OPi = 25 mm (diukur user; celah RJ45 ↔ PCB LCD ±0.5). Tebal casing = 3.9 (pelat 3 + bantalan 0.9) + 23.5 + pelat muka 1.5 = 28.9.
  - OPi duduk di 4 bantalan Ø9 di tutup bawah (PCB 0.9 di atas pelat). Baut **M3x8** dari bawah (kepala masuk 2 mm, sisa bantalan 1.9) + mur M3 di atas PCB: 1.9 + PCB 1.3 + mur 2.4 = 5.6 → ujung baut lebih ±2.4 di atas mur (aman, jauh dari LCD). Mur dekat RJ45: pasang dengan sisi datar menghadap RJ45 (sisa ±0.3).
  - Di bawah OPi **rongga** (tidak tembus, 2026-12-25 atas permintaan user) dengan lantai 0.5 mm, untuk kaki solder (RJ45 3.3 mm). Slot microSD (sisi bawah PCB, dekat tepi OPi yang menghadap keyboard) dapat **jendela tembus 12 × 16 mm** di tutup bawah (x 38.4–50.5, y 100.3–116.3) + ruang slot di rongga (bantalan kiri bawah dipotong sedikit). Kartu dicolok/dicabut dari luar tanpa buka casing (ditambah 2026-12-25; sebelumnya slot terhalang pelat). [UKUR] seberapa jauh kartu menonjol dari tepi PCB.
  - Dinding atas: **satu jendela kotak** (permintaan user, seperti v1) x 36.9–95.9, tinggi 4.2–19.45 (dari 1 mm di bawah muka PCB OPi sampai tepat di bawah PCB LCD), untuk RJ45, USB-A, USB-C, micro-HDMI + jalan masuk pita FPC di ujung kanan. Margin ke RJ45 ±1.2 kiri, ±0.4 atas. Posisi port dari CAD resmi Orange Pi (belum diukur di barang).
  - **micro-HDMI: adapter D2 dicolok dari LUAR**, pita FPC (lebar 9) masuk lagi lewat ujung kanan jendela (±11 mm di kanan micro-HDMI), lalu ke A3 di konektor HDMI LCD (lewat bawah LCD di sisi kanan OPi).
  - Header 26-pin: kabel 5V/GND disolder (tanpa dupont).
- 2 LiPo 55×35×10 di bawah keyboard (dudukan sama dengan P). Modul charger 25×20 di bawah LCD kiri, USB-C keluar dinding kiri, dikunci pagar U + penahan depan + plat penekan (`clamp`, 2 sekrup 3×5) di atas badan USB-C.
- **Fuel gauge MAX17048** (2026-12-26, untuk persen baterai): pagar di tutup bawah x 62.5–90.5, y 84.5–106.1 (di bawah LCD, kiri depan OPi). Dikunci 2 lidah snap (kait 0.7) di sisi panjang. Ukuran modul default 25.4 × 17.8 × PCB 1.6 (Adafruit) [UKUR], ganti `fg` di scad kalau modulnya beda. Kabel: BAT+/GND ke baterai (sebelum charger), VCC 3.3 V pin 1, SDA pin 3 (PH5), SCL pin 5 (PH4), GND pin 9 (2026-12-27: pin 6 dipakai kabel daya); overlay `i2c3-ph`. Driver kernel max17040 tidak ada di Armbian → dibaca dari userspace, tulis ke `/run/pinguterm-battery` (sudah dibaca `pinguterm-status`).
- Saklar 13×8 di dinding kiri (tengah 115.5 mm dari depan, 11 mm dari bawah). Lubang **13.6 × 8.6** (2026-12-25: 13.2 × 8.2 tidak masuk di cetakan user).
- 2026-12-25: sempat dicoba LCD diputar 180° (port di kiri, charger/saklar ke kanan, OPi ke kiri) karena foto IMG_0986, tapi ternyata gambar jadi terbalik. **Posisi awal (port LCD di kanan, charger kiri) yang benar**, revisi itu dibatalkan.
- Tutup bawah: 6 sekrup 3×5 (2 boss atas di celah kiri/kanan LCD: x 8 dan 142).
- Sekrup kecil 3 × 5 mm: lubang pilot 2.7 (tap langsung di plastik; awalnya 2.5, dinaikkan karena lubang FDM menyusut ~0.2–0.3), lubang tembus 3.4, ceruk kepala Ø6.2, tiang LCD & plat charger Ø6.5. Lubang kuping LCD muat sekrup 3 mm (dicek user).
- Kit FPC HDMI (dibeli 2026-12-21): HDMI-A "A3" siku + pita flexible 15 cm + micro-HDMI "D2" siku.
- Cek tabrakan 2026-12-25 (body/bottom/LCD/OPi/ghost): semua kosong.
- [UKUR] Touch LCD lewat micro-USB: USB-A OPi sekarang menghadap keluar, jadi kabel touch dari dalam sebaiknya ke USB di header 13-pin (pin USB2/USB3) atau lewat luar. Kedalaman saklar ≤ 12 mm. Posisi pasti D2 & arah keluar pitanya dicek saat pasang.
