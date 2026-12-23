#!/usr/bin/env python3
"""Personajes de la Fase 2 (Isla de Alvida y Shells Town) en el mapa, como muñecos de Pokémon
Esmeralda repintados a partir de las láminas del usuario (op_tools/sprites/referencias/):
koby_mapa, helmeppo_mapa, morgan_mapa, alvida_mapa, zoro_mapa, nami_mapa, alvida_tripulacion,
marines_shells y shells_habitantes_soro.

Cada uno parte del muñeco de Esmeralda que más se le parece (9 fotogramas de 16x32) y se repinta
por zonas: en cada zona (filas contadas desde la primera fila con dibujo) los colores de la base
se cambian por una rampa nueva (claro, medio, oscuro, contorno) según lo claros que eran, así se
conserva el sombreado de Esmeralda. La piel (índices 1-4) no se toca salvo que se pida.
Encima se pintan los detalles de la lámina: gafas, gorras y pañuelos, capa con charreteras,
katanas, hacha, maza, bastón, melena larga, auras...

Todos salen en un lienzo de 32x32 (la figura en x 8..23) para que quepan capas, armas y auras:
graphics/object_events/pics/onepiece/<archivo>.png y palettes/onepiece/<archivo>.pal.
Lo da de alta registrar_formas_mapa.py.
Uso: fase2_monigotes.py [--preview salida.png] [nombre ...]
"""
import os, sys
import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PEOPLE = os.path.join(RAIZ, "graphics/object_events/pics/people")
PICS = os.path.join(RAIZ, "graphics/object_events/pics/onepiece")
PALS = os.path.join(RAIZ, "graphics/object_events/palettes/onepiece")
TRANSP = (115, 197, 164)
VISTA = {0: "frente", 1: "espalda", 2: "lado", 3: "frente", 4: "frente",
         5: "espalda", 6: "espalda", 7: "lado", 8: "lado"}
PIEL = {1, 2, 3, 4}


def osc(c, k=0.55):
    return tuple(int(v * k) for v in c)


def rampa(*cols):
    """(claro, medio, oscuro[, contorno])"""
    cols = list(cols)
    if len(cols) == 3:
        cols.append(osc(cols[2]))
    return tuple(tuple(c) for c in cols)


# --- rampas que se repiten (colores de las láminas) ---
BLANCO = rampa((248, 248, 248), (216, 220, 232), (160, 168, 192), (72, 76, 100))
BLANCO_CAPA = rampa((255, 255, 255), (232, 226, 216), (201, 193, 177), (88, 84, 96))
MARINO = rampa((64, 88, 160), (42, 60, 109), (28, 39, 80), (14, 20, 40))
AZUL_PANT = rampa((80, 112, 184), (56, 80, 152), (40, 56, 112), (20, 28, 64))
AZUL_PANUELO = rampa((88, 128, 232), (48, 88, 200), (32, 56, 144), (16, 28, 80))
NEGRO = rampa((88, 88, 96), (56, 56, 64), (32, 32, 40), (12, 12, 16))
MARRON = rampa((160, 112, 72), (120, 80, 48), (80, 52, 32), (40, 24, 16))
ROSA_PELO = rampa((255, 200, 224), (248, 152, 192), (208, 96, 144), (120, 48, 88))
RUBIO = rampa((248, 228, 112), (232, 196, 64), (176, 136, 32), (96, 64, 16))
CASTANO = rampa((176, 120, 72), (136, 88, 48), (96, 56, 32), (48, 28, 16))
VERDE_ZORO = rampa((120, 216, 96), (72, 176, 64), (40, 120, 48), (20, 64, 24))
NARANJA_PELO = rampa((255, 168, 72), (240, 120, 40), (192, 80, 24), (104, 40, 16))
MORADO = rampa((176, 128, 216), (128, 80, 176), (88, 48, 128), (44, 24, 64))
ORO = rampa((255, 232, 104), (232, 184, 48), (184, 134, 50), (96, 64, 16))
GRIS = rampa((200, 200, 208), (160, 160, 176), (112, 112, 128), (56, 56, 64))
METAL = rampa((216, 224, 240), (167, 178, 201), (126, 134, 150), (60, 64, 76))
ROJO = rampa((240, 88, 80), (200, 48, 56), (136, 24, 40), (72, 12, 20))
CREMA = rampa((248, 240, 216), (224, 208, 168), (176, 152, 112), (96, 76, 48))
VERDE = rampa((120, 192, 96), (80, 152, 64), (48, 104, 40), (24, 56, 20))
ROSA_PANUELO = rampa((255, 176, 216), (240, 112, 168), (192, 64, 120), (104, 32, 64))
AMARILLO = rampa((255, 224, 96), (240, 192, 48), (192, 136, 24), (104, 72, 12))
GRANATE = rampa((192, 72, 88), (152, 48, 64), (104, 28, 44), (56, 14, 24))
LAVANDA = rampa((232, 224, 248), (200, 192, 232), (152, 144, 192), (80, 72, 112))
VAQUERO = rampa((96, 144, 208), (64, 112, 176), (40, 76, 128), (20, 38, 64))
NEGRO_PELO = rampa((72, 64, 80), (44, 40, 52), (24, 20, 28), (8, 8, 12))
BLANCO_SUCIO = rampa((240, 236, 224), (208, 200, 184), (160, 148, 128), (80, 72, 60))


# --------------------------------------------------------------------- base y zonas
def base(nombre):
    im = Image.open(os.path.join(PEOPLE, nombre + ".png"))
    a = np.array(im)
    p = im.getpalette()[:48]
    pal = [tuple(p[i:i + 3]) for i in range(0, 48, 3)]
    return [a[:, f * 16:(f + 1) * 16].copy() for f in range(9)], pal


def lum(c):
    return 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]


def nivel(c):
    L = lum(c)
    return 0 if L >= 175 else 1 if L >= 110 else 2 if L >= 58 else 3


