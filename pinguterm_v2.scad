// =====================================================================
//  PinguTerm v2 (2026-12-20) – slab ala versi P, tapi:
//   - LCD Waveshare 5inch HDMI LCD (B) 800x480 (ukuran dari 3D STEP resmi, ref/waveshare_5in_hdmi_b.*)
//   - keyboard lama Mini M7 132 x 67 x 9 (kantong = base_v2.1, clr 0.3, kb_extra 1.5 – "fit banget")
//   - LCD di TENGAH (A3 + micro-USB siku cuma makan ±10 mm di kanan)
//   - Orange Pi Zero 3 di belakang LCD (komponen menghadap punggung LCD), port menghadap dinding ATAS,
//     duduk di tutup bawah (rongga untuk kaki solder, lantai 0.5), M3x8 + mur. Tumpukan LCD+OPi 25 mm (diukur user)
//   - micro-HDMI dicolok D2 dari LUAR, pita FPC (lebar 9) masuk lewat celah di dinding atas ke A3 di LCD
//   - baterai 2x LiPo 55x35x10 (dudukan sama dengan P), modul charger 25x20 dikunci plat penekan
//   - saklar 13 x 8 mm (dinding kiri)
//  Sekrup: LCD / tutup bawah / plat charger = 3 x 5 mm (diukur user 2026-12-21). Orange Pi = M3x8 + mur.
//  Koordinat: x ke kanan, y menjauh dari user (keyboard di depan, LCD di belakang), z ke atas (muka).
//  Body dicetak MUKA DI BED (tanpa support). [UKUR] = belum dicek dengan barang asli.
// =====================================================================
part  = "assembly";   // assembly | inside | body | bottom | clamp
board = "opiz3"; bd_x_override = undef;   // opiz3 | opiz3w | rpi5 | opi4pro      // opiz3 | ... (lihat BOARDS di bawah) – label board diukir di luar tutup bawah
$fn = 48;

