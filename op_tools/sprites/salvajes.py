#!/usr/bin/env python3
"""Personajes salvajes de la hierba: MARINE raso y BANDIDO de la montaña.

Se hacen a partir de dos entrenadores de Rojo Fuego (marinero saludando y ladrón
con saco), recoloreados y retocados al estilo One Piece:
  - Marine: gorra blanca con banda azul de la Marina, pañuelo azul claro.
  - Bandido: camisa sucia, pañuelo rojo en la cabeza, saco de botín y navaja.

Genera en graphics/pokemon/onepiece/<marine|bandido>/:
  anim_front.png (64x128, 2 fotogramas), back.png, icon.png (32x64), normal.pal, shiny.pal

Uso: python3 op_tools/sprites/salvajes.py [--preview salida.png]
"""
import os, sys
import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rey_marino import a_png, jasc, leer_jasc, a_paleta  # noqa: E402

FONDO = (115, 197, 164)


def base(nombre):
    im = Image.open(os.path.join(RAIZ, "graphics/trainers/front_pics/%s.png" % nombre))
    pal = [tuple(im.getpalette()[i * 3:i * 3 + 3]) for i in range(16)]
    return np.array(im, np.uint8)[:64, :64].copy(), pal


def marine():
    a, pal = base("sailor_frlg")
    pal[0] = FONDO
    pal[10] = (140, 190, 240)   # pañuelo azul claro de la Marina
    pal[11] = (64, 112, 196)
    pal[9] = (24, 40, 96)       # banda de la gorra
    # banda azul en la gorra (filas 4-5 sobre la parte blanca)
    for y in (4, 5):
        for x in range(26, 44):
            if a[y, x] in (2, 3, 4):
                a[y, x] = 9 if y == 5 else 7
    # "letras" de MARINE: motas blancas sobre la banda
    for x in range(29, 41, 2):
        if a[5, x] == 9:
            a[5, x] = 2
    shiny = list(pal)
    shiny[10], shiny[11] = (238, 90, 70), (170, 50, 40)   # pañuelo rojo (oficial)
    return a, pal, shiny


def bandido():
    a, pal = base("burglar_frlg")
    pal[0] = FONDO
    # camisa y gorra -> tela sucia color arena
    pal[6], pal[7], pal[8], pal[9] = (226, 206, 168), (200, 176, 136), (166, 140, 104), (120, 96, 72)
    pal[10] = (150, 36, 40)                          # pañuelo y botas: rojo oscuro
    pal[11], pal[12], pal[13], pal[14], pal[15] = (178, 128, 80), (140, 96, 60), (206, 160, 104), (160, 112, 68), (104, 70, 44)
    pal[5] = (84, 64, 60)
    # pañuelo rojo en la cabeza: lo que era gorra (filas 7-15, tonos grises de la gorra)
    for y in range(6, 16):
        for x in range(18, 40):
            if a[y, x] in (6, 7, 8, 9):
                a[y, x] = 10 if a[y, x] in (8, 9) else 3 if False else 10
    for y in range(6, 16):
        for x in range(18, 40):
            if a[y, x] == 10 and (x + y) % 5 == 0:
                a[y, x] = 2          # lunares blancos del pañuelo
    pal[2] = (255, 222, 205)
    # navaja en la mano derecha (arriba a la derecha)
    for i in range(7):
        x, y = 44 + i // 2, 21 - i
        if 0 <= y < 64 and a[y, x] == 0:
            a[y, x] = 7
        if 0 <= y < 64 and a[y, x + 1] == 0:
            a[y, x + 1] = 1
    shiny = list(pal)
    shiny[10] = (40, 70, 150)  # pañuelo azul
    return a, pal, shiny


def frames(a):
    f1 = np.zeros_like(a)
    f1[1:] = a[:-1]           # respira: baja un píxel
    return np.vstack([a, f1])


def icono(a, pal, icono_pal):
    im = Image.fromarray(a, "P"); im.putpalette([v for c in pal for v in c])
    ys, xs = np.nonzero(a)
    caja = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    lado = max(caja[2] - caja[0], caja[3] - caja[1])
    cx, cy = (caja[0] + caja[2]) // 2, (caja[1] + caja[3]) // 2
    rec = im.crop((cx - lado // 2, cy - lado // 2, cx - lado // 2 + lado, cy - lado // 2 + lado))
    rec = rec.resize((30, 30), Image.NEAREST)
    ic = np.zeros((32, 32), np.uint8)
    ic[1:31, 1:31] = np.array(rec, np.uint8)
    ic = a_paleta(ic, pal, icono_pal)
    ic2 = np.zeros_like(ic); ic2[1:] = ic[:-1]
    return np.vstack([ic, ic2])


def main():
    icono_pal = leer_jasc(os.path.join(RAIZ, "graphics/pokemon/icon_palettes/pal0.pal"))
    salidas = {}
    for nombre, fn in (("marine", marine), ("bandido", bandido)):
        dest = os.path.join(RAIZ, "graphics/pokemon/onepiece", nombre)
        os.makedirs(dest, exist_ok=True)
        a, pal, shiny = fn()
        a_png(frames(a), pal, os.path.join(dest, "anim_front.png"))
        a_png(a[:, ::-1].copy(), pal, os.path.join(dest, "back.png"))
        a_png(icono(a, pal, icono_pal), icono_pal, os.path.join(dest, "icon.png"))
        jasc(os.path.join(dest, "normal.pal"), pal)
        jasc(os.path.join(dest, "shiny.pal"), shiny)
        salidas[nombre] = (a, pal)
        print(nombre, "->", dest)
    if "--preview" in sys.argv:
        img = Image.new("RGB", (64 * 4 * 2 + 10, 64 * 4), (40, 40, 48))
        for k, (a, pal) in enumerate(salidas.values()):
            im = Image.fromarray(a, "P"); im.putpalette([v for c in pal for v in c])
            img.paste(im.convert("RGB").resize((256, 256), 0), (k * 266, 0))
        img.save(sys.argv[-1])


if __name__ == "__main__":
    main()
