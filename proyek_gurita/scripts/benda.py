# -*- coding: utf-8 -*-
"""
benda.py - benda genggam, properti bebas, dan ikon komik (tanda seru, zzz, bohlam, hati, ...).

gambar(c, jenis, x, y, s=1, rot=0, t=0, **opsi)
  (x, y) = titik pegang / pusat benda di koordinat dunia, rot = derajat searah jarum jam.
"""
import math
from stik import *

OW = 4.0


def _T(x, y, s, rot):
    a = math.radians(rot)
    ca, sa = math.cos(a), math.sin(a)

    def f(lx, ly):
        return (x + s * (lx * ca - ly * sa), y + s * (lx * sa + ly * ca))
    return f


def _P(f, pts):
    return [f(*p) for p in pts]


# ----------------------------------------------------------------- benda genggam
def hp(c, f, s, t, layar=(120, 182, 255), warna=(34, 34, 44), **k):
    c.rect(*f(-21, -38), *f(21, 38), warna, OW * s, OUT, r=9 * s) if False else None
    pts = _P(f, [(-21, -38), (21, -38), (21, 38), (-21, 38)])
    c.blob(_P(f, [(-21, -38), (0, -40), (21, -38), (23, 0), (21, 38), (0, 40), (-21, 38), (-23, 0)]), warna, OW * s, OUT, n=5)
    c.poly(_P(f, [(-16, -31), (16, -31), (16, 31), (-16, 31)]), layar)
    if k.get("play"):
        c.poly(_P(f, [(-6, -9), (9, 0), (-6, 9)]), PUTIH)
    c.ell(*f(0, -34), 2.2 * s, 2.2 * s, OUT)


def buku(c, f, s, t, warna=BIRU, buka=False, **k):
    if buka:
        c.poly(_P(f, [(-62, -34), (0, -28), (0, 40), (-62, 46)]), PUTIH, OW * s, OUT)
        c.poly(_P(f, [(62, -34), (0, -28), (0, 40), (62, 46)]), (250, 250, 244), OW * s, OUT)
        for i in range(4):
            c.line(_P(f, [(-52, -14 + i * 14), (-10, -8 + i * 14)]), ABU, 2.6 * s, False)
            c.line(_P(f, [(52, -14 + i * 14), (10, -8 + i * 14)]), ABU, 2.6 * s, False)
    else:
        c.poly(_P(f, [(-34, -46), (34, -46), (34, 46), (-34, 46)]), warna, OW * s, OUT)
        c.poly(_P(f, [(30, -42), (36, -42), (36, 42), (30, 42)]), PUTIH, 2.6 * s, OUT)
        c.rect(*f(-20, -28), *f(14, -6), PUTIH, 2.4 * s, OUT, r=3 * s) if False else c.poly(_P(f, [(-22, -28), (14, -28), (14, -8), (-22, -8)]), terang(warna, .75), 2.4 * s, OUT)


def pensil(c, f, s, t, **k):
    c.poly(_P(f, [(-6, -46), (6, -46), (6, 28), (0, 42), (-6, 28)]), KUNING, OW * .8 * s, OUT)
    c.poly(_P(f, [(-6, 28), (6, 28), (0, 42)]), KAYU, 2.4 * s, OUT)
    c.poly(_P(f, [(-6, -46), (6, -46), (6, -58), (-6, -58)]), PINK, OW * .8 * s, OUT)
    c.line(_P(f, [(-6, -38), (6, -38)]), ABU, 3 * s, False)


def stik(c, f, s, t, warna=(52, 56, 74), **k):
    c.blob(_P(f, [(-48, -4), (-40, -22), (-16, -24), (16, -24), (40, -22), (48, -4), (50, 18), (36, 24), (26, 12), (-26, 12), (-36, 24), (-50, 18)]), warna, OW * s, OUT, n=5)
    c.line(_P(f, [(-34, -10), (-18, -10)]), PUTIH, 4 * s, False)
    c.line(_P(f, [(-26, -18), (-26, -2)]), PUTIH, 4 * s, False)
    for (bx, by, col) in ((30, -14, MERAH), (40, -6, HIJAU), (30, 2, BIRU), (20, -6, KUNING)):
        c.ell(*f(bx, by), 3.8 * s, 3.8 * s, col)


