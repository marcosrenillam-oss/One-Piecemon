#!/usr/bin/env python3
"""Interfaz de combate pirata.

- Fondo de combate de playa (entorno ARENA): cielo, mar del East Blue con la isla
  de Foosha a lo lejos y la orilla; el rival flota en el agua y el jugador pisa la arena.
  graphics/battle_environment/sand/{tiles.png,map.bin,anim_tiles.png,anim_map.bin,palette.pal}
- Cuadro de mensajes del combate de madera con remaches dorados e interior de
  pergamino: graphics/battle_interface/textbox.png (baldosas 3..0x11) y textbox_0.pal
- Colores de los menús de acción y movimientos: graphics/battle_interface/text.pal

Uso: python3 op_tools/sprites/combate_ui.py [--preview salida.png]
"""
import math, os, struct, sys
import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
ENV = os.path.join(RAIZ, "graphics/battle_environment/sand")
BI = os.path.join(RAIZ, "graphics/battle_interface")

# ---------------------------------------------------------------- fondo de playa
P = [
    (0, 0, 0),          # 0 (transparente)
    (208, 236, 248),    # 1 cielo claro
    (160, 208, 248),    # 2 cielo
    (248, 248, 248),    # 3 nube
    (208, 224, 240),    # 4 nube sombra
    (96, 152, 104),     # 5 isla
    (64, 112, 80),      # 6 isla sombra
    (72, 144, 216),     # 7 mar lejano
    (48, 112, 192),     # 8 mar
    (40, 88, 168),      # 9 mar profundo
    (136, 200, 240),    # 10 brillo de ola
    (232, 248, 248),    # 11 espuma
    (248, 232, 176),    # 12 arena clara
    (232, 208, 144),    # 13 arena
    (200, 168, 112),    # 14 arena mojada / sombra
    (248, 224, 120),    # 15 sol
]
W, H = 256, 112