// ---------- casing ----------
floor_t = 3;
// ---------- data board (koordinat lokal: X = sisi panjang menuju port (port di X max), Y = lebar,
//            Z dari muka ATAS PCB; komponen ke atas, sisi bawah negatif). Di casing: X -> +y (ke dinding atas),
//            Y -> -x (Y=0 di kanan, dekat HDMI LCD), board telungkup ke punggung LCD.
// record: [key, label, [X, Y], tebal PCB, baut ("M3"/"M2.5"), [lubang], x_kanan (posisi tepi Y=0 di casing), jalur FPC?, [part], posisi MAX17048, (tambahan tebal)]
// part:   [x0, x1, y0, y1, z0, z1, jenis, nama]; jenis "win" = lewat jendela dinding atas, "in" = di dalam,
//         "sd" = slot microSD sisi bawah, kartu keluar di tepi X=0 (ke arah keyboard); "sdR" = kartu keluar di tepi Y=0 (ke kanan)
// Sumber ukuran: ref/boards/ (Zero 3 = CAD resmi; RPi 5 = drawing resmi ±0.5; Zero 3W & 4 Pro = skala gambar DXF ±1, tinggi = perkiraan) [UKUR]
BOARDS = [
  ["opiz3", "Orange Pi Zero 3", [50, 55], 1.3, "M3",
   [[2.47, 2.53], [47.53, 2.53], [2.47, 52.47], [47.53, 52.47]], 87.5, true,   // x 32.5..87.5: >88 RJ45 kena IC punggung LCD (aman lagi baru di 123.5..124)
   [[29.78, 50.89, 32.95, 49.40, -3.29, 13.81, "win", "RJ45"],
    [37.09, 50.95, 26.15, 31.85, 0, 13.83, "win", "USB-A"],
    [36.57, 50.87, 17.52, 22.04, 0, 9.88, "win", "USB-C"],
    [43.42, 50.92, 4.62, 13.52, -0.67, 3.10, "win", "micro-HDMI"],
    [6.49, 39.51, 0.37, 5.37, 0, 8.7, "in", "header 26 pin"],
    [4, 28, 8, 48, 0, 3.2, "in", "komponen lain"],
    [1.00, 12.26, 37.49, 49.02, -2.70, -1.30, "sd", "microSD"]], [64, 86]],
  // Orange Pi Zero 3W (A733, 65 x 32). Lokal X = 32 - Y_gambar, Y = X_gambar (port mini-HDMI + 2 USB-C di sisi panjang -> dinding atas)
  ["opiz3w", "Orange Pi Zero 3W", [32, 65], 1.2, "M2.5",
   [[27.5, 3.5], [27.5, 61.5], [4.5, 3.5], [4.5, 61.5]], 107.5, true,   // tengah (2026-12-26); header 40 pin perlu T +0.4
   [[24.5, 33.0, 7.1, 17.9, 0, 3.4, "win", "mini-HDMI"],
    [24.5, 33.0, 36.9, 45.9, 0, 3.4, "win", "USB-C data/DP"],
    [24.5, 33.0, 49.5, 58.5, 0, 3.4, "win", "USB-C daya"],
    [0.2, 8.0, 7.1, 57.8, 0, 8.6, "in", "header 40 pin (kalau dipasang)"],
    [3, 22, 5, 60, 0, 2.2, "in", "komponen lain"],
    [1.8, 3.9, 7.0, 11.2, -1.2 - 3.0, -1.2, "in", "header kipas (bawah)"],
    [12.2, 24.3, -0.5, 11.6, -1.2 - 1.4, -1.2, "sdR", "microSD"]], [64, 86], 0.4],
  // Raspberry Pi 5 (85 x 56), drawing resmi. Port USB/LAN di X=85 -> dinding atas; micro-HDMI/USB-C di Y=0 (kanan, di DALAM casing)
  ["rpi5", "Raspberry Pi 5", [85, 56], 1.5, "M2.5",
   [[3.5, 3.5], [61.5, 3.5], [3.5, 52.5], [61.5, 52.5]], 130.5, false,  // aman 129..132: USB tumpuk harus di celah x 74..111 komponen LCD
   [[67, 88, 2.2, 18.2, -0.5, 13.9, "win", "RJ45"],
    [70, 87.1, 21.85, 36.35, -0.5, 16.4, "win", "USB-A tumpuk 1"],
    [70, 87.1, 39.75, 54.25, -0.5, 16.4, "win", "USB-A tumpuk 2"],
    [6.8, 15.6, -1.3, 6.0, 0, 3.2, "in", "USB-C (tidak dipakai, daya lewat GPIO)"],
    [22.05, 29.55, -1.0, 6.5, 0, 3.4, "in", "micro-HDMI 0"],
    [35.45, 42.95, -1.0, 6.5, 0, 3.4, "in", "micro-HDMI 1"],
    [21.5, 30.1, -14, -1.0, -1, 8, "in", "adapter D2 + pita (di dalam)"],
    [30.5, 34.5, 0, 5, 0, 4.4, "in", "UART"],
    [46.5, 56.5, 1, 16, 0, 4.1, "in", "2x FPC kamera/DSI"],
    [7.0, 57.8, 50.0, 55.2, 0, 8.6, "in", "header 40 pin"],
    [59, 64, 7, 12, 0, 6, "in", "header PoE"],
    [-0.45, 4, 11, 21, 0, 4, "in", "tombol daya / LED"],
    [1, 4.6, 24.6, 35.3, 0, 2.5, "in", "FPC PCIe"],
    [8, 62, 8, 46, 0, 2.5, "in", "komponen lain"],
    [-1.8, 11.3, 23, 34, -1.5 - 1.4, -1.5, "sd", "microSD"]], [33, 86]],
  // Orange Pi 4 Pro (A733, 89.06 x 56). Port LAN/USB di sisi pendek -> dinding atas; USB-C, HDMI, audio di Y=0 (kanan, di dalam)
  ["opi4pro", "Orange Pi 4 Pro", [89.06, 56], 1.6, "M2.5",
   [[7.6, 3.3], [7.6, 52.5], [65.6, 3.3], [65.6, 52.5]], 131, false,    // aman 130..132
   [[70.4, 91.5, 2.1, 19.0, -0.5, 13.5, "win", "RJ45"],
    [73.6, 91.5, 22.6, 36.6, -0.5, 16.0, "win", "USB 3.0 + 2.0"],
    [74.0, 91.5, 38.9, 55.2, -0.5, 16.0, "win", "USB 2.0 x2"],
    [11.2, 20.3, -1.5, 6.0, 0, 3.3, "in", "USB-C daya"],
    [10.2, 21.3, -13, -1.5, -1, 7, "in", "steker USB-C siku (daya, di dalam)"],
    [27.1, 43.6, -2.7, 10.6, 0, 6.5, "in", "HDMI"],
    [26.6, 44.1, -16, -2.7, -1, 8, "in", "adapter A3 + pita (di dalam)"],
    [53.5, 60.9, -2.7, 11.6, 0, 6, "in", "jack audio"],
    [44.4, 50.3, 0, 19, 0, 2.5, "in", "FPC CAM1"],
    [1.3, 4.9, 16.9, 35.9, 0, 2.5, "in", "FPC LCD"],
    [11.2, 61.9, 49.7, 55.6, 0, 8.6, "in", "header 40 pin"],
    [-2.5, 0.5, 6.3, 11.6, 0, 3.5, "in", "tombol daya"],
    [63.1, 68.3, 7.4, 11.6, 0, 6, "in", "header PoE"],
    [5, 68, 12, 48, 0, 3, "in", "komponen lain"],
    [80.7, 90.1, 19.9, 29.3, -1.6 - 3.0, -1.6, "in", "baterai RTC (bawah)"],
    [-1, 11.9, 36.9, 48.0, -1.6 - 1.4, -1.6, "sd", "microSD"]], [33, 86]],
];
bd = BOARDS[search([board], BOARDS)[0]];
bd_label = bd[1];  z3 = bd[2];  z3_pcb = bd[3];  bd_m3 = bd[4] == "M3";  bd_holes = bd[5];  bd_parts = bd[8];
z3_tall = max([for (q = bd_parts) q[5]]);
z3_zpcb = floor_t + 0.9;                                       // bawah PCB (duduk di bantalan 0.9 di atas pelat)
stack_gap = 0.52;                                              // komponen tertinggi -> punggung PCB LCD
T_min = floor_t + 10 + 0.4 + 10.5;                            // baterai 10 di bawah keyboard 9 + 1.5
T_extra = len(bd) > 10 ? bd[10] : 0;                          // tambahan tebal per board (opsional)
W = 150;  T = max(T_min, z3_zpcb + z3_pcb + z3_tall + stack_gap + 9.35) + T_extra;  wall = 2;  top_t = 1.5;  corner_r = 5;   // 9.35 = LCD 7.85 + pelat muka 1.5
ceil_z = T - top_t;                          // 24.5 = bawah pelat muka

