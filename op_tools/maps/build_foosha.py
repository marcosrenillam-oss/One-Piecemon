#!/usr/bin/env python3
"""Construye el layout de Villa Foosha a partir de Ciudad Petalia (mismos tilesets).

Uso: python3 op_tools/maps/build_foosha.py [--preview salida.png]
Genera data/layouts/VillaFoosha/{map.bin,border.bin}.
"""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T

SRC = T.layouts()["LAYOUT_PETALBURG_CITY"]
SW = SRC["width"]
src = T.read_blocks(SRC)

W, H = 30, 38
GRASS = 1 | (3 << 12)
SEA = 161 | (1 << 12)
SEA_TOP = 177 | (1 << 12)

out = [GRASS] * (W * H)

def sget(x, y):
    return src[y * SW + x]

def put(x, y, v):
    out[y * W + x] = v

def copy(sx, sy, w, h, dx, dy):
    for y in range(h):
        for x in range(w):
            put(dx + x, dy + y, sget(sx + x, sy + y))

def fill(x0, y0, w, h, v):
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            put(x, y, v)

# 1) Base: Petalia filas 0..27
copy(0, 0, SW, 28, 0, 0)

# 2) Gimnasio -> Bar de Makino: quitar el rótulo "GYM" de la fachada
put(12, 7, sget(16, 7)); put(13, 7, sget(17, 7))
put(17, 9, GRASS); put(17, 10, GRASS)          # cartel del gimnasio

# 3) Centro Pokémon -> casa pequeña (copiada de la casa de 9..12,16..19)
fill(19, 13, 4, 4, GRASS)
copy(9, 16, 4, 4, 19, 13)
put(17, 16, GRASS)                                # cartel del Centro

# 4) Tienda -> hierba (camino que sube hacia el molino)
fill(24, 9, 4, 4, GRASS)
put(26, 12, GRASS)

# 5) Costa y mar al sur
for x in range(W):
    put(x, 28, SEA_TOP)
fill(0, 29, W, H - 29, SEA)
# copas de árboles cortadas en la fila 27 -> hierba (fuera del estanque)
for x in range(14, 24):
    put(x, 27, GRASS)
for x in range(3, 11):                            # estanque: quitar copas sobre el agua
    put(x, 27, sget(5, 20))
# camino hasta la orilla
for y in (26, 27):
    put(15, y, sget(15, 26)); put(16, y, sget(16, 26))

def save(root):
    d = os.path.join(root, "data/layouts/VillaFoosha")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "map.bin"), "wb").write(struct.pack("<%dH" % len(out), *out))
    open(os.path.join(d, "border.bin"), "wb").write(struct.pack("<4H", SEA, SEA, SEA, SEA))

if __name__ == "__main__":
    save(T.ROOT)
    if "--preview" in sys.argv:
        L = dict(SRC, width=W, height=H)
        T.render_layout(L, out, grid=True).save(sys.argv[sys.argv.index("--preview") + 1])
    print("Villa Foosha: %dx%d" % (W, H))
