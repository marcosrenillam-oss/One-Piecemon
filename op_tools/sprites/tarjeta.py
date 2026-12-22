#!/usr/bin/env python3
"""Tarjeta del jugador como cartel pirata: cambia los rótulos pintados en
graphics/trainer_card/tiles.png ("TRAINER CARD" -> "SE BUSCA", "BADGES" -> "LOGROS").
Es idempotente: borra el rótulo entero y lo vuelve a escribir.

Uso: python3 op_tools/sprites/tarjeta.py
"""
import os
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
RUTA = os.path.join(RAIZ, "graphics/trainer_card/tiles.png")

GRANDE = {
    "S": ".#####. ##..... .#####. .....## ##...## .#####.",
    "E": "###### ##.... #####. ##.... ##.... ######",
    "B": "#####. ##..## #####. ##..## ##..## #####.",
    "U": "##..## ##..## ##..## ##..## ##..## .####.",
    "C": ".#####. ###..## ##..... ##..... ###..## .#####.",
    "A": "..###.. .##.##. ##...## ####### ##...## ##...##",
}
PEQUE = {
    "L": "##... ##... ##... ##... ##... #####",
    "O": ".####. ##..## ##..## ##..## ##..## .####.",
    "G": ".##### ##.... ##.### ##..## ##..## .#####",
    "R": "#####. ##..## #####. ####.. ##.##. ##..##",
    "S": ".#####. ##..... .#####. .....## .....## ######.",
}

# (fuente, texto, caja x0..x1 a limpiar, y0 del texto, filas, tinta, fondo, centrar)
ROTULOS = [
    (GRANDE, "SE BUSCA", (0, 91), 69, (67, 77), 15, 13, True),
    (PEQUE, "LOGROS", (48, 89), 1, (1, 7), 1, 10, False),
]


def main():
    im = Image.open(RUTA)
    px = im.load()
    for fuente, texto, (x0, x1), y0, (ya, yb), tinta, fondo, centrar in ROTULOS:
        for x in range(x0, x1 + 1):
            for y in range(ya, yb):
                if px[x, y] in (tinta, 8):
                    px[x, y] = fondo
        anchos = [4 if c == " " else len(fuente[c].split()[0]) for c in texto]
        total = sum(anchos) + len(anchos) - 1
        x = x0 + ((x1 - x0 + 1 - total) // 2 if centrar else 0)
        assert x + total - 1 <= x1, texto
        for c, w in zip(texto, anchos):
            if c != " ":
                for j, fila in enumerate(fuente[c].split()):
                    for i, v in enumerate(fila):
                        if v == "#":
                            px[x + i, y0 + j] = tinta
            x += w + 1
    im.save(RUTA)
    print("Rótulos de la tarjeta:", ", ".join(r[1] for r in ROTULOS))


if __name__ == "__main__":
    main()
