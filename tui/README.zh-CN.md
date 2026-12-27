# pinguterm – PinguTerm 设置 TUI

[English](README.md) · [Bahasa Indonesia](README.id.md) · **简体中文** · [日本語](README.ja.md)

`pinguterm` 是 PinguTerm 的文本模式设置菜单。它基于 curses 和系统自带的 Python 3,没有额外依赖。已在运行 Armbian 的 Orange Pi Zero 3 上测试,3.5" UNO LCD 和 5" HDMI LCD 均可使用。
- 适配 80×26 到 40×13 的屏幕。
- 只用键盘就能完成所有操作。
- 菜单标签目前是印尼语。

```
pinguterm            # main menu
pinguterm wifi       # open one menu directly: layar, wifi, bt, suara, keyboard, waktu, daya, sistem
pinguterm --boot     # apply settings at boot (run by pinguterm-boot.service)
pinguterm --sleepd   # auto screen-off daemon (run by pinguterm-sleep.service)
```

| 按键 | 操作 |
|---|---|
| ↑↓ / j k | 移动 |
| Enter / → | 选择 |
| Esc / ← / q | 返回 |
| 1–9 | 跳转 |
| r | 刷新 |

## 安装

在你的电脑上执行:

```sh
./deploy.sh root@<device-ip>
```

这会通过 SSH 复制 `pinguterm/` 和 `box/`,并在设备上运行 `box/install.sh`。`deploy.sh` 中的默认主机是作者自己的设备,所以请传入你自己的地址。

## 菜单

| 菜单(印尼语标签) | 内容 | 保存位置 |
|---|---|---|
| 显示(*Tampilan*) | 字号(= 文本分辨率 80×26 … 40×13)、粗体字体、屏幕旋转、快速/标准 LCD 驱动、yaft 开/关、自动 tmux 开/关、**自动息屏**(从不 / 1–60 分钟)、立即息屏、重启 LCD 会话 | `/etc/pinguterm/pinguterm.conf` 中的 `SCREEN_SLEEP`;符号链接 `/usr/local/bin/yaft` → 对应版本;`/etc/default/console-setup`;`/root/pinguterm/uno-tft.dts`(+ `armbian-add-overlay`,需要重启) |
| 网络(*Jaringan*) | Wi-Fi 开/关、扫描并连接、已保存的网络(优先级、频段、密码、WPA2/WPA3、删除)、重置 Wi-Fi 驱动、IP/DNS 状态、联网测试、主机名 | `/etc/pinguterm/wifi.json` → `/etc/wpa_supplicant/wpa_supplicant-wlan0.conf`(`wpa_supplicant@wlan0`)+ `/etc/systemd/network/25-pinguterm-wlan0.network` |
| 蓝牙(Bluetooth) | 电源、扫描并配对(显示 passkey,询问 PIN)、连接/断开、信任、电池、移除 | BlueZ |
| 声音(*Suara*) | 输出(ALSA 声卡)、音量滑块、静音、测试提示音、alsamixer | `/etc/asound.conf`、`alsactl store` |
| 键盘(Keyboard) | 布局、Caps Lock → Ctrl、按键重复速率 | `/etc/default/keyboard`、`pinguterm.conf` |
| 日期与时间(*Tanggal & Waktu*) | 时区(可搜索)、NTP、手动设置时钟 | timedatectl |
| 电源与 CPU(*Daya & CPU*) | 调度器(governor)、最大频率限制、温度 | `/etc/pinguterm/pinguterm.conf`(开机时应用) |
| 系统(*Sistem*) | 信息、SSH 开/关、root 密码、LCD 自动登录、内核锁定(hold)、apt upgrade、重启、关机 | |

## 文件

- `pinguterm/` – Python 源码:`ui.py` 为控件,`sh.py` 为辅助函数,每个菜单一个模块。
- `box/install.sh` – 在设备上安装:
  - 应用 → `/usr/local/lib/pinguterm/app`
  - 命令 → `/usr/local/bin/pinguterm`
  - `pinguterm-boot.service` 和 `pinguterm-sleep.service`
- `box/build-yaft-fonts.sh` – 为 Terminus 12/14/16/18/20/24(常规和粗体)构建 yaft,输出到 `/usr/local/lib/pinguterm/yaft/`。
  - 字体是编译进 yaft 二进制文件里的。原始二进制文件保留为 `yaft-original`。
  - 它还会给 yaft 的 DA2/DA3 响应打补丁。打补丁之前,tmux 启动时会误输入一个多余的 "6c"。
- `box/tmux/` – 桌面风格的 tmux:
  - `tmux.conf` → `/root/.tmux.conf`。前缀键是 Ctrl+Q。剪贴板通过 tmux 缓冲区和 OSC 52 工作。
  - `pinguterm-status` → `/usr/local/bin/`。状态栏指示器,会根据屏幕宽度自适应:
    - CPU 占用率、温度、音量;
    - 蓝牙和设备电量;
    - Wi-Fi SSID 与信号强度、LAN,或离线;
    - 电池(如果存在 `/sys/class/power_supply` 或 `/run/pinguterm-battery`)。
  - `tmux-menu.conf` – 开始菜单(Ctrl+Q Space 或点击 ≡)、设置弹窗(Ctrl+Q g 或点击某个指示器)、htop(Ctrl+Q t)、速查表(Ctrl+Q ?,`CHEATSHEET.md`)。
  - `keys.map` – loadkeys 映射表,把控制台上的 Shift/Alt+方向键转换成 xterm 编码。Alt+左/右不再切换 VT;请改用 Ctrl+Alt+F1..F6。
  - `autotmux.sh` – 由 `/root/.bashrc` 运行。在 LCD(yaft)上会启动 `tmux new -A -s lcd`。通过 SSH 时,使用 `tmux attach -t lcd`。要禁用它,创建 `/etc/pinguterm-no-tmux`。
- `pinguterm/screensleep.py` + `box/pinguterm-sleep.service` – 自动息屏守护进程:
  - 监视所有 `/dev/input/event*`。每 3 秒重新扫描一次,所以新连接的蓝牙键盘也会被纳入。
  - 空闲 `SCREEN_SLEEP` 分钟后,向每个 `/sys/class/graphics/fb*/blank` 写入 `4`。在 HDMI 上这相当于 DPMS 关闭。
  - 任何输入都会重新点亮屏幕。唤醒用的按键也会被输入。
  - "立即息屏":TUI 创建 `/run/pinguterm-sleep-now`。守护进程等待 0.8 秒,让 Enter 键得以松开,然后熄屏。
  - 停止该服务会重新点亮屏幕。

自动备份:TUI 第一次修改某个系统文件时,会把它复制为 `<file>.bak-pinguterm`。其他含有 `wifis:` 块的 netplan 文件会被重命名为 `*.off-pinguterm`。
