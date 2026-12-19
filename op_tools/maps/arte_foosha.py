"""Piezas dibujadas a mano para Villa Foosha, con colores del estilo de Esmeralda.

- molino(): molino de viento (48x64), como los de las colinas de Foosha.
- cartel_bar(): letrero "PARTYS BAR" de madera (48x16).
"""
import math
from PIL import Image

OUT = (66, 49, 41)
WALL_L, WALL_M, WALL_D = (255, 247, 222), (230, 214, 180), (189, 164, 131)
ROOF_L, ROOF_M, ROOF_D = (230, 123, 74), (189, 82, 57), (123, 49, 33)
WOOD_L, WOOD_M, WOOD_D = (222, 181, 115), (164, 115, 66), (106, 74, 41)
SAIL, SAIL_S = (255, 255, 247), (214, 214, 206)
WIN = (82, 115, 164)
STONE = (148, 139, 131)


def molino():
    W, H = 48, 64
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = img.load()

    def put(x, y, c):
        if 0 <= x < W and 0 <= y < H:
            px[x, y] = c + (255,)

    # --- torre (trapecio) ---
    top, bot = 27, 61
    for y in range(top, bot + 1):
        t = (y - top) / (bot - top)
        half = 8 + t * 4.5
        x0, x1 = int(round(24 - half)), int(round(24 + half)) - 1
        for x in range(x0, x1 + 1):
            if x in (x0, x1):
                c = OUT
            else:
                f = (x - x0) / max(1, x1 - x0)
                c = WALL_L if f < 0.45 else (WALL_M if f < 0.8 else WALL_D)
            put(x, y, c)
    for x in range(10, 38):                    # base de piedra
        for y in (bot - 1, bot):
            if px[x, y][3]:
                put(x, y, STONE if y == bot - 1 else OUT)
    # puerta en arco
    for y in range(51, 60):
        for x in range(21, 27):
            if y == 51 and x in (21, 26):
                continue
            edge = x in (21, 26) or y == 51 or (y == 52 and x in (21, 26))
            put(x, y, OUT if edge else (WOOD_M if x < 24 else WOOD_D))
    put(24, 56, WOOD_L)
    # ventana
    for y in range(37, 42):
        for x in range(22, 26):
            put(x, y, OUT if x in (22, 25) or y in (37, 41) else WIN)
    put(23, 38, (164, 197, 230))
    # --- tejado (capuchón) ---
    for y in range(14, 29):
        r = 11 * math.sqrt(max(0.0, 1 - ((28 - y) / 14.5) ** 2))
        x0, x1 = int(round(24 - r)), int(round(24 + r)) - 1
        for x in range(x0, x1 + 1):
            f = (x - x0) / max(1, x1 - x0)
            edge = x in (x0, x1) or y == 14 or (y > 14 and not px[x, y - 1][3] and y < 20)
            c = OUT if edge else (ROOF_L if f < 0.35 else (ROOF_M if f < 0.75 else ROOF_D))
            if y == 28:
                c = OUT
            put(x, y, c)
    for x in range(14, 34):                   # alero
        put(x, 27, WOOD_D)
    # --- aspas en X ---
    hx, hy = 24.0, 22.0
    for ang in (45, 135, 225, 315):
        d = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
        n = (-d[1], d[0])
        for y in range(H):
            for x in range(W):
                px_, py_ = x + 0.5 - hx, y + 0.5 - hy
                u = px_ * d[0] + py_ * d[1]
                v = px_ * n[0] + py_ * n[1]
                if 2 < u < 23.5 and abs(v) < 0.85:
                    put(x, y, WOOD_D)
                elif 6 < u < 23 and 0.85 <= v < 6.2:
                    if v > 5.3 or u > 22 or u < 7:
                        c = WOOD_M
                    elif (int(u) % 4 == 0) or 3.0 < v < 3.8:
                        c = WOOD_L
                    else:
                        c = SAIL if v < 4 else SAIL_S
                    put(x, y, c)
    # eje
    for (x, y) in ((23, 21), (24, 21), (23, 22), (24, 22)):
        put(x, y, OUT)
    put(24, 21, WOOD_L)
    return img


