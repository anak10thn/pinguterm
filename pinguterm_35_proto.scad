// =====================================================================
//  PinguTerm 3.5" – PROTOTIPE v0 (2 versi). LCD TFT shield UNO 3.5" + Orange Pi Zero 3 BERSEBELAHAN
//  version = "A" : lipat (clamshell). Tutup = LCD (kiri) + Zero 3 (kanan). Base = keyboard + 2x18650.
//  version = "B" : slab ala PocketTerm. Atas = LCD + Zero 3, bawah = keyboard, baterai di bawah keyboard.
//  Keyboard = TR-MWK / Rii mini X1 (outline sama dengan deck HP). KONSEP – belum siap cetak. [UKUR] = belum diukur.
// =====================================================================
version   = "P";        // "A" lipat | "B" slab | "T" slab tipis 18650 | "P" slab tipis LiPo pipih (aktif, 2026-12-11)
part      = "assembly";   // "assembly" | "closed" (A) | "inside"
lid_angle = 115;
$fn = 40;
include <../x1_kb_outline.scad>

// ---------- LCD shield UNO 3.5" (MAR3501/3502-like, research/02 §7.1) ----------
lcd_pcb = [86, 57];  lcd_glass_t = 3.7;  lcd_pcb_t = 1.6;     // PCB diukur user 2026-12-11: 8.6 x 5.7 cm
lcd_aa  = [75, 53];  lcd_aa_off = [2, 2];     // jendela: tepi 2 mm di 3 sisi, sisi dalam (kanan, dilihat dari depan) 9 mm – ukuran user
lcd_back = 12;           // [UKUR] ruang di belakang PCB: pin header male + kabel (solder/dupont siku)
lcd_stack = lcd_glass_t + lcd_pcb_t + lcd_back;

// ---------- Orange Pi Zero 3 ----------
z3_l = 55; z3_w = 50; z3_pcb = 1.3; z3_top = 13.8; z3_stand = 3;
z3_hole = [45.06, 49.94];
z3_stack = z3_stand + z3_pcb + z3_top + 1;

// ---------- Keyboard + baterai ----------
kb_l = 155; kb_w = 59; kb_t = 10; kb_extra = 3;
bat = [77, 41, 21];       // [UKUR] holder 2x18650
ipm = [25, 18, 5];        // [UKUR] IP5306/IP5310

// ---------- Casing ----------
wall = 2; clr = 0.3; floor_t = 1.2; corner_r = 5; lip_t = 1.5; back_t = 1.5; gap_lz = 6;
hinge_r = 3.5; hinge_gap = 0.6; pin_d = 2.1; stop_angle = 130;

W  = kb_l + 10;                     // 165
cx = W/2;
kb_x = cx - kb_l/2;

module rbox(s, r) { r2 = min(r, s[0]/2-0.01, s[1]/2-0.01);
    hull() for (x=[r2, s[0]-r2], y=[r2, s[1]-r2]) translate([x,y,0]) cylinder(r=r2, h=s[2]); }
module kb_shape(h) { linear_extrude(h) scale([kb_l/156.6, kb_w/62.1]) polygon(x1_kb_pts); }
module standoffs(h) { for (dx=[0, z3_hole[1]], dy=[0, z3_hole[0]])
    translate([(z3_l - z3_hole[1])/2 + dx, (z3_w - z3_hole[0])/2 + dy, 0])
        difference() { cylinder(d=6, h=h); translate([0,0,-1]) cylinder(d=2.2, h=h+2); } }

// ---------- ghost ----------
module zero3_ghost() {   // z=0 bawah PCB, port di +x
    color("DarkGreen") cube([z3_l, z3_w, z3_pcb]);
    color("Silver") { translate([z3_l-21, 2, z3_pcb]) cube([21, 16, z3_top]);
                      translate([z3_l-17, 22, z3_pcb]) cube([17, 14, 7]);
                      translate([z3_l-7, 39, z3_pcb]) cube([7.5, 9, 3.2]); }
    color("Black") translate([15, 15, z3_pcb]) cube([14, 14, 1.2]);
}
module lcd_ghost() {     // z=0 = muka kaca, tumpukan ke +z
    color("RoyalBlue") translate([lcd_aa_off[0], lcd_aa_off[1], -0.05]) cube([lcd_aa[0], lcd_aa[1], 0.1]);
    color("Black") cube([lcd_pcb[0], lcd_pcb[1], lcd_glass_t]);
    color("Red", 0.9) translate([0, 0, lcd_glass_t]) cube([lcd_pcb[0], lcd_pcb[1], lcd_pcb_t]);
    color("Gold") for (y=[3.6, lcd_pcb[1]-3.6-2.5]) translate([10, y, lcd_glass_t + lcd_pcb_t]) cube([60, 2.5, 9]);
}
module batt_ghost() {
    color("Black") difference() { cube(bat); translate([3, 2, 2]) cube([bat[0]-6, bat[1]-4, bat[2]]); }
    for (j=[0:1]) color("RoyalBlue") translate([4, 2 + 9.3 + j*(bat[1]-4)/2, 2 + 9.3]) rotate([0,90,0]) cylinder(d=18.6, h=65.2);
}