def bola(c, f, s, t, **k):
    c.ell(*f(0, 0), 38 * s, 38 * s, PUTIH, OW * s, OUT)
    c.poly(_P(f, [(0, -14), (13, -4), (8, 12), (-8, 12), (-13, -4)]), OUT)
    for a in range(0, 360, 72):
        ca, sa = math.cos(math.radians(a - 90)), math.sin(math.radians(a - 90))
        c.line(_P(f, [(ca * 14, sa * 14), (ca * 28, sa * 28)]), OUT, 3 * s, False)


def kertas(c, f, s, t, **k):
    c.poly(_P(f, [(-36, -46), (36, -46), (36, 46), (-36, 46)]), PUTIH, OW * s, OUT)
    for i in range(6):
        c.line(_P(f, [(-26, -32 + i * 13), (26 if i % 3 else 10, -32 + i * 13)]), ABU, 3 * s, False)


def gelas(c, f, s, t, isi=BIRU_MUDA, **k):
    c.poly(_P(f, [(-22, -34), (22, -34), (17, 34), (-17, 34)]), (240, 248, 255), OW * s, OUT)
    c.poly(_P(f, [(-20, -8), (20, -8), (17, 32), (-17, 32)]), isi)
    c.poly(_P(f, [(-22, -34), (22, -34), (17, 34), (-17, 34)]), None, OW * s, OUT)


def payung(c, f, s, t, warna=MERAH, **k):
    c.line(_P(f, [(0, -10), (0, 96)]), OUT, 6 * s)
    c.curve(_P(f, [(0, 96), (10, 108), (22, 98)]), OUT, 6 * s)
    arc = [(-96 * math.cos(math.radians(a)), -96 * math.sin(math.radians(a)) * .75) for a in range(0, 181, 15)]
    c.poly(_P(f, [(x, y - 14) for x, y in arc] + [(-96, -14), (96, -14)][:0]), warna, OW * s, OUT)


def kado(c, f, s, t, warna=PINK, pita=KUNING, **k):
    c.poly(_P(f, [(-40, -22), (40, -22), (40, 38), (-40, 38)]), warna, OW * s, OUT)
    c.poly(_P(f, [(-44, -36), (44, -36), (44, -18), (-44, -18)]), terang(warna, .2), OW * s, OUT)
    c.poly(_P(f, [(-6, -36), (6, -36), (6, 38), (-6, 38)]), pita, 2.6 * s, OUT)
    c.blob(_P(f, [(0, -38), (-26, -62), (-14, -66), (0, -42)]), pita, 3 * s, OUT)
    c.blob(_P(f, [(0, -38), (26, -62), (14, -66), (0, -42)]), pita, 3 * s, OUT)


def bunga(c, f, s, t, warna=PINK, **k):
    c.line(_P(f, [(0, 0), (0, 70)]), HIJAU_TUA, 6 * s)
    for i in range(6):
        a = math.radians(i * 60)
        c.ell(*f(math.cos(a) * 20, math.sin(a) * 20 - 6), 15 * s, 15 * s, warna, 3 * s, OUT)
    c.ell(*f(0, -6), 11 * s, 11 * s, KUNING, 3 * s, OUT)


def uang(c, f, s, t, **k):
    c.poly(_P(f, [(-50, -26), (50, -26), (50, 26), (-50, 26)]), HIJAU_MUDA, OW * s, OUT)
    c.ell(*f(0, 0), 15 * s, 15 * s, HIJAU, 3 * s, OUT)
    c.text(*f(0, 0), "Rp", 15 * s, OUT, "judul") if False else None


