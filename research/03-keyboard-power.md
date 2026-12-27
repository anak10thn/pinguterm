# 03 – Keyboard & Power untuk pinguterm (Orange Pi Zero 3 + LCD 3.5")

> Riset: 2026-12-11. Semua angka ada sumbernya (URL). Yang tidak ketemu sumbernya ditandai **belum terverifikasi**.
> Harga marketplace berubah-ubah; anggap sebagai snapshot dari hasil pencarian.

Target: perangkat saku lebar ~120–160 mm, SBC Orange Pi Zero 3 (H618, 55 × 50 mm, input 5 V via USB-C), LCD 3.5".

---

## 0. Referensi: PocketTerm35 (yang mau ditiru)

| Item | Nilai | Sumber |
|---|---|---|
| Keyboard | 67 tombol QWERTY **silikon**, dikontrol **RP2040** (sekaligus brightness & volume) | https://www.cnx-software.com/2026/04/14/pocketterm35-a-raspberry-pi-4-5-based-handheld-linux-terminal-with-3-5-inch-touch-display-and-built-in-keyboard/ , https://www.waveshare.com/pocketterm35.htm?sku=34459 |
| Baterai | Li-ion 3.7 V 5000 mAh, konektor PH2.0 2-pin | https://www.waveshare.com/pocketterm35.htm?sku=34459 |
| Power | "UPS power management", bisa charge sambil jalan via USB-C; tekan singkat = ON, double-click = OFF; LED level baterai | sama + CNX di atas |
| Dimensi | 168.5 × 93.5 × 37 mm (tebal 21.6–37 mm) | CNX di atas |
| Harga | Pi4 kit US$181.99 | https://www.waveshare.com/pocketterm35.htm?sku=34459 |
| Runtime | tidak disebut | — |