// =====================================================================
//  VERSI A – LIPAT
// =====================================================================
A_kb_y = 4;
A_bay_y0 = A_kb_y + kb_w + wall;
A_D = A_bay_y0 + bat[1] + 6 + wall;                       // ~112
A_base_h = max(floor_t + bat[2] + 0.6, floor_t + kb_t + kb_extra);
A_lid_h  = lip_t + max(lcd_stack, z3_stack - 0) + back_t;
A_hinge_y = A_D + hinge_r + hinge_gap; A_hinge_zb = A_base_h + hinge_r;
A_lcd_pos = [wall + 6, (A_D - lcd_pcb[1])/2];             // di tutup (lokal)
A_z3_pos  = [W - wall - 1 - z3_l, (A_D - z3_w)/2];
A_bat_pos = [W - wall - 3 - bat[0], A_bay_y0 + 3];
A_ip_pos  = [A_bat_pos[0] - 6 - ipm[0], A_bay_y0 + 6];
A_cable_x = [cx - 4, cx + 4];
g = hinge_r + hinge_gap; A_zc = A_lid_h - hinge_r;
A_stop_y = -g*cos(stop_angle) + A_zc*sin(stop_angle);
A_stop_z =  g*sin(stop_angle) + A_zc*cos(stop_angle);

module A_knuckle(x0, x1, az, z0, zp, zb) {
    hull() { translate([x0, A_hinge_y, az]) rotate([0,90,0]) cylinder(r=hinge_r, h=x1-x0);
             translate([x0, A_D + hinge_gap, z0]) cube([x1-x0, 0.01, zp-z0]); }
    translate([x0, A_D-1, z0]) cube([x1-x0, 1+hinge_gap+0.01, zb-z0]);
}
module A_pin(az) { translate([-1, A_hinge_y, az]) rotate([0,90,0]) cylinder(d=pin_d, h=W+2); }

module A_base() {
    difference() {
        union() {
            rbox([W, A_D, A_base_h], corner_r);
            A_knuckle(cx - 30, cx + 30, A_hinge_zb, 0, A_hinge_zb, A_base_h);
            translate([cx - 30, A_hinge_y, 0]) cube([60, A_stop_y + 1.5, A_hinge_zb + A_stop_z]);
        }
        translate([kb_x, A_kb_y, A_base_h - kb_t - kb_extra]) kb_shape(A_base_h);
        translate([cx, A_kb_y + 3, A_base_h - kb_t - kb_extra + 2]) scale([2,1,1]) cylinder(r=6, h=A_base_h);
        translate([kb_x + kb_l - 1, A_kb_y + kb_w - 50, A_base_h - kb_t - kb_extra + 2]) cube([W, 44, A_base_h]);
        translate([wall, A_bay_y0, floor_t]) rbox([W - 2*wall, A_D - A_bay_y0 - wall, A_base_h], 2);
        translate([wall - 1, A_bay_y0 - 1, A_base_h - 1.5]) rbox([W - 2*wall + 2, A_D - A_bay_y0 - wall + 2, 2], 3);
        translate([W - wall - 1, A_bay_y0 + 4, floor_t + 2]) cube([wall + 2, 12, 7]);        // USB-C charger
        translate([-1, A_bay_y0 + 10, floor_t + 6]) cube([wall + 2, 9, 6]);               // saklar
        translate([A_cable_x[0], A_D - wall - 1, floor_t + 6]) cube([8, wall + 6, A_base_h]); // kabel 5V ke tutup
        A_pin(A_hinge_zb);
    }
}
module A_lid() {   // lokal: z=0 = sisi layar
    lid_k = [[corner_r, cx - 30.5 - 0], [cx + 30.5, W - corner_r]];
    difference() {
        union() {
            rbox([W, A_D, A_lid_h], corner_r);
            for (k = lid_k) A_knuckle(k[0], k[1], hinge_r, 0, A_lid_h, A_lid_h);
        }
        // kantong LCD + jendela
        translate([A_lcd_pos[0] - clr, A_lcd_pos[1] - clr, lip_t]) cube([lcd_pcb[0] + 2*clr, lcd_pcb[1] + 2*clr, A_lid_h]);
        translate([A_lcd_pos[0] + lcd_aa_off[0], A_lcd_pos[1] + lcd_aa_off[1], -1]) rbox([lcd_aa[0], lcd_aa[1], lip_t + 2], 1);
        // rongga dalam (kabel LCD <-> Zero 3, Zero 3)
        translate([wall, wall, lip_t + lcd_glass_t]) rbox([W - 2*wall, A_D - 2*wall, A_lid_h], 2);
        // port Zero 3 dinding kanan
        translate([W - wall - 1, A_z3_pos[1] + 2, A_lid_h - back_t - z3_stand - z3_pcb - z3_top - 0.5]) cube([wall + 2, z3_w - 4, z3_top + z3_pcb + 1]);
        // ventilasi di atas Zero 3
        for (i=[0:5]) translate([A_z3_pos[0] + 4 + i*8, A_z3_pos[1] + 6, A_lid_h - back_t - 1]) rbox([4, z3_w - 12, back_t + 2], 2);
        A_pin(hinge_r);
    }
    translate([A_z3_pos[0], A_z3_pos[1], A_lid_h - back_t - z3_stand]) standoffs(z3_stand + 0.01);
}
module A_lid_ghosts() {
    translate([A_lcd_pos[0], A_lcd_pos[1], lip_t]) lcd_ghost();
    translate([A_z3_pos[0], A_z3_pos[1] + z3_w, A_lid_h - back_t - z3_stand]) rotate([180,0,0]) zero3_ghost();
}
module A_base_ghosts() {
    color("WhiteSmoke") translate([kb_x, A_kb_y, A_base_h - kb_t - kb_extra]) kb_shape(kb_t);
    translate([A_bat_pos[0], A_bat_pos[1], floor_t]) batt_ghost();
    color("Purple") translate([A_ip_pos[0], A_ip_pos[1], floor_t]) cube(ipm);
}
module A_assembly(angle) {
    color("DarkSlateGray") A_base(); A_base_ghosts();
    translate([0, A_hinge_y, A_hinge_zb]) rotate([-angle,0,0]) translate([0, -A_hinge_y, -A_hinge_zb])
        translate([0, 0, A_base_h]) { color("DimGray") A_lid(); A_lid_ghosts(); }
}

