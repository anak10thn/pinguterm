# 02 — Orange Pi Zero 3 + LCD 3.5" untuk pinguterm

Tanggal riset: 2026-12-11. Board: **Orange Pi Zero 3, RAM 4 GB** (Allwinner H618).
LCD: **"3.5 inch LCD UNO module"**, yaitu shield TFT gaya Arduino UNO (MCUFRIEND-style) dengan bus **8-bit paralel**, bukan HAT SPI RPi.

Konvensi:
- Setiap fakta diberi sumber `[Sx]`. Daftar URL ada di bagian akhir.
- **belum terverifikasi** artinya klaim itu belum dicek ke sumber primer atau ke hardware, atau hanya estimasi/hitungan saya.
- Angka mekanik di §1.1 **saya ukur sendiri dari file CAD resmi Orange Pi** (DXF + STEP di arsip "ZERO3 PCBA" [S1]). Toleransinya tidak diketahui, jadi cek ulang dengan jangka sorong sebelum cetak final.

---

## TL;DR

| Topik | Kesimpulan |
|---|---|
| Ukuran board | **50 × 55 mm**, radius sudut ±2 mm, PCB tebal 1,3 mm (model STEP) [S1][S2][S3] |
| Lubang baut | 4× **Ø3,0 mm**, pad/keep-out Ø5,0 mm. Jarak antar pusat **45,06 × 49,94 mm**, ±2,4–2,55 mm dari tepi [S1] |
| Komponen tertinggi | USB-A dan RJ45 **13,8 mm** di atas permukaan PCB. Header pin 8,7 mm. Di bawah PCB maksimal ±2,0 mm (kaki THT) [S1] |
| Port | micro-HDMI, USB-C, USB-A, dan RJ45 **semuanya di satu sisi 55 mm**. Header 26-pin di satu sisi 50 mm, header 13-pin di sisi 50 mm seberangnya [S1] |
| Daya | 5 V/3 A via USB-C [S3]. Terukur ±0,8 W idle dan ±2,2 W puncak saat boot (board polos) [S4] |
| Panas | Laporan komunitas: tanpa heatsink bisa throttling di ±80 °C, dengan heatsink <65 °C. **Pasang heatsink** [S22] |
| OS | **Armbian Debian 13 / Ubuntu 26.04 Minimal (CLI), kernel 6.18** (community-supported) [S5]. Alternatif: image resmi Orange Pi (kernel vendor 6.1) atau DietPi |
| LCD UNO paralel | **Bisa secara teknis** lewat `fbtft` (driver `fb_ili9486`, platform device, bit-bang GPIO). Tapi: (1) tidak ada contoh sukses di H618 yang saya temukan, (2) framerate kemungkinan rendah, (3) touch resistif butuh ADC yang tidak ada di header, (4) kabelnya harus dirakit sendiri. **belum terverifikasi end-to-end** |
| Rekomendasi | Coba shield UNO sebagai eksperimen murah. Kalau mau jalur aman, pakai **LCD SPI gaya RPi (MPI3501/Waveshare 3.5" A)** yang sudah terbukti jalan di Zero 3 [S6], atau **LCD HDMI 3.5" (MPI3508)** tanpa driver sama sekali |

---

## 1. Hardware Orange Pi Zero 3

### 1.1 Dimensi & mekanik (dari CAD resmi)

Sumbernya arsip "ZERO3 PCBA" resmi dari Orange Pi (Google Drive, ditautkan dari halaman pinout DeepBlue [S2]): `TOP(2).dxf`, `BOT(2).dxf`, `pcb-assy_asm.stp` (Creo, 2023-09-20), dan `ZERO3 PCBA 说明.pptx`. Saya parse DXF-nya dan menghitung bounding box tiap part STEP dengan OpenCascade. Cara ini jauh lebih akurat daripada menebak dari foto.

Ukuran 50 × 55 mm dikonfirmasi oleh [S2] dan [S3] (CNX). Berat 30 g [S2].

**Sistem koordinat yang saya pakai:** board dilihat dari atas (sisi komponen). Origin di sudut kiri-bawah.
- **X = 0…50 mm** (sisi 50 mm), **Y = 0…55 mm** (sisi 55 mm), **Z = 0** di permukaan atas PCB.
- Tepi bawah (Y=0) = sisi header 26-pin. Tepi kanan (X=50) = sisi semua port. Tepi atas (Y=55) = header 13-pin.

| Item | Posisi / ukuran (mm) | Catatan |
|---|---|---|
| Outline PCB | 50,0 × 55,0, radius sudut ±2,0 | [S1] DXF: outline 49,99 × 55,01 |
| Tebal PCB | 1,3 (Z −1,3…0) | [S1] model STEP. Nilai nominal dari pabrik **belum terverifikasi** |
| Lubang baut (4×) | pusat (2,43; 2,55), (47,49; 2,55), (2,43; 52,49), (47,49; 52,49) | [S1] silinder STEP r=1,5 → **Ø3,0** (cocok untuk M2.5). Pad tembaga Ø5,0 (keep-out ring) |
| Jarak lubang | 45,06 (X) × 49,94 (Y) | [S1]. Komentar Reddit "±1 31/32 × 1 25/32 in" (≈50 × 45 mm) cocok kasar |
| Header 26-pin (2×13, male, 2,54) | housing X 6,49–39,51, Y 0,37–5,37, tinggi Z sampai **8,7** | [S1]. **Pin 1 di (7,76; 1,63) = baris luar (dekat tepi)**, di ujung yang jauh dari sisi port. Pin 2 di baris dalam (Y 4,17). Pin 25/26 di X≈38,24 (dekat sisi port) |
| Header 13-pin (1×13) | X 6,49–39,51, Y 52,31–54,81, Z sampai 8,7. Pin di Y≈53,57 | [S1]. Pin 1 (pad kotak) di X≈38,24 (dekat sisi port) |
| Debug UART 3-pin | X 0,11–2,61, Y 7,28–14,90, Z sampai 8,7 (tegak) | [S1] label "SIP3" |
| micro-HDMI | X 43,42–50,92, Y 4,62–13,52, Z −0,67…3,10 | [S1]. Menonjol ±0,9 mm keluar tepi |
| USB-C (power) | X 36,57–50,87, Y 17,52–22,04, Z −1,55…**9,88** | [S1]. Konektor dipasang **tegak**, terlihat di foto [S1] pptx |
| USB-A | X 37,09–50,95, Y 26,15–31,85, Z sampai **13,83** | [S1]. Dipasang **tegak** |
| RJ45 | X 29,78–50,89, Y 32,95–49,40, Z −3,29…**13,81** | [S1] |
| microSD (sisi bawah) | X 1,00–12,26, Y 37,49–49,02, Z −2,70…−1,40 | [S1]. Slot dekat tepi kiri (X=0), berseberangan dengan port. Arah buka slot **belum terverifikasi** (cek fisik) |
| Konektor antena Wi-Fi "ANT1" | kira-kira (0,6; 33,9), dekat tepi kiri | [S1] label silkscreen. Jenis konektor (IPEX/U.FL?) **belum terverifikasi** |
| SMD kecil | dianggap setinggi 0,8 mm (tidak dimodelkan) | [S1] pptx: "统一避空高度设为0.8mm" |
| Envelope total | Z −3,30…+13,83 → **±17,1 mm** tinggi total board | [S1] |

Implikasi untuk casing:
- Keempat port ada di satu sisi 55 mm. Jadi cukup satu dinding casing yang perlu dibolongi.
- USB-A dan RJ45 tegak 13,8 mm, dan ini yang paling menentukan tebal casing. Kalau Ethernet tidak dipakai, RJ45 **bisa didesolder** untuk menghemat tinggi (ide, **belum terverifikasi**).
- Header 26-pin male setinggi 8,7 mm. Kalau dipakai kabel/jumper, siapkan ruang ekstra ±10–15 mm untuk housing Dupont (**belum terverifikasi**, tergantung konektor).

### 1.2 Pinout header 26-pin [S2]

| Pin | Nama | Fungsi | | Pin | Nama | Fungsi |
|---|---|---|---|---|---|---|
| 1 | 3.3V | | | 2 | 5V | |
| 3 | PH5 | TWI3_SDA, UART2_TX, SPI1_CS0 | | 4 | 5V | |
| 5 | PH4 | TWI3_SCK | | 6 | GND | |
| 7 | PC9 | GPIO (**terhubung ke IRQ PMU via R42 0 Ω**) | | 8 | PH2 | UART5_TX, PWM2 |
| 9 | GND | | | 10 | PH3 | UART5_RX, PWM1 |
| 11 | PC6 | GPIO (**strap BOOT_SEL4**) | | 12 | PC11 | GPIO |
| 13 | PC5 | GPIO (**strap BOOT_SEL3**) | | 14 | GND | |
| 15 | PC8 | GPIO | | 16 | PC15 | GPIO |
| 17 | 3.3V | | | 18 | PC14 | GPIO |
| 19 | PH7 | SPI1_MOSI | | 20 | GND | |
| 21 | PH8 | SPI1_MISO | | 22 | PC7 | GPIO |
| 23 | PH6 | SPI1_CLK | | 24 | PH9 | SPI1_CS1 |
| 25 | GND | | | 26 | PC10 | GPIO |

Dari [S2]:
- Pin 5 V (2/4) satu rail dengan VBUS USB-C dan **tanpa sekring/proteksi polaritas**.
- Rating arus 3,3 V tidak disebutkan.

**Header 13-pin** [S2]:

| Pin | Fungsi |
|---|---|
| 1 | 5V |
| 2 | GND |
| 3/4 | USB2 D−/D+ |
| 5/6 | USB3 D−/D+ |
| 7/8 | LINEOUT R/L |
| 9 | TV-OUT (CVBS) |
| 10 | PC1 |
| 11 | PI16 |
| 12 | PI6 |
| 13 | PH10 (IR_RX) |

Dua port USB 2.0 tambahan di header ini berguna untuk keyboard internal tanpa memakai port USB-A.

### 1.3 Spesifikasi lain

| Item | Nilai | Sumber |
|---|---|---|
| SoC | Allwinner H618, 4× Cortex-A53 s/d 1,5 GHz, Mali-G31 MP2 | [S3] |
| RAM | LPDDR4 1 / 1,5 / 2 / **4 GB** | [S3] |
| Storage | microSD + 16 MB SPI NOR flash. Tidak ada eMMC | [S3][S4] |
| Ethernet | Gigabit (PHY YT8531C) | [S3] |
| Wi-Fi/BT | Modul **CdTech 20U5622**: Wi-Fi 5 dual-band + BT 5.0, antena eksternal | [S3][S4] |
| Video | micro-HDMI 2.0 s/d 4Kp60, plus CVBS di header 13-pin | [S3] |
| Daya | **5 V/3 A** via USB-C. Bisa juga 5 V lewat pin header 2/4 (tanpa proteksi) | [S3][S2] |
| Konsumsi | ±0,8 W idle dan ±2,2 W maks saat boot (board polos). Keyboard+mouse menambah hampir 1 W | [S4] |
| Thermal | Tanpa heatsink ada laporan ±80 °C dan throttling. Dengan heatsink <65 °C tanpa throttling. Laporan lain: idle 52 °C | [S22] (forum, anekdotal) |

Catatan untuk varian **4 GB**:
- Awal 2024, Armbian belum menyediakan image prebuilt untuk 4 GB [S4]. Sekarang image Armbian sudah ada [S5].
- Ada thread forum Armbian (27 Nov 2026) berjudul "Orange Pi Zero 3 (4 GB): BL31 PSCI panic on trunk.137, trunk.130 boots on the same SD card" [S6, daftar "Similar Content" di halaman 4]. Artinya build nightly tertentu bisa gagal boot di 4 GB. Isi thread **belum terverifikasi**, tapi pakai image stable dan simpan image yang sudah terbukti jalan.

**Saran thermal untuk pinguterm:**
- Heatsink tempel di H618 + ventilasi pasif. Untuk beban CLI/SSH itu cukup.
- Fan hanya perlu kalau compile berat (**belum terverifikasi**, tidak ada data stress test terkontrol untuk Zero 3).

---

## 2. Pilihan OS

| OS | Status | Kernel | Catatan untuk terminal CLI |
|---|---|---|---|
| **Armbian** (Debian 13 trixie / Ubuntu 26.04 resolute, **Minimal/CLI**) | Community supported (maintainer chraac), rolling, build 20 Nov 2026 | **6.18.64 "current"** | Image minimal ±325 MB. Ada `armbian-add-overlay` untuk DT overlay. Semua contoh LCD di forum memakai Armbian [S5][S6] |
| **Orange Pi official** (Debian 12 bookworm / Ubuntu 22.04 jammy, server & Xfce) | Vendor | **6.1.31** (BSP `sun50iw9`) | Repo apt vendor China dan terminal default untuk Hanzi [S4]. Nama image contoh: `Orangepizero3_1.0.0_ubuntu_jammy_server_linux6.1.31` [S24]. Config overlay di `/boot/orangepiEnv.txt` [S9] |
| **DietPi** | Zero 3 didukung sejak v8.24 (Nov 2023). Image 1,5 GB sejak v9.0. Bug ethernet warm-reboot diperbaiki di v9.4 | Versi kernel **belum terverifikasi** | Sangat ringan, cocok untuk CLI [S21] |
| Mainline Linux | DTS `sun50i-h618-orangepi-zero3.dts` dikirim ke LKML Juli 2023 | Versi rilis pertama **belum terverifikasi** | Dasar dari Armbian "current" [S23] |

**Rekomendasi: Armbian Debian 13 Minimal (CLI).**
- Kernel paling baru.
- `fbtft` dan `tinydrm` tersedia sebagai modul (atau bisa diaktifkan saat build).
- Komunitas LCD Zero 3 aktif di forum Armbian [S6].

Catatan dari forum:
- Beberapa versi kernel 6.12.x (6.12.20–6.12.30) pernah merusak driver LCD SPI. Setelah 6.12.35 jalan lagi [S6 hal. 2].
- Untuk kernel ≥6.12, `pinctrl-names`/`pinctrl-0` perlu didefinisikan di overlay [S6 hal. 2].
- Simpan selalu SD card cadangan yang sudah terbukti bekerja.

---

## 3. Menjalankan LCD 3.5" "UNO module" (8-bit paralel) di Zero 3

### 3.1 Apa modul ini

Referensi paling mirip: **LCDwiki MAR3501 (dengan touch) / MAR3502 (tanpa touch)** [S12].

| Item | Nilai | Sumber |
|---|---|---|
| Controller | **ILI9486 / ST7796** (varian lain di pasaran: ILI9481, ILI9488, HX8357, R61581, dll.) | [S12][S13] |
| Interface | **8-bit paralel (8080-style)**: LCD_D0–D7, RS(D/C), WR, RD, CS, RST | [S12] |
| Resolusi | 480×320, 65K warna | [S12] |
| Daya | 5 V atau 3,3 V, konsumsi **1,12 W**. Ada "on-board 5V/3.3V level shifting IC" | [S12] |
| Touch | Resistif 4-wire (MAR3501). Gaya MCUFRIEND: pin touch **berbagi** dengan pin LCD dan dibaca lewat ADC Arduino. Sketch `diagnose_Touchpins` / `TouchScreen_Calibr_native` mendeteksi pin itu | [S12][S13] |
| SD card | Pin SPI terpisah (SD_SS/DI/DO/SCK), tidak wajib dipakai | [S12] |

**Pinout header (urutan di dokumentasi LCDwiki) [S12]:**

| Pin | Sinyal |
|---|---|
| 1 | LCD_RST |
| 2 | LCD_CS |
| 3 | LCD_RS |
| 4 | LCD_WR |
| 5 | LCD_RD |
| 6 | GND |
| 7 | 5V |
| 8 | 3V3 |
| 9–16 | LCD_D0–D7 |
| 17–20 | SD_SS / SD_DI / SD_DO / SD_SCK |

Kalau dicolok ke Arduino UNO, posisinya mengikuti header UNO:
- LCD_D0/D1 di UNO D8/D9.
- LCD_D2–D7 di UNO D2–D7.
- Kontrol di A0–A4 (RD=A0, WR=A1, RS=A2, CS=A3, RST=A4).

Pola ini konsisten dengan gambar [S12] dan [S25]. Pemetaan A0–A4 **belum terverifikasi** untuk modul kamu, jadi cek silkscreen.

### 3.2 Berapa pin yang dibutuhkan vs tersedia

**Minimum:**
- 8 data + RS + WR = **10 GPIO**.
- Tambah RST = **11**. Disarankan dipakai, tapi bisa diganti rangkaian RC/pull-up (belum terverifikasi).
- CS boleh diikat permanen ke GND kalau bus tidak dipakai bersama. RD diikat ke 3,3 V/HIGH (write-only).
- Opsional: CS sebagai GPIO (12), dan RD sebagai GPIO (13) kalau ingin membaca ID controller.

**GPIO di header 26-pin** [S2] ada 17 buah: PH2, PH3, PH4, PH5, PH6, PH7, PH8, PH9, PC5\*, PC6\*, PC7, PC8, PC9\*, PC10, PC11, PC14, PC15.

\* = **hindari**:
- PC5 dan PC6 adalah strap boot.
- PC9 terhubung ke IRQ PMU lewat R42 [S2].

Sisanya **14 GPIO aman**, lebih dari cukup untuk 11–13 sinyal. Header 13-pin masih menyediakan PC1, PI16, PI6, dan PH10 kalau perlu [S2].

Konsekuensinya, hampir seluruh header 26-pin habis. SPI1, I2C3, dan UART5 tidak bisa dipakai untuk hal lain. Pin USB tambahan di header 13-pin tetap bebas.

**Usulan mapping.** Ini desain saya, **belum terverifikasi** di hardware:

| Sinyal LCD | GPIO | Pin 26-pin | Alasan |
|---|---|---|---|
| D0 | PH2 | 8 | **D0–D7 = PH2…PH9, 8 pin berurutan di satu port** |
| D1 | PH3 | 10 | → driver custom kelak bisa menulis 1 byte dengan 1 akses register |
| D2 | PH4 | 5 | |
| D3 | PH5 | 3 | |
| D4 | PH6 | 23 | |
| D5 | PH7 | 19 | |
| D6 | PH8 | 21 | |
| D7 | PH9 | 24 | |
| RS (D/C) | PC7 | 22 | |
| WR | PC8 | 15 | |
| RST | PC10 | 26 | |
| CS | PC11 | 12 (atau ikat ke GND) | |
| RD | ikat ke 3,3 V (atau PC14, pin 18) | 1/17 | |
| 5V / 3V3 / GND | pin 2/4, 1/17, 6/9/… | | |

Fakta bahwa PH2–PH9 berurutan dan semuanya keluar di header 26-pin saya ambil dari tabel [S2]. Manfaatnya hanya terasa kalau nanti menulis driver/userspace yang menulis register data port H sekaligus, karena `fbtft` standar tetap menulis per-bit. Alamat register PIO H618 **belum terverifikasi**.

Pastikan **tidak ada overlay SPI1/I2C3/UART5 yang aktif**, karena akan bentrok dengan pin di atas. Hal yang sama diingatkan di forum untuk kasus SPI [S6][S8].

### 3.3 Level tegangan (3,3 V)

- GPIO H618 bekerja di 3,3 V.
- Modul MAR3501 punya regulator 3,3 V dan IC level-shift 5V→3,3V [S12][S12-manual]. Di gambar PCB [S12] terlihat dua IC SOIC/TSSOP 20-pin (U2, U3) dan regulator SOT-223.
- Nomor part U2/U3 **belum terverifikasi**. Kemungkinan keluarga '245.

**Risiko:** kalau shifter-nya 74**HC**245 yang diberi Vcc 5 V, ambang input HIGH-nya ±3,5 V, sehingga sinyal 3,3 V dari Zero 3 **bisa tidak terbaca**. Datasheet 74HC belum saya kutip di sini, jadi **belum terverifikasi**. Kalau Vcc-nya 3,3 V atau part-nya 74**LVC**245, aman.

**Yang perlu dicek di modul fisik:**
1. Baca marking U2/U3 (HC245 / LVC245 / lainnya).
2. Ukur tegangan pin Vcc (pin 20) IC tersebut saat modul diberi 5 V.
3. Kalau Vcc = 5 V dan part HC → modul bisa dicoba **hanya diberi 3,3 V** (di beberapa desain, pin 3V3 masuk ke rail 3,3 V dan pin 5V lewat LDO), atau bypass shifter. Ini **belum terverifikasi** dan tergantung skema modul. Skema Altium tersedia di [S12] (file zip), bisa dicek.

Shifter satu arah (A→B) juga membuat **pembacaan balik (RD) tidak mungkin** di sebagian modul. Itu sebabnya identifikasi ID lewat Linux bisa gagal (**belum terverifikasi**).

### 3.4 Identifikasi controller (ILI9486? ILI9481? ILI9488? ST7796?)

Ini penting karena init sequence-nya berbeda.

1. **Cara paling mudah:** colok modul ke **Arduino UNO** (memang didesain untuk itu). Install library **MCUFRIEND_kbv**, lalu jalankan contoh `LCD_ID_readreg` atau `diagnose_TFT_support` [S13]. ID 480×320 yang umum [S13]:

   | ID | Controller |
   |---|---|
   | `0x9481` | ILI9481 |
   | `0x9486` | ILI9486 |
   | `0x9487` | ILI9487 |
   | `0x9488` | ILI9488 |
   | `0x7796` | ST7796 |
   | `0x1581` | R61581 |
   | `0x6814` | RM68140 |
   | `0x5310` | NT35310 |
   | `0x1511` | unknown 320×480 |

2. Cek tulisan di FPC/flex atau stiker. Contoh: modul LCDwiki memakai panel **QD3502** dengan driver ILI9486 dan interface "MCU 8 位" [S12-spec].
3. Dari Linux (hanya kalau RD tersambung dan shifter dua arah): baca register 0xD3 (Read ID4) lewat bit-bang userspace. **belum terverifikasi**, tidak ada contoh siap pakai.

### 3.5 Driver Linux: `fbtft` paralel (satu-satunya jalur "in-kernel")

Fakta dari source kernel (master, staging) [S14]:
- Driver tersedia di `drivers/staging/fbtft`: **`fb_ili9481`, `fb_ili9486`**, `fb_hx8357d`, `fb_ili9341`, dll.
  - **Tidak ada `fb_ili9488` / `fb_st7796`** di mainline. Armbian punya patch ST7796S untuk sunxi-6.6 [S8].
- `FBTFT_REGISTER_DRIVER()` mendaftarkan **SPI driver dan platform driver**. Jadi `compatible = "ilitek,ili9486"` sebagai **platform device (bukan anak SPI)** akan memakai bus GPIO paralel.
- Untuk platform device dengan `buswidth = 8`, write function = **`fbtft_write_gpio8_wr`**. Fungsi ini menulis per-byte dengan `gpiod_set_value()` per bit data (hanya bit yang berubah) lalu toggle WR. Ini **bit-bang murni, tanpa DMA**.
- GPIO yang diminta (nama property DT `<nama>-gpios`): `reset`, `dc`, `rd`, `wr`, `cs`, `latch`, `db` (index 0–15), `led`.
- Polaritas yang tersirat dari kode:
  - `reset` di-set 1 lalu 0, jadi flag-kan **ACTIVE_LOW**.
  - `cs` di-set 1 = "Activate chip", jadi **ACTIVE_LOW**.
  - `wr` di-set 1 = "pulling down /WR", jadi **ACTIVE_LOW**.
  - `dc` ditulis mentah (0 = command), jadi ACTIVE_HIGH.
  - `rd` di-request OUT_LOW logis, jadi flag ACTIVE_LOW supaya fisiknya HIGH (atau ikat RD ke 3,3 V saja).
- Init default `fb_ili9486`: `0xB0 0x00`, sleep-out, pixfmt `0x55` (16 bpp), power/VCOM, gamma, display-on. `regwidth = 8`, 320×480. `rotate` diterjemahkan ke MADCTL (0x80/0x20/0x40/…) [S14].
- `fbtft` masih di **staging**. TODO-nya berbunyi "convert … to drm_simple_display_pipe … fbdev doesn't take any new drivers anymore" [S14]. Driver ini masih dibangun di kernel saat ini, tapi statusnya legacy.
- Alternatif DRM (`TINYDRM_ILI9486`, `DRM_PANEL_MIPI_DBI`) **hanya mendukung SPI** (`depends on DRM && SPI`) [S18]. Patch "mipi-dbi Type B (paralel GPIO)" pernah diajukan ke LKML tahun 2020 [S15b]. Status merge-nya **belum terverifikasi**, dan saya tidak menemukan bukti driver itu ada di kernel sekarang.

Properti DT `fbtft` [S15]: `buswidth`, `regwidth`, `width`, `height`, `rotate`, `bgr`, `fps` (default 20), `txbuflen`, `init` (0x1000000 = command, 0x2000000 = delay ms), `db-gpios`, `wr-gpios`, `dc-gpios`, `reset-gpios`, `cs-gpios`, `led-gpios`, `debug`.

**Contoh overlay** (rakitan saya dari properti di atas + pola overlay Zero 3 di forum [S6]). **BELUM TERVERIFIKASI, belum pernah dicoba di H618.** Nomor port: A=0 … C=2 … H=7, I=8 [S8, penjelasan Ryzer].

```dts
/dts-v1/;
/plugin/;
/ {
    compatible = "allwinner,sun50i-h616";   /* prefix overlay Armbian untuk Zero 3 = sun50i-h616 [S6] */

    fragment@0 {
        target-path = "/";
        __overlay__ {
            uno_tft: uno-tft {
                compatible = "ilitek,ili9486";      /* fb_ili9486 sebagai platform device */
                buswidth = <8>;
                regwidth = <8>;
                width = <320>;
                height = <480>;
                rotate = <90>;                     /* landscape 480x320 */
                bgr;                               /* hapus kalau merah/biru tertukar */
                fps = <30>;
                txbuflen = <32768>;
                /* D0..D7 = PH2..PH9 */
                db-gpios = <&pio 7 2 0>, <&pio 7 3 0>, <&pio 7 4 0>, <&pio 7 5 0>,
                           <&pio 7 6 0>, <&pio 7 7 0>, <&pio 7 8 0>, <&pio 7 9 0>;
                dc-gpios    = <&pio 2 7 0>;   /* PC7  = RS  */
                wr-gpios    = <&pio 2 8 1>;   /* PC8  = WR  (active low) */
                reset-gpios = <&pio 2 10 1>;  /* PC10 = RST (active low) */
                cs-gpios    = <&pio 2 11 1>;  /* PC11 = CS  (active low) — atau hapus & ikat CS ke GND */
                debug = <0>;
            };
        };
    };
};
```

Pasang dengan `sudo armbian-add-overlay uno-tft.dts`, lalu reboot dan cek `dmesg | grep -i fb_ili` serta `/dev/fb*` [S6].

Masalah yang mungkin muncul:
- Dengan kernel ≥6.12 mungkin perlu node `pinctrl` untuk pin-pin tersebut [S6 hal. 2].
- Kalau controller-nya ILI9481 → `compatible = "ilitek,ili9481"`.
- Kalau ILI9488/ST7796 tidak ada driver fbtft mainline. Coba `fb_ili9486` + property `init = <…>` dengan sequence dari Arduino/MCUFRIEND (**belum terverifikasi**).

### 3.6 Framerate realistis

Data pembanding:
- **RPi lama** dengan display paralel 8-bit (itdb28, 320×240) di fbtft: **±3,98 MB/s, 12–19 fps**, "DMA doesn't apply here" [S15c].
- Satu frame 480×320×16 bit = **307.200 byte** (hitungan saya).
  - Pada 4 MB/s → ±13 fps full-screen (teoretis).
  - Pada 1 MB/s → ±3 fps.
- Di H618, setiap `gpiod_set_value()` melewati gpiolib dan pinctrl sunxi (read-modify-write register). Throughput nyata **belum terverifikasi**. Perkiraan kasar saya: orde 1–4 MB/s, jadi **±3–13 fps untuk update layar penuh**.
- Untuk terminal teks, fbtft hanya mengirim baris yang berubah (deferred I/O). Mengetik terasa oke. Scroll penuh (misalnya `dmesg`, `cat` file panjang) akan terlihat "menyapu" atau lag.
- Dengan SPI di Zero 3, panel ILI9486 Waveshare-style dilaporkan stabil di 46 MHz SPI [S6 hal. 2] (±5,75 MB/s teoretis), jadi kemungkinan lebih cepat daripada paralel bit-bang.
- Jalur cepat paralel: driver custom yang menulis 8 bit sekaligus ke register data port H (PH2–PH9) lewat `/dev/mem` atau modul kernel sendiri, dengan userspace "fbcp-style" menyalin framebuffer virtual. Throughput bisa jauh lebih tinggi, tapi ini **proyek sendiri, belum terverifikasi**.

### 3.7 Touch

- Touch resistif MCUFRIEND dibaca lewat **ADC** (A1–A3 di UNO), dengan pin berbagi dengan LCD [S13]. Header Zero 3 **tidak menyediakan input ADC** (tidak ada di tabel pinout [S2]).
- Jadi touch modul ini **praktis tidak bisa dipakai** tanpa ADC eksternal (mis. I2C ADC) plus driver/daemon sendiri. Ini **belum terverifikasi**, dan juga makan pin I2C yang sudah terpakai untuk data bus.
- Untuk pinguterm (terminal + keyboard fisik) touch tidak wajib. Abaikan saja.

### 3.8 Console di LCD (fbcon)

- Kalau HDMI aktif, `sun4i-drm` biasanya mengambil **fb0** dan LCD tambahan muncul sebagai **fb1** [S6 hal. 2, dmesg contoh: `fb0: sun4i-drmdrmfb`, `fb1: ili9486drmfb`].
- Map console ke LCD: tambahkan `fbcon=map:1` di cmdline kernel. Di Armbian, cmdline biasanya diatur lewat `extraargs=` di `/boot/armbianEnv.txt` (**belum terverifikasi**).
  - Arti `map:<digit>`: digit = indeks `/proc/fb` per console [S20].
  - Kalau angkanya lebih besar dari jumlah fb yang ada, fbcon tidak mengambil console. Remap saat runtime bisa dengan `con2fbmap` [S20].
- Rotasi console: `fbcon=rotate:1` (90° CW) / `3` (270°), atau runtime lewat `echo 1 > /sys/class/graphics/fbcon/rotate_all`. Butuh "Framebuffer Console Rotation" di-compile [S20]. Lebih efisien pakai `rotate` di driver (fbtft men-set MADCTL) daripada rotasi fbcon.
- Driver LCD termuat sebagai modul beberapa detik setelah boot (contoh: 6,7 s [S6]). Pesan boot awal tetap ke HDMI/serial. Untuk headless murni, nonaktifkan HDMI agar LCD jadi fb0 (**belum terverifikasi**).

---

## 4. Alternatif kalau shield UNO terlalu merepotkan

| Opsi | Cara | Pro | Kontra |
|---|---|---|---|
| **A. Bridge RP2040 (Pico)** | Pico mendorong shield paralel via **PIO+DMA**. Contoh nyata: shield Kuman ILI9486 3.5" di Pico, D0–D7 = GPIO14–21 berurutan, CS/RS/WR/RD = GPIO10–13 [S16]. Ke Zero 3 lewat USB dengan protokol **GUD** (driver kernel `DRM_GUD`, modul `gud`, kompresi LZ4) [S17] | Bebas dari bit-bang Linux, panel bisa di-refresh cepat secara lokal, header Zero 3 tetap kosong, jadi "monitor USB" yang muncul sebagai DRM biasa | Firmware `gud-pico` hanya untuk Pimoroni Pico Display dan **sudah diarsip (Jan 2025)**, GUD tanpa maintainer [S17] → harus porting ke ILI9486 paralel sendiri. USB Pico full-speed 12 Mbit/s ≈ maks ±1,5 MB/s mentah (hitungan saya) → full-frame tanpa kompresi ±3–4 fps. Untuk teks, LZ4 + damage rect membantu (**belum terverifikasi**). Level shifter shield tetap harus dicek (Pico juga 3,3 V) |
| **B. Bridge ESP32-S3** | Peripheral LCD i80 + USB OTG | Hardware mampu | Tidak ada firmware "USB display untuk Linux" siap pakai yang saya temukan → **belum terverifikasi**, effort tinggi |
| **C. Ganti ke LCD SPI gaya RPi** (MPI3501 / Waveshare 3.5" A, ILI9486 + XPT2046) | Driver DRM `ili9486` (`compatible = "waveshare,rpi-lcd-35"`) + `ads7846` untuk touch | **Terbukti jalan di Zero 3** (LCD + touch) oleh user WDR_s, SPI 46 MHz, kernel 6.12.35 [S6]. Touch resistif via XPT2046 jalan. Cuma butuh pin SPI1 + 3 GPIO. Driver DRM modern | Varian Waveshare punya chip SPI→paralel 16-bit, jadi driver harus cocok [S6]. Overlay perlu disesuaikan. Warna kadang perlu `bgr`. Lihat §5 soal orientasi colokan |
| **D. LCD HDMI 3.5"** (MPI3508) | micro-HDMI ke HDMI | **Nol driver**, >60 fps, console langsung jalan [S19d]. Konsumsi 0,20 A × 5 V | Butuh kabel/adapter micro-HDMI (makan ruang). Touch-nya "hanya untuk Raspberry Pi" (lewat header GPIO) [S19d]. PCB 85,5 × 60,6 mm, lebih besar [S19d] |

**Saran pribadi** (opini, bukan fakta bersumber):
- Coba shield UNO dulu dengan overlay §3.5. Biayanya cuma kabel dan waktu.
- Kalau framerate/level shifter bermasalah, opsi **C** adalah jalur paling sedikit risikonya untuk device saku.
- Opsi **D** dipilih kalau ruang casing cukup untuk konektor HDMI.

---

## 5. Catatan untuk opsi C (HAT SPI RPi di header 26-pin)

- Fungsi pin 1–26 Zero 3 cocok dengan RPi untuk power dan SPI [S2][S19]:
  - 19 = MOSI, 21 = MISO, 23 = CLK
  - 24 = LCD_CS (Zero 3: PH9 = SPI1_CS1)
  - 26 = TP_CS (Zero 3: PC10 GPIO)
  - 18 = LCD_RS (PC14), 22 = RST (PC7), 11 = TP_IRQ (PC6)
- Overlay yang terbukti jalan "directly on the board" [S6 hal. 2]:
  - `cs-gpios = <&pio 7 9 0>, <&pio 2 10 0>`
  - `compatible = "waveshare,rpi-lcd-35"`, `spi-max-frequency = <46000000>`, `rotate = <270>`
  - `reset-gpios = <&pio 2 7 0>` (PC7), `dc-gpios = <&pio 2 14 0>` (PC14)
  - `dma-names = ""` (DMA dimatikan supaya tidak freeze)
  - ads7846 dengan `interrupts = <2 6 2>` / `pendown-gpio = <&pio 2 6 1>` (PC6)
  - Catatan: **TP_IRQ jatuh di PC6, yaitu strap boot** [S2]. Di laporan itu tetap jalan, tapi perlu diingat.
- **Orientasi fisik:** dari DXF resmi, **pin 1 Zero 3 ada di baris luar (dekat tepi board)** [S1]. Di Raspberry Pi, pin ganjil biasanya di baris dalam (**belum terverifikasi** dari sumber primer di riset ini). Kalau benar, HAT yang dicolok dengan pin 1 = pin 1 akan **menggantung keluar board**, tidak menumpuk di atasnya. Ini penting untuk desain casing, jadi **verifikasi fisik dulu**. Forum hanya bilang "just plug it in the correct orientation" [S6].
- Hanya 26 dari 40 pin HAT yang terpakai [S19]. Sisa 14 pin female HAT menggantung bebas.

---

## 6. UX console 480×320

Ukuran font Terminus di `console-setup`:
- **Terminus**: 6x12, 8x14, 8x16, 10x20, 12x24, 14x28, 16x32.
- **TerminusBold**: 8x14 s/d 16x32.

Diatur via `FONTFACE`/`FONTSIZE` di `/etc/default/console-setup` [S20b].

Grid karakter (hitungan saya):

| Font | Landscape 480×320 | Portrait 320×480 | Kesan |
|---|---|---|---|
| Terminus 6x12 | **80×26** | 53×40 | 80 kolom penuh, kecil tapi tajam di 3.5" |
| Terminus 8x14 | 60×22 | 40×34 | |
| Terminus 8x16 | **60×20** | 40×30 | paling nyaman dibaca |
| Terminus 10x20 | 48×16 | 32×24 | |
| Terminus 12x24 | 40×13 | 26×20 | |

Font bawaan kernel (sebelum console-setup jalan) bisa dipilih dengan `fbcon=font:` (mis. `VGA8x16`, `6x10`, `TER16x32`) [S20]. Catatan dari sumber yang sama: tidak semua driver mendukung lebar font yang bukan kelipatan 8 [S20]. Terminus 6x12 dan 10x20 lebarnya bukan kelipatan 8, jadi tes dulu dengan fbtft (**belum terverifikasi**).

Tips (opini/praktik umum, **belum terverifikasi** spesifik untuk setup ini):
- Pakai `tmux` dengan status bar 1 baris. Split hanya vertikal, karena 26 baris sudah sempit.
- Set `set -g status-interval 0`/jarang supaya mengurangi redraw di LCD lambat.
- Hindari aplikasi dengan full-screen redraw terus-menerus (`htop` dengan interval cepat, animasi).
- Rotasi: lebih baik di driver (`rotate = <90>`/`<270>`) daripada `fbcon=rotate`.
- Kalau sering kerja via SSH ke mesin lain, `mosh` lebih hemat redraw.

---

## 7. Ukuran fisik modul 3.5"

### 7.1 Shield UNO (MAR3501/MAR3502, LCDwiki) — modul yang kamu punya kemungkinan mirip

| Item | Nilai | Sumber |
|---|---|---|
| PCB | **85,49 × 55,63 mm** | [S12] gambar MAR3502-size |
| Active area | **73,44 × 48,96 mm** | [S12] |
| Modul LCD (glass+backlight, tanpa FPC) | **55,5 × 84,96 × 3,7 ±0,1 mm** | [S12-spec] QD3502 |
| Header atas (J2 8-pin: …D2–D7, J1 8-pin: D0, D1, SD_*) | baris pin **3,56 mm** dari tepi panjang. Pad kotak J2 (LCD_D7) **38,41 mm** dan pad kotak J1 **16,50 mm** dari tepi kanan | [S12] gambar |
| Header bawah (J3 kontrol RST/CS/RS/WR/RD, J4 GND/5V/3V3) | baris pin **3,75 mm** dari tepi panjang lain. Pad kotak J3 (LCD_RD) **43,30 mm** dan pad kotak J4 (3V3) **25,47 mm** dari tepi kanan | [S12] gambar |
| Slot microSD | di sisi belakang PCB, dekat tepi kanan | [S12] gambar |
| Berat | 44 g (touch) / 55 g (non-touch) | [S12] |
| Tebal total (PCB + LCD + pin header male di bawah) | **belum terverifikasi**. Perkiraan: 3,7 (LCM) + ±1,6 (PCB) + komponen/pin. Ukur fisik! | — |

Shield UNO punya **pin male menghadap ke bawah** (untuk masuk socket UNO). Untuk ke Zero 3 perlu salah satu:
- kabel Dupont female-female,
- PCB adapter kecil,
- atau solder kabel langsung.

Sinyalnya tidak bisa "colok langsung" ke header 26-pin.

### 7.2 Modul SPI gaya RPi (untuk opsi C)

**MPI3501 (LCDwiki)** [S19b]:
- PCB **85,42 × 55,60 mm**.
- Backlight 84,96 × 55,60. Touch panel 84,36 × 55,00. AA 73,44 × 48,96.
- Gambar side view: tumpukan 3,7 / 4,7 / 6,3 mm dan total **19,88 mm** termasuk header female.
  - Interpretasi saya: 6,3 = LCD+PCB, 19,88 = sampai ujung header. Interpretasi ini **belum terverifikasi**, cek gambar aslinya.
- Header 2×13 female: baris pertama **0,855 mm** dari tepi panjang, lebar blok 5,1 mm, panjang 33,2 mm, ujung blok 45,28 mm dari tepi pendek bawah.
- Toleransi umum ±0,2.

**Waveshare 3.5" RPi LCD (A)** [S19c]:
- Outline **85,06 × 56,21 mm**, area display 74,24 × 49,76 mm.
- Tebal tidak dicantumkan.
- Arus ±150 mA [S19].

**MHS-3.5 (MHS3528)** [S19e]:
- PCB 85,42 × 55,60, AA 48,96 × 73,44.
- SPI s/d 125 MHz, ±50 Hz di RPi.

### 7.3 HDMI (opsi D)

**MPI3508**: 85,5 × 60,6 mm, 480×320 fisik, >60 fps, 0,20 A × 5 V. Tebal dan posisi konektor HDMI **belum terverifikasi** [S19d].

---

## 8. Risiko terbesar

1. **Belum ada bukti shield UNO paralel jalan di H618/Linux modern.** Semua sukses LCD di Zero 3 yang saya temukan memakai SPI [S6][S9][S10]. Jalur fbtft paralel masuk akal dari kode [S14], tapi belum ada yang mencoba (setidaknya tidak dilaporkan).
2. **Framerate bit-bang** bisa ±3–13 fps full-screen (estimasi). Scroll terminal akan terasa lambat.
3. **Level shifter** shield mungkin tidak menerima logika 3,3 V (tergantung part dan Vcc). Cek U2/U3.
4. **Touch shield tidak bisa dipakai** tanpa ADC eksternal.
5. **Hampir semua GPIO header 26-pin habis** (SPI/I2C/UART tidak tersisa). Pin strap PC5/PC6 dan PC9 (IRQ PMU) harus dihindari.
6. **Kernel regressions**: LCD SPI di Zero 3 pernah rusak di 6.12.20–6.12.30 [S6]. Varian 4 GB pernah gagal boot di build nightly tertentu [S6].
7. **Thermal**: butuh heatsink. Ruang casing di atas SoC harus disiapkan.
8. **Tinggi board 13,8 mm** (USB-A/RJ45 tegak) menentukan tebal casing. Pertimbangkan desolder RJ45 kalau tidak dipakai.

---

## Sumber

- **[S1]** Orange Pi, mechanical drawing "ZERO3 PCBA" (RAR: `TOP(2).dxf`, `BOT(2).dxf`, `pcb-assy_asm.stp`, `ZERO3 PCBA 说明.pptx`) — https://drive.google.com/file/d/1u6ZHJhu55JgIeD060Urg-WepkxOvwAaa/view (link resmi dari [S2]). Analisis DXF/STEP dilakukan sendiri.
- **[S2]** DeepBlue Embedded, "Orange Pi Zero 3 Pinout, Datasheet & Schematic" — https://deepbluembedded.com/orange-pi-zero-3-pinout-datasheet-schematic/
- **[S3]** CNX Software, "Orange Pi Zero 3 Allwinner H618 SBC ships with up to 4GB RAM" (2023-07-03) — https://www.cnx-software.com/2023/07/03/orange-pi-zero-3-allwinner-h618-sbc-ships-with-up-to-4gb-ram/
- **[S4]** Tao of Mac, "The Orange Pi Zero 3" (2024-03-09) — https://taoofmac.com/space/blog/2024/03/09/2000
- **[S5]** Armbian, Orange Pi Zero 3 download page — https://www.armbian.com/orange-pi-zero-3/
- **[S6]** Armbian forum, "Orange Pi Zero 3 ili9486 TFT LCD" hal. 1–4 — https://forum.armbian.com/topic/46824-orange-pi-zero-3-ili9486-tft-lcd/ (…/page/2/, …/page/3/, …/page/4/)
- **[S7]** Armbian forum, "Orange Pi Zero 3 ili9486 TFT LCD (Waveshare 3.5A)" — https://forum.armbian.com/topic/54743-orange-pi-zero-3-ili9486-tft-lcd-waveshare-35a
- **[S8]** Armbian forum, "ST7796 display w/ OPiZ3" — https://forum.armbian.com/topic/48441-st7796-display-w-opiz3/
- **[S9]** Armbian forum, "OrangePi Zero 2W wrong color display on MPI3501" — https://forum.armbian.com/topic/52880-orangepi-zero-2w-wrong-color-display-on-mpi3501/
- **[S10]** Armbian forum, "Orange Pi Zero 2W with Waveshare 3.5inch TFT" — https://forum.armbian.com/topic/58025-orange-pi-zero-2w-with-waveshare-35inch-tft/
- **[S12]** LCDwiki, "3.5inch Arduino Display-UNO" (MAR3501/MAR3502) — http://www.lcdwiki.com/3.5inch_Arduino_Display-UNO ; gambar ukuran: https://www.lcdwiki.com/images/8/84/MAR3502-size.PNG ; **[S12-manual]** https://www.lcdwiki.com/res/MAR3501/3.5inch_Arduino_8BIT_Module_MAR3501_User_Manual_EN.pdf ; **[S12-spec]** QD3502 spec: https://www.lcdwiki.com/res/MAR3501/QD-TFT3502%20specification_v1.1.pdf ; skema Altium: https://www.lcdwiki.com/res/MAR3501/Altium_3.5_44pin_QD-TFT3501_Package_library.zip
- **[S13]** MCUFRIEND_kbv — https://github.com/prenticedavid/MCUFRIEND_kbv ; daftar ID: https://raw.githubusercontent.com/prenticedavid/MCUFRIEND_kbv/master/extras/mcufriend_how_to.txt
- **[S14]** Linux kernel source, `drivers/staging/fbtft/` (`fbtft-io.c`, `fbtft-core.c`, `fbtft.h`, `fb_ili9486.c`, `Makefile`, `TODO`) — https://github.com/torvalds/linux/tree/master/drivers/staging/fbtft
- **[S15]** notro/fbtft wiki, Device Tree — https://github.com/notro/fbtft/wiki/Device-Tree ; **[S15b]** LKML "drm/mipi-dbi: Add support for Type B" (2020) — https://lore.kernel.org/lkml/1606991293-29539-2-git-send-email-mikhail_durnev@mentor.com/t/ ; **[S15c]** fbtft wiki Performance — https://github.com/notro/fbtft/wiki/Performance
- **[S16]** BitBank, "Breathing new life into an old LCD shield" (RP2040 PIO) — https://bitbanksoftware.blogspot.com/2022/07/breathing-new-life-into-old-lcd-shield.html
- **[S17]** GUD: https://github.com/notro/gud/wiki ; https://github.com/notro/gud-pico ; kernel `drivers/gpu/drm/gud/Kconfig` — https://github.com/torvalds/linux/blob/master/drivers/gpu/drm/gud/Kconfig
- **[S18]** Kernel `drivers/gpu/drm/tiny/Kconfig` (TINYDRM_ILI9486, DRM_PANEL_MIPI_DBI depends on SPI) — https://github.com/torvalds/linux/blob/master/drivers/gpu/drm/tiny/Kconfig
- **[S19]** Waveshare 3.5inch RPi LCD (A) wiki — https://www.waveshare.com/wiki/3.5inch_RPi_LCD_(A) ; **[S19b]** LCDwiki MPI3501 — http://www.lcdwiki.com/3.5inch_RPi_Display + drawing https://www.lcdwiki.com/res/MPI3501/3.5inch-MPI3501.pdf ; **[S19c]** Waveshare dimension image — https://www.waveshare.com/img/devkit/LCD/3.5inch-RPi-LCD-A/Exterior-Size.jpg ; **[S19d]** LCDwiki MPI3508 — http://www.lcdwiki.com/3.5inch_HDMI_Display-B ; **[S19e]** LCDwiki MHS-3.5 — http://www.lcdwiki.com/MHS-3.5inch_RPi_Display
- **[S20]** Kernel docs, Framebuffer console — https://docs.kernel.org/fb/fbcon.html ; **[S20b]** console-setup(5) — https://manpages.debian.org/bookworm/console-setup/console-setup.5.en.html
- **[S21]** DietPi release notes v8.24 / v9.0 / v9.4 — https://dietpi.com/docs/releases/v8_24/ , https://dietpi.com/docs/releases/v9_0/ , https://dietpi.com/docs/releases/v9_4/
- **[S22]** Thermal (forum, anekdotal): Manjaro forum https://forum.manjaro.org/t/support-for-orangepi-zero2-h616-ddr3-zero3-and-zero-2w-h618-lpddr4/154679?page=4 ; Armbian forum https://forum.armbian.com/topic/29202-orange-pi-zero-3/page/10/ (isi diambil dari ringkasan hasil pencarian, halaman tidak saya buka langsung → anggap **belum terverifikasi**)
- **[S23]** LKML, "[PATCH 3/3] arm64: dts: allwinner: h616: Add OrangePi Zero 3 board support" — https://lkml.iu.edu/hypermail/linux/kernel/2307.3/09310.html
- **[S24]** Armbian forum thread Orange Pi Zero 3 (nama image vendor `…ubuntu_jammy_server_linux6.1.31`) — https://forum.armbian.com/topic/29202-orange-pi-zero-3/ (dari ringkasan hasil pencarian, **belum terverifikasi** langsung)
- **[S25]** Makerguides, Arduino UNO + ILI9486 (pemetaan D0–D7 ke pin UNO 8,9,2–7) — https://www.makerguides.com/es/arduino-uno-and-ili9486-tft-display-module/ (dari ringkasan hasil pencarian)
