# Riset 01 – PocketTerm35 / PocketTerm35-Pi4 (Waveshare)

Tanggal riset: 2026-12-11. Setiap fakta diberi sumber. Yang tidak bisa dicek ditandai **belum terverifikasi**.

> **Intinya:** PocketTerm35 bukan proyek DIY/open-source cetak 3D. Ini **produk komersial Waveshare** (rilis sekitar April 2026). Casingnya **aluminium CNC (depan) + plastik PC+ABS (belakang)**, bukan hasil print. Waveshare cuma membagikan **model 3D STEP** untuk referensi. Belum ada repo GitHub resmi, belum ada file cetak resmi, dan tidak ada lisensi open-source yang dinyatakan.

Sumber utama:
- Dokumen resmi: https://docs.waveshare.com/PocketTerm35 (subhalaman: `/Assembly-Guide`, `/Software-Guide`, `/FAQ`, `/Resources-And-Documents`)
- Halaman produk: https://www.waveshare.com/pocketterm35.htm
- CNX Software (14 Apr 2026): https://www.cnx-software.com/2026/04/14/pocketterm35-a-raspberry-pi-4-5-based-handheld-linux-terminal-with-3-5-inch-touch-display-and-built-in-keyboard/
- LinuxGizmos (11 Apr 2026): https://linuxgizmos.com/pocketterm35-pi5-handheld-linux-terminal-with-raspberry-pi-5-and-3-5-display/
- Ulasan Geeky Gadgets: https://www.geeky-gadgets.com/waveshare-pocketterm35-review/
- Analisis sendiri atas file resmi `PocketTerm35-resources.zip` dan `3.5HDMI_E_DTBO.zip` dari files.waveshare.com (lihat §2 dan §4)

Situs yang gagal di-fetch: Hackster (403), Liliputing (403), MakerWorld (403), The Pi Hut (429). Isinya hanya dikutip lewat cuplikan hasil pencarian.

---

## 1. Pembuat, publikasi, lisensi, varian

| Item | Detail | Sumber |
|---|---|---|
| Pembuat | Waveshare (Shenzhen) | docs.waveshare.com/PocketTerm35 |
| Nama internal di CAD | File STEP diekspor dari Creo, pembuat file "xiaojisheng", tanggal 2026-06-29. Nama part-nya `GAMEPI35-BACK_SHELL`, `GAMEPI35-MAIN-PCB`, `RPI_HANDHELD_PC-PCBA`, `POCKETTERM35-KEYBOARD`, `POCKETTERM35_PANEL`. Kemungkinan desainnya turunan platform "GamePi35" Waveshare (**dugaan, belum terverifikasi**) | Header dan entitas PRODUCT di `PocketTerm35-3D.stp` |
| Lisensi | Tidak dinyatakan; tidak ada repo open-source resmi (**belum terverifikasi** bahwa memang tidak ada) | Pencarian GitHub; halaman Resources hanya menautkan github.com/waveshareteam (org umum) |
| Rilis | Mulai diberitakan 11–14 April 2026 | LinuxGizmos, CNX |

### Varian / SKU (docs resmi)
| SKU | Nama | Isi |
|---|---|---|
| 34459 / 34460 / 34461 | PocketTerm35-Pi4 (US/EU/UK) | Pi 4B **2GB**, PI4-HEATSINK-SET, microSD 64GB berisi OS, baterai 5000mAh, adaptor 27W |
| 34462 / 34463 / 34464 | PocketTerm35-Pi5 (US/EU/UK) | Pi 5 **1GB**, Pi5-Active-Cooler-B, microSD 64GB, baterai 5000mAh |
| 34032 | PocketTerm35-RPI-ACCE (Kit B) | Unit + aksesori + baterai 5000mAh, tanpa Pi/SD |
| 34031 | PocketTerm35-RPI-ACCE-EN (Kit A) | Unit + aksesori saja, tanpa Pi, baterai, atau SD |

