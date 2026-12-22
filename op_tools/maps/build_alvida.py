#!/usr/bin/env python3
"""Isla de Alvida (exterior), Fase 2: la isla donde fondea el barco de ALVIDA y donde
COBY esconde el bote que lleva dos años construyendo.

  - Playa alrededor (orilla de arena de Esmeralda) y hierba con bosque dentro.
  - Al este, la cala con el muelle donde fondea el barco de Alvida.
  - En un claro del bosque, el bote escondido de Coby.

Genera el tileset secundario data/tilesets/secondary/isla_alvida y el layout
data/layouts/IslaAlvida. Uso: python3 op_tools/maps/build_alvida.py [--preview out.png]
"""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T
import compilador as K
import arte_foosha as A
from PIL import Image

GEN = "gTileset_General"
C = K.Compilador(GEN)
LAY = T.layouts()
_blocks = {}
DW = "LAYOUT_DEWFORD_TOWN"
R104 = "LAYOUT_ROUTE104"
LILY = "LAYOUT_LILYCOVE_CITY"


def src(layout, x, y):
    l = LAY[layout]
    if layout not in _blocks:
        _blocks[layout] = T.read_blocks(l)
    b = _blocks[layout][y * l["width"] + x]
    return C.mt(l["primary_tileset"], l["secondary_tileset"], b & 0x3FF) | (b & 0xFC00)


def blk(mid, coll=0, elev=3):
    return mid | (coll << 10) | (elev << 12)


AGUA = blk(368, 0, 1)
GRASS = blk(1)
SIGN = blk(3, 1, 3)
TREE_A, TREE_B = blk(468, 1, 0), blk(469, 1, 0)
TREE_C, TREE_D = blk(476, 1, 0), blk(477, 1, 0)
TREE_E, TREE_F = blk(484, 1, 0), blk(485, 1, 0)
# orilla de arena (agua fuera): esquinas, lados y esquinas interiores
ORILLA = {"NW": 283, "N": 284, "NE": 285, "W": 291, "C": 292, "E": 293,
          "SW": 299, "S": 300, "SE": 301, "iNE": 317, "iNW": 318, "iSE": 325, "iSW": 326}
# arena con borde de hierba (parche de tierra de Esmeralda), según dónde queda la hierba
PARCHE = {(1, 1): 280, (0, 1): 281, (-1, 1): 282, (1, 0): 288, (0, 0): 289, (-1, 0): 290,
          (1, -1): 296, (0, -1): 297, (-1, -1): 298}

# Plano: '~' agua, '.' arena, ',' hierba, 'T' bosque
PLANO = """
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~...............~~~~~~~~~~~~~~~~~~
~~~~~~~~.....................~~~~~~~~~~~~~~~
~~~~~~.........................~~~~~~~~~~~~~
~~~~~....,,,,,,,,,,,,,,,,,,.....~~~~~~~~~~~~
~~~~....,,,,,,,,,,,,,,,,,,,,.....~~~~~~~~~~~
~~~~...,,,,,,,,,,,,,,,,,,,,,,.....~~~~~~~~~~
~~~...,,,,,,,,,,,,,,,,,,,,,,,,......~~~~~~~~
~~~...,,,,,,,,,,,,,,,,,,,,,,,,.........~~~~~
~~~...,,,,,,,,,,,,,,,,,,,,,,,,.........~~~~~
~~~...,,,,,,,,,,,,,,,,,,,,,,,,......~~~~~~~~
~~~...,,,,,,,,,,,,,,,,,,,,,,,.....~~~~~~~~~~
~~~...,,,,,,,,,,,,,,,,,,,,,,,.....~~~~~~~~~~
~~~...,,,,,,,,,,,,,,,,,,,,,,,.....~~~~~~~~~~
~~~~...,,,,,,,,,,,,,,,,,,,,,,,....~~~~~~~~~~
~~~~...,,,,,,,,,,,,,,,,,,,,,,,...~~~~~~~~~~~
~~~~~...,,,,,,,,,,,,,,,,,,,,,...~~~~~~~~~~~~
~~~~~~.........................~~~~~~~~~~~~~
~~~~~~~~.....................~~~~~~~~~~~~~~~
~~~~~~~~~~~~~...........~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
""".strip("\n").split("\n")
H = len(PLANO)
W = len(PLANO[0])
assert all(len(f) == W for f in PLANO), [len(f) for f in PLANO]

out = [AGUA] * (W * H)


def c(x, y):
    if 0 <= x < W and 0 <= y < H:
        return PLANO[y][x]
    return "~"


def put(x, y, v):
    if 0 <= x < W and 0 <= y < H:
        out[y * W + x] = v


