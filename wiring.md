# PinguTerm – Skema kabel (versi P, 2026-12-11)

Status: **rancangan, belum dites di hardware.** Mapping pin LCD dari `research/02-orangepi-zero3-lcd.md` §3.

## 1. Gambaran besar

```
                    USB-C charger 5V/2A (dinding KIRI)
                               │
 ┌──────────────┐        ┌─────▼──────────┐   OUT 5V   ┌──────┐  ┌──────────┐      ┌────────────────────┐
 │ LiPo #1 3.7V │──┐     │   IP5306       │──── + ────►│SAKLAR│─►│ elco     │─ 5V ►│ Orange Pi Zero 3   │
 │ 55x35x10     │  ├─B+─►│ (charger +     │            │geser │  │ 1000µF   │      │ pin 2 / 4 (5V)     │
 │ LiPo #2 3.7V │──┘     │  boost 5V)     │──── − ─────┴──────┴──┴──────────┴─GND─►│ pin 6 (GND)        │
 └──────────────┘ ──B−─► │  LED 4x, tombol│                                        │                    │
   (paralel)             └────────────────┘                                        │ header 26-pin ─────┼──► LCD shield UNO
                                                                                   │ USB-A ─────────────┼──► dongle 2.4G keyboard
                                                                                   └────────────────────┘
```

- Satu jalur daya saja: **IP5306 → saklar → Zero 3**. LCD mengambil 5V dari header Zero 3 (pin 4), keyboard pakai baterainya sendiri.
- **Jangan** colok charger ke USB-C Zero 3. Charger selalu ke USB-C IP5306. Kalau dua-duanya dapat 5V, output IP5306 bertabrakan dengan charger.

## 2. Baterai → IP5306

| Dari | Ke | Catatan |
|---|---|---|
| LiPo #1 merah (+) dan LiPo #2 merah (+) | IP5306 **B+ / BAT+** | Paralel: + ke +, − ke −. |
| LiPo #1 hitam (−) dan LiPo #2 hitam (−) | IP5306 **B− / BAT−** | |

Sebelum disambung paralel:
1. **Ukur tegangan kedua LiPo** dengan multimeter. Selisihnya harus **< 0.05 V**. Kalau beda, cas dulu masing-masing sampai penuh, atau sambungkan lewat resistor ±10 Ω selama beberapa jam.
2. Pastikan tiap LiPo punya **PCB proteksi** (papan kecil di ujung kabel, dibungkus selotip kuning). Kalau tidak ada, pasang modul **BMS 1S ≥3 A** di antara baterai dan IP5306.
3. Kabel **AWG 20–22**. Kalau mau, tambahkan polyfuse 3 A di kabel B+.

## 3. IP5306 → saklar → Zero 3

| Dari | Ke | Catatan |
|---|---|---|
| IP5306 **OUT+ / 5V** (pad di belakang port USB-A modul, atau pad "5V OUT") | kaki tengah **saklar geser** | Saklar ≥2 A, dipasang di jalur + saja. |
| kaki samping saklar | **elco 1000 µF 10–16 V (+)** → **Zero 3 pin 2 atau 4 (5V)** | Elco dipasang dekat Zero 3. Kaki pendek elco (−) ke GND. |
| IP5306 **OUT− / GND** | **Zero 3 pin 6 (GND)** | |

Alternatif lain: kabel USB-C pendek dari output IP5306 ke port USB-C Zero 3. Kabelnya lebih tebal, tapi tidak perlu solder ke header.

Pin 5V di header Zero 3 tersambung langsung ke VBUS USB-C dan **tidak punya sekring maupun proteksi polaritas**. Cek polaritas 3× sebelum saklar dinyalakan.

Catatan IP5306:
- Modul ini **mati otomatis** kalau beban di bawah ±50 mA selama ±32 detik. Zero 3 menyala selalu di atas itu, jadi aman.
- Tombol di modul (K) bisa dipakai untuk menyalakan kalau output mati.
- 4 LED di modul = indikator baterai. Buat lubang kecil di casing kalau mau melihatnya.

## 4. Zero 3 → LCD shield UNO (8-bit paralel)

Pakai kabel **Dupont female–female**, atau solder langsung supaya tipis (ruang di belakang LCD cuma ±12 mm).

| LCD shield | Zero 3 GPIO | Pin header 26 |
|---|---|---|
| LCD_D0 | PH2 | 8 |
| LCD_D1 | PH3 | 10 |
| LCD_D2 | PH4 | 5 |
| LCD_D3 | PH5 | 3 |
| LCD_D4 | PH6 | 23 |
| LCD_D5 | PH7 | 19 |
| LCD_D6 | PH8 | 21 |
| LCD_D7 | PH9 | 24 |
| LCD_RS | PC7 | 22 |
| LCD_WR | PC8 | 15 |
| LCD_RST | PC10 | 26 |
| LCD_CS | PC11 | 12 (atau langsung ke GND) |
| LCD_RD | 3.3 V | 17 |
| 5V | 5V | 4 |
| 3.3V | **jangan disambung** (shield punya AMS1117 sendiri) | — |
| GND | GND | 9 / 14 / 20 / 25 |

Posisi pin di header 26 Zero 3 (pin 1 = pad kotak / tanda segitiga di PCB):

