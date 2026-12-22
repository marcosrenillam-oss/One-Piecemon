#!/usr/bin/env python3
"""Villa Foosha (exterior) organizada como en el anime, con gráficos de Pokémon.

  - Norte: bosque del Monte Colubo (camino cerrado) y colinas con molinos.
  - Centro: la plaza con el PARTYS BAR de Makino, la casa del alcalde y las casas
    de tejado naranja.
  - Sur: acantilado con escaleras, playa, el muelle del puerto (donde atraca el
    barco de Shanks) y la orilla desde la que Luffy zarpa en su bote.

Genera el tileset secundario data/tilesets/secondary/foosha y el layout
data/layouts/VillaFoosha. Uso: python3 op_tools/maps/build_foosha.py [--preview out.png]
"""
import colorsys, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T
import compilador as K
import arte_foosha as A
from PIL import Image

GEN = "gTileset_General"
C = K.Compilador(GEN)
LAY = T.layouts()
_blocks = {}


def src(layout, x, y):
    """Bloque (metatile+colisión+altura) de un mapa existente, ya traducido al tileset nuevo."""
    l = LAY[layout]
    if layout not in _blocks:
        _blocks[layout] = T.read_blocks(l)
    b = _blocks[layout][y * l["width"] + x]
    return C.mt(l["primary_tileset"], l["secondary_tileset"], b & 0x3FF) | (b & 0xFC00)


def blk(mid, coll=0, elev=3):
    return mid | (coll << 10) | (elev << 12)


R104 = "LAYOUT_ROUTE104"
LR = "LAYOUT_LITTLEROOT_TOWN"
SP = "LAYOUT_SLATEPORT_CITY"
DW = "LAYOUT_DEWFORD_TOWN"

GRASS = blk(1)
FLOWERS = blk(4)
SIGN = blk(3, 1, 3)
SAND = src(R104, 15, 55)
SEA = src(R104, 12, 70)
SHORE = src(R104, 24, 76)          # arena arriba, mar abajo
CLIFF = src(R104, 15, 54)          # acantilado (meseta arriba, arena abajo)
STAIR_L, STAIR_R = src(R104, 16, 54), src(R104, 17, 54)
TREE_A, TREE_B = blk(468, 1, 0), blk(469, 1, 0)      # bosque (fila superior)
TREE_C, TREE_D = blk(476, 1, 0), blk(477, 1, 0)      # bosque (fila intermedia)
TREE_E, TREE_F = blk(484, 1, 0), blk(485, 1, 0)      # borde inferior del bosque
TOP_A, TOP_B = blk(462), blk(463)                     # copas sobre hierba (se pasa por detrás)
# camino de tierra (parches de arena sobre hierba, 3x3)
PATCH = [[blk(280), blk(281), blk(282)], [blk(288), blk(289), blk(290)], [blk(296), blk(297), blk(298)]]

W, H = 40, 34
out = [GRASS] * (W * H)


def put(x, y, v):
    if 0 <= x < W and 0 <= y < H:
        out[y * W + x] = v


def get(x, y):
    return out[y * W + x]


def fill(x0, y0, w, h, v):
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            put(x, y, v)


def copy(layout, sx, sy, w, h, dx, dy):
    for y in range(h):
        for x in range(w):
            put(dx + x, dy + y, src(layout, sx + x, sy + y))


def patch(x0, y0, w, h):
    """Rectángulo de tierra con bordes suaves."""
    for y in range(h):
        for x in range(w):
            r = 0 if y == 0 else (2 if y == h - 1 else 1)
            c = 0 if x == 0 else (2 if x == w - 1 else 1)
            put(x0 + x, y0 + y, PATCH[r][c])


def custom_block(big_bottom, big_top, w, h, coll_rows, x0, y0, layer=K.LAYER_NORMAL, behavior=0):
    bs = K.trocear(big_bottom, w, h)
    ts = K.trocear(big_top, w, h) if big_top is not None else [None] * (w * h)
    for i in range(w * h):
        x, y = i % w, i // w
        mid = C.custom(bs[i], ts[i], behavior, layer)
        put(x0 + x, y0 + y, blk(mid, 1 if y in coll_rows else 0, 3))


