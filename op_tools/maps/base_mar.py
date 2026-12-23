#!/usr/bin/env python3
"""Base común para los mares del East Blue (Fase 4 en adelante), al estilo de Pokémon Odyssey:
agua de Esmeralda, corrientes que arrastran la balsa (con su flecha), rocas y remolinos.

    construir("MarSyrup", "mar_syrup", corrientes=[(x, y, w, h, "E"), ...],
              piezas=[("roca_g", x, y), ("roca_p", x, y), ("remolino", x, y)])

Las rocas y los remolinos son del tileset primario; las corrientes, del secundario: junto a
un borde con conexión tiene que haber al menos 6 filas sin corrientes.
"""
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T  # noqa: E402
import compilador as K  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

GEN = "gTileset_General"
PAC = "gTileset_Pacifidlog"
C = K.Compilador(GEN)


MB_E, MB_W, MB_N, MB_S = 80, 81, 82, 83


def blk(mid, coll=0, elev=1):
    return mid | (coll << 10) | (elev << 12)


AGUA = blk(368)
ROCA_P = [[blk(373, 1, 0), blk(374, 1, 0)], [blk(381, 1, 0), blk(382, 1, 0)]]
REMOLINO = [[blk(336, 1, 0), blk(337, 1, 0)], [blk(344, 1, 0), blk(345, 1, 0)]]
ROCA_G = [[blk(370, 1, 0), blk(379, 1, 0), blk(372, 1, 0)],
          [blk(378, 1, 0), blk(113, 1, 0), blk(380, 1, 0)],
          [blk(386, 1, 0), blk(121, 1, 0), blk(388, 1, 0)]]


def corriente(dx, dy, comportamiento, C=C):
    """Agua del primario (animada) + espuma y una flecha encima, hacia (dx, dy)."""
    base, _ = K.capas(GEN, PAC, 368)
    top = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(top)
    espuma, flecha = (214, 238, 255, 255), (255, 255, 255, 255)

    def p(x, y):
        # coordenadas en el sistema "hacia el este" -> giradas a la dirección pedida
        if (dx, dy) == (1, 0):
            return (x, y)
        if (dx, dy) == (-1, 0):
            return (15 - x, 15 - y)
        if (dx, dy) == (0, 1):
            return (15 - y, x)
        return (y, 15 - x)

    for (x0, x1, y) in ((1, 5, 3), (9, 13, 12)):       # dos rayas de espuma
        for x in range(x0, x1 + 1):
            d.point(p(x, y), fill=espuma)
    for k in range(4):                                  # flecha ">" de 2 px de grosor
        for g in (0, 1):
            d.point(p(7 + k + g, 4 + k), fill=flecha)
            d.point(p(7 + k + g, 11 - k), fill=flecha)
    return blk(C.custom(base, top, comportamiento, K.LAYER_COVERED))


CORR_E = corriente(1, 0, MB_E)
CORR_W = corriente(-1, 0, MB_W)
CORR_N = corriente(0, -1, MB_N)
CORR_S = corriente(0, 1, MB_S)


PIEZAS = {"roca_p": ROCA_P, "roca_g": ROCA_G, "remolino": REMOLINO}
DIRS = {"E": CORR_E, "W": CORR_W, "N": CORR_N, "S": CORR_S}


def construir(nombre, carpeta, corrientes=(), piezas=(), W=64, H=36):
    out = [AGUA] * (W * H)

    def put(x, y, v):
        if 0 <= x < W and 0 <= y < H:
            out[y * W + x] = v

    for (x0, y0, w, h, d) in corrientes:
        for y in range(y0, y0 + h):
            for x in range(x0, x0 + w):
                put(x, y, DIRS[d])
    for (t, x, y) in piezas:
        for j, fila in enumerate(PIEZAS[t]):
            for i, v in enumerate(fila):
                put(x + i, y + j, v)
    d = os.path.join(T.ROOT, "data/tilesets/secondary", carpeta)
    n = C.escribir(d)
    K.registrar(nombre, carpeta, n)
    import paletas_lugar
    paletas_lugar.aplicar_secundario("foosha", d)
    d = os.path.join(T.ROOT, "data/layouts", nombre)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "map.bin"), "wb").write(struct.pack("<%dH" % len(out), *out))
    open(os.path.join(d, "border.bin"), "wb").write(struct.pack("<4H", AGUA, AGUA, AGUA, AGUA))
    if "--preview" in sys.argv:
        T.load_tileset.cache_clear()
        L = {"width": W, "height": H, "primary_tileset": "gTileset_GeneralFoosha", "secondary_tileset": "gTileset_" + nombre}
        T.render_layout(L, out, grid=True).save(sys.argv[sys.argv.index("--preview") + 1])
    print("%s: %dx%d" % (nombre, W, H))
    return out
