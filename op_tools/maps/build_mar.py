#!/usr/bin/env python3
"""Mar del Este alrededor de Villa Foosha, al estilo de Pokémon Odyssey.

Al sur del puerto de Foosha se abre el mar: se navega en la balsa por un mar grande
con corrientes que empujan (se ven como espuma y flechas sobre el agua) y islotes de
roca por el camino:

  - Un remolino de corrientes (este -> sur -> oeste -> norte) alrededor de los
    Islotes de las Gaviotas, en el centro.
  - Al este, la corriente del East Blue lleva la balsa hacia el tramo de Alvida
    (Isla de Alvida y Shells Town, Fase 2).

Genera el tileset secundario data/tilesets/secondary/mar_este y el layout
data/layouts/MarEste. Uso: python3 op_tools/maps/build_mar.py [--preview out.png]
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

W, H = 64, 40
OFFSET_FOOSHA = 12          # Foosha empieza en la columna 12 de este mapa

MB_E, MB_W, MB_N, MB_S = 80, 81, 82, 83


def blk(mid, coll=0, elev=1):
    return mid | (coll << 10) | (elev << 12)


AGUA = blk(368)
ROCA_P = [[blk(373, 1, 0), blk(374, 1, 0)], [blk(381, 1, 0), blk(382, 1, 0)]]       # roca 2x2
REMOLINO = [[blk(336, 1, 0), blk(337, 1, 0)], [blk(344, 1, 0), blk(345, 1, 0)]]    # roca con espuma 2x2
ROCA_G = [[blk(370, 1, 0), blk(379, 1, 0), blk(372, 1, 0)],                          # peñasco 3x3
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


# --- remolino de corrientes alrededor de los Islotes de las Gaviotas ---
X0, X1, Y0, Y1 = 15, 47, 10, 30        # esquinas exteriores (carriles de 2 casillas)
# El remolino NO se cierra: el carril del oeste sube hasta salir a agua en calma
# por la esquina de arriba a la izquierda (si se cerrara, la balsa daría vueltas
# para siempre, porque en una corriente no se puede maniobrar).
fill(X0 + 2, Y0, X1 - X0 - 1, 2, CORR_E)              # norte: va al este
fill(X1 - 1, Y0, 2, Y1 - Y0 + 1, CORR_S)              # este: baja
fill(X0, Y1 - 1, X1 - X0 + 1, 2, CORR_W)              # sur: va al oeste
fill(X0, Y0, 2, Y1 - Y0 + 1, CORR_N)                  # oeste: sube y suelta la balsa
fill(X1 - 1, Y1 - 1, 2, 2, CORR_W)                    # esquinas: giran
fill(X0, Y1 - 1, 2, 2, CORR_N)

# islotes en el centro del remolino
pieza(ROCA_G, 28, 17); pieza(ROCA_G, 31, 18); pieza(ROCA_P, 26, 20)
pieza(REMOLINO, 35, 16); pieza(REMOLINO, 23, 15); pieza(ROCA_P, 34, 22)
pieza(REMOLINO, 30, 24); pieza(ROCA_P, 38, 20)

# rocas sueltas por el resto del mar
for (p, x, y) in ((ROCA_P, 4, 6), (REMOLINO, 8, 14), (ROCA_G, 3, 22), (REMOLINO, 9, 32),
                  (ROCA_P, 22, 35), (REMOLINO, 36, 34), (ROCA_G, 44, 34), (ROCA_P, 51, 6),
                  (REMOLINO, 52, 16), (ROCA_P, 50, 26), (REMOLINO, 26, 4), (ROCA_P, 40, 3)):
    pieza(p, x, y)

# --- al este, la corriente del East Blue lleva hacia la Isla de Alvida y Shells Town ---
fill(52, 4, 12, 2, CORR_E)

out_tileset = os.path.join(T.ROOT, "data/tilesets/secondary/mar_este")


def save():
    n = C.escribir(out_tileset)
    K.registrar("MarEste", "mar_este", n)
    import paletas_lugar     # el mismo mar turquesa que Foosha
    paletas_lugar.aplicar_secundario("foosha", out_tileset)
    d = os.path.join(T.ROOT, "data/layouts/MarEste")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "map.bin"), "wb").write(struct.pack("<%dH" % len(out), *out))
    open(os.path.join(d, "border.bin"), "wb").write(struct.pack("<4H", AGUA, AGUA, AGUA, AGUA))


if __name__ == "__main__":
    save()
    if "--preview" in sys.argv:
        T.load_tileset.cache_clear()
        L = {"width": W, "height": H, "primary_tileset": "gTileset_GeneralFoosha", "secondary_tileset": "gTileset_MarEste"}
        T.render_layout(L, out, grid=True).save(sys.argv[sys.argv.index("--preview") + 1])
    print("Mar del Este: %dx%d" % (W, H))