// =====================================================================
//  VERSI B – SLAB (satu badan, z = 0 bawah, muka di atas)
// =====================================================================
B_kb_y  = 5;
B_top_y = B_kb_y + kb_w + 4;                          // baris LCD + Zero 3
B_H     = B_top_y + lcd_pcb[1] + 2*clr + 5;           // ~129
B_T     = floor_t + bat[2] + 1.7 + kb_t + 1;          // baterai di bawah keyboard (+0.5 kelonggaran)
boss_h  = 12;                                         // tinggi dudukan sekrup pelat bawah
boss_pos = [[wall + 3.5, wall + 3.5], [W - wall - 3.5, wall + 3.5], [wall + 3.5, B_H - wall - 3.5], [W - wall - 3.5, B_H - wall - 3.5]];
lcd_post_xy = [[4, 4], [lcd_pcb[0] - 4, 4], [4, lcd_pcb[1] - 4], [lcd_pcb[0] - 4, lcd_pcb[1] - 4]];   // pojok PCB LCD (bebas pin)
B_lcd_pos = [wall + 6, B_top_y];
B_z3_pos  = [W - wall - 1 - z3_l, B_top_y + (lcd_pcb[1] - z3_w)/2];
B_bat_pos = [cx - bat[0]/2 + 20, B_kb_y + (kb_w - bat[1])/2];
B_ip_pos  = [wall + 6, B_kb_y + 8];
B_kb_floor = B_T - kb_t - 1;

module B_body() {
    difference() {
        rbox([W, B_H, B_T], corner_r);
        // rongga dalam dari bawah (ditutup pelat bawah)
        translate([wall, wall, -1]) rbox([W - 2*wall, B_H - 2*wall, B_T - lip_t + 1], 2);
        // kantong keyboard dari atas (lantai = rak di atas baterai)
        translate([kb_x, B_kb_y, B_kb_floor]) kb_shape(B_T);
        translate([cx, B_kb_y + 3, B_kb_floor + 2]) scale([2,1,1]) cylinder(r=6, h=B_T);
        translate([kb_x + kb_l - 1, B_kb_y + kb_w - 50, B_kb_floor + 2]) cube([W, 44, B_T]);
        // jendela LCD
        translate([B_lcd_pos[0] + lcd_aa_off[0], B_lcd_pos[1] + lcd_aa_off[1], B_T - lip_t - 1]) rbox([lcd_aa[0], lcd_aa[1], lip_t + 2], 1);
        // ventilasi di atas Zero 3
        for (i=[0:5]) translate([B_z3_pos[0] + 4 + i*8, B_z3_pos[1] + 6, B_T - lip_t - 1]) rbox([4, z3_w - 12, lip_t + 2], 2);
        // port Zero 3 dinding kanan, USB-C charger & saklar dinding kiri
        translate([W - wall - 1, B_z3_pos[1] + 2, B_T - lip_t - z3_stand - z3_pcb - z3_top - 0.5]) cube([wall + 2, z3_w - 4, z3_top + z3_pcb + 1]);
        translate([-1, B_ip_pos[1] + 3, floor_t + 2]) cube([wall + 2, 12, 7]);
        translate([-1, B_ip_pos[1] + 25, floor_t + 6]) cube([wall + 2, 9, 6]);
    }
    // rak keyboard (lantai kantong) di atas ruang baterai
    intersection() {
        translate([wall, wall, B_kb_floor - 1.2]) cube([W - 2*wall, B_top_y - wall - 2, 1.2]);
        translate([0, 0, 0]) rbox([W, B_H, B_T], corner_r);
    }
    translate([wall, B_top_y - 3, 0]) cube([W - 2*wall, 1.2, B_kb_floor]);    // sekat baterai | LCD+Zero 3
    // standoff Zero 3 menggantung dari kulit atas
    translate([B_z3_pos[0], B_z3_pos[1], B_T - lip_t - z3_stand]) standoffs(z3_stand + 0.01);
    // rangka penahan posisi LCD di bawah kulit atas (tinggi 3 mm)
    translate([B_lcd_pos[0] - clr - 1.2, B_lcd_pos[1] - clr - 1.2, B_T - lip_t - 3])
        difference() { cube([lcd_pcb[0] + 2*clr + 2.4, lcd_pcb[1] + 2*clr + 2.4, 3.01]);
                       translate([1.2, 1.2, -1]) cube([lcd_pcb[0] + 2*clr, lcd_pcb[1] + 2*clr, 5]); }
    // dudukan sekrup M3 (self-tap, lubang 2.5) untuk pelat bawah, menempel ke dinding pojok
    for (b = boss_pos) translate([b[0], b[1], 0]) difference() {
        union() { cylinder(d=7, h=boss_h); translate([0,0,boss_h]) cylinder(d1=7, d2=0.5, h=3.5); }
        translate([0,0,-1]) cylinder(d=2.5, h=boss_h);
    }
}
module B_bottom() {   // pelat bawah: masuk di antara dinding, 4 sekrup M3, tiang penahan LCD, ventilasi
    difference() {
        translate([wall + 0.3, wall + 0.3, 0]) rbox([W - 2*wall - 0.6, B_H - 2*wall - 0.6, floor_t], 2);
        for (b = boss_pos) translate([b[0], b[1], -1]) { cylinder(d=3.4, h=5); cylinder(d1=6.5, d2=3.4, h=1 + 1.2); }
        for (i=[0:5]) translate([B_z3_pos[0] + 4 + i*8, B_z3_pos[1] + 6, -1]) rbox([4, z3_w - 12, floor_t + 2], 2);
    }
    // tiang penahan LCD (menekan PCB LCD ke kulit atas)
    for (p = lcd_post_xy) translate([B_lcd_pos[0] + p[0], B_lcd_pos[1] + p[1], floor_t - 0.01])
        cylinder(d=5, h=B_T - lip_t - lcd_glass_t - lcd_pcb_t - floor_t - 0.3);
}
module B_body_print() { translate([0, B_H, B_T]) rotate([180, 0, 0]) B_body(); }   // muka di bed
module B_ghosts() {
    color("WhiteSmoke") translate([kb_x, B_kb_y, B_kb_floor]) kb_shape(kb_t);
    translate([B_lcd_pos[0], B_lcd_pos[1] + lcd_pcb[1], B_T - lip_t]) rotate([180,0,0]) lcd_ghost();
    translate([B_z3_pos[0], B_z3_pos[1] + z3_w, B_T - lip_t - z3_stand]) rotate([180,0,0]) zero3_ghost();
    translate([B_bat_pos[0], B_bat_pos[1], floor_t]) batt_ghost();
    color("Purple") translate([B_ip_pos[0], B_ip_pos[1], floor_t]) cube(ipm);
}