Harga: rentang di toko Waveshare **$87.99–$181.99** (waveshare.com/pocketterm35.htm). CNX mencatat $87.99–$179.99. LinuxGizmos menyebut Pi5 **$148.99** dan Pi4 **$179.99**. Liliputing (lewat cuplikan pencarian) menyebut Pi4 $180. Harga per SKU di halaman resmi **belum terverifikasi**.

---

## 2. BOM / hardware

| Komponen | Detail | Sumber |
|---|---|---|
| SBC | Raspberry Pi 4B atau Pi 5 (Pi full-size, bukan CM) | docs, CNX |
| Display | **3.5" IPS 640×480, antarmuka HDMI** (micro-HDMI Pi → adaptor micro-HDMI → kabel HDMI 120 mm internal). Optical bonding, kaca G+G 6H | waveshare.com/pocketterm35.htm, Assembly Guide |
| Bukti HDMI | Di FAQ, outputnya disebut `HDMI-A-1` (`wlr-randr --output HDMI-A-1 --off`) | FAQ |
| Modul layar | File DTBO-nya bernama `3.5HDMI_E_DTBO` → panelnya kemungkinan sama dengan **Waveshare 3.5inch HDMI LCD (E)** (640×480 IPS) (**dugaan kuat, belum terverifikasi resmi**) | https://files.waveshare.com/wiki/common/3.5HDMI_E_DTBO.zip, https://www.waveshare.com/wiki/3.5inch_HDMI_LCD_(E) |
| Controller LCD/scaler | **belum terverifikasi** (tidak disebut di mana pun) | – |
| Touch | 5 titik kapasitif via **I2C**. Hasil decompile DTBO: `compatible = "goodix,gt911"` → **Goodix GT911**, alamat I2C 0x14 (overlay Pi4) atau 0x14/0x5d (Pi5), IRQ **GPIO4**, area 70×53 mm, 640×480 | Decompile `waveshare-35dpi-4b/5b.dtbo` dengan `dtc`; FAQ (GPIO2/3/4 dipakai touch) |
| Koneksi Pi ↔ board | Pi dipasang di standoff kuningan; GPIO tersambung lewat **pogo pin** di PCBA (bukan header solder) | FAQ, Assembly Guide |
| Keyboard | **67 tombol QWERTY silikon (rubber dome)** + D-pad, X/Y/A/B, L/R, Start, Select | waveshare.com, CNX, Geeky Gadgets |
| Controller keyboard | **RP2040** (keyboard, brightness, volume). Masuk ke Pi sebagai **USB HID lewat port USB-C/OTG Pi** (adaptor Type-C male → PH1.25 4P + kabel 1.27H 4P 15 cm), jadi perlu `dtoverlay=dwc2,dr_mode=host` | FAQ #6, Assembly Guide |
| Firmware keyboard / keymap | **belum terverifikasi** (tidak dipublikasikan) | – |
| Baterai | 1× **Li-polymer 3.7 V 5000 mAh**, konektor **PH2.0 2-pin**. Ukuran pengganti yang disarankan ±**67×55×12 mm**, discharge ≥3 A, proteksi OCP ≥5 A. Waspadai polaritas pack pihak ketiga (merah = +) | docs utama |
| Charger/UPS | "UPS power management" built-in (bisa charge sambil dipakai), charging **USB-C**, 4 LED level baterai. Chip charger/boost **belum terverifikasi**; spesifikasi arus/tegangan input juga **belum terverifikasi** (kit hanya menyertakan adaptor 27W) | waveshare.com, Geeky Gadgets |
| Tombol power | Tombol atas: tekan singkat = ON, tekan dua kali = cut power. Pi5 punya tombol silikon samping yang diteruskan ke tombol power Pi5. Juga ada tombol Reset dan BOOT (RP2040) | CNX, FAQ, Assembly Guide |
| Audio | Speaker 8 Ω 2 W (konektor PH1.25 4P) + jack 3.5 mm. Audio diambil dari HDMI | waveshare.com, FAQ #7 |
| Ekspansi | Header I2C. Pi5 bisa M.2 lewat Waveshare **PCIe TO M.2 Board (E)**. Batas tinggi add-on **2.5 mm** di atas komponen tertinggi Pi | docs utama |
| Baut | 6× **PM2.5×12** hitam (tutup belakang); 4× **PM2.5×4** round-head (Pi ke PCBA); **KM2×5** hitam (panel samping, jumlah **belum terverifikasi**). Obeng disertakan | Assembly Guide |
| Isi kit (aksesori) | Unit utama, panel samping Pi4, panel samping Pi5, adaptor micro-HDMI, adaptor Type-C→PH1.25 4P, kabel 1.27H 4P 15 cm, kabel HDMI 120 mm, baterai (opsional), set baut, obeng, tombol silikon Pi5, cap tombol hitam | Assembly Guide |
| Part dalam STEP | Antara lain `HP2_0-2PIN-SMT-HORIZONTAL` (konektor baterai), `SW-DTSM-63N-V-6X6X10MM` (tactile switch), `SMTSO-M2_5-4ET` (standoff SMT M2.5 tinggi 4 mm), FPC `0_5MM-10PIN` | `PocketTerm35-3D.stp` |
| Berat | **belum terverifikasi** (tidak disebut di sumber mana pun) | – |

