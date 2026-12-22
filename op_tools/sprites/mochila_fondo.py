#!/usr/bin/env python3
"""Fondo de la pantalla MOCHILA en tonos de madera de barco (en vez de morado/azul).

Solo cambia colores de graphics/bag/menu_male.pal y menu_female.pal (los dos iguales,
para que dé igual el sexo guardado del jugador).
Uso: python3 op_tools/sprites/mochila_fondo.py
"""
import os

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
CAMBIOS = {             # índice (0-31) -> color nuevo
    6: (60, 36, 20),     # contorno oscuro
    7: (120, 76, 40),    # marco de la lista: madera
    8: (88, 54, 28),     #   madera oscura
    12: (200, 150, 90),  # rayas del fondo: madera clara
    13: (156, 104, 60),  #   madera
    27: (70, 40, 20),    # sombra
    28: (200, 150, 90),
    29: (156, 104, 60),
    30: (120, 180, 200),  # detalle (antes azul claro): agua
}


def main():
    base = None
    for nombre in ("menu_male.pal", "menu_female.pal"):
        ruta = os.path.join(RAIZ, "graphics/bag", nombre)
        lineas = open(ruta).read().split("\n")
        cab, cols = lineas[:3], [l for l in lineas[3:] if l.strip()]
        if base is None:
            base = cols
        cols = list(base)            # las dos paletas parten de la del chico
        for i, c in CAMBIOS.items():
            cols[i] = "%d %d %d" % c
        with open(ruta, "w", newline="\r\n") as f:
            f.write("\n".join([l.strip() for l in cab] + cols) + "\n")
    print("Fondo de la mochila en madera")


if __name__ == "__main__":
    main()