// =====================================================================
if (version == "A") {
    echo(str("Versi A: ", W, " x ", A_D, " mm; base ", A_base_h, " + tutup ", A_lid_h, " = tebal tertutup ", A_base_h + A_lid_h));
    if (part == "assembly") A_assembly(lid_angle);
    if (part == "closed")   A_assembly(0);
    if (part == "inside") { difference() { color("DimGray") A_lid(); translate([-1,-1,A_lid_h - back_t - 0.01]) cube([W+2, A_D+2, 10]); } A_lid_ghosts(); }
}
if (version == "B") {
    echo(str("Versi B: ", W, " x ", B_H, " x ", B_T, " mm"));
    if (part == "assembly") { color("DarkSlateGray") B_body(); B_ghosts(); color("DimGray") B_bottom(); }
    if (part == "body")   B_body_print();
    if (part == "bottom") B_bottom();
    if (part == "inside")   { difference() { color("DarkSlateGray") B_body(); translate([-1,-1,B_T - lip_t - 0.01]) cube([W+2, B_H+2, 10]); } B_ghosts(); }
}

// =====================================================================
//  VERSI T – SLAB TIPIS (v1). Baris: keyboard (depan) | LCD + Zero 3 | baterai + IP5306 (belakang)
//  Tebal = komponen tertinggi saja (holder 18650), tanpa tumpukan. Keyboard ditopang rusuk di pelat bawah
//  -> badan dicetak TANPA support.
// =====================================================================
bat_layout = "holder2";    // "holder2" = holder 2x18650 berdampingan (punya user) | "inline" = 2 sel sejajar ujung-ke-ujung
T_bat = bat_layout == "holder2" ? bat : [2*77 + 2, 21, 20.5];   // [UKUR] inline: 2 holder 1-sel ±77x21x20.5
T_kb_y  = 5;
T_mid_y = T_kb_y + kb_w + 4;
T_bat_y = T_mid_y + lcd_pcb[1] + 2*clr + 4;
T_H     = T_bat_y + T_bat[1] + 1 + wall + 1;
T_T     = floor_t + max(T_bat[2] + 0.5, z3_stack, lcd_stack) + lip_t;
T_lcd_pos = [wall + 6, T_mid_y];
T_z3_pos  = [W - wall - 1 - z3_l, T_mid_y + (lcd_pcb[1] - z3_w)/2];
T_bat_pos = [W - wall - 8 - T_bat[0], T_bat_y + 0.5];   // 8 mm dari dinding: bebas dari boss pojok
T_ip_pos  = [wall + 3, T_bat_y + (T_bat[1] - ipm[1])/2];
T_kb_floor = T_T - kb_t - 1;
T_boss_h  = T_kb_floor - 3.5 - 0.5;
T_boss_pos = [[wall + 3.5, wall + 3.5], [W - wall - 3.5, wall + 3.5], [wall + 3.5, T_H - wall - 3.5], [W - wall - 3.5, T_H - wall - 3.5]];

