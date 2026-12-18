#!/usr/bin/env python3
"""SEÑOR DE LA COSTA (el Rey Marino de Villa Foosha): usa el dibujo de
Gyarados con una paleta verde-pardo. Genera
graphics/pokemon/onepiece/senor_costa/{normal,shiny}.pal"""
import colorsys, os
RAIZ = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
ORIG = os.path.join(RAIZ, "graphics/pokemon/gyarados")
DEST = os.path.join(RAIZ, "graphics/pokemon/onepiece/senor_costa")


def leer(p):
    v = open(p).read().split()
    n = [int(x) for x in v[3:3 + 48]]
    return [tuple(n[i * 3:i * 3 + 3]) for i in range(16)]


def escribir(p, pal):
    with open(p, "w", newline="\r\n") as fh:
        fh.write("JASC-PAL\n0100\n16\n")
        for c in pal:
            fh.write("%d %d %d\n" % c)


def girar(pal, matiz, sat=1.0):
    out = [pal[0]]
    for r, g, b in pal[1:]:
        h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        if 0.45 < h < 0.75 and s > 0.15:  # azules del cuerpo
            h = matiz
            s = min(1, s * sat)
        out.append(tuple(int(round(c * 255)) for c in colorsys.hls_to_rgb(h, l, s)))
    return out


os.makedirs(DEST, exist_ok=True)
base = leer(os.path.join(ORIG, "normal.pal"))
escribir(os.path.join(DEST, "normal.pal"), girar(base, 0.27, 0.8))  # verde musgo
escribir(os.path.join(DEST, "shiny.pal"), girar(base, 0.08, 0.9))   # pardo
print("Señor de la Costa ->", DEST)
# sprite del mapa (seguidor / OBJ_EVENT_GFX_SPECIES)
ow = leer(os.path.join(ORIG, "overworld_normal.pal"))
escribir(os.path.join(DEST, "overworld_normal.pal"), girar(ow, 0.27, 0.8))
escribir(os.path.join(DEST, "overworld_shiny.pal"), girar(ow, 0.08, 0.9))
