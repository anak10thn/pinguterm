# PinguTerm – Ringkasan research (2026-12-11)

Detail + sumber: `01-pocketterm35.md`, `02-orangepi-zero3-lcd.md`, `03-keyboard-power.md`.

## 1. Referensi: PocketTerm35 (Waveshare)
- Produk **komersial** Waveshare (±April 2026), bukan proyek DIY. Tidak ada STL/lisensi; hanya STEP di `PocketTerm35-resources.zip`.
- Slab tanpa engsel **168.5 × 93.5 × 37 mm** (tebal 21.6–37). Layar 3.5" IPS 640×480 **HDMI** + touch GT911 (I2C), keyboard karet 67 tombol via **RP2040 → USB HID**, LiPo 1S **5000 mAh** (±67×55×12 mm) + UPS onboard, charge USB-C.
- Pelajaran: keyboard rubber kurang enak, cable routing ribet, tidak ada HDMI out.

## 2. Hardware yang sudah ada
| Komponen | Data penting |
|---|---|
| Orange Pi Zero 3 4 GB | 50 × 55 mm, PCB 1.3, lubang 4× Ø3.0 jarak 45.06 × 49.94, tertinggi 13.8 mm (USB-A/RJ45), semua port di sisi 55 mm. Butuh heatsink. 5 V/3 A. |
| LCD "3.5 UNO module" | Shield Arduino UNO **8-bit paralel**, 480×320. PCB ±85.5 × 55.6, active area 73.4 × 49.0, modul LCD 3.7 mm. Controller belum diketahui. |
| LiPo 3.7 V (1S) | kapasitas belum dicatat. Ada juga pack 7.4 V (2S) — **tidak dipakai** (butuh buck + charger 2S). |
| Keyboard | belum ada → pinjam **TR-MWK** (155 × 59 × 10, dari deck HP) untuk prototipe. |

## 3. Risiko terbesar: LCD UNO paralel
- Bisa jalan via `fbtft` (`fb_ili9486`/`fb_ili9481`) bit-bang GPIO: butuh 10–11 GPIO, header 26-pin punya ±14 yang aman → hampir habis (tidak sisa SPI/I2C/UART). Hindari PC5/PC6 (boot strap) & PC9.
- Perkiraan **3–13 fps** full refresh → scroll terminal terasa lambat. Touch tidak bisa (tidak ada ADC).
- Kalau controllernya **ILI9488/ST7796** → tidak ada driver fbtft paralel di kernel standar.
- Level shifter di shield: cek IC U2/U3 — **LVC245 aman**, HC245 @5 V berisiko dengan logic 3.3 V.
- Belum ditemukan orang yang sukses shield UNO paralel di H618 → **eksperimen**.

**Langkah cek:** colok shield ke Arduino UNO → sketch `LCD_ID_readreg` (MCUFRIEND_kbv) → tahu controller. Baca tulisan IC level shifter.

**Fallback (rekomendasi kalau UNO gagal/lambat):**
1. **LCD HDMI 3.5" (MPI3508)** – tanpa driver, paling mulus, seperti PocketTerm. Perlu kabel micro-HDMI pendek/FPC.
2. LCD SPI gaya RPi (MPI3501 / Waveshare 3.5" A) – sudah ada yang jalan di Zero 3 (cek orientasi pin 1 karena header 26-pin).

## 4. Power (rekomendasi)
- LiPo 1S (yang sudah ada) + **IP5306** (Rp8–10rb, 2.4 A, bisa charge sambil jalan) atau **IP5310** (3.1 A). Tambah elco output (IP5306 sempat drop saat charger dicolok/cabut; auto-off kalau beban <45 mA ±32 s — tidak masalah untuk Zero 3).
- Hindari TP4056+MT3608 dan PowerBoost 1000C (±1 A, tanpa pass-through aman).
- Opsional: **MAX17048** (I2C 0x36) untuk persen baterai — tapi I2C bentrok kalau header dipakai LCD paralel.
- Runtime kasar 5000 mAh: ±6 jam @2.5 W, ±4.5 jam @3.5 W, ±2.6 jam @6 W (Ah×3.7×0.85/W; beban masih asumsi).

## 5. Keyboard
- Prototipe: **TR-MWK / Rii X1** yang sudah ada (dongle 2.4G atau BT).
- Final (opsional): keyboard BlackBerry + RP2040 (USB HID, QMK/VIAL), atau handwired 40% RP2040. Bisa disolder ke USB di header 13-pin → USB-A tetap bebas.

## 6. Konsep awal layout (belum didesain)
Slab ala PocketTerm, layar atas, keyboard bawah:
- Lebar ditentukan keyboard: 155 + dinding → **±163 mm**.
- Tinggi: zona layar (shield 56) + zona keyboard (59) + bezel → **±130 mm**.
- Tebal: Zero 3 + heatsink (±16) di belakang layar, LiPo (±12) di bawah keyboard (10) → **±25–30 mm**.
- Port Zero 3 (USB-A, RJ45, USB-C) menghadap ke sisi samping/atas casing.

## 7. Langkah berikutnya
1. User cek: controller LCD (ILI9486/9481/9488/ST7796/HX8357), IC level shifter, kapasitas LiPo + ukurannya.
2. Flash Armbian Debian 13 Minimal ke Zero 3, coba LCD dengan kabel jumper + overlay fbtft (overlay contoh di `02`).
3. Putuskan: tetap LCD UNO atau ganti HDMI/SPI → baru mulai desain `.scad`.
