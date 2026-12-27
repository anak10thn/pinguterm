# PinguTerm v2 – 接线

[English](wiring-v2.md) · [Bahasa Indonesia](wiring-v2.id.md) · **简体中文** · [日本語](wiring-v2.ja.md)

v2 外壳(5 英寸 HDMI LCD,主板位于 LCD 后方)的接线。图中画的是 Orange Pi Zero 3。其他主板的差异见 *其他主板* 下方的表格。

**[UKUR]** 表示尚未在实物零件上核对过的数值。

![Wiring diagram](wiring-v2.svg)

## 1. 电池 → 充电模块

| 起点 | 终点 | 说明 |
|---|---|---|
| LiPo #1 红线 (+) 和 LiPo #2 红线 (+) | 充电模块 **B+ / BAT+** | 并联:+ 接 +,− 接 −。 |
| LiPo #1 黑线 (−) 和 LiPo #2 黑线 (−) | 充电模块 **B− / BAT−** | |

两块电芯并联之前:
1. **分别测量两块电芯。** 电压差必须**小于 0.05 V**。如果更高,先把每块电芯单独充满。
2. 每块电芯都需要**保护板**:引线末端的那块小电路板,通常包在黄色胶带下面。如果电芯没有保护板,请加一块**额定电流 ≥3 A 的 1S BMS**。
3. 使用 **AWG 20–22** 导线。B+ 上可选加一个 3 A 自恢复保险丝。

## 2. 充电模块 → 开关 → 主板

| 起点 | 终点 | 说明 |
|---|---|---|
| 充电模块 **OUT 5V** | **开关**的中间脚 | 只切换 + 线。开关额定电流必须 ≥2 A。 |
| 开关的另一脚 | **主板 5 V**:Zero 3 排针第 4 脚(或第 2 脚) | 在靠近主板处,于 5 V/GND 之间并联一个 **1000 µF 10–16 V** 电容。 |
| 充电模块 **OUT GND** | **主板 GND**:Zero 3 排针第 6 脚 | |

- 导线直接焊在排针上。没有空间容纳杜邦插头。
- 排针的 5 V 脚直接连到主板 USB-C 的 VBUS。它**没有保险丝,也没有反接保护**,所以开机前请把极性检查三遍。
- 充电一律通过左侧壁板上**充电模块的** USB-C。5 V 线路接通时,**绝对不要**把充电器插到主板自带的 USB-C 上。
- IP5306 在 5 V 下大约能提供 2.4 A。这足够 Zero 3 加 LCD(峰值约 2 A),但不够 Raspberry Pi 5 或 Orange Pi 4 Pro(见下文)。
- 当负载持续约 32 秒低于约 50 mA 时,IP5306 会关闭输出。运行中的主板耗电始终高于这个值。

## 3. LCD

| 信号 | 连接 |
|---|---|
| 视频 | 主板 (micro-)HDMI → **D2** → 15 cm FPC 排线 → **A3** → LCD HDMI-A。在 Zero 3 上,D2 从顶部壁板外侧插入,排线从接口窗口的右端穿回内部。 |
| 供电 + 触摸 | LCD 上标有 **Touch** 的 micro-USB → 主板 USB。这一根线既给 LCD 供电,也传输触摸数据。 |

触摸用的 USB 方面,Zero 3 的 USB-A 朝外,所以有两种做法:
- **内部:** 把一根短 USB 线焊到 Zero 3 的 **13 针排针**上:第 1 脚 = 5 V,第 2 脚 = GND,第 3/4 脚 = USB2 D−/D+。[UKUR] 焊接前请对照 Zero 3 官方手册核对引脚顺序。
- **外部:** 用一根短 micro-USB 线接到 USB-A 口。

背光开关在 LCD 的右侧边缘。

## 4. MAX17048 电量计(可选)

| MAX17048 | Zero 3 | 说明 |
|---|---|---|
| CELL+ / BAT(Adafruit 类模块上为 JST) | 电池 **+**,位于充电模块之前 | 它测量电芯电压。两块电芯是并联的,所以仍然是 1S。 |
| GND(电池侧) | 电池 **−** | |
| VIN | 第 1 脚 (3.3 V) | |
| SDA | 第 3 脚 (PH5) | I2C3。启用 overlay `i2c3-ph`。 |
| SCL | 第 5 脚 (PH4) | |
| GND | 第 9 脚 | 第 6 脚已被电源线占用。 |

用 `i2cdetect -y 3` 检查;MAX17048 的响应地址是 **0x36**。

Armbian 中没有内核驱动,所以会用一个小型用户空间读取程序把百分比写入 `/run/pinguterm-battery`。tmux 状态栏已经在读取这个文件。该读取程序尚未编写。

## 5. 键盘

Mini M7 是蓝牙键盘,自带电池,无需接线。在 TUI 中配对:`pinguterm bt`。

## 其他主板

| 主板 | 5 V 输入 | GND | MAX17048 SDA / SCL / 3.3 V | 视频 | 触摸 USB |
|---|---|---|---|---|---|
| Orange Pi Zero 3 | 排针第 4 脚 | 第 6 脚 | 第 3 / 5 / 1 脚 (I2C3) | micro-HDMI + D2(外侧) | 13 针 USB2,或外侧 USB-A |
| Orange Pi Zero 3W | 40 针第 2/4 脚 [UKUR] | 第 6 脚 | 第 3 / 5 / 1 脚 [UKUR: 哪条 I2C 总线] | mini-HDMI 转接头 | USB-C(数据)加转接头 [UKUR] |
| Raspberry Pi 5 | 40 针第 2/4 脚 | 第 6 脚 | 第 3 / 5 / 1 脚 (I2C1, `dtparam=i2c_arm=on`) | micro-HDMI 0 + D2(外壳内侧) | USB-A,外侧 |
| Orange Pi 4 Pro | USB-C,内部使用直角插头 | – | 第 3 / 5 / 1 脚 [UKUR: 哪条 I2C 总线] | HDMI-A + 第二个 A3 | USB-A,外侧 |

**Pi 5 和 4 Pro 的供电:** 这两块主板至少需要 3 A;Pi 5 需要 5 A。单个 IP5306 **不够用**。
- 请使用更强的 5 V 升压/充电模块。它可能装不进 25 × 20 的充电模块围栏 [UKUR]。
- 在 Pi 5 上,通过 GPIO 供电还会限制 USB 电流。请在 `config.txt` 中设置 `usb_max_current_enable=1`。

## 搭建与测试顺序

1. 先用普通 5 V 适配器测试主板和系统,不接电池。
2. 把电池接到充电模块。在接到主板**之前**,先测量 5 V 输出(5.0–5.2 V)。
3. 接上开关、电容和主板。开机,检查温度(`cat /sys/class/thermal/thermal_zone*/temp`),并确认负载下不会重启。
4. 接上 LCD(HDMI + 触摸 USB)。可选:加装 MAX17048。
5. 然后把所有东西装进外壳。位置见 [stl-v2/README.md](stl-v2/README.md)。

早期 3.5" UNO-LCD 的接线(版本 P)在 [`wiring.md`](wiring.md) / [`wiring.html`](wiring.html)(印尼语)。
