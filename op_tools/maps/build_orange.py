#!/usr/bin/env python3
"""Orange Town (exterior), Fase 3, con gráficos de Pokémon Esmeralda.

Un pueblo de tejados naranjas que los Piratas de Buggy han dejado vacío:

  - Arriba: la plaza y el BAR que Buggy ha tomado como cuartel (el Casino de Malvalona con
    los tejados en naranja), con las banderas de la calavera de nariz roja.
  - En medio: la casa del alcalde BOODLE, la tienda de comida para mascotas de CHOUCHOU
    (cartel PET FOOD) y las casas del pueblo, con las puertas cerradas.
  - A la izquierda: la calle arrasada por la Bala Buggy (tablones, tejas y piedras).
  - Abajo: el puerto, con el muelle donde se atraca y sitio para el barco de Buggy.

Genera el tileset secundario data/tilesets/secondary/orange_town y el layout
data/layouts/OrangeTown. Uso: python3 op_tools/maps/build_orange.py [--preview out.png]
"""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T
import compilador as K
import arte_shells as AS
import arte_orange as AO
from PIL import Image

GEN = "gTileset_General"
C = K.Compilador(GEN)
LAY = T.layouts()
_blocks = {}

MV = "LAYOUT_MAUVILLE_CITY"
SP = "LAYOUT_SLATEPORT_CITY"
LILY = "LAYOUT_LILYCOVE_CITY"
DW = "LAYOUT_DEWFORD_TOWN"


def _b(layout, x, y):
    l = LAY[layout]
    if layout not in _blocks:
        _blocks[layout] = T.read_blocks(l)
    return l, _blocks[layout][y * l["width"] + x]


def src(layout, x, y):
    l, b = _b(layout, x, y)
    return C.mt(l["primary_tileset"], l["secondary_tileset"], b & 0x3FF) | (b & 0xFC00)


_nar = {}


def src_naranja(layout, x, y):
    """Como src(), pero con los rosas del tejado pasados a naranja (conserva comportamiento y capa)."""
    l, b = _b(layout, x, y)
    p, s, mid = l["primary_tileset"], l["secondary_tileset"], b & 0x3FF
    if (p, s, mid) not in _nar:
        lo, hi = K.capas(p, s, mid)
        attr = C.src_attr(p, s, mid)
        lo2, hi2 = AO.naranja(lo), AO.naranja(hi)
        if list(lo2.getdata()) == list(lo.getdata()) and list(hi2.getdata()) == list(hi.getdata()):
            _nar[(p, s, mid)] = C.mt(p, s, mid)          # no tenía rosa: se reutiliza tal cual
        else:
            _nar[(p, s, mid)] = C.custom(lo2, hi2, attr & 0xFF, (attr >> 12) & 3)
    return _nar[(p, s, mid)] | (b & 0xFC00)


def blk(mid, coll=0, elev=3):
    return mid | (coll << 10) | (elev << 12)


def img_de(layout, x, y):
    l, b = _b(layout, x, y)
    lo, hi = K.capas(l["primary_tileset"], l["secondary_tileset"], b & 0x3FF)
    im = Image.new("RGBA", (16, 16))
    im.alpha_composite(lo)
    im.alpha_composite(hi)
    return im


GRASS = blk(1)
FLOWERS = blk(4)
SIGN = blk(3, 1, 3)
TREE_A, TREE_B = blk(468, 1, 0), blk(469, 1, 0)
TREE_C, TREE_D = blk(476, 1, 0), blk(477, 1, 0)
TREE_E, TREE_F = blk(484, 1, 0), blk(485, 1, 0)
PATCH = [[blk(280), blk(281), blk(282)], [blk(288), blk(289), blk(290)], [blk(296), blk(297), blk(298)]]
EMPEDRADO = src(SP, 30, 40)
BORDILLO = src(SP, 34, 42)
AGUA_MURO = src(SP, 34, 43)
MAR = src(SP, 36, 47)

W, H = 44, 44   # las 6 filas de abajo, mar abierto (se ven desde el Mar de Orange)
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


def copy(layout, sx, sy, w, h, dx, dy, naranja=True):
    f = src_naranja if naranja else src
    for y in range(h):
        for x in range(w):
            put(dx + x, dy + y, f(layout, sx + x, sy + y))


def patch(x0, y0, w, h):
    for y in range(h):
        for x in range(w):
            r = 0 if y == 0 else (2 if y == h - 1 else 1)
            c = 0 if x == 0 else (2 if x == w - 1 else 1)
            put(x0 + x, y0 + y, PATCH[r][c])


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


def arbol(x, y):
    copy(LILY, 19, 1, 2, 2, x, y, naranja=False)


