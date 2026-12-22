#!/usr/bin/env python3
"""Mar del Este, tramo de Alvida (Fase 2): entre el Mar del Este de Foosha, la Isla de
Alvida (al sur) y Shells Town (al norte), al estilo de Pokémon Odyssey.

  - Por el oeste entra la corriente del East Blue que trae la balsa desde Foosha.
  - Una corriente baja hacia la Isla de Alvida y otra sube hacia el puerto de Shells Town.
  - Rocas y remolinos por el camino.

Genera el tileset secundario data/tilesets/secondary/mar_alvida y el layout
data/layouts/MarAlvida. Uso: python3 op_tools/maps/build_mar_alvida.py [--preview out.png]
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

W, H = 64, 36
OFFSET_SHELLS = 18          # Shells Town (arriba) empieza en la columna 18
OFFSET_ALVIDA = 2           # la Isla de Alvida (abajo) empieza en la columna 2

MB_E, MB_W, MB_N, MB_S = 80, 81, 82, 83


def blk(mid, coll=0, elev=1):
    return mid | (coll << 10) | (elev << 12)


AGUA = blk(368)
ROCA_P = [[blk(373, 1, 0), blk(374, 1, 0)], [blk(381, 1, 0), blk(382, 1, 0)]]
REMOLINO = [[blk(336, 1, 0), blk(337, 1, 0)], [blk(344, 1, 0), blk(345, 1, 0)]]
ROCA_G = [[blk(370, 1, 0), blk(379, 1, 0), blk(372, 1, 0)],
          [blk(378, 1, 0), blk(113, 1, 0), blk(380, 1, 0)],
          [blk(386, 1, 0), blk(121, 1, 0), blk(388, 1, 0)]]


def corriente(dx, dy, comportamiento):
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

out = [AGUA] * (W * H)


def put(x, y, v):
    if 0 <= x < W and 0 <= y < H:
        out[y * W + x] = v


def fill(x0, y0, w, h, v):
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            put(x, y, v)


def pieza(p, x, y):
    for j, fila in enumerate(p):
        for i, v in enumerate(fila):
            put(x + i, y + j, v)


# la corriente del East Blue entra por el oeste (viene del Mar del Este de Foosha)
fill(0, 4, 16, 2, CORR_E)
# corriente que sube hacia el puerto de Shells Town
fill(44, 8, 2, 10, CORR_N)
# corriente que baja hacia la Isla de Alvida
fill(20, 20, 2, 9, CORR_S)   # acaba 7 filas antes del borde: la isla no ve los metatiles propios del mar
# rocas y remolinos
for (p, x, y) in ((ROCA_G, 6, 12), (REMOLINO, 12, 18), (ROCA_P, 4, 26), (ROCA_G, 28, 10),
                  (REMOLINO, 33, 22), (ROCA_P, 26, 28), (ROCA_G, 52, 24), (REMOLINO, 56, 12),
                  (ROCA_P, 38, 2), (ROCA_P, 60, 4), (REMOLINO, 48, 30), (ROCA_P, 14, 31),
                  (ROCA_G, 36, 15), (ROCA_P, 58, 32)):
    pieza(p, x, y)

out_tileset = os.path.join(T.ROOT, "data/tilesets/secondary/mar_alvida")


def save():
    n = C.escribir(out_tileset)
    K.registrar("MarAlvida", "mar_alvida", n)
    import paletas_lugar
    paletas_lugar.aplicar_secundario("foosha", out_tileset)
    d = os.path.join(T.ROOT, "data/layouts/MarAlvida")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "map.bin"), "wb").write(struct.pack("<%dH" % len(out), *out))
    open(os.path.join(d, "border.bin"), "wb").write(struct.pack("<4H", AGUA, AGUA, AGUA, AGUA))


if __name__ == "__main__":
    save()
    if "--preview" in sys.argv:
        T.load_tileset.cache_clear()
        L = {"width": W, "height": H, "primary_tileset": "gTileset_GeneralFoosha", "secondary_tileset": "gTileset_MarAlvida"}
        T.render_layout(L, out, grid=True).save(sys.argv[sys.argv.index("--preview") + 1])
    print("Mar de Alvida: %dx%d" % (W, H))
