#!/usr/bin/env python3
"""Más enemigos de la hierba de Foosha: PERRO callejero, GAVIOTA de las noticias
y PIRATA borracho.

  - Perro: perro callejero marrón con collar rojo (sobre una base de perro GBA).
  - Gaviota: la gaviota mensajera de One Piece, con gorra azul y cartera de periódicos.
  - Pirata: marinero grandullón convertido en pirata: pañuelo rojo con lunares,
    camiseta de rayas, pantalón marrón, nariz colorada y botella de ron en el puño.

Genera en graphics/pokemon/onepiece/<perro|gaviota|pirata>/:
  anim_front.png (64x128, 2 fotogramas), back.png, icon.png, normal.pal, shiny.pal
Uso: python3 op_tools/sprites/salvajes2.py [--preview salida.png]
"""
import os
import sys

import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rey_marino import a_png, jasc, leer_jasc  # noqa: E402
from salvajes import FONDO, frames, icono  # noqa: E402


def cargar(ruta, alto=64):
    im = Image.open(os.path.join(RAIZ, "graphics", ruta))
    pal = [tuple(im.getpalette()[i * 3:i * 3 + 3]) for i in range(16)]
    return np.array(im, np.uint8)[:alto, :64].copy(), pal


def contorno_nuevo(a, mascara, c=15):
    """Perfila en negro lo añadido (píxeles vacíos que tocan la máscara)."""
    h, w = a.shape
    for y in range(h):
        for x in range(w):
            if a[y, x] == 0 and not mascara[y, x]:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    X, Y = x + dx, y + dy
                    if 0 <= X < w and 0 <= Y < h and mascara[Y, X]:
                        a[y, x] = c
                        break


def perro():
    a, pal = cargar("pokemon/poochyena/anim_front_gba.png")
    pal[0] = FONDO
    # gris -> marrón de perro callejero
    pal[1], pal[9] = (236, 206, 156), (214, 176, 124)
    pal[5], pal[6] = (186, 136, 86), (146, 102, 62)
    pal[7], pal[8] = (98, 64, 42), (58, 38, 28)
    # ojos castaños y hocico negro (el original los tiene amarillos y rojos)
    pal[11], pal[10] = (110, 70, 36), (44, 26, 18)
    pal[12], pal[13], pal[3] = (44, 34, 34), (20, 16, 16), (110, 100, 100)
    # collar rojo en el cuello (color 4, libre en la base)
    pal[4] = (214, 40, 40)
    for y in range(22, 44):
        for x in range(26, 40):
            if 30.5 <= x + (y - 30) * 0.35 <= 32.5 and a[y, x] not in (0, 15, 8, 1):
                a[y, x] = 4
    shiny = list(pal)
    shiny[5], shiny[6], shiny[1], shiny[9] = (90, 90, 96), (64, 64, 72), (200, 200, 210), (160, 160, 172)
    return a, pal, shiny


def gaviota():
    a, pal = cargar("pokemon/wingull/anim_front_gba.png")
    pal[0] = FONDO
    pal[13] = (24, 40, 96)                          # gorra azul marino
    pal[14] = (150, 96, 52)                         # cartera de cuero
    nuevo = np.zeros_like(a, bool)
    # gorra de visera sobre la cabeza (cabeza en x 35-44, y 17-23)
    for y in range(13, 18):
        for x in range(35, 45):
            if (x - 39.5) ** 2 / 25 + (y - 17.5) ** 2 / 16 <= 1 and a[y, x] == 0:
                a[y, x] = 10 if y < 16 else 6; nuevo[y, x] = True
    for x in range(43, 48):
        if a[17, x] == 0:
            a[17, x] = 13; nuevo[17, x] = True
    for x in range(37, 42):
        a[15, x] = 5; nuevo[15, x] = True          # franja blanca
    # cartera colgando bajo el cuerpo con un periódico asomando
    for y in range(27, 34):
        for x in range(42, 50):
            if a[y, x] == 0 or y > 29:
                a[y, x] = 14 if y > 28 else 5; nuevo[y, x] = True
    for x in range(43, 49, 2):
        a[28, x] = 2
    a[30, 42:50] = 9
    # correa
    for i in range(6):
        y, x = 22 + i, 41 + i // 3
        if a[y, x] in (3, 4, 5):
            a[y, x] = 9
    contorno_nuevo(a, nuevo, 1)
    shiny = list(pal)
    shiny[13], shiny[10], shiny[6] = (160, 30, 30), (230, 80, 70), (170, 40, 40)
    return a, pal, shiny


