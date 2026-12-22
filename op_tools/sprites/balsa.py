#!/usr/bin/env python3
"""La balsa de Luffy: su primera embarcación, en el mismo estilo plano del Red Force.

Sustituye dos gráficos de Pokémon:
  graphics/object_events/pics/misc/mr_brineys_boat.png  la balsa amarrada en el muelle
      de Foosha (con mástil y vela), paleta NPC 3. 3 fotogramas 32x32: abajo, arriba, lado.
  graphics/field_effects/pics/surf_blob.png  la balsa sobre la que navega el jugador
      (sin mástil para no tapar a Luffy), paleta del jugador. 3 fotogramas 32x32.

Más adelante se podrá cambiar de barco según avance la historia (ver HOJA_DE_RUTA.md).
Uso: python3 op_tools/sprites/balsa.py [--preview salida.png]
"""
import os
import sys
import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
MUELLE = os.path.join(RAIZ, "graphics/object_events/pics/misc/mr_brineys_boat.png")
NAVEGAR = os.path.join(RAIZ, "graphics/field_effects/pics/surf_blob.png")
PAL_NPC3 = os.path.join(RAIZ, "graphics/object_events/palettes/npc_3.pal")
PAL_JUGADOR = os.path.join(RAIZ, "graphics/object_events/palettes/may.pal")

# Colores simbólicos -> RGB deseado (se busca el más parecido en cada paleta)
COL = {
    ".": None,
    "k": (16, 16, 16),       # contorno
    "M": (82, 40, 16),       # madera muy oscura (grietas)
    "m": (140, 80, 40),      # madera
    "c": (205, 130, 80),     # madera clara
    "l": (255, 205, 150),    # corte del tronco / brillo
    "s": (250, 240, 200),    # vela
    "S": (200, 196, 180),    # sombra de la vela
    "y": (240, 200, 80),     # cuerda
    "r": (200, 40, 40),      # banderín rojo
}


def leer_pal(ruta):
    v = open(ruta).read().split()
    n = [int(x) for x in v[3:3 + 48]]
    return [tuple(n[i * 3:i * 3 + 3]) for i in range(16)]


def a_indices(filas, pal):
    h, w = len(filas), len(filas[0])
    a = np.zeros((h, w), np.uint8)
    cache = {}
    for y, f in enumerate(filas):
        assert len(f) == w, (y, len(f), w)
        for x, ch in enumerate(f):
            rgb = COL[ch]
            if rgb is None:
                continue
            if ch not in cache:
                cache[ch] = min(range(1, 16), key=lambda j: sum((p - q) ** 2 for p, q in zip(rgb, pal[j])))
            a[y, x] = cache[ch]
    return a


def lienzo():
    return [["."] * 32 for _ in range(32)]


def poner(c, x, y, ch):
    if 0 <= x < 32 and 0 <= y < 32:
        c[y][x] = ch


def rect(c, x0, y0, x1, y1, ch):
    for y in range(y0, y1):
        for x in range(x0, x1):
            poner(c, x, y, ch)


def contorno(c):
    lleno = [[c[y][x] != "." for x in range(32)] for y in range(32)]
    for y in range(32):
        for x in range(32):
            if not lleno[y][x]:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    X, Y = x + dx, y + dy
                    if 0 <= X < 32 and 0 <= Y < 32 and lleno[Y][X] and c[Y][X] != "k":
                        c[y][x] = "k"
                        break


def troncos_arriba(c, y0, y1, x0=6, x1=26):
    """Balsa vista desde arriba (en vertical): troncos a lo largo, de y0 a y1."""
    n = (x1 - x0) // 4
    for i in range(n):
        xa = x0 + i * 4
        rect(c, xa, y0, xa + 4, y1, "m")
        for y in range(y0, y1):
            poner(c, xa, y, "M" if i else "m")
            poner(c, xa + 1, y, "c")
            if (y * 7 + i * 3) % 9 == 0:
                poner(c, xa + 2, y, "M")
        poner(c, xa + 1, y0, "l"); poner(c, xa + 2, y0, "l")       # cortes de los troncos
        poner(c, xa + 1, y1 - 1, "c"); poner(c, xa + 2, y1 - 1, "c")
    for yy in (y0 + 2, y1 - 3):                                   # cuerdas
        for x in range(x0, x0 + n * 4):
            poner(c, x, yy, "y")