def laptop(c, f, s, t, layar=(36, 44, 70), **k):
    c.poly(_P(f, [(-70, -50), (70, -50), (64, 24), (-64, 24)]), (210, 214, 226), OW * s, OUT)
    c.poly(_P(f, [(-60, -42), (60, -42), (56, 18), (-56, 18)]), layar)
    for i, w in enumerate((70, 48, 84, 40)):
        c.line(_P(f, [(-48, -28 + i * 12), (-48 + w, -28 + i * 12)]), (120, 220, 170) if i % 2 == 0 else (250, 200, 90), 3.4 * s, False)
    c.poly(_P(f, [(-84, 24), (84, 24), (96, 42), (-96, 42)]), (180, 186, 202), OW * s, OUT)


def weker(c, f, s, t, jam="07:00", on=False, **k):
    sh = math.sin(t * 60) * 3 * s if on else 0
    ff = _T(f(0, 0)[0] + sh, f(0, 0)[1], 1.0, 0)
    c.poly(_P(ff, [(-70 * s, -36 * s), (70 * s, -36 * s), (70 * s, 36 * s), (-70 * s, 36 * s)]), (40, 40, 52), OW * s, OUT)
    c.poly(_P(ff, [(-60 * s, -26 * s), (60 * s, -26 * s), (60 * s, 26 * s), (-60 * s, 26 * s)]), (18, 18, 24))
    c.text(*ff(0, 0), jam, 38 * s, (255, 70, 70), "seru")


def jam_digital(c, f, s, t, jam="07:00", **k):
    weker(c, f, s, t, jam=jam)


def gurita(c, f, s, t, warna=(255, 120, 130), renang=False, tiga_jantung=True, **k):
    hb = 1.0 + 0.04 * math.sin(t * 3.5)
    c.blob(_P(f, [(-65 * hb, -70), (0, -110 * hb), (65 * hb, -70), (75 * hb, -10), (45 * hb, 35), (-45 * hb, 35), (-75 * hb, -10)]), warna, OW * s, OUT, n=6)
    c.ell(*f(-25, -75), 18 * s, 10 * s, terang(warna, 0.4))
    for i in range(8):
        side = -1 if i < 4 else 1
        idx = i if i < 4 else (7 - i)
        base_x = (idx * 22 - 33) * side
        base_y = 28
        pts = [(base_x, base_y)]
        for seg in range(1, 5):
            seg_y = base_y + seg * 24
            sway = math.sin(t * 3.0 + i * 0.9 + seg * 0.8) * (12 + seg * 6)
            spread = (idx * 16 + seg * 12) * side
            pts.append((base_x + spread + sway, seg_y))
        c.curve(_P(f, pts), OUT, w=int((18 - idx * 2) * s))
        c.curve(_P(f, pts), warna, w=int((11 - idx * 2) * s))
        for sp in pts[1:]:
            c.ell(*f(sp[0] + 4 * side, sp[1]), 3.5 * s, 3.5 * s, PUTIH)
    if tiga_jantung:
        puls = 1.0 + 0.2 * math.sin(t * 6.0)
        c.ell(*f(-26, -10), 10 * s * puls, 10 * s * puls, (80, 200, 255), 2.0 * s, OUT)
        c.ell(*f(26, -10), 10 * s * puls, 10 * s * puls, (80, 200, 255), 2.0 * s, OUT)
        c.ell(*f(0, -32), 14 * s * puls, 14 * s * puls, (40, 150, 255), 2.4 * s, OUT)
        c.line(_P(f, [(-26, -10), (0, -32), (26, -10)]), (100, 220, 255), 3.0 * s, False)
    blink = 1.0 if (t % 3.2 > 0.18) else 0.15
    for ex in (-24, 24):
        c.ell(*f(ex, 5), 14 * s, 16 * s * blink, PUTIH, OW * 0.7 * s, OUT)
        if blink > 0.3:
            c.ell(*f(ex + 2, 5), 7 * s, 9 * s, OUT)
            c.ell(*f(ex + 4, 3), 3.5 * s, 3.5 * s, PUTIH)
            c.ell(*f(ex, 18), 8 * s, 5 * s, (255, 170, 180, 160))


