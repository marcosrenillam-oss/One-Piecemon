#!/usr/bin/env python3
"""Interiores de Shells Town (Fase 2).

  - Restaurante FOOD FOOD: el restaurante de Azulona (RF/VH) pasado a Esmeralda, con la
    salida en (6,9)-(7,9) y el cartel FOOD FOOD en la pared.
  - La base de la Marina (vestíbulo y despacho de Morgan) y las casas usan mapas de
    Esmeralda tal cual (Devon S.A. y casas de Calagua/Ciudad Férrica).

Genera data/tilesets/secondary/shells_restaurante y data/layouts/ShellsTown_Restaurante.
Uso: python3 op_tools/maps/build_shells_interiores.py [--preview out.png]
"""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T
import compilador as K
import arte_shells as AS
from PIL import Image

PRIM = "gTileset_Building"
GB = "gTileset_GenericBuilding"
C = K.Compilador(PRIM)
L = T.layouts()
REST = L["LAYOUT_CELADON_CITY_RESTAURANT"]
P, S = REST["primary_tileset"], REST["secondary_tileset"]
W, H = REST["width"], REST["height"]
src = T.read_blocks(REST)
out = []
for i, b in enumerate(src):
    mid = b & 0x3FF
    attr = C.src_attr(P, S, mid) & 0x3000          # capa de RF/VH; comportamientos de Esmeralda: ninguno
    out.append(C.mt(P, S, mid, attr) | (b & 0xFC00))


def put(x, y, v):
    out[y * W + x] = v


def blk(mid, coll=0, elev=3):
    return mid | (coll << 10) | (elev << 12)


# salida: el felpudo de las casas de Esmeralda (con su comportamiento de salida)
for x in range(4, 9):
    put(x, 9, out[9 * W + 3])
put(6, 9, blk(C.mt(PRIM, GB, 980), 0, 0)); put(7, 9, blk(C.mt(PRIM, GB, 981), 0, 0))
# cartel FOOD FOOD en la pared (sobre los cuadros de la izquierda)
cart = AS.cartel("FOOD FOOD", fondo=(181, 57, 49), luz=(230, 98, 82), letras=(255, 247, 214), w=64)
for i in range(4):
    lo, hi = K.capas(P, S, src[1 * W + 1 + i] & 0x3FF)
    im = Image.new("RGBA", (16, 16))
    im.alpha_composite(lo)
    im.alpha_composite(hi)
    im.alpha_composite(cart.crop((i * 16, 0, i * 16 + 16, 16)))
    put(1 + i, 1, blk(C.custom(im), 1, 3))

out_tileset = os.path.join(T.ROOT, "data/tilesets/secondary/shells_restaurante")


def save():
    n = C.escribir(out_tileset)
    K.registrar("ShellsRestaurante", "shells_restaurante", n)
    d = os.path.join(T.ROOT, "data/layouts/ShellsTown_Restaurante")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "map.bin"), "wb").write(struct.pack("<%dH" % len(out), *out))
    open(os.path.join(d, "border.bin"), "wb").write(
        open(os.path.join(T.ROOT, L["LAYOUT_PACIFIDLOG_TOWN_HOUSE1"]["border_filepath"]), "rb").read())


if __name__ == "__main__":
    save()
    if "--preview" in sys.argv:
        T.load_tileset.cache_clear()
        lay = {"width": W, "height": H, "primary_tileset": PRIM, "secondary_tileset": "gTileset_ShellsRestaurante"}
        T.render_layout(lay, out, grid=True).save(sys.argv[sys.argv.index("--preview") + 1])
    print("Restaurante FOOD FOOD: %dx%d" % (W, H))