def grass_img(w, h):
    g, _ = K.capas(GEN, "gTileset_Petalburg", 1)
    img = Image.new("RGBA", (w * 16, h * 16))
    for y in range(h):
        for x in range(w):
            img.paste(g, (x * 16, y * 16))
    return img


# ------------------------------------------------------------------ piezas
def molino(x0, y0):
    """Molino 3x4: aspas y tejado en la capa superior (se puede pasar por detrás)."""
    art = A.molino()
    bottom = grass_img(3, 4)
    top = Image.new("RGBA", (48, 64), (0, 0, 0, 0))
    up = art.crop((0, 0, 48, 32))
    top.paste(up, (0, 0))
    low = art.crop((0, 32, 48, 64))
    bottom.alpha_composite(low, (0, 32))
    custom_block(bottom, top, 3, 4, (2, 3), x0, y0)


def src_recolor(layout, x, y, fn):
    """Como src(), pero recoloreando el metatile (conserva comportamiento y capa)."""
    l = LAY[layout]
    if layout not in _blocks:
        _blocks[layout] = T.read_blocks(l)
    b = _blocks[layout][y * l["width"] + x]
    p, s = l["primary_tileset"], l["secondary_tileset"]
    lo, hi = K.capas(p, s, b & 0x3FF)
    attr = C.src_attr(p, s, b & 0x3FF)
    m = C.custom(fn(lo.copy()), fn(hi.copy()), attr & 0xFF, (attr >> 12) & 3)
    return m | (b & 0xFC00)


# Tejado de Villa Raíz: claro, medio y sombra -> colores nuevos
TEJADO_LR = [(222, 172, 115), (189, 139, 115), (156, 106, 115)]
TEJADOS = {
    "original": None,
    "rojo": [A.ROOF_L, A.ROOF_M, A.ROOF_D],          # los mismos que molinos y pozo
    "azul": [(123, 172, 222), (82, 123, 189), (65, 82, 139)],
    "marron": [A.WOOD_L, A.WOOD_M, A.WOOD_D],          # los mismos que barriles y cajas
    "verde": [(148, 197, 106), (98, 156, 90), (74, 106, 82)],
}


def recolor_tejado(nuevos):
    mapa = dict(zip(TEJADO_LR, nuevos or TEJADO_LR))

    def fn(img):
        px = img.load()
        for y in range(img.size[1]):
            for x in range(img.size[0]):
                r, g, b, a = px[x, y]
                if a and (r, g, b) in mapa:
                    px[x, y] = mapa[(r, g, b)] + (a,)
        return img
    return fn


def casa(x0, y0, tejado="original"):
    """Casa de Villa Raíz, 5x5, con el tejado del color pedido. Puerta en (x0+3, y0+4)."""
    fn = recolor_tejado(TEJADOS[tejado])
    for yy in range(5):
        for xx in range(5):
            if tejado == "original":
                put(x0 + xx, y0 + yy, src(LR, 2 + xx, 4 + yy))
            elif (xx, yy) == (3, 4):
                put(x0 + xx, y0 + yy, src(LR, 2 + xx, 4 + yy))     # la puerta se queda igual
            else:
                put(x0 + xx, y0 + yy, src_recolor(LR, 2 + xx, 4 + yy, fn))
    put(x0 + 3, y0 + 5, src(LR, 5, 9))       # felpudo de arena


def recolor_naranja(img):
    """Tejado morado -> naranja tostado (mantiene el sombreado)."""
    px = img.load()
    for y in range(img.size[1]):
        for x in range(img.size[0]):
            r, g, b, a = px[x, y]
            if not a:
                continue
            h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
            if s > 0.12 and 0.62 < h < 0.95:          # morados / lilas
                nr, ng, nb = colorsys.hls_to_rgb(0.045, min(0.85, l * 1.08), min(1, s + 0.25))
                px[x, y] = (int(nr * 255), int(ng * 255), int(nb * 255), a)
    return img


