# PinguTerm v2 – ukuran lengkap STL

[English](README.md) · **Bahasa Indonesia** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

Sumber: `../pinguterm_v2.scad` (2026-12-26). Angka di bawah = varian **Orange Pi Zero 3** (`opiz3/`); varian board lain lihat tabel *Varian board* di akhir. Semua angka dalam **mm**.

**Koordinat** (posisi terpasang, dilihat dari muka):
- **x** = kiri → kanan, dihitung dari tepi kiri casing.
- **y** = depan → belakang, dihitung dari tepi depan. Depan = sisi keyboard (dekat user); belakang = dinding atas tempat port Orange Pi.
- **z** = bawah → atas, dihitung dari muka bawah tutup bawah. z = 28.9 = muka casing.

| File | Ukuran (x × y × z) | Cetak |
|---|---|---|
| `opiz3/pinguterm_v2_opiz3_body.stl` | 150 × 168.2 × 28.9 | sudah dibalik, **muka di bed**, tanpa support |
| `opiz3/pinguterm_v2_opiz3_bottom.stl` | 145.4 × 163.6 × 18.2 | pelat di bed |
| `opiz3/pinguterm_v2_opiz3_clamp.stl` | 6.5 × 36.5 × 2 | datar |

## Sekrup

| Pemakaian | Sekrup | Lubang |
|---|---|---|
| LCD (4×), tutup bawah (6×), plat charger (2×) | 3 × 5 | pilot **Ø2.7** (tap langsung ke plastik), lubang tembus Ø3.4, ceruk kepala Ø6.2 × 1.2 |
| Orange Pi (4×) | M3 × 8 + mur M3 | lubang Ø3.3, ceruk kepala Ø6.2 × 2 dari bawah, mur di atas PCB |

## Body (`body`)

- Luar 150 × 168.2 × 28.9, sudut R5.
- Dinding samping 2, pelat muka 1.5. Bagian dalam terbuka ke bawah sampai z 27.4.

**Muka (z 28.9)**
- **Kantong keyboard** (Mini M7 132 × 67 × 9):
  - 132.6 × 67.6, R3, di x 8.7–141.3, y 5–72.6.
  - Dasar kantong di z 18.4, jadi dalamnya 10.5 dan keyboard tenggelam 1.5 di bawah muka.
  - Bibir dalam 1.2 (z 17.2–18.4). Chamfer bibir atas 0.4.
  - Coakan jari di tengah depan (x 75, elips 28 × 14).
- **Jendela LCD:**
  - Area aktif +0.3: 108.6 × 65.4, di x 20.7–129.3, y 89.8–155.2.
  - Chamfer 45° ke muka, di muka jadi 110.6 × 67.4.

**Dinding kanan:** celah port/saklar keyboard, y 25.3–41.3 (16 lebar), dari z 19.4 ke atas.

**Dinding kiri**

| Lubang | y | z | Ukuran |
|---|---|---|---|
| USB-C charger (stadium) | 83.75–96.25 | tengah 6.25 | 12.5 × 6.5 |
| Saklar | 108.7–122.3 | 6.7–15.3 | 13.6 × 8.6 (saklar 13 × 8; 13.2 × 8.2 tidak masuk di cetakan) |

**Dinding atas (belakang): satu jendela kotak untuk port Orange Pi**
- Jendela x **36.9–95.9** (lebar 59), z **4.2–19.45** (tinggi 15.25), R1.
- Posisi tiap port di dalam jendela (dari CAD resmi Orange Pi, belum diukur di barang):

| Port | x | z |
|---|---|---|
| RJ45 | 38.1–54.55 | 5.2–19.0 |
| USB-A | 55.65–61.35 | 5.2–19.0 |
| USB-C (power OPi) | 65.5–70.0 | 5.2–15.1 |
| micro-HDMI (D2 dicolok dari luar) | 74.0–82.9 | 4.5–8.3 |
| Jalan masuk pita FPC (lebar 9) | 82.9–95.9 | sampai 19.45 |

**Tiang LCD:** 4×, Ø6.5, dari pelat muka turun sampai z 21.25. Pilot Ø2.7, dalam 6.

| | x | y |
|---|---|---|
| kiri depan | 17.5 | 78.3 |
| kiri belakang | 17.5 | 162.3 |
| kanan depan | 132.5 | 78.3 |
| kanan belakang | 132.5 | 162.3 |

Jarak tiang 115 × 84, sama dengan lubang kuping LCD.

**Boss tutup bawah:** 6×, Ø7, pilot Ø2.7, dalam ±6.