def repintar(fr, pal, zonas, vista):
    """Frame indexado de 16x32 -> RGBA 32x32 con las zonas repintadas."""
    top = int(np.nonzero(fr.any(axis=1))[0].min())
    rgba = np.zeros((32, 32, 4), np.uint8)
    hecho = np.zeros((32, 16), bool)
    for y in range(32):
        for x in range(16):
            v = fr[y, x]
            if v:
                rgba[y, x + 8] = list(pal[v]) + [255]
    for z in zonas:
        y0, y1, r = z[0], z[1], z[2]
        o = z[3] if len(z) > 3 else {}
        if "vistas" in o and vista not in o["vistas"]:
            continue
        for y in range(top + y0, min(32, top + y1 + 1)):
            for x in range(16):
                v = fr[y, x]
                if not v or hecho[y, x]:
                    continue
                if "solo" in o and v not in o["solo"]:
                    continue
                if v in PIEL and not o.get("piel") and "solo" not in o:
                    continue
                if "x" in o:
                    xa, xb = o["x"]
                    xx = 15 - x if (vista == "lado" and o.get("espejo")) else x
                    if not (xa <= xx <= xb):
                        continue
                n = nivel(pal[v])
                if n == 3 and "relleno" in o and 0 < y < 31 and 0 < x < 15 and \
                        fr[y - 1, x] and fr[y + 1, x] and fr[y, x - 1] and fr[y, x + 1]:
                    n = o["relleno"]
                if n < 3 and o.get("desplaza"):
                    n = max(0, min(2, n + o["desplaza"]))
                pat = o.get("patron")
                ry = y - top
                if pat and n < 3:
                    if pat == "rayas":                      # rayas horizontales
                        n = 0 if ry % 2 == 0 else 1
                    elif pat == "rayas2":
                        n = 0 if (ry // 2) % 2 == 0 else 2
                    elif pat == "lunares":
                        n = 0 if (x + ry * 2) % 4 == 0 else 1
                    elif pat == "cuadros":
                        n = 0 if ((x // 2) + (ry // 2)) % 2 == 0 else 1
                    elif pat == "plano":
                        n = 1 if n < 2 else 2
                    elif pat == "claro":
                        n = 0 if n < 2 else 1
                rgba[y, x + 8, :3] = r[n]
                hecho[y, x] = True
    return rgba, top


# --------------------------------------------------------------------- detalles
def px(c, y, x, col, solo_vacio=False):
    if 0 <= y < 32 and 0 <= x < 32 and (not solo_vacio or c[y, x, 3] == 0):
        c[y, x] = list(col) + [255]


def caja_fig(c):
    ys, xs = np.nonzero(c[..., 3])
    return ys.min(), ys.max(), xs.min(), xs.max()


def contorno_fuera(c, col=(16, 16, 24)):
    """Contorno de 1 px alrededor de lo añadido (solo en huecos)."""
    m = c[..., 3] > 0
    add = []
    for y in range(32):
        for x in range(32):
            if not m[y, x]:
                for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < 32 and 0 <= xx < 32 and m[yy, xx]:
                        add.append((y, x))
                        break
    return add


def gafas(c, vista, top, y, xs_frente, x_lado, aro=(24, 24, 32), cristal=(232, 240, 255)):
    """Gafas redondas: aro arriba y cristal en la fila de los ojos."""
    if vista == "frente":
        for x in xs_frente:
            px(c, top + y - 1, x + 8, aro)
            px(c, top + y - 1, x + 9, aro)
            px(c, top + y, x + 8, cristal)
            px(c, top + y, x + 9, cristal)
            px(c, top + y + 1, x + 8, aro)
            px(c, top + y + 1, x + 9, aro)
        a, b = min(xs_frente), max(xs_frente)
        px(c, top + y, a + 7, aro)
        px(c, top + y, b + 10, aro)
        for x in range(a + 10, b + 8):
            px(c, top + y, x, aro)
    elif vista == "lado":
        px(c, top + y - 1, x_lado + 8, aro)
        px(c, top + y - 1, x_lado + 9, aro)
        px(c, top + y, x_lado + 8, cristal)
        px(c, top + y, x_lado + 9, aro)
        px(c, top + y + 1, x_lado + 8, aro)
        px(c, top + y, x_lado + 10, aro)
        px(c, top + y, x_lado + 11, aro)


def gafas_sol(c, vista, top, y, xs_frente, x_lado, col=(16, 16, 24), brillo=(96, 112, 144)):
    if vista == "frente":
        a, b = min(xs_frente), max(xs_frente)
        for x in range(a + 8, b + 10):
            px(c, top + y, x, col)
        for x in xs_frente:
            px(c, top + y + 1, x + 8, col)
            px(c, top + y + 1, x + 9, col)
            px(c, top + y, x + 8, brillo)
    elif vista == "lado":
        for x in range(x_lado + 8, x_lado + 12):
            px(c, top + y, x, col)
        px(c, top + y + 1, x_lado + 8, col)
        px(c, top + y + 1, x_lado + 9, col)


def capa(c, vista, top, y0, rel, claro, oscuro, borde, f=0, largo=None, ancho=3):
    """Abrigo/capa sobre los hombros hasta las rodillas."""
    fig = c[..., 3] > 0
    ini = top + y0
    fin = top + (largo if largo else 17)
    if vista == "frente":
        for y in range(ini, fin + 1):
            xs = np.nonzero(fig[y])[0]
            if not len(xs):
                continue
            x0, x1 = xs.min(), xs.max()
            ext = 1 if y > ini + 4 else 0
            for x in list(range(x0 - ext, x0 + ancho)) + list(range(x1 - ancho + 1, x1 + 1 + ext)):
                fuera = x in (x0 - ext, x1 + ext) or y == fin
                px(c, y, x, borde if fuera else (claro if x in (x0 + 1 - ext, x1 - 1 + ext) else rel))
            for x in (x0 + ancho, x1 - ancho):
                px(c, y, x, oscuro)
    elif vista == "espalda":
        p0 = p1 = None
        for y in range(ini, fin + 1):
            xs = np.nonzero(fig[y])[0]
            if not len(xs):
                continue
            x0, x1 = xs.min(), xs.max()
            if p0 is not None:
                x0, x1 = min(x0, p0), max(x1, p1)
            ext = 1 if y > ini + 4 else 0
            x0, x1 = x0 - ext, x1 + ext
            p0, p1 = x0 + ext, x1 - ext
            for x in range(x0, x1 + 1):
                fuera = x in (x0, x1) or y == fin
                col = borde if fuera else (oscuro if (x - x0) % 4 == 0 and y > ini + 3 else (claro if y == ini + 1 else rel))
                px(c, y, x, col)
    else:
        for y in range(ini, fin + 1):
            xs = np.nonzero(fig[y])[0]
            if not len(xs):
                continue
            x1 = xs.max()
            xm = (xs.min() + x1) // 2 + 1
            largo_ = 1 + (y - ini) // 3 + ((y + f) % 2 if y > ini + 5 else 0)
            for x in range(xm, x1 + largo_ + 1):
                fuera = x == x1 + largo_ or y == fin
                px(c, y, x, borde if fuera else (claro if x == xm else rel))
            px(c, y, xm - 1, borde)


def hombreras(c, vista, top, y, oro=(232, 196, 48), sombra=(184, 134, 50), borde=(96, 64, 16)):
    fig = c[..., 3] > 0
    yy = top + y + 1
    xs = np.nonzero(fig[yy])[0]
    x0, x1 = xs.min(), xs.max()
    if vista in ("frente", "espalda"):
        for k, fila in enumerate(["BGGG", "BGgG", ".g.g"]):
            for d, ch in enumerate(fila):
                if ch != ".":
                    col = {"B": borde, "G": oro, "g": sombra}[ch]
                    px(c, top + y + k, x0 - 1 + d, col)
                    px(c, top + y + k, x1 + 1 - d, col)
    else:
        xm = (x0 + x1) // 2
        for k, fila in enumerate(["GGGB", "gGgB", "g.g."]):
            for d, ch in enumerate(fila):
                if ch != ".":
                    px(c, top + y + k, xm - 1 + d, {"B": borde, "G": oro, "g": sombra}[ch])


def linea(c, y0, x0, y1, x1, col, grosor=1):
    n = max(abs(y1 - y0), abs(x1 - x0)) + 1
    for i in range(n):
        y = round(y0 + (y1 - y0) * i / max(1, n - 1))
        x = round(x0 + (x1 - x0) * i / max(1, n - 1))
        px(c, y, x, col)
        if grosor > 1:
            px(c, y, x + 1, col)


def katanas(c, vista, top, f, y=13):
    """Las tres katanas a la cadera izquierda (Wado blanca, Sandai roja, Shusui negra)."""
    pomos = [(240, 240, 240), (200, 40, 48), (32, 32, 40)]
    vaina = (40, 32, 32)
    oro = (232, 184, 48)
    yy = top + y
    if vista == "frente":                       # cadera izquierda = derecha de la pantalla
        for k, col in enumerate(pomos):
            linea(c, yy - 2 + k, 22 + k, yy + 4 + k, 25 + k, vaina)
            px(c, yy - 2 + k, 22 + k, col)
            px(c, yy - 3 + k, 21 + k, col)
            px(c, yy - 1 + k, 23 + k, oro)
    elif vista == "espalda":
        for k, col in enumerate(pomos):
            linea(c, yy - 2 + k, 9 - k, yy + 4 + k, 6 - k, vaina)
            px(c, yy - 2 + k, 9 - k, col)
            px(c, yy - 3 + k, 10 - k, col)
    else:                                         # mira a la izquierda: asoman por detrás
        for k, col in enumerate(pomos):
            linea(c, yy - 1 + k, 13 + k, yy - 3 + k, 22 + k, vaina)
            px(c, yy - 3 + k, 21 + k, col)
            px(c, yy - 3 + k, 22 + k, col)
            px(c, yy - 2 + k, 20 + k, oro)


def asura(c, vista, top, f, cabeza_rows, hoja=(232, 236, 248), oro=(232, 184, 48)):
    """Tres cabezas, seis brazos y nueve espadas: copia la cabeza a los lados y abre brazos con
    espadas en abanico."""
    cab = c[top:top + cabeza_rows].copy()
    sombra = cab.copy()
    sombra[..., :3] = (sombra[..., :3] * 0.8).astype(np.uint8)
    d = 5
    if vista in ("frente", "espalda"):
        for dx in (-d, d):
            for y in range(cabeza_rows):
                for x in range(32):
                    xx = x + dx
                    if sombra[y, x, 3] and 0 <= xx < 32 and c[top + 1 + y, xx, 3] == 0:
                        c[top + 1 + y, xx] = sombra[y, x]
    else:
        for y in range(cabeza_rows):
            for x in range(32):
                xx = x + 4
                if sombra[y, x, 3] and 0 <= xx < 32 and c[top + y, xx, 3] == 0:
                    c[top + y, xx] = sombra[y, x]
    # brazos con espadas (tres por lado, en abanico)
    yb = top + 12
    piel = (255, 197, 148)
    s = (f % 2)
    for lado, xh in ((-1, 9), (1, 22)):
        if vista == "lado" and lado == 1:
            xh = 20
        for k, (dy, dx) in enumerate(((-6, 5), (-1, 6), (4, 5))):
            xa, ya = xh + lado * 2, yb + dy // 2
            px(c, ya, xa, piel)
            px(c, ya, xa + lado, piel)
            x2, y2 = xh + lado * dx, yb + dy - s
            linea(c, ya, xa + lado, y2, x2, hoja)
            px(c, ya, xa + lado, oro)


def aura_infierno(c, f, verde=((40, 200, 64), (112, 255, 96), (200, 255, 176)),
                  rayo=((112, 48, 160), (192, 112, 255))):
    """Rey del Infierno: llamas verdes a los costados y rayos morados sobre la cabeza."""
    y0, y1, x0, x1 = caja_fig(c)
    s = f % 2
    LL = ["..c..", ".cm..", ".mcm.", "mmOm.", "mOOmm", ".OOm."]
    for xb, esp, alto in ((x0 - 2, False, 12 + s), (x1 + 2, True, 13 - s)):
        for k in range(alto):
            onda = (0, 1, 1, 0, -1, -1)[(k + f + (3 if esp else 0)) % 6]
            xx = xb + onda * (1 if esp else -1)
            col = verde[0] if k < alto // 3 else (verde[1] if k < alto - 2 else verde[2])
            px(c, y1 - 2 - k, xx, col, True)
            if alto // 4 < k < alto - 3:
                px(c, y1 - 2 - k, xx + (-1 if esp else 1), verde[1], True)
        for k, fila in enumerate(LL[::-1]):
            if esp:
                fila = fila[::-1]
            for d, ch in enumerate(fila):
                if ch != ".":
                    px(c, y1 - k, xb + d - 2, {"c": verde[2], "m": verde[1], "O": verde[0]}[ch], True)
    for xr, sg in ((x0 + 1, -1), (x1 - 1, 1)):
        yy = y0 - 1
        pts = [(yy, xr), (yy - 1, xr + sg), (yy - 2, xr), (yy - 3, xr + sg)] if (f + (sg > 0)) % 2 else \
              [(yy, xr + sg), (yy - 1, xr), (yy - 2, xr + sg), (yy - 3, xr)]
        for k, (yq, xq) in enumerate(pts):
            px(c, yq, xq, rayo[k % 2], True)


def hacha(c, vista, top, f):
    """La mano-hacha de Morgan (brazo derecho = izquierda de la pantalla de frente)."""
    H = [".kkkk.", "kmmmmk", "kmllmk", "kmllmk", "kmmmmk", "kmmmk.", ".kkk..", "..h...", "..h..."]
    cols = {"k": (40, 44, 56), "m": (167, 178, 201), "l": (232, 236, 248), "h": (96, 72, 48)}
    yy = top + 9
    if vista == "frente":
        xb, esp = 4, False
    elif vista == "espalda":
        xb, esp = 22, True
    else:
        xb, esp = 4, False
    for k, fila in enumerate(H):
        if esp:
            fila = fila[::-1]
        for d, ch in enumerate(fila):
            if ch != ".":
                px(c, yy + k + (f % 2 if vista != "lado" else 0), xb + d, cols[ch])


def maza(c, vista, top, f):
    """Maza de pinchos al hombro (Alvida)."""
    B = ["..k.k..", ".kmmmk.", "kmllmmk", ".mlmmm.", "kmmmmmk", ".kmmmk.", "..k.k.."]
    cols = {"k": (32, 32, 40), "m": (96, 96, 112), "l": (176, 176, 192)}
    palo = (96, 64, 40)
    if vista == "frente":
        bx, by = 21, top - 1
        linea(c, by + 6, bx + 1, top + 14, 20, palo)
    elif vista == "espalda":
        bx, by = 4, top - 1
        linea(c, by + 6, bx + 5, top + 14, 11, palo)
    else:
        bx, by = 18, top - 2
        linea(c, by + 6, bx + 1, top + 13, 14, palo)
    for k, fila in enumerate(B):
        for d, ch in enumerate(fila):
            if ch != ".":
                px(c, by + k, bx + d, cols[ch])


def baston(c, vista, top, f, col=(144, 96, 48), punta=None):
    """Bastón (Nami): en diagonal junto al cuerpo."""
    if vista == "frente":
        linea(c, top + 6, 22, top + 19, 24, col)
        if punta:
            px(c, top + 5, 22, punta)
            px(c, top + 20, 24, punta)
    elif vista == "espalda":
        linea(c, top + 6, 9, top + 19, 7, col)
    else:
        linea(c, top + 7, 13, top + 18, 11, col)
        if punta:
            px(c, top + 6, 13, punta)


def melena(c, vista, top, desde, hasta, r, ancho=2):
    """Pelo largo que cae por los hombros (de frente por los lados, de espaldas tapa la espalda)."""
    fig = c[..., 3] > 0
    for y in range(top + desde, top + hasta + 1):
        xs = np.nonzero(fig[y])[0]
        if not len(xs):
            continue
        x0, x1 = xs.min(), xs.max()
        if vista == "frente":
            for k in range(ancho):
                px(c, y, x0 - 1 + k, r[1] if k else r[3])
                px(c, y, x1 + 1 - k, r[1] if k else r[3])
            px(c, y, x0 - 1, r[3])
            px(c, y, x1 + 1, r[3])
        elif vista == "espalda":
            for x in range(x0 + 1, x1):
                px(c, y, x, r[1] if (x + y) % 3 else r[2])
            px(c, y, x0, r[3])
            px(c, y, x1, r[3])
        else:
            xm = (x0 + x1) // 2
            for x in range(xm, x1 + 2):
                px(c, y, x, r[1] if (x + y) % 3 else r[2])
            px(c, y, x1 + 2, r[3])
    # puntas
    yb = top + hasta + 1
    if vista == "espalda":
        xs = np.nonzero(fig[yb - 1])[0]
        for x in range(xs.min() + 1, xs.max(), 2):
            px(c, yb, x, r[3])


def sombrero_ala(c, vista, top, r, pluma=None, baja=3):
    """Sombrero de ala ancha (Alvida Sube Sube) encima de la cabeza."""
    fig = c[..., 3] > 0
    xs = np.nonzero(fig[top + baja])[0]
    x0, x1 = xs.min(), xs.max()
    copa = top - 2
    for y in range(copa, top + baja):
        a, b = x0 + 2, x1 - 2
        for x in range(a, b + 1):
            px(c, y, x, r[3] if (y == copa or x in (a, b)) else (r[0] if y < top else r[1]))
    for x in range(x0 - 3, x1 + 4):
        px(c, top + baja, x, r[3] if x in (x0 - 3, x1 + 3) else r[1])
        px(c, top + baja + 1, x, r[3] if x in (x0 - 3, x0 - 2, x1 + 2, x1 + 3) else (r[2] if vista != "espalda" else r[1]), True)
    if pluma:
        p0, p1 = pluma
        if vista == "lado":
            pts = [(copa, x1 - 1), (copa - 1, x1), (copa - 1, x1 + 1), (copa - 2, x1 + 2)]
        else:
            pts = [(copa, x1 - 3), (copa - 1, x1 - 2), (copa - 1, x1 - 1), (copa - 2, x1)]
        for k, (y, x) in enumerate(pts):
            px(c, y, x, p0 if k % 2 else p1)


def gorro_marine(c, vista, top, filas, texto=(48, 88, 200)):
    """Las letras MARINE (rayitas azules) en la frente de la gorra blanca."""
    y = top + filas
    if vista == "frente":
        for x in range(12, 20):
            if x % 2 == 0 or x in (15, 16):
                px(c, y, x, texto)
    elif vista == "espalda":
        px(c, top + 1, 15, texto)
        px(c, top + 1, 16, texto)
        px(c, top + 2, 15, texto)
        px(c, top + 2, 16, texto)
    else:
        for x in range(10, 14):
            if x % 2 == 0:
                px(c, y, x, texto)


def pixeles(c, vista, top, lista):
    """[(vista, y, x, color)] sueltos (x en el lienzo de 32)."""
    for v, y, x, col in lista:
        if v == vista or v == "todas":
            px(c, top + y, x, col)


# --------------------------------------------------------------------- personajes
PIEL_MORENA = {"piel": True, "solo": {1, 2, 3, 4}}
MORENO = rampa((232, 176, 128), (208, 144, 96), (160, 96, 64), (96, 56, 40))


def P(**kw):
    return kw


PERSONAJES = {
    # ---------------- KOBY ----------------
    "koby": P(base="school_kid_m", zonas=[
        (6, 7, rampa((232, 240, 255), (40, 40, 48), (24, 24, 32), (16, 16, 20)), {"solo": {9, 14}, "x": (3, 12), "vistas": {"frente"}}),
        (6, 7, rampa((232, 240, 255), (40, 40, 48), (24, 24, 32), (16, 16, 20)), {"solo": {9, 14}, "x": (2, 6), "vistas": {"lado"}}),
        (0, 9, ROSA_PELO, {"solo": {9, 10, 15}, "relleno": 1}),
        (11, 14, BLANCO, {"solo": {8, 9, 14}}),
        (14, 17, AZUL_PANT), (17, 19, MARRON)],
        extra=[lambda c, v, t, f: None]),
    "koby_recluta": P(base="sailor", zonas=[
        (0, 3, BLANCO, {"solo": {8, 9, 10}}),
        (4, 9, ROSA_PELO, {"solo": {11, 12, 13}}),
        (11, 16, AZUL_PANUELO, {"solo": {8, 9, 10}, "x": (5, 10)}),
        (11, 16, BLANCO, {"solo": {8, 9, 10}}),
        (16, 18, MARINO), (18, 19, MARRON)],
        extra=[lambda c, v, t, f: gorro_marine(c, v, t, 2),
               lambda c, v, t, f: gafas(c, v, t, 7, (5, 9), 5)]),
    "koby_capitan": P(base="scientist_1", zonas=[
        (6, 7, rampa((232, 240, 255), (40, 40, 48), (24, 24, 32), (16, 16, 20)), {"solo": {13, 14}, "x": (3, 12)}),
        (0, 9, ROSA_PELO, {"solo": {12, 13, 15}, "desplaza": -1, "relleno": 1}),
        (10, 18, rampa((64, 184, 176), (32, 144, 144), (16, 96, 104), (8, 48, 52)), {"solo": {8, 9, 10}}),
        (10, 18, BLANCO_CAPA, {"solo": {5, 6, 7, 14}}),
        (17, 19, MARINO, {"solo": {13, 15}})],
        extra=[lambda c, v, t, f: gafas(c, v, t, 7, (4, 9), 4),
               lambda c, v, t, f: hombreras(c, v, t, 10)]),
    # ---------------- HELMEPPO ----------------
    "helmeppo": P(base="rich_boy", zonas=[
        (0, 9, RUBIO, {"solo": {11, 12, 13}, "desplaza": -1}),
        (10, 16, AMARILLO, {"solo": {6}}),
        (10, 16, rampa((248, 200, 224), (232, 160, 200), (176, 112, 160), (96, 56, 88)), {"solo": {5}}),
        (10, 16, MORADO, {"solo": {8, 9, 10}}),
        (16, 19, MORADO, {"solo": {6, 7, 12, 13}})]),
    "helmeppo_recluta": P(base="man_3", zonas=[
        (0, 9, RUBIO, {"solo": {5, 6, 7}}),
        (10, 16, AZUL_PANUELO, {"solo": {14}}),
        (10, 16, BLANCO, {"solo": {8, 9, 10}}),
        (16, 19, MARINO)]),
    "helmeppo_oficial": P(base="man_5", zonas=[
        (0, 10, RUBIO, {"solo": {5, 6, 7}}),
        (10, 15, AZUL_PANUELO, {"solo": {6}}),
        (10, 15, BLANCO, {"solo": {11, 12, 13}}),
        (15, 19, MARINO)],
        extra=[lambda c, v, t, f: melena(c, v, t, 8, 12, RUBIO, 1),
               lambda c, v, t, f: capa(c, v, t, 10, *BLANCO_CAPA[:3], (72, 76, 100), f),
               lambda c, v, t, f: hombreras(c, v, t, 10),
               lambda c, v, t, f: gafas_sol(c, v, t, 7, (5, 9), 4)]),
    # ---------------- MORGAN ----------------
    "morgan": P(base="rocker", zonas=[
        (0, 7, RUBIO, {"solo": {5, 6, 7}}),
        (8, 10, METAL, {"solo": {1, 2, 3, 4}, "piel": True, "x": (3, 12), "vistas": {"frente"}}),
        (8, 10, METAL, {"solo": {1, 2, 3, 4}, "piel": True, "x": (0, 5), "vistas": {"lado"}}),
        (11, 16, ORO, {"solo": {5, 6}}),
        (11, 19, MARINO, {"solo": {5, 6, 7, 11, 12, 13, 14}})],
        extra=[lambda c, v, t, f: capa(c, v, t, 11, *BLANCO_CAPA[:3], (72, 76, 100), f, largo=18),
               lambda c, v, t, f: hombreras(c, v, t, 11),
               lambda c, v, t, f: hacha(c, v, t, f)]),
    # ---------------- ALVIDA ----------------
    "alvida": P(base="pokefan_f", zonas=[
        (0, 4, ROSA_PANUELO, {"patron": "lunares", "solo": {11, 12, 13}}),
        (4, 10, NEGRO_PELO, {"solo": {11, 12, 13}}),
        (10, 14, ROJO, {"patron": "cuadros", "solo": {8, 9, 10}}),
        (14, 18, LAVANDA, {"solo": {5, 6, 7}}),
        (17, 19, MARRON, {"solo": {11, 13}})],
        extra=[lambda c, v, t, f: capa(c, v, t, 10, *BLANCO_CAPA[:3], (72, 76, 100), f, largo=16, ancho=2),
               lambda c, v, t, f: hombreras(c, v, t, 10),
               lambda c, v, t, f: maza(c, v, t, f)]),
    "alvida_sube": P(base="beauty", zonas=[
        (0, 12, NEGRO_PELO, {"solo": {8, 9, 10}}),
        (11, 17, MORADO, {"solo": {5, 6, 7}}),
        (11, 17, rampa((255, 240, 248), (248, 200, 224), (216, 120, 160)), {"solo": {14}}),
        (17, 19, MARRON)],
        extra=[lambda c, v, t, f: capa(c, v, t, 11, *MORADO[:3], ORO[2], f, largo=18, ancho=2),
               lambda c, v, t, f: sombrero_ala(c, v, t, BLANCO_CAPA, ((216, 40, 72), (248, 96, 120))),
               lambda c, v, t, f: maza(c, v, t, f)]),
    # ---------------- ZORO ----------------
    "zoro": P(base="man_2", zonas=[
        (0, 9, VERDE_ZORO, {"solo": {11, 12, 13}, "desplaza": -1, "relleno": 2}),
        (10, 14, BLANCO, {"solo": {6, 7, 8, 9, 10, 14}}),
        (15, 16, VERDE_ZORO, {"solo": {6, 7, 8, 9, 10, 14}, "desplaza": -1}),
        (16, 19, NEGRO, {"solo": {8, 9, 10, 12, 13, 14}})],
        extra=[lambda c, v, t, f: katanas(c, v, t, f)]),

    "zoro_asura": P(base="man_2", zonas=[
        (0, 9, VERDE_ZORO, {"solo": {11, 12, 13}, "desplaza": -1, "relleno": 2}),
        (10, 14, MORENO, {"solo": {6, 7, 8, 9, 10, 14}}),
        (15, 16, VERDE_ZORO, {"solo": {6, 7, 8, 9, 10, 14}, "desplaza": -1}),
        (16, 19, NEGRO, {"solo": {8, 9, 10, 12, 13, 14}})],
        extra=[lambda c, v, t, f: asura(c, v, t, f, 9)]),

    "zoro_infierno": P(base="man_2", zonas=[
        (0, 9, VERDE_ZORO, {"solo": {11, 12, 13}, "desplaza": -1, "relleno": 2}),
        (15, 15, GRANATE, {"solo": {6, 7, 8, 9, 10, 14}}),
        (10, 19, NEGRO, {"solo": {6, 7, 8, 9, 10, 12, 13, 14}})],
        extra=[lambda c, v, t, f: katanas(c, v, t, f),
               lambda c, v, t, f: aura_infierno(c, f)]),

    # ---------------- NAMI ----------------
    "nami": P(base="lass", zonas=[
        (0, 11, NARANJA_PELO, {"solo": {5, 6, 7}}),
        (11, 14, rampa((255, 255, 255), (88, 144, 232), (48, 96, 192), (24, 48, 112)), {"patron": "rayas2", "solo": {11, 12, 14}}),
        (14, 16, rampa((255, 200, 64), (240, 160, 32), (192, 112, 16), (104, 56, 8)), {"solo": {5, 6, 7}}),
        (16, 19, MARRON, {"solo": {11, 12, 13, 14, 15}})],
        extra=[lambda c, v, t, f: baston(c, v, t, f)]),
    "nami_posterior": P(base="beauty", zonas=[
        (0, 12, NARANJA_PELO, {"solo": {8, 9, 10}}),
        (11, 13, VERDE, {"solo": {5, 6, 7, 14}, "x": (0, 15)}),
        (13, 14, rampa((255, 224, 182), (255, 213, 180), (212, 154, 115)), {"solo": {5, 6, 7, 14}}),
        (14, 18, VAQUERO, {"solo": {5, 6, 7, 14}}),
        (18, 19, MARRON)],
        extra=[lambda c, v, t, f: baston(c, v, t, f, (96, 176, 232), (200, 240, 255))]),

    # ---------------- TRIPULACIÓN DE ALVIDA ----------------
    "heppoko": P(base="man_4", zonas=[
        (0, 9, NEGRO_PELO, {"solo": {5, 6, 7}}),
        (15, 15, AMARILLO, {"solo": {7, 11, 12, 13}}),
        (10, 15, VERDE, {"solo": {8, 9, 10, 11, 12, 13}}),
        (15, 19, NEGRO, {"solo": {5, 6, 7, 9, 12}})],
        extra=[lambda c, v, t, f: pixeles(c, v, t, [("frente", 9, 13, (32, 24, 24)), ("frente", 9, 14, (32, 24, 24)),
                                                    ("frente", 9, 17, (32, 24, 24)), ("frente", 9, 18, (32, 24, 24)),
                                                    ("frente", 10, 15, (32, 24, 24)), ("frente", 10, 16, (32, 24, 24)),
                                                    ("lado", 9, 11, (32, 24, 24)), ("lado", 10, 12, (32, 24, 24))])]),
    "peppoko": P(base="team_aqua/aqua_member_m", zonas=[
        (0, 6, MORADO, {"solo": {5, 6, 7, 11, 14}}),
        (15, 15, ROJO, {"solo": {12, 13, 14, 11}}),
        (10, 15, NEGRO, {"solo": {12, 13}}),
        (10, 15, CREMA, {"solo": {11, 14}}),
        (16, 19, BLANCO_SUCIO, {"solo": {5, 6, 12, 13}})]),
    "poppoko": P(base="fat_man", zonas=[
        (0, 3, NEGRO_PELO, {"solo": {11, 12, 13}}),
        (0, 9, NEGRO_PELO, {"solo": {11, 12, 13}, "vistas": {"espalda", "lado"}}),
        (9, 15, ROJO, {"solo": {8, 9, 10}, "x": (1, 4)}),
        (9, 15, ROJO, {"solo": {8, 9, 10}, "x": (11, 14)}),
        (9, 15, rampa((255, 255, 255), (64, 96, 200), (40, 64, 160), (16, 28, 80)), {"solo": {8, 9, 10}, "patron": "rayas2"}),
        (15, 19, MARINO, {"solo": {5, 6, 7, 13}})]),
    "pirata_a": P(base="team_aqua/aqua_member_m", zonas=[
        (0, 6, AMARILLO, {"solo": {5, 6, 7, 11, 14}}),
        (10, 15, NEGRO, {"solo": {12, 13}}),
        (10, 15, rampa((255, 224, 182), (255, 197, 148), (222, 148, 115), (123, 65, 65)), {"solo": {11, 14}}),
        (16, 19, BLANCO_SUCIO, {"solo": {5, 6, 12, 13}})]),
    "pirata_b": P(base="hiker", zonas=[
        (0, 5, ROJO, {"solo": {5, 6, 7}, "patron": "lunares"}),
        (8, 15, MORADO, {"solo": {8, 9, 10}}),
        (8, 15, BLANCO_SUCIO, {"solo": {12, 13, 11}}),
        (15, 19, rampa((136, 144, 88), (104, 112, 64), (72, 80, 40), (36, 40, 20)), {"solo": {11, 12, 13}})]),
    "pirata_c": P(base="team_aqua/aqua_member_m", zonas=[
        (0, 6, rampa((255, 255, 255), (64, 96, 200), (40, 64, 160), (16, 28, 80)), {"solo": {5, 6, 7, 11, 14}, "patron": "rayas2"}),
        (10, 15, GRANATE, {"solo": {12, 13}}),
        (10, 15, CREMA, {"solo": {11, 14}}),
        (16, 19, BLANCO_SUCIO, {"solo": {5, 6, 12, 13}})]),
    "pirata_d": P(base="team_aqua/aqua_member_m", zonas=[
        (0, 6, GRIS, {"solo": {5, 6, 7, 11, 14}}),
        (10, 15, MARINO, {"solo": {12, 13}}),
        (10, 15, CREMA, {"solo": {11, 14}}),
        (16, 19, MARINO, {"solo": {5, 6, 12, 13}}),
        (0, 12, MORENO, PIEL_MORENA)]),
    # ---------------- MARINES ----------------
    "marine_a": P(base="sailor", zonas=[
        (0, 3, BLANCO, {"solo": {8, 9, 10}}),
        (4, 9, NEGRO_PELO, {"solo": {11, 12, 13}}),
        (11, 16, AZUL_PANUELO, {"solo": {8, 9, 10}, "x": (5, 10)}),
        (11, 16, BLANCO, {"solo": {8, 9, 10}}),
        (16, 18, MARINO), (18, 19, NEGRO)],
        extra=[lambda c, v, t, f: gorro_marine(c, v, t, 2)]),
    "marine_b": P(base="fat_man", zonas=[
        (0, 3, BLANCO, {"solo": {11, 12, 13}}),
        (0, 9, NEGRO_PELO, {"solo": {11, 12, 13}, "vistas": {"espalda", "lado"}}),
        (9, 12, AZUL_PANUELO, {"solo": {8, 9, 10}, "x": (6, 9)}),
        (9, 15, BLANCO, {"solo": {8, 9, 10}}),
        (15, 19, MARINO, {"solo": {5, 6, 7, 13}})],
        extra=[lambda c, v, t, f: gorro_marine(c, v, t, 1)]),
    "marine_c": P(base="sailor", zonas=[
        (0, 3, BLANCO, {"solo": {8, 9, 10}}),
        (4, 9, CASTANO, {"solo": {11, 12, 13}}),
        (11, 16, AZUL_PANUELO, {"solo": {8, 9, 10}, "x": (5, 10)}),
        (11, 16, BLANCO, {"solo": {8, 9, 10}}),
        (16, 18, MARINO), (18, 19, NEGRO)],
        extra=[lambda c, v, t, f: gorro_marine(c, v, t, 2)]),
    "marine_d": P(base="sailor", zonas=[
        (0, 3, BLANCO, {"solo": {8, 9, 10}}),
        (4, 9, NEGRO_PELO, {"solo": {11, 12, 13}}),
        (11, 16, AZUL_PANUELO, {"solo": {8, 9, 10}, "x": (5, 10)}),
        (11, 16, BLANCO, {"solo": {8, 9, 10}}),
        (16, 18, MARINO), (18, 19, NEGRO),
        (0, 16, MORENO, PIEL_MORENA)],
        extra=[lambda c, v, t, f: gorro_marine(c, v, t, 2)]),
    "ripper": P(base="captain", zonas=[
        (0, 5, BLANCO, {"solo": {12, 13, 14, 11}}),
        (5, 10, NEGRO_PELO, {"solo": {11, 12, 13, 14}}),
        (10, 17, BLANCO_CAPA, {"solo": {11, 12, 13, 14}}),
        (17, 19, MARINO, {"solo": {6, 7, 15, 13}})],
        extra=[lambda c, v, t, f: gorro_marine(c, v, t, 3)]),
    "rokkaku": P(base="captain", zonas=[
        (0, 5, BLANCO, {"solo": {12, 13, 14, 11}}),
        (5, 8, NEGRO_PELO, {"solo": {11, 12, 13, 14}, "x": (2, 3)}),
        (5, 8, NEGRO_PELO, {"solo": {11, 12, 13, 14}, "x": (12, 13)}),
        (8, 10, NEGRO_PELO, {"solo": {11, 12, 13, 14}, "x": (6, 9)}),
        (5, 10, rampa((255, 213, 180), (246, 189, 148), (222, 148, 115), (123, 65, 65)), {"solo": {11, 12, 13, 14}}),
        (10, 17, BLANCO_CAPA, {"solo": {11, 12, 13, 14}}),
        (17, 19, MARINO, {"solo": {6, 7, 15, 13}}),
        (0, 12, MORENO, PIEL_MORENA)],
        extra=[lambda c, v, t, f: gorro_marine(c, v, t, 3),
               lambda c, v, t, f: pixeles(c, v, t, [("frente", 11, 15, (48, 160, 72)), ("frente", 11, 16, (48, 160, 72)),
                                                    ("frente", 12, 15, (32, 120, 48)), ("frente", 12, 16, (48, 160, 72)),
                                                    ("frente", 13, 15, (32, 120, 48))])]),
    "ukkari": P(base="captain", zonas=[
        (0, 5, BLANCO, {"solo": {12, 13, 14, 11}}),
        (5, 8, NEGRO_PELO, {"solo": {11, 12, 13, 14}, "x": (2, 3)}),
        (5, 8, NEGRO_PELO, {"solo": {11, 12, 13, 14}, "x": (12, 13)}),
        (5, 10, rampa((255, 213, 180), (246, 189, 148), (222, 148, 115), (123, 65, 65)), {"solo": {11, 12, 13, 14}}),
        (10, 17, BLANCO_CAPA, {"solo": {11, 12, 13, 14}}),
        (17, 19, MARINO, {"solo": {6, 7, 15, 13}})],
        extra=[lambda c, v, t, f: gorro_marine(c, v, t, 3),
               lambda c, v, t, f: pixeles(c, v, t, [("frente", 11, 15, (48, 88, 200)), ("frente", 11, 16, (48, 88, 200)),
                                                    ("frente", 12, 15, (32, 56, 144)), ("frente", 12, 16, (48, 88, 200)),
                                                    ("frente", 13, 15, (32, 56, 144))])]),
    # ---------------- HABITANTES DE SHELLS TOWN ----------------
    "rika": P(base="twin", zonas=[
        (3, 11, CASTANO, {"solo": {11, 12, 13}}),
        (10, 16, CREMA, {"solo": {5, 6, 7, 8, 9, 14}}),
        (15, 17, MARRON, {"solo": {10}})]),
    "ririka": P(base="mom", zonas=[
        (0, 10, CASTANO), (11, 14, GRANATE), (14, 18, BLANCO_SUCIO), (18, 19, MARRON)]),
    "pescador": P(base="team_aqua/aqua_member_m", zonas=[
        (0, 6, BLANCO_SUCIO, {"solo": {5, 6, 7, 11, 14}}),
        (10, 15, VAQUERO, {"solo": {12, 13}}),
        (10, 15, MORENO, {"solo": {11, 14}}),
        (16, 19, MARINO, {"solo": {5, 6, 12, 13}}),
        (0, 12, MORENO, PIEL_MORENA)]),
    "carpintero": P(base="worker_m", zonas=[
        (0, 6, CASTANO), (10, 19, rampa((136, 144, 88), (104, 112, 64), (72, 80, 40), (36, 40, 20)))],
        extra=[lambda c, v, t, f: gafas(c, v, t, 4, (5, 9), 4, aro=(48, 48, 56), cristal=(160, 208, 232))]),
    "vendedora": P(base="rooftop_sale_woman", zonas=[
        (0, 4, BLANCO_SUCIO), (4, 9, CASTANO), (10, 13, AMARILLO), (13, 18, BLANCO_SUCIO), (18, 19, MARRON)]),
    "costurera": P(base="woman_3", zonas=[
        (0, 3, MORADO), (3, 10, CASTANO), (10, 15, LAVANDA), (15, 18, MORADO), (18, 19, MARRON)]),
}


# --------------------------------------------------------------------- Soro
def soro():
    """SORO, el lobo de Helmeppo: el Mightyena que sigue al jugador en el mapa (6 fotogramas
    de 32x32: abajo, arriba, izquierda, dos de cada) puesto en el orden de Esmeralda y repintado
    de gris claro con los ojos amarillos y el collar de pinchos marrón."""
    im = Image.open(os.path.join(RAIZ, "graphics/pokemon/mightyena/overworld.png"))
    a = np.array(im)
    p = im.getpalette()[:48]
    pal = [tuple(p[i:i + 3]) for i in range(0, 48, 3)]
    gris = rampa((224, 224, 232), (176, 180, 192), (120, 124, 140), (52, 52, 64))
    fr6 = [a[:, k * 32:(k + 1) * 32] for k in range(6)]
    orden = [(0, 0), (2, 0), (4, 0), (1, 0), (1, 1), (3, 0), (3, 1), (5, 0), (4, 2)]
    fotos = []
    for k, modo in orden:
        fr = fr6[k]
        if modo == 1:
            fr = fr[:, ::-1]
        c = np.zeros((32, 32, 4), np.uint8)
        for y in range(32):
            for x in range(32):
                v = fr[y, x]
                if not v:
                    continue
                r, g, b = pal[v]
                if r > g + 50:
                    col = (248, 208, 64)                       # ojos amarillos
                else:
                    col = gris[nivel((min(255, r * 2), min(255, g * 2), min(255, b * 2)))]
                c[y, x] = list(col) + [255]
        if modo == 2:                                          # paso: la pata adelantada
            c = np.roll(c, 1, axis=0)
            c[0] = 0
        # collar de pinchos marrón bajo la cabeza
        ys, xs = np.nonzero(c[..., 3])
        y0, y1 = ys.min(), ys.max()
        yc = y0 + (y1 - y0) * 64 // 100
        fila = np.nonzero(c[yc, :, 3])[0]
        if len(fila):
            x0, x1 = fila.min(), fila.max()
            if k in (4, 5):                                    # de lado: solo el cuello
                x1 = x0 + max(3, (x1 - x0) // 3)
            for x in range(x0 + 1, x1):
                c[yc, x] = [120, 72, 40, 255] if x % 3 else [200, 200, 208, 255]
        fotos.append(c)
    return fotos


# --------------------------------------------------------------------- construir
def construir(nombre):
    if nombre == "soro":
        return soro()
    d = PERSONAJES[nombre]
    frames, pal = base(d["base"])
    fotos = []
    for f, fr in enumerate(frames):
        v = VISTA[f]
        c, top = repintar(fr, pal, d["zonas"], v)
        for e in d.get("extra", []):
            e(c, v, top, f)
        fotos.append(c)
    return fotos


def paleta(fotos, n=15):
    cols = {}
    for c in fotos:
        m = c[..., 3] > 0
        for col in map(tuple, c[m][:, :3]):
            cols[col] = cols.get(col, 0) + 1
    cols = dict(cols)
    while len(cols) > n:                     # junta los dos colores más parecidos
        ks = list(cols)
        mejor = None
        for i in range(len(ks)):
            for j in range(i + 1, len(ks)):
                a, b = ks[i], ks[j]
                dd = sum((int(p) - int(q)) ** 2 for p, q in zip(a, b))
                if mejor is None or dd < mejor[0]:
                    mejor = (dd, a, b)
        _, a, b = mejor
        quita, queda = (a, b) if cols[a] < cols[b] else (b, a)
        cols[queda] += cols.pop(quita)
    return [k for k, _ in sorted(cols.items(), key=lambda kv: -lum(kv[0]))]


def indexar(fotos, pal):
    P_ = np.array(pal, int)
    out = []
    for c in fotos:
        a = np.zeros((32, 32), np.uint8)
        m = c[..., 3] > 0
        rgb = c[..., :3].astype(int)
        dd = ((rgb[:, :, None, :] - P_[None, None]) ** 2).sum(-1)
        a[m] = dd.argmin(-1)[m] + 1
        out.append(a)
    return out


def guardar(nombre, fotos):
    pal = paleta(fotos)
    idx = indexar(fotos, pal)
    full = [TRANSP] + pal + [(0, 0, 0)] * (15 - len(pal))
    im = Image.fromarray(np.hstack(idx), "P")
    im.putpalette([v for c in full for v in c] + [0] * (768 - 48))
    os.makedirs(PICS, exist_ok=True)
    im.save(os.path.join(PICS, nombre + ".png"))
    with open(os.path.join(PALS, nombre + ".pal"), "w", newline="\r\n") as fh:
        fh.write("JASC-PAL\n0100\n16\n")
        for c in full:
            fh.write("%d %d %d\n" % c)
    return idx, full


def muestra(nombres, ruta, esc=4, fondo=(120, 184, 96)):
    orden = [0, 3, 4, 1, 5, 6, 2, 7, 8]
    c = Image.new("RGB", (9 * 32 * esc, len(nombres) * 32 * esc), fondo)
    for i, n in enumerate(nombres):
        im = Image.open(os.path.join(PICS, n + ".png"))
        a = np.array(im)
        rgba = im.convert("RGBA")
        for j, k in enumerate(orden):
            fr = rgba.crop((k * 32, 0, k * 32 + 32, 32)).resize((32 * esc, 32 * esc), 0)
            m = Image.fromarray(((a[:, k * 32:k * 32 + 32] != 0) * 255).astype("uint8")).resize((32 * esc, 32 * esc), 0)
            c.paste(fr, (j * 32 * esc, i * 32 * esc), m)
    c.save(ruta)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    prev = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    if prev in args:
        args.remove(prev)
    nombres = args or list(PERSONAJES) + ["soro"]
    for n in nombres:
        guardar(n, construir(n))
    print("muñecos:", len(nombres))
    if prev:
        muestra(nombres, prev)


if __name__ == "__main__":
    main()