```
            kolom ganjil   kolom genap
            [ 1] 3.3V      [ 2] 5V
   D3   ─►  [ 3] PH5       [ 4] 5V     ◄─ 5V shield
   D2   ─►  [ 5] PH4       [ 6] GND    ◄─ GND (daya)
   ✗        [ 7] PC9       [ 8] PH2    ◄─ D0
   GND  ─►  [ 9] GND       [10] PH3    ◄─ D1
   ✗        [11] PC6       [12] PC11   ◄─ CS
   ✗        [13] PC5       [14] GND    ◄─ GND
   WR   ─►  [15] PC8       [16] PC15      (kosong)
   RD   ─►  [17] 3.3V      [18] PC14      (kosong)
   D5   ─►  [19] PH7       [20] GND
   D6   ─►  [21] PH8       [22] PC7    ◄─ RS
   D4   ─►  [23] PH6       [24] PH9    ◄─ D7
            [25] GND       [26] PC10   ◄─ RST
```

Posisi di shield (dari tulisan di PCB belakang): **J1/J2** (atas) = LCD_D0…D7, **J3** (bawah kiri) = LCD_RST/CS/RS/WR/RD (F_CS kosong), **J4** (bawah kanan) = GND, 5V, 3.3V (kosong), RESET (kosong).

**Jangan dipakai:** PC5 (pin 13) dan PC6 (pin 11) adalah pin strap boot, PC9 (pin 7) tersambung ke IRQ PMU.

Pin SD_* dan pin touch di shield **tidak disambung**. Touch resistif butuh ADC, dan Zero 3 tidak punya ADC.

**Sebelum menyambung:**
1. Cek komponen di antara pin header dan controller:
   - **74LVC245** → aman untuk sinyal 3.3 V.
   - **74HC245** dengan Vcc 5V → kemungkinan tidak membaca 3.3 V dengan benar.
   - **LCD user (foto 2026-12-11):** U1 dan U2 = **SM245TS** (transceiver 8-bit Sunmoon Micro, TSSOP-20, VCC 3–5.5 V, LCSC C93846 — padanan 74xx245), U3 = **AMS1117-3.3**, R1, slot microSD. Tidak ada resistor array.
     - **Tes penentu:** colok 5V + GND saja ke shield, ukur tegangan **kaki 20 (VCC) U1/U2** ke GND.
       - **≈3.3 V** (paling umum di shield ini) → buffer jalan di 3.3 V, sinyal 3.3 V Orange Pi aman.
       - **≈5 V** → sinyal 3.3 V di ambang batas. Coba dulu; kalau gambar rusak/acak, pakai level shifter 3.3→5 V terpisah.
2. Cari tahu chip controller-nya. Cara paling mudah: colok shield ke Arduino UNO → sketch `LCD_ID_readreg` (library MCUFRIEND_kbv). Hasilnya menentukan driver:
   - ILI9486 → `fb_ili9486`.
   - ILI9481 → `fb_ili9481`.
   - ILI9488 / ST7796 → tidak ada driver paralel standar di kernel.

Software: overlay fbtft contoh ada di `research/02` §3.5 (`armbian-add-overlay uno-tft.dts`). Pastikan overlay SPI1, I2C3, dan UART5 **tidak aktif**.

## 5. Keyboard TR-MWK

- Dongle 2.4 GHz dicolok ke **USB-A Zero 3**. Port USB-A ada di sisi port Zero 3 (dinding kanan), jadi dongle sedikit menonjol keluar.
- Supaya dongle tersembunyi: solder port USB-A female kecil ke **header 13-pin** (pin 1 = 5V, pin 2 = GND, pin 3/4 = USB2 D−/D+) dan taruh dongle di dalam casing.
- Keyboard dicas lewat port-nya sendiri. Celah port keyboard ada di dinding kanan casing.

## 6. Urutan rakit & tes

1. Tes Zero 3 + Armbian dulu dengan adaptor 5V biasa (tanpa baterai).
2. Sambungkan baterai → IP5306 dan ukur output 5V (harus 5.0–5.2 V) **sebelum** dicolok ke Zero 3.
3. Sambungkan IP5306 → saklar → elco → Zero 3. Boot, lalu cek suhu (`cat /sys/class/thermal/thermal_zone*/temp`) dan pastikan tidak restart sendiri.
4. Sambungkan LCD, pasang overlay, lalu cek `dmesg | grep -i fb` dan `/dev/fb1`. Pindahkan console dengan `fbcon=map:1`.
5. Baru masukkan semuanya ke casing: LCD diklip, Zero 3 disekrup M2.5 ke standoff, baterai di antara rusuk pelat bawah, IP5306 di kiri.

## 7. Daftar belanja tambahan

| Barang | Jumlah | Kisaran |
|---|---|---|
| Modul IP5306 USB-C (charger + boost) | 1 | ±Rp10rb |
| BMS 1S 3 A (kalau LiPo tidak ada proteksi) | 1–2 | ±Rp5rb |
| Saklar geser SS12F15 / MSK12C02 (≥2 A) | 1 | ±Rp2rb |
| Elco 1000 µF 16 V | 1 | ±Rp2rb |
| Kabel silikon AWG 22 merah/hitam | 1 m | ±Rp10rb |
| Kabel Dupont F-F 10 cm (atau kabel pita untuk disolder) | 16 | ±Rp10rb |
| Heatsink Zero 3 (tipis, ≤5 mm) | 1 | ±Rp10rb |
| Sekrup M2.5×6 (Zero 3) + M3×8 countersunk (pelat bawah) | 4 + 4 | |

Harga adalah perkiraan kasar dan belum dicek di marketplace.