def escena(plataformas=True):
    a = np.zeros((H, W), np.uint8)
    for y in range(H):
        for x in range(W):
            # cielo con franjas suaves (patrón de 8 px para poder repetir baldosas)
            if y < 30:
                c = 1 if y < 14 or (y < 20 and (x + y) % 2) else 2
            else:
                c = 7 if y < 38 else (8 if y < 62 else 9)
                if y >= 38 and (y % 8 == 3) and ((x + (y // 8) * 3) % 16) < 5:
                    c = 10                                         # rayas de ola
            orilla = 40 + x * 0.36 + 3 * math.sin(x / 9.0)
            if y > orilla:
                c = 12 if y > orilla + 6 else (11 if y < orilla + 2 else 14)
                if y > orilla + 6 and ((x * 7 + y * 13) % 29 == 0):
                    c = 13                                         # granos de arena
            a[y, x] = c
    # sol y nubes
    for y in range(4, 22):
        for x in range(200, 222):
            if (x - 211) ** 2 + (y - 13) ** 2 < 60:
                a[y, x] = 15
    for cx, cy, r in ((40, 12, 7), (52, 9, 8), (64, 13, 6), (140, 18, 5), (150, 15, 6), (160, 19, 5)):
        for y in range(cy - r, cy + r):
            for x in range(cx - r - 2, cx + r + 2):
                if ((x - cx) / (r + 2)) ** 2 + ((y - cy) / r) ** 2 < 1 and 0 <= y < 30:
                    a[y, x] = 4 if y > cy + r * 0.3 else 3
    # isla de Foosha a lo lejos con su molino
    for x in range(8, 70):
        top = 30 - int(7 * math.sin(math.pi * (x - 8) / 62) ** 0.7)
        for y in range(top, 31):
            a[y, x] = 6 if (x > 50 or y > 28) else 5
    for y in range(17, 24):
        a[y, 30] = 3
    for d in range(-3, 4):
        a[18 + d, 30 + d] = 4; a[18 - d, 30 + d] = 4
    if plataformas:
        # rival: anillo de espuma en el agua
        for y in range(44, 76):
            for x in range(110, 240):
                u, v = (x - 175) / 62, (y - 60) / 13
                d = u * u + v * v
                if d < 1:
                    a[y, x] = 9 if d < 0.55 else (10 if d < 0.8 else 11)
        # jugador: arena aplanada
        for y in range(92, 112):
            for x in range(0, 136):
                u, v = (x - 60) / 74, (y - 108) / 14
                d = u * u + v * v
                if d < 1:
                    a[y, x] = 13 if d < 0.75 else 14
    return a


def baldosas(arr, tiles, lookup, paleta):
    """Deduplica (con volteos) y devuelve las entradas del mapa."""
    h, w = arr.shape
    ents = []
    for ty in range(h // 8):
        fila = []
        for tx in range(w // 8):
            t = arr[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8]
            ent = None
            for flip, var in ((0, t), (1, t[:, ::-1]), (2, t[::-1]), (3, t[::-1, ::-1])):
                k = var.tobytes()
                if k in lookup:
                    ent = lookup[k] | ((flip & 1) << 10) | ((flip >> 1) << 11)
                    break
            if ent is None:
                lookup[t.tobytes()] = len(tiles)
                ent = len(tiles)
                tiles.append(t.copy())
            fila.append(ent | (paleta << 12))
        ents.append(fila)
    return ents


def guardar_tiles(tiles, ruta, pal):
    filas = max(1, (len(tiles) + 15) // 16)
    img = np.zeros((filas * 8, 128), np.uint8)
    for i, t in enumerate(tiles):
        img[(i // 16) * 8:(i // 16) * 8 + 8, (i % 16) * 8:(i % 16) * 8 + 8] = t
    im = Image.fromarray(img, "P")
    im.putpalette([v for c in pal for v in c] + [0] * (48 - 3 * len(pal)))
    im.save(ruta)


def fondo():
    con, sin = escena(True), escena(False)
    tiles, lookup = [np.zeros((8, 8), np.uint8)], {np.zeros((8, 8), np.uint8).tobytes(): 0}
    mapa = [[0] * 32 for _ in range(64)]
    for y, fila in enumerate(baldosas(con, tiles, lookup, 2)):
        mapa[y] = fila
    resto = baldosas(np.vstack([sin, sin[-16:]]), tiles, lookup, 2)     # 16 filas sin plataformas
    for k in range(16):
        mapa[30 + k] = resto[k]
    mapa[62], mapa[63] = resto[12], resto[13]
    assert len(tiles) <= 256, len(tiles)
    guardar_tiles(tiles, os.path.join(ENV, "tiles.png"), P)
    open(os.path.join(ENV, "map.bin"), "wb").write(struct.pack("<2048H", *[e for f in mapa for e in f]))
    # entrada: la franja de las filas 5-13 (la del rival) desliza sobre sí misma
    at, al = [np.zeros((8, 8), np.uint8)], {np.zeros((8, 8), np.uint8).tobytes(): 0}
    amapa = [[0] * 32 for _ in range(32)]
    for k, fila in enumerate(baldosas(con[40:112], at, al, 4)):
        amapa[5 + k] = fila
    guardar_tiles(at, os.path.join(ENV, "anim_tiles.png"), P)
    open(os.path.join(ENV, "anim_map.bin"), "wb").write(struct.pack("<1024H", *[e for f in amapa for e in f]))
    with open(os.path.join(ENV, "palette.pal"), "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n48\n")
        for c in P * 3:
            f.write("%d %d %d\n" % c)
    return con, len(tiles), len(at)


# ---------------------------------------------------------------- cuadro de mensajes
TB0 = [
    (0, 0, 0),          # 0
    (72, 48, 32),       # 1 tinta del texto
    (48, 32, 24),       # 2 contorno
    (120, 72, 40),      # 3 madera oscura
    (168, 112, 64),     # 4 madera
    (208, 152, 88),     # 5 madera clara
    (216, 192, 144),    # 6 sombra del texto
    (248, 208, 80),     # 7 oro
    (184, 136, 48),     # 8 oro oscuro
    (74, 65, 82),       # 9  (originales, por si se usan)
    (131, 139, 139),    # 10
    (106, 65, 90),      # 11
    (172, 106, 98),     # 12
    (213, 74, 57),      # 13
    (156, 74, 98),      # 14
    (248, 232, 184),    # 15 pergamino (fondo del texto)
]


def caja_mensaje():
    """Imagen 240x48 del cuadro: marco de tabla de madera e interior de pergamino."""
    a = np.full((48, 240), 15, np.uint8)
    for y in range(48):
        for x in range(240):
            e = min(x, 239 - x, y, 47 - y)       # distancia al borde
            if e == 0:
                c = 2
            elif e <= 4:
                veta = (x * 3 + y * 7) % 23 == 0 or (min(x, 239 - x) > 4 and (x + 2 * y) % 31 == 0)
                c = 5 if e == 1 else (3 if veta or e == 4 else 4)
            elif e == 5:
                c = 2
            elif e == 6:
                c = 6
            else:
                c = 15
            a[y, x] = c
    for (cx, cy) in ((2, 2), (237, 2), (2, 45), (237, 45)):      # remaches dorados en las esquinas
        for dy in range(-1, 2):
            for dx in range(-1, 2):
                a[cy + dy, cx + dx] = 7 if (dx, dy) != (1, 1) else 8
    return a


def textbox():
    im = Image.open(os.path.join(BI, "textbox.png"))
    arr = np.array(im)
    caja = caja_mensaje()
    # baldosa -> (x, y) dentro de la caja de 240x48
    pos = {3: (0, 0), 4: (8, 0), 5: (16, 0), 6: (224, 0), 7: (232, 0),
           8: (0, 8), 9: (8, 8), 10: (16, 8), 11: (224, 8), 12: (232, 8),
           13: (0, 40), 14: (8, 40), 15: (16, 40), 16: (224, 40), 17: (232, 40)}
    for t, (x, y) in pos.items():
        tx, ty = (t % 16) * 8, (t // 16) * 8
        arr[ty:ty + 8, tx:tx + 8] = caja[y:y + 8, x:x + 8]
    out = Image.fromarray(arr, "P")
    out.putpalette(im.getpalette())
    out.save(os.path.join(BI, "textbox.png"))
    with open(os.path.join(BI, "textbox_0.pal"), "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n")
        for c in TB0:
            f.write("%d %d %d\n" % c)
    # menús de acción y de movimientos (paleta 5)
    t = [tuple(map(int, l.split())) for l in open(os.path.join(BI, "text.pal")).read().splitlines()[3:19]]
    t[11], t[12], t[13], t[14], t[15] = (176, 152, 112), (88, 64, 40), (64, 40, 24), (248, 240, 208), (216, 196, 152)
    with open(os.path.join(BI, "text.pal"), "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n")
        for c in t:
            f.write("%d %d %d\n" % c)
    return caja


def main():
    con, n, na = fondo()
    caja = textbox()
    print("fondo de playa: %d baldosas (+%d de la entrada); cuadro de mensajes listo" % (n, na))
    if "--preview" in sys.argv:
        img = Image.new("RGB", (240, 160))
        bg = Image.fromarray(con, "P"); bg.putpalette([v for c in P for v in c])
        img.paste(bg.convert("RGB").crop((0, 0, 240, 112)), (0, 0))
        cb = Image.fromarray(caja, "P"); cb.putpalette([v for c in TB0 for v in c])
        img.paste(cb.convert("RGB"), (0, 112))
        img.resize((720, 480), 0).save(sys.argv[-1])


if __name__ == "__main__":
    main()
