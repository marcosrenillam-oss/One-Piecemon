#!/usr/bin/env python3
"""Mochila pirata: la bolsa de la pantalla MOCHILA pasa a ser de cuero marrón con
hebillas doradas y una calavera pirata en lugar del cierre blanco.

Cambia graphics/bag/bag.pal (y la paleta guardada en bag_male/female.png) y pinta
la calavera sobre el cierre en los 6 fotogramas (uno por bolsillo).
Idempotente: parte siempre de la versión original de git si existe una copia en
op_tools/sprites/originales/.
Uso: python3 op_tools/sprites/mochila.py
"""
import os
import shutil
import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
ORIG = os.path.join(RAIZ, "op_tools/sprites/originales")

CUERO = [
    (115, 197, 164),  # 0 transparente
    (232, 176, 112),  # 1 cuero muy claro
    (208, 148, 88),   # 2 cuero claro
    (184, 124, 72),   # 3 cuero
    (160, 104, 60),   # 4
    (136, 86, 50),    # 5
    (108, 66, 40),    # 6
    (80, 48, 30),     # 7 cuero oscuro
    (52, 30, 20),     # 8
    (28, 16, 10),     # 9 casi negro
    (248, 208, 140),  # 10 brillo
    (248, 216, 96),   # 11 dorado claro (antes gris claro)
    (216, 168, 56),   # 12 dorado
    (136, 96, 32),    # 13 dorado oscuro
    (255, 255, 255),  # 14 blanco
    (0, 0, 0),        # 15 negro
]

CALAVERA = [
    "..www..",
    ".wwwww.",
    ".wkwkw.",
    ".wwwww.",
    "..wkw..",
    "w.....w",
    ".w...w.",
]


def main():
    os.makedirs(ORIG, exist_ok=True)
    for nombre in ("bag_male.png", "bag_female.png"):
        ruta = os.path.join(RAIZ, "graphics/bag", nombre)
        copia = os.path.join(ORIG, nombre)
        if not os.path.exists(copia):
            shutil.copy(ruta, copia)
        im = Image.open(copia)
        a = np.array(im)
        h = a.shape[0] // 64
        for k in range(h):
            f = a[k * 64:(k + 1) * 64]
            # el cierre blanco (índice 14) de la solapa: se sustituye por la calavera
            ys, xs = np.where(f[:48] == 14)
            if len(xs):
                cx, cy = int(round(xs.mean())), int(round(ys.mean()))
                f[cy - 4:cy + 5, cx - 4:cx + 5][np.isin(f[cy - 4:cy + 5, cx - 4:cx + 5], (11, 12, 13, 14))] = 7
                for dy, fila in enumerate(CALAVERA):
                    for dx, ch in enumerate(fila):
                        x, y = cx - 3 + dx, cy - 3 + dy
                        if ch == "w":
                            f[y, x] = 14
                        elif ch == "k":
                            f[y, x] = 15
        out = Image.fromarray(a, "P")
        out.putpalette([v for c in CUERO for v in c] + [0] * (768 - 48))
        out.save(ruta)
    with open(os.path.join(RAIZ, "graphics/bag/bag.pal"), "w", newline="\r\n") as fp:
        fp.write("JASC-PAL\n0100\n16\n")
        for c in CUERO:
            fp.write("%d %d %d\n" % c)
    print("Mochila pirata lista")


if __name__ == "__main__":
    main()
