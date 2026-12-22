#!/usr/bin/env python3
"""Sprite de combate de LUFFY (frente y espalda), hecho a partir del
entrenador Brendan de Esmeralda: sombrero de paja, pelo negro, chaleco
rojo, pantalón corto azul y sandalias.

Genera:
  graphics/pokemon/onepiece/luffy/anim_front.png  (64x128, 2 frames)
  graphics/pokemon/onepiece/luffy/back.png        (64x64)
  graphics/pokemon/onepiece/luffy/icon.png        (32x64, 2 frames)
  graphics/pokemon/onepiece/luffy/normal.pal / shiny.pal

Si editas a mano alguno de esos PNG, añádelo a EDITADOS para que este
script no lo sobrescriba.
"""
import os
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEST = os.path.join(RAIZ, "graphics/pokemon/onepiece/luffy")
EDITADOS = set()  # p.ej. {"anim_front.png"}

PAL = [
    (115, 197, 164),  # 0 transparente
    (255, 222, 205),  # 1 piel clara
    (222, 164, 148),  # 2 piel media
    (205, 131, 115),  # 3 piel oscura
    (123, 90, 82),    # 4 contorno marrón
    (98, 123, 156),   # 5 azul pantalón claro
    (74, 90, 131),    # 6 azul pantalón medio
    (120, 24, 32),    # 7 rojo muy oscuro
    (24, 41, 82),     # 8 azul oscuro
    (230, 184, 74),   # 9 paja media
    (255, 230, 130),  # A paja clara
    (172, 120, 40),   # B paja oscura
    (238, 64, 56),    # C rojo
    (180, 36, 40),    # D rojo oscuro
    (255, 255, 255),  # E blanco
    (16, 16, 16),     # F negro
]
# variocolor: chaleco azul (como en algunos artes promocionales)
SHINY = list(PAL)
SHINY[7], SHINY[0xC], SHINY[0xD] = (24, 50, 110), (70, 140, 230), (40, 90, 180)


def cargar(path, box=None):
    im = Image.open(os.path.join(RAIZ, path))
    if box:
        im = im.crop(box)
    w, h = im.size
    px = im.load()
    return [[px[x, y] for x in range(w)] for y in range(h)]


def remap(g, x0, y0, x1, y1, tabla):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            v = g[y][x]
            if v in tabla:
                g[y][x] = tabla[v]


def pintar(g, x0, y0, dibujo):
    """dibujo: lista de strings, '.' = no tocar, '_' = transparente."""
    for dy, fila in enumerate(dibujo):
        for dx, c in enumerate(fila):
            if c == ".":
                continue
            g[y0 + dy][x0 + dx] = 0 if c == "_" else int(c, 16)


def a_imagen(g, pal):
    h, w = len(g), len(g[0])
    im = Image.new("P", (w, h))
    im.putdata([v for fila in g for v in fila])
    flat = [c for rgb in pal for c in rgb]
    im.putpalette(flat + [0] * (768 - len(flat)))
    return im


# Ala del sombrero (vista de frente), se pinta encima de la cabeza
SOMBRERO_FRENTE = [
    "........BBBBBBBBB.........",
    "......BB9AAAAAAA9BB.......",
    ".....B9AAAAAAAAAAA9B......",
    ".....B9AAAAAAAAAAA9B......",
    ".....BCCCCCCCCCCCCCB......",
    "...BBDDDDDDDDDDDDDDDBB....",
    ".BB99AAAAAAAAAAAAAAA99BB..",
    "B9AAAAAAAAAAAAAAAAAAAAA9B.",
    "_BBB99999999999999999BBB__",
    "____BBBBBBBBBBBBBBBBB_____",
]


