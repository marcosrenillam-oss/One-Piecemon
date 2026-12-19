#!/usr/bin/env python3
"""Casas de Villa Foosha: interiores rústicos de madera (casas de Pacifidlog).

Genera data/layouts/VillaFoosha_Casa*/ (10x9, salida en (4,8)-(5,8)).
La casa de Luffy lleva su cama; las demás alternan los dos modelos de casa.
"""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T

L = T.layouts()
FLOOR = 931 | (3 << 12)


def base(layout):
    return list(T.read_blocks(L[layout]))


def guardar(nombre, b, border="LAYOUT_PACIFIDLOG_TOWN_HOUSE1"):
    d = os.path.join(T.ROOT, "data/layouts", nombre)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "map.bin"), "wb").write(struct.pack("<%dH" % len(b), *b))
    open(os.path.join(d, "border.bin"), "wb").write(open(os.path.join(T.ROOT, L[border]["border_filepath"]), "rb").read())


W = 10
# Casa del alcalde: comedor con alfombra
guardar("VillaFoosha_CasaAlcalde", base("LAYOUT_PACIFIDLOG_TOWN_HOUSE1"))
# Casa del aldeano y del pescador
guardar("VillaFoosha_CasaAldeano", base("LAYOUT_PACIFIDLOG_TOWN_HOUSE2"))
guardar("VillaFoosha_CasaPescador", base("LAYOUT_PACIFIDLOG_TOWN_HOUSE1"))
# Casa de Luffy: sin alfombra, con la cama junto a la pared
b = base("LAYOUT_PACIFIDLOG_TOWN_HOUSE2")
cama = T.read_blocks(L["LAYOUT_HOUSE_WITH_BED"])
for y in range(3, 7):
    for x in range(1, 9):
        if not (4 <= x <= 5 and 4 <= y <= 5):
            b[y * W + x] = FLOOR
for (dx, dy, sx, sy) in ((1, 3, 0, 3), (2, 3, 1, 3), (1, 4, 0, 4), (2, 4, 1, 4)):
    b[dy * W + dx] = cama[sy * 10 + sx]
guardar("VillaFoosha_CasaLuffy", b)
print("Casas: alcalde, aldeano, pescador, Luffy")
