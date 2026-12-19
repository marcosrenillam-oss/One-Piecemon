#!/usr/bin/env python3
"""Marcos de texto piratas para One-Piecemon.

Genera:
  graphics/text_window/message_box.png   cuadro de diálogo (pergamino con marco de madera)
  graphics/text_window/signpost.png      carteles (tabla de madera clavada)
  graphics/text_window/1.png ... 20.png  marcos de menú (5 diseños x 4 colores)
  graphics/text_window/text_pal1.pal     paleta de los carteles
  graphics/interface/std_menu.pal        fondo de pergamino de los menús
  graphics/interface/main_menu_text.pal  fondo de pergamino del menú principal
  graphics/interface/main_menu_bg.pal    color de fondo del menú principal
"""
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TW = os.path.join(ROOT, "graphics/text_window")

TRANSP = (112, 200, 160)
PERGAMINO = (248, 232, 184)
TINTA = (80, 56, 40)
TINTA_SOMBRA = (216, 192, 144)

# colores de texto de Esmeralda (rojo, verde, azul y sus sombras): se conservan
TEXTO_COLORES = [(224, 8, 8), (248, 184, 112), (32, 152, 8), (144, 240, 144), (48, 80, 200), (160, 192, 240)]


def guardar_png(ruta, tiles, ancho_tiles, paleta):
    alto = (len(tiles) + ancho_tiles - 1) // ancho_tiles
    im = Image.new("P", (ancho_tiles * 8, alto * 8))
    for i, t in enumerate(tiles):
        ox, oy = (i % ancho_tiles) * 8, (i // ancho_tiles) * 8
        for y in range(8):
            for x in range(8):
                im.putpixel((ox + x, oy + y), t[y][x])
    flat = [v for c in paleta for v in c]
    im.putpalette(flat + [0] * (48 - len(flat)))
    im.save(ruta, bits=4)


def guardar_pal(ruta, paleta):
    with open(ruta, "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n")
        for c in paleta:
            f.write("%d %d %d\n" % c)


def vacia(v=0):
    return [[v] * 8 for _ in range(8)]


def hflip(t):
    return [r[::-1] for r in t]


def vflip(t):
    return t[::-1]


def transpuesta(t):
    return [[t[x][y] for x in range(8)] for y in range(8)]


# ------------------------------------------------------------------ piezas genéricas
# Índices de marco: 10 oro, 11 oro oscuro, 12 claro, 13 medio, 14 oscuro, 15 contorno, 1 interior
def borde_tabla(con_veta=True):
    """Borde superior: tabla de madera de 6 px, contorno y fila de interior."""
    t = vacia()
    perfil = [15, 12, 12, 13, 13, 14, 15, 1]
    for y in range(8):
        for x in range(8):
            c = perfil[y]
            if con_veta and c in (12, 13) and (x * 3 + y * 5) % 7 == 0:
                c += 1
            t[y][x] = c
    return t


def esquina_tabla(remache=True):
    """Esquina superior izquierda: tabla en L, redondeada, con remache de oro."""
    perfil = [15, 12, 12, 13, 13, 14, 15, 1]
    t = vacia()
    for y in range(8):
        for x in range(8):
            d = min(x, y)
            c = perfil[d]
            if c in (12, 13) and (x * 3 + y * 5) % 7 == 0:
                c += 1
            t[y][x] = c
    t[0][0] = t[0][1] = t[1][0] = 0
    t[1][1] = 15
    if remache:
        for (x, y) in ((2, 2), (3, 2), (2, 3), (3, 3)):
            t[y][x] = 10
        t[3][3] = 11
        t[2][4] = t[4][2] = t[4][3] = t[3][4] = 11
        t[4][4] = 14
    return t


def borde_banda():
    """Tabla con una banda de metal dorado (como un barril)."""
    t = borde_tabla()
    for y in range(1, 6):
        t[y][2] = 11
        t[y][3] = 10
        t[y][4] = 10
        t[y][5] = 11
    t[2][3] = 12
    return t


def borde_cuerda():
    """Cuerda trenzada: diagonales alternas de dos tonos."""
    t = vacia()
    for y in range(8):
        for x in range(8):
            if y in (0, 6):
                t[y][x] = 15
            elif y == 7:
                t[y][x] = 1
            else:
                k = (x + y) % 4
                t[y][x] = 10 if k == 0 else (12 if k == 1 else (13 if k == 2 else 14))
    return t


def esquina_cuerda():
    t = vacia()
    for y in range(8):
        for x in range(8):
            d = min(x, y)
            if d in (0, 6):
                c = 15
            elif d == 7:
                c = 1
            else:
                k = (x + y) % 4 if y <= x else (x - y) % 4
                c = 10 if k == 0 else (12 if k == 1 else (13 if k == 2 else 14))
            t[y][x] = c
    t[0][0] = t[0][1] = t[1][0] = 0
    t[1][1] = 15
    # nudo
    for (x, y) in ((2, 2), (3, 2), (2, 3), (3, 3), (4, 3), (3, 4)):
        t[y][x] = 11
    t[2][2] = 10
    return t


def borde_hierro():
    """Plancha de hierro con remaches cada 4 px."""
    perfil = [15, 13, 12, 12, 13, 14, 15, 1]
    t = vacia()
    for y in range(8):
        for x in range(8):
            t[y][x] = perfil[y]
    for x in (1, 5):
        t[3][x] = 10
        t[3][x + 1] = 11
        t[4][x] = 11
    return t


def esquina_hierro():
    perfil = [15, 13, 12, 12, 13, 14, 15, 1]
    t = vacia()
    for y in range(8):
        for x in range(8):
            t[y][x] = perfil[min(x, y)]
    t[0][0] = 0
    for (x, y) in ((2, 2), (3, 2), (2, 3), (3, 3)):
        t[y][x] = 10
    t[3][3] = 11
    return t


def borde_pergamino():
    """Pergamino: borde fino quemado e irregular."""
    t = vacia()
    alto = [1, 1, 2, 1, 2, 2, 1, 2]
    for x in range(8):
        h = alto[x]
        for y in range(8):
            if y < 4 - h:
                t[y][x] = 0
            elif y == 4 - h:
                t[y][x] = 15
            elif y == 5 - h:
                t[y][x] = 14
            elif y <= 5:
                t[y][x] = 13 if (x + y) % 3 else 12
            else:
                t[y][x] = 1
    return t


def esquina_pergamino():
    t = vacia()
    for y in range(8):
        for x in range(8):
            r = ((7 - x) ** 2 + (7 - y) ** 2) ** 0.5
            if r > 6.2:
                t[y][x] = 0
            elif r > 5.4:
                t[y][x] = 15
            elif r > 4.6:
                t[y][x] = 14
            elif r > 2.6:
                t[y][x] = 13 if (x + y) % 3 else 12
            else:
                t[y][x] = 1
    return t


DISENOS = {
    "tabla": (borde_tabla, esquina_tabla),
    "banda": (borde_banda, esquina_tabla),
    "cuerda": (borde_cuerda, esquina_cuerda),
    "hierro": (borde_hierro, esquina_hierro),
    "pergamino": (borde_pergamino, esquina_pergamino),
}

# colores: (oro, oro oscuro, claro, medio, oscuro, contorno)
COLORES = {
    "madera": [(248, 208, 80), (184, 128, 32), (200, 136, 72), (160, 104, 56), (112, 72, 40), (56, 32, 24)],
    "ebano": [(232, 200, 112), (160, 120, 48), (120, 88, 72), (88, 64, 56), (64, 48, 40), (24, 16, 16)],
    "roja": [(248, 216, 96), (192, 136, 40), (224, 80, 64), (176, 40, 40), (120, 24, 32), (48, 16, 16)],
    "marina": [(240, 240, 248), (176, 184, 200), (96, 136, 200), (64, 96, 168), (40, 64, 120), (16, 24, 56)],
}


def paleta_marco(colores, interior=PERGAMINO):
    """Paleta de 16: 0 transparente, 1 interior, 2-3 tinta, 4-9 colores de
    texto de Esmeralda, 10-15 marco."""
    return [TRANSP, interior, TINTA, TINTA_SOMBRA] + TEXTO_COLORES + colores


def marco_std(diseno):
    borde, esquina = DISENOS[diseno]
    tl = esquina()
    top = borde()
    izq = transpuesta(top)
    tiles = [tl, top, hflip(tl),
             izq, vacia(1), hflip(izq),
             vflip(tl), vflip(top), vflip(hflip(tl))]
    return tiles


# ------------------------------------------------------------------ cuadro de diálogo
def cuadro_dialogo():
    tl = esquina_tabla()
    top = borde_tabla()
    banda = borde_banda()
    izq = transpuesta(top)
    der = hflip(izq)
    tiles = [vacia(0)] * 14
    tiles = list(tiles)
    tiles[1] = tl
    tiles[3] = banda
    tiles[4] = top
    tiles[5] = hflip(banda)
    tiles[6] = hflip(tl)
    tiles[7] = izq
    tiles[9] = vacia(1)
    tiles[10] = der
    pal = paleta_marco(COLORES["madera"])
    guardar_png(os.path.join(TW, "message_box.png"), tiles, 7, pal)
    guardar_png(os.path.join(TW, "name_box.png"), [tl, top, hflip(tl), izq, vacia(1), der], 3, pal)
    return pal


# ------------------------------------------------------------------ cartel de madera
def cartel():
    """Cartel: tabla clara (interior) con borde de madera oscura y clavos."""
    MADERA = (232, 200, 144)
    pal = [TRANSP, MADERA, (64, 40, 24), (200, 160, 104)] + TEXTO_COLORES + \
          [(208, 208, 216), (120, 120, 136), (184, 128, 72), (144, 96, 48), (104, 64, 32), (48, 28, 16)]
    perfil = [15, 13, 12, 13, 14, 15, 1, 1]
    top = vacia()
    for y in range(8):
        for x in range(8):
            c = perfil[y]
            if c in (12, 13) and (x * 5 + y * 3) % 6 == 0:
                c += 1
            top[y][x] = c
    lado = transpuesta(top)
    esq = vacia()
    for y in range(8):
        for x in range(8):
            c = perfil[min(x, y)]
            if c in (12, 13) and (x * 5 + y * 3) % 6 == 0:
                c += 1
            esq[y][x] = c
    esq[0][0] = 0
    # clavo
    esq[2][2] = 10
    esq[2][3] = 11
    esq[3][2] = 11
    esq[3][3] = 11
    interior_esq = vacia(1)
    for x in range(8):
        interior_esq[0][x] = top[0][x]
        for y in range(6):
            interior_esq[y][x] = top[y][x]
    lado_int = vacia(1)
    # vetas de la tabla en el interior
    for x in range(8):
        for y in range(8):
            if (x * 7 + y * 3) % 23 == 0:
                lado_int[y][x] = 3
    tiles = [esq, interior_esq, lado, lado_int, top]
    guardar_png(os.path.join(TW, "signpost.png"), tiles, 5, pal)
    guardar_pal(os.path.join(TW, "text_pal1.pal"), pal)


def menus():
    nombres = []
    i = 1
    for color in ("madera", "ebano", "roja", "marina"):
        for diseno in ("banda", "tabla", "cuerda", "hierro", "pergamino"):
            guardar_png(os.path.join(TW, "%d.png" % i), marco_std(diseno), 3, paleta_marco(COLORES[color]))
            nombres.append("%d: %s %s" % (i, diseno, color))
            i += 1
    # pergamino como fondo de todos los menús
    base = [(255, 255, 255), PERGAMINO, TINTA, TINTA_SOMBRA] + TEXTO_COLORES + [(0, 0, 0)] * 6
    guardar_pal(os.path.join(ROOT, "graphics/interface/std_menu.pal"), base)
    guardar_pal(os.path.join(ROOT, "graphics/interface/main_menu_text.pal"), base)
    # color de fondo del menú principal: el marrón quemado del mapa del tesoro
    p = os.path.join(ROOT, "graphics/interface/main_menu_bg.pal")
    lineas = open(p, newline="").read().split("\r\n")
    lineas[3] = "64 40 24"
    open(p, "w", newline="").write("\r\n".join(lineas))
    return nombres


def vista_previa(ruta):
    """Lámina: diálogo, cartel y los 20 marcos."""
    def rgb(png):
        return Image.open(os.path.join(TW, png)).convert("RGB")

    W = 240
    lam = Image.new("RGB", (W * 3, 300), (64, 120, 88))
    # diálogo simulado de 30x6 baldosas
    mb = rgb("message_box.png")

    def tile(im, n, ancho):
        return im.crop(((n % ancho) * 8, (n // ancho) * 8, (n % ancho) * 8 + 8, (n // ancho) * 8 + 8))

    def pon(dst, im, x, y, fl=0):
        if fl & 1:
            im = im.transpose(Image.FLIP_LEFT_RIGHT)
        if fl & 2:
            im = im.transpose(Image.FLIP_TOP_BOTTOM)
        dst.paste(im, (x, y))

    scr = Image.new("RGB", (240, 160), (88, 160, 96))
    L, T, Wd, Hd = 2, 15, 27, 4
    for (n, x, y, w, h, fl) in ((1, L - 2, T - 1, 1, 1, 0), (3, L - 1, T - 1, 1, 1, 0), (4, L, T - 1, Wd - 1, 1, 0),
                                (5, L + Wd - 1, T - 1, 1, 1, 0), (6, L + Wd, T - 1, 1, 1, 0), (7, L - 2, T, 1, 5, 0),
                                (9, L - 1, T, Wd + 1, 5, 0), (10, L + Wd, T, 1, 5, 0),
                                (1, L - 2, T + Hd, 1, 1, 2), (3, L - 1, T + Hd, 1, 1, 2), (4, L, T + Hd, Wd - 1, 1, 2),
                                (5, L + Wd - 1, T + Hd, 1, 1, 2), (6, L + Wd, T + Hd, 1, 1, 2)):
        for yy in range(h):
            for xx in range(w):
                pon(scr, tile(mb, n, 7), (x + xx) * 8, (y + yy) * 8, fl)
    import pixel as P
    P.texto(scr, 16, 120, "MAKINO: ¡LUFFY! Siéntate y come", TINTA, TINTA_SOMBRA)
    P.texto(scr, 16, 136, "algo, que te veo agotado.", TINTA, TINTA_SOMBRA)
    # menú con el marco 1
    f1 = rgb("1.png")
    mx, my, mw, mh = 21, 1, 7, 8
    for yy in range(-1, mh + 1):
        for xx in range(-1, mw + 1):
            cx = 0 if xx == -1 else (2 if xx == mw else 1)
            cy = 0 if yy == -1 else (2 if yy == mh else 1)
            n = cy * 3 + cx
            pon(scr, tile(f1, n, 3) if n != 4 else Image.new("RGB", (8, 8), PERGAMINO), (mx + xx) * 8, (my + yy) * 8)
    for k, op in enumerate(("TRIPULACIÓN", "MOCHILA", "LUFFY", "GUARDAR", "OPCIONES")):
        P.texto(scr, (mx) * 8 + 8, my * 8 + 2 + k * 14, op, TINTA, TINTA_SOMBRA)
    lam.paste(scr.resize((480, 320), Image.NEAREST).crop((0, 0, 480, 300)), (0, 0))
    # los 20 marcos
    for i in range(20):
        f = rgb("%d.png" % (i + 1))
        cel = Image.new("RGB", (40, 32), PERGAMINO)
        for yy in range(4):
            for xx in range(5):
                cx = 0 if xx == 0 else (2 if xx == 4 else 1)
                cy = 0 if yy == 0 else (2 if yy == 3 else 1)
                n = cy * 3 + cx
                if n != 4:
                    cel.paste(tile(f, n, 3), (xx * 8, yy * 8))
        lam.paste(cel, (488 + (i % 5) * 46, 8 + (i // 5) * 40))
    lam.save(ruta)


if __name__ == "__main__":
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    cuadro_dialogo()
    cartel()
    for n in menus():
        pass
    if len(sys.argv) > 1:
        vista_previa(sys.argv[1])
    print("ok")