def frente():
    g = cargar("graphics/trainers/front_pics/brendan.png")
    # cabeza: pelo negro
    remap(g, 18, 12, 40, 23, {0x8: 0xF, 0xB: 0xF, 0xA: 0xF, 0x6: 0xF, 0x5: 0xF, 0x9: 0xF})
    # quitar la cinta de Brendan por encima de la cara
    for y in range(8, 14):
        for x in range(18, 40):
            g[y][x] = 0
    # torso: chaleco rojo
    remap(g, 14, 24, 39, 37, {0x5: 0xC, 0x6: 0xD, 0x8: 0x7, 0xA: 0xC, 0xB: 0xD})
    # pecho al aire (chaleco abierto)
    remap(g, 28, 25, 31, 33, {0xC: 0x1, 0xD: 0x2, 0x7: 0x3, 0x6: 0x2, 0x8: 0x3})
    # manos sin Poké Ball
    remap(g, 13, 36, 22, 44, {0xC: 0x1, 0xD: 0x2, 0xA: 0x2, 0xB: 0x3, 0x5: 0x2, 0x6: 0x3, 0x8: 0x4})
    remap(g, 38, 26, 52, 37, {0xC: 0x1, 0xD: 0x2, 0xE: 0x1, 0x5: 0x2, 0x9: 0x1, 0x8: 0x4,
                              0x6: 0x3, 0xB: 0x3, 0xA: 0x2})
    # piernas por debajo de la rodilla: piel
    remap(g, 18, 47, 42, 59, {0x5: 0x1, 0x6: 0x2, 0x8: 0x3, 0xB: 0x1, 0xD: 0x3, 0xA: 0x2, 0x9: 0x1})
    # sandalias
    remap(g, 18, 60, 42, 62, {0x5: 0x4, 0x9: 0x3, 0xD: 0x4, 0x8: 0x4})
    pintar(g, 16, 5, SOMBRERO_FRENTE)
    # segundo frame: igual pero 1 px más abajo (respiración)
    g2 = [[0] * 64] + [fila[:] for fila in g[:-1]]
    return g + g2


# Copa del sombrero vista desde detrás
SOMBRERO_ESPALDA = [
    "................BBBBBBBBB..............",
    ".............BBB9AAAAAAA9BBB...........",
    "...........BB9AAAAAAAAAAAAA9BB.........",
    "..........B9AAAAAAAAAAAAAAAAA9B........",
    ".........B9AAAAAAAAAAAAAAAAAAA9B.......",
    ".........B9AAAAAAAAAAAAAAAAAAA9B.......",
    ".........BCCCCCCCCCCCCCCCCCCCCCB.......",
    ".......BBDDDDDDDDDDDDDDDDDDDDDDDBB.....",
    "....BBB99AAAAAAAAAAAAAAAAAAAAAAA99BBB..",
    "..BB9AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA9BB",
    "..B999999999999999999999999999999999B__",
    "...BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB___",
]


def espalda():
    g = cargar("graphics/trainers/back_pics/brendan.png", (0, 0, 64, 64))
    # pelo negro bajo el sombrero
    remap(g, 10, 13, 46, 40, {0xE: 0xF, 0x9: 0xF, 0x5: 0xF, 0x6: 0xF, 0x7: 0xF, 0xB: 0xF,
                              0xA: 0xF, 0x8: 0xF})
    # cuerpo: chaleco rojo (camiseta y mochila)
    remap(g, 0, 38, 63, 63, {0x7: 0xC, 0x8: 0x7, 0x5: 0xD, 0x6: 0xD, 0xA: 0xC, 0xB: 0xD,
                             0x9: 0xC})
    # guante izquierdo -> mano
    remap(g, 0, 37, 12, 56, {0xC: 0x1, 0xD: 0x2, 0x7: 0x3, 0x6: 0x3})
    pintar(g, 6, 12, SOMBRERO_ESPALDA)
    return g


ICON_PAL_2 = os.path.join(RAIZ, "graphics/pokemon/icon_palettes/pal2.pal")


