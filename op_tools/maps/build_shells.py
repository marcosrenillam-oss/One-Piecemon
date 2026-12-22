#!/usr/bin/env python3
"""Shells Town (exterior), Fase 2, con gráficos de Pokémon Esmeralda.

  - Arriba, en una meseta: la BASE DE LA MARINA del capitán Morgan (el gran edificio
    de Calagua con su cartel MARINE), el cuartel (almacén de Portual) y el PATIO
    amurallado con el poste donde tienen atado a ZORO.
  - En medio: el pueblo, con calles empedradas, casas, el restaurante FOOD FOOD y
    la plaza.
  - Abajo: el puerto (muelle de Portual) donde atraca el bote de LUFFY y COBY.

Genera el tileset secundario data/tilesets/secondary/shells_town y el layout
data/layouts/ShellsTown. Uso: python3 op_tools/maps/build_shells.py [--preview out.png]
"""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T
import compilador as K
import arte_shells as AS
from PIL import Image

GEN = "gTileset_General"
C = K.Compilador(GEN)
LAY = T.layouts()
_blocks = {}

LILY = "LAYOUT_LILYCOVE_CITY"
SP = "LAYOUT_SLATEPORT_CITY"
R104 = "LAYOUT_ROUTE104"
LR = "LAYOUT_LITTLEROOT_TOWN"
DW = "LAYOUT_DEWFORD_TOWN"


def src(layout, x, y):
    l = LAY[layout]
    if layout not in _blocks:
        _blocks[layout] = T.read_blocks(l)
    b = _blocks[layout][y * l["width"] + x]
    return C.mt(l["primary_tileset"], l["secondary_tileset"], b & 0x3FF) | (b & 0xFC00)


def blk(mid, coll=0, elev=3):
    return mid | (coll << 10) | (elev << 12)


def img_de(layout, x, y):
    """Imagen (inferior + superior) de un metatile de un mapa."""
    l = LAY[layout]
    if layout not in _blocks:
        _blocks[layout] = T.read_blocks(l)
    b = _blocks[layout][y * l["width"] + x]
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
BORDILLO = src(SP, 34, 42)            # empedrado con el bordillo blanco abajo (agua debajo)
AGUA_MURO = src(SP, 34, 43)           # agua con la sombra del muro arriba
MAR = src(SP, 36, 47)
CAMINO = blk(src(LILY, 20, 8) & 0x3FF)  # camino de losas de Calagua (a la altura 3, como las escaleras)

W, H = 44, 46   # las 6 filas de abajo, mar abierto: ver la nota de "puerto"
out = [GRASS] * (W * H)


def put(x, y, v):
    if 0 <= x < W and 0 <= y < H:
        out[y * W + x] = v


def fill(x0, y0, w, h, v):
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            put(x, y, v)


def copy(layout, sx, sy, w, h, dx, dy):
    for y in range(h):
        for x in range(w):
            put(dx + x, dy + y, src(layout, sx + x, sy + y))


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


def sobre(fondo_img, arte, coll=1, layer=K.LAYER_NORMAL, behavior=0):
    im = fondo_img.copy()
    im.alpha_composite(arte)
    return blk(C.custom(im, None, behavior, layer), coll, 3)


def arbol(x, y):
    """Árbol redondo de Calagua (2x2)."""
    copy(LILY, 19, 1, 2, 2, x, y)


# ------------------------------------------------------------------ piezas
def base_marina(x0, y0):
    """Gran edificio de Calagua (9x7) con cornisa y el cartel MARINE. Puerta en (x0+4, y0+7)."""
    for i in range(9):                                     # remate del tejado
        put(x0 + i, y0, blk(C.custom(AS.cornisa(img_de(LILY, 23 + i, 1))), 1, 3))
    copy(LILY, 23, 0, 9, 7, x0, y0 + 1)
    pared = img_de(LILY, 25, 2)
    cart = AS.cartel_marine()
    for i in range(3):                                     # el cartel tapa la Poké Ball
        im = pared.copy()
        im.alpha_composite(cart.crop((i * 16, 0, i * 16 + 16, 16)))
        put(x0 + 3 + i, y0 + 5, blk(C.custom(im), 1, 3))
    for (dx, dy) in ((2, 5), (6, 5)):                      # emblemas de gaviota
        put(x0 + dx, y0 + dy, sobre(img_de(LILY, 23 + dx, dy - 1), AS.emblema_marine()))


def cuartel(x0, y0):
    """Almacén de Portual (8x7) como cuartel de los marines. Puerta en (x0+2, y0+6)."""
    copy(SP, 24, 32, 8, 7, x0, y0)
    i = (y0 + 6) * W + x0 + 2                              # puerta cerrada: no se pisa, se lee el cartel
    out[i] = (out[i] & 0x3FF) | (1 << 10) | (3 << 12)


def casa_azul(x0, y0):
    """Casa de Calagua (4x4). Puerta en (x0+1, y0+3)."""
    copy(LILY, 35, 3, 4, 4, x0, y0)


def casa_morada(x0, y0, cartel=None):
    """Casa de madera de Portual (4x4). Puerta en (x0+1, y0+3)."""
    copy(SP, 20, 41, 4, 4, x0, y0)
    if cartel:
        c = AS.cartel(cartel, fondo=(181, 57, 49), luz=(230, 98, 82), letras=(255, 247, 214), w=64)
        for i in range(4):
            fondo = img_de(SP, 20 + i, 42)
            put(x0 + i, y0 + 1, sobre(fondo, c.crop((i * 16, 0, i * 16 + 16, 16))))


