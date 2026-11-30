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


def peta_kamerun(c, f, s, t, **k):
    # Kartu Visual Investigation: Peta Kamerun & Tanggal 21 Agustus 1986
    c.rect(*f(-160, -130), *f(160, 130), (246, 244, 238), OW * s, OUT, r=14 * s)
    c.rect(*f(-148, -118), *f(148, -82), (32, 42, 68), r=8 * s)
    c.text(*f(0, -100), "21 AGUSTUS 1986 · KAMERUN", 14 * s, KUNING, "seru")
    # Siluet peta Afrika / Kamerun sederhana yang terbaca jelas
    c.blob(_P(f, [(-55, -55), (25, -60), (75, -18), (50, 45), (15, 76), (-25, 62), (-65, 10)]), (205, 198, 178), OW * 0.8 * s, OUT, n=5)
    # Wilayah Kamerun disorot
    c.blob(_P(f, [(-15, -15), (20, -20), (30, 18), (5, 35), (-20, 20)]), (235, 175, 85), OW * 0.7 * s, OUT, n=4)
    # Pin lokasi Danau Nyos berdenyut
    puls = 1.0 + 0.25 * math.sin(t * 6.0)
    c.ell(*f(2, -2), 18 * s * puls, 18 * s * puls, (230, 50, 50, 90))
    c.ell(*f(2, -2), 8 * s, 8 * s, (220, 40, 40), 2 * s, OUT)
    c.text(*f(2, -28), "DANAU NYOS", 13 * s, (180, 30, 30), "seru")
    c.text(*f(0, 100), "Afrika Tengah · Kawasan Vulkanik", 13 * s, (50, 58, 74), "seru")


def awan_gas_co2(c, f, s, t, **k):
    # Gumpalan awan gas CO2 padat bergerak menuruni lembah
    for i, (gx, gy, rx, ry) in enumerate([
        (-130, 30, 65, 38), (-55, 15, 80, 46), (30, 28, 85, 44),
        (115, 42, 75, 40), (-15, -15, 70, 38), (70, -5, 65, 36)
    ]):
        drift = math.sin(t * 1.8 + i) * 12
        c.ell(*f(gx + drift, gy), rx * s, ry * s, (215, 236, 245, 200), 2.5 * s, (150, 190, 210))
    c.text(*f(10, 18), "GAS CO2 PEKAT", 14 * s, (25, 65, 95), "seru")


def komparasi_co2_o2(c, f, s, t, **k):
    # Diagram CO2 berat mengendap di bawah, mendorong Oksigen (O2) ke atas
    c.rect(*f(-160, -130), *f(160, 130), (246, 250, 255), OW * s, OUT, r=14 * s)
    c.rect(*f(-148, -118), *f(148, -82), (28, 48, 82), r=8 * s)
    c.text(*f(0, -100), "CO2 MENGGANTIKAN OKSIGEN", 14 * s, KUNING, "seru")
    # Zona atas: O2 terdorong naik
    c.rect(*f(-138, -74), *f(138, 14), (225, 244, 255), r=8 * s)
    for ox in (-75, 0, 75):
        oy = -30 + math.sin(t * 3 + ox) * 8
        c.ell(*f(ox, oy), 20 * s, 20 * s, (80, 190, 255), 2 * s, OUT)
        c.text(*f(ox, oy), "O2", 13 * s, PUTIH, "seru")
    c.text(*f(0, -58), "Oksigen terdorong ke atas", 12 * s, (20, 80, 140), "seru")
    # Zona bawah: CO2 pekat menyelimuti permukaan tanah
    c.rect(*f(-138, 22), *f(138, 118), (200, 214, 224), r=8 * s)
    for cx in (-75, 0, 75):
        cy = 68 + math.sin(t * 2 + cx) * 5
        c.ell(*f(cx, cy), 22 * s, 22 * s, (92, 112, 128), 2 * s, OUT)
        c.text(*f(cx, cy), "CO2", 12 * s, PUTIH, "seru")
    c.text(*f(0, 102), "CO2 berat mengendap di bawah", 12 * s, (30, 40, 52), "seru")


def kartu_korban(c, f, s, t, **k):
    # Kartu arsip angka tragedi 1.700 - 1.800 jiwa
    c.rect(*f(-155, -108), *f(155, 108), (30, 36, 52), OW * s, OUT, r=14 * s)
    c.rect(*f(-142, -96), *f(142, -58), (150, 38, 42), r=8 * s)
    c.text(*f(0, -77), "TRAGEDI DANAU NYOS · 1986", 13 * s, PUTIH, "seru")
    c.text(*f(0, -12), "1.700 – 1.800", 30 * s, KUNING, "seru")
    c.text(*f(0, 36), "KORBAN JIWA", 16 * s, (235, 240, 248), "seru")
    c.text(*f(0, 76), "Keracunan gas CO2 tanpa suara", 12 * s, (185, 200, 220), "seru")