def icono(front):
    """Icono 32x32 (x2 frames) reducido de la cabeza y torso del frontal,
    con los colores de la paleta de iconos compartida n.º 2."""
    lineas = open(ICON_PAL_2).read().split()
    vals = [int(v) for v in lineas[3:3 + 48]]
    ipal = [tuple(vals[i * 3:i * 3 + 3]) for i in range(16)]
    im = a_imagen(front[:64], PAL).crop((12, 4, 52, 64)).convert("RGB")
    pequeno = im.resize((20, 30), Image.BOX)
    mascara = a_imagen(front[:64], PAL).crop((12, 4, 52, 64)).resize((20, 30), Image.NEAREST)
    g = [[0] * 32 for _ in range(64)]
    for y in range(30):
        for x in range(20):
            if mascara.getpixel((x, y)) == 0:
                continue
            r, gg, b = pequeno.getpixel((x, y))
            mejor = min(range(1, 16), key=lambda i: (ipal[i][0] - r) ** 2 + (ipal[i][1] - gg) ** 2 + (ipal[i][2] - b) ** 2)
            g[y + 1][x + 6] = mejor
            g[y + 32 + 2][x + 6] = mejor
    return a_imagen(g, ipal)


def retocar_frente(f):
    """Cicatriz bajo el ojo, bajos blancos del pantalón y, en el 2.º fotograma,
    el brazo estirándose (Goma Goma)."""
    for base in (0, 64):
        g = f[base:base + 64]
        g[20][32] = 4; g[20][33] = 4                       # cicatriz bajo el ojo izquierdo
        for x in range(20, 40):                            # bajos del pantalón remangados
            if g[46][x] in (5, 6, 8):
                g[46][x] = 14
    g = f[64:128]
    puno = [row[41:51] for row in g[26:38]]
    for y in range(26, 38):
        for x in range(41, 51):
            g[y][x] = 0
    for x in range(38, 53):                                # brazo de goma
        for y, c in ((30, 4), (31, 1), (32, 2), (33, 3), (34, 4)):
            if g[y][x] in (0, 4, 15) or x > 40:
                g[y][x] = c
    for y in range(12):
        for x in range(10):
            if puno[y][x]:
                g[26 + y][51 + x] = puno[y][x]
    return f


def retocar_espalda(b):
    """Chaleco sin mangas: la muñequera roja del brazo de la cadera pasa a ser piel."""
    tabla = {13: 2, 12: 1, 7: 3}
    for y in range(53, 61):
        for x in range(44, 60):
            if b[y][x] in tabla:
                b[y][x] = tabla[b[y][x]]
    return b


def main():
    os.makedirs(DEST, exist_ok=True)
    f = retocar_frente(frente())
    b = retocar_espalda(espalda())
    salidas = {
        "anim_front.png": a_imagen(f, PAL),
        "back.png": a_imagen(b, PAL),
        "icon.png": icono(f),
    }
    for nombre, im in salidas.items():
        if nombre in EDITADOS:
            continue
        im.save(os.path.join(DEST, nombre))
    # Sprites de entrenador del jugador (tarjeta de entrenador y lanzamiento
    # en combate): mismo dibujo; la espalda repite el frame en las 4 poses.
    dest_t = os.path.join(RAIZ, "graphics/trainers/onepiece")
    os.makedirs(dest_t, exist_ok=True)
    if "trainer_front.png" not in EDITADOS:
        a_imagen(f[:64], PAL).save(os.path.join(dest_t, "luffy_front.png"))
    if "trainer_back.png" not in EDITADOS:
        a_imagen(b + b + b + b, PAL).save(os.path.join(dest_t, "luffy_back.png"))
    with open(os.path.join(dest_t, "luffy.pal"), "w", newline="\r\n") as fh:
        fh.write("JASC-PAL\n0100\n16\n")
        for r, gg, bb in PAL:
            fh.write(f"{r} {gg} {bb}\n")
    for nombre, pal in (("normal.pal", PAL), ("shiny.pal", SHINY)):
        with open(os.path.join(DEST, nombre), "w", newline="\r\n") as fh:
            fh.write("JASC-PAL\n0100\n16\n")
            for r, gg, bb in pal:
                fh.write(f"{r} {gg} {bb}\n")
    print("Luffy combate ->", DEST)


if __name__ == "__main__":
    main()
