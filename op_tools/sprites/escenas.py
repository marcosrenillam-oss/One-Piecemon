#!/usr/bin/env python3
"""Ilustraciones de escenas del anime que se enseñan en un recuadro (showmonpic):

  navaja_escena/  la navaja con la que LUFFY se raja bajo el ojo (la cicatriz)
  mordisco/       el rey marino cerrando las fauces sobre el brazo de SHANKS
  sombrero/       el sombrero de paja que SHANKS le deja a LUFFY

Cada carpeta (graphics/pokemon/onepiece/<nombre>/) tiene front.png (64x64) y
normal.pal. Se registran como huecos de especie que no se usan en combate:
SPECIES_OP_NAVAJA_ESCENA, SPECIES_OP_MORDISCO y SPECIES_OP_SOMBRERO.
Uso: python3 op_tools/sprites/escenas.py [--preview salida.png]
"""
import os
import sys

import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
D = os.path.join(RAIZ, "graphics/pokemon/onepiece")
N = 64
yy, xx = np.mgrid[0:N, 0:N].astype(float)
FONDO = (115, 197, 164)


def elipse(cx, cy, rx, ry):
    return ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1.0


def capsula(x0, y0, x1, y1, r):
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((xx - x0) * dx + (yy - y0) * dy) / (dx * dx + dy * dy), 0, 1)
    return (xx - (x0 + t * dx)) ** 2 + (yy - (y0 + t * dy)) ** 2 <= r * r


def mover(m, dx, dy):
    out = np.zeros_like(m)
    ys = slice(max(dy, 0), N + min(dy, 0)); yd = slice(max(-dy, 0), N + min(-dy, 0))
    xs = slice(max(dx, 0), N + min(dx, 0)); xd = slice(max(-dx, 0), N + min(-dx, 0))
    out[ys, xs] = m[yd, xd]
    return out


def borde(m):
    return m & ~(mover(m, 1, 0) & mover(m, -1, 0) & mover(m, 0, 1) & mover(m, 0, -1))


def pintar(img, m, claro, medio, sombra, cont=1, luz=2):
    img[m] = medio
    img[m & ~mover(m, luz, luz)] = claro
    img[m & ~mover(m, -luz - 1, -luz - 1)] = sombra
    img[borde(m)] = cont


# ------------------------------------------------------------------ navaja
PAL_NAVAJA = [FONDO, (24, 18, 20), (250, 252, 255), (196, 204, 216), (128, 136, 152), (80, 86, 100),
              (150, 98, 56), (104, 64, 34), (196, 140, 84), (230, 190, 60), (220, 30, 30),
              (140, 12, 20), (255, 240, 160), (255, 255, 255), (0, 0, 0), (0, 0, 0)]


def navaja():
    img = np.zeros((N, N), np.uint8)
    # destellos de "¡ZAS!"
    for (x0, y0, x1, y1) in ((6, 10, 16, 14), (4, 22, 14, 22), (10, 2, 16, 8)):
        img[capsula(x0, y0, x1, y1, 1.0)] = 12
    # hoja (de arriba-izquierda hacia el centro) y mango
    hoja = np.zeros((N, N), bool)
    for i in range(30):
        t = i / 29
        cx, cy = 14 + 22 * t, 14 + 22 * t
        hoja |= elipse(cx, cy, 4.5 - 2.5 * (1 - t), 4.5 - 2.5 * (1 - t))
    hoja &= (xx - yy) >= -5
    pintar(img, hoja, 2, 3, 4)
    img[hoja & ~borde(hoja) & (np.abs(xx - yy - 2) <= 0.5)] = 13   # filo brillante
    guarda = capsula(32, 44, 44, 32, 3)
    pintar(img, guarda, 12, 9, 7)
    mango = capsula(42, 42, 56, 56, 5)
    pintar(img, mango & ~guarda, 8, 6, 7)
    img[mango & ~guarda & ~borde(mango) & ((xx + yy).astype(int) % 6 == 0)] = 7
    # sangre en la punta y gotas cayendo
    sangre = elipse(15, 15, 4, 3) & hoja
    img[sangre] = 10
    for (cx, cy, r) in ((12, 24, 2.2), (9, 31, 1.8), (13, 36, 1.4)):
        g = elipse(cx, cy, r, r * 1.3)
        pintar(img, g, 10, 10, 11)
    return img, PAL_NAVAJA


# ------------------------------------------------------------------ sombrero
PAL_SOMBRERO = [FONDO, (40, 24, 12), (255, 236, 140), (246, 208, 92), (214, 168, 52), (158, 112, 30),
                (220, 40, 36), (150, 20, 26), (255, 255, 255), (200, 232, 255), (120, 180, 230),
                (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)]