module T_body() {
    difference() {
        rbox([W, T_H, T_T], corner_r);
        translate([wall, wall, -1]) rbox([W - 2*wall, T_H - 2*wall, T_T - lip_t + 1], 2);
        translate([kb_x, T_kb_y, T_kb_floor]) kb_shape(T_T);
        translate([cx, T_kb_y + 3, T_kb_floor + 2]) scale([2,1,1]) cylinder(r=6, h=T_T);
        translate([kb_x + kb_l - 1, T_kb_y + kb_w - 50, T_kb_floor + 2]) cube([W, 44, T_T]);      // port keyboard (kanan)
        translate([T_lcd_pos[0] + lcd_aa_off[0], T_lcd_pos[1] + lcd_aa_off[1], T_T - lip_t - 1]) rbox([lcd_aa[0], lcd_aa[1], lip_t + 2], 1);
        for (i=[0:5]) translate([T_z3_pos[0] + 4 + i*8, T_z3_pos[1] + 6, T_T - lip_t - 1]) rbox([4, z3_w - 12, lip_t + 2], 2);
        translate([W - wall - 1, T_z3_pos[1] + 2, T_T - lip_t - z3_stand - z3_pcb - z3_top - 0.5]) cube([wall + 2, z3_w - 4, z3_top + z3_pcb + 1]);  // port Zero 3 (kanan)
        translate([-1, T_ip_pos[1] + 3, floor_t + 1]) cube([wall + 2, 12, 7]);        // USB-C charger IP5306 (kiri)
        translate([-1, T_bat_y + 30, floor_t + 4]) cube([wall + 2, 9, 6]);           // saklar (kiri, baris baterai)
    }
    // sekat baterai | LCD + Zero 3 (tinggi penuh, ada celah kabel di bawah)
    difference() {
        translate([wall, T_bat_y - 2.6, 0]) cube([W - 2*wall, 1.6, T_T - lip_t + 0.01]);
        translate([wall + 30, T_bat_y - 3, -1]) cube([20, 3, 7]);
    }
    translate([T_z3_pos[0], T_z3_pos[1], T_T - lip_t - z3_stand]) standoffs(z3_stand + 0.01);
    translate([T_lcd_pos[0] - clr - 1.2, T_lcd_pos[1] - clr - 1.2, T_T - lip_t - 3])
        difference() { cube([lcd_pcb[0] + 2*clr + 2.4, lcd_pcb[1] + 2*clr + 2.4, 3.01]);
                       translate([1.2, 1.2, -1]) cube([lcd_pcb[0] + 2*clr, lcd_pcb[1] + 2*clr, 5]); }
    for (b = T_boss_pos) translate([b[0], b[1], 0]) difference() {
        union() { cylinder(d=7, h=T_boss_h); translate([0,0,T_boss_h]) cylinder(d1=7, d2=0.5, h=3.5); }
        translate([0,0,-1]) cylinder(d=2.5, h=T_boss_h);
    }
}
module T_bottom() {
    difference() {
        translate([wall + 0.3, wall + 0.3, 0]) rbox([W - 2*wall - 0.6, T_H - 2*wall - 0.6, floor_t], 2);
        for (b = T_boss_pos) translate([b[0], b[1], -1]) { cylinder(d=3.4, h=5); cylinder(d1=6.5, d2=3.4, h=2.2); }
        for (i=[0:5]) translate([T_z3_pos[0] + 4 + i*8, T_z3_pos[1] + 6, -1]) rbox([4, z3_w - 12, floor_t + 2], 2);
    }
    // rusuk penopang keyboard
    for (dy = [12, 30, 48]) translate([kb_x + 22, T_kb_y + dy, floor_t - 0.01]) cube([kb_l - 50, 2, T_kb_floor - floor_t]);
    // tiang penahan LCD
    for (p = lcd_post_xy) translate([T_lcd_pos[0] + p[0], T_lcd_pos[1] + p[1], floor_t - 0.01])
        cylinder(d=5, h=T_T - lip_t - lcd_glass_t - lcd_pcb_t - floor_t - 0.3);
    // pagar holder baterai (tinggi 4)
    translate([T_bat_pos[0] - 1.6 - 0.3, T_bat_pos[1] - 0.3, floor_t - 0.01]) cube([1.6, T_bat[1] + 0.6, 4]);
}
module T_ghosts() {
    color("WhiteSmoke") translate([kb_x, T_kb_y, T_kb_floor]) kb_shape(kb_t);
    translate([T_lcd_pos[0], T_lcd_pos[1] + lcd_pcb[1], T_T - lip_t]) rotate([180,0,0]) lcd_ghost();
    translate([T_z3_pos[0], T_z3_pos[1] + z3_w, T_T - lip_t - z3_stand]) rotate([180,0,0]) zero3_ghost();
    if (bat_layout == "holder2") translate([T_bat_pos[0], T_bat_pos[1], floor_t]) batt_ghost();
    else for (j=[0:1]) color("RoyalBlue") translate([T_bat_pos[0] + 6 + j*78, T_bat_pos[1] + T_bat[1]/2, floor_t + 10.5]) rotate([0,90,0]) cylinder(d=18.6, h=65.2);
    color("Purple") translate([T_ip_pos[0], T_ip_pos[1], floor_t]) cube(ipm);
}
if (version == "T") {
    echo(str("Versi T (tipis): ", W, " x ", T_H, " x ", T_T, " mm (", bat_layout, ")"));
    if (part == "assembly") { color("DarkSlateGray") T_body(); T_ghosts(); color("DimGray") T_bottom(); }
    if (part == "inside")   { difference() { color("DarkSlateGray") T_body(); translate([-1,-1,T_T - lip_t - 0.01]) cube([W+2, T_H+2, 10]); } T_ghosts(); color("DimGray") T_bottom(); }
    if (part == "body")     translate([0, T_H, T_T]) rotate([180, 0, 0]) T_body();
    if (part == "bottom")   T_bottom();
}


