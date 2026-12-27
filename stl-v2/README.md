# PinguTerm v2 – full STL dimensions

**English** · [Bahasa Indonesia](README.id.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

Source: `../pinguterm_v2.scad`. The numbers below are for the **Orange Pi Zero 3** variant (`opiz3/`). For the other boards, see *Board variants* at the end. All values are in **mm**. **[UKUR]** marks an estimate that has not been measured on real parts yet.

**Coordinates** (as assembled, viewed from the front):
- **x** = left → right, from the left edge of the case.
- **y** = front → back, from the front edge. Front = keyboard side (nearest the user). Back = top wall, where the board's ports are.
- **z** = bottom → top, from the underside of the bottom cover. z = 28.9 is the case face.

| File | Size (x × y × z) | Printing |
|---|---|---|
| `opiz3/pinguterm_v2_opiz3_body.stl` | 150 × 168.2 × 28.9 | already flipped, **face on the bed**, no supports |
| `opiz3/pinguterm_v2_opiz3_bottom.stl` | 145.4 × 163.6 × 18.2 | plate on the bed |
| `opiz3/pinguterm_v2_opiz3_clamp.stl` | 6.5 × 36.5 × 2 | flat |

## Screws

| Used for | Screw | Hole |
|---|---|---|
| LCD (4×), bottom cover (6×), charger clamp (2×) | 3 × 5 | **Ø2.7** pilot (taps into the plastic). Through hole Ø3.4. Head recess Ø6.2 × 1.2. |
| Orange Pi (4×) | M3 × 8 + M3 nut | Ø3.3 hole. Head recess Ø6.2 × 2 from below. Nut on top of the PCB. |

## Body (`body`)

- Outside 150 × 168.2 × 28.9, corner radius R5.
- Side walls 2, face plate 1.5. The inside is open downward up to z 27.4.

**Face (z 28.9)**
- **Keyboard pocket** (Mini M7, 132 × 67 × 9):
  - 132.6 × 67.6, R3, at x 8.7–141.3, y 5–72.6.
  - Pocket floor at z 18.4, so it is 10.5 deep and the keyboard sits 1.5 below the face.
  - Inner lip 1.2 (z 17.2–18.4). Top-edge chamfer 0.4.
  - Finger notch at the front center (x 75, 28 × 14 ellipse).
- **LCD window:**
  - Active area + 0.3: 108.6 × 65.4, at x 20.7–129.3, y 89.8–155.2.
  - 45° chamfer toward the face, so the opening is 110.6 × 67.4 at the face.

**Right wall:** keyboard port/switch slot at y 25.3–41.3 (16 wide), from z 19.4 up.

**Left wall**

| Opening | y | z | Size |
|---|---|---|---|
| Charger USB-C (stadium) | 83.75–96.25 | center 6.25 | 12.5 × 6.5 |
| Switch | 108.7–122.3 | 6.7–15.3 | 13.6 × 8.6 (switch is 13 × 8; 13.2 × 8.2 did not fit when printed) |

**Top (back) wall: one rectangular window for the Orange Pi ports**
- Window x **36.9–95.9** (59 wide), z **4.2–19.45** (15.25 tall), R1.
- Port positions inside the window. They come from the official Orange Pi CAD and have not been measured on a real board.

| Port | x | z |
|---|---|---|
| RJ45 | 38.1–54.55 | 5.2–19.0 |
| USB-A | 55.65–61.35 | 5.2–19.0 |
| USB-C (board power) | 65.5–70.0 | 5.2–15.1 |
| micro-HDMI (D2 plugged in from outside) | 74.0–82.9 | 4.5–8.3 |
| FPC ribbon entry (9 wide) | 82.9–95.9 | up to 19.45 |

**LCD posts:** 4×, Ø6.5, from the face plate down to z 21.25. Ø2.7 pilot, 6 deep.

| | x | y |
|---|---|---|
| front left | 17.5 | 78.3 |
| back left | 17.5 | 162.3 |
| front right | 132.5 | 78.3 |
| back right | 132.5 | 162.3 |

Post spacing is 115 × 84, the same as the LCD ear holes.

**Bottom-cover bosses:** 6×, Ø7, Ø2.7 pilot, about 6 deep.

| | x | y | Height |
|---|---|---|---|
| front left / right | 5.5 / 144.5 | 5.5 | short, against the wall |
| middle left / right | 5.5 / 144.5 | 66 | short, against the wall |
| back left / right | 8 / 142 | 162.2 | full height to the face plate, in the gaps beside the LCD |

## Bottom cover (`bottom`)

- **Plate:** 145.4 × 163.6 × 3, at x 2.3–147.7, y 2.3–165.9, R2. Gap to the body walls 0.3 per side.
- **Rim:** 2.5 tall (z 3–5.5), 1.5 wide. The rim is open in front of the charger (left, y 79–101) and in front of the board ports (back, x 31.5–88.5).
- **Screw holes:** 6× Ø3.4 at the boss positions, head recess Ø6.2 × 1.2 from below.

**Batteries: 2× LiPo 55 × 35 × 10**
- Pockets at x 18.5–73.5 and 76.5–131.5, y 21.3–56.3.
- End stops: 2 × 35, 4 tall, at x 16–18 and 132–134.
- 2 keyboard support ribs at x 12.7–137.3, y 18.8–20.8 and 56.8–58.8, up to z 18.2.

**Charger module 25 × 20**
- Sits at x 3.3–28.3, y 80–100. USB-C exits the left wall.
- U-fence 3.5 tall, with a cable gap at the back.
- Front stop 2.5 tall.
- **2 clamp posts:** Ø6.5 at x 6.8, y 75 and y 105. Top at z 7.9, Ø2.7 pilot.

**Orange Pi Zero 3**
- Board at x 32.5–87.5, y 114.8–164.8. Ports face the top wall.
- 4 pads Ø9, top at z 3.9. The PCB sits 0.9 above the plate.
- Bolt holes: Ø3.3, head recess Ø6.2 × 2 from below, spacing 45.06 × 49.94.

| | x | y |
|---|---|---|
| front left | 35.03 | 117.27 |
| front right | 84.97 | 117.27 |
| back left | 35.03 | 162.33 |
| back right | 84.97 | 162.33 |

- **Cavity** for solder joints:
  - x 33.3–86.7, from y 113.6 to the back, 2.5 deep. The 0.5 floor is **not through**.
  - Extra room for the RJ45 legs: x 37.8–54.85, from y 144.3.
- **microSD slot:**
  - Slot space x 38.4–50.5, y 115.3–127.6. This trims the front-left pad slightly.
  - **Through window x 38.4–50.5, y 100.3–116.3 (12 × 16, R1).**
  - You can insert and remove the card from below without opening the case. Lay the card flat with the contacts up (toward the PCB) and push it toward the back.

**MAX17048 fuel gauge (battery level)** [UKUR]
- Fence 2 tall, 1.2 thick, at x 62.5–90.5, y 84.5–106.1. The inside is 26.0 × 18.4.
  - That fits a 25.4 × 17.8 module (Adafruit size, **not measured yet**) plus 0.3 per side.
- 8 mm cable gaps on the left and right sides.
- **2 snap tabs** at the middle of the long sides (front and back):
  - 6 wide, 1.0 thick, with a 0.7 slot from the fence so they flex.
  - The hook reaches 0.7 inward. Its underside is 0.15 above the PCB (PCB 1.6 [UKUR]). Its top is sloped.
  - Press the module in to fit it. Pull the tabs outward to remove it. Add double-sided tape if it still wobbles.
- About 7 mm of space above the module before the lowest LCD component. Module plus connector can be at most 7.6 above the plate.
- Wiring:
  - BAT+ and GND go to the battery, before the charger.
  - VCC 3.3 V to pin 1, SDA to pin 3 (PH5), SCL to pin 5 (PH4), GND to pin 9 (pin 6 is the power wire). Full wiring: [../wiring-v2.md](../wiring-v2.md).
  - Use the `i2c3-ph` overlay.
  - The kernel driver is not in Armbian, so the value is read from userspace and written to `/run/pinguterm-battery`.

## Charger clamp (`clamp`)

6.5 × 36.5 × 2 with rounded ends, and 2× Ø3.4 holes 30 apart. It goes across the charger's USB-C body and is fixed with 2× 3 × 5 screws into the bottom-cover posts.

## Key heights (z)

| | z |
|---|---|
| Case face | 28.9 |
| Underside of the face plate | 27.4 |
| LCD touch surface (against the face plate) | 27.4 |
| Back of the LCD PCB | 19.55 (LCD 7.85 thick, PCB 1.6, from the STEP file) |
| Top of the board's RJ45 / USB-A | about 19.0 (about 0.5 clearance to the LCD PCB) |
| Top of the board PCB | 5.2 |
| Bottom of the board PCB | 3.9 |
| Top of the bottom-cover plate | 3.0 |

## Board variants

One scad file. Pick the board with `-D 'board="..."'`.

Each board's STLs are in their own folder: `stl-v2/<board>/pinguterm_v2_<board>_{body,bottom,clamp}.stl`. The board name ("PinguTerm v2 - ...") is engraved 0.6 deep on the outside of the bottom cover and reads from below.

Width and length are the same for every board (150 × 168.2). These change per board: thickness, port window, bolt pads, microSD window and MAX17048 position.

| Board | Folder | Thickness | Board position (x, y) | Bolts | Port window (x, z) | microSD window (x, y) | Dimension source |
|---|---|---|---|---|---|---|---|
| Orange Pi Zero 3 | `opiz3/` | 28.9 | 32.5–87.5, 114.8–164.8 | M3×8 + nut | 36.9–95.9, 4.2–19.45 | 38.4–50.5, 100.3–116.3 | official CAD |
| Orange Pi Zero 3W | `opiz3w/` | **24.3** | **42.5–107.5** (centered), 132.8–164.8 | M2.5×8 + nut | 47.8–113.4, 4.1–10.0 | 107.5–123.5, 144.6–157.2 (card exits to the **right**) | scaled DXF image, ±1 [UKUR] |
| Raspberry Pi 5 | `rpi5/` | **31.67** | 74.5–130.5, 79.8–164.8 | M2.5×8 + nut | 75.0–129.5, 4.4–22.2 | 96.5–108.0, 62.5–78.5 | official mechanical drawing, ±0.5 |
| Orange Pi 4 Pro | `opi4pro/` | **31.37** | 75–131, 75.7–164.8 | M2.5×8 + nut | 74.6–130.1, 4.5–21.9 | 83.0–94.6, 59.2–75.2 | scaled DXF image, ±1 [UKUR] |

M2.5 bolt holes are Ø2.8 with a Ø5.2 × 2 head recess from below. Hole positions for each board are in `BOARDS` in the scad file.

### Zero 3W
- The ports (mini-HDMI, USB-C data/DP, USB-C power) are on the long side and face the top wall. The FPC ribbon enters on the right of the window, as on the Zero 3.
- **Needs a mini-HDMI adapter** instead of the micro-HDMI D2.
- It is the thinnest variant because the ports are only about 3.4 mm tall.
- The board is centered. The case is 0.4 thicker (24.3) so the 40-pin header, if fitted (8.6 tall), clears a chip on the LCD back (`T_extra`). Without a header it can go back to 23.9.
- These are estimates [UKUR]: microSD position, 40-pin header height, fan header on the underside.

### Raspberry Pi 5
- RJ45 and both stacked USB-A ports exit the top wall.
- The micro-HDMI and USB-C ports are on the board's right side, **inside the case**. D2 plugs into micro-HDMI 0 inside, and the ribbon runs straight to the A3 on the LCD.
- Power goes through GPIO pins 2/4 (5 V) and GND. USB-C is not used.
- The 16.4 mm USB stack must pass through a gap in the LCD-back components (x 74–111), so the board only fits on the right (right edge x 129–132).
- **Heat:** the Pi 5 needs cooling. The Active Cooler (about 9 mm) fits under the USB ports, but the case is closed. Measure the temperature [UKUR]; it may need vent holes.

### Orange Pi 4 Pro
- RJ45 and both stacked USB ports exit the top wall.
- USB-C power, full-size HDMI and the audio jack are on the right side, inside the case.
- **HDMI needs a second A3:** board HDMI-A → ribbon → A3 on the LCD. The bottom-cover rim is open in front of that adapter.
- Power goes through USB-C, with a right-angle plug inside. Power through GPIO is not verified.
- Port heights are estimates [UKUR].

### Orange Pi 5 Pro
- **Not done yet.** There is no downloadable official dimension drawing, so the hole and port positions are unknown.
- It needs the official DXF (Orange Pi Google Drive, login required) or manual measurements.

Reference images: `../ref/boards/`.
