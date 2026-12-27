# PinguTerm

[English](README.md) · [Bahasa Indonesia](README.id.md) · [简体中文](README.zh-CN.md) · **日本語**

ポケットサイズの Linux 端末。5インチ HDMI タッチ LCD、Mini M7 キーボード、シングルボードコンピュータを、1つの平らな3Dプリントケースに収めている。Waveshare PocketTerm35 にインスパイアされているが、市販の部品だけで作れる。

![PinguTerm v2](preview/v2_1_depan.png)

- 1枚の平らな板状ボディ、**150 × 168.2 mm**。厚さはボードによって異なり、24.3〜31.7 mm。
- ボードは LCD の裏側に配置し、ポートは上側の壁から外に出る。
- 薄型 LiPo セル2個をキーボードの下に置く。USB-C 充電端子と電源スイッチは左側の壁にある。
- ケースはパラメトリックな OpenSCAD で、ボードごとに4つのバリアントがある。ボード名は底蓋に刻印される。
- オプションの MAX17048 燃料ゲージで、バッテリー残量(%)を表示できる。
- テキストモードの設定アプリ(`pinguterm`)で、ディスプレイ、Wi-Fi、Bluetooth、オーディオ、キーボード、時刻、電源、自動画面オフ、システムを設定できる。

## ハードウェア

| 部品 | 備考 |
|---|---|
| Waveshare 5inch HDMI LCD (B) | 800×480、静電容量式タッチ。寸法は公式 STEP ファイル(`ref/`)に基づく。 |
| Mini M7 キーボード | 132 × 67 × 9 mm、Bluetooth |
| シングルボードコンピュータ | Orange Pi Zero 3(メイン)、Zero 3W、Raspberry Pi 5、または Orange Pi 4 Pro |
| 2× LiPo 3.7 V | 55 × 35 × 10 mm、並列接続 |
| 充電/昇圧モジュール | 25 × 20 mm、USB-C(IP5306 タイプ) |
| スライドスイッチ | 13 × 8 mm |
| HDMI FPC キット | L型 HDMI-A「A3」+ 15 cm フラットリボン + L型 micro-HDMI「D2」。Zero 3W は代わりに mini-HDMI アダプタが必要。 |
| MAX17048 モジュール(オプション) | I²C 燃料ゲージ |
| ネジ | 12× 3 × 5 mm タッピングネジ、加えて 4× M3×8 + ナット(Zero 3)または M2.5×8 + ナット(その他のボード) |

## ボードのバリアント

| ボード | STL フォルダ | 厚さ | 備考 |
|---|---|---|---|
| Orange Pi Zero 3 | [`stl-v2/opiz3/`](stl-v2/opiz3/) | 28.9 | メイン構成、動作確認済み |
| Orange Pi Zero 3W | [`stl-v2/opiz3w/`](stl-v2/opiz3w/) | 24.3 | 最薄。mini-HDMI アダプタが必要。 |
| Raspberry Pi 5 | [`stl-v2/rpi5/`](stl-v2/rpi5/) | 31.67 | GPIO から給電。冷却が必要。 |
| Orange Pi 4 Pro | [`stl-v2/opi4pro/`](stl-v2/opi4pro/) | 31.37 | 2つ目の A3 HDMI アダプタが必要。 |

印刷と組み立てまで行ったのは Zero 3 バリアントのみ。ほかのバリアントは公式図面を基にモデリングしたもので、まだ印刷していない。全寸法、すべての穴位置、ボードごとの注意点は **[stl-v2/README.md](stl-v2/README.md)** にある。

## 印刷

各フォルダに3つのパーツがある。

| ファイル | 向き | サポート |
|---|---|---|
| `*_body.stl` | 面を下にしてベッドに置く(反転済み) | 不要 |
| `*_bottom.stl` | プレートをベッドに置く | 不要 |
| `*_clamp.stl` | 平置き | 不要 |

