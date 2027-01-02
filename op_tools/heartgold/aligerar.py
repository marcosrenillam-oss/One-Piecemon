#!/usr/bin/env python3
"""Último paso: deja sitio en la memoria del mapa. Cada modelo de edificio trae una copia de sus
texturas que el juego no usa (las toma del paquete común, files/a/0/7/0), pero la carga igual; con
los barcos ya no cabía todo. Va al final porque otros pasos dibujan los edificios con esa copia."""
import os
import struct
import sys

import nsbmd
from islas import ISLAS
from mapas import EDIFICIOS_DE_AREA


def aligerar(destino):
    base = os.path.join(destino, "files", "a", "0", "4")
    listas, _ = nsbmd.narc_leer(open(os.path.join(base, "3"), "rb").read())
    ids = set()
    for area in {i["area"] for i in ISLAS}:
        d = listas[EDIFICIOS_DE_AREA[area]]
        ids |= set(struct.unpack_from("<%dH" % struct.unpack_from("<H", d, 0)[0], d, 2))
    ruta = os.path.join(base, "0")
    modelos, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    antes = sum(len(modelos[m]) for m in ids)
    for m in ids:
        x = modelos[m]
        if nsbmd.u16(x, 14) == 2:
            o = nsbmd.u32(x, 16)
            mdl = x[o:o + nsbmd.u32(x, o + 4)]
            modelos[m] = struct.pack("<4sHHIHHI", b"BMD0", 0xFEFF, 2, 20 + len(mdl), 16, 1, 20) + mdl
    open(ruta, "wb").write(nsbmd.narc_escribir(modelos, fnt))
    print("modelos de edificio: %d, %d -> %d bytes" % (len(ids), antes, sum(len(modelos[m]) for m in ids)))


if __name__ == "__main__":
    aligerar(sys.argv[1])