def jantung_diagram(c, f, s, t, **k):
    c.blob(_P(f, [(-130, -110), (130, -110), (135, 110), (-135, 110)]), (248, 250, 255), OW * s, OUT, n=4)
    c.rect(*f(-120, -95), *f(120, -65), (34, 60, 110), r=6 * s)
    c.text(*f(0, -78), "3 JANTUNG GURITA", 14 * s, KUNING, "seru")
    puls = 1.0 + 0.18 * math.sin(t * 7.0)
    c.ell(*f(-55, 10), 22 * s * puls, 22 * s * puls, (80, 210, 255), 2.5 * s, OUT)
    c.text(*f(-55, 45), "Insang Kiri", 11 * s, (30, 80, 140), "seru")
    c.ell(*f(55, 10), 22 * s * puls, 22 * s * puls, (80, 210, 255), 2.5 * s, OUT)
    c.text(*f(55, 45), "Insang Kanan", 11 * s, (30, 80, 140), "seru")
    c.ell(*f(0, -25), 28 * s * puls, 28 * s * puls, (30, 130, 245), 3.0 * s, OUT)
    c.text(*f(0, 10), "Jantung Utama", 11 * s, (20, 40, 100), "seru")
    c.line(_P(f, [(-35, 10), (-15, -15)]), (80, 200, 255), 4 * s, False)
    c.line(_P(f, [(35, 10), (15, -15)]), (80, 200, 255), 4 * s, False)


def tabung_hemosianin(c, f, s, t, **k):
    c.poly(_P(f, [(-18, -60), (18, -60), (18, 40), (0, 60), (-18, 40)]), PUTIH, OW * s, OUT)
    c.poly(_P(f, [(-15, -20), (15, -20), (15, 38), (0, 56), (-15, 38)]), (40, 160, 255))
    c.ell(*f(0, -20), 15 * s, 6 * s, (80, 200, 255))
    c.text(*f(0, -78), "Hemosianin (Cu)", 12 * s, (30, 100, 200), "seru")


def tabung_hemoglobin(c, f, s, t, **k):
    c.poly(_P(f, [(-18, -60), (18, -60), (18, 40), (0, 60), (-18, 40)]), PUTIH, OW * s, OUT)
    c.poly(_P(f, [(-15, -20), (15, -20), (15, 38), (0, 56), (-15, 38)]), (235, 45, 60))
    c.ell(*f(0, -20), 15 * s, 6 * s, (255, 100, 110))
    c.text(*f(0, -78), "Hemoglobin (Fe)", 12 * s, (180, 30, 40), "seru")


def sel_neuron(c, f, s, t, **k):
    c.blob(_P(f, [(-35, -25), (0, -42), (35, -25), (42, 10), (20, 38), (-20, 38), (-42, 10)]), (100, 220, 255), OW * s, OUT, n=6)
    c.ell(*f(0, 0), 16 * s, 16 * s, (30, 110, 210), 2.0 * s, OUT)
    for a_deg in (0, 45, 90, 140, 180, 225, 270, 315):
        rad = math.radians(a_deg)
        pts = [(math.cos(rad) * 35, math.sin(rad) * 35),
               (math.cos(rad) * 65 + math.sin(t * 4 + a_deg) * 8, math.sin(rad) * 65),
               (math.cos(rad + 0.3) * 90, math.sin(rad + 0.3) * 90)]
        c.curve(_P(f, pts), OUT, w=int(7 * s))
        c.curve(_P(f, pts), (120, 230, 255), w=int(4 * s))
        c.ell(*f(math.cos(rad + 0.3) * 90, math.sin(rad + 0.3) * 90), 5 * s, 5 * s, KUNING)