// ---------- keyboard Mini M7 (sama dengan xiaomi11lite_deck_v2.1.scad) ----------
kb = [132, 67, 9];  kb_clr = 0.3;  kb_extra = 1.5;
port_from_top = 33;  port_len = 12;          // port/saklar keyboard di sisi KANAN, 3.3 cm dari tepi atas
kp      = [kb[0] + 2*kb_clr, kb[1] + 2*kb_clr];   // kantong 132.6 x 67.6, radius 3
kp_pos  = [(W - kp[0])/2, 5];
kb_floor = T - kb_extra - kb[2];             // 15.5 = bawah keyboard
kb_ledge = 1.2;  tray_z = kb_floor - kb_ledge;
kb_y0    = kp_pos[1] + kb_clr;
notch_y  = kb_y0 + kb[1] - port_from_top - port_len/2 - 8;    // celah 16 mm
kb_ch    = 0.4;                              // bibir kantong dilebarkan (elephant foot)

// ---------- LCD Waveshare 5" HDMI (B) – dari STEP (model: z+ = muka, x+ = sisi port) ----------
lcd_ear   = [121.2, 89.4];       // PCB + kuping (kuping = strip kiri/kanan setinggi penuh)
lcd_panel = [120.8, 76];         // panel LCD
lcd_aa    = [108, 64.8];  lcd_aa_dy = 2.2;   // area aktif, geser ke atas 2.2 dari tengah
lcd_hole  = [115, 84];           // jarak lubang kuping
lcd_face_m = 5.4;                // muka touch panel di model
lcd_c     = [W/2, kp_pos[1] + kp[1] + 3 + lcd_ear[1]/2];   // [75, 120.3] – di tengah
lcd_dz    = ceil_z - lcd_face_m;             // model z -> casing z
lcd_pcb_top = lcd_dz - 0.85;                 // 21.15 (STEP: muka -> punggung PCB 7.85, PCB 1.6; user ikut STEP 2026-12-25)
lcd_back    = lcd_dz - 2.45;                 // 19.55 = punggung PCB LCD (RJ45 OPi sisa ±0.5)
top_gap = 1.2;                               // tepi atas LCD -> dinding atas (port OPi menonjol 0.75)
H = lcd_c[1] + lcd_ear[1]/2 + top_gap + wall;    // 168.2

