# PinguTerm

[English](README.md) · [Bahasa Indonesia](README.id.md) · **简体中文** · [日本語](README.ja.md)

一台口袋 Linux 终端:5 英寸 HDMI 触摸屏、Mini M7 键盘和一块单板计算机,全部装进一个扁平的 3D 打印外壳里。灵感来自 Waveshare PocketTerm35,但全部使用现成的通用零件。

![PinguTerm v2](preview/v2_1_depan.png)

- 一整块扁平机身,**150 × 168.2 mm**。厚度取决于所用主板:24.3–31.7 mm。
- 主板位于 LCD 后方,接口从顶部壁板引出。
- 两块扁平 LiPo 电芯放在键盘下方。USB-C 充电口和电源开关位于左侧壁板。
- 外壳是参数化的 OpenSCAD 模型,支持四种主板型号。每种主板的名称都刻在底盖上。
- 可选的 MAX17048 电量计可显示电池电量百分比。
- 文本模式的设置程序(`pinguterm`)涵盖显示、Wi-Fi、蓝牙、音频、键盘、时间、电源、自动息屏和系统设置。

## 硬件

| 零件 | 说明 |
|---|---|
| Waveshare 5inch HDMI LCD (B) | 800×480,电容触摸。尺寸取自官方 STEP 文件(`ref/`)。 |
| Mini M7 键盘 | 132 × 67 × 9 mm,蓝牙 |
| 单板计算机 | Orange Pi Zero 3(主力)、Zero 3W、Raspberry Pi 5 或 Orange Pi 4 Pro |
| 2× LiPo 3.7 V | 55 × 35 × 10 mm,并联接线 |
| 充电/升压模块 | 25 × 20 mm,USB-C(IP5306 类型) |
| 滑动开关 | 13 × 8 mm |
| HDMI FPC 套件 | 直角 HDMI-A "A3" + 15 cm 排线 + 直角 micro-HDMI "D2"。Zero 3W 需改用 mini-HDMI 转接头。 |
| MAX17048 模块(可选) | I²C 电量计 |
| 螺丝 | 12× 3 × 5 mm 自攻螺丝,另加 4× M3×8 + 螺母(Zero 3)或 M2.5×8 + 螺母(其他主板) |

## 主板型号

| 主板 | STL 文件夹 | 厚度 | 说明 |
|---|---|---|---|
| Orange Pi Zero 3 | [`stl-v2/opiz3/`](stl-v2/opiz3/) | 28.9 | 主力方案,已测试 |
| Orange Pi Zero 3W | [`stl-v2/opiz3w/`](stl-v2/opiz3w/) | 24.3 | 最薄。需要 mini-HDMI 转接头。 |
| Raspberry Pi 5 | [`stl-v2/rpi5/`](stl-v2/rpi5/) | 31.67 | 通过 GPIO 供电。需要散热。 |
| Orange Pi 4 Pro | [`stl-v2/opi4pro/`](stl-v2/opi4pro/) | 31.37 | 需要第二个 A3 HDMI 转接头。 |

目前只有 Zero 3 型号打印并组装过。其他型号是根据官方图纸建模的,尚未打印。完整尺寸、每个孔位以及各主板的注意事项见 **[stl-v2/README.md](stl-v2/README.md)**。

## 打印

每个文件夹包含三个零件:

| 文件 | 摆放方向 | 支撑 |
|---|---|---|
| `*_body.stl` | 正面朝下放在打印板上(已翻转) | 无 |
| `*_bottom.stl` | 底板平面贴在打印板上 | 无 |
| `*_clamp.stl` | 平放 | 无 |

3 × 5 mm 螺丝的孔是 2.7 mm 的引导孔,螺丝可以直接攻入塑料。

## 组装(简要版)

1. 将 LCD 正面朝下放入机身。用 4× 3 × 5 mm 螺丝穿过 LCD 的耳孔,拧入立柱固定。
2. 将主板安装在底盖的垫柱上,螺栓从下方穿入,螺母在上方锁紧。接口朝向后壁。
3. 从外壳外侧把 D2 插入主板的(micro-)HDMI 接口。排线从接口窗口的右端穿回外壳内部,接到 LCD HDMI 接口上的 A3。
4. 将电池放在键盘区域下方。把充电模块放进它的 U 形围栏,并用压板(2× 3 × 5 mm)固定。将开关装入左侧壁板。
5. 将电源线焊接到主板排针的 5 V 和 GND 引脚。完整接线:**[wiring-v2.zh-CN.md](wiring-v2.zh-CN.md)**。
6. 可选:将 MAX17048 卡入它的围栏。按 [stl-v2/README.md](stl-v2/README.md) 的说明接好 BAT+/GND、3.3 V、SDA 和 SCL。
7. 用 6× 3 × 5 mm 螺丝合上底盖。将键盘放入它的凹槽。

## 软件

已在 Orange Pi Zero 3 上的 Armbian(Debian trixie)中测试。

```sh
cd tui && ./deploy.sh root@<device-ip>   # copy and install over SSH
pinguterm                                # on the device
```

菜单、文件和服务详见 **[tui/README.md](tui/README.md)**。TUI 的界面标签目前是印尼语。

## 仓库结构

| 路径 | 内容 |
|---|---|
| `pinguterm_v2.scad` | 当前外壳。参数:`part`(body / bottom / clamp / assembly)和 `board`。 |
| `stl-v2/` | 按主板分类、可直接打印的 STL,以及尺寸规格说明 |
| `tui/` | `pinguterm` 设置 TUI、tmux 配置、安装/部署脚本 |
| `preview/` | 渲染图 |
| `ref/` | 第三方参考文件:LCD STEP、主板图纸 |
| `wiring-v2*.md`, `wiring-v2.svg` | v2 接线:供电、LCD、MAX17048、各主板引脚 |
| `wiring.md`, `wiring.html` | 早期 3.5" 版本的接线(印尼语) |
| `pinguterm_35_proto.scad`, `stl/` | 早期 3.5" 原型(版本 P) |
| `pi4/` | 用于 Raspberry Pi 4 + PocketTerm35 测试的触摸 overlay |
| `research/`, `docs/devlog.id.md` | 调研笔记和完整开发日志(印尼语) |

自行渲染 STL:

```sh
openscad --backend=manifold -D 'part="body"' -D 'board="opiz3"' \
  -o body.stl pinguterm_v2.scad
```

## 状态 / 待办事项

文档中标有 **[UKUR]**(印尼语"待测量")的数值是估计值,尚未在实物零件上核对:
- MAX17048 模块的尺寸;
- Zero 3W / 4 Pro 的接口高度;
- microSD 卡的凸出量;
- 屏幕熄灭时 Waveshare 背光是否会关闭。

Orange Pi 5 Pro 型号尚未完成:需要官方 DXF 文件。MAX17048 的软件读取程序也还没有写。

## 许可证

[MIT](LICENSE) © 2026 anak10thn。涵盖 OpenSCAD 源码、STL 文件、脚本和文档。

`ref/` 中的文件(Waveshare STEP、Raspberry Pi 和 Orange Pi 的图纸与手册)归各厂商所有。它们仅供参考,**不**适用 MIT 许可证。