// ---------- rangka LCD + klip jepit (snap-fit) ----------
// 4 lidah lentur di sisi panjang PCB, di luar area pin header (x 10..70 dari kiri PCB).
// Kait 1 mm mengunci tepi belakang PCB; sisi miring di bawah kait = jalan masuk saat LCD ditekan dari belakang.
clip_x  = [2, lcd_pcb[0] - 10];  clip_w = 8;  clip_t = 1.2;  hook = 0.6;  hook_h = 1.6;   // lidah pendek (±7 mm): kait 0.6 supaya PLA tidak patah
module lcd_frame_clips(px, py, zs) {
    stack = lcd_glass_t + lcd_pcb_t + 0.2;                      // muka kaca -> belakang PCB (+kelonggaran)
    difference() {
        translate([px - clr - 1.2, py - clr - 1.2, zs - 3])
            difference() { cube([lcd_pcb[0] + 2*clr + 2.4, lcd_pcb[1] + 2*clr + 2.4, 3.01]);
                           translate([1.2, 1.2, -1]) cube([lcd_pcb[0] + 2*clr, lcd_pcb[1] + 2*clr, 5]); }
        for (x = clip_x) translate([px + x - 0.6, py - clr - 3, zs - 4]) cube([clip_w + 1.2, lcd_pcb[1] + 2*clr + 6, 5]);
    }
    for (x = clip_x, side = [0, 1]) {
        y0 = side == 0 ? py - clr : py + lcd_pcb[1] + clr;      // muka dalam lidah
        dir = side == 0 ? 1 : -1;                               // arah kait (ke dalam)
        translate([px + x, 0, 0]) rotate([90, 0, 90]) linear_extrude(clip_w)
            polygon([[y0, zs + 0.01], [y0 - dir*clip_t, zs + 0.01], [y0 - dir*clip_t, zs - stack - hook_h],
                     [y0, zs - stack - hook_h], [y0 + dir*hook, zs - stack - 0.2], [y0 + dir*hook, zs - stack], [y0, zs - stack]]);
    }
}

// =====================================================================
//  VERSI P – SLAB TIPIS + LiPo PIPIH (v2, revisi 2026-12-11 setelah cetak pertama)
//  Pouch user: 55 x 35 x 10 mm (3.7 V). Default 2 buah (paralel).
//  Revisi: Zero 3 diputar 90° (port USB-C/LAN/HDMI keluar dinding KANAN), kantong keyboard berdinding + bibir
//  (outline = base_v2.2 yang sudah pas), dudukan modul charger, pelat bawah 2 mm + bingkai kaku.
// =====================================================================
pouch = [55, 35, 10];  pouch_n = 2;
P_floor  = 2.0;                 // pelat bawah (v1: 1.2 -> ringkih)
P_kb_clr = 0;                   // = base_v2.2 (0.15 masih longgar sedikit – user 2026-12-11)
P_kb_ch  = 0.4;                 // bibir kantong dilebarkan 0.4 mm setinggi 0.4 mm (lawan elephant foot, sisi bed)
P_ledge  = 1.2;                 // bibir dalam kantong keyboard (tanpa lantai penuh -> body tetap tanpa support)
P_kb_y  = 5;
P_mid_y = P_kb_y + kb_w + 4;
P_row   = 55.7;                 // tinggi baris LCD lama – dikunci supaya pelat bawah v2 tetap cocok
P_H     = P_mid_y + P_row + 2*clr + 5;
P_kb_floor_min = P_floor + pouch[2] + 0.8;                    // bawah keyboard >= atas baterai + kelonggaran
P_T     = max(P_floor + z3_stack + lip_t, P_floor + lcd_stack + lip_t, P_kb_floor_min + kb_t + 1);
P_kb_floor = P_T - kb_t - 1;                                  // atas keyboard 1 mm di bawah permukaan
P_tray_z   = P_kb_floor - P_ledge;
// Zero 3 diputar: sisi port (55 mm) menghadap +x. Tapak 50 (x) x 55 (y). Komponen menghadap ke bawah.
P_z3_fp   = [z3_w, z3_l];
P_z3_pos  = [W - wall - 0.8 - P_z3_fp[0], P_mid_y + (P_row - P_z3_fp[1])/2];
P_z3_zpcb = P_T - lip_t - z3_stand - z3_pcb;                  // bawah PCB
P_lcd_pos = [wall + 6, P_mid_y];
P_bat_y   = P_kb_y + (kb_w - pouch[1])/2;
P_bat_pos = [for (i=[0:pouch_n-1]) [W - wall - 14 - pouch_n*pouch[0] - (pouch_n-1)*3 + i*(pouch[0] + 3), P_bat_y]];
// modul charger (IP5306 Type-C, foto user): USB-C menghadap dinding KIRI
P_ipm     = [25, 20, 1.6];      // diukur user: 2.5 x 2 cm (tebal PCB perkiraan)
P_usbc    = [9.0, 3.3];         // badan colokan USB-C di modul (lebar x tinggi)
P_usbc_out = 1.0;               // [UKUR] USB-C menonjol keluar tepi PCB (user: "agak menonjol")
P_plug    = [12.5, 6.5];        // lubang dinding = muat kepala kabel USB-C (overmold), supaya colokan masuk penuh
P_usbc_y  = P_ipm[1]/2;         // diukur user: USB-C di tengah sisi 2 cm
P_ip_pos  = [wall + 0.3 + P_usbc_out, P_bat_y + (pouch[1] - P_ipm[1])/2];
P_rib_y   = [P_bat_y - 2.5, P_bat_y + pouch[1] + 0.5];
P_boss_pos = [[wall + 3.5, wall + 3.5], [W - wall - 3.5, wall + 3.5], [wall + 3.5, P_H - wall - 3.5], [W - wall - 3.5, P_H - wall - 3.5]];
P_boss_h  = P_tray_z - 3.5 - 0.3;