def gurita_renang(c, f, s, t, warna=(255, 120, 130), **k):
    # Gurita meluncur renang cepat dengan dorongan jet air
    hb = 1.0 + 0.08 * math.sin(t * 5.0)
    # Kepala mendatar mengarah ke kanan atas
    c.blob(_P(f, [(-90 * hb, -35), (-20, -55), (85 * hb, -15), (75 * hb, 25), (-10, 45), (-80 * hb, 25)]), warna, OW * s, OUT, n=6)
    c.ell(*f(35, -20), 16 * s, 8 * s, terang(warna, 0.4))
    # 8 Tentakel merapat ke belakang meniru gaya renang jet
    for i in range(8):
        by = -20 + i * 8
        sway = math.sin(t * 6.0 + i * 0.8) * 14
        pts = [(-80, by), (-140, by + sway * 0.5), (-210, by - 10 + sway), (-280, by - 15 + sway * 1.5)]
        c.curve(_P(f, pts), OUT, w=int(12 * s))
        c.curve(_P(f, pts), warna, w=int(7 * s))
    # Gelembung semburan air jet di belakang
    for j in range(4):
        jbx = -100 - j * 45 + math.sin(t * 8 + j) * 10
        jby = 5 + (j % 2) * 15
        c.ell(*f(jbx, jby), (10 + j * 4) * s, (10 + j * 4) * s, (200, 240, 255, 160), 2 * s, PUTIH)
    # 2 Jantung insang berdenyut, Jantung Utama PAUSED / MATI SEMENTARA!
    puls = 1.0 + 0.15 * math.sin(t * 6.0)
    c.ell(*f(15, -15), 9 * s * puls, 9 * s * puls, (80, 200, 255), 2.0 * s, OUT)
    c.ell(*f(15, 15), 9 * s * puls, 9 * s * puls, (80, 200, 255), 2.0 * s, OUT)
    # Jantung utama redup & ada label OFF
    c.ell(*f(-15, 0), 13 * s, 13 * s, (140, 160, 190), 2.0 * s, OUT)
    c.text(*f(-15, 0), "OFF", 9 * s, PUTIH, "seru")
    # Mata fokus ke arah renang
    c.ell(*f(45, 0), 14 * s, 14 * s, PUTIH, OW * 0.7 * s, OUT)
    c.ell(*f(48, 0), 7 * s, 7 * s, OUT)
    c.ell(*f(50, -2), 3 * s, 3 * s, PUTIH)


def gurita_merayap(c, f, s, t, warna=(255, 120, 130), **k):
    # Gurita merayap di dasar laut dengan tentakel bertumpu di pasir
    c.blob(_P(f, [(-60, -75), (0, -115), (60, -75), (70, -15), (45, 30), (-45, 30), (-70, -15)]), warna, OW * s, OUT, n=6)
    c.ell(*f(-20, -80), 18 * s, 10 * s, terang(warna, 0.4))
    # 8 tentakel merayap menapak di tanah
    for i in range(8):
        side = -1 if i < 4 else 1
        idx = i if i < 4 else (7 - i)
        base_x = (idx * 20 - 30) * side
        crawl = math.sin(t * 3.5 + i * 1.1) * 20
        pts = [(base_x, 25), (base_x + 40 * side + crawl * 0.5, 60), (base_x + (90 + idx * 25) * side + crawl, 105)]
        c.curve(_P(f, pts), OUT, w=int((18 - idx * 2) * s))
        c.curve(_P(f, pts), warna, w=int((11 - idx * 2) * s))
        # Suction cup nempel di pasir
        c.ell(*f(base_x + (90 + idx * 25) * side + crawl, 105), 6 * s, 4 * s, PUTIH, 2 * s, OUT)
    # Mata santai
    for ex in (-22, 22):
        c.ell(*f(ex, 5), 14 * s, 14 * s, PUTIH, OW * 0.7 * s, OUT)
        c.ell(*f(ex + 2, 6), 7 * s, 7 * s, OUT)
        c.ell(*f(ex + 4, 4), 3 * s, 3 * s, PUTIH)