def pipa_degassing(c, f, s, t, **k):
    # Rakit terapung & pipa degassing vertikal melepaskan CO2 secara aman ke udara
    # Rakit di permukaan air
    c.rect(*f(-70, -18), *f(70, 6), (225, 175, 85), OW * s, OUT, r=4 * s)
    # Pipa vertikal ke dasar danau
    c.rect(*f(-12, -55), *f(12, 150), (195, 208, 220), OW * s, OUT)
    # Semburan air & gas CO2 terkontrol menyembur ke atas
    for j in range(6):
        jy = -70 - ((t * 140 + j * 35) % 140)
        jx = math.sin(t * 6 + j) * 14
        jr = (10 + j * 2.5) * s
        c.ell(*f(jx, jy), jr, jr, (225, 248, 255, 210), 2 * s, (140, 200, 235))
    c.text(*f(0, -230), "PIPA DEGASSING", 14 * s, KUNING, "seru")


def simbol_tanpa_suara(c, f, s, t, **k):
    # Tiga kartu tanda silang: Tanpa Perang, Tanpa Kebakaran, Tanpa Ledakan
    items = [(-105, "PERANG", (220, 70, 70)), (0, "API", (235, 130, 45)), (105, "LEDAKAN", (180, 80, 190))]
    for ix, label, col in items:
        c.rect(*f(ix - 45, -52), *f(ix + 45, 52), (248, 248, 252), OW * 0.8 * s, OUT, r=10 * s)
        c.ell(*f(ix, -10), 24 * s, 24 * s, col, 2 * s, OUT)
        # Tanda silang merah tebal
        c.line(_P(f, [(ix - 22, -32), (ix + 22, 12)]), (215, 35, 35), 5 * s, True)
        c.line(_P(f, [(ix + 22, -32), (ix - 22, 12)]), (215, 35, 35), 5 * s, True)
        c.text(*f(ix, 34), label, 10 * s, (40, 45, 60), "seru")


def hewan_ternak_sunyi(c, f, s, t, **k):
    # Ilustrasi hewan ternak tergeletak diam di padang rumput berkabut
    for hx, hy, hs in ((-85, 10, 1.0), (55, 25, 0.85)):
        # Badan sapi/ternak sederhana terbaring diam
        c.ell(*f(hx, hy), 48 * hs * s, 24 * hs * s, (145, 128, 112), OW * 0.8 * s, OUT)
        c.ell(*f(hx + 38 * hs, hy + 8 * hs), 18 * hs * s, 14 * hs * s, (130, 114, 98), OW * 0.8 * s, OUT)
        # Tanda X kecil di mata (tidak bernyawa)
        c.line(_P(f, [(hx + 35 * hs, hy + 4 * hs), (hx + 43 * hs, hy + 12 * hs)]), OUT, 2 * s, True)
        c.line(_P(f, [(hx + 43 * hs, hy + 4 * hs), (hx + 35 * hs, hy + 12 * hs)]), OUT, 2 * s, True)


def botol_soda_analogi(c, f, s, t, **k):
    # Analogi ilmiah: Botol soda bertekanan melepaskan gelembung CO2 ke atas saat terbuka!
    c.rect(*f(-145, -130), *f(145, 130), (245, 250, 255), OW * s, OUT, r=14 * s)
    c.rect(*f(-135, -118), *f(135, -84), (30, 56, 98), r=8 * s)
    c.text(*f(0, -101), "ANALOGI: BOTOL SODA", 13 * s, KUNING, "seru")
    # Botol kaca
    c.poly(_P(f, [(-16, -55), (16, -55), (34, -10), (34, 92), (-34, 92), (-34, -10)]), (215, 242, 255), OW * s, OUT)
    c.poly(_P(f, [(-29, 10), (29, 10), (29, 88), (-29, 88)]), (64, 156, 224))
    # Gelembung CO2 menyembur keluar dari mulut botol
    for j in range(6):
        by = -62 - ((t * 110 + j * 24) % 75)
        bx = math.sin(t * 7 + j) * 18
        c.ell(*f(bx, by), (6 + j) * s, (6 + j) * s, (180, 235, 255), 2 * s, OUT)
    c.text(*f(0, 108), "Tekanan lepas → CO2 menyembur!", 11 * s, (25, 55, 95), "seru")


def limnic_eruption_plume(c, f, s, t, **k):
    # Semburan air & awan gas putih raksasa meletus dari tengah danau
    for j in range(7):
        py = 60 - j * 34 - math.sin(t * 5 + j) * 8
        rx = (28 + j * 18) * s
        ry = (18 + j * 8) * s
        c.ell(*f(math.sin(t * 4 + j) * 10, py), rx, ry, (215, 242, 252, 220), 2.5 * s, (130, 190, 225))
    c.text(*f(0, -170), "LETUSAN LIMNIK!", 16 * s, (220, 45, 45), "seru")


BENDA = {"hp": hp, "buku": buku, "pensil": pensil, "stik": stik, "bola": bola, "kertas": kertas, "gelas": gelas,
         "payung": payung, "kado": kado, "bunga": bunga, "uang": uang, "laptop": laptop, "weker": weker, "jam": jam_digital,
         "peta_kamerun": peta_kamerun, "awan_gas_co2": awan_gas_co2, "komparasi_co2_o2": komparasi_co2_o2,
         "kartu_korban": kartu_korban, "pipa_degassing": pipa_degassing,
         "simbol_tanpa_suara": simbol_tanpa_suara, "hewan_ternak_sunyi": hewan_ternak_sunyi,
         "botol_soda_analogi": botol_soda_analogi, "limnic_eruption_plume": limnic_eruption_plume}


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
