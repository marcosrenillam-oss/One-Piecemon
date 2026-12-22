#!/usr/bin/env python3
"""Piezas comunes de los muñecos de Esmeralda de la tripulación (Lucky Roux, Benn...):
leer los 9 fotogramas de un personaje de Esmeralda, capa sobre los hombros, hombreras,
llamas y estelas de Haki, guardar PNG + paleta y la lámina de muestra.

Orden de fotogramas de Esmeralda: 0 abajo, 1 arriba, 2 izquierda, 3-4 andar abajo,
5-6 andar arriba, 7-8 andar izquierda. Lienzo final de 32x32 (figura en x 8..23).
"""
import os
import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PEOPLE = os.path.join(RAIZ, "graphics/object_events/pics/people")
PICS = os.path.join(RAIZ, "graphics/object_events/pics/onepiece")
PALS = os.path.join(RAIZ, "graphics/object_events/palettes/onepiece")
VISTA = {0: "frente", 1: "espalda", 2: "lado", 3: "frente", 4: "frente", 5: "espalda", 6: "espalda", 7: "lado", 8: "lado"}
T = 0


def fotogramas(nombre):
    a = np.array(Image.open(os.path.join(PEOPLE, nombre + ".png")))
    return [a[:, f * 16:(f + 1) * 16].copy() for f in range(9)]


def lienzo(c16):
    c = np.zeros((32, 32), np.uint8)
    c[:, 8:24] = c16
    return c


def pon(c, y, x, v, solo_vacio=True):
    if 0 <= y < c.shape[0] and 0 <= x < c.shape[1] and (not solo_vacio or c[y, x] == T):
        c[y, x] = v


def toca_vacio(c, y, x):
    h, w = c.shape
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        yy, xx = y + dy, x + dx
        if yy < 0 or yy >= h or xx < 0 or xx >= w or c[yy, xx] == T:
            return True
    return False


def capa(c, vista, ini, fin, relleno, claro, borde, ancho=3, ondea=0, f=0):
    """Capa que cuelga de los hombros (lienzo de 32): de frente, dos paños sobre los
    brazos; de espaldas lo tapa todo; de lado cae por detrás (mira a la izquierda)."""
    fig = c != T
    filas = range(ini, fin)
    if vista == "frente":
        for y in filas:
            xs = np.nonzero(fig[y])[0]
            if not len(xs):
                continue
            x0, x1 = xs.min(), xs.max()
            ext = (0, 1, 1, 0)[(y + f) % 4] * ondea if y > ini + 3 else 0
            for x in list(range(x0 - ext, x0 + ancho)) + list(range(x1 - ancho + 1, x1 + 1 + ext)):
                fuera = x in (x0 - ext, x1 + ext) or y == fin - 1
                c[y, x] = borde if fuera else (claro if x in (x0 + 1, x1 - 1) else relleno)
            for x in (x0 + ancho, x1 - ancho):           # borde de la capa contra el cuerpo
                if c[y, x] != T:
                    c[y, x] = borde
    elif vista == "espalda":
        for y in filas:
            xs = np.nonzero(fig[y])[0]
            if not len(xs):
                continue
            x0, x1 = xs.min(), xs.max()
            if y > ini + 1:
                x0, x1 = min(x0, prev0), max(x1, prev1)
            ext = (0, 1, 1, 0)[(y + f) % 4] * ondea if y > ini + 3 else 0
            x0, x1 = x0 - ext, x1 + ext
            prev0, prev1 = x0, x1
            for x in range(x0, x1 + 1):
                fuera = x in (x0, x1) or y == fin - 1
                c[y, x] = borde if fuera else (claro if (x - x0) % 4 == 2 and y > ini + 1 or y == ini + 1 else relleno)
    else:
        for y in filas:
            xs = np.nonzero(fig[y])[0]
            if not len(xs):
                continue
            x1 = xs.max()
            xm = (xs.min() + x1) // 2 + 1
            largo = 2 + (y - ini) // 3 + ((y + f) % 3 if ondea else 0)
            for x in range(xm, x1 + largo):
                fuera = x == x1 + largo - 1 or y == fin - 1
                pon(c, y, x, borde if fuera else (claro if x == xm + 1 else relleno), solo_vacio=False)
            if c[y, xm - 1] != T:
                c[y, xm - 1] = borde