---

## 3. Enclosure

| Item | Detail | Sumber |
|---|---|---|
| Dimensi | **168.5 × 93.5 × 37 mm** (L×W×H); tebal bervariasi **21.6–37 mm** (bagian keyboard lebih tipis, punuk Pi lebih tebal) | docs utama, waveshare.com, CNX |
| Form factor | **Slab** (bukan clamshell/engsel), portrait: layar di atas, keyboard di bawah, Pi menempel di belakang/atas | foto produk, CNX |
| Material | Depan: **aluminium CNC**. Belakang: **PC+ABS** (injeksi, bukan print) | waveshare.com, CNX |
| Jumlah part casing | Unit utama (panel depan), tutup belakang (`GAMEPI35-BACK_SHELL`), panel samping Pi4 *atau* Pi5 (`GAMEPI35-BAFFLE_PI5`). Total pasti **belum terverifikasi** | Assembly Guide, STEP |
| Perakitan | Lepas 6 baut belakang → pasang kabel HDMI/USB → pasang Pi di standoff dengan 4 baut (pogo pin harus pas) → baterai PH2.0 + double tape → speaker + tombol silikon → tutup → panel samping KM2×5. Peringatan: konektor 4P keyboard **jangan** tertukar ke port audio | Assembly Guide |
| Port terbuka | Samping kanan: Gigabit Ethernet, USB 3.0, USB 2.0 (port asli Pi lewat panel samping). Depan/atas: USB-C charging, jack 3.5 mm, tombol power. Belakang: grill speaker, tombol BOOT dan Reset. Atas: LED status | LinuxGizmos, CNX |
| HDMI keluar | **Tidak** ada (micro-HDMI Pi dipakai ke layar internal; ada pembaca yang mengeluhkan ini) | Komentar CNX |
| Print settings | Tidak berlaku (bukan produk cetak). Ada **mod komunitas** "PocketTerm35 back cover" oleh *Hacker Gadgets AIO* di MakerWorld (ditautkan resmi oleh Waveshare); detail dan setting cetaknya **belum terverifikasi** (403) | https://makerworld.com/en/models/3389183 |
| File 3D resmi | `PocketTerm35-resources.zip` → `PocketTerm35-3D.stp` (15.1 MB, assembly lengkap). Bisa dipakai untuk mengukur ulang | https://files.waveshare.com/wiki/PocketTerm35/PocketTerm35-resources.zip |

---

## 4. Software