def casa_larga(x0, y0):
    """Casa larga de Portual (6x4), sin puerta."""
    copy(SP, 24, 41, 6, 4, x0, y0)


def barco_vela(x0, y0):
    copy(SP, 34, 44, 3, 3, x0, y0)


def muro(x, y):
    put(x, y, blk(C.custom(AS.muro()), 1, 3))


def poste(x, y):
    """Poste de ZORO (2 casillas: la de arriba se pinta por encima del personaje)."""
    p = AS.poste()
    tierra = Image.new("RGBA", (16, 16))
    lo, hi = K.capas(GEN, "gTileset_Petalburg", 289)
    tierra.alpha_composite(lo)
    tierra.alpha_composite(hi)
    put(x, y, blk(C.custom(tierra, p.crop((0, 0, 16, 16)), 0, K.LAYER_COVERED), 0, 3))
    abajo = tierra.copy()
    abajo.alpha_composite(p.crop((0, 16, 16, 32)))
    put(x, y + 1, blk(C.custom(abajo), 1, 3))


def muelle(x0, y0, largo):
    """Muelle vertical de 2 de ancho (tablones de Azulina girados), como el de Foosha."""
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
        put(x0 + xx, y0 + largo, blk(C.custom(img_de(DW, 13, 10))))   # punta del muelle: se puede atracar


# ------------------------------------------------------------------ mapa
# bosque alrededor (norte y lados)
bosque(0, 0, W, 2)
bosque(0, 2, 2, 28); bosque(W - 2, 2, 2, 28)

# --- meseta de la Marina ---
fill(2, 11, W - 4, 1, CAMINO)
base_marina(18, 3)                 # puerta (22, 10)
cuartel(29, 4)                     # puerta (31, 10)
put(22, 11, CAMINO)
# patio de Zoro: muro de piedra alrededor y tierra dentro
for x in range(6, 16):
    muro(x, 3); muro(x, 10)
for y in range(3, 11):
    muro(6, y); muro(15, y)
patch(7, 4, 8, 6)
poste(10, 5)
arbol(2, 3); arbol(2, 7); arbol(38, 3); arbol(38, 7)
fill(16, 9, 2, 1, FLOWERS); fill(27, 9, 2, 1, FLOWERS)

# acantilado de la meseta, con las escaleras de la base
for x in range(2, W - 2):
    put(x, 12, src(R104, 15, 54))
    put(x, 13, EMPEDRADO)
put(21, 12, src(R104, 16, 54)); put(22, 12, src(R104, 17, 54))

# --- el pueblo ---
fill(2, 14, W - 4, 1, EMPEDRADO)           # calle mayor
fill(2, 15, W - 4, 1, GRASS)
fill(21, 16, 2, 14, EMPEDRADO)             # calle que baja al puerto
fill(2, 22, W - 4, 1, EMPEDRADO)           # calle de en medio
casa_azul(4, 17)                           # puerta (5, 20)
casa_azul(10, 17)                          # puerta (11, 20)
casa_morada(26, 17, "FOOD FOOD")           # restaurante, puerta (27, 20)
casa_larga(33, 17)
casa_azul(4, 24)                           # puerta (5, 27)
casa_morada(12, 24)                        # puerta (13, 27)
casa_azul(30, 24)                          # puerta (31, 27)
casa_azul(36, 24)
for (x, y) in ((5, 21), (11, 21), (27, 21), (5, 28), (13, 28), (31, 28)):
    put(x, y, EMPEDRADO)
arbol(16, 17); arbol(16, 24); arbol(24, 24)
fill(23, 18, 2, 1, FLOWERS); fill(19, 18, 2, 1, FLOWERS); fill(8, 20, 2, 1, FLOWERS)
fill(26, 27, 3, 1, FLOWERS); fill(34, 27, 2, 1, FLOWERS); fill(9, 27, 2, 1, FLOWERS)
put(20, 16, SIGN)                          # cartel del pueblo
put(24, 21, SIGN)                          # cartel del restaurante

# --- puerto ---
# Lo que se ve desde el Mar de Alvida (conexión de abajo) se dibuja con los metatiles de ESE mapa:
# junto al borde solo puede haber mar del tileset primario. Por eso hay 6 filas de mar abierto
# entre los barcos del puerto y el borde.
fill(0, 30, W, 2, EMPEDRADO)
fill(0, 32, W, 1, BORDILLO)
fill(0, 33, W, 1, AGUA_MURO)
fill(0, 34, W, H - 34, MAR)
muelle(21, 32, 5)
barco_vela(8, 34); barco_vela(31, 34); barco_vela(36, 35)

out_tileset = os.path.join(T.ROOT, "data/tilesets/secondary/shells_town")


def save():
    n = C.escribir(out_tileset)
    K.registrar("ShellsTown", "shells_town", n)
    import paletas_lugar
    paletas_lugar.aplicar_secundario("foosha", out_tileset)
    d = os.path.join(T.ROOT, "data/layouts/ShellsTown")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "map.bin"), "wb").write(struct.pack("<%dH" % len(out), *out))
    open(os.path.join(d, "border.bin"), "wb").write(struct.pack("<4H", MAR, MAR, MAR, MAR))


if __name__ == "__main__":
    save()
    if "--preview" in sys.argv:
        T.load_tileset.cache_clear()
        L = {"width": W, "height": H, "primary_tileset": "gTileset_GeneralFoosha", "secondary_tileset": "gTileset_ShellsTown"}
        T.render_layout(L, out, grid=True).save(sys.argv[sys.argv.index("--preview") + 1])
    print("Shells Town: %dx%d" % (W, H))