# Fuente 3x5
FONT = {
    "P": ["111", "101", "111", "100", "100"], "A": ["010", "101", "111", "101", "101"],
    "R": ["110", "101", "110", "101", "101"], "T": ["111", "010", "010", "010", "010"],
    "Y": ["101", "101", "010", "010", "010"], "S": ["011", "100", "010", "001", "110"],
    "B": ["110", "101", "110", "101", "110"], " ": ["000"] * 5,
}


def texto(img, x, y, s, col):
    px = img.load()
    for ch in s:
        g = FONT[ch]
        for j, row in enumerate(g):
            for i, b in enumerate(row):
                if b == "1":
                    px[x + i, y + j] = col + (255,)
        x += 4 if ch != " " else 3


def cartel_bar():
    img = Image.new("RGBA", (48, 16), (0, 0, 0, 0))
    px = img.load()
    for y in range(2, 14):
        for x in range(1, 47):
            edge = y in (2, 13) or x in (1, 46)
            px[x, y] = (OUT if edge else ((150, 92, 52) if y != 3 else (189, 123, 74))) + (255,)
    for x in (1, 46):
        for y in (2, 13):
            px[x, y] = (0, 0, 0, 0)
    texto(img, 6, 5, "PARTYS BAR", (255, 239, 173))
    return img


if __name__ == "__main__":
    import sys
    m = molino()
    c = cartel_bar()
    o = Image.new("RGBA", (110, 64), (115, 197, 164, 255))
    o.alpha_composite(m, (0, 0))
    o.alpha_composite(c, (56, 20))
    o.resize((440, 256), 0).save(sys.argv[1])


def barril():
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = img.load()
    for y in range(2, 15):
        bulge = 1 if 4 <= y <= 12 else 0
        x0, x1 = 3 - bulge, 12 + bulge
        for x in range(x0, x1 + 1):
            if x in (x0, x1) or y in (2, 14):
                c = OUT
            elif y in (5, 11):
                c = (90, 82, 82)                    # aros
            else:
                f = (x - x0) / (x1 - x0)
                c = WOOD_L if f < 0.35 else (WOOD_M if f < 0.75 else WOOD_D)
            px[x, y] = c + (255,)
    for x in range(4, 12):                           # tapa
        px[x, 3] = WOOD_L + (255,)
    return img


def caja():
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = img.load()
    for y in range(2, 15):
        for x in range(1, 15):
            edge = x in (1, 14) or y in (2, 14)
            if edge:
                c = OUT
            elif y == 3:
                c = WOOD_L
            elif x in (2, 13) or y in (4, 13) or x - 2 == y - 4 or x - 2 == 13 - y:
                c = WOOD_D
            else:
                c = WOOD_M
            px[x, y] = c + (255,)
    return img


def valla(pieza):
    """Valla de madera: pieza 'i' (izquierda), 'm' (centro), 'd' (derecha)."""
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = img.load()
    def post(x):
        for y in range(3, 14):
            for dx in range(3):
                c = OUT if dx in (0, 2) or y in (3, 13) else WOOD_L
                px[x + dx, y] = c + (255,)
    x0 = 6 if pieza == "i" else 0
    x1 = 9 if pieza == "d" else 15
    for ry in (5, 10):
        for x in range(x0, x1 + 1):
            for dy, c in ((0, OUT), (1, WOOD_M), (2, OUT)):
                px[x, ry + dy] = c + (255,)
    if pieza == "i":
        post(6)
    elif pieza == "d":
        post(7)
    else:
        post(6)
    return img