def troncos_lado(c, y0, x0=3, x1=29):
    """Balsa vista de lado: troncos apilados (se ven los cortes redondos delante)."""
    rect(c, x0, y0, x1, y0 + 5, "m")
    for x in range(x0, x1):
        poner(c, x, y0, "c")
        poner(c, x, y0 + 4, "M")
        if x % 6 == 0:
            poner(c, x, y0 + 2, "M")
    for x in (x0, x1 - 1):                                       # cortes en los extremos
        for y in range(y0 + 1, y0 + 4):
            poner(c, x, y, "l")
    for x in (x0 + 5, x1 - 6):                                   # cuerdas
        for y in range(y0, y0 + 5):
            poner(c, x, y, "y")


def vela_frente(c, cx, y0, y1, ancho):
    rect(c, cx - ancho, y0, cx + ancho + 1, y1, "s")
    for y in range(y0, y1):
        poner(c, cx + ancho, y, "S")
    for x in range(cx - ancho, cx + ancho + 1):
        poner(c, x, y1 - 1, "S")


def con_mastil(vista):
    c = lienzo()
    if vista == "lado":
        troncos_lado(c, 24)
        for y in range(5, 24):                       # mástil
            poner(c, 15, y, "M")
        rect(c, 16, 7, 25, 20, "s")                  # vela hinchada hacia la izquierda
        for y in range(7, 20):
            poner(c, 24, y, "S")
        for x in range(16, 25):
            poner(c, x, 19, "S")
        poner(c, 16, 4, "r"); poner(c, 17, 4, "r"); poner(c, 16, 5, "r")   # banderín
        for k in range(8):                           # cabo
            poner(c, 15 - k, 6 + k * 2, "y")
    else:
        troncos_arriba(c, 19, 29, 4, 28)
        for y in range(3, 24):
            poner(c, 15, y, "M"); poner(c, 16, y, "m")
        if vista == "abajo":
            vela_frente(c, 16, 5, 16, 7)
        else:
            vela_frente(c, 16, 6, 15, 6)
            for y in range(6, 15):                   # se ve el palo por detrás de la vela
                poner(c, 15, y, "M")
        poner(c, 17, 2, "r"); poner(c, 18, 2, "r"); poner(c, 17, 3, "r")
    contorno(c)
    return ["".join(f) for f in c]


def sin_mastil(vista):
    c = lienzo()
    if vista == "lado":
        troncos_lado(c, 20, 2, 30)
        poner(c, 27, 19, "M"); poner(c, 28, 18, "M"); poner(c, 29, 17, "c")   # remo
    else:
        troncos_arriba(c, 15, 29, 4, 28)
    contorno(c)
    return ["".join(f) for f in c]


def guardar(frames, pal, ruta):
    a = np.hstack(frames)
    im = Image.fromarray(a, "P")
    im.putpalette([v for c in pal for v in c] + [0] * (768 - 48))
    im.save(ruta)
    return im


def main():
    npc3, jug = leer_pal(PAL_NPC3), leer_pal(PAL_JUGADOR)
    vistas = ("abajo", "arriba", "lado")
    m = guardar([a_indices(con_mastil(v), npc3) for v in vistas], npc3, MUELLE)
    n = guardar([a_indices(sin_mastil(v), jug) for v in vistas], jug, NAVEGAR)
    print("Balsa de Luffy ->", os.path.relpath(MUELLE, RAIZ), "y", os.path.relpath(NAVEGAR, RAIZ))
    if "--preview" in sys.argv:
        img = Image.new("RGB", (96 * 4 * 2 + 20, 32 * 4), (40, 40, 48))
        img.paste(m.convert("RGB").resize((384, 128), 0), (0, 0))
        img.paste(n.convert("RGB").resize((384, 128), 0), (404, 0))
        img.save(sys.argv[-1])


if __name__ == "__main__":
    main()
