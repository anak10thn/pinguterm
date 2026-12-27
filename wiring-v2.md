# PinguTerm v2 – wiring

**English** · [Bahasa Indonesia](wiring-v2.id.md) · [简体中文](wiring-v2.zh-CN.md) · [日本語](wiring-v2.ja.md)

Wiring for the v2 case (5" HDMI LCD, board behind the LCD). The diagram shows the Orange Pi Zero 3. The differences for the other boards are in the table under *Other boards*.

**[UKUR]** marks a value that has not been checked on real parts yet.

![Wiring diagram](wiring-v2.svg)

## 1. Batteries → charger

| From | To | Notes |
|---|---|---|
| LiPo #1 red (+) and LiPo #2 red (+) | Charger **B+ / BAT+** | Parallel: + to +, − to −. |
| LiPo #1 black (−) and LiPo #2 black (−) | Charger **B− / BAT−** | |

Before joining the cells in parallel:
1. **Measure both cells.** The voltage difference must be **under 0.05 V**. If it is higher, charge each cell to full first.
2. Each cell needs a **protection PCB**: the small board at the end of the leads, usually under yellow tape. If a cell has none, add a **1S BMS rated ≥3 A**.
3. Use **AWG 20–22** wire. A 3 A polyfuse on B+ is optional.

## 2. Charger → switch → board

| From | To | Notes |
|---|---|---|
| Charger **OUT 5V** | Middle leg of the **switch** | Switch the + line only. The switch must be rated ≥2 A. |
| Other switch leg | **Board 5 V**: Zero 3 header pin 4 (or 2) | Put a **1000 µF 10–16 V** capacitor across 5 V/GND close to the board. |
| Charger **OUT GND** | **Board GND**: Zero 3 header pin 6 | |

- Solder the wires to the header. There is no room for Dupont plugs.
- The header 5 V pin connects straight to the board's USB-C VBUS. It has **no fuse and no reverse-polarity protection**, so check the polarity three times before switching on.
- Always charge through the **charger's** USB-C on the left wall. **Never** plug a charger into the board's own USB-C while the 5 V line is connected.
- The IP5306 can supply about 2.4 A at 5 V. That is enough for the Zero 3 plus the LCD (about 2 A peak), but not for a Raspberry Pi 5 or an Orange Pi 4 Pro (see below).
- The IP5306 turns its output off when the load stays below about 50 mA for about 32 s. A running board always draws more than that.

## 3. LCD

| Signal | Connection |
|---|---|
| Video | Board (micro-)HDMI → **D2** → 15 cm FPC ribbon → **A3** → LCD HDMI-A. On the Zero 3, D2 plugs in from outside the top wall, and the ribbon comes back in at the right end of the port window. |
| Power + touch | LCD micro-USB marked **Touch** → board USB. This one cable powers the LCD and carries touch data. |

For the touch USB, the Zero 3's USB-A faces outward, so you have two options:
- **Inside:** solder a short USB cable to the Zero 3's **13-pin header**: pin 1 = 5 V, pin 2 = GND, pins 3/4 = USB2 D−/D+. [UKUR] Check the pin order against the official Zero 3 manual before soldering.
- **Outside:** use a short micro-USB cable to the USB-A port.

The backlight switch is on the LCD's right edge.

## 4. MAX17048 fuel gauge (optional)

| MAX17048 | Zero 3 | Notes |
|---|---|---|
| CELL+ / BAT (JST on Adafruit-type boards) | Battery **+**, before the charger | It measures cell voltage. Both cells are in parallel, so this is still 1S. |
| GND (battery side) | Battery **−** | |
| VIN | pin 1 (3.3 V) | |
| SDA | pin 3 (PH5) | I2C3. Enable the overlay `i2c3-ph`. |
| SCL | pin 5 (PH4) | |
| GND | pin 9 | Pin 6 is already used by the power wire. |

Check with `i2cdetect -y 3`; the MAX17048 answers at address **0x36**.

There is no kernel driver in Armbian, so a small userspace reader will write the percentage to `/run/pinguterm-battery`. The tmux status bar already reads that file. The reader is not written yet.

## 5. Keyboard

The Mini M7 is Bluetooth with its own battery, so it needs no wiring. Pair it in the TUI: `pinguterm bt`.

## Other boards

| Board | 5 V in | GND | MAX17048 SDA / SCL / 3.3 V | Video | Touch USB |
|---|---|---|---|---|---|
| Orange Pi Zero 3 | header pin 4 | pin 6 | pin 3 / 5 / 1 (I2C3) | micro-HDMI + D2 (outside) | 13-pin USB2, or USB-A outside |
| Orange Pi Zero 3W | 40-pin pin 2/4 [UKUR] | pin 6 | pin 3 / 5 / 1 [UKUR: which I2C bus] | mini-HDMI adapter | USB-C (data) with an adapter [UKUR] |
| Raspberry Pi 5 | 40-pin pin 2/4 | pin 6 | pin 3 / 5 / 1 (I2C1, `dtparam=i2c_arm=on`) | micro-HDMI 0 + D2 (inside the case) | USB-A, outside |
| Orange Pi 4 Pro | USB-C, right-angle plug inside | – | pin 3 / 5 / 1 [UKUR: which I2C bus] | HDMI-A + second A3 | USB-A, outside |

**Power for the Pi 5 and the 4 Pro:** these boards need at least 3 A; the Pi 5 wants 5 A. A single IP5306 is **not enough**.
- Use a stronger 5 V boost/charger module. It may not fit the 25 × 20 charger fence [UKUR].
- On the Pi 5, powering through GPIO also limits USB current. Set `usb_max_current_enable=1` in `config.txt`.

## Build and test order

1. Test the board and OS on a normal 5 V adapter first, without batteries.
2. Connect the batteries to the charger. Measure the 5 V output (5.0–5.2 V) **before** connecting it to the board.
3. Connect the switch, the capacitor and the board. Boot it, check the temperature (`cat /sys/class/thermal/thermal_zone*/temp`), and make sure it does not reset under load.
4. Connect the LCD (HDMI + touch USB). Optionally add the MAX17048.
5. Then fit everything into the case. See [stl-v2/README.md](stl-v2/README.md) for positions.

The older 3.5" UNO-LCD wiring (version P) is in [`wiring.md`](wiring.md) / [`wiring.html`](wiring.html) (Indonesian).