# ------------------------------------------------------------ interior del bar
def _img(w=16, h=16):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def mostrador(pieza):
    """Barra del bar vista desde arriba: 'i' izquierda, 'm' centro, 'd' derecha."""
    img = _img()
    px = img.load()
    x0 = 2 if pieza == "i" else 0
    x1 = 13 if pieza == "d" else 15
    for y in range(1, 16):
        for x in range(x0, x1 + 1):
            if y in (1, 15) or (x == x0 and pieza == "i") or (x == x1 and pieza == "d"):
                c = OUT
            elif y == 2:
                c = (240, 200, 136)
            elif y < 7:
                c = WOOD_L
            elif y == 7:
                c = OUT
            elif y == 8:
                c = WOOD_M
            elif x % 5 == 0:
                c = WOOD_D
            else:
                c = (140, 96, 56) if y < 14 else WOOD_D
            px[x, y] = c + (255,)
    return img


def jarra():
    """Jarra de cerveza (se pinta sobre la barra o una mesa)."""
    img = _img()
    px = img.load()
    for y in range(0, 7):
        for x in range(5, 10):
            edge = x in (5, 9) or y == 6
            c = OUT if edge else ((255, 255, 255) if y < 2 else (247, 189, 49))
            px[x, y] = c + (255,)
    px[10, 2] = OUT + (255,); px[11, 3] = OUT + (255,); px[10, 4] = OUT + (255,)
    return img


def cofre():
    """Cofre pequeño con la Fruta Goma Goma (sobre la barra)."""
    img = _img()
    px = img.load()
    for y in range(0, 7):
        for x in range(3, 13):
            edge = x in (3, 12) or y in (0, 6)
            c = OUT if edge else ((205, 82, 74) if y < 3 else (156, 49, 41))
            if y == 3 and not edge:
                c = (247, 206, 82)
            px[x, y] = c + (255,)
    px[7, 4] = (247, 206, 82, 255); px[8, 4] = (247, 206, 82, 255)
    return img


def botellero():
    """Estantería de botellas, 16x32 (dos filas de pared)."""
    img = _img(16, 32)
    px = img.load()
    cols = [((74, 140, 74), (41, 90, 41)), ((156, 82, 49), (99, 49, 33)), ((156, 197, 222), (90, 123, 156)),
            ((205, 172, 82), (140, 106, 41))]
    for y in range(2, 32):
        for x in (0, 15):
            px[x, y] = WOOD_D + (255,)
    for sy in (12, 22, 31):                      # baldas
        for x in range(0, 16):
            px[x, sy] = WOOD_M + (255,)
            px[x, sy - 1] = WOOD_L + (255,) if sy != 31 else WOOD_M + (255,)
    for row, base in enumerate((10, 20, 29)):
        for i, bx in enumerate((2, 6, 10)):
            c, d = cols[(i + row) % len(cols)]
            h = 6 + (i + row) % 2
            for y in range(base - h, base + 1):
                for x in range(bx, bx + 3):
                    neck = y < base - h + 2
                    if neck and x != bx + 1:
                        continue
                    px[x, y] = (d if x == bx + 2 else c) + (255,)
            px[bx, base - h + 3] = (255, 255, 255, 255)
    return img


def se_busca():
    """Cartel de SE BUSCA (WANTED) para la pared."""
    img = _img()
    px = img.load()
    for y in range(1, 15):
        for x in range(2, 14):
            edge = x in (2, 13) or y in (1, 14)
            px[x, y] = ((140, 115, 74) if edge else (247, 231, 189)) + (255,)
    for x in range(4, 12):                        # "WANTED"
        if x % 2 == 0:
            px[x, 3] = OUT + (255,)
    for y in range(5, 10):                        # foto
        for x in range(5, 11):
            px[x, y] = ((140, 123, 99) if y > 6 else (99, 82, 66)) + (255,)
    for x in range(4, 12, 2):                      # recompensa
        px[x, 12] = OUT + (255,)
    return img