// ---------- penempatan board (lihat BOARDS di atas) ----------
z3_floor = 0.5;                                                // lantai rongga di bawah board
z3_o    = [is_undef(bd_x_override) ? bd[6] : bd_x_override, lcd_c[1] + lcd_ear[1]/2 - 0.2 - z3[0]];      // tepi port 0.2 di dalam tepi atas LCD
function z3c(p) = [z3_o[0] - p[1], z3_o[1] + p[0]];
function pbox(q) = [z3_o[0] - q[3], z3_o[0] - q[2], z3_o[1] + q[0], z3_o[1] + q[1]];   // part -> [x0, x1, y0, y1] casing
z3_holes = [for (h = bd_holes) z3c(h)];
bd_win  = [for (q = bd_parts) if (q[6] == "win") pbox(q)];
bd_sd   = [for (q = bd_parts) if (q[6] == "sd" || q[6] == "sdR") pbox(q)];
bd_sdR  = len([for (q = bd_parts) if (q[6] == "sdR") 1]) > 0;
bd_legs = [for (q = bd_parts) if (q[4] < -z3_pcb - 0.1) pbox(q)];   // kaki THT yang tembus ke bawah PCB
bd_hole_d = bd_m3 ? 3.3 : 2.8;  bd_head_d = bd_m3 ? 6.2 : 5.2;    // M3x8 / M2.5x8 dari bawah + mur di atas PCB
// jendela port di dinding atas: kiri port paling kiri - 1.2 sampai kanan port paling kanan + 13 (jalur pita FPC lebar 9) / + 1.2,
// z dari 1 mm di bawah muka PCB sampai tepat di bawah PCB LCD
port_win = [min([for (b = bd_win) b[0]]) - 1.2, max([for (b = bd_win) b[1]]) + (bd[7] ? 13 : 1.2), z3_zpcb + z3_pcb - 1,
            min(lcd_back - 0.1, z3_zpcb + z3_pcb + max([for (q = bd_parts) if (q[6] == "win") q[5]]) + 1.5)];
// slot microSD sisi bawah: kartu masuk ke +y dari tepi PCB y = z3_o.y; jendela tembus di tutup bawah (kartu 11 x 15 rebah)
sd_sock = len(bd_sd) ? [bd_sd[0][0], bd_sd[0][2], bd_sd[0][1], bd_sd[0][3]] : undef;      // x0, y0, x1, y1
sd_win  = !len(bd_sd) ? undef : bd_sdR ? [sd_sock[2] - 0.5, sd_sock[1] - 0.45, sd_sock[2] + 15.5, sd_sock[3] + 0.05]   // kartu keluar ke kanan
                                : [sd_sock[0] - 0.05, sd_sock[1] - 15.5, sd_sock[2] + 0.45, sd_sock[1] + 0.5];

// ---------- baterai + charger (sama dengan versi P) ----------
pouch = [55, 35, 10];
bat_y   = kb_y0 + (kb[1] - pouch[1])/2;
bat_x0  = (W - 2*pouch[0] - 3)/2;
bat_pos = [[bat_x0, bat_y], [bat_x0 + pouch[0] + 3, bat_y]];
rib_y   = [bat_y - 2.5, bat_y + pouch[1] + 0.5];
ipm     = [25, 20, 1.6];  usbc = [9.0, 3.3];  usbc_out = 1.0;  plug = [12.5, 6.5];
ip_pos  = [wall + 0.3 + usbc_out, 80];      // di bawah LCD kiri, USB-C keluar dinding KIRI
usbc_z  = floor_t + ipm[2] + usbc[1]/2;
clamp_x = ip_pos[0] + 3.5;                   // plat penekan melintang di atas badan USB-C
clamp_post_y = [ip_pos[1] - 5, ip_pos[1] + ipm[1] + 5];
clamp_z = floor_t + ipm[2] + usbc[1];        // 6.9 = atas badan USB-C

// ---------- saklar 13 x 8 (dinding kiri) ----------
sw = [13, 8];  sw_yc = 115.5;  sw_zc = floor_t + 8;
sw_clr = 0.6;   // lubang 13.6 x 8.6 (0.2 tidak masuk di cetakan user 2026-12-25; lubang FDM menyusut)