| Item | Detail | Sumber |
|---|---|---|
| OS | Raspberry Pi OS (Bookworm/Trixie, Wayland). Ada **image siap pakai** PocketTerm35-Pi4-Pi5 (Google Drive), login `pi` / `raspberry`. RetroPie juga didukung; ada video komunitas yang memasang Kali | Software Guide, FAQ, Resources |
| `config.txt` (image resmi RPi OS) | `dtparam=i2c_arm=on`, `dtoverlay=waveshare-35dpi-4b`, `dtoverlay=waveshare-35dpi-5b`, `dtoverlay=dwc2,dr_mode=host`, lalu salin `.dtbo` ke `/boot/overlays/` | Software Guide |
| Isi overlay | Overlay `waveshare-35dpi-*` **hanya mendaftarkan touch GT911 di i2c1**. Videonya lewat HDMI standar, tanpa driver fbtft/SPI | Decompile DTBO |
| Keyboard | USB HID dari RP2040 lewat OTG, perlu `dwc2,dr_mode=host`. Fn+C = layar on/off, Fn+- = turunkan brightness | FAQ #4, #6, #10 |
| Keyboard virtual | Squeekboard (Bookworm) | FAQ #9 |
| Layar off via CLI | `wlr-randr --output HDMI-A-1 --off/--on` | FAQ #4 |
| Pi5 + baterai | Tambahkan `PSU_MAX_CURRENT=5000` via `rpi-eeprom-config` (tidak ada USB-PD dari UPS); `NET_INSTALL_AT_POWER_ON=0` untuk mencegah layar rusak saat boot | FAQ #3, #8 |
| Shutdown | Matikan via OS, lalu tekan tombol atas dua kali untuk cut power | FAQ #2 |
| Monitoring baterai di OS / safe-shutdown otomatis | **belum terverifikasi** (tidak didokumentasikan; hanya ada LED baterai) | – |
| Font konsol / config terminal | **belum terverifikasi** (tidak dibahas; default desktop RPi OS) | – |
| Suhu | Normal di bawah 60 °C | FAQ #10 |

---

## 5. Masalah, komentar builder, mod

