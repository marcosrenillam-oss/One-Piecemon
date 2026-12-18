#!/usr/bin/env python3
"""Bar de Makino: copia del Centro Pokémon 1F sin máquina de curar, escalera ni emblema."""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T

L = T.layouts()["LAYOUT_POKEMON_CENTER_1F"]
W, H = L["width"], L["height"]
b = T.read_blocks(L)

def get(x, y): return b[y * W + x]
def put(x, y, v): b[y * W + x] = v

FLOOR = get(2, 4)
# máquina de curar -> estantería de botellas (copiada de la de la izquierda)
put(5, 0, get(2, 0)); put(6, 0, get(3, 0))
put(5, 1, get(2, 1)); put(6, 1, get(3, 1))
put(5, 2, get(7, 2)); put(6, 2, get(7, 2))             # suelo tras la barra
for y in range(4, 8):                                   # emblema del suelo
    for x in range(5, 9):
        if y > 4:
            put(x, y, FLOOR)
for x in range(5, 9):
    put(x, 4, FLOOR)
for y in (5, 6, 7):                                     # escalera mecánica
    put(0, y, get(0, 4)); put(1, y, FLOOR)
# Esquina izquierda de la barra (metatiles 584/592/600): en el juego se
# dibujan mal (salen trozos de la pared), así que se dejan como suelo.
for y in (1, 2, 3):
    put(4, y, FLOOR)

def save():
    d = os.path.join(T.ROOT, "data/layouts/VillaFoosha_BarMakino")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "map.bin"), "wb").write(struct.pack("<%dH" % len(b), *b))
    open(os.path.join(d, "border.bin"), "wb").write(open(os.path.join(T.ROOT, L["border_filepath"]), "rb").read())

if __name__ == "__main__":
    save()
    if "--preview" in sys.argv:
        T.render_layout(L, b).resize((W * 32, H * 32), 0).save(sys.argv[-1])