// ---------- fuel gauge MAX17048 (cek baterai, I2C ke header OPi pin 1/3/5/6) [UKUR] ----------
// default = ukuran modul Adafruit 25.4 x 17.8; GANTI sesuai modul yang dibeli. Ditempel double tape di dalam pagar.
fg      = [25.4, 17.8, 1.6];   fg_clr = 0.3;   fg_tall = 6;     // tinggi komponen di atas PCB (konektor JST) [UKUR]
fg_pos  = bd[9];                             // pojok kiri depan PCB: di bawah LCD, kiri depan OPi, kanan jendela microSD
fg_fence = 2;                                // tinggi pagar di atas pelat
fg_tab  = [6, 1.0, 0.7];                    // lidah kunci: lebar, tinggi kait miring, jorok kait ke dalam

// sekrup 3 x 5: lubang pilot (tap langsung di plastik), lubang tembus, diameter kepala
scr_pilot = 2.7;  scr_clear = 3.4;  scr_head = 6.2;  post_d = 6.5;

// ---------- sekrup ----------
boss_pos  = [[5.5, 5.5], [W - 5.5, 5.5], [5.5, 66], [W - 5.5, 66], [8, H - 6], [W - 8, H - 6]];
boss_tall = [false, false, false, false, true, true];   // 2 di atas: di celah samping LCD, sampai ke pelat muka
boss_h    = tray_z - 3.5 - 0.3;

// =====================================================================
module rbox(s, r) { r2 = min(r, s[0]/2 - 0.01, s[1]/2 - 0.01);
    hull() for (x=[r2, s[0]-r2], y=[r2, s[1]-r2]) translate([x, y, 0]) cylinder(r=r2, h=s[2]); }
module rxz(L, Hz, r, t) {        // pelat bulat di bidang x-z, tebal t ke +y
    hull() for (x=[r, L-r], z=[r, Hz-r]) translate([x, 0, z]) rotate([-90,0,0]) cylinder(r=r, h=t); }
module ryz(L, Hz, r, t=0.01) {   // pelat bulat di bidang y-z, tebal t ke +x
    hull() for (y=[r, L-r], z=[r, Hz-r]) translate([0, y, z]) rotate([0,90,0]) cylinder(r=r, h=t); }

// =====================================================================
module body() {
    difference() {
        union() {
            difference() {
                union() {
                    difference() {
                        rbox([W, H, T], corner_r);
                        translate([wall, wall, -1]) rbox([W - 2*wall, H - 2*wall, ceil_z + 1], 2);
                    }
                    // dinding kantong keyboard
                    translate([kp_pos[0] - 2, kp_pos[1] - 2, tray_z]) rbox([kp[0] + 4, kp[1] + 4, T - tray_z], 5);
                    // lantai kecil di bawah celah port keyboard (supaya bagian dalam tidak kelihatan)
                    translate([kp_pos[0] + kp[0], notch_y - 2, kb_floor - 1]) cube([W - wall - kp_pos[0] - kp[0] + 0.01, 20, 2]);
                }
                // kantong keyboard (base_v2.1: kotak r3, clr 0.3) + bibir dalam 1.2 mm
                translate([kp_pos[0], kp_pos[1], kb_floor]) rbox([kp[0], kp[1], T], 3);
                translate([kp_pos[0] + kb_ledge, kp_pos[1] + kb_ledge, tray_z - 1]) rbox([kp[0] - 2*kb_ledge, kp[1] - 2*kb_ledge, kb_ledge + 1.01], 2);
                translate([kp_pos[0] - kb_ch, kp_pos[1] - kb_ch, T - kb_ch]) rbox([kp[0] + 2*kb_ch, kp[1] + 2*kb_ch, 1], 3 + kb_ch);
                translate([W/2, kp_pos[1] + 1, kb_floor + 2]) scale([2, 1, 1]) cylinder(r=7, h=T);      // coakan jari
                translate([kp_pos[0] + kp[0] - 1, notch_y, kb_floor + 1]) cube([W, 16, T]);              // saklar/USB-C keyboard (kanan)
                // jendela LCD (area aktif + 0.3) dengan chamfer 45° di muka
                hull() {
                    translate([lcd_c[0] - lcd_aa[0]/2 - 0.3, lcd_c[1] + lcd_aa_dy - lcd_aa[1]/2 - 0.3, ceil_z - 1]) rbox([lcd_aa[0] + 0.6, lcd_aa[1] + 0.6, 1.01], 1);
                    translate([lcd_c[0] - lcd_aa[0]/2 - 1.0, lcd_c[1] + lcd_aa_dy - lcd_aa[1]/2 - 1.0, T - 0.3]) rbox([lcd_aa[0] + 2, lcd_aa[1] + 2, 1], 1.7);
                }
                // dinding atas: satu jendela kotak untuk semua port Orange Pi + jalan masuk pita FPC (kanan)
                translate([port_win[0], H - wall - 1, port_win[2]]) rxz(port_win[1] - port_win[0], port_win[3] - port_win[2], 1, wall + 2);
                // USB-C charger (kiri)
                translate([-1, ip_pos[1] + ipm[1]/2, usbc_z]) rotate([0, 90, 0])
                    hull() for (d=[-1, 1]) translate([0, d*(plug[0]/2 - plug[1]/2), 0]) cylinder(d=plug[1], h=wall + 2);
                // saklar 13 x 8 (kiri)
                translate([-1, sw_yc - sw[0]/2 - sw_clr/2, sw_zc - sw[1]/2 - sw_clr/2]) cube([wall + 2, sw[0] + sw_clr, sw[1] + sw_clr]);
            }
            // tiang LCD (dari pelat muka ke kuping LCD), sekrup 3x5 dari belakang lewat lubang kuping
            for (sx=[-1, 1], sy=[-1, 1]) translate([lcd_c[0] + sx*lcd_hole[0]/2, lcd_c[1] + sy*lcd_hole[1]/2, lcd_pcb_top + 0.1])
                cylinder(d=post_d, h=ceil_z - lcd_pcb_top - 0.1 + 0.01);
            // boss sekrup tutup bawah
            for (i=[0:len(boss_pos)-1]) translate([boss_pos[i][0], boss_pos[i][1], floor_t]) {
                if (boss_tall[i]) cylinder(d=7, h=ceil_z - floor_t + 0.01);
                else hull() {     // menempel ke dinding samping, bagian bawah 45° (cetak muka di bed tanpa support)
                    cylinder(d=7, h=boss_h - floor_t); translate([0, 0, boss_h - floor_t]) cylinder(d1=7, d2=0.5, h=3.5);
                    translate([boss_pos[i][0] < W/2 ? wall - boss_pos[i][0] - 0.5 : W - wall - boss_pos[i][0], -3.5, 0])
                        cube([0.5, 7, boss_h - floor_t + 7]);
                }
            }
        }
        for (sx=[-1, 1], sy=[-1, 1]) translate([lcd_c[0] + sx*lcd_hole[0]/2, lcd_c[1] + sy*lcd_hole[1]/2, lcd_pcb_top - 1]) cylinder(d=scr_pilot, h=6);
        for (b = boss_pos) translate([b[0], b[1], floor_t - 1]) cylinder(d=scr_pilot, h=7);
    }
}