| | x | y | Tinggi |
|---|---|---|---|
| depan kiri / kanan | 5.5 / 144.5 | 5.5 | pendek, nempel dinding |
| tengah kiri / kanan | 5.5 / 144.5 | 66 | pendek, nempel dinding |
| belakang kiri / kanan | 8 / 142 | 162.2 | penuh sampai pelat muka, di celah samping LCD |

## Tutup bawah (`bottom`)

- **Pelat:** 145.4 × 163.6 × 3, di x 2.3–147.7, y 2.3–165.9, R2. Celah ke dinding body 0.3 per sisi.
- **Bingkai:** tinggi 2.5 (z 3–5.5), lebar 1.5. Bingkai dibuka di depan charger (kiri, y 79–101) dan di depan port OPi (belakang, x 31.5–88.5).
- **Lubang sekrup:** 6× Ø3.4 di posisi boss, ceruk kepala Ø6.2 × 1.2 dari bawah.

**Baterai 2× LiPo 55 × 35 × 10**
- Kantong di x 18.5–73.5 dan 76.5–131.5, y 21.3–56.3.
- Pembatas ujung: 2 × 35 × 4 tinggi, di x 16–18 dan 132–134.
- 2 rusuk penopang keyboard: x 12.7–137.3, di y 18.8–20.8 dan 56.8–58.8, tinggi sampai z 18.2.

**Modul charger 25 × 20**
- Duduk di x 3.3–28.3, y 80–100, USB-C keluar dinding kiri.
- Pagar U tinggi 3.5, dengan celah kabel di belakang.
- Penahan depan tinggi 2.5.
- **2 tiang plat penekan:** Ø6.5 di x 6.8, y 75 dan y 105. Atas tiang z 7.9, pilot Ø2.7.

**Orange Pi Zero 3**
- Posisi OPi: x 32.5–87.5, y 114.8–164.8. Port menghadap dinding atas.
- 4 bantalan Ø9, atas di z 3.9. PCB duduk 0.9 di atas pelat.
- Lubang baut OPi (Ø3.3 + ceruk kepala Ø6.2 × 2 dari bawah, jarak 45.06 × 49.94):

| | x | y |
|---|---|---|
| kiri depan | 35.03 | 117.27 |
| kanan depan | 84.97 | 117.27 |
| kiri belakang | 35.03 | 162.33 |
| kanan belakang | 84.97 | 162.33 |

- **Rongga** untuk kaki solder:
  - x 33.3–86.7, dari y 113.6 sampai ke belakang, dalam 2.5 (lantai 0.5, **tidak tembus**).
  - Tambahan untuk kaki RJ45: x 37.8–54.85, dari y 144.3.
- **Slot microSD:**
  - Ruang slot x 38.4–50.5, y 115.3–127.6 (memotong sedikit bantalan kiri depan).
  - **Jendela tembus x 38.4–50.5, y 100.3–116.3 (12 × 16, R1).** Kartu dicolok dan dicabut dari bawah tanpa buka casing: rebahkan kartu (kontak menghadap atas, ke PCB), lalu dorong ke arah belakang.

**Fuel gauge MAX17048 (cek baterai)** [UKUR]
- Pagar tinggi 2 (tebal 1.2) di x 62.5–90.5, y 84.5–106.1. Ruang dalam 26.0 × 18.4 = modul 25.4 × 17.8 (ukuran Adafruit, **belum diukur**) + 0.3 per sisi.
- Celah kabel 8 mm di sisi kiri & kanan.
- **2 lidah kunci (snap)** di tengah sisi panjang (depan & belakang): lebar 6, tebal 1.0, dipisah celah 0.7 dari pagar supaya lentur. Kait 0.7 ke dalam, bawah kait 0.15 di atas PCB (PCB 1.6 [UKUR]), atasnya miring → modul tinggal ditekan masuk, dilepas dengan menarik lidah keluar. Tambah double tape kalau masih goyang.
- Ruang di atas modul sampai komponen LCD terendah ±7 mm (modul + konektor maks 7.6 dari pelat).
- Kabel: BAT+/GND ke baterai (sebelum charger), VCC 3.3 V pin 1, SDA pin 3 (PH5), SCL pin 5 (PH4), GND pin 9 (pin 6 dipakai kabel daya); skema lengkap [../wiring-v2.id.md](../wiring-v2.id.md); overlay `i2c3-ph`. Driver kernel tidak ada di Armbian → dibaca dari userspace, tulis ke `/run/pinguterm-battery`.

## Plat penekan charger (`clamp`)

6.5 × 36.5 × 2 (ujung bulat). 2 lubang Ø3.4 berjarak 30. Dipasang melintang di atas badan USB-C charger, dengan 2 sekrup 3 × 5 ke tiang tutup bawah.

## Tinggi penting (z)

