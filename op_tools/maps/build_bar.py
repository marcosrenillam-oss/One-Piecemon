#!/usr/bin/env python3
"""PARTYS BAR de Makino (interior): taberna pirata de madera.

Mantiene las posiciones de la escena del prólogo (14x9, salida en (6,8)-(7,8)):
  - Barra con taburetes (fila 3) y el cofre con la Fruta Goma Goma.
  - Estanterías de botellas detrás de la barra, donde está Makino (7,2).
  - Carteles de SE BUSCA y la bandera de los Piratas del Pelirrojo.
  - Mesas redondas para la tripulación y barriles.

Tileset secundario compilado: data/tilesets/secondary/foosha_bar.
Uso: python3 op_tools/maps/build_bar.py [--preview out.png]
"""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T
import compilador as K
import arte_foosha as A
from PIL import Image

PRIM = "gTileset_Building"
GB = "gTileset_GenericBuilding"           # casa de Arborada (madera)
FR_P, FR_S = "gTileset_BuildingFrlg", "gTileset_RestaurantHotel"   # mesas redondas (RF/VH)
C = K.Compilador(PRIM)

W, H = 14, 9
out = [0] * (W * H)


def blk(mid, coll=0, elev=3):
    return mid | (coll << 10) | (elev << 12)


def put(x, y, v):
    out[y * W + x] = v


def base_img(prim, sec, mid):
    lo, hi = K.capas(prim, sec, mid)
    img = Image.new("RGBA", (16, 16))
    img.alpha_composite(lo)
    img.alpha_composite(hi)
    return img


MB_COUNTER = 0x80     # se puede hablar a través (con Makino)


def deco(x, y, base_mid, art, coll=1, off=(0, 0), elev=3, behavior=0):
    """Casilla con dibujo superpuesto sobre una pieza de la casa de madera."""
    img = base_img(PRIM, GB, base_mid)
    img.alpha_composite(art, off)
    put(x, y, blk(C.custom(img, behavior=behavior), coll, elev))


def gb(mid, coll=0, elev=3):
    return blk(C.mt(PRIM, GB, mid), coll, elev)


WALL_TOP, WALL = 969, 977
FLOOR = 985
# ---- paredes y suelo (casa de Arborada)
for x in range(W):
    put(x, 0, gb(WALL_TOP, 1)); put(x, 1, gb(WALL, 1)); put(x, 2, gb(FLOOR))
    for y in range(3, H):
        put(x, y, gb(FLOOR))
put(0, 0, gb(968, 1)); put(W - 1, 0, gb(970, 1))
put(0, 1, gb(976, 1)); put(W - 1, 1, gb(978, 1))
put(0, 2, gb(984)); put(W - 1, 2, gb(986))
put(0, H - 1, gb(972, 1)); put(W - 1, H - 1, gb(973, 1))
put(6, H - 1, blk(C.mt(PRIM, GB, 980), 0, 0)); put(7, H - 1, blk(C.mt(PRIM, GB, 981), 0, 0))

# ---- estanterías de botellas (2 filas de pared) detrás de la barra
bot = A.botellero()
for x in range(3, 11):
    deco(x, 0, WALL_TOP, bot.crop((0, 0, 16, 16)))
    deco(x, 1, WALL, bot.crop((0, 16, 16, 32)))
# ---- carteles de SE BUSCA y bandera pirata
deco(1, 1, WALL, A.se_busca()); deco(2, 1, WALL, A.se_busca())
flag = A.bandera_pirata()
deco(11, 0, WALL_TOP, flag.crop((0, 0, 16, 16))); deco(12, 0, WALL_TOP, flag.crop((16, 0, 32, 16)))
deco(11, 1, WALL, flag.crop((0, 16, 16, 32))); deco(12, 1, WALL, flag.crop((16, 16, 32, 32)))

# ---- la barra (fila 3) con el cofre y jarras
for x in range(3, 11):
    pieza = "i" if x == 3 else ("d" if x == 10 else "m")
    img = A.mostrador(pieza)
    if x == 5:
        img.alpha_composite(A.cofre(), (0, 0))
    if x in (7, 9):
        img.alpha_composite(A.jarra(), (0, 0))
    deco(x, 3, FLOOR, img, behavior=MB_COUNTER)
# taburetes
for x in (4, 8, 9):
    deco(x, 4, FLOOR, A.taburete())

# ---- mesas redondas (de RF/VH) y taburetes
mesa = [699, 698, 705, 706]


def mesa_en(x0, y0, jarras=()):
    for i, m in enumerate(mesa):
        img = base_img(PRIM, GB, FLOOR)
        img.alpha_composite(base_img(FR_P, FR_S, m) if False else _sin_fondo(m))
        if i in jarras:
            img.alpha_composite(A.jarra(), (0, 1))
        put(x0 + i % 2, y0 + i // 2, blk(C.custom(img), 1, 3))


def _sin_fondo(m):
    """Pieza de mesa de RF/VH sin su suelo: se quita el color del suelo del restaurante."""
    lo, hi = K.capas(FR_P, FR_S, m)
    floor_lo, _ = K.capas(FR_P, FR_S, 724)
    img = Image.new("RGBA", (16, 16))
    img.alpha_composite(lo); img.alpha_composite(hi)
    px, fp = img.load(), floor_lo.load()
    floor_cols = {fp[x, y][:3] for x in range(16) for y in range(16)}
    for y in range(16):
        for x in range(16):
            if px[x, y][:3] in floor_cols:
                px[x, y] = (0, 0, 0, 0)
    return img


mesa_en(1, 6, jarras=(0,))
mesa_en(11, 5, jarras=(1,))
mesa_en(10, 7)
deco(3, 7, FLOOR, A.taburete()); deco(12, 7, FLOOR, A.taburete())

# ---- barriles
for (x, y) in ((1, 2), (2, 2), (12, 2), (12, 3), (1, 4)):
    deco(x, y, FLOOR, A.barril())

# ---- barriles con grifo detrás de la barra (Makino sirve desde aquí)
for x in (3, 4, 10):
    deco(x, 2, FLOOR, A.barril_grifo())

OUT = os.path.join(T.ROOT, "data/tilesets/secondary/foosha_bar")


# Borde negro de interior (metatile 513 de GenericBuilding, el de las casas)
BORDE = blk(C.mt(PRIM, GB, 513), 1, 0)


def save():
    n = C.escribir(OUT)
    K.registrar("FooshaBar", "foosha_bar", n)
    d = os.path.join(T.ROOT, "data/layouts/VillaFoosha_BarMakino")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "map.bin"), "wb").write(struct.pack("<%dH" % len(out), *out))
    open(os.path.join(d, "border.bin"), "wb").write(struct.pack("<4H", *([BORDE] * 4)))


if __name__ == "__main__":
    save()
    if "--preview" in sys.argv:
        T.load_tileset.cache_clear()
        L = {"width": W, "height": H, "primary_tileset": PRIM, "secondary_tileset": "gTileset_FooshaBar"}
        T.render_layout(L, out).resize((W * 32, H * 32), 0).save(sys.argv[-1])
    print("Bar: %dx%d" % (W, H))
