"""Piezas para Orange Town (Fase 3), estilo Esmeralda.

- naranja(img): pasa los tejados rosas/fucsia de Malvalona a naranja teja (Orange Town).
- bandera_buggy(): bandera de los Piratas de Buggy (calavera con nariz roja), 32x32.
- mastil_bandera(): banderín de Buggy en un mástil (16x32) para la plaza.
- escombros(fondo, semilla): tablones rotos y piedras de una casa arrasada por la Bala Buggy.
- cartel(...): letreros (de arte_shells).
"""
import colorsys
import random
from PIL import Image
import arte_foosha as A
import arte_shells as AS

OUT = A.OUT
cartel = AS.cartel

AS.FONT.update({"K": ["101", "110", "100", "110", "101"], "Z": ["111", "001", "010", "100", "111"],
                "J": ["001", "001", "001", "101", "010"], "Q": ["010", "101", "101", "110", "011"],
                "X": ["101", "101", "010", "101", "101"], "!": ["1", "1", "1", "0", "1"]})


def _img(w=16, h=16):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def naranja(img, hue=0.06):
    """Rosa/fucsia/morado claro -> naranja teja. El resto de colores no se toca."""
    img = img.copy()
    px = img.load()
    for y in range(img.size[1]):
        for x in range(img.size[0]):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            if s > 0.08 and (h > 0.74 or h < 0.02) and v > 0.25:
                # más luz -> un poco más amarillo, para conservar el volumen del tejado
                h2 = hue + 0.03 * v
                s2 = min(1.0, s * 1.15 + 0.1)
                rr, gg, bb = colorsys.hsv_to_rgb(h2, s2, v)
                px[x, y] = (int(rr * 255), int(gg * 255), int(bb * 255), a)
    return img


NEGRO, GRIS = (24, 24, 32), (60, 60, 72)
BLANCO, ROJO, ROJO_L = (247, 247, 239), (214, 41, 41), (255, 115, 99)