def partys_bar(x0, y0):
    """PARTYS BAR: casa de madera de Portual ensanchada (7x4), tejado naranja y cartel.
    Puerta en (x0+3, y0+4)."""
    l = LAY[SP]
    p, s = l["primary_tileset"], l["secondary_tileset"]
    cols = [704, 705, 705, 705, 705, 705, 706]
    roof = cols + [712, 713, 713, 713, 713, 713, 714]
    b, t = K.bloque(p, s, roof, 7, 2)
    custom_block(recolor_naranja(b), recolor_naranja(t), 7, 2, (1,), x0, y0)
    # primer piso (ventanas) y pared con el letrero
    b, t = K.bloque(p, s, [720, 724, 721, 724, 721, 724, 722] + [720, 721, 721, 721, 721, 721, 722], 7, 2)
    t.alpha_composite(A.cartel_bar(), (32, 16))
    custom_block(b, t, 7, 2, (0, 1), x0, y0 + 2)
    # planta baja: ventanas y puerta
    row = [32, 19, 20, 732, 20, 19, 34]
    for i, m in enumerate(row):
        put(x0 + i, y0 + 4, blk(C.mt(p, s, m), 1, 0))
    put(x0 + 3, y0 + 4, src(SP, 5, 19))       # puerta (comportamiento de puerta)
    put(x0 + 3, y0 + 5, src(LR, 5, 9))


def objeto(img, base_block, x, y, coll=1):
    """Barril/caja dibujados sobre la casilla de fondo indicada."""
    l = LAY[R104]
    bg = Image.new("RGBA", (16, 16))
    lo, hi = K.capas(GEN, l["secondary_tileset"], base_block & 0x3FF)
    bg.alpha_composite(lo); bg.alpha_composite(hi); bg.alpha_composite(img)
    put(x, y, blk(C.custom(bg), coll, 3))


def muelle(x0, y0, largo):
    """Muelle vertical de 2 de ancho (tablones del muelle de Azulina girados)."""
    l = LAY[DW]
    p, s = l["primary_tileset"], l["secondary_tileset"]
    b, t = K.bloque(p, s, [552, 553, 553], 3, 1)
    b.alpha_composite(t)
    b = b.rotate(-90, expand=True)             # 16x48: arriba = unión con la arena
    pieces = K.trocear(b, 1, 3)
    head = C.custom(pieces[0])
    body = C.custom(pieces[1])
    for xx in (0, 1):
        put(x0 + xx, y0, blk(head))
        for y in range(1, largo):
            put(x0 + xx, y0 + y, blk(body))
        put(x0 + xx, y0 + largo, src(DW, 13, 10))   # pilotes al final


# ------------------------------------------------------------------ mapa
def bosque(x0, y0, w, h):
    for y in range(h):
        for x in range(w):
            par = (x0 + x) % 2 == 0
            if y == h - 1:
                v = TREE_E if par else TREE_F
            elif (y0 + y) % 2 == 0:
                v = TREE_A if par else TREE_B
            else:
                v = TREE_C if par else TREE_D
            put(x0 + x, y0 + y, v)


def valla(x0, y, w):
    for x in range(x0, x0 + w):
        objeto(A.valla("i" if x == x0 else ("d" if x == x0 + w - 1 else "m")), GRASS, x, y)


# Bosque del Monte Colubo (norte) y laterales
bosque(0, 0, W, 2)
bosque(0, 2, 2, 20); bosque(38, 2, 2, 20)
bosque(2, 2, 2, 2); bosque(36, 2, 2, 2)
# camino al Monte Colubo (cerrado)
for y in (0, 1):
    put(19, y, blk(289, 1, 3)); put(20, y, blk(289, 1, 3))
patch(19, 2, 2, 3)
put(21, 3, SIGN)

# Colinas con molinos y huertos
molino(4, 3); molino(9, 2); molino(31, 3)
fill(4, 7, 3, 1, FLOWERS); fill(9, 6, 3, 1, FLOWERS); fill(31, 7, 3, 1, FLOWERS)
fill(12, 3, 4, 3, blk(13)); valla(12, 6, 4)        # hierba de encuentros (marines y bandidos)
fill(25, 3, 5, 3, blk(13)); valla(25, 6, 5)
fill(35, 5, 2, 3, blk(13))

