#!/usr/bin/env python3
"""Arranque de One-Piecemon: aviso inicial, intro y pantalla de título.

Genera:
  graphics/intro/copyright.png/.bin           aviso inicial (sustituye al copyright)
  graphics/onepiece/arranque/amanecer.png/.bin  intro 1: amanecer en el East Blue (240x224, se recorre)
  graphics/onepiece/arranque/bandera.png/.bin   intro 2: la bandera del Sombrero de Paja
  graphics/onepiece/arranque/titulo.png/.bin, titulo_barco.bin   título animado (fondo + capa del barco)
  graphics/onepiece/arranque/titulo_sombrero.png, titulo_gaviota.png  sprites del título
  include/op_arranque.h                          índices de paleta animados (olas, PULSA START)
"""
import os, sys, math
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pixel as P

ROOT = P.ROOT
OUT = os.path.join(ROOT, "graphics/onepiece/arranque")
os.makedirs(OUT, exist_ok=True)

# ------------------------------------------------------------------ colores
NEGRO = (8, 8, 16)
BLANCO = (248, 248, 248)
CONTORNO = (48, 32, 24)

# olas animadas: 4 tonos que el juego rota (el primero es el brillante)
OLAS_DIA = [(184, 224, 248), (88, 152, 216), (80, 144, 208), (72, 128, 208)]
OLAS_ALBA = [(248, 200, 136), (48, 88, 160), (40, 80, 152), (40, 72, 144)]
# PULSA START: tinta y sombra (el juego las apaga y enciende)
START_TINTA = (240, 248, 224)
START_SOMBRA = (64, 48, 40)


