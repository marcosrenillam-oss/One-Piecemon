#!/usr/bin/env python3
"""Redibuja en español las etiquetas pintadas dentro de graphics/summary_screen/tiles.png
(PROFILE, ABILITY, TRAINER MEMO, ITEM...). Usa la misma letra 5x7 con sombra.
Es idempotente: borra el texto (colores 2 y 6) de cada etiqueta y lo vuelve a escribir.

Uso: python3 op_tools/sprites/etiquetas_ficha.py
"""
import os
from collections import Counter
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
RUTA = os.path.join(RAIZ, "graphics/summary_screen/tiles.png")
TINTA, SOMBRA = 2, 6

F = {
    "A": ".###. #...# #...# #...# ##### #...# #...#",
    "B": "####. #...# #...# ####. #...# #...# ####.",
    "C": ".###. #...# #.... #.... #.... #...# .###.",
    "D": "####. #...# #...# #...# #...# #...# ####.",
    "E": "##### #.... #.... ####. #.... #.... #####",
    "F": "##### #.... #.... ####. #.... #.... #....",
    "H": "#...# #...# #...# ##### #...# #...# #...#",
    "I": "##### ..#.. ..#.. ..#.. ..#.. ..#.. #####",
    "J": "..### ...#. ...#. ...#. ...#. #..#. .##..",
    "L": "#.... #.... #.... #.... #.... #.... #####",
    "N": "#...# ##..# #.#.# #..## #...# #...# #...#",
    "O": ".###. #...# #...# #...# #...# #...# .###.",
    "P": "####. #...# #...# #...# ####. #.... #....",
    "R": "####. #...# #...# #...# ####. #..#. #...#",
    "S": ".###. #...# #.... .###. ....# #...# .###.",
    "T": "##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..",
    "V": "#...# #...# #...# #...# .#.#. .#.#. ..#..",
    "X": "#...# #...# .#.#. ..#.. .#.#. #...# #...#",
    ".": "..... ..... ..... ..... ..... ..... .#...",
}

# (x, y, ancho de la etiqueta, x del texto, texto)
ETIQUETAS = [
    (0, 64, 72, 2, "PERFIL"),
    (0, 72, 72, 2, "HABILIDAD"),
    (0, 88, 72, 2, "ESTADO"),
    (0, 96, 72, 2, "TECNICAS"),
    (0, 104, 80, 2, "DESCRIPCION"),
    (0, 112, 72, 2, "BITACORA"),
    (72, 64, 46, 74, "OBJETO"),
    (72, 72, 46, 74, "TROFEOS"),
    (72, 80, 46, 74, "VALORES"),
    (72, 88, 46, 74, "EXP."),
    (80, 96, 46, 82, "EFECTO"),
]


def main():
    im = Image.open(RUTA)
    px = im.load()
    for x0, y0, w, tx, texto in ETIQUETAS:
        caja = [(x, y) for x in range(x0, x0 + w) for y in range(y0, y0 + 8)]
        fondo = Counter(px[p] for p in caja if px[p] not in (TINTA, SOMBRA)).most_common(1)[0][0]
        for p in caja:
            if px[p] in (TINTA, SOMBRA):
                px[p] = fondo
        tinta = set()
        for k, ch in enumerate(texto):
            filas = F[ch].split()
            for j, fila in enumerate(filas):
                for i, c in enumerate(fila):
                    if c == "#":
                        tinta.add((tx + 6 * k + i, y0 + j))
        assert max(x for x, _ in tinta) + 1 < x0 + w, texto
        for (x, y) in tinta:
            for dx, dy in ((1, 0), (0, 1), (1, 1)):
                q = (x + dx, y + dy)
                if q not in tinta and q[1] < y0 + 8:
                    px[q] = SOMBRA
        for p in tinta:
            px[p] = TINTA
    im.save(RUTA)
    print("Etiquetas de la ficha redibujadas:", ", ".join(e[4] for e in ETIQUETAS))


if __name__ == "__main__":
    main()