def tentakel_neuron(c, f, s, t, **k):
    # Macro zoom tentakel dengan sistem neuron bercabang di dalamnya
    # Kartu infografis besar
    c.blob(_P(f, [(-150, -130), (150, -130), (155, 130), (-155, 130)]), (246, 250, 255), OW * s, OUT, n=4)
    c.rect(*f(-140, -118), *f(140, -85), (20, 50, 100), r=6 * s)
    c.text(*f(0, -101), "SISTEM SARAF LENGAN GURITA", 13 * s, KUNING, "seru")
    # Tentakel besar melengkung
    t_pts = [(-110, 40), (-40, -20), (40, -35), (110, 10)]
    c.curve(_P(f, t_pts), OUT, w=int(56 * s))
    c.curve(_P(f, t_pts), (255, 135, 145), w=int(46 * s))
    # Alat hisap (suction cups)
    for sx, sy in [(-90, 65), (-35, 8), (45, -8), (105, 35)]:
        c.ell(*f(sx, sy), 16 * s, 12 * s, PUTIH, 3 * s, OUT)
        c.ell(*f(sx, sy), 9 * s, 7 * s, (255, 170, 180))
    # Jalur kabel saraf pusat (nerve cord) bercahaya biru elektrik
    c.curve(_P(f, t_pts), (70, 210, 255), w=int(14 * s))
    c.curve(_P(f, t_pts), PUTIH, w=int(5 * s))
    # Nodus neuron & sinapsis impuls berkedip
    for i, (nx, ny) in enumerate([(-70, 15), (-10, -28), (55, -20), (95, -5)]):
        puls = 1.0 + 0.25 * math.sin(t * 8.0 + i * 1.5)
        c.ell(*f(nx, ny), 12 * s * puls, 12 * s * puls, (30, 130, 255), 2 * s, OUT)
        c.ell(*f(nx, ny), 6 * s, 6 * s, KUNING)
    c.text(*f(0, 85), "Setiap lengan punya 'otak mini' mandiri!", 11 * s, (30, 70, 130), "seru")


def komparasi_darah(c, f, s, t, **k):
    # Kartu split komparasi darah manusia vs gurita
    c.blob(_P(f, [(-150, -135), (150, -135), (155, 135), (-155, 135)]), (248, 252, 255), OW * s, OUT, n=4)
    # Sisi Kiri: Manusia (Merah / Fe)
    c.rect(*f(-138, -120), *f(-10, 118), (255, 240, 242), r=8 * s)
    c.text(*f(-74, -100), "MANUSIA", 14 * s, (180, 25, 35), "seru")
    c.poly(_P(f, [(-88, -75), (-60, -75), (-60, 15), (-74, 32), (-88, 15)]), PUTIH, OW * s, OUT)
    c.poly(_P(f, [(-85, -40), (-63, -40), (-63, 14), (-74, 30), (-85, 14)]), (235, 45, 60))
    c.text(*f(-74, 55), "Hemoglobin", 12 * s, (160, 20, 30), "seru")
    c.text(*f(-74, 82), "Zat Besi (Fe)", 11 * s, (90, 90, 100), "seru")
    c.text(*f(-74, 102), "Darah MERAH", 12 * s, (200, 20, 30), "seru")
    # Sisi Kanan: Gurita (Biru / Cu)
    c.rect(*f(10, -120), *f(138, 118), (235, 246, 255), r=8 * s)
    c.text(*f(74, -100), "GURITA", 14 * s, (20, 80, 180), "seru")
    c.poly(_P(f, [(60, -75), (88, -75), (88, 15), (74, 32), (60, 15)]), PUTIH, OW * s, OUT)
    c.poly(_P(f, [(63, -40), (85, -40), (85, 14), (74, 30), (63, 14)]), (35, 155, 255))
    c.text(*f(74, 55), "Hemosianin", 12 * s, (20, 70, 160), "seru")
    c.text(*f(74, 82), "Tembaga (Cu)", 11 * s, (90, 90, 100), "seru")
    c.text(*f(74, 102), "Darah BIRU", 12 * s, (20, 110, 230), "seru")