def olas(img, x0, y0, x1, y1, base, tonos, densidad=7, semilla=1):
    """Mar: color base y rayitas de ola con los 4 tonos animables."""
    import random
    r = random.Random(semilla)
    px = img.load()
    for y in range(y0, y1):
        for x in range(x0, x1):
            px[x, y] = base[min(len(base) - 1, (y - y0) * len(base) // (y1 - y0))]
    filas = range(y0 + 2, y1, 3)
    for y in filas:
        prof = (y - y0) / max(1, (y1 - y0))
        largo = 2 + int(prof * 7)
        x = r.randrange(0, densidad * 2)
        while x < x1:
            fase = r.randrange(4)
            for k in range(largo):
                if x0 <= x + k < x1:
                    px[x + k, y] = tonos[(fase + k // 3) % 4]
            x += largo + r.randrange(densidad, densidad * 3)


def nube(img, cx, cy, escala, luz, medio, sombra):
    bolas = [(-18, 2, 10), (-8, -4, 12), (4, -7, 13), (16, -2, 11), (25, 3, 8), (-25, 5, 6)]
    for dx, dy, r in bolas:
        P.elipse(img, cx + dx * escala, cy + dy * escala + 2, r * escala, r * escala * 0.8, sombra)
    for dx, dy, r in bolas:
        P.elipse(img, cx + dx * escala, cy + dy * escala, r * escala, r * escala * 0.75, medio)
    for dx, dy, r in bolas:
        P.elipse(img, cx + dx * escala - 2, cy + dy * escala - 2, r * escala * 0.7, r * escala * 0.5, luz)
    P.poligono(img, [(cx - 30 * escala, cy + 6 * escala), (cx + 32 * escala, cy + 6 * escala),
                     (cx + 32 * escala, cy + 9 * escala), (cx - 30 * escala, cy + 9 * escala)], sombra)


def gaviota(img, x, y, c):
    px = img.load()
    for dx, dy in [(-3, -1), (-2, -1), (-1, 0), (0, 1), (1, 0), (2, -1), (3, -1)]:
        if 0 <= x + dx < img.width and 0 <= y + dy < img.height:
            px[x + dx, y + dy] = c


# ------------------------------------------------------------------ calavera del Sombrero de Paja
def calavera(img, cx, cy, s=1.0, hueso=(240, 236, 224), hueso_s=(184, 176, 160), ojos=NEGRO,
             paja=(248, 208, 88), paja_s=(200, 152, 48), cinta=(208, 40, 40), cont=NEGRO, huesos=True):
    """Calavera con sombrero de paja y tibias cruzadas, centrada en (cx, cy)."""
    def E(x, y, rx, ry, c):
        P.elipse(img, cx + x * s, cy + y * s, rx * s, ry * s, c)

    def POL(pts, c):
        P.poligono(img, [(cx + x * s, cy + y * s) for x, y in pts], c)

    if huesos:
        for sg in (1, -1):
            # tibia en diagonal con contorno
            for grosor, c in ((7, cont), (5, hueso)):
                P.linea(img, [(cx - 44 * s * sg, cy - 6 * s), (cx + 44 * s * sg, cy + 40 * s)], c, int(grosor * s))
            for ex, ey in ((-44, -6), (44, 40)):
                for c, r in ((cont, 6.5), (hueso, 5)):
                    E(ex * sg - 3, ey - 3, r, r, c)
                    E(ex * sg + 3, ey + 3, r, r, c)
    # cráneo
    E(0, 6, 31, 28, cont)
    E(0, 5, 29, 26, hueso)
    E(8, 12, 18, 16, hueso_s)
    E(2, 6, 24, 22, hueso)
    # mandíbula
    POL([(-17, 26), (17, 26), (15, 42), (-15, 42)], cont)
    POL([(-15, 26), (15, 26), (13, 40), (-13, 40)], hueso)
    for tx in range(-11, 13, 6):
        POL([(tx, 33), (tx + 1, 33), (tx + 1, 40), (tx, 40)], cont)
    POL([(-13, 33), (13, 33), (13, 34), (-13, 34)], cont)
    # ojos y nariz
    E(-11, 12, 8, 9, ojos)
    E(11, 12, 8, 9, ojos)
    POL([(0, 20), (-4, 27), (4, 27)], ojos)
    # sombrero de paja
    E(0, -12, 46, 10, cont)
    E(0, -13, 44, 8, paja)
    E(0, -11, 40, 5, paja_s)
    E(0, -13, 38, 5, paja)
    E(0, -22, 25, 17, cont)
    E(0, -23, 23, 15, paja)
    POL([(-23, -23), (23, -23), (23, -13), (-23, -13)], paja)
    POL([(-24, -20), (24, -20), (24, -13), (-24, -13)], cont)
    POL([(-23, -19), (23, -19), (23, -14), (-23, -14)], cinta)
    E(-8, -31, 9, 4, (255, 240, 160))
    E(0, -13, 38, 5, paja)
    POL([(-23, -19), (23, -19), (23, -14), (-23, -14)], cinta)
    # rayado de la paja
    px = img.load()
    for ang in range(-40, 41, 6):
        x = int(cx + ang * s)
        for y in range(int(cy - 15 * s), int(cy - 9 * s)):
            if 0 <= x < img.width and px[x, y] == paja:
                px[x, y] = paja_s


# ------------------------------------------------------------------ Going Merry
def merry(img, ox, oy, s=1.0, luz=None):
    """Caravela con cabeza de oveja, mirando a la izquierda. Caja ~96x80."""
    MAD = (216, 168, 96)
    MAD_S = (160, 112, 64)
    MAD_O = (104, 64, 40)
    VELA = (248, 248, 240)
    VELA_S = (208, 208, 216)
    OVEJA = (248, 240, 216)
    OVEJA_S = (200, 184, 160)
    C = (40, 24, 24)

    def POL(pts, c):
        P.poligono(img, [(ox + x * s, oy + y * s) for x, y in pts], c)

    def L(pts, c, w=1):
        P.linea(img, [(ox + x * s, oy + y * s) for x, y in pts], c, w)

    def E(x, y, rx, ry, c):
        P.elipse(img, ox + x * s, oy + y * s, rx * s, ry * s, c)

    # jarcia (detrás)
    L([(52, 2), (6, 46)], (120, 96, 80))
    L([(52, 2), (90, 34)], (120, 96, 80))
    L([(52, 22), (12, 48)], (120, 96, 80))
    # bauprés
    L([(16, 50), (-8, 38)], MAD_O, max(1, int(2 * s)))
    # mástil
    POL([(50, 0), (54, 0), (54, 58), (50, 58)], C)
    POL([(51, 0), (53, 0), (53, 58), (51, 58)], MAD_S)
    # vela mayor (abombada)
    POL([(30, 10), (74, 10), (78, 24), (76, 40), (28, 40), (26, 24)], C)
    POL([(31, 11), (73, 11), (76, 24), (74, 39), (30, 39), (28, 24)], VELA)
    POL([(58, 12), (73, 11), (76, 24), (74, 39), (60, 39)], VELA_S)
    POL([(29, 8), (76, 8), (76, 11), (29, 11)], MAD_O)
    # calavera en la vela
    calavera(img, ox + 50 * s, oy + 27 * s, s * 0.22, hueso=(64, 56, 56), hueso_s=(64, 56, 56), ojos=VELA,
             paja=(64, 56, 56), paja_s=(64, 56, 56), cinta=(64, 56, 56), cont=(64, 56, 56))
    # bandera
    POL([(54, 0), (70, 1), (68, 5), (70, 9), (54, 8)], (24, 24, 32))
    E(61, 4, 2.2, 2.2, BLANCO)
    # casco
    casco = [(10, 52), (22, 50), (70, 49), (88, 40), (92, 44), (88, 58), (76, 68), (26, 68), (14, 62)]
    POL(casco, C)
    POL([(12, 53), (22, 51), (70, 50), (87, 42), (90, 45), (86, 57), (75, 66), (27, 66), (15, 61)], MAD)
    POL([(15, 61), (86, 57), (75, 66), (27, 66)], MAD_S)
    L([(14, 56), (88, 50)], MAD_O)
    # barandilla blanca
    L([(14, 49), (70, 46), (88, 38)], C, max(1, int(2 * s)))
    for xx in range(18, 70, 6):
        L([(xx, 49 - (xx - 14) * 3 / 56), (xx, 51 - (xx - 14) * 3 / 56)], BLANCO)
    # popa: camarote
    POL([(72, 30), (90, 30), (92, 44), (72, 47)], C)
    POL([(73, 31), (89, 31), (90, 43), (73, 45)], MAD)
    POL([(77, 34), (82, 34), (82, 39), (77, 39)], (96, 152, 208))
    POL([(70, 28), (92, 28), (92, 31), (70, 31)], MAD_O)
    # cabeza de oveja
    E(9, 45, 9, 9, C)
    E(9, 45, 8, 8, OVEJA)
    for dx, dy in ((-4, -5), (4, -6), (-6, 1), (-2, 6)):
        E(9 + dx, 45 + dy, 3.2, 3.2, OVEJA_S)
        E(9 + dx - 0.5, 45 + dy - 0.5, 2.2, 2.2, OVEJA)
    E(2, 47, 5, 4, C)
    E(2, 47, 4, 3, OVEJA)
    E(3, 45, 1, 1, C)
    # cuernos en espiral
    E(14, 40, 4, 4, (176, 144, 104))
    E(14, 40, 2, 2, (136, 104, 72))


# ------------------------------------------------------------------ 1) aviso inicial (4bpp)
def aviso():
    img = Image.new("RGB", (240, 160), NEGRO)
    calavera(img, 120, 52, 0.42, hueso=(232, 228, 216), hueso_s=(168, 160, 152),
             paja=(232, 192, 80), paja_s=(176, 136, 48), cinta=(200, 48, 48), cont=NEGRO)
    gris = (176, 176, 184)
    som = (56, 56, 64)
    P.texto(img, 120, 82, "ONE-PIECEMON", (248, 216, 96), (96, 64, 24), centrado=True)
    P.texto(img, 120, 100, "Juego fan sin ánimo de lucro.", gris, som, centrado=True)
    P.texto(img, 120, 116, "ONE PIECE (C) Eiichiro Oda,", gris, som, centrado=True)
    P.texto(img, 120, 130, "Shueisha y Toei Animation.", gris, som, centrado=True)
    n = P.guardar_4bpp_dedup(img, os.path.join(ROOT, "graphics/intro/copyright.png"),
                             os.path.join(ROOT, "graphics/intro/copyright.bin"), fondo=NEGRO)
    img.save(os.path.join(OUT, "prev_aviso.png"))
    print("aviso:", n, "baldosas")


# ------------------------------------------------------------------ 2) amanecer en el East Blue (240x224)
def amanecer():
    W, H = 240, 224
    HOR = 150
    img = Image.new("RGB", (W, H))
    cielo = [(24, 24, 72), (40, 40, 104), (64, 56, 128), (104, 72, 144), (160, 88, 136),
             (216, 112, 112), (240, 152, 96), (248, 192, 112)]
    P.degradado_v(img, 0, 0, W, HOR, cielo)
    # estrellas en lo alto
    import random
    r = random.Random(4)
    px = img.load()
    for _ in range(40):
        x, y = r.randrange(W), r.randrange(0, 50)
        px[x, y] = (200, 200, 232) if r.random() < 0.7 else (248, 248, 248)
    # sol
    P.elipse(img, 120, HOR, 34, 34, (248, 176, 104))
    P.elipse(img, 120, HOR, 28, 28, (248, 216, 128))
    P.elipse(img, 120, HOR, 22, 22, (255, 240, 184))
    # nubes iluminadas desde abajo
    for cx, cy, e in ((48, 92, 0.9), (190, 78, 1.0), (150, 112, 0.6), (30, 124, 0.5), (220, 120, 0.55)):
        nube(img, cx, cy, e, (248, 184, 152), (200, 120, 144), (120, 72, 128))
    # isla lejana a la izquierda (siluetas)
    P.poligono(img, [(0, HOR), (0, HOR - 10), (14, HOR - 16), (30, HOR - 14), (46, HOR - 6), (58, HOR)], (72, 48, 96))
    P.poligono(img, [(200, HOR), (214, HOR - 5), (228, HOR - 7), (240, HOR - 4), (240, HOR)], (88, 56, 104))
    # mar
    olas(img, 0, HOR, W, H, [(56, 72, 144), (48, 64, 136), (40, 56, 128), (32, 48, 112), (24, 40, 96)],
         OLAS_ALBA, densidad=6, semilla=3)
    # reflejo del sol
    for y in range(HOR, H, 2):
        ancho = max(2, 30 - (y - HOR) // 3)
        for x in range(120 - ancho, 120 + ancho):
            if (x + y) % 3 != 0:
                px[x, y] = (248, 216, 128) if y < HOR + 30 else (240, 176, 104)
    # barquito de Luffy en el horizonte
    bx, by = 70, HOR + 6
    P.poligono(img, [(bx - 8, by), (bx + 8, by), (bx + 5, by + 4), (bx - 5, by + 4)], (40, 24, 40))
    P.linea(img, [(bx, by), (bx, by - 14)], (40, 24, 40))
    P.poligono(img, [(bx + 1, by - 13), (bx + 9, by - 6), (bx + 1, by - 3)], (64, 40, 64))
    # gaviotas
    for gx, gy in ((150, 60), (162, 54), (174, 66), (60, 40)):
        gaviota(img, gx, gy, (32, 24, 56))
    P.guardar_8bpp(img, os.path.join(OUT, "amanecer.png"), os.path.join(OUT, "amanecer.bin"),
                   paleta_fija=OLAS_ALBA, fondo=NEGRO)
    img.save(os.path.join(OUT, "prev_amanecer.png"))


# ------------------------------------------------------------------ 3) bandera
def bandera():
    W, H = 240, 160
    img = Image.new("RGB", (W, H), NEGRO)
    # tela negra ondeando: franjas de sombra
    px = img.load()
    for y in range(H):
        for x in range(W):
            o = math.sin((x + y * 0.4) / 18.0)
            px[x, y] = (40, 36, 44) if o > 0.55 else ((28, 24, 32) if o > -0.2 else (16, 14, 22))
    calavera(img, 120, 56, 0.95, hueso=(248, 244, 232), hueso_s=(192, 184, 168),
             paja=(248, 208, 88), paja_s=(200, 152, 48), cinta=(216, 40, 40), cont=NEGRO, ojos=(16, 14, 22))
    for i, linea in enumerate(("¡LA GRAN ERA", "DE LOS PIRATAS!")):
        P.texto_grande(img, 120, 108 + i * 24, linea, 18, None, (96, 24, 16), grosor=2,
                       degradado=[(255, 240, 136), (248, 200, 72), (232, 152, 40)], sombra=NEGRO)
    P.guardar_8bpp(img, os.path.join(OUT, "bandera.png"), os.path.join(OUT, "bandera.bin"), fondo=NEGRO)
    img.save(os.path.join(OUT, "prev_bandera.png"))


# ------------------------------------------------------------------ 4) título
def titulo():
    """Título animado en dos capas de 8bpp que comparten paleta:
    BG0 = cielo, isla, mar y logo; BG1 = el Going Merry (entra navegando y se mece).
    Además, sprites: el sombrero de paja que vuela con el viento y gaviotas."""
    W, H = 240, 160
    HOR = 112
    img = Image.new("RGB", (W, H))
    P.degradado_v(img, 0, 0, W, HOR, [(56, 112, 216), (80, 144, 232), (112, 176, 240), (160, 208, 248), (200, 232, 248)])
    for cx, cy, e in ((40, 70, 1.0), (200, 46, 0.8), (130, 92, 0.7), (230, 96, 0.6), (10, 100, 0.6)):
        nube(img, cx, cy, e, (255, 255, 255), (232, 240, 248), (176, 200, 232))
    # isla a la izquierda con palmera
    P.poligono(img, [(0, HOR), (0, HOR - 14), (10, HOR - 20), (28, HOR - 22), (44, HOR - 16), (58, HOR - 6), (66, HOR)], (88, 152, 88))
    P.poligono(img, [(0, HOR), (0, HOR - 6), (30, HOR - 8), (60, HOR - 3), (66, HOR)], (232, 208, 144))
    P.linea(img, [(22, HOR - 20), (25, HOR - 40)], (120, 80, 48), 2)
    for dx, dy in ((-12, 4), (12, 3), (-8, -4), (10, -5), (0, -6)):
        P.linea(img, [(25, HOR - 40), (25 + dx, HOR - 40 + dy + 4)], (56, 120, 56), 2)
    olas(img, 0, HOR, W, H, [(72, 136, 200), (64, 120, 192), (56, 104, 176), (48, 88, 160)],
         OLAS_DIA, densidad=7, semilla=8)
    # logo
    P.texto_grande(img, 104, 4, "ONE PIECE", 34, None, (24, 40, 104), grosor=3, fuente="DejaVuSans-Bold.ttf",
                   degradado=[(255, 248, 168), (255, 224, 72), (248, 176, 40), (232, 128, 24)], sombra=(16, 16, 48))
    P.texto_grande(img, 150, 46, "-MON", 22, None, (104, 16, 16), grosor=2, fuente="DejaVuSans-Bold.ttf",
                   degradado=[(255, 152, 136), (232, 64, 48), (176, 32, 32)], sombra=(16, 16, 48))
    calavera(img, 36, 60, 0.28, hueso=(248, 244, 232), hueso_s=(192, 184, 168), paja=(248, 208, 88),
             paja_s=(200, 152, 48), cinta=(216, 40, 40), cont=(16, 16, 48))
    # PULSA START (con colores propios para parpadear)
    P.texto(img, 120, 140, "PULSA START", START_TINTA, START_SOMBRA, centrado=True)
    fondo = img.convert("RGBA")

    # Going Merry en su propia capa (transparente alrededor), un poco más bajo
    # para no tapar el logo
    barco = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    merry(barco, 128, BARCO_Y, 1.15)
    for x in range(140, 232, 3):                 # espuma en el casco
        barco.putpixel((x, BARCO_Y + 78 + (x // 3) % 2), (240, 248, 248, 255))
    # el barco tapa el mar de debajo: no hace falta, el fondo ya tiene mar entero
    n = P.guardar_8bpp_capas([fondo, barco], os.path.join(OUT, "titulo.png"),
                             [os.path.join(OUT, "titulo.bin"), os.path.join(OUT, "titulo_barco.bin")],
                             paleta_fija=OLAS_DIA + [START_TINTA, START_SOMBRA], fondo=NEGRO, anchos=[32, 64])
    prev = fondo.copy(); prev.alpha_composite(barco)
    prev.convert("RGB").save(os.path.join(OUT, "prev_titulo.png"))
    print("titulo:", n, "baldosas de 8bpp (max 928)")
    sprites_titulo()


BARCO_Y = 60


def sprites_titulo():
    """Sombrero de paja (32x32) y gaviota (16x16, 2 fotogramas) para el título."""
    TR = (0, 160, 160)
    # sombrero visto un poco desde arriba
    h = Image.new("RGB", (32, 32), TR)
    PAJA, PAJA_S, PAJA_L, CINTA, CINTA_S, C = (248, 208, 88), (200, 152, 48), (255, 240, 160), (216, 40, 40), (152, 24, 32), (72, 48, 24)
    P.elipse(h, 16, 20, 15, 6, C)                   # ala: contorno, sombra en el borde de abajo
    P.elipse(h, 16, 20, 14, 5, PAJA_S)
    P.elipse(h, 16, 19, 14, 5, PAJA)
    P.elipse(h, 16, 13, 8, 8, C)
    P.elipse(h, 16, 13, 7, 7, PAJA)
    P.poligono(h, [(8, 14), (24, 14), (24, 22), (8, 22)], PAJA)   # borra el arco de abajo de la copa
    P.poligono(h, [(8, 15), (24, 15), (24, 18), (8, 18)], CINTA)
    P.poligono(h, [(8, 17), (24, 17), (24, 18), (8, 18)], CINTA_S)
    P.elipse(h, 12, 9, 2, 1, PAJA_L)                # brillo en la copa
    P.linea(h, [(5, 17), (7, 16)], PAJA_L)          # brillo en el ala
    guardar_sprite(h, TR, "titulo_sombrero.png")
    # gaviota: alas arriba / alas abajo
    g = Image.new("RGB", (16, 32), TR)
    B, G, PICO, C = (248, 248, 248), (160, 168, 184), (248, 176, 48), (56, 56, 72)
    for f, alas in ((0, [(1, 4), (5, 7), (8, 8), (11, 7), (15, 4)]), (1, [(1, 10), (5, 8), (8, 8), (11, 8), (15, 10)])):
        oy = f * 16
        P.linea(g, [(x, y + oy) for x, y in alas], C, 2)
        P.linea(g, [(x, y + oy - 1) for x, y in alas], B, 1)
        P.elipse(g, 8, 9 + oy, 2, 1.5, B)
        g.putpixel((7, 9 + oy), G)
        g.putpixel((10, 9 + oy), PICO)
    guardar_sprite(g, TR, "titulo_gaviota.png")


def guardar_sprite(img, transparente, nombre):
    pal, datos = P.a_indices(img, None, 16, transparente)
    out = Image.new("P", img.size)
    out.putdata([v for fila in datos for v in fila])
    flat = [v for c in pal for v in c]
    out.putpalette(flat + [0] * (768 - len(flat)))
    out.save(os.path.join(OUT, nombre), bitmap_format="png", optimize=False)


# ------------------------------------------------------------------ 5) fondo del menú principal
def menu_fondo():
    """Mapa del tesoro en pergamino (4bpp, paleta 1 del fondo BG1 del menú)."""
    import random
    W, H = 240, 160
    PERG = (232, 208, 160)
    PERG_O = (216, 188, 136)
    QUEM = [(200, 160, 104), (168, 120, 72), (120, 80, 48), (64, 40, 24)]
    TINTA = (104, 72, 48)
    TINTA_C = (160, 120, 80)
    MAR = (208, 200, 168)
    VERDE = (168, 168, 104)
    ROJO = (200, 48, 40)
    img = Image.new("RGB", (W, H), PERG)
    px = img.load()
    # textura periódica (16 px) para que las baldosas se repitan
    for y in range(H):
        for x in range(W):
            if ((x % 16) * 7 + (y % 16) * 3) % 17 == 0:
                px[x, y] = PERG_O
    # mar con rayado suave en la mitad de abajo
    for y in range(H):
        for x in range(W):
            if y % 4 == 0 and (x // 4 + y // 4) % 2 == 0 and px[x, y] == PERG:
                px[x, y] = MAR
    # islas
    r = random.Random(2)
    def isla(cx, cy, rx, ry, nombre=None):
        pts = []
        for k in range(18):
            a = k / 18 * 6.283
            f = 0.75 + r.random() * 0.4
            pts.append((cx + math.cos(a) * rx * f, cy + math.sin(a) * ry * f))
        P.poligono(img, pts, VERDE)
        P.linea(img, pts + [pts[0]], TINTA)
        if nombre:
            P.texto(img, cx, cy + ry + 2, nombre, TINTA, None, centrado=True)
    isla(44, 52, 22, 14, "FOOSHA")
    isla(120, 100, 14, 9)
    isla(176, 40, 18, 11)
    isla(214, 84, 10, 7)
    isla(84, 128, 9, 6)
    # ruta punteada y la X del tesoro
    ruta = [(56, 66), (78, 84), (104, 96), (140, 92), (168, 70), (186, 56)]
    for (a, b) in zip(ruta, ruta[1:]):
        n = int(math.hypot(b[0] - a[0], b[1] - a[1]))
        for i in range(0, n, 4):
            x = a[0] + (b[0] - a[0]) * i / n
            y = a[1] + (b[1] - a[1]) * i / n
            P.elipse(img, x, y, 0.8, 0.8, ROJO)
    P.linea(img, [(181, 30), (191, 40)], ROJO, 2)
    P.linea(img, [(191, 30), (181, 40)], ROJO, 2)
    # rosa de los vientos
    cx, cy = 206, 134
    P.elipse(img, cx, cy, 15, 15, TINTA_C)
    P.elipse(img, cx, cy, 13, 13, PERG)
    for a, largo, c in ((0, 17, TINTA), (90, 17, TINTA), (180, 17, TINTA), (270, 17, ROJO), (45, 9, TINTA_C), (135, 9, TINTA_C), (225, 9, TINTA_C), (315, 9, TINTA_C)):
        ra = math.radians(a)
        punta = (cx + math.cos(ra) * largo, cy + math.sin(ra) * largo)
        lado1 = (cx + math.cos(ra + 1.57) * 3, cy + math.sin(ra + 1.57) * 3)
        lado2 = (cx + math.cos(ra - 1.57) * 3, cy + math.sin(ra - 1.57) * 3)
        P.poligono(img, [punta, lado1, (cx, cy), lado2], c)
    P.texto(img, cx - 2, cy - 31, "N", TINTA, None)
    # barquito
    bx, by = 140, 120
    P.poligono(img, [(bx - 8, by), (bx + 8, by), (bx + 5, by + 4), (bx - 5, by + 4)], TINTA)
    P.linea(img, [(bx, by), (bx, by - 12)], TINTA)
    P.poligono(img, [(bx + 1, by - 11), (bx + 8, by - 5), (bx + 1, by - 2)], TINTA_C)
    # título del mapa
    P.texto(img, 120, 8, "EAST BLUE", TINTA, TINTA_C, centrado=True)
    # bordes quemados e irregulares
    for y in range(H):
        for x in range(W):
            d = min(x, y, W - 1 - x, H - 1 - y)
            ruido = (math.sin(x * 0.31) + math.sin(y * 0.27) + math.sin((x + y) * 0.13)) * 1.6
            v = d - 2 - ruido
            if v < 0:
                px[x, y] = QUEM[3]
            elif v < 1.5:
                px[x, y] = QUEM[2]
            elif v < 3:
                px[x, y] = QUEM[1]
            elif v < 5 and (x + y) % 2 == 0:
                px[x, y] = QUEM[0]
    n = P.guardar_4bpp_dedup(img, os.path.join(OUT, "menu_fondo.png"), os.path.join(OUT, "menu_fondo.bin"),
                             fondo=QUEM[3], paleta=1)
    img.save(os.path.join(OUT, "prev_menu.png"))
    print("menu_fondo:", n, "baldosas (max 448)")


def cabecera():
    """Índices de paleta que anima el código (fijados en guardar_8bpp: 0 = fondo)."""
    open(os.path.join(ROOT, "include/op_arranque.h"), "w").write(
        "#ifndef GUARD_OP_ARRANQUE_H\n#define GUARD_OP_ARRANQUE_H\n\n"
        "// Generado por op_tools/sprites/arranque.py\n"
        "#define OP_PAL_OLAS        1   // 4 colores de ola (1-4) que se rotan\n"
        "#define OP_PAL_START_TINTA 5   // \"PULSA START\" (solo en el título)\n"
        "#define OP_PAL_START_SOMBRA 6\n\n"
        "void CB2_OP_Intro(void);\nvoid CB2_OP_InitTitleScreen(void);\n\n#endif\n")


if __name__ == "__main__":
    aviso()
    amanecer()
    bandera()
    titulo()
    menu_fondo()
    cabecera()
    print("ok")