| | z |
|---|---|
| Muka casing | 28.9 |
| Bawah pelat muka | 27.4 |
| Muka touch LCD (menempel pelat muka) | 27.4 |
| Punggung PCB LCD | 19.55 (tebal LCD 7.85, PCB 1.6, ikut STEP) |
| Atas RJ45 / USB-A OPi | ±19.0 (celah ±0.5 ke PCB LCD) |
| Muka atas PCB OPi | 5.2 |
| Bawah PCB OPi | 3.9 |
| Atas pelat tutup bawah | 3.0 |

## Varian board (2026-12-26)

Satu file scad, pilih dengan `-D 'board="..."'`. STL tiap board ada di foldernya sendiri: `stl-v2/<board>/pinguterm_v2_<board>_{body,bottom,clamp}.stl`. Nama board diukir 0.6 mm di muka luar tutup bawah ("PinguTerm v2 - ..."), terbaca dari bawah. Lebar dan panjang casing sama semua (150 × 168.2); yang beda tebal, jendela port, bantalan baut, jendela microSD, dan posisi MAX17048.

| Board | Folder | Tebal | Posisi board (x, y) | Baut | Jendela port (x, z) | Jendela microSD (x, y) | Sumber ukuran |
|---|---|---|---|---|---|---|---|
| Orange Pi Zero 3 | `opiz3/` | 28.9 | 32.5–87.5, 114.8–164.8 | M3×8 + mur | 36.9–95.9, 4.2–19.45 | 38.4–50.5, 100.3–116.3 | CAD resmi |
| Orange Pi Zero 3W | `opiz3w/` | **24.3** | **42.5–107.5** (tengah), 132.8–164.8 | M2.5×8 + mur | 47.8–113.4, 4.1–10.0 | 107.5–123.5, 144.6–157.2 (kartu keluar ke **kanan**) | skala gambar DXF ±1 [UKUR] |
| Raspberry Pi 5 | `rpi5/` | **31.67** | 74.5–130.5, 79.8–164.8 | M2.5×8 + mur | 75.0–129.5, 4.4–22.2 | 96.5–108.0, 62.5–78.5 | drawing mekanik resmi ±0.5 |
| Orange Pi 4 Pro | `opi4pro/` | **31.37** | 75–131, 75.7–164.8 | M2.5×8 + mur | 74.6–130.1, 4.5–21.9 | 83.0–94.6, 59.2–75.2 | skala gambar DXF ±1 [UKUR] |

Lubang baut M2.5: Ø2.8 + ceruk kepala Ø5.2 × 2 dari bawah. Posisi lubang tiap board ada di `BOARDS` di scad.

Catatan per board:
- **Zero 3W:** port (mini-HDMI, USB-C data/DP, USB-C daya) di sisi panjang → dinding atas, jalur pita FPC di kanan jendela seperti Zero 3. **Butuh adapter mini-HDMI** (bukan D2 micro-HDMI). Paling tipis karena port cuma ±3.4 mm. Board di tengah casing (2026-12-26, permintaan user); supaya header 40 pin (kalau dipasang, 8.6) tidak kena IC punggung LCD, tebal ditambah 0.4 jadi 24.3 (`T_extra`). Tanpa header bisa balik 23.9. Posisi microSD, tinggi header 40 pin, header kipas di bawah = perkiraan [UKUR].
- **Raspberry Pi 5:** RJ45 + 2 tumpuk USB-A keluar dinding atas. micro-HDMI + USB-C di sisi kanan board, **di dalam casing**: D2 dicolok di micro-HDMI 0 (di dalam), pita langsung ke A3 di HDMI LCD. Daya lewat GPIO pin 2/4 (5 V) + GND, USB-C tidak dipakai. Tumpukan USB 16.4 mm harus lewat celah komponen punggung LCD x 74–111, jadi board cuma muat di kanan (x_kanan 129–132). **Panas:** Pi 5 perlu pendingin; Active Cooler (±9 mm) muat di bawah USB, tapi casing tertutup → [UKUR] suhu, mungkin perlu lubang ventilasi.
- **Orange Pi 4 Pro:** RJ45 + 2 tumpuk USB keluar dinding atas. USB-C daya, HDMI (full size), jack audio di sisi kanan, di dalam casing. **HDMI butuh A3 kedua** (board HDMI-A → pita → A3 di LCD); bingkai tutup bawah dibuka di depan adapter itu. Daya via USB-C (steker siku di dalam); daya lewat GPIO belum terverifikasi. Tinggi port = perkiraan [UKUR].
- **Orange Pi 5 Pro: belum dibuat.** Tidak ada gambar ukuran resmi yang bisa diunduh (posisi lubang & port belum diketahui). Perlu file DXF resmi (Google Drive Orange Pi, harus login) atau ukur sendiri.
- Gambar referensi: `../ref/boards/`.