BENDA = {"hp": hp, "buku": buku, "pensil": pensil, "stik": stik, "bola": bola, "kertas": kertas, "gelas": gelas,
         "payung": payung, "kado": kado, "bunga": bunga, "uang": uang, "laptop": laptop, "weker": weker, "jam": jam_digital,
         "gurita": gurita, "gurita_renang": gurita_renang, "gurita_merayap": gurita_merayap,
         "jantung_diagram": jantung_diagram, "tentakel_neuron": tentakel_neuron,
         "komparasi_darah": komparasi_darah, "tabung_hemosianin": tabung_hemosianin,
         "tabung_hemoglobin": tabung_hemoglobin, "sel_neuron": sel_neuron}


# ----------------------------------------------------------------- ikon komik
def tanda_seru(c, f, s, t, warna=MERAH, **k):
    c.poly(_P(f, [(-14, -50), (14, -50), (9, 14), (-9, 14)]), warna, OW * s, OUT)
    c.ell(*f(0, 34), 10 * s, 10 * s, warna, OW * s, OUT)


def tanya(c, f, s, t, warna=BIRU, **k):
    pts = arc_pts(0, -26, 22, 22, 180, 400, 16)
    c.line(_P(f, pts + [(0, 14)]), OUT, 20 * s)
    c.line(_P(f, pts + [(0, 14)]), warna, 12 * s)
    c.ell(*f(0, 38), 10 * s, 10 * s, warna, OW * s, OUT)


def hati(c, f, s, t, warna=MERAH, **k):
    pts = [(0, 34), (-40, -4), (-36, -30), (-16, -38), (0, -22), (16, -38), (36, -30), (40, -4)]
    c.blob(_P(f, pts), warna, OW * s, OUT, n=6)
    c.ell(*f(-18, -24), 5 * s, 4 * s, (255, 255, 255, 160))


def bintang(c, f, s, t, warna=KUNING, **k):
    pts = []
    for i in range(10):
        r = 40 if i % 2 == 0 else 17
        a = math.radians(-90 + i * 36)
        pts.append((r * math.cos(a), r * math.sin(a)))
    c.poly(_P(f, pts), warna, OW * s, OUT)


def kilau(c, f, s, t, warna=KUNING, **k):
    r = 30 * (1 + 0.15 * math.sin(t * 10))
    pts = [(0, -r), (6, -6), (r, 0), (6, 6), (0, r), (-6, 6), (-r, 0), (-6, -6)]
    c.poly(_P(f, pts), warna, 3 * s, OUT)


def zzz(c, f, s, t, **k):
    for i, (dx, dy, sz) in enumerate(((0, 0, 26), (26, -34, 34), (60, -76, 44))):
        wob = math.sin(t * 3 + i) * 3
        c.text(*f(dx, dy + wob), "Z", sz * s, PUTIH, "seru", stroke=4 * s)


def bohlam(c, f, s, t, **k):
    for i in range(7):
        a = math.radians(-160 + i * 22)
        c.line(_P(f, [(math.cos(a) * 58, math.sin(a) * 58 - 8), (math.cos(a) * 80, math.sin(a) * 80 - 8)]), KUNING_MUDA if False else ORANYE, 5 * s)
    c.ell(*f(0, -8), 36 * s, 36 * s, KUNING_MUDA, OW * s, OUT)
    c.poly(_P(f, [(-16, 22), (16, 22), (12, 42), (-12, 42)]), ABU, OW * s, OUT)
    c.line(_P(f, [(-8, 4), (-4, -12), (4, 4), (8, -12)]), ORANYE, 4 * s)


