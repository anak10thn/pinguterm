# pinguterm – PinguTerm 設定 TUI

[English](README.md) · [Bahasa Indonesia](README.id.md) · [简体中文](README.zh-CN.md) · **日本語**

`pinguterm` は PinguTerm 用のテキストモード設定メニュー。curses と標準の Python 3 だけで動き、追加の依存関係はない。Armbian を搭載した Orange Pi Zero 3 で、3.5インチ UNO LCD と 5インチ HDMI LCD の両方で動作確認済み。
- 80×26 から 40×13 までの画面に対応。
- すべてキーボードだけで操作できる。
- メニューのラベルは現在インドネシア語。

```
pinguterm            # main menu
pinguterm wifi       # open one menu directly: layar, wifi, bt, suara, keyboard, waktu, daya, sistem
pinguterm --boot     # apply settings at boot (run by pinguterm-boot.service)
pinguterm --sleepd   # auto screen-off daemon (run by pinguterm-sleep.service)
```

| キー | 動作 |
|---|---|
| ↑↓ / j k | 移動 |
| Enter / → | 選択 |
| Esc / ← / q | 戻る |
| 1–9 | 番号で移動 |
| r | 更新 |

## インストール

自分のコンピュータから:

```sh
./deploy.sh root@<device-ip>
```

これで `pinguterm/` と `box/` を SSH 経由でコピーし、デバイス上で `box/install.sh` を実行する。`deploy.sh` のデフォルトのホストは作者のデバイスなので、自分のものを指定すること。

## メニュー

| メニュー(インドネシア語ラベル) | 内容 | 保存先 |
|---|---|---|
| 表示 (*Tampilan*) | フォントサイズ(= テキスト解像度 80×26 … 40×13)、太字フォント、画面の回転、高速/標準の LCD ドライバ、yaft のオン/オフ、auto-tmux のオン/オフ、**自動画面オフ**(なし / 1–60 分)、今すぐ画面をオフ、LCD セッションの再起動 | `/etc/pinguterm/pinguterm.conf` の `SCREEN_SLEEP`。シンボリックリンク `/usr/local/bin/yaft` → バリアント。`/etc/default/console-setup`。`/root/pinguterm/uno-tft.dts`(+ `armbian-add-overlay`、再起動が必要) |
| ネットワーク (*Jaringan*) | Wi-Fi のオン/オフ、スキャンと接続、保存済みネットワーク(優先度、バンド、パスワード、WPA2/WPA3、削除)、Wi-Fi ドライバのリセット、IP/DNS の状態、インターネット接続テスト、ホスト名 | `/etc/pinguterm/wifi.json` → `/etc/wpa_supplicant/wpa_supplicant-wlan0.conf`(`wpa_supplicant@wlan0`)+ `/etc/systemd/network/25-pinguterm-wlan0.network` |
| Bluetooth | 電源、スキャンとペアリング(パスキー表示、PIN 入力)、接続/切断、信頼設定、バッテリー、削除 | BlueZ |
| サウンド (*Suara*) | 出力(ALSA カード)、音量スライダー、ミュート、テストビープ、alsamixer | `/etc/asound.conf`、`alsactl store` |
| キーボード (Keyboard) | レイアウト、Caps Lock → Ctrl、キーリピート速度 | `/etc/default/keyboard`、`pinguterm.conf` |
| 日付と時刻 (*Tanggal & Waktu*) | タイムゾーン(検索可能)、NTP、手動で時計を設定 | timedatectl |
| 電源と CPU (*Daya & CPU*) | ガバナー、最大周波数の制限、温度 | `/etc/pinguterm/pinguterm.conf`(起動時に適用) |
| システム (*Sistem*) | 情報、SSH のオン/オフ、root パスワード、LCD の自動ログイン、カーネルの hold、apt upgrade、再起動、シャットダウン | |

## ファイル

- `pinguterm/` – Python ソース:`ui.py` はウィジェット、`sh.py` はヘルパー、メニューごとに1モジュール。
- `box/install.sh` – デバイスにインストールする:
  - アプリ → `/usr/local/lib/pinguterm/app`
  - コマンド → `/usr/local/bin/pinguterm`
  - `pinguterm-boot.service` と `pinguterm-sleep.service`
- `box/build-yaft-fonts.sh` – Terminus 12/14/16/18/20/24 の通常と太字で yaft をビルドし、`/usr/local/lib/pinguterm/yaft/` に置く。
  - フォントは yaft のバイナリにコンパイルされる。元のバイナリは `yaft-original` として残される。
  - yaft の DA2/DA3 応答にもパッチを当てる。パッチ前は、tmux の起動時に余計な「6c」が入力されていた。
- `box/tmux/` – デスクトップ風の tmux:
  - `tmux.conf` → `/root/.tmux.conf`。プレフィックスは Ctrl+Q。クリップボードは tmux バッファと OSC 52 を経由する。
  - `pinguterm-status` → `/usr/local/bin/`。画面幅に合わせて表示が変わるステータスバーのインジケータ:
    - CPU %、温度、音量
    - Bluetooth とデバイスのバッテリー
    - Wi-Fi の SSID と電波強度、LAN、またはオフライン
    - バッテリー(`/sys/class/power_supply` または `/run/pinguterm-battery` がある場合)
  - `tmux-menu.conf` – スタートメニュー(Ctrl+Q Space または ≡ をクリック)、設定ポップアップ(Ctrl+Q g またはインジケータをクリック)、htop(Ctrl+Q t)、チートシート(Ctrl+Q ?、`CHEATSHEET.md`)。
  - `keys.map` – コンソール上の Shift/Alt+矢印を xterm コードに変換する loadkeys マップ。Alt+Left/Right では VT が切り替わらなくなる。代わりに Ctrl+Alt+F1..F6 を使う。
  - `autotmux.sh` – `/root/.bashrc` から実行される。LCD(yaft)上では `tmux new -A -s lcd` を起動する。SSH 経由では `tmux attach -t lcd` を使う。無効にするには `/etc/pinguterm-no-tmux` を作成する。
- `pinguterm/screensleep.py` + `box/pinguterm-sleep.service` – 自動画面オフのデーモン:
  - すべての `/dev/input/event*` を監視する。3 秒ごとに再スキャンするので、新しくつないだ Bluetooth キーボードも対象になる。
  - `SCREEN_SLEEP` 分間操作がないと、すべての `/sys/class/graphics/fb*/blank` に `4` を書き込む。HDMI では DPMS オフになる。
  - 何か入力があると画面が再びオンになる。復帰に使ったキーも入力される。
  - 「今すぐ画面をオフ」:TUI が `/run/pinguterm-sleep-now` を作成する。デーモンは Enter を離す時間を取るため 0.8 秒待ってからブランクにする。
  - サービスを停止すると画面が再びオンになる。

自動バックアップ:TUI が初めてシステムファイルを変更するとき、`<file>.bak-pinguterm` にコピーする。`wifis:` ブロックを持つほかの netplan ファイルは `*.off-pinguterm` にリネームされる。
