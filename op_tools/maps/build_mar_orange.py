#!/usr/bin/env python3
"""Mar del Este, tramo de Orange Town (Fase 3): al este del Mar de Alvida, al estilo de
Pokémon Odyssey.

  - Por el oeste entra la corriente que viene del Mar de Alvida.
  - Una corriente sube hacia el puerto de Orange Town (arriba).
  - Otra baja hacia el sur, hacia las islas que vendrán (Villa Syrup).
  - Rocas y remolinos, más que en el tramo de Alvida.

Genera el tileset secundario data/tilesets/secondary/mar_orange y el layout
data/layouts/MarOrange. Uso: python3 op_tools/maps/build_mar_orange.py [--preview out.png]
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
OFFSET_ORANGE = 10          # Orange Town (arriba) empieza en la columna 10: su muelle cae en la 31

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


# la corriente del Mar de Alvida sigue hacia el este (empieza lejos del borde: junto a la
# conexión con el Mar de Alvida solo puede haber mar del tileset primario)
fill(9, 4, 16, 2, CORR_E)
# corriente que sube hacia el puerto de Orange Town (acaba 8 filas antes del borde de arriba)
fill(31, 8, 2, 10, CORR_N)
fill(25, 4, 6, 2, CORR_E)
# corriente que baja hacia el sur (las islas que vendrán)
fill(50, 18, 2, 10, CORR_S)
# rocas y remolinos
for (p, x, y) in ((ROCA_G, 14, 10), (REMOLINO, 20, 16), (ROCA_P, 10, 24), (ROCA_G, 26, 22),
                  (REMOLINO, 38, 10), (ROCA_P, 44, 6), (ROCA_G, 40, 26), (REMOLINO, 56, 8),
                  (ROCA_P, 54, 22), (ROCA_G, 58, 14), (REMOLINO, 34, 30), (ROCA_P, 18, 30),
                  (ROCA_P, 46, 32), (ROCA_G, 4, 30), (REMOLINO, 8, 14)):
    pieza(p, x, y)

out_tileset = os.path.join(T.ROOT, "data/tilesets/secondary/mar_orange")


def save():
    n = C.escribir(out_tileset)
    K.registrar("MarOrange", "mar_orange", n)
    import paletas_lugar
    paletas_lugar.aplicar_secundario("foosha", out_tileset)
    d = os.path.join(T.ROOT, "data/layouts/MarOrange")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "map.bin"), "wb").write(struct.pack("<%dH" % len(out), *out))
    open(os.path.join(d, "border.bin"), "wb").write(struct.pack("<4H", AGUA, AGUA, AGUA, AGUA))


if __name__ == "__main__":
    save()
    if "--preview" in sys.argv:
        T.load_tileset.cache_clear()
        L = {"width": W, "height": H, "primary_tileset": "gTileset_GeneralFoosha", "secondary_tileset": "gTileset_MarOrange"}
        T.render_layout(L, out, grid=True).save(sys.argv[sys.argv.index("--preview") + 1])
    print("Mar de Orange: %dx%d" % (W, H))
