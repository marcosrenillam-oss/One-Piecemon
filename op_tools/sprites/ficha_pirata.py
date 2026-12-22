#!/usr/bin/env python3
"""Ficha pirata: recolorea la pantalla de resumen (graphics/summary_screen/tiles.png)
con tonos de pergamino y madera en vez del verde/morado de Pokémon.

Cada color de las paletas 0-5 se lleva a una rampa según su luminosidad:
  - morados/rosas (cabeceras, pestañas) -> madera roja de barco
  - el resto (fondos, paneles, marcos)   -> pergamino
Las paletas 6 y 7 (texto e iconos) no se tocan.
Es idempotente: guarda los colores originales en ficha_pirata_original.pal la
primera vez y siempre recolorea a partir de ellos.

Uso: python3 op_tools/sprites/ficha_pirata.py
"""
import colorsys
import os
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
RUTA = os.path.join(RAIZ, "graphics/summary_screen/tiles.png")
ORIG = os.path.join(RAIZ, "op_tools/sprites/originales/ficha_pirata_original.pal")

PERGAMINO = [(52, 30, 16), (112, 72, 40), (176, 132, 80), (222, 190, 136), (246, 228, 186), (255, 248, 224)]
MADERA = [(48, 16, 12), (104, 34, 22), (156, 58, 34), (204, 104, 60), (236, 168, 112), (252, 220, 176)]


def rampa(colores, t):
    t = max(0.0, min(1.0, t)) * (len(colores) - 1)
    i = min(int(t), len(colores) - 2)
    f = t - i
    a, b = colores[i], colores[i + 1]
    return tuple(int(round(a[k] + (b[k] - a[k]) * f)) for k in range(3))


def convertir(c):
    r, g, b = (v / 255 for v in c)
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    lum = 0.30 * r + 0.55 * g + 0.15 * b
    morado = s > 0.25 and (0.70 <= h <= 0.95)
    return rampa(MADERA if morado else PERGAMINO, lum * 1.05)


def main():
    im = Image.open(RUTA)
    pal = im.getpalette()[:128 * 3]
    if os.path.exists(ORIG):
        with open(ORIG) as f:
            orig = [int(x) for x in f.read().split()]
    else:
        orig = pal[:]
        os.makedirs(os.path.dirname(ORIG), exist_ok=True)
        with open(ORIG, "w") as f:
            f.write(" ".join(map(str, orig)))
    nueva = orig[:]
    for p in range(6):
        for i in range(1, 16):
            k = (p * 16 + i) * 3
            nueva[k:k + 3] = convertir(tuple(orig[k:k + 3]))
    im.putpalette(nueva + im.getpalette()[128 * 3:])
    im.save(RUTA)
    print("Ficha pirata: paletas 0-5 en pergamino y madera")


if __name__ == "__main__":
    main()
