# PinguTerm

**English** · [Bahasa Indonesia](README.id.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

A pocket Linux terminal: a 5" HDMI touch LCD, a Mini M7 keyboard and a single-board computer in one flat 3D-printed case. It is inspired by the Waveshare PocketTerm35, but built from off-the-shelf parts.

![PinguTerm v2](preview/v2_1_depan.png)

- One flat slab, **150 × 168.2 mm**. Thickness depends on the board: 24.3–31.7 mm.
- The board sits behind the LCD, and its ports come out through the top wall.
- Two flat LiPo cells sit under the keyboard. The USB-C charger and the power switch are on the left wall.
- The case is parametric OpenSCAD with four board variants. Each board name is engraved on the bottom cover.
- An optional MAX17048 fuel gauge reports battery percentage.
- A text-mode settings app (`pinguterm`) covers display, Wi-Fi, Bluetooth, audio, keyboard, time, power, auto screen-off and the system.

## Hardware

| Part | Notes |
|---|---|
| Waveshare 5inch HDMI LCD (B) | 800×480, capacitive touch. Dimensions come from the official STEP file (`ref/`). |
| Mini M7 keyboard | 132 × 67 × 9 mm, Bluetooth |
| Single-board computer | Orange Pi Zero 3 (main), Zero 3W, Raspberry Pi 5 or Orange Pi 4 Pro |
| 2× LiPo 3.7 V | 55 × 35 × 10 mm, wired in parallel |
| Charger/boost module | 25 × 20 mm, USB-C (IP5306 type) |
| Slide switch | 13 × 8 mm |
| HDMI FPC kit | Right-angle HDMI-A "A3" + 15 cm flat ribbon + right-angle micro-HDMI "D2". The Zero 3W needs a mini-HDMI adapter instead. |
| MAX17048 module (optional) | I²C fuel gauge |
| Screws | 12× 3 × 5 mm self-tapping, plus 4× M3×8 + nuts (Zero 3) or M2.5×8 + nuts (other boards) |

## Board variants

| Board | STL folder | Thickness | Notes |
|---|---|---|---|
| Orange Pi Zero 3 | [`stl-v2/opiz3/`](stl-v2/opiz3/) | 28.9 | Main build, tested |
| Orange Pi Zero 3W | [`stl-v2/opiz3w/`](stl-v2/opiz3w/) | 24.3 | Thinnest. Needs a mini-HDMI adapter. |
| Raspberry Pi 5 | [`stl-v2/rpi5/`](stl-v2/rpi5/) | 31.67 | Powered through GPIO. Needs cooling. |
| Orange Pi 4 Pro | [`stl-v2/opi4pro/`](stl-v2/opi4pro/) | 31.37 | Needs a second A3 HDMI adapter. |

Only the Zero 3 variant has been printed and assembled. The other variants are modelled from official drawings and are not printed yet. Full dimensions, every hole position and per-board notes are in **[stl-v2/README.md](stl-v2/README.md)**.

## Printing

Each folder has three parts:

| File | Orientation | Supports |
|---|---|---|
| `*_body.stl` | Face down on the bed (already flipped) | None |
| `*_bottom.stl` | Plate on the bed | None |
| `*_clamp.stl` | Flat | None |

Holes for the 3 × 5 mm screws are 2.7 mm pilots, so the screws tap straight into the plastic.

## Assembly (short version)

1. Put the LCD face down into the body. Fix it with 4× 3 × 5 mm screws through the LCD ear holes into the posts.
2. Mount the board on the bottom cover's pads with bolts from below and nuts on top. Ports face the back wall.
3. Plug D2 into the board's (micro-)HDMI port from outside the case. Route the ribbon back in through the right end of the port window to the A3 on the LCD's HDMI port.
4. Place the batteries under the keyboard area. Put the charger in its U-fence and hold it with the clamp (2× 3 × 5 mm). Fit the switch into the left wall.
5. Solder power to the board's header 5 V and GND pins. Full wiring: **[wiring-v2.md](wiring-v2.md)**.
6. Optional: snap the MAX17048 into its fence. Wire BAT+/GND, 3.3 V, SDA and SCL as described in [stl-v2/README.md](stl-v2/README.md).
7. Close the bottom cover with 6× 3 × 5 mm screws. Drop the keyboard into its pocket.

## Software

Tested on Armbian (Debian trixie) on the Orange Pi Zero 3.

```sh
cd tui && ./deploy.sh root@<device-ip>   # copy and install over SSH
pinguterm                                # on the device
```

See **[tui/README.md](tui/README.md)** for the menus, files and services. The TUI labels are currently in Indonesian.

## Repository layout

| Path | Contents |
|---|---|
| `pinguterm_v2.scad` | Current case. Parameters: `part` (body / bottom / clamp / assembly) and `board`. |
| `stl-v2/` | Ready-to-print STLs per board, plus the dimension spec |
| `tui/` | `pinguterm` settings TUI, tmux setup, install/deploy scripts |
| `preview/` | Rendered images |
| `ref/` | Third-party reference files: LCD STEP, board drawings |
| `wiring-v2.md`, `wiring-v2.svg` | Wiring for v2: power, LCD, MAX17048, per-board pins |
| `wiring.md`, `wiring.html` | Wiring for the earlier 3.5" version (Indonesian) |
| `pinguterm_35_proto.scad`, `stl/` | Earlier 3.5" prototype (version P) |
| `pi4/` | Touch overlay for a Raspberry Pi 4 + PocketTerm35 test |
| `research/`, `docs/devlog.id.md` | Research notes and the full development log (Indonesian) |

Render an STL yourself:

```sh
openscad --backend=manifold -D 'part="body"' -D 'board="opiz3"' \
  -o body.stl pinguterm_v2.scad
```

## Status / open items

Values marked **[UKUR]** ("measure") in the docs are estimates that have not been checked on real parts yet:
- the MAX17048 module size;
- Zero 3W / 4 Pro port heights;
- microSD card protrusion;
- whether the Waveshare backlight turns off when the screen blanks.

The Orange Pi 5 Pro variant is not done yet: it needs the official DXF. The software reader for the MAX17048 is not written yet.

## License

[MIT](LICENSE) © 2026 anak10thn. This covers the OpenSCAD source, STL files, scripts and documentation.

Files in `ref/` (Waveshare STEP, Raspberry Pi and Orange Pi drawings and manuals) belong to their vendors. They are included for reference only and are **not** covered by the MIT license.
