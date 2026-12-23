#!/usr/bin/env python3
"""Interiores de Orange Town (Fase 3).

  - BAR de Buggy: la casa de playa de la Ruta 109 pasada a taberna pirata: la bandera de la
    calavera de nariz roja y los carteles de SE BUSCA donde estaban los salvavidas, y
    barriles por las esquinas. La salida sigue en (6,9)-(7,9).
  - La tienda de comida para mascotas de CHOUCHOU, la casa del alcalde BOODLE y las casas
    usan mapas de Esmeralda tal cual (herboristería de Pueblo Lavacalda y casas).

Genera data/tilesets/secondary/orange_bar y data/layouts/OrangeTown_Bar.
Uso: python3 op_tools/maps/build_orange_interiores.py [--preview out.png]
"""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T
import compilador as K
import arte_foosha as A
import arte_orange as AO
from PIL import Image

PRIM = "gTileset_Building"
C = K.Compilador(PRIM)
L = T.layouts()
SH = L["LAYOUT_ROUTE109_SEASHORE_HOUSE"]
P, S = SH["primary_tileset"], SH["secondary_tileset"]
W, H = SH["width"], SH["height"]
src = T.read_blocks(SH)
out = [C.mt(P, S, b & 0x3FF) | (b & 0xFC00) for b in src]


def put(x, y, v):
    out[y * W + x] = v


def blk(mid, coll=0, elev=3):
    return mid | (coll << 10) | (elev << 12)


def img(x, y):
    lo, hi = K.capas(P, S, src[y * W + x] & 0x3FF)
    im = Image.new("RGBA", (16, 16))
    im.alpha_composite(lo)
    im.alpha_composite(hi)
    return im


def deco(x, y, fondo, arte, coll=1):
    im = fondo.copy()
    im.alpha_composite(arte)
    put(x, y, blk(C.custom(im), coll, 3))


# quitar los salvavidas: pared lisa (la de la columna 9)
for x in (4, 5, 6, 11, 12):
    for y in (0, 1):
        put(x, y, C.mt(P, S, src[y * W + 9] & 0x3FF) | (src[y * W + x] & 0xFC00))
# fuera la figura del dueño y su taburete de la casa de playa
for (x, y, sx, sy) in ((7, 1, 9, 1), (7, 0, 9, 0), (6, 2, 8, 2), (7, 2, 8, 2)):
    put(x, y, C.mt(P, S, src[sy * W + sx] & 0x3FF) | (src[sy * W + sx] & 0xFC00))
# la bandera de Buggy (2x2) en la pared
band = AO.bandera_buggy()
for j in range(2):
    for i in range(2):
        deco(4 + i, j, img(9, j), band.crop((i * 16, j * 16, i * 16 + 16, j * 16 + 16)))
# carteles de SE BUSCA
for x in (7, 11, 12):
    deco(x, 1, img(9, 1), A.se_busca())
# barriles por las esquinas (sobre el suelo)
suelo = img(1, 3)
for (x, y) in ((0, 2), (14, 2), (0, 7), (14, 7)):
    deco(x, y, suelo, A.barril())

OUT = os.path.join(T.ROOT, "data/tilesets/secondary/orange_bar")


def save():
    n = C.escribir(OUT)
    K.registrar("OrangeBar", "orange_bar", n)
    d = os.path.join(T.ROOT, "data/layouts/OrangeTown_Bar")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "map.bin"), "wb").write(struct.pack("<%dH" % len(out), *out))
    open(os.path.join(d, "border.bin"), "wb").write(open(os.path.join(T.ROOT, SH["border_filepath"]), "rb").read())


if __name__ == "__main__":
    save()
    if "--preview" in sys.argv:
        T.load_tileset.cache_clear()
        lay = {"width": W, "height": H, "primary_tileset": PRIM, "secondary_tileset": "gTileset_OrangeBar"}
        T.render_layout(lay, out, grid=True).resize((W * 32, H * 32), 0).save(sys.argv[sys.argv.index("--preview") + 1])
    print("Bar de Buggy: %dx%d" % (W, H))