# Casas
casa(3, 10, "marron")   # alcalde   (puerta 6,14)
partys_bar(16, 7)       # bar       (puerta 19,11)
casa(29, 10, "rojo")    # Luffy     (puerta 32,14)
casa(3, 16, "rojo")     # aldeano   (puerta 6,20)
casa(29, 16, "azul")    # pescador  (puerta 32,20)
casa(10, 15, "azul")    # vecinos (sin entrada)
casa(23, 15, "rojo")
for (x, y) in ((13, 19), (26, 19)):
    put(x, y, GRASS)

# Plaza y caminos de tierra
patch(13, 13, 14, 2)
patch(19, 15, 2, 7)
put(14, 12, SIGN)          # tablón de anuncios de la plaza
fill(13, 12, 1, 1, FLOWERS); fill(25, 12, 2, 1, FLOWERS); fill(9, 12, 1, 3, FLOWERS); fill(30, 12, 0, 1, FLOWERS)
objeto(A.barril(), GRASS, 15, 11); objeto(A.barril(), GRASS, 23, 11); objeto(A.caja(), GRASS, 24, 11)

# Acantilado y escaleras al puerto
for x in range(W):
    put(x, 22, CLIFF)
put(19, 22, STAIR_L); put(20, 22, STAIR_R)
# Playa y mar
fill(0, 23, W, 4, SAND)
for x in range(W):
    put(x, 27, SHORE)
fill(0, 28, W, H - 28, SEA)
for y in range(23, 27):
    put(0, y, src(DW, 11, 0) if False else blk(291, 0, 3)); put(39, y, blk(293, 0, 3))
put(0, 27, blk(299, 0, 3)); put(39, 27, blk(301, 0, 3))
# Puerto: muelle donde atraca el barco de Shanks, con mercancías
muelle(25, 26, 6)
for (x, y, o) in ((23, 24, "b"), (24, 24, "b"), (23, 25, "c"), (28, 24, "c"), (29, 24, "b"), (30, 24, "c")):
    objeto(A.barril() if o == "b" else A.caja(), SAND, x, y)
# Vida del pueblo: pozo en la plaza, tendedero, barca varada y redes de pesca
pz = A.pozo()
objeto(pz.crop((0, 16, 16, 32)), GRASS, 24, 13)
top_pozo = Image.new("RGBA", (16, 16)); top_pozo.alpha_composite(pz.crop((0, 0, 16, 16)))
base = Image.new("RGBA", (16, 16)); lo, hi = K.capas(GEN, LAY[R104]["secondary_tileset"], GRASS & 0x3FF)
base.alpha_composite(lo); base.alpha_composite(hi)
put(24, 12, blk(C.custom(base, top_pozo, 0, K.LAYER_COVERED), 0, 3))
def doble(img, fondo, x, y, coll=1):
    objeto(img.crop((0, 0, 16, 16)), fondo, x, y, coll); objeto(img.crop((16, 0, 32, 16)), fondo, x + 1, y, coll)
doble(A.tendedero(), GRASS, 8, 16)
doble(A.bote(), SAND, 4, 25)
doble(A.redes(), SAND, 32, 24)

out_tileset = os.path.join(T.ROOT, "data/tilesets/secondary/foosha")


def save():
    n = C.escribir(out_tileset)
    K.registrar("Foosha", "foosha", n)
    import paletas_lugar     # colores propios de Foosha (hierba viva, mar turquesa)
    paletas_lugar.aplicar_primario("foosha")
    paletas_lugar.aplicar_secundario("foosha", out_tileset)
    d = os.path.join(T.ROOT, "data/layouts/VillaFoosha")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "map.bin"), "wb").write(struct.pack("<%dH" % len(out), *out))
    open(os.path.join(d, "border.bin"), "wb").write(struct.pack("<4H", SEA, SEA, SEA, SEA))


if __name__ == "__main__":
    save()
    if "--preview" in sys.argv:
        import importlib
        T.load_tileset.cache_clear()
        L = {"width": W, "height": H, "primary_tileset": "gTileset_GeneralFoosha", "secondary_tileset": "gTileset_Foosha"}
        T.render_layout(L, out, grid=True).save(sys.argv[sys.argv.index("--preview") + 1])
    print("Villa Foosha: %dx%d" % (W, H))