def bandera_pirata():
    """Bandera de los Piratas del Pelirrojo, 32x32 (2x2 casillas de pared)."""
    img = _img(32, 32)
    px = img.load()
    for y in range(3, 28):
        for x in range(3, 29):
            wave = 1 if (x // 6) % 2 and y in (3, 27) else 0
            edge = x in (3, 28) or y in (3, 27)
            px[x, y] = ((60, 60, 72) if edge else (24, 24, 32)) + (255,)
    W_ = (247, 247, 239, 255)
    for i in range(-8, 9):                        # espadas cruzadas
        for (x, y) in ((16 + i, 16 + i), (16 + i, 16 - i)):
            px[x, y] = W_
    for y in range(-6, 4):                        # calavera
        for x in range(-6, 7):
            if x * x / 36 + (y + 1) ** 2 / 25 <= 1:
                px[16 + x, 14 + y] = W_
    for y in range(18, 21):
        for x in range(13, 20):
            px[x, y] = W_
    for (x, y) in ((13, 13), (14, 13), (18, 13), (19, 13), (13, 14), (14, 14), (18, 14), (19, 14), (16, 16)):
        px[x, y] = (24, 24, 32, 255)
    for i in range(4):                             # cicatrices sobre el ojo
        px[12 + i, 9 + i * 2] = (205, 49, 41, 255)
        px[12 + i, 10 + i * 2] = (205, 49, 41, 255)
    return img


def taburete():
    img = _img()
    px = img.load()
    for y in range(6, 15):
        for x in range(4, 12):
            if y < 10:
                if (x - 7.5) ** 2 / 16 + (y - 7.5) ** 2 / 4 <= 1:
                    edge = (x - 7.5) ** 2 / 16 + (y - 7.5) ** 2 / 4 > 0.55
                    px[x, y] = (OUT if edge else WOOD_L) + (255,)
            elif x in (5, 10):
                px[x, y] = WOOD_D + (255,)
    return img


# ------------------------------------------------------------------ v2: más vida en el pueblo
def _rect(px, x0, y0, x1, y1, c, W=16, H=16):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if 0 <= x < W and 0 <= y < H:
                px[x, y] = c + (255,)


def pozo():
    """Pozo de piedra con tejadillo de madera (16x32: arriba tejado, abajo brocal)."""
    img = Image.new("RGBA", (16, 32), (0, 0, 0, 0))
    px = img.load()
    P = lambda x0, y0, x1, y1, c: _rect(px, x0, y0, x1, y1, c, 16, 32)
    # postes
    P(2, 8, 3, 22, WOOD_D); P(12, 8, 13, 22, WOOD_D)
    # tejadillo a dos aguas
    for y in range(3, 10):
        a = (y - 3)
        P(8 - a - 1, y, 7 + a + 1, y, ROOF_M if y % 2 else ROOF_L)
        px[8 - a - 1, y] = OUT + (255,)
        px[7 + a + 1, y] = OUT + (255,)
    P(1, 10, 14, 10, OUT)
    # cuerda y cubo
    P(7, 11, 7, 16, OUT)
    P(6, 15, 8, 17, WOOD_M); px[6, 15] = OUT + (255,); px[8, 15] = OUT + (255,)
    # brocal de piedra
    for y in range(19, 30):
        for x in range(1, 15):
            borde = x in (1, 14) or y in (19, 29)
            c = OUT if borde else (STONE if (x + (y // 3)) % 4 else WOOD_D)
            if y in (22, 26) and not borde:
                c = WOOD_D
            px[x, y] = c + (255,)
    P(3, 20, 12, 21, WIN)   # agua dentro
    return img


def bote():
    """Barca de remos varada en la arena (32x16)."""
    img = Image.new("RGBA", (32, 16), (0, 0, 0, 0))
    px = img.load()
    for y in range(3, 14):
        t = abs(y - 8.5) / 5.5
        x0 = int(2 + t * t * 8)
        x1 = int(29 - t * t * 4)
        for x in range(x0, x1 + 1):
            if x in (x0, x1) or y in (3, 13):
                c = OUT
            elif y in (4, 12) or x in (x0 + 1, x1 - 1):
                c = WOOD_D
            else:
                c = WOOD_L if (x // 4) % 2 else WOOD_M
            px[x, y] = c + (255,)
    for x in (12, 20):          # bancos
        for y in range(5, 12):
            px[x, y] = WOOD_D + (255,)
    for x in range(8, 26):      # remo
        px[x, 2] = WOOD_M + (255,)
    px[25, 1] = px[26, 1] = px[26, 2] = px[25, 2] = WOOD_D + (255,)
    return img


def redes():
    """Redes de pesca colgadas entre dos postes (32x16)."""
    img = Image.new("RGBA", (32, 16), (0, 0, 0, 0))
    px = img.load()
    P = lambda x0, y0, x1, y1, c: _rect(px, x0, y0, x1, y1, c, 32, 16)
    P(1, 2, 2, 15, WOOD_D); P(29, 2, 30, 15, WOOD_D)
    P(1, 2, 30, 2, WOOD_M)
    for y in range(3, 13):
        for x in range(3, 29):
            if (x + y) % 3 == 0 or (x - y) % 3 == 0:
                px[x, y] = WALL_M + (255,)
    for (x, y) in ((8, 8), (17, 6), (23, 10)):          # flotadores
        P(x, y, x + 1, y + 1, ROOF_L)
    return img


def tendedero():
    """Ropa tendida entre dos postes (32x16, capa superior)."""
    img = Image.new("RGBA", (32, 16), (0, 0, 0, 0))
    px = img.load()
    P = lambda x0, y0, x1, y1, c: _rect(px, x0, y0, x1, y1, c, 32, 16)
    P(1, 1, 2, 15, WOOD_D); P(29, 1, 30, 15, WOOD_D)
    for x in range(2, 30):
        px[x, 2 + (1 if 8 < x < 24 else 0)] = OUT + (255,)
    ropa = [(4, ROOF_L, 6), (11, WIN, 7), (19, WALL_L, 6), (25, WOOD_L, 4)]
    for x0, c, w in ropa:
        P(x0, 3, x0 + w - 1, 9, c)
        for x in range(x0, x0 + w):
            px[x, 3] = OUT + (255,)
        P(x0, 10, x0 + 1, 11, c); P(x0 + w - 2, 10, x0 + w - 1, 11, c)
    return img


def barril_grifo():
    """Barril tumbado sobre un soporte, con grifo de latón (detrás de la barra)."""
    img = _img()
    px = img.load()
    ORO = (247, 206, 82)
    for y in range(2, 12):                              # cuerpo del barril (de lado)
        for x in range(1, 15):
            bulge = 0 if 3 <= x <= 12 else 1
            if y < 2 + bulge or y > 11 - bulge:
                continue
            edge = y in (2 + bulge, 11 - bulge) or x in (1, 14)
            if edge:
                c = OUT
            elif x in (4, 11):
                c = (90, 82, 82)                         # aros
            else:
                f = (y - 2) / 9
                c = WOOD_L if f < 0.35 else (WOOD_M if f < 0.75 else WOOD_D)
            px[x, y] = c + (255,)
    for y in range(4, 10):                               # tapa redonda delante
        for x in range(6, 10):
            if (x in (6, 9)) and y in (4, 9):
                continue
            px[x, y] = (OUT if x in (6, 9) or y in (4, 9) else WOOD_L) + (255,)
    for (x, y) in ((7, 10), (8, 10), (7, 11), (8, 11), (8, 12)):   # grifo
        px[x, y] = ORO + (255,)
    px[7, 12] = OUT + (255,); px[8, 13] = OUT + (255,)
    for x in (2, 3, 12, 13):                             # patas del soporte
        for y in range(12, 15):
            px[x, y] = (WOOD_D if y < 14 else OUT) + (255,)
    for x in range(2, 14):
        px[x, 12] = WOOD_D + (255,)
    return img