def not_musik(c, f, s, t, warna=BIRU_TUA, **k):
    c.ell(*f(-8, 24), 14 * s, 10 * s, warna, OW * .8 * s, OUT)
    c.line(_P(f, [(2, 22), (2, -34)]), OUT, 6 * s)
    c.poly(_P(f, [(2, -34), (24, -22), (24, -12), (2, -24)]), OUT)


def keringat(c, f, s, t, **k):
    c.poly(_P(f, [(0, -30), (14, 0), (10, 16), (-10, 16), (-14, 0)]), BIRU_MUDA, OW * .8 * s, OUT)


def centang(c, f, s, t, warna=HIJAU, **k):
    c.ell(*f(0, 0), 34 * s, 34 * s, warna, OW * s, OUT)
    c.line(_P(f, [(-16, 2), (-4, 14), (18, -12)]), PUTIH, 9 * s)


def silang(c, f, s, t, warna=MERAH, **k):
    c.ell(*f(0, 0), 34 * s, 34 * s, warna, OW * s, OUT)
    c.line(_P(f, [(-14, -14), (14, 14)]), PUTIH, 9 * s)
    c.line(_P(f, [(14, -14), (-14, 14)]), PUTIH, 9 * s)


def koin(c, f, s, t, **k):
    c.ell(*f(0, 0), 30 * s, 30 * s, KUNING, OW * s, OUT)
    c.ell(*f(0, 0), 20 * s, 20 * s, None, 3 * s, ORANYE)
    c.text(*f(0, 1), "$" if False else "Rp", 18 * s, ORANYE, "seru")


def debu(c, f, s, t, **k):
    for (dx, dy, r) in ((-18, 0, 14), (0, -8, 18), (20, 0, 14)):
        c.ell(*f(dx, dy), r * s, r * s, (255, 255, 255, 220), 3 * s, OUT)


def gelombang(c, f, s, t, **k):   # garis gerak
    for i in range(3):
        c.line(_P(f, [(0, i * 16 - 16), (-40 - i * 10, i * 16 - 16)]), OUT, 4 * s)


def awan_pikir(c, f, s, t, **k):
    for (dx, dy, r) in ((-30, 10, 26), (0, -4, 34), (34, 8, 28), (8, 22, 26)):
        c.ell(*f(dx, dy), r * s, r * s, PUTIH, OW * s, OUT)
    for (dx, dy, r) in ((-30, 10, 26), (0, -4, 34), (34, 8, 28), (8, 22, 26)):
        c.ell(*f(dx, dy), r * s - OW * s * .5, r * s - OW * s * .5, PUTIH)


def awan(c, f, s, t, **k):
    for (dx, dy, r) in ((-40, 6, 30), (0, -10, 42), (44, 4, 32), (4, 14, 30)):
        c.ell(*f(dx, dy), r * s, r * s, PUTIH, 0)


IKON = {"tanda_seru": tanda_seru, "seru": tanda_seru, "tanya": tanya, "hati": hati, "bintang": bintang, "kilau": kilau,
        "zzz": zzz, "bohlam": bohlam, "ide": bohlam, "not": not_musik, "musik": not_musik, "keringat": keringat,
        "centang": centang, "silang": silang, "koin": koin, "debu": debu, "gerak": gelombang, "awan_pikir": awan_pikir,
        "awan": awan}


def gambar(c, jenis, x, y, s=1.0, rot=0.0, t=0.0, **opsi):
    fn = BENDA.get(jenis) or IKON.get(jenis)
    if fn is None:
        return False
    fn(c, _T(x, y, s, rot), s, t, **opsi)
    return True