// =====================================================================
module bottom() {
    rim_h = 2.5;
    difference() {
        union() {
            translate([wall + 0.3, wall + 0.3, 0]) rbox([W - 2*wall - 0.6, H - 2*wall - 0.6, floor_t], 2);
            translate([0, 0, floor_t - 0.01]) difference() {
                translate([wall + 0.3, wall + 0.3, 0]) rbox([W - 2*wall - 0.6, H - 2*wall - 0.6, rim_h], 2);
                translate([wall + 1.8, wall + 1.8, -1]) rbox([W - 2*wall - 3.6, H - 2*wall - 3.6, rim_h + 2], 1);
            }
            // bantalan Orange Pi (PCB duduk 0.9 di atas pelat)
            intersection() { for (p = z3_holes) translate([p[0], p[1], floor_t - 0.01]) cylinder(d=9, h=z3_zpcb - floor_t + 0.01);
                             translate([wall + 0.3, wall + 0.3, 0]) rbox([W - 2*wall - 0.6, H - 2*wall - 0.6, 10], 2); }
            // pagar modul MAX17048 (tebal 1.2) dengan celah kabel 8 mm di kedua sisi pendek
            translate([fg_pos[0] - fg_clr, fg_pos[1] - fg_clr, floor_t - 0.01]) difference() {
                translate([-1.2, -1.2, 0]) rbox([fg[0] + 2*fg_clr + 2.4, fg[1] + 2*fg_clr + 2.4, fg_fence + 0.01], 1.5);
                translate([0, 0, -1]) cube([fg[0] + 2*fg_clr, fg[1] + 2*fg_clr, fg_fence + 2]);
                for (x = [-2, fg[0] + 2*fg_clr - 1]) translate([x, (fg[1] + 2*fg_clr)/2 - 4, -1]) cube([3, 8, fg_fence + 2]);
                // celah di kiri-kanan lidah kunci supaya lidah bisa melentur
                for (y = [-2, fg[1] + 2*fg_clr - 1]) translate([(fg[0] + 2*fg_clr)/2 - fg_tab[0]/2 - 0.7, y, -1]) cube([fg_tab[0] + 1.4, 3, fg_fence + 2]);
            }
            // 2 lidah kunci (snap) di tengah sisi panjang: kait 0.7 di atas PCB, atas miring supaya modul tinggal ditekan masuk
            translate([fg_pos[0] - fg_clr, fg_pos[1] - fg_clr, floor_t - 0.01]) for (back = [0, 1]) {
                Ly = fg[1] + 2*fg_clr;  x0 = (fg[0] + 2*fg_clr - fg_tab[0])/2;  zl = fg[2] + 0.15 + 0.01;  th = zl + fg_tab[1];
                translate([0, back ? Ly : 0, 0]) mirror([0, back ? 1 : 0, 0]) {
                    translate([x0, -1.0, 0]) cube([fg_tab[0], 1.0, th]);                                       // lidah tebal 1.0
                    hull() { translate([x0, -1.0, zl]) cube([fg_tab[0], 1.0 + fg_tab[2], 0.01]);              // kait
                             translate([x0, -1.0, th - 0.01]) cube([fg_tab[0], 1.0, 0.01]); }
                }
            }
            // 2 rusuk penopang keyboard; baterai di antaranya
            for (y = rib_y) translate([kp_pos[0] + 4, y, floor_t - 0.01]) cube([kp[0] - 8, 2, kb_floor - floor_t - 0.2]);
            // pembatas ujung baterai
            for (x = [bat_pos[0][0] - 2.5, bat_pos[1][0] + pouch[0] + 0.5]) translate([x, bat_y, floor_t - 0.01]) cube([2, pouch[1], 4]);
            // dudukan modul charger: pagar U (terbuka ke dinding kiri) + penahan depan + tiang plat penekan
            translate([ip_pos[0], ip_pos[1], floor_t - 0.01]) difference() {
                translate([2.3, -1.6, 0]) cube([ipm[0] - 2.3 + 1.6 + 0.3, ipm[1] + 3.2, 3.5]);
                translate([-1, -0.2, -1]) cube([ipm[0] + 0.3 + 1, ipm[1] + 0.4, 6]);
                translate([6, -3, 1.5]) cube([ipm[0] - 10, ipm[1] + 6, 5]);           // celah kabel
            }
            for (y = [ip_pos[1], ip_pos[1] + ipm[1] - 4]) translate([wall + 0.4, y, floor_t - 0.01]) cube([ip_pos[0] - wall - 0.5, 4, 2.5]);
            for (y = clamp_post_y) translate([clamp_x, y, floor_t - 0.01]) cylinder(d=post_d, h=clamp_z - floor_t + 0.01);
        }
        for (b = boss_pos) translate([b[0], b[1], -1]) { cylinder(d=scr_clear, h=10); cylinder(d=scr_head, h=1 + 1.2);
            translate([0, 0, floor_t + 1]) hull() { cylinder(d=7.8, h=10); translate([b[0] < W/2 ? -b[0] : W - b[0] - 1, -3.9, 0]) cube([1, 7.8, 10]); } }
        // rongga (tidak tembus) di bawah Orange Pi untuk kaki solder: lantai 0.5 mm, sampai tepi atas pelat
        difference() {
            translate([z3_o[0] - z3[1] + 0.8, z3_o[1] - 1.2, z3_floor]) cube([z3[1] - 1.6, H, 10]);
            for (p = z3_holes) translate([p[0], p[1], -2]) cylinder(d=9, h=z3_zpcb + 3);   // bantalan penuh Ø9 di dalam rongga (dinding ceruk kepala 1.4)
        }
        // bingkai dibuka di depan steker/adapter yang menonjol ke kanan dari tepi board (mis. A3 di HDMI 4 Pro)
        for (q = bd_parts) if (q[2] < -3) let(b = pbox(q)) translate([z3_o[0], b[2] - 0.5, floor_t]) cube([b[1] - z3_o[0] + 0.5, b[3] - b[2] + 1, 10]);
        for (b = bd_legs) translate([b[0] - 0.3, b[2] - 0.3, z3_floor]) cube([b[1] - b[0] + 0.6, H, 10]);   // kaki THT (RJ45 dll), memotong bantalan
        translate([z3_o[0] - z3[1] - 1, H - wall - 3, floor_t]) cube([z3[1] + 2, 5, 5]);     // bingkai dibuka di depan port
        // microSD: ruang slot (memotong bantalan) + jendela tembus di depan mulut slot
        if (len(bd_sd)) {
            translate([sd_sock[0] - 0.1, sd_sock[1] - 0.5, z3_floor]) cube([sd_sock[2] - sd_sock[0] + 0.5, sd_sock[3] - sd_sock[1] + 1, 10]);
            translate([sd_win[0], sd_win[1], -1]) rbox([sd_win[2] - sd_win[0], sd_win[3] - sd_win[1], 10], 1);
        }
        for (p = z3_holes) translate([p[0], p[1], -1]) { cylinder(d=bd_hole_d, h=10); cylinder(d=bd_head_d, h=1 + 2.0); }   // baut x8 dari bawah (kepala masuk 2 mm), mur di atas PCB
        // label board, diukir 0.6 di muka luar (dicerminkan supaya terbaca dari bawah)
        translate([W/2, kb_y0 + kb[1]/2, -1]) linear_extrude(1 + 0.6) mirror([1, 0, 0])
            text(str("PinguTerm v2 - ", bd_label), size=6, halign="center", valign="center", font="Liberation Sans:style=Bold");
        for (y = clamp_post_y) translate([clamp_x, y, floor_t]) cylinder(d=scr_pilot, h=10);
        // bingkai dibuka di depan charger
        translate([0, ip_pos[1] - 1, floor_t]) cube([wall + 3, ipm[1] + 2, 10]);
    }
}

