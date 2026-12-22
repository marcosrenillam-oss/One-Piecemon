#!/usr/bin/env python3
"""Etiquetas del botón L/R en combate en español: «VER ESTADO» y «INFO. ATAQUE».

Reescribe el texto (dos líneas de letra 3x5) de battle_status_window_l/r.png y
move_info_window_l/r.png conservando el marco y el dibujo del botón.
Uso: python3 op_tools/sprites/etiquetas_l.py
"""
import os
import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
D = os.path.join(RAIZ, "graphics/battle_interface")
FONDO, TINTA = 0xd, 0xb

LETRAS = {
    "A": ["###", "#.#", "###", "#.#", "#.#"], "D": ["##.", "#.#", "#.#", "#.#", "##."],
    "E": ["###", "#..", "##.", "#..", "###"], "F": ["###", "#..", "##.", "#..", "#.."],
    "I": ["###", ".#.", ".#.", ".#.", "###"], "N": ["#.#", "###", "###", "#.#", "#.#"],
    "O": ["###", "#.#", "#.#", "#.#", "###"], "Q": ["###", "#.#", "#.#", "###", "..#"],
    "R": ["##.", "#.#", "##.", "#.#", "#.#"], "S": [".##", "#..", ".#.", "..#", "##."],
    "T": ["###", ".#.", ".#.", ".#.", ".#."], "U": ["#.#", "#.#", "#.#", "#.#", "###"],
    "V": ["#.#", "#.#", "#.#", "#.#", ".#."], ".": ["...", "...", "...", "...", ".#."],
}
TEXTOS = {"battle_status_window": ("VER", "ESTADO"), "move_info_window": ("INFO.", "ATAQUE")}


def escribir(a, texto, y0):
    ancho = len(texto) * 4 - 1
    x0 = 3 + (26 - ancho) // 2
    for k, ch in enumerate(texto):
        for dy, fila in enumerate(LETRAS[ch]):
            for dx, c in enumerate(fila):
                if c == "#":
                    a[y0 + dy, x0 + k * 4 + dx] = TINTA


def main():
    for base, (l1, l2) in TEXTOS.items():
        for lado in ("l", "r"):
            ruta = os.path.join(D, "%s_%s.png" % (base, lado))
            im = Image.open(ruta)
            a = np.array(im)
            a[12:23, 3:29] = FONDO
            escribir(a, l1, 12)
            escribir(a, l2, 18)
            out = Image.fromarray(a, "P"); out.putpalette(im.getpalette())
            out.save(ruta)
    print("Etiquetas L/R en español")


if __name__ == "__main__":
    main()