3 × 5 mm ネジ用の穴は 2.7 mm の下穴で、ネジがそのままプラスチックにタップを立てる。

## 組み立て(簡易版)

1. LCD を面を下にしてボディに入れる。LCD の耳の穴からポストに向けて 4× 3 × 5 mm ネジで固定する。
2. ボードを底蓋のパッドに載せ、下からボルト、上からナットで固定する。ポートは背面の壁側に向ける。
3. D2 をケースの外側からボードの(micro-)HDMI ポートに差し込む。リボンはポート窓の右端からケース内に戻し、LCD の HDMI ポートにある A3 につなぐ。
4. バッテリーをキーボード領域の下に置く。充電モジュールは U字フェンスに収め、クランプ(2× 3 × 5 mm)で押さえる。スイッチは左側の壁にはめ込む。
5. 電源をボードのヘッダの 5 V と GND ピンにはんだ付けする。配線の詳細は **[wiring-v2.ja.md](wiring-v2.ja.md)**。
6. オプション:MAX17048 をフェンスにはめ込む。BAT+/GND、3.3 V、SDA、SCL を [stl-v2/README.md](stl-v2/README.md) の説明どおりに配線する。
7. 底蓋を 6× 3 × 5 mm ネジで閉じる。キーボードをポケットに落とし込む。

## ソフトウェア

Orange Pi Zero 3 上の Armbian(Debian trixie)で動作確認済み。

```sh
cd tui && ./deploy.sh root@<device-ip>   # copy and install over SSH
pinguterm                                # on the device
```

メニュー、ファイル、サービスについては **[tui/README.md](tui/README.md)** を参照。TUI のラベルは現在インドネシア語。

## リポジトリ構成

| パス | 内容 |
|---|---|
| `pinguterm_v2.scad` | 現行のケース。パラメータ:`part`(body / bottom / clamp / assembly)と `board`。 |
| `stl-v2/` | ボードごとの印刷用 STL と寸法仕様 |
| `tui/` | `pinguterm` 設定 TUI、tmux 設定、インストール/デプロイスクリプト |
| `preview/` | レンダリング画像 |
| `ref/` | サードパーティの参照ファイル:LCD の STEP、ボードの図面 |
| `wiring-v2*.md`, `wiring-v2.svg` | v2 の配線:電源、LCD、MAX17048、ボード別ピン |
| `wiring.md`, `wiring.html` | 以前の3.5インチ版の配線(インドネシア語) |
| `pinguterm_35_proto.scad`, `stl/` | 以前の3.5インチ試作機(バージョン P) |
| `pi4/` | Raspberry Pi 4 + PocketTerm35 テスト用のタッチオーバーレイ |
| `research/`, `docs/devlog.id.md` | 調査メモと完全な開発ログ(インドネシア語) |

STL を自分でレンダリングするには:

```sh
openscad --backend=manifold -D 'part="body"' -D 'board="opiz3"' \
  -o body.stl pinguterm_v2.scad
```

## ステータス / 未解決項目

ドキュメント内で **[UKUR]**(インドネシア語で「測定」)と記された値は、実物でまだ確認していない推定値である。
- MAX17048 モジュールのサイズ
- Zero 3W / 4 Pro のポート高さ
- microSD カードの突出量
- 画面ブランク時に Waveshare のバックライトが消えるかどうか

Orange Pi 5 Pro バリアントは未対応で、公式 DXF が必要。MAX17048 のソフトウェア側の読み取り処理もまだ書かれていない。

## ライセンス

[MIT](LICENSE) © 2026 anak10thn。OpenSCAD ソース、STL ファイル、スクリプト、ドキュメントが対象。

`ref/` 内のファイル(Waveshare の STEP、Raspberry Pi と Orange Pi の図面およびマニュアル)は各ベンダーに帰属する。参照用として同梱しているだけで、MIT ライセンスの対象には**含まれない**。