def bandera_buggy():
    """Calavera de Buggy: nariz roja redonda y huesos cruzados, sobre tela negra. 32x32."""
    img = _img(32, 32)
    px = img.load()
    for y in range(3, 28):
        for x in range(3, 29):
            edge = x in (3, 28) or y in (3, 27)
            px[x, y] = (GRIS if edge else NEGRO) + (255,)
    W_ = BLANCO + (255,)
    for i in range(-9, 10):                       # huesos cruzados detrás
        for (x, y) in ((16 + i, 18 + i // 2), (16 + i, 18 - i // 2)):
            if 4 <= x <= 27 and 4 <= y <= 26:
                px[x, y] = W_
    for (x, y) in ((6, 13), (6, 23), (26, 13), (26, 23), (5, 14), (5, 22), (27, 14), (27, 22)):
        px[x, y] = W_                              # puntas de los huesos
    for y in range(-7, 5):                        # calavera
        for x in range(-7, 8):
            if x * x / 49 + (y + 1) ** 2 / 30 <= 1:
                px[16 + x, 14 + y] = W_
    for y in range(19, 22):                       # mandíbula
        for x in range(12, 21):
            px[x, y] = W_
    for x in (13, 15, 17, 19):
        px[x, 21] = NEGRO + (255,)
    for (x, y) in ((12, 12), (13, 12), (14, 12), (12, 13), (13, 13), (14, 13),
                   (18, 12), (19, 12), (20, 12), (18, 13), (19, 13), (20, 13)):
        px[x, y] = NEGRO + (255,)                 # ojos
    for y in range(-2, 3):                        # la nariz roja de Buggy
        for x in range(-2, 3):
            if x * x + y * y <= 5:
                px[16 + x, 16 + y] = ROJO + (255,)
    px[15, 15] = ROJO_L + (255,)
    return img


def mastil_bandera():
    """Mástil de madera con un banderín de Buggy, 16x32 (la casilla de arriba tapa al jugador)."""
    img = _img(16, 32)
    px = img.load()
    MAD_L, MAD, MAD_D = (189, 123, 74), (150, 92, 52), (99, 57, 33)
    for y in range(2, 31):
        px[3, y] = MAD_D + (255,)
        px[4, y] = MAD + (255,)
        px[5, y] = MAD_L + (255,)
    px[4, 1] = (230, 197, 82, 255)
    for (x, y) in ((3, 31), (4, 31), (5, 31), (2, 30), (6, 30)):
        px[x, y] = OUT + (255,)
    band = bandera_buggy().resize((12, 12), Image.NEAREST)
    img.alpha_composite(band, (5, 2))
    return img


def escombros(fondo, semilla=0, denso=True):
    """Restos de una casa arrasada: tablones partidos, tejas naranjas y piedras sobre el suelo."""
    rnd = random.Random(semilla)
    img = fondo.copy()
    px = img.load()
    MAD_L, MAD, MAD_D = (198, 140, 90), (156, 99, 57), (99, 57, 33)
    TEJA, TEJA_D = (230, 123, 57), (173, 74, 33)
    PIE_L, PIE, PIE_D = (206, 206, 197), (164, 164, 156), (106, 106, 106)
    for _ in range(3 if denso else 1):            # tablones partidos
        x0, y0 = rnd.randint(0, 9), rnd.randint(2, 13)
        largo = rnd.randint(5, 8)
        dy = rnd.choice((-1, 0, 0, 1))
        for i in range(largo):
            x, y = x0 + i, y0 + (i * dy) // 3
            if 0 <= x < 16 and 0 <= y < 15:
                px[x, y] = MAD_L + (255,)
                px[x, y + 1] = MAD + (255,)
                if y + 2 < 16:
                    px[x, y + 2] = MAD_D + (255,)
    for _ in range(2 if denso else 1):            # trozos de teja
        x0, y0 = rnd.randint(0, 12), rnd.randint(0, 12)
        for j in range(3):
            for i in range(3 - j % 2):
                px[x0 + i, y0 + j] = (TEJA if j < 2 else TEJA_D) + (255,)
    for _ in range(3 if denso else 2):            # piedras
        x0, y0 = rnd.randint(1, 12), rnd.randint(1, 12)
        for (i, j, c) in ((1, 0, PIE_L), (2, 0, PIE_L), (0, 1, PIE_L), (1, 1, PIE), (2, 1, PIE), (3, 1, PIE_D),
                          (0, 2, PIE), (1, 2, PIE), (2, 2, PIE_D), (3, 2, PIE_D), (1, 3, PIE_D), (2, 3, OUT)):
            px[x0 + i, y0 + j] = c + (255,)
    return img


def monton(fondo, w=2, h=2, semilla=0):
    """Montón de escombros de una casa derrumbada (w x h casillas): vigas cruzadas, tejas
    naranjas y piedras, con su sombra. Devuelve la imagen grande (w*16 x h*16)."""
    rnd = random.Random(semilla)
    W_, H_ = w * 16, h * 16
    img = Image.new("RGBA", (W_, H_))
    for j in range(h):
        for i in range(w):
            img.alpha_composite(fondo, (i * 16, j * 16))
    px = img.load()
    MAD_L, MAD, MAD_D = (198, 140, 90), (156, 99, 57), (99, 57, 33)
    TEJA_L, TEJA, TEJA_D = (247, 165, 82), (230, 115, 49), (165, 66, 33)
    PIE_L, PIE, PIE_D = (214, 214, 206), (164, 164, 156), (99, 99, 99)
    SOMBRA = (140, 107, 66)
    cx, cy = W_ // 2, H_ // 2 + 2
    rx, ry = W_ // 2 - 3, H_ // 2 - 4
    # sombra y base del montón (elipse de piedras y polvo)
    for y in range(H_):
        for x in range(W_):
            d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if d <= 1.0:
                n = rnd.random()
                c = PIE if n < 0.45 else (PIE_L if n < 0.7 else (PIE_D if n < 0.85 else TEJA_D))
                if y > cy + ry * 0.55:
                    c = PIE_D if n < 0.6 else SOMBRA
                px[x, y] = c + (255,)
            elif d <= 1.25 and y > cy:
                px[x, y] = SOMBRA + (255,)
    # trozos de tejado naranja inclinados
    for _ in range(w * h):
        x0, y0 = rnd.randint(3, W_ - 10), rnd.randint(2, H_ - 12)
        for j in range(5):
            for i in range(6):
                xx, yy = x0 + i, y0 + j + i // 3
                if 0 <= xx < W_ and 0 <= yy < H_:
                    px[xx, yy] = (TEJA_L if j == 0 else (TEJA if j < 4 else TEJA_D)) + (255,)
    # vigas de madera cruzadas que sobresalen
    for _ in range(w + 1):
        x0, y0 = rnd.randint(1, W_ // 2), rnd.randint(2, H_ - 8)
        largo = rnd.randint(W_ // 2, W_ - 4)
        dy = rnd.choice((-1, 1))
        for i in range(largo):
            xx, yy = x0 + i, y0 + (i * dy) // 4
            if 0 <= xx < W_ and 0 <= yy < H_ - 2:
                px[xx, yy] = MAD_L + (255,)
                px[xx, yy + 1] = MAD + (255,)
                px[xx, yy + 2] = MAD_D + (255,)
        px[min(W_ - 1, x0 + largo - 1), y0 + ((largo - 1) * dy) // 4] = OUT + (255,)
    return img