// plat penekan charger (cetak datar), 2 sekrup 3 x 5
module clamp() {
    L = clamp_post_y[1] - clamp_post_y[0];
    difference() {
        hull() for (y=[0, L]) translate([0, y, 0]) cylinder(d=post_d, h=2);
        for (y=[0, L]) translate([0, y, -1]) cylinder(d=scr_clear, h=4);
    }
}

// =====================================================================
module lcd_ghost() { color("RoyalBlue", 0.8) translate([lcd_c[0], lcd_c[1], lcd_dz]) import("ref/waveshare_5in_hdmi_b.stl"); }
module z3_ghost() {
    translate([z3_o[0], z3_o[1], z3_zpcb]) rotate([0, 0, 90]) {
        color("DarkGreen") difference() { cube([z3[0], z3[1], z3_pcb]); for (h = bd_holes) translate([h[0], h[1], -1]) cylinder(d=bd_hole_d - 0.3, h=5); }
        for (q = bd_parts) color(q[6] == "win" ? "Silver" : q[6] == "sd" ? "Gold" : "DimGray")
            translate([q[0], q[2], z3_pcb + q[4]]) cube([q[1] - q[0], q[3] - q[2], q[5] - q[4]]);
    }
}
module ghosts(show_kb=true) {
    if (show_kb) color("WhiteSmoke", 0.6) translate([kp_pos[0] + kb_clr, kb_y0, kb_floor]) cube(kb);
    lcd_ghost();
    z3_ghost();
    for (b = bat_pos) color("Silver") translate([b[0], b[1], floor_t]) rbox(pouch, 2);
    color("Purple") translate([ip_pos[0], ip_pos[1], floor_t]) cube(ipm);
    color("Teal") translate([fg_pos[0], fg_pos[1], floor_t]) { cube(fg); translate([2, 2, fg[2]]) cube([fg[0] - 4, fg[1] - 4, fg_tall]); }   // MAX17048
    color("Gray") translate([ip_pos[0] - usbc_out, ip_pos[1] + ipm[1]/2 - usbc[0]/2, floor_t + ipm[2]]) cube([7.5, usbc[0], usbc[1]]);
    color("Black") translate([2, sw_yc - sw[0]/2, sw_zc - sw[1]/2]) cube([12, sw[0], sw[1]]);       // saklar [UKUR] dalamnya
}

echo(str("PinguTerm v2: ", W, " x ", H, " x ", T, " mm"));
if (part == "assembly") { color("DarkSlateGray") body(); color("DimGray") bottom();
                          color("Orange") translate([clamp_x, clamp_post_y[0], clamp_z]) clamp(); ghosts(); }
if (part == "inside")   { color("DimGray") bottom(); color("Orange") translate([clamp_x, clamp_post_y[0], clamp_z]) clamp(); ghosts(false); }
if (part == "body")     translate([0, H, T]) rotate([180, 0, 0]) body();          // muka di bed
if (part == "bottom")   bottom();
if (part == "clamp")    clamp();
