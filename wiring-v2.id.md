# PinguTerm v2 – skema kabel

[English](wiring-v2.md) · **Bahasa Indonesia** · [简体中文](wiring-v2.zh-CN.md) · [日本語](wiring-v2.ja.md)

Skema kabel untuk casing v2 (LCD 5" HDMI, board di belakang LCD). Diagram di bawah untuk Orange Pi Zero 3. Perbedaan untuk board lain ada di tabel *Board lain*.

**[UKUR]** = belum dicek di barang asli.

![Diagram kabel](wiring-v2.svg)

## 1. Baterai → charger

| Dari | Ke | Catatan |
|---|---|---|
| LiPo #1 merah (+) dan LiPo #2 merah (+) | Charger **B+ / BAT+** | Paralel: + ke +, − ke −. |
| LiPo #1 hitam (−) dan LiPo #2 hitam (−) | Charger **B− / BAT−** | |

Sebelum disambung paralel:
1. **Ukur tegangan kedua sel.** Selisihnya harus **di bawah 0.05 V**. Kalau lebih, cas dulu masing-masing sampai penuh.
2. Tiap sel harus punya **PCB proteksi**, yaitu papan kecil di ujung kabel yang biasanya dibungkus selotip kuning. Kalau tidak ada, pasang **BMS 1S ≥3 A**.
3. Pakai kabel **AWG 20–22**. Polyfuse 3 A di kabel B+ boleh ditambahkan (opsional).

## 2. Charger → saklar → board

| Dari | Ke | Catatan |
|---|---|---|
| Charger **OUT 5V** | Kaki tengah **saklar** | Yang diputus cuma jalur +. Saklar minimal 2 A. |
| Kaki samping saklar | **5 V board**: header Zero 3 pin 4 (atau 2) | Pasang elco **1000 µF 10–16 V** di 5 V/GND, dekat board. |
| Charger **OUT GND** | **GND board**: header Zero 3 pin 6 | |

- Kabel disolder ke header, karena tidak ada ruang untuk dupont.
- Pin 5 V di header tersambung langsung ke VBUS USB-C board, **tanpa sekring dan tanpa proteksi polaritas**. Cek polaritas 3× sebelum saklar dinyalakan.
- Cas selalu lewat USB-C **charger** di dinding kiri. **Jangan** colok charger ke USB-C board selama jalur 5 V tersambung.
- IP5306 kuat ±2.4 A di 5 V. Itu cukup untuk Zero 3 + LCD (puncak ±2 A), tapi tidak cukup untuk Raspberry Pi 5 atau Orange Pi 4 Pro (lihat di bawah).
- IP5306 mematikan output kalau beban di bawah ±50 mA selama ±32 detik. Board yang menyala selalu menarik arus lebih dari itu.

## 3. LCD

| Sinyal | Sambungan |
|---|---|
| Video | (micro-)HDMI board → **D2** → pita FPC 15 cm → **A3** → HDMI-A LCD. Di Zero 3, D2 dicolok dari luar dinding atas, lalu pitanya masuk lagi lewat ujung kanan jendela port. |
| Daya + touch | micro-USB LCD bertulisan **Touch** → USB board. Satu kabel ini memberi daya ke LCD sekaligus membawa data touch. |

Untuk USB touch, karena USB-A Zero 3 menghadap ke luar, ada dua pilihan:
- **Di dalam:** solder kabel USB pendek ke **header 13-pin** Zero 3: pin 1 = 5 V, pin 2 = GND, pin 3/4 = USB2 D−/D+. [UKUR] Cocokkan urutan pin dengan manual resmi Zero 3 sebelum disolder.
- **Di luar:** kabel micro-USB pendek ke port USB-A.

Saklar backlight ada di tepi kanan LCD.

## 4. Fuel gauge MAX17048 (opsional)

| MAX17048 | Zero 3 | Catatan |
|---|---|---|
| CELL+ / BAT (JST di modul tipe Adafruit) | **+** baterai, sebelum charger | Yang diukur tegangan sel. 2 sel paralel tetap dihitung 1S. |
| GND (sisi baterai) | **−** baterai | |
| VIN | pin 1 (3.3 V) | |
| SDA | pin 3 (PH5) | I2C3, aktifkan overlay `i2c3-ph`. |
| SCL | pin 5 (PH4) | |
| GND | pin 9 | Pin 6 sudah dipakai kabel daya. |

Cek dengan `i2cdetect -y 3`; MAX17048 muncul di alamat **0x36**.

Armbian tidak punya driver kernelnya, jadi nanti pembaca kecil di userspace yang menulis persen ke `/run/pinguterm-battery`. File itu sudah dibaca status bar tmux. Program pembacanya belum dibuat.

## 5. Keyboard

Mini M7 pakai Bluetooth dan baterainya sendiri, jadi tidak perlu kabel. Pairing lewat TUI: `pinguterm bt`.

## Board lain

| Board | Masuk 5 V | GND | MAX17048 SDA / SCL / 3.3 V | Video | USB touch |
|---|---|---|---|---|---|
| Orange Pi Zero 3 | header pin 4 | pin 6 | pin 3 / 5 / 1 (I2C3) | micro-HDMI + D2 (luar) | 13-pin USB2 atau USB-A luar |
| Orange Pi Zero 3W | 40-pin pin 2/4 [UKUR] | pin 6 | pin 3 / 5 / 1 [UKUR: bus I2C yang mana] | adapter mini-HDMI | USB-C (data) + adapter [UKUR] |
| Raspberry Pi 5 | 40-pin pin 2/4 | pin 6 | pin 3 / 5 / 1 (I2C1, `dtparam=i2c_arm=on`) | micro-HDMI 0 + D2 (di dalam casing) | USB-A luar |
| Orange Pi 4 Pro | USB-C, steker siku di dalam | – | pin 3 / 5 / 1 [UKUR: bus I2C yang mana] | HDMI-A + A3 kedua | USB-A luar |

**Daya Pi 5 dan 4 Pro:** kedua board ini butuh minimal 3 A, dan Pi 5 idealnya 5 A. Satu IP5306 **tidak cukup**.
- Pakai modul boost/charger 5 V yang lebih kuat. Bisa jadi modulnya tidak muat di pagar charger 25 × 20 [UKUR].
- Di Pi 5, daya lewat GPIO juga membatasi arus USB. Set `usb_max_current_enable=1` di `config.txt`.

## Urutan rakit & tes

1. Tes board + OS dulu pakai adaptor 5 V biasa, tanpa baterai.
2. Sambung baterai → charger, lalu ukur output 5 V (harus 5.0–5.2 V) **sebelum** dicolok ke board.
3. Sambung saklar, elco, dan board. Boot, cek suhu (`cat /sys/class/thermal/thermal_zone*/temp`), dan pastikan board tidak restart saat dibebani.
4. Sambung LCD (HDMI + USB touch). MAX17048 opsional.
5. Baru masukkan semuanya ke casing. Posisinya ada di [stl-v2/README.id.md](stl-v2/README.id.md).

Skema lama untuk LCD UNO 3.5" (versi P) ada di [`wiring.md`](wiring.md) / [`wiring.html`](wiring.html).