- **Daya tahan baterai:** tidak ada angka terukur di sumber mana pun. Pembaca CNX meragukan efisiensi Pi saat pakai baterai. **belum terverifikasi.**
- **Keyboard:** rubber dome, senyap, nyaman, tapi feedback-nya kurang (Geeky Gadgets). Shift/Ctrl/Alt tidak ada di bagian belakang, jadi kombinasi 3 tombol susah (komentar CNX). Ada komentator yang bilang "not cyberdeck" dan kurang enak untuk mengetik panjang.
- **Tidak ada trackpad**; navigasi mengandalkan touch (Geeky Gadgets).
- **Speaker** agak cempreng (Geeky Gadgets).
- **Perakitan kit:** kabel speaker dan routing kabel butuh hati-hati; konektor 4P keyboard bisa tertukar dengan audio dan merusak (Assembly Guide, Geeky Gadgets).
- **Pogo pin:** touch mati kalau kontak GPIO kotor/teroksidasi atau GPIO2/3/4 dipakai overlay lain (FAQ #5).
- **Pi5:** peringatan arus 3 A dan glitch layar Network Install (FAQ #3, #8).
- **GPIO** sebagian besar bebas (hanya I2C + GPIO4 yang dipakai), jadi cukup mudah di-hack (komentar CNX).
- **Stok** cepat habis setelah rilis (komentar CNX).
- **Mod:** back cover cetak (MakerWorld, Hacker Gadgets AIO); proyek komunitas TrailCurrentTracer (https://github.com/trailcurrentoss/TrailCurrentTracer, isinya **belum terverifikasi**); M.2 SSD di Pi5 lewat PCIe TO M.2 Board (E); active cooler PI4-FAN-PWM di Pi4 (FAQ #1).
- Video komunitas (daftar dari halaman Resources): ETA PRIME https://www.youtube.com/watch?v=xsfA2pbVhsU, leepspvideo (Kali) https://www.youtube.com/watch?v=e7WIcTrWq8Y, Volos Projects https://www.youtube.com/watch?v=X9JCTM32-aM, dll. Isinya belum ditonton (**belum terverifikasi**).

---

## 6. Alternatif serupa

| Proyek | SoC | Layar | Keyboard | Baterai | Dimensi | Status/harga | Sumber |
|---|---|---|---|---|---|---|---|
| **piBrick PocketCM5** (amarullz) | Pi CM5 | 3.92" AMOLED touch 1080×1240 @90 Hz | BlackBerry BBQ20 + trackpad, bisa jadi USB-HID | LiPo 5000 mAh disediakan user (JST-PH 2.0), charging USB-C | 145×80×19.6 mm | Open source, kit; $172–$240 (sumber tidak konsisten) | https://github.com/amarullz/piBrick/wiki, https://www.cnx-software.com/2026/06/11/pibrick-pocketcm5-an-open-source-handheld-linux-computer-kit-for-raspberry-pi-cm5/, https://hackaday.com/2026/05/30/its-another-pi-handheld-but-its-a-really-good-one/ |
| **HackberryPi CM5** (ZitaoTech) | Pi CM5 | 4" 720×720 TFT touch | BlackBerry Q10/Q20/9900, keymap via VIAL | 5000 mAh, USB-C | 143.5×91.8×17.6 mm, 306 g (Gigazine) | Open hardware, dijual via Elecrow | https://github.com/ZitaoTech/HackberryPiCM5 (via Gigazine), https://www.gigazine.net/gsc_news/en/20250912-hackberrypi-cm5 |
| **Beepy** (SQFMI) | Pi Zero/Zero 2 W (terpisah) | 2.7" Sharp Memory LCD 400×240 | BB Q20 (Solder Party) + touchpad, RP2040 | LiPo 2000 mAh | belum terverifikasi | $79.99 tanpa Pi (2023) | https://beepy.sqfmi.com/docs/hardware/specs, https://hackaday.com/2023/08/07/review-beepy-a-palm-sized-linux-hacking-playground |
| **ClockworkPi uConsole** | CM4 dan lain-lain (modular) | 5" IPS 1280×720 | 74 tombol backlit + trackball + tombol game | 2× 18650 | ±170×130×26 mm (Wikipedia; sumber lain berbeda) | Komersial, mulai $139 | https://clockworkpi.com/uconsole, https://en.wikipedia.org/wiki/UConsole |
| **Mini cyberdeck Nathanael de Jongh** (DIY cetak 3D) | Pi Zero/4/5 | 3.5" LCD GPIO (SPI) | Rii mini keyboard (USB dongle) | belum terverifikasi | belum terverifikasi | File gratis di MakerWorld; print 0.08 mm, infill 5% | https://magazine.raspberrypi.com/articles/3d-printable-raspberry-pi-cyberdeck, https://makerworld.com/en/models/1416854 |
| **PiBerry 2.0** (DIY cetak 3D) | Pi Zero 2 W | 3.5" touch | Keyboard USB | belum terverifikasi | belum terverifikasi | Desain casing open source | https://dev.to/circuitrocks/piberry-20-a-3d-printed-cyberdeck-handheld-for-the-pi-zero-2w-3cd1 |

---

## 7. Catatan untuk desain sendiri (dari data di atas)

- Pakai layar 3.5" **HDMI** 640×480 (bukan SPI) supaya tidak ada overhead fbtft; touch GT911 cukup lewat I2C. Ini pola yang dipakai PocketTerm35.
- Keyboard berbasis RP2040 sebagai USB HID itu pendekatan yang sederhana dan tidak tergantung OS.
- Sebagai patokan, footprint total Pi4 + 3.5" + keyboard 67 tombol + LiPo 5000 mAh (67×55×12) di produk ini sekitar **168.5×93.5×37 mm**.
- File STEP resmi bisa diunduh untuk mengukur detail (posisi port, standoff) → `PocketTerm35-3D.stp`.