module kb_2d(c) { offset(delta=c) scale([kb_l/156.6, kb_w/62.1]) polygon(x1_kb_pts); }
module P_z3_standoffs(h) { for (dx=[0, z3_hole[0]], dy=[0, z3_hole[1]])
    translate([(P_z3_fp[0] - z3_hole[0])/2 + dx, (P_z3_fp[1] - z3_hole[1])/2 + dy, 0])
        difference() { cylinder(d=6, h=h); translate([0,0,-1]) cylinder(d=2.2, h=h+2); } }

module P_body() {
    difference() {
        union() {
            difference() {
                rbox([W, P_H, P_T], corner_r);
                translate([wall, wall, -1]) rbox([W - 2*wall, P_H - 2*wall, P_T - lip_t + 1], 2);
            }
            // dinding kantong keyboard 2 mm (outline = base_v2.2) + bibir dalam 1.2 mm
            translate([kb_x, P_kb_y, P_tray_z]) linear_extrude(P_T - P_tray_z) offset(r=2) kb_2d(P_kb_clr);
        }
        translate([kb_x, P_kb_y, P_kb_floor]) linear_extrude(P_T) kb_2d(P_kb_clr);
        translate([kb_x, P_kb_y, P_tray_z - 1]) linear_extrude(P_ledge + 1.01) kb_2d(P_kb_clr - P_ledge);
        // chamfer bibir kantong (permukaan atas = sisi bed waktu cetak)
        translate([kb_x, P_kb_y, P_T - P_kb_ch]) linear_extrude(P_kb_ch + 0.01) kb_2d(P_kb_clr + P_kb_ch);
        translate([cx, P_kb_y + 3, P_kb_floor + 2]) scale([2,1,1]) cylinder(r=6, h=P_T);                // coakan jari
        translate([kb_x + kb_l - 1, P_kb_y + kb_w - 50, P_kb_floor + 2]) cube([W, 44, P_T]);          // port keyboard (kanan)
        translate([P_lcd_pos[0] + lcd_aa_off[0], P_lcd_pos[1] + lcd_aa_off[1], P_T - lip_t - 1]) rbox([lcd_aa[0], lcd_aa[1], lip_t + 2], 1);
        for (i=[0:5]) translate([P_z3_pos[0] + 3 + i*7.6, P_z3_pos[1] + 6, P_T - lip_t - 1]) rbox([4, P_z3_fp[1] - 12, lip_t + 2], 2);
        // port Zero 3 (USB-C power, micro-HDMI, LAN) di dinding KANAN, sepanjang sisi 55 mm
        translate([W - wall - 1, P_z3_pos[1] + 1, P_z3_zpcb - z3_top - 0.6]) cube([wall + 2, P_z3_fp[1] - 2, z3_top + 0.6 + 0.2]);
        // USB-C modul charger (kiri)
        translate([-1, P_ip_pos[1] + P_usbc_y, P_floor + P_ipm[2] + P_usbc[1]/2])
            rotate([0,90,0]) hull() for (d=[-1,1]) translate([0, d*(P_plug[0]/2 - P_plug[1]/2), 0]) cylinder(d=P_plug[1], h=wall + 2);
        translate([-1, P_mid_y + 30, P_floor + 2]) cube([wall + 2, 9, 6]);              // saklar (kiri, di bawah LCD)
    }
    translate([P_z3_pos[0], P_z3_pos[1], P_T - lip_t - z3_stand]) P_z3_standoffs(z3_stand + 0.01);
    lcd_frame_clips(P_lcd_pos[0], P_lcd_pos[1], P_T - lip_t);
    for (b = P_boss_pos) translate([b[0], b[1], P_floor]) difference() {      // boss duduk DI ATAS pelat bawah
        union() { cylinder(d=7, h=P_boss_h - P_floor); translate([0,0,P_boss_h - P_floor]) cylinder(d1=7, d2=0.5, h=3.5); }
        translate([0,0,-1]) cylinder(d=2.5, h=P_boss_h);
    }
}
module P_bottom() {
    rim_h = 2.5;
    difference() {
        union() {
            translate([wall + 0.3, wall + 0.3, 0]) rbox([W - 2*wall - 0.6, P_H - 2*wall - 0.6, P_floor], 2);
            // bingkai kaku keliling (tinggi 2.5)
            translate([0, 0, P_floor - 0.01]) difference() {
                translate([wall + 0.3, wall + 0.3, 0]) rbox([W - 2*wall - 0.6, P_H - 2*wall - 0.6, rim_h], 2);
                translate([wall + 1.8, wall + 1.8, -1]) rbox([W - 2*wall - 3.6, P_H - 2*wall - 3.6, rim_h + 2], 1);
            }
        }
        for (b = P_boss_pos) translate([b[0], b[1], -1]) { cylinder(d=3.4, h=10); cylinder(d1=6.5, d2=3.4, h=2.2); translate([0,0,P_floor + 1]) cylinder(d=7.8, h=10); }
        for (i=[0:5]) translate([P_z3_pos[0] + 3 + i*7.6, P_z3_pos[1] + 6, -1]) rbox([4, P_z3_fp[1] - 12, P_floor + 2], 2);
        // bingkai dibuka di depan USB-C charger, saklar, dan port Zero 3
        translate([0, P_ip_pos[1] - 1, P_floor]) cube([wall + 3, P_ipm[1] + 2, 10]);
        translate([0, P_mid_y + 29, P_floor]) cube([wall + 3, 11, 10]);
        translate([W - wall - 3, P_z3_pos[1], P_floor]) cube([wall + 4, P_z3_fp[1], 10]);
    }
    // 2 rusuk penopang keyboard; baterai di antaranya
    for (y = P_rib_y) translate([kb_x + 8 + 22, y, P_floor - 0.01]) cube([kb_l - 16 - 22, 2, P_kb_floor - P_floor - 0.2]);
    // pembatas ujung baterai
    for (x = [P_bat_pos[0][0] - 2.5, P_bat_pos[pouch_n-1][0] + pouch[0] + 0.5])
        translate([x, P_bat_y, P_floor - 0.01]) cube([2, pouch[1], 4]);
    // dudukan modul charger: pagar U (terbuka ke dinding kiri)
    translate([P_ip_pos[0], P_ip_pos[1], P_floor - 0.01]) difference() {
        translate([2.3, -1.6, 0]) cube([P_ipm[0] - 2.3 + 1.6 + 0.3, P_ipm[1] + 3.2, 3.5]);
        translate([-1, -0.2, -1]) cube([P_ipm[0] + 0.3 + 1, P_ipm[1] + 0.4, 6]);
        translate([6, -3, 1.5]) cube([P_ipm[0] - 10, P_ipm[1] + 6, 5]);          // celah kabel
    }
    for (p = [[4, 4], [81.5, 4], [4, 51.7], [81.5, 51.7]]) translate([P_lcd_pos[0] + p[0], P_lcd_pos[1] + p[1], P_floor - 0.01])   // posisi tiang v2 (pelat tidak berubah)
        cylinder(d=5, h=P_T - lip_t - lcd_glass_t - lcd_pcb_t - P_floor - 0.3);
}
module P_z3_ghost() {    // posisi asli: PCB di bawah standoff, komponen ke bawah, port ke +x
    translate([P_z3_pos[0], P_z3_pos[1], P_z3_zpcb]) {
        color("DarkGreen") cube([P_z3_fp[0], P_z3_fp[1], z3_pcb]);
        color("Silver") {
            translate([P_z3_fp[0] - 21, 2, -z3_top]) cube([21.5, 16, z3_top]);         // LAN
            translate([P_z3_fp[0] - 7, 22, -3.2]) cube([7.5, 9, 3.2]);                  // USB-C power
            translate([P_z3_fp[0] - 7, 42, -3.2]) cube([7.9, 7.5, 3.2]);                // micro-HDMI
        }
        color("Black") translate([2, P_z3_fp[1] - 6, -8.5]) cube([33, 5, 8.5]);         // header 26 pin (pin ke bawah, sisi komponen)
    }
}
module P_ghosts() {
    if (part != "inside") color("WhiteSmoke", 0.6) translate([kb_x, P_kb_y, P_kb_floor]) linear_extrude(kb_t) kb_2d(0);
    translate([P_lcd_pos[0], P_lcd_pos[1] + lcd_pcb[1], P_T - lip_t]) rotate([180,0,0]) lcd_ghost();
    P_z3_ghost();
    for (b = P_bat_pos) color("Silver") translate([b[0], b[1], P_floor]) rbox(pouch, 2);
    color("Purple") translate([P_ip_pos[0], P_ip_pos[1], P_floor]) cube(P_ipm);
    color("Gray") translate([P_ip_pos[0] - P_usbc_out, P_ip_pos[1] + P_usbc_y - P_usbc[0]/2, P_floor + P_ipm[2]]) cube([7.5, P_usbc[0], P_usbc[1]]);
}
if (version == "P") {
    echo(str("Versi P (LiPo pipih): ", W, " x ", P_H, " x ", P_T, " mm; ", pouch_n, " pouch"));
    if (part == "assembly") { color("DarkSlateGray") P_body(); P_ghosts(); color("DimGray") P_bottom(); }
    if (part == "inside")   { color("DimGray") P_bottom(); P_ghosts(); }
    if (part == "body")     translate([0, P_H, P_T]) rotate([180, 0, 0]) P_body();
    if (part == "bottom")   P_bottom();
    if (part == "check")    { intersection() { P_body(); P_bottom(); } }
}