def sombrero():
    img = np.zeros((N, N), np.uint8)
    ala = elipse(32, 40, 29, 10)
    copa = elipse(32, 30, 16, 13) & (yy <= 40)
    pintar(img, ala, 2, 3, 5)
    img[ala & elipse(32, 38, 22, 6) & ~borde(ala)] = 4       # sombra de la copa sobre el ala
    pintar(img, copa, 2, 3, 4)
    cinta = copa & (yy >= 31) & (yy <= 36) & ~borde(copa)
    img[cinta] = 6
    img[cinta & (yy >= 35)] = 7
    trenza = (ala | copa) & ~borde(ala | copa) & ~cinta & (((xx.astype(int) + 2 * yy.astype(int)) % 7) == 0)
    img[trenza & (img == 3)] = 4
    # brillo y lágrimas (la promesa)
    img[capsula(22, 22, 26, 19, 0.8)] = 8
    for (cx, cy) in ((10, 14), (54, 12)):
        g = elipse(cx, cy, 2.5, 3.5) | (capsula(cx, cy - 6, cx, cy - 2, 0.7))
        pintar(img, g, 8, 9, 10)
    return img, PAL_SOMBRERO


# ------------------------------------------------------------------ mordisco
PAL_MORDISCO = [FONDO, (20, 40, 44), (156, 196, 172), (104, 150, 132), (70, 110, 102), (42, 72, 72),
                (248, 248, 240), (196, 184, 148), (88, 16, 32), (224, 104, 112), (30, 26, 34),
                (74, 62, 80), (200, 40, 40), (88, 160, 224), (200, 232, 255), (248, 216, 56)]


def mordisco():
    img = np.zeros((N, N), np.uint8)
    # agua salpicando abajo
    agua = (yy >= 50) & ((yy - 50) >= 2 * np.sin(xx / 4))
    img[agua] = 13
    img[agua & (yy <= 52)] = 14
    for (cx, cy, r) in ((8, 44, 2), (56, 42, 2.5), (48, 48, 1.5), (16, 47, 1.5)):
        img[elipse(cx, cy, r, r)] = 14
    # fauces del rey marino cerrándose (de la derecha)
    arriba = elipse(44, 22, 26, 14) & (yy <= 27)
    abajo = elipse(44, 37, 24, 10) & (yy >= 33)
    boca = elipse(40, 30, 20, 6)
    pintar(img, arriba, 2, 3, 5)
    pintar(img, abajo, 2, 3, 5)
    img[boca & ~arriba & ~abajo] = 8
    # dientes
    for x in range(22, 62, 4):
        d = (np.abs(xx - x) <= 1.5 - (yy - 27) * 0.5) & (yy >= 27) & (yy <= 30)
        img[d & ~abajo] = 6
        d2 = (np.abs(xx - x - 2) <= 1.5 - (33 - yy) * 0.5) & (yy <= 33) & (yy >= 30)
        img[d2 & ~arriba] = 6
    # cresta de púas sobre la cabeza
    for x in range(24, 62, 6):
        pua = (yy <= 12) & (yy >= 3) & (np.abs(xx - x) <= (yy - 3) * 0.45) & ~arriba
        pintar(img, pua, 3, 4, 5, luz=1)
    img[borde(arriba) & (yy < 14)] = 1
    # ojo furioso de pupila rasgada, ceja y orificio nasal
    img[elipse(50, 17, 3.2, 2.6)] = 15
    img[elipse(50, 17, 0.8, 2.4)] = 1
    img[capsula(45, 12, 55, 14, 0.7)] = 1
    img[elipse(29, 21, 1.2, 0.8)] = 1
    # brazo con la manga de la capa negra atrapado entre los dientes
    manga = capsula(4, 31, 26, 30, 5)
    pintar(img, manga, 11, 10, 10, cont=1, luz=1)
    img[manga & ~borde(manga) & (yy <= 28)] = 11
    # gotas rojas y onomatopeya de golpe
    for (cx, cy) in ((10, 40), (16, 44), (20, 39)):
        img[elipse(cx, cy, 1.5, 2)] = 12
    for (x0, y0, x1, y1) in ((6, 6, 12, 14), (16, 2, 18, 12), (2, 18, 10, 20)):
        img[capsula(x0, y0, x1, y1, 0.9)] = 15
    return img, PAL_MORDISCO


def guardar(img, pal, carpeta):
    dest = os.path.join(D, carpeta)
    os.makedirs(dest, exist_ok=True)
    im = Image.fromarray(img, "P")
    im.putpalette([v for c in pal for v in c] + [0] * (768 - 48))
    im.save(os.path.join(dest, "front.png"))
    with open(os.path.join(dest, "normal.pal"), "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n" + "".join("%d %d %d\n" % c for c in pal))
    return im


def main():
    hechas = []
    # el mordisco ya no se dibuja aquí: es el rey marino del usuario rugiendo
    # (op_tools/sprites/rey_marino_usuario.py)
    for nombre, fn in (("navaja_escena", navaja), ("sombrero", sombrero)):
        img, pal = fn()
        hechas.append(guardar(img, pal, nombre))
        print(nombre, "->", os.path.relpath(os.path.join(D, nombre), RAIZ))
    if "--preview" in sys.argv:
        out = Image.new("RGB", (3 * 266, 256), (40, 40, 48))
        for k, im in enumerate(hechas):
            out.paste(im.convert("RGB").resize((256, 256), 0), (k * 266, 0))
        out.save(sys.argv[-1])


if __name__ == "__main__":
    main()
