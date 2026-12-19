#!/usr/bin/env python3
"""Borrador v0 del sprite de mapa de Luffy, derivado del de Brendan.

Recolorea la paleta (sombrero de paja, chaleco rojo, pelo negro, pantalón azul)
y remapea algunos píxeles (ojos, pantalón) a índices libres de la paleta.
Uso: python3 op_tools/sprites/luffy_overworld.py   (desde la raíz del repo)
Lee siempre los originales de op_tools/sprites/originales, así se puede re-ejecutar.
"""
import os
from PIL import Image

BASE = "graphics/object_events/pics/people/brendan"
PAL = "graphics/object_events/palettes"
ORIG = "op_tools/sprites/originales"  # PNG originales de Brendan

LUFFY_PAL = [
    (115, 197, 164),  # 0 transparente
    (255, 213, 180),  # 1 piel clara
    (255, 197, 148),  # 2 piel
    (222, 148, 115),  # 3 piel sombra
    (48, 40, 56),     # 4 pelo negro / contorno
    (140, 96, 40),    # 5 contorno del sombrero
    (32, 24, 40),     # 6 ojos
    (64, 96, 200),    # 7 pantalón azul
    (200, 40, 40),    # 8 chaleco rojo
    (240, 200, 80),   # 9 paja
    (232, 48, 40),    # 10 cinta roja
    (160, 24, 24),    # 11 cinta sombra
    (255, 98, 90),    # 12 rojo claro
    (150, 30, 30),    # 13 rojo oscuro
    (255, 240, 160),  # 14 brillo paja
    (0, 0, 0),        # 15 contorno
]


# Sombrero de paja dibujado a mano (8 filas x 16 columnas), por orientación.
# '.' = transparente; resto = índice hexadecimal de la paleta.
HAT_DOWN = """
................
.....FFFFFF.....
....F99999EF....
....F9999E9F....
....FAAAAAAF....
.FFFBBAAAABBFFF.
F9999999999999EF
.FF5555555555FF.
"""
HAT_UP = """
................
.....FFFFFF.....
....F99999EF....
....F999999F....
....FAAAAAAF....
.FFFBAAAAAABFFF.
F9999999999999EF
.FF5555555555FF.
"""
HAT_SIDE = """
................
......FFFFF.....
.....F9999EF....
.....F99999F....
.....FAAAAAF....
..FFFBAAAAABFF..
.F99999999999EF.
..F555555555FF..
"""
# Pelo de Luffy niño (sin sombrero), para el prólogo
HAIR_DOWN = """
................
................
.....F.F..F.....
....F4F4FF4F....
...F44444444F...
...F44444444F...
..F4444444444F..
..F4F44444F44F..
"""
HAIR_UP = """
................
................
.....F.F..F.....
....F4F4FF4F....
...F44444444F...
..F4444444444F..
..F4444444444F..
..F4444444444F..
"""
HAIR_SIDE = """
................
................
......F.F.F.....
.....F4F4F4F....
....F4444444F...
...F44444444F...
...F444444444F..
...F44F4444F4F..
"""
ORDER_KID = [HAIR_DOWN, HAIR_UP, HAIR_SIDE, HAIR_DOWN, HAIR_DOWN, HAIR_UP, HAIR_UP, HAIR_SIDE, HAIR_SIDE]
ORDER = [HAT_DOWN, HAT_UP, HAT_SIDE, HAT_DOWN, HAT_DOWN, HAT_UP, HAT_UP, HAT_SIDE, HAT_SIDE]

def parse(g):
    return [row for row in g.strip("\n").split("\n")]

def paste_hats(im, order=None):
    order = order or ORDER
    px = im.load()
    w, h = im.size
    for f in range(w // 16):
        x0 = f * 16
        top = next(y for y in range(h) if any(px[x0 + x, y] for x in range(16)))
        top -= 1  # la fila 0 del dibujo es margen
        rows = parse(order[f % 9])
        for dy, row in enumerate(rows):
            for dx, ch in enumerate(row):
                y = top + dy
                if 0 <= y < h:
                    px[x0 + dx, y] = 0 if ch == "." else int(ch, 16)
        # restos del gorro de Brendan bajo el ala -> pelo negro
        for y in range(top + len(rows), min(h, top + len(rows) + 4)):
            for dx in range(16):
                if px[x0 + dx, y] in (5, 9, 10, 11, 14):
                    px[x0 + dx, y] = 4
        # ojos (relativos a la cabeza, sirve también para correr)
        for y in range(top + len(rows), min(h, top + len(rows) + 5)):
            for dx in range(16):
                if px[x0 + dx, y] == 8:
                    px[x0 + dx, y] = 6

DIR_FRAMES = ["d", "u", "s", "d", "d", "u", "u", "s", "s"]


def chaleco_abierto(im):
    """Chaleco rojo sin mangas: brazos al aire y pecho abierto (de frente)."""
    px = im.load()
    w, h = im.size
    for f in range(w // 16):
        x0 = f * 16
        filas = [y for y in range(h) if any(px[x0 + x, y] == 8 for x in range(16))]
        if not filas:
            continue
        r0 = filas[0]
        # brazos: los tonos rojos de las mangas en los laterales pasan a piel
        for y in range(r0, r0 + 4):
            for x in range(16):
                v = px[x0 + x, y]
                lateral = x <= 3 or x >= 12
                if lateral and v == 12:
                    px[x0 + x, y] = 2
                elif lateral and v == 13:
                    px[x0 + x, y] = 3
        # pecho abierto en los fotogramas de frente
        if DIR_FRAMES[f % 9] == "d":
            for y in range(r0 + 1, r0 + 3):
                for x in (7, 8):
                    if px[x0 + x, y] in (8, 13):
                        px[x0 + x, y] = 2 if y > r0 + 1 else 3


def write_pal(path, cols):
    with open(path, "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n")
        for r, g, b in cols:
            f.write(f"{r} {g} {b}\n")

def remap(path, dest=None, order=None):
    orig = os.path.join(ORIG, "brendan_" + os.path.basename(path))
    im = Image.open(orig)
    px = im.load()
    w, h = im.size
    for x in range(w):
        for y in range(h):
            v = px[x, y]
            if 18 <= y <= 21 and v == 8:      # ojos -> índice 6
                px[x, y] = 6
            elif y >= 26 and v == 4:          # pantalón -> azul
                px[x, y] = 7
            elif y >= 29 and v in (10, 13):   # zapatos -> sandalias
                px[x, y] = 3
    paste_hats(im, order)
    chaleco_abierto(im)
    flat = [c for rgb in LUFFY_PAL for c in rgb]
    im.putpalette(flat)
    im.save(dest or path)

if __name__ == "__main__":
    for name in ("walking.png", "running.png"):
        remap(os.path.join(BASE, name))
    write_pal(os.path.join(PAL, "brendan.pal"), LUFFY_PAL)
    # Luffy niño (sin sombrero) sustituye a Aura/May: se usa con playerGender = FEMALE
    MAY = "graphics/object_events/pics/people/may"
    for name in ("walking.png", "running.png"):
        remap(os.path.join(BASE, name), os.path.join(MAY, name), ORDER_KID)
    write_pal(os.path.join(PAL, "may.pal"), LUFFY_PAL)
    print("Luffy v0 aplicado.")