Catatan: keyboard PocketTerm35 dijual terpisah atau tidak → **belum terverifikasi**. Ulasan menyebut tombol silikon kemungkinan kurang "crisp" (https://notebookcheck.net/pocketterm35-handheld-with-touchscreen-and-keyboard-comes-with-raspberry-pi-5.1272140.0.html).

Pelajaran desain: lebar 168.5 mm itu sudah di atas target 160 mm → pinguterm perlu keyboard yang lebih ramping daripada 67-key full-row.

---

## A. Keyboard

### A.1 Fakta penting dari sisi Orange Pi Zero 3

- Zero 3 punya **1× USB-A** + **2× USB 2.0 di header 13-pin** (https://www.cnx-software.com/2023/07/03/orange-pi-zero-3-allwinner-h618-sbc). → Keyboard USB bisa disolder langsung ke header 13-pin, port USB-A tetap kosong & tidak ada kabel/konektor menonjol. (Pinout persis header 13-pin: cek manual resmi, **belum terverifikasi** di riset ini.)
- I2C di header 26-pin: bus I2C3 di PH5 (SDA) / PH4 (SCL), diaktifkan pakai overlay `i2c3-ph`, muncul sebagai `/dev/i2c-2` (https://docs.mainsail.xyz/mainsailos/supported-sbcs/orange-pi-zero-3/). Ada laporan user bus "locked" / device tidak terdeteksi karena pinout diagram terbalik 180° (https://forum.armbian.com/topic/31493-how-to-enable-i2c3-on-orange-pi-zero-3/). → Keyboard I2C **bisa**, tapi lebih ribet dari USB HID.

### A.2 Tabel perbandingan

| # | Opsi | Dimensi (mm) | Interface | Harga | Mount di case 3D print | Sumber |
|---|---|---|---|---|---|---|
| 1 | **Rii Mini X1 (MWK01X1)** | 151 × 59 × 12.5 (Canada Computers); listing lain 150 × 80 × 15 | 2.4G dongle USB + touchpad | eBay US$19.99–21.95; Newegg US$28.48–32.75; Tokopedia: tidak ketemu | Gampang: jepit/slot seluruh body; dongle colok ke USB-A atau bongkar & ambil PCB (**belum terverifikasi**) | https://www.canadacomputers.com/en/remote-controls/131610/rii-mini-x1-wireless-keyboard-with-mouse-touchpad-remote-control-rt-mwk01x1.html , https://www.desertcart.sn/products/48193725-rii-k01x1-2-4-ghz-mini-wireless-keyboard-with-mouse , https://ebay.com/itm/111928977178 , https://www.newegg.com/p/0GA-00MK-000E7 |
| 2 | **Rii K06** | ~150 × 58 × 10, 159 g | BT + 2.4G dual-mode, baterai Li-ion internal, touchpad | **belum terverifikasi** | Gampang (slot/tray), lebar pas target | https://www.desertcart.ae/products/625687475-rii-k06-mini-bluetooth-keyboard-backlit-2-4ghz-wireless-keyboard , https://www.pishop.us/product/riitek-mini-keyboard-k06/ |
| 3 | **Rii i4** | 155 × 89 × 16.5, 124.5 g, 71 tombol (Micro Center); versi "2019 upgrade" disebut ~180 × 107 × 23 | BT + 2.4G (Fn+Tab ganti mode), touchpad | Tokopedia snippet Rp702.500 (**belum terverifikasi**, kemungkinan bukan harga satuan wajar) | Agak tebal & lebar; muat kalau case 160 mm | https://microcenter.com/quickView/622063/riitek-mini-wireless-bluetooth-keyboard-i4-w-touchpad , https://www.desertcart.co.th/products/357120492-rii-2019-upgrade-i4-mini-bluetooth-keyboard-with-touchpad-blacklit , https://tokopedia.com/accrshpmurah/rii-i4-mini-bluetooth-wireless-keyboard-with-touchpad-2-4ghz-backlit-mouse-remote-control-for-windows-android-tv-box-smart-tv-1730839719566804805 |
| 4 | **Generic "i8" mini keyboard** (klon Rii) | **belum terverifikasi** | 2.4G dongle + touchpad, ada varian baterai 1080 mAh | **Tokopedia Rp47rb–77rb** | Gampang, murah untuk prototipe | https://www.tokopedia.com/avenindonesia/aven-keyboard-mini-i8-keypad-wireless-touchpad-backlight-pc-android-tv-backlight , https://www.tokopedia.com/sentralonlinejakarta/smart-mini-keyboard-wireless-i8-2-4g-for-pc-android-tv-box-universal , https://www.tokopedia.com/neworiginal/wireless-keyboard-i8-mini-touchpad-mouse-2-4g-handheld-pc-android-tv |
| 5 | **Adafruit #922 Miniature Wireless USB Keyboard + Touchpad** | 152 × 59 × 12.5, 100 g (dengan dongle) | 2.4G USB dongle; versi baru charge via USB-C | **belum terverifikasi** | Sama seperti Rii X1 | https://www.adafruit.com/products/922 |
| 6 | **M5Stack CardKB v1.1** (U035-B) | 88 × 54 × 5 (spec table JP) **atau** 84 × 54 × 6.3 (doc EN) → ukur sendiri; 14.3 g | **I2C 0x5F**, konektor HY2.0-4P (GND/5V/SDA/SCL), MCU ATmega8A, 50 tombol | US$7.95 (M5Stack store); Robotshop US$10.47; Tokopedia: tidak ketemu | Sangat gampang (PCB datar, tipis); tapi butuh driver/daemon I2C→uinput di Linux (**belum terverifikasi** ada yg siap pakai) | https://docs.m5stack.com/en/unit/cardkb_1.1 , https://docs.m5stack.com/ja/unit/Unit_CardKB_v1.1 , https://shop.m5stack.com/collections/m5-sensor/products/cardkb-mini-keyboard-programmable-unit-v1-1-mega8a , https://robotshop.com/products/m5stack-cardkb-mini-keyboard-programmable-unit-v11-mega8a |
| 7 | **M5Stack CardKB2** | **belum terverifikasi** | ESP32-C61, 42 tombol (interface persis **belum terverifikasi**) | Mouser US$9.95; Pi Hut £9.60 | Mirip CardKB | https://lv.mouser.com/new/m5stack/m5stack-unit-cardkb2-input-device/ , https://thepihut.com/products/m5stack-cardkb2-keyboard-unit-esp32-c61 |
| 8 | **Solder Party BBQ20KBD** (BlackBerry Q20 + trackpad) | tidak dicantumkan (**belum terverifikasi**) | **USB-C HID (keyboard+mouse)** + I2C (Qwiic/STEMMA QT & PMOD), RP2040, backlit, **tidak 5V-tolerant** | Tindie US$30 — **sold out sejak 22 Jan 2026**, restock tidak jelas; Solder Party menyatakan discontinued | Gampang (modul kecil berbentuk keyboard BB) | https://www.tindie.com/products/arturo182/bb-q20-keyboard-with-trackpad-usbi2cpmod/ , https://bbkb-community.github.io/inactive-projects/bbq20kbd |
| 9 | **ZitaoTech BB9900 USB KBD** (keyboard BlackBerry 9900 + trackpad) | **belum terverifikasi** | **USB-C HID**, RP2040, QMK + VIA/VIAL (remap, tap dance) | Tindie, harga **belum terverifikasi** | Gampang; dipakai di HackberryPi | https://github.com/ZitaoTech/BB9900-USB-KBD , https://github.com/ZitaoTech/Hackberry-Pi_Zero |
| 10 | **Beepy-style** (BB Q20 + RP2040 firmware `i2c_puppet`) | Perangkat Beepy utuh 104 × 74 × 15 | I2C addr **0x1F** + driver kernel `bbqX0kbd` | Beepy: tidak dicantumkan | Kalau DIY pakai keyboard Q10/Q20 bekas + PCB sendiri; effort tinggi | https://beepy.sqfmi.com/docs/hardware/specs , https://github.com/sqfmi/i2c_puppet , https://github.com/sqfmi/bbqX0kbd_driver |
| 11 | **LilyGO T-Keyboard** | 69 × 53 × 17 (CNX) | ESP32-C3 + layar 0.99"; mode koneksi (BLE?) **belum terverifikasi** | **belum terverifikasi** | Kecil, tapi tujuan utamanya gadget ESP32 | https://www.cnx-software.com/2022/05/10/mini-keyboards-launched-with-esp32-c3-or-raspberry-pi-rp2040-mcu/?amp=1&noamp=mobile , https://lilygo.cc/products/t-keyboard |
| 12 | **uConsole keyboard** (ClockworkPi) | modul: **belum terverifikasi**; uConsole utuh 170 × 130 × 26 | USB lewat pogo pin, port Micro-USB UART untuk program | Tidak dijual resmi terpisah (info forum, simpang siur) | Sulit didapat | https://forum.clockworkpi.com/t/where-can-i-buy-uconsole-keyboard-board/16035 , https://en.wikipedia.org/wiki/UConsole |
| 13 | **Keychron Q9 (40%)** | lebar/panjang tidak ketemu; tinggi depan 19.6, belakang 30.7; **1050 g** | USB wired, QMK | **belum terverifikasi** | Tidak cocok: aluminium berat, jelas terlalu besar untuk saku | https://www.keychron.com/collections/q-pro-q-v-series-keyboards/products/keychron-q9-qmk-custom-mechanical-keyboard , https://www.keychron.uk/products/keychron-q9-qmk-custom-mechanical-keyboard |
| 14 | **DIY handwired 40% + RP2040** (QMK/KMK/ZMK) | Tergantung pitch. Contoh: Braet 4×10 ortho (MX/Choc), bunchiez40 (RP2040-Zero + 40 switch mute 7.3 mm). Lebar tidak dicantumkan | USB HID (atau BLE dgn ZMK + nRF, **belum terverifikasi**) | Komponen: **belum terverifikasi** | Paling fleksibel: plate ikut dicetak bareng case | https://github.com/marcentusch/braet , https://github.com/ChrisChrisLoLo/bunchiez40 , https://www.makerworld.com/en/models/2298368 |

Hitungan kasar DIY (asumsi, **belum terverifikasi**): pitch Choc umum ~18 mm → 10 kolom ≈ 180 mm, sudah lewat target 160 mm. Untuk ≤150 mm perlu pitch ≤ ~14 mm (mis. tact switch 6×6 mm / tombol mini), atau layout 4×12 dengan tombol kecil. Ukur ulang setelah pilih switch.

### A.3 Kelayakan untuk Linux CLI (Esc / Ctrl / Tab / panah / `|` `~`)

| Opsi | Esc | Ctrl | Tab | Panah | `|` `~` | Catatan |
|---|---|---|---|---|---|---|
| Rii X1 / K06 / i4 / i8 / Adafruit 922 | tata letak detail **belum terverifikasi** dari sumber; i4 punya Fn+Tab (berarti ada Tab) | **belum terverifikasi** | i4: ada (https://microcenter.com/quickView/622063/riitek-mini-wireless-bluetooth-keyboard-i4-w-touchpad) | **belum terverifikasi** | **belum terverifikasi** | Keyboard "TV box" biasanya layout PC mini — cek foto produk sebelum beli. Wireless = tambah baterai & latensi pairing; dongle 2.4G paling bebas masalah di Linux |
| CardKB v1.1 | doc tidak menyebut | doc tidak menyebut | doc tidak menyebut | doc tidak menyebut | Sym + tombol = karakter ke-2 (mis. Sym+Q = `{`); Fn = nilai ke-3 custom | https://docs.m5stack.com/en/unit/cardkb_1.1 — tidak ada Ctrl yang terdokumentasi = minus besar untuk shell |
| BBQ20 / Beepy (driver `bbqX0kbd`) | tombol **Back = Esc** | tombol **Call = Ctrl** | **Alt+Enter = Tab** | meta mode: E/S/W/D = panah; juga via trackpad | lewat Symbol/Alt di keymap (**belum terverifikasi** tombol pastinya) | Berry = prefix tmux; sticky modifier. https://github.com/sqfmi/bbqX0kbd_driver . Pengguna Tindie mengeluh Ctrl kurang enak untuk terminal tapi firmware bisa di-remap (https://www.tindie.com/products/arturo182/bb-q20-keyboard-with-trackpad-usbi2cpmod/) |
| BB9900 USB (QMK/VIAL) | remap bebas | remap bebas | remap bebas | layer Lower/Raise | layer | https://github.com/ZitaoTech/BB9900-USB-KBD |
| DIY RP2040 QMK/KMK | ✔ (kamu yang tentukan) | ✔ | ✔ | ✔ (layer) | ✔ | Paling ideal untuk CLI, effort paling tinggi |

### A.4 Rekomendasi keyboard

1. **Prototipe cepat & murah:** keyboard mini 2.4G "i8"/Rii X1 (Rp47–77rb di Tokopedia, ~150 × 59 mm). Pas di lebar 150–160 mm. Bongkar kalau mau tipis. Kekurangan: baterai sendiri, dongle, layout tidak bisa diubah.
2. **Kandidat utama "rasa PocketTerm":** keyboard BlackBerry + RP2040 sebagai **USB HID** (BB9900 USB KBD / BBQ20KBD bekas) — kecil, ada trackpad, remap QMK/VIAL, solder ke USB header 13-pin. Risiko: stok (BBQ20 sold out).
3. **Paling fleksibel untuk Linux:** **DIY handwired RP2040 (QMK/KMK)** dengan plate dicetak bareng case → Esc/Ctrl/Tab/panah persis sesuai keinginan; tapi lebar harus dihitung (pitch kecil).
4. Hindari untuk terminal utama: CardKB (tidak ada Ctrl terdokumentasi, I2C butuh daemon), Keychron Q9 (berat/besar), uConsole (tidak dijual).

---

## B. Power

### B.1 Kebutuhan beban

| Item | Data | Sumber |
|---|---|---|
| OPi Zero 3 rating input | 5 V/3 A USB-C (CNX); manual: adaptor 5 V/2 A atau 5 V/3 A boleh | https://www.cnx-software.com/2023/07/03/orange-pi-zero-3-allwinner-h618-sbc , https://www.nikom.biz/pic_info/A704015/OrangePi_Zero3_H618_user%20manual_v1.3.pdf |
| USB-C OPi Zero 3 | Sink 5 V polos (resistor 5.1 kΩ CC), tanpa PD — **belum terverifikasi** ke dokumen resmi | https://deepbluembedded.com/orange-pi-zero-3-pinout-datasheet-schematic/ |
| Konsumsi terukur Zero 3 | boot maks ~**2.2 W**, idle ~**0.8 W**, +keyboard/mouse ~1 W, +Ethernet ~0.3 W | https://taoofmac.com/space/blog/2024/03/09/2000 |
| Load penuh | Tidak ada pengukuran Zero 3 load penuh. Pembanding (board lain, Zero 3W): 3.1 W idle – 6.6 W full load; peak ~7 W | https://www.geeky-gadgets.com/orange-pi-zero-3w-review/ , https://www.androidpimp.com/embedded/orange-pi-zero-3w-review/10/ — **untuk Zero 3 belum terverifikasi** |
| LCD 3.5" | Waveshare 3.5" RPi LCD (A) (SPI 480×320): tidak ada angka arus. Pembanding: 3.5" HDMI LCD, backlight 169 mA (2%) – 391 mA (100%) @5 V, diukur user forum | https://waveshare.com/wiki/3.5inch_RPi_LCD_(A) , https://sudomod.com/forum/viewtopic.php?p=45914 |
| Toleransi tegangan | SBC 5 V umumnya toleransi < ±5 %; idle sebaiknya 5.1–5.25 V, < 5.0 V = tanda bahaya; gejala undervoltage: reboot acak, gagal boot, USB putus, SD korup; kabel pendek & tebal | https://blog.armbian.com/power-matters/ |

**Estimasi budget pinguterm (asumsi, gabungan angka di atas):**
- Ringan (terminal idle, Wi-Fi on, backlight sedang): ~2.5 W
- Sedang (kerja shell aktif, kompilasi ringan): ~3.5 W
- Berat (CPU penuh + backlight penuh): ~6 W (ambil dari angka 3W-class + LCD; **belum terverifikasi** untuk Zero 3)

**Headroom arus:**
- Sisi 5 V: 6 W / 5.1 V ≈ **1.2 A** rata-rata berat. Ditambah lonjakan boot/USB/Wi-Fi → pilih konverter yang sanggup **≥ 2.5–3 A kontinu di 5 V** (setara rating resmi 5 V/3 A). Konverter "1 A" (PowerBoost 1000C, MT3608) terlalu mepet.
- Sisi sel: I_bat = P / (η × V_bat) = 6 W / (0.9 × 3.3 V) ≈ **2.0 A** saat baterai hampir habis; puncak bisa ~3 A → sel/BMS harus kuat ≥ 3 A kontinu.

### B.2 Perbandingan board charger/boost

| Board | Output 5 V | Charge | Pass-through (jalan sambil charge) | Monitor | Catatan untuk OPi Zero 3 | Sumber |
|---|---|---|---|---|---|---|
| **IP5306** (modul powerbank Type-C) | 2.4 A (12 W) maks; 5–5.15 V; boost η ~92 % | 2.1 A default (versi I2C 0.05–3.2 A) | Ya, tapi **ada jeda output singkat saat charger dicolok/dicabut** → bisa reboot; sarankan kapasitor besar di output | Hanya LED (varian I2C ada, butuh level shifter) | **Auto-off saat beban < ~45–50 mA selama 32 s** (tidak masalah selama OPi menyala, tapi perhatikan saat shutdown/suspend). Tombol K: tekan singkat ON, double-press OFF. Margin 2.4 A vs kebutuhan peak cukup tipis. **Tokopedia ~Rp8.400–10.500** | https://done.land/components/power/powersupplies/battery/chargers/charge-discharge/ip5306/ , https://www.lcsc.com/product-detail/C605440.html , https://www.datasheetcafe.com/ip5306-datasheet-battery-ic/ , https://www.tokopedia.com/permony/charge-discharge-high-precision-5v2a-type-c-powerbank-module-indicator , https://www.tokopedia.com/fortunajogja/modul-powerbank-usb-type-c-input-output-5v-2a-4-led-indicator |
| **IP5310** | **3.1 A** boost, η sampai 93 % | 3 A switching charger | Ya (SoC powerbank, Type-C DRP 1 port charge/discharge); detail glitch **belum terverifikasi** | LED | Lebih lega dari IP5306; modul jadi di Tokopedia **belum terverifikasi** | https://www.lcsc.com/product-detail/C191176.html , https://e2echina.ti.com/cfs-file/__key/communityserver-discussions-components-files/24/IP5310.pdf |
| **MT3608 + TP4056** | MT3608 rating 2 A, tapi uji nyata ~0.8–1 A kontinu, 2 A burst | TP4056 1 A | **Tidak aman**: TP4056 tidak punya power-path; beban di sel bikin terminasi charge (C/10) tidak pernah tercapai → sel nongkrong di 4.2 V | — | **Tidak direkomendasikan** untuk SBC. Kalau terpaksa: tambah P-MOSFET load-sharing | https://finalrewind.org/interblag/entry/benchmarking-aliexpress-mt3608-boost-converter , https://www.lcsc.com/blog/mt3608-boost-converter-guide/ , https://forum.arduino.cc/t/using-tp4056-for-both-battery-charging-control-and-load-control/305083 , https://github.com/DoImant/TP4056-Power-Path-PCB |
| **Adafruit PowerBoost 1000C** | 5.2 V, switch 2 A (~2.5 A limit), praktis ~1 A | 1 A (MCP73871, total 1.8 A dibagi charge+load) | **Ya, load-sharing** asli | Pin **LBO** turun ke 0 V saat < 3.2 V (bisa dibaca GPIO) | Rapi & aman, tapi ~1 A terlalu mepet untuk OPi + LCD saat beban berat; harus selalu ada baterai | https://learn.adafruit.com/adafruit-powerboost-1000c-load-share-usb-charge-boost?view=all , https://adafruit.com/products/2465 |
| **Waveshare UPS HAT (C)** | ~1.8 A saat baterai penuh, turun seiring tegangan; TPS61088 | ETA6003, input Micro-USB | "Dynamic path management" (charge+jalan) | **INA219 on-board** (kemungkinan 0x43) | Form factor Pi Zero (65 × 30 mm, pogo/GPIO Pi Zero) — layout OPi Zero 3 beda, harus disambung kabel ke USB-C/5V OPi (**belum terverifikasi**). Auto-cut saat arus beban terlalu kecil. Baterai 1000 mAh 803040 (bisa 5000 mAh) | https://www.waveshare.com/wiki/UPS_HAT_(C) |
| **Waveshare UPS HAT (D)** | sampai ~4 A (Pi Hut, turun seiring tegangan) | — | Ya (UPS) | (INA219? **belum terverifikasi**) | 2× 21700 paralel, ukuran Pi 4/3 → terlalu besar untuk saku | https://thepihut.com/products/21700-ups-hat-d-for-raspberry-pi-4-3 , https://www.waveshare.com/ups-hat-d.htm |
| **Geekworm X306** (1× 18650) | 5.1 V maks 4000 mA | ~0.9–1.05 A, input USB-C ≥3 A | Ya (UPS) | **belum terverifikasi** | Resmi hanya untuk Pi Zero 2W (V1.3/V1.5) — mekanik tidak cocok langsung ke OPi; elektrik 5 V bisa dipakai via kabel (**belum terverifikasi**) | https://wiki.geekworm.com/X306 , https://geekworm.com/en-au/products/x306 |
| **PiSugar 3** (1200 mAh) | sampai 3 A | — | Ya (UPS) | I2C (0x57, bisa diubah) + RTC | Form Pi Zero (pogo), baterai kecil 1200 mAh; kompatibilitas OPi **belum terverifikasi** | https://tindie.com/products/pisugar/pisugar3-battery-for-raspberry-pi-zero , https://www.cnx-software.com/2025/01/06/pisugar3-is-a-low-cost-raspberry-pi-ups-module-with-rtc-hardware-battery-protection-and-power-management-features/ |

### B.3 18650 vs LiPo pouch

| | 18650 | LiPo pouch |
|---|---|---|
| Bentuk | Silinder Ø ~18 mm → case lebih tebal | Tipis, bentuk fleksibel → cocok handheld tipis |
| Densitas | Vendor klaim 220–260 Wh/kg vs LiPo 150–200 Wh/kg, tapi sumber lain bilang tergantung sel | |
| Proteksi | Ada yang sudah "protected"; tetap pakai BMS | Biasanya **tanpa proteksi** → wajib PCM/BMS |
| Risiko | Lebih tahan mekanik | Bisa menggembung/terbakar kalau tertusuk/over-discharge |
| Harga | Lebih murah (skala ekonomi) | |
Sumber: https://www.ufinebattery.com/blog/18650-battery-cell-vs-lithium-polymer-battery-cell/ , https://hackaday.com/series_of_posts/lithium-ion-batteries-are , https://www.ufinebattery.com/blog/18650-cell-or-lipo-battery-cell-choosing-the-best-battery

Untuk pinguterm (tebal ~20–30 mm): **LiPo pouch 3000–5000 mAh dengan PCM** paling hemat tempat (PocketTerm35 pakai 5000 mAh). 1–2× 18650 cocok kalau case boleh tebal & mau sel bisa diganti. Pastikan sel/PCM kuat ≥ 3 A (lihat B.1).

### B.4 Monitoring baterai via I2C di Zero 3

Bus: overlay `i2c3-ph` → `/dev/i2c-2`, pin PH5/PH4 (https://docs.mainsail.xyz/mainsailos/supported-sbcs/orange-pi-zero-3/). Waspadai laporan pinout terbalik (https://forum.armbian.com/topic/31493-how-to-enable-i2c3-on-orange-pi-zero-3/).

| IC | Alamat | Kelebihan | Kekurangan | Sumber |
|---|---|---|---|---|
| **MAX17048** (Adafruit) | 0x36 | Fuel gauge 1S → langsung **% baterai** & tegangan; logika 3.3/5 V; hibernate ~3 µA; pin INT alert | Ditenagai dari baterai: kalau baterai kosong/tidak ada, tidak menjawab I2C; tidak ukur arus | https://learn.adafruit.com/adafruit-max17048-lipoly-liion-fuel-gauge-and-battery-monitor?view=all , https://esphome.io/components/sensor/max17048/ |
| **INA219** (Adafruit #904) | 0x40 (A0/A1 → s/d 0x45) | Ukur **arus & tegangan** high-side sampai 26 V, ±3.2 A → bisa hitung konsumsi nyata & estimasi waktu sisa | % baterai harus dihitung sendiri (coulomb counting / tabel tegangan) | https://www.adafruit.com/products/904 , https://ti.com/document-viewer/INA219/datasheet |

Saran: **MAX17048** di sisi sel (untuk % di status bar) — opsional **INA219** di jalur 5 V untuk debug konsumsi. Driver kernel Linux (max17040_battery / ina2xx hwmon) → **belum terverifikasi** untuk build Armbian Zero 3; Python `smbus2` pasti jalan sebagai fallback.

### B.5 Soft power switch

- **Pololu Mini Pushbutton Power Switch LV (#2808)**: latching, 2.2–16 V (listing lain s/d 20 V), 6 A, 0.6″ × 0.7″ (~15 × 18 mm), ada input kontrol OFF supaya perangkat bisa mematikan dirinya sendiri setelah shutdown; selalu start OFF; DC saja. https://www.pololu.com/product/2808
- **Tombol K IP5306**: tekan singkat = boost ON, double-press = OFF (https://www.datasheetcafe.com/ip5306-datasheet-battery-ic/). Mirip perilaku PocketTerm35 (short ON / double OFF).
- Alur ideal: tombol → GPIO OPi → `systemctl poweroff` → setelah halt, GPIO (overlay gpio-poweroff) men-trigger OFF Pololu. Overlay gpio-poweroff/gpio-shutdown di H618 Armbian → **belum terverifikasi**.

### B.6 Estimasi runtime (hitungan)

Rumus: `Runtime (jam) = (Ah × 3.7 V × η_total) / P_beban`
η_total = 0.9 (efisiensi boost, IP5306 ~92 %, IP5310 ~93 %) × 0.95 (kapasitas yang benar-benar terpakai sebelum cutoff, asumsi) ≈ **0.85**.

| Sel | Energi nominal | Energi terpakai (×0.85) | Ringan 2.5 W | Sedang 3.5 W | Berat 6 W |
|---|---|---|---|---|---|
| 2000 mAh | 2.0 × 3.7 = 7.4 Wh | 6.3 Wh | 6.3/2.5 = **2.5 jam** | 6.3/3.5 = **1.8 jam** | 6.3/6 = **1.0 jam** |
| 3000 mAh | 3.0 × 3.7 = 11.1 Wh | 9.4 Wh | **3.8 jam** | **2.7 jam** | **1.6 jam** |
| 5000 mAh | 5.0 × 3.7 = 18.5 Wh | 15.7 Wh | **6.3 jam** | **4.5 jam** | **2.6 jam** |

Catatan: beban 2.5/3.5/6 W adalah asumsi dari data B.1 (Zero 3 idle 0.8 W + LCD/keyboard/Wi-Fi); ukur sendiri dengan INA219/USB meter lalu ganti angka. Kapasitas "mAh" sel murah sering di-markup → anggap **belum terverifikasi** sampai diuji.

### B.7 Rekomendasi power

1. **Default:** LiPo pouch 1S **4000–5000 mAh** (dengan PCM, ≥3 A) + **modul IP5310** (3.1 A) atau **IP5306** (2.4 A, Rp8–10rb, gampang dicari) → output 5 V ke **USB-C / pad 5 V OPi** lewat kabel pendek & tebal. Tambah elco besar (mis. 470–1000 µF, nilai **belum terverifikasi**) di output untuk meredam glitch saat charger dicolok/dicabut.
2. **MAX17048** (0x36) di I2C3 untuk persen baterai.
3. **Pololu pushbutton switch** (atau tombol K IP5306) untuk ON/OFF + GPIO shutdown yang rapi.
4. Hindari **TP4056 + MT3608** (tanpa power-path, arus kurang) dan PowerBoost 1000C (1 A mepet). HAT Pi Zero (UPS HAT C, PiSugar 3, X306) bisa dipakai secara elektrik saja, tapi bentuknya tidak pas ke OPi Zero 3.
5. Setelah rakit: ukur tegangan di board saat beban berat — target ≥ 5.0 V, idealnya 5.1–5.25 V (https://blog.armbian.com/power-matters/).