def tierra(x, y):
    return c(x, y) != "~"


def verde(x, y):
    return c(x, y) in ",T"


for y in range(H):
    for x in range(W):
        ch = c(x, y)
        if ch == "~":
            continue
        if ch == "T":
            # árboles redondos de Calagua (2x2), alineados a casillas pares
            rx = x
            while c(rx - 1, y) == "T":
                rx -= 1
            ry = y
            while c(x, ry - 1) == "T":
                ry -= 1
            put(x, y, src(LILY, 19 + (x - rx) % 2, 1 + (y - ry) % 2))
            continue
        if ch == ",":
            put(x, y, GRASS)
            continue
        # arena: primero la orilla (agua al lado), luego el borde con la hierba
        n, s, w, e = not tierra(x, y - 1), not tierra(x, y + 1), not tierra(x - 1, y), not tierra(x + 1, y)
        if n or s or w or e:
            k = ("N" if n else "S" if s else "") + ("W" if w else "E" if e else "")
            put(x, y, blk(ORILLA[k]))
            continue
        diag = [(dx, dy) for dx in (-1, 1) for dy in (-1, 1) if not tierra(x + dx, y + dy)]
        if diag:
            dx, dy = diag[0]
            put(x, y, blk(ORILLA["i" + ("N" if dy < 0 else "S") + ("W" if dx < 0 else "E")]))
            continue
        gx = 1 if verde(x + 1, y) else (-1 if verde(x - 1, y) else 0)
        gy = 1 if verde(x, y + 1) else (-1 if verde(x, y - 1) else 0)
        # PARCHE: la clave dice dónde NO hay hierba (convención del parche de Esmeralda)
        put(x, y, blk(PARCHE[(-gx, -gy)]))


def objeto(img, fondo, x, y, coll=1):
    bg = Image.new("RGBA", (16, 16))
    lo, hi = K.capas(GEN, "gTileset_Petalburg", fondo & 0x3FF)
    bg.alpha_composite(lo)
    bg.alpha_composite(hi)
    bg.alpha_composite(img)
    put(x, y, blk(C.custom(bg), coll, 3))


def muelle_h(x0, y, largo):
    """Muelle horizontal de 2 de alto (tablones de Azulina) que entra en la cala hacia el este."""
    l = LAY[DW]
    p, s = l["primary_tileset"], l["secondary_tileset"]
    for i in range(largo):
        for dy in (0, 1):
            put(x0 + i, y + dy, blk(C.mt(p, s, 553 if i else 552)))
    for dy in (0, 1):
        put(x0 + largo, y + dy, src(DW, 13, 10) if False else blk(C.mt(p, s, 553)))


# bosque: árboles redondos de Calagua (2x2), esquina de arriba a la izquierda
ARBOLES = ([(x, 7) for x in range(9, 27, 2)] + [(x, y) for y in (9, 11) for x in (7, 9, 19, 21, 23, 25)]
           + [(7, 13), (9, 13)] + [(x, 15) for x in (7, 9, 11, 13, 17, 19, 21, 23, 25)])
for (tx, ty) in ARBOLES:
    for dy in (0, 1):
        for dx in (0, 1):
            put(tx + dx, ty + dy, src(LILY, 19 + dx, 1 + dy))

# la cala del este: muelle donde fondea el barco de Alvida
muelle_h(36, 10, 4)
# claro del bosque con el bote escondido de COBY
bote = A.bote()
objeto(bote.crop((0, 0, 16, 16)), GRASS, 14, 11)
objeto(bote.crop((16, 0, 32, 16)), GRASS, 15, 11)
put(19, 4, SIGN)

out_tileset = os.path.join(T.ROOT, "data/tilesets/secondary/isla_alvida")


def save():
    n = C.escribir(out_tileset)
    K.registrar("IslaAlvida", "isla_alvida", n)
    import paletas_lugar
    paletas_lugar.aplicar_secundario("foosha", out_tileset)
    d = os.path.join(T.ROOT, "data/layouts/IslaAlvida")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "map.bin"), "wb").write(struct.pack("<%dH" % len(out), *out))
    open(os.path.join(d, "border.bin"), "wb").write(struct.pack("<4H", AGUA, AGUA, AGUA, AGUA))


if __name__ == "__main__":
    save()
    if "--preview" in sys.argv:
        T.load_tileset.cache_clear()
        L = {"width": W, "height": H, "primary_tileset": "gTileset_GeneralFoosha", "secondary_tileset": "gTileset_IslaAlvida"}
        T.render_layout(L, out, grid=True).save(sys.argv[sys.argv.index("--preview") + 1])
    print("Isla de Alvida: %dx%d" % (W, H))