def tile_img(v):
    """Imagen de un bloque ya colocado (de cualquier tileset compilado)."""
    mid = v & 0x3FF
    if mid < 512:
        lo, hi = K.capas("gTileset_General", "gTileset_Petalburg", mid)
        im = Image.new("RGBA", (16, 16))
        im.alpha_composite(lo)
        im.alpha_composite(hi)
        return im
    entries, _ = C.metas[mid - 512]
    im = Image.new("RGBA", (16, 16))
    px = im.load()
    for i, t in enumerate(entries):
        ox, oy = (i % 2) * 8, ((i % 4) // 2) * 8
        for y in range(8):
            for x in range(8):
                c = t[y][x]
                if c is not None:
                    px[ox + x, oy + y] = c + (255,)
    return im


def sobre(fondo_img, arte, coll=1, behavior=0):
    im = fondo_img.copy()
    im.alpha_composite(arte)
    return blk(C.custom(im, None, behavior, K.LAYER_NORMAL), coll, 3)


# ------------------------------------------------------------------ piezas
def bar_buggy(x0, y0):
    """El Casino de Malvalona (7x4) en naranja: el bar de Buggy. Puerta en (x0+3, y0+3)."""
    copy(MV, 5, 10, 7, 4, x0, y0)
    band = AO.bandera_buggy()
    # la bandera de Buggy sobre el tejado (2x2), en el centro
    for j in range(2):
        for i in range(2):
            fondo = tile_img(get(x0 + 2 + i, y0 + j))
            put(x0 + 2 + i + 0, y0 + j, sobre(fondo, band.crop((i * 16, j * 16, i * 16 + 16, j * 16 + 16))))
    # y el cartel BAR al lado
    c = AS.cartel("BAR", fondo=(156, 33, 33), luz=(214, 74, 66), letras=(255, 239, 173), w=32)
    for i in range(2):
        fondo = tile_img(get(x0 + 4 + i, y0 + 1))
        put(x0 + 4 + i, y0 + 1, sobre(fondo, c.crop((i * 16, 0, i * 16 + 16, 16))))


def mastil(x, y):
    """Banderín de Buggy (2 casillas: la de arriba se pinta por encima del personaje)."""
    m = AO.mastil_bandera()
    fondo = tile_img(get(x, y))
    put(x, y, blk(C.custom(fondo, m.crop((0, 0, 16, 16)), 0, K.LAYER_COVERED), 0, 3))
    abajo = tile_img(get(x, y + 1))
    abajo.alpha_composite(m.crop((0, 16, 16, 32)))
    put(x, y + 1, blk(C.custom(abajo), 1, 3))


def casa_alcalde(x0, y0):
    """Casa grande (5x4) de Malvalona. Puerta en (x0+1, y0+3)."""
    copy(MV, 34, 2, 5, 4, x0, y0)


def casa(x0, y0):
    """Casa pequeña (4x4). Puerta en (x0+1, y0+3)."""
    copy(MV, 18, 11, 4, 4, x0, y0)


def casa_larga(x0, y0, cartel=None):
    """Casa de 5x4 con escaparate. Puerta en (x0+1, y0+3)."""
    copy(MV, 31, 11, 5, 4, x0, y0)
    if cartel:
        c = AS.cartel(cartel, fondo=(49, 115, 57), luz=(90, 165, 90), letras=(255, 247, 214), w=48)
        for i in range(3):
            fondo = tile_img(get(x0 + 2 + i, y0 + 2))
            put(x0 + 2 + i, y0 + 2, sobre(fondo, c.crop((i * 16, 0, i * 16 + 16, 16))))


def casa_amarilla(x0, y0):
    """Casa amarilla de tejado gris (4x5), sin puerta."""
    copy(MV, 36, 11, 4, 5, x0, y0)


def escombros(x0, y0, w, h, semilla=1):
    """La calle arrasada: tierra con montones de lo que eran las casas y restos sueltos."""
    tierra = tile_img(PATCH[1][1])
    patch(x0, y0, w, h)
    k = semilla
    ocupado = set()
    for (mx, my, mw, mh) in ((1, 1, 3, 2), (6, 1, 2, 2), (10, 2, 3, 2), (2, 4, 2, 2), (8, 4, 3, 2),
                             (12, 5, 2, 2)):
        if mx + mw > w - 1 or my + mh > h - 1:
            continue
        big = AO.monton(tierra, mw, mh, semilla + mx * 13 + my)
        for j in range(mh):
            for i in range(mw):
                put(x0 + mx + i, y0 + my + j, blk(C.custom(big.crop((i * 16, j * 16, i * 16 + 16, j * 16 + 16))), 1, 3))
                ocupado.add((mx + i, my + j))
    for j in range(1, h - 1):
        for i in range(1, w - 1):
            k += 7
            if (i, j) in ocupado or (i * 5 + j * 3 + semilla) % 4:
                continue
            put(x0 + i, y0 + j, blk(C.custom(AO.escombros(tierra, k, False)), 0, 3))


def barco_vela(x0, y0):
    copy(SP, 34, 44, 3, 3, x0, y0, naranja=False)


def muelle(x0, y0, largo):
    l = LAY[DW]
    p, s = l["primary_tileset"], l["secondary_tileset"]
    b, t = K.bloque(p, s, [552, 553, 553], 3, 1)
    b.alpha_composite(t)
    b = b.rotate(-90, expand=True)
    pieces = K.trocear(b, 1, 3)
    head, body = C.custom(pieces[0]), C.custom(pieces[1])
    for xx in (0, 1):
        put(x0 + xx, y0, blk(head))
        for y in range(1, largo):
            put(x0 + xx, y0 + y, blk(body))
        put(x0 + xx, y0 + largo, blk(C.custom(img_de(DW, 13, 10))))   # punta: se puede atracar


# ------------------------------------------------------------------ mapa
bosque(0, 0, W, 2)
bosque(0, 2, 2, 26); bosque(W - 2, 2, 2, 26)

# --- la plaza y el bar de Buggy ---
fill(8, 7, 28, 3, EMPEDRADO)
bar_buggy(18, 3)                        # puerta (21, 6)
fill(2, 10, W - 4, 1, EMPEDRADO)        # calle de arriba
arbol(3, 3); arbol(3, 7); arbol(38, 3); arbol(38, 7); arbol(9, 3); arbol(32, 3)
fill(14, 5, 3, 1, FLOWERS); fill(27, 5, 3, 1, FLOWERS)
mastil(16, 3); mastil(26, 3); mastil(12, 7); mastil(31, 7)

# --- casas del centro ---
casa_alcalde(4, 12)                     # puerta (5, 15)
casa(11, 12)                            # puerta (12, 15)
casa_larga(27, 12, "PET FOOD")          # tienda de CHOUCHOU, puerta (28, 15)
casa_amarilla(35, 11)
fill(2, 16, W - 4, 1, EMPEDRADO)        # calle de en medio
fill(21, 10, 2, 18, EMPEDRADO)          # calle que baja al puerto
put(26, 15, SIGN)                       # cartel de la tienda
fill(16, 12, 3, 1, FLOWERS); fill(16, 14, 2, 1, FLOWERS); fill(33, 13, 2, 1, FLOWERS)
arbol(23, 12)

# --- la calle arrasada por la Bala Buggy ---
escombros(3, 18, 15, 8)
put(18, 18, SIGN)                       # "aquí había casas..."

# --- más casas a la derecha ---
casa(26, 18)                            # puerta (27, 21)
casa_alcalde(32, 18)                    # puerta (33, 21): cerrada a cal y canto
put(33, 21, (get(33, 21) & 0x3FF) | (1 << 10) | (3 << 12))
fill(23, 22, W - 25, 1, EMPEDRADO)
arbol(38, 23); arbol(29, 24); fill(24, 25, 3, 1, FLOWERS); fill(33, 25, 3, 1, FLOWERS)
put(20, 26, SIGN)                       # cartel del pueblo

# --- puerto ---
fill(0, 28, W, 2, EMPEDRADO)
fill(0, 30, W, 1, BORDILLO)
fill(0, 31, W, 1, AGUA_MURO)
fill(0, 32, W, H - 32, MAR)
muelle(21, 30, 5)
barco_vela(6, 32); barco_vela(12, 33)

out_tileset = os.path.join(T.ROOT, "data/tilesets/secondary/orange_town")


def save():
    n = C.escribir(out_tileset)
    K.registrar("OrangeTown", "orange_town", n)
    import paletas_lugar
    paletas_lugar.aplicar_secundario("foosha", out_tileset)
    d = os.path.join(T.ROOT, "data/layouts/OrangeTown")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "map.bin"), "wb").write(struct.pack("<%dH" % len(out), *out))
    open(os.path.join(d, "border.bin"), "wb").write(struct.pack("<4H", MAR, MAR, MAR, MAR))


if __name__ == "__main__":
    save()
    if "--preview" in sys.argv:
        T.load_tileset.cache_clear()
        L = {"width": W, "height": H, "primary_tileset": "gTileset_GeneralFoosha", "secondary_tileset": "gTileset_OrangeTown"}
        T.render_layout(L, out, grid=True).save(sys.argv[sys.argv.index("--preview") + 1])
    print("Orange Town: %dx%d" % (W, H))
