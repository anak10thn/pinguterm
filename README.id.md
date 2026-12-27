# PinguTerm

[English](README.md) · **Bahasa Indonesia** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

Terminal Linux saku: LCD sentuh HDMI 5", keyboard Mini M7, dan komputer papan tunggal dalam satu casing pipih cetak 3D. Terinspirasi Waveshare PocketTerm35, tapi dirakit dari komponen yang gampang dibeli.

![PinguTerm v2](preview/v2_1_depan.png)

- Satu slab pipih **150 × 168.2 mm**. Tebalnya 24.3–31.7 mm, tergantung board.
- Board ada di belakang LCD, dan port-nya keluar lewat dinding atas.
- 2 LiPo pipih di bawah keyboard. USB-C charger dan saklar daya ada di dinding kiri.
- Casing OpenSCAD parametrik dengan 4 varian board. Nama board diukir di tutup bawah.
- Opsional: fuel gauge MAX17048 untuk persen baterai.
- Aplikasi pengaturan mode teks (`pinguterm`): tampilan, WiFi, Bluetooth, suara, keyboard, waktu, daya, layar mati otomatis, dan sistem.

## Hardware

| Komponen | Catatan |
|---|---|
| Waveshare 5inch HDMI LCD (B) | 800×480, touch kapasitif. Ukuran diambil dari file STEP resmi (`ref/`). |
| Keyboard Mini M7 | 132 × 67 × 9 mm, Bluetooth |
| Komputer papan tunggal | Orange Pi Zero 3 (utama), Zero 3W, Raspberry Pi 5, atau Orange Pi 4 Pro |
| 2× LiPo 3.7 V | 55 × 35 × 10 mm, dipasang paralel |
| Modul charger/boost | 25 × 20 mm, USB-C (jenis IP5306) |
| Saklar geser | 13 × 8 mm |
| Kit HDMI FPC | HDMI-A siku "A3" + pita flexible 15 cm + micro-HDMI siku "D2". Zero 3W pakai adapter mini-HDMI. |
| Modul MAX17048 (opsional) | Fuel gauge I²C |
| Sekrup | 12× 3 × 5 mm (tap langsung), plus 4× M3×8 + mur (Zero 3) atau M2.5×8 + mur (board lain) |

## Varian board

| Board | Folder STL | Tebal | Catatan |
|---|---|---|---|
| Orange Pi Zero 3 | [`stl-v2/opiz3/`](stl-v2/opiz3/) | 28.9 | Versi utama, sudah dites |
| Orange Pi Zero 3W | [`stl-v2/opiz3w/`](stl-v2/opiz3w/) | 24.3 | Paling tipis. Perlu adapter mini-HDMI. |
| Raspberry Pi 5 | [`stl-v2/rpi5/`](stl-v2/rpi5/) | 31.67 | Daya lewat GPIO. Perlu pendingin. |
| Orange Pi 4 Pro | [`stl-v2/opi4pro/`](stl-v2/opi4pro/) | 31.37 | Perlu adapter HDMI A3 kedua. |

Baru varian Zero 3 yang sudah dicetak dan dirakit. Varian lain dimodelkan dari gambar resmi dan belum dicetak. Semua ukuran, posisi lubang, dan catatan per board ada di **[stl-v2/README.id.md](stl-v2/README.id.md)**.

## Cetak

Tiap folder punya 3 part:

| File | Posisi di bed | Support |
|---|---|---|
| `*_body.stl` | Muka di bed (sudah dibalik) | Tanpa support |
| `*_bottom.stl` | Pelat di bed | Tanpa support |
| `*_clamp.stl` | Datar | Tanpa support |

Lubang sekrup 3 × 5 mm berupa pilot 2.7 mm, jadi sekrupnya tap langsung ke plastik.

## Perakitan (ringkas)

1. Masukkan LCD ke body dengan muka menghadap ke bawah. Kunci dengan 4 sekrup 3 × 5 mm lewat lubang kuping LCD ke tiang.
2. Pasang board di bantalan tutup bawah: baut dari bawah, mur di atas. Port menghadap dinding belakang.
3. Colok D2 ke port (micro-)HDMI board dari luar casing. Masukkan pitanya lagi lewat ujung kanan jendela port, lalu sambung ke A3 di port HDMI LCD.
4. Taruh baterai di bawah area keyboard. Masukkan charger ke pagar U-nya dan kunci dengan plat penekan (2× 3 × 5 mm). Pasang saklar di dinding kiri.
5. Solder kabel daya ke pin 5 V dan GND di header board. Skema lengkap: **[wiring-v2.id.md](wiring-v2.id.md)**.
6. Opsional: tekan MAX17048 ke pagarnya, lalu sambung kabelnya. Penjelasannya ada di [stl-v2/README.id.md](stl-v2/README.id.md).
7. Tutup tutup bawah dengan 6 sekrup 3 × 5 mm. Masukkan keyboard ke kantongnya.

## Software

Dites di Armbian (Debian trixie) di Orange Pi Zero 3.

```sh
cd tui && ./deploy.sh root@<ip-perangkat>   # salin + pasang lewat SSH
pinguterm                                   # di perangkat
```

Menu, file, dan service dijelaskan di **[tui/README.id.md](tui/README.id.md)**.

## Isi repo

| Path | Isi |
|---|---|
| `pinguterm_v2.scad` | Casing sekarang. Parameter: `part` (body / bottom / clamp / assembly) dan `board`. |
| `stl-v2/` | STL siap cetak per board, plus spesifikasi ukuran |
| `tui/` | TUI pengaturan `pinguterm`, setelan tmux, skrip install/deploy |
| `preview/` | Gambar render |
| `ref/` | File referensi pihak ketiga: STEP LCD, gambar board |
| `wiring-v2*.md`, `wiring-v2.svg` | Skema kabel v2: daya, LCD, MAX17048, pin per board |
| `wiring.md`, `wiring.html` | Skema kabel versi 3.5" sebelumnya |
| `pinguterm_35_proto.scad`, `stl/` | Prototipe 3.5" sebelumnya (versi P) |
| `pi4/` | Overlay touch untuk tes Raspberry Pi 4 + PocketTerm35 |
| `research/` | Catatan riset |
| [`docs/devlog.id.md`](docs/devlog.id.md) | Log pengembangan lengkap: semua prototipe, pengukuran, dan keputusan |

Render STL sendiri:

```sh
openscad --backend=manifold -D 'part="body"' -D 'board="opiz3"' \
  -o body.stl pinguterm_v2.scad
```

## Status / yang belum

Angka bertanda **[UKUR]** di dokumentasi masih perkiraan, belum dicek di barang asli:
- ukuran modul MAX17048;
- tinggi port Zero 3W dan 4 Pro;
- seberapa jauh kartu microSD menonjol;
- apakah backlight Waveshare ikut mati saat layar di-blank.

Yang belum dikerjakan:
- Varian Orange Pi 5 Pro: perlu DXF resmi.
- Pembaca software MAX17048.

## Lisensi

[MIT](LICENSE) © 2026 anak10thn. Lisensi ini berlaku untuk source OpenSCAD, STL, skrip, dan dokumentasi.

File di `ref/` (STEP Waveshare, gambar dan manual Raspberry Pi / Orange Pi) milik vendornya masing-masing. File itu disertakan hanya sebagai referensi dan **tidak** termasuk lisensi MIT.