def pirata():
    a, pal = cargar("trainers/front_pics/sailor.png")
    pal[0] = FONDO
    # pañuelo rojo con lunares (la gorra blanca y su banda)
    for y in range(0, 13):
        for x in range(26, 50):
            v = a[y, x]
            if v in (14, 9):
                a[y, x] = 12 if (x + y) % 6 else 14
            elif v in (5, 10):
                a[y, x] = 13
            elif v in (6, 7, 11):
                a[y, x] = 13
    # camiseta de rayas (torso)
    for y in range(17, 40):
        for x in range(12, 56):
            v = a[y, x]
            if v in (14, 9, 5, 10):
                raya = (y // 2) % 2 == 0
                a[y, x] = (6 if v in (14, 9) else 7) if raya else (14 if v == 14 else 9)
    # pantalón marrón
    for y in range(40, 64):
        for x in range(0, 64):
            v = a[y, x]
            if v in (14, 9):
                a[y, x] = 11
            elif v in (5,):
                a[y, x] = 10
    pal[11], pal[10], pal[5] = (176, 122, 72), (120, 80, 48), (140, 140, 150)
    pal[6], pal[7] = (60, 96, 176), (36, 58, 120)
    # nariz y mejillas coloradas
    for y, x in ((14, 37), (14, 38), (15, 37), (15, 38), (13, 33), (13, 42)):
        if a[y, x] in (1, 2, 3):
            a[y, x] = 12
    # botella de ron en el puño levantado
    nuevo = np.zeros_like(a, bool)
    for y in range(0, 9):
        for x in range(18, 23):
            ancho = 1 if y < 3 else 2
            if abs(x - 20) <= ancho and a[y, x] == 0:
                a[y, x] = 4 if x != 19 else 14
                if y == 0:
                    a[y, x] = 3
                nuevo[y, x] = True
    contorno_nuevo(a, nuevo, 15)
    shiny = list(pal)
    shiny[12], shiny[13] = (60, 160, 80), (30, 100, 50)
    return a, pal, shiny


def main():
    icono_pal = leer_jasc(os.path.join(RAIZ, "graphics/pokemon/icon_palettes/pal0.pal"))
    salidas = {}
    for nombre, fn in (("perro", perro), ("gaviota", gaviota), ("pirata", pirata)):
        dest = os.path.join(RAIZ, "graphics/pokemon/onepiece", nombre)
        os.makedirs(dest, exist_ok=True)
        a, pal, shiny = fn()
        a_png(frames(a), pal, os.path.join(dest, "anim_front.png"))
        a_png(a[:, ::-1].copy(), pal, os.path.join(dest, "back.png"))
        a_png(icono(a, pal, icono_pal), icono_pal, os.path.join(dest, "icon.png"))
        jasc(os.path.join(dest, "normal.pal"), pal)
        jasc(os.path.join(dest, "shiny.pal"), shiny)
        salidas[nombre] = (a, pal)
        print(nombre, "->", os.path.relpath(dest, RAIZ))
    if "--preview" in sys.argv:
        img = Image.new("RGB", (266 * 3, 256), (40, 40, 48))
        for k, (a, pal) in enumerate(salidas.values()):
            im = Image.fromarray(a, "P"); im.putpalette([v for c in pal for v in c] + [0] * 720)
            img.paste(im.convert("RGB").resize((256, 256), 0), (k * 266, 0))
        img.save(sys.argv[-1])


if __name__ == "__main__":
    main()