def hombreras(c, vista, y, oro, sombra, borde, x_izq=None, x_der=None):
    """Charreteras doradas con flecos sobre los hombros."""
    fig = c != T
    xs = np.nonzero(fig[y + 1])[0]
    x0, x1 = xs.min(), xs.max()
    cod = {"N": borde, "G": oro, "g": sombra}
    if vista in ("frente", "espalda"):
        izq = ["NGGGG", "NGgGg", ".g.g."]
        xi = (x_izq if x_izq is not None else x0 - 1)
        xd = (x_der if x_der is not None else x1 - 3)
        for k, fila in enumerate(izq):
            for d, ch in enumerate(fila):
                if ch != ".":
                    c[y + k, xi + d] = cod[ch]
            for d, ch in enumerate(fila[::-1]):
                if ch != ".":
                    c[y + k, xd + d] = cod[ch]
    else:
        xm = (x0 + x1) // 2
        for k, fila in enumerate(["GGGGN", "gGgGN", "g.g.."]):
            for d, ch in enumerate(fila):
                if ch != ".":
                    c[y + k, xm - 1 + d] = cod[ch]


def estela(c, x, ybase, alto, f, lado, oscuro, medio, claro):
    """Estela de Haki que sube ondulando por el costado."""
    onda = (0, 1, 1, 0, -1, -1)
    for k in range(alto):
        xx = x + lado * onda[(k + f) % 6]
        col = oscuro if k < alto // 3 else (medio if k < alto - 2 else claro)
        pon(c, ybase - k, xx, col)
        if alto // 4 <= k < alto - 3:
            pon(c, ybase - k, xx - lado, medio if col != oscuro else oscuro)


LLAMA = ["..l..", ".lm..", ".mlm.", "mmOm.", "mOOmm", ".OOm."]


def llama(c, x, ybase, alto, oscuro, medio, claro, espejo=False):
    """Lengua de fuego a los pies."""
    filas = LLAMA[-alto:] if alto <= len(LLAMA) else LLAMA
    for k, fila in enumerate(filas[::-1]):
        if espejo:
            fila = fila[::-1]
        for d, ch in enumerate(fila):
            if ch != ".":
                pon(c, ybase - k, x + d - 2, {"l": claro, "m": medio, "O": oscuro}[ch])


def aura(c, f, fin, oscuro, medio, claro, fuerte=False):
    """Aura de Haki: llamas a los pies y estelas que suben por los costados."""
    ys, xs = np.nonzero(c != T)
    x0, x1 = xs.min(), xs.max()
    s = f % 2
    llama(c, x0 - 1, fin, 5 + s, oscuro, medio, claro)
    llama(c, x1 + 1, fin, 6 - s, oscuro, medio, claro, espejo=True)
    estela(c, x0 - 3, fin - 3, (17 if fuerte else 12) + s, f, -1, oscuro, medio, claro)
    estela(c, x1 + 3, fin - 3, (18 if fuerte else 13) - s, f + 3, 1, oscuro, medio, claro)
    if fuerte:
        estela(c, x0 - 6, fin - 1, 9, f + 2, -1, oscuro, medio, claro)
        estela(c, x1 + 6, fin - 1, 9, f + 5, 1, oscuro, medio, claro)


def guardar(fotos, pal, ruta_png, ruta_pal):
    im = Image.fromarray(np.hstack(fotos).astype(np.uint8), "P")
    plano = []
    for col in pal:
        plano += list(col)
    im.putpalette(plano + [0] * (768 - len(plano)))
    im.save(ruta_png)
    with open(ruta_pal, "w") as fh:
        fh.write("JASC-PAL\r\n0100\r\n16\r\n")
        for r, g, b in pal:
            fh.write("%d %d %d\r\n" % (r, g, b))


def muestra(hechas, paletas, ruta, esc=5, fondo=(120, 184, 96)):
    """Lámina: una fila por forma, los 9 fotogramas."""
    c = Image.new("RGB", (9 * 32 * esc, len(hechas) * 32 * esc), fondo)
    for i, forma in enumerate(hechas):
        pal = paletas[forma]
        for f, a in enumerate(hechas[forma]):
            rgb = np.array([pal[v] for v in a.flatten()], np.uint8).reshape(32, 32, 3)
            rgb[a == T] = fondo
            c.paste(Image.fromarray(rgb).resize((32 * esc, 32 * esc), 0), (f * 32 * esc, i * 32 * esc))
    c.save(ruta)
