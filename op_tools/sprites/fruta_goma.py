#!/usr/bin/env python3
"""Escena de la Fruta Goma Goma: dos dibujos que se enseñan en un recuadro (showmonpic).

  graphics/pokemon/onepiece/fruta_goma/   la Fruta del Diablo (morada con remolinos)
  graphics/pokemon/onepiece/luffy_goma/   Luffy estirándose la mejilla: ¡BOIIING!

Cada carpeta tiene front.png (64x64) y normal.pal. Se registran como dos huecos de
especie que no se usan en combate (SPECIES_OP_FRUTA_GOMA y SPECIES_OP_LUFFY_GOMA).
Uso: python3 op_tools/sprites/fruta_goma.py [--preview salida.png]
"""
import math
import os
import sys
import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
D_FRUTA = os.path.join(RAIZ, "graphics/pokemon/onepiece/fruta_goma")
D_LUFFY = os.path.join(RAIZ, "graphics/pokemon/onepiece/luffy_goma")
LUFFY = os.path.join(RAIZ, "graphics/pokemon/onepiece/luffy/anim_front.png")

PAL_FRUTA = [
    (115, 197, 164),  # 0 transparente
    (24, 16, 40),     # 1 contorno
    (72, 32, 112),    # 2 morado oscuro
    (112, 56, 160),   # 3 morado
    (152, 96, 200),   # 4 morado claro
    (200, 160, 232),  # 5 remolino claro
    (240, 224, 255),  # 6 brillo
    (40, 96, 40),     # 7 tallo oscuro
    (80, 152, 64),    # 8 tallo
    (136, 200, 96),   # 9 tallo claro
    (120, 80, 40),    # 10 madera del cofre
    (176, 128, 64),   # 11 madera clara
    (240, 200, 80),   # 12 dorado
    (80, 48, 24),     # 13 madera oscura
    (255, 255, 255),  # 14 blanco
    (16, 16, 16),     # 15 negro
]


def fruta():
    a = np.zeros((64, 64), np.uint8)
    cx, cy, r = 32, 34, 19
    for y in range(64):
        for x in range(64):
            dx, dy = (x + 0.5 - cx) / r, (y + 0.5 - cy) / (r * 0.92)
            d = math.hypot(dx, dy)
            if d > 1:
                continue
            # remolinos: espirales en la piel de la fruta
            ang = math.atan2(dy, dx)
            esp = (ang * 3 + d * 11) % (2 * math.pi)
            luz = -dx * 0.55 - dy * 0.75
            base = 4 if luz > 0.35 else 3 if luz > -0.35 else 2
            if esp < 0.9 and d < 0.93:
                base = min(base + 1, 5)
            a[y, x] = base
    # brillo
    for (x, y) in ((24, 24), (25, 24), (24, 25), (26, 23), (23, 26)):
        a[y, x] = 6
    # tallo rizado arriba
    for t in np.linspace(0, 1, 40):
        x = 32 + 7 * math.sin(t * 5.5)
        y = 16 - 10 * t
        for k in range(2):
            xi, yi = int(round(x)) + k, int(round(y))
            if 0 <= xi < 64 and 0 <= yi < 64:
                a[yi, xi] = 8 if k == 0 else 7
    # hojita
    for y in range(10, 15):
        for x in range(36, 44):
            if ((x - 40) / 4.2) ** 2 + ((y - 12.5) / 2.2) ** 2 <= 1:
                a[y, x] = 9 if y < 12 else 8
    # contorno
    b = a.copy()
    for y in range(64):
        for x in range(64):
            if a[y, x] == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    X, Y = x + dx, y + dy
                    if 0 <= X < 64 and 0 <= Y < 64 and a[Y, X] not in (0, 1):
                        b[y, x] = 1
                        break
    # cofre abierto debajo (asoma el borde)
    for y in range(52, 62):
        for x in range(12, 52):
            if b[y, x] == 0 or y >= 55:
                b[y, x] = 13 if y in (52, 61) or x in (12, 51) else (11 if y < 55 else 10)
    for x in range(12, 52):
        b[56, x] = 12
    b[57:60, 30:34] = 12
    b[58, 31:33] = 13
    return b


def luffy_goma():
    im = Image.open(LUFFY)
    pal = im.getpalette()[:48]
    pal = [tuple(pal[i:i + 3]) for i in range(0, 48, 3)]
    a = np.array(im)[:64].copy()
    PIEL, PIEL2, PIEL3, CONT, ROJO, BLANCO = 1, 2, 3, 15, 13, 14
    # mejilla estirada: una banda de piel desde la cara hasta la derecha
    x0, y0, x1, y1 = 34, 21, 57, 15
    n = x1 - x0
    for i in range(n + 1):
        x = x0 + i
        yc = y0 + (y1 - y0) * i / n
        grosor = 3.2 - 1.2 * math.sin(math.pi * i / n)      # más fina en el medio
        for y in range(int(yc - grosor) - 1, int(yc + grosor) + 2):
            if not (0 <= y < 64 and 0 <= x < 64):
                continue
            d = abs(y - yc)
            if d <= grosor:
                a[y, x] = PIEL if y < yc - 0.5 else (PIEL2 if d < grosor - 0.8 else PIEL3)
            elif d <= grosor + 1.2:
                a[y, x] = CONT
    # mano que pellizca al final
    for y in range(10, 22):
        for x in range(54, 64):
            d = ((x - 58.5) / 4.6) ** 2 + ((y - 15.5) / 5.2) ** 2
            if d <= 1:
                a[y, x] = PIEL2 if d > 0.55 else PIEL
            elif d <= 1.35 and a[y, x] in (0,):
                a[y, x] = CONT
    for y in (13, 16):
        a[y, 56:61] = PIEL3
    # boca abierta de sorpresa
    a[23:26, 27:31] = CONT
    a[24, 28:30] = ROJO
    # líneas de "¡BOING!" (movimiento)
    for (x, y) in ((40, 9), (41, 8), (46, 7), (47, 6), (52, 6), (52, 5)):
        a[y, x] = BLANCO
    return a, pal


def guardar(a, pal, carpeta):
    os.makedirs(carpeta, exist_ok=True)
    im = Image.fromarray(a, "P")
    im.putpalette([v for c in pal for v in c] + [0] * (768 - 48))
    im.save(os.path.join(carpeta, "front.png"))
    with open(os.path.join(carpeta, "normal.pal"), "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n")
        for c in pal:
            f.write("%d %d %d\n" % c)
    return im


def main():
    f = guardar(fruta(), PAL_FRUTA, D_FRUTA)
    lg, pal = luffy_goma()
    l = guardar(lg, pal, D_LUFFY)
    print("Fruta Goma Goma y Luffy estirado listos")
    if "--preview" in sys.argv:
        img = Image.new("RGB", (64 * 4 * 2 + 10, 256), (40, 40, 48))
        img.paste(f.convert("RGB").resize((256, 256), 0), (0, 0))
        img.paste(l.convert("RGB").resize((256, 256), 0), (266, 0))
        img.save(sys.argv[-1])


if __name__ == "__main__":
    main()
