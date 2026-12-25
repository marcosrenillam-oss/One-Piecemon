#!/usr/bin/env python3
"""Cinemática de viaje entre islas: el barco navega, la isla de destino se acerca y, abajo, una
carta náutica marca la ruta. Se salta con A o B.

Aquí se dibujan las capas, se guardan al final de files/a/0/0/7 y se añade al juego la pantalla que
las mueve y el comando de guion "OpViaje origen, destino".

    python3 viaje.py CARPETA_DE_POKEHEARTGOLD     # la instala
    python3 viaje.py vista SALIDA.png             # solo la vista previa
"""
import os
import random
import re
import struct
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fondos
import nsbmd
from islas import ISLAS

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
HORIZONTE = 118
FUENTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CLAVES = [i["clave"] for i in ISLAS]
ROTULO = {
    "foosha": "Rumbo a Villa Foosha", "alvida": "Rumbo al barco de Alvida", "shells": "Rumbo a Shells Town",
    "orange": "Rumbo a Orange Town", "syrup": "Rumbo a Villa Syrup", "cucharon": "Rumbo al Cucharón Dorado",
    "conomi": "Rumbo a la isla Conomi", "loguetown": "Rumbo a Loguetown", "reverse": "Rumbo al Monte Remolino",
    "cabos": "Rumbo al Cabo del Farero", "whiskey": "Rumbo a Whiskey Peak", "little": "Rumbo a Little Garden",
    "drum": "Rumbo a la Isla de Drum", "alabasta": "Rumbo a Alabasta",
}
# sitio que ocupa cada isla en la carta
CARTA = {
    "foosha": (34, 160), "alvida": (70, 138), "shells": (64, 100), "orange": (108, 84), "syrup": (92, 50),
    "cucharon": (140, 62), "conomi": (146, 118), "loguetown": (190, 138), "reverse": (214, 98), "cabos": (206, 52),
    "whiskey": (236, 78), "little": (234, 122), "drum": (204, 154),
    "alabasta": (164, 168),
}


# ---------------------------------------------------------------- arriba
def cielo():
    im = Image.new("RGB", (256, 192))
    d = ImageDraw.Draw(im)
    fondos.degradado(d, 0, HORIZONTE, (96, 160, 240), (208, 236, 255), 8)
    fondos.nube(d, 36, 22, 11)
    fondos.nube(d, 150, 40, 8)
    fondos.nube(d, 214, 16, 9)
    fondos.degradado(d, HORIZONTE, 192, (72, 144, 224), (32, 92, 176), 8)
    r = random.Random(8)
    for _ in range(170):
        x, y = r.randrange(256), r.randrange(HORIZONTE + 2, 190)
        d.line((x, y, x + 2 + (y - HORIZONTE) // 10, y), fill=(128, 188, 248))
    return im.convert("RGBA")


def olas():
    """Primer término: crestas que dan la vuelta cada 256 puntos."""
    im = Image.new("RGBA", (256, 256))
    d = ImageDraw.Draw(im)
    r = random.Random(5)
    for fila, y in enumerate((172, 184)):
        for k in range(5):
            x = (k * 256 // 5 + fila * 27 + r.randrange(14)) % 256
            for dx in (0, -256):                       # la que se sale por un lado entra por el otro
                d.arc((x + dx, y, x + dx + 24, y + 12), 190, 350, fill=(232, 248, 255, 255), width=2)
                d.arc((x + dx + 18, y + 3, x + dx + 36, y + 11), 190, 340, fill=(168, 212, 255, 255), width=1)
    return im


def barco():
    """Dos fotogramas del Going Merry de perfil, uno al lado del otro (al Monte Remolino ya se llega
    con él)."""
    hoja = _sin_fondo(Image.open(os.path.join(RAIZ, "graphics", "field_effects", "pics", "onepiece", "merry.png")))
    im = Image.new("RGBA", (512, 256))
    for k, f in enumerate((9, 11)):
        cuadro = hoja.crop((0, f * 64, 64, f * 64 + 64))
        im.alpha_composite(cuadro.resize((128, 128), Image.NEAREST), (k * 256 + 4, 62))
    return im


def _sin_fondo(im):
    """Las hojas de muñecos usan el color de la esquina como transparente."""
    a = np.array(im.convert("RGBA"))
    a[(a[..., :3] == a[0, 0, :3]).all(-1), 3] = 0
    return Image.fromarray(a)


def _playa(d, cx, ancho, color=(236, 214, 150), borde=(184, 152, 96)):
    d.ellipse((cx - ancho, 112, cx + ancho, 132), fill=color, outline=borde)
    d.line((cx - ancho - 6, 133, cx + ancho + 6, 133), fill=(200, 230, 255))


def _loma(d, cx, ancho, alto, color=(96, 168, 88), sombra=(64, 128, 72)):
    d.pieslice((cx - ancho, 120 - alto, cx + ancho, 120 + alto), 180, 360, fill=color, outline=sombra)


def _arbol(d, x, y, fruta=None):
    d.rectangle((x - 1, y - 6, x + 1, y), fill=(112, 76, 48))
    d.ellipse((x - 7, y - 18, x + 7, y - 4), fill=(56, 132, 68), outline=(32, 92, 52))
    if fruta:
        for dx, dy in ((-3, -12), (3, -9), (1, -15)):
            d.rectangle((x + dx, y + dy, x + dx + 1, y + dy + 1), fill=fruta)


def isla_foosha(d, c):
    _playa(d, c, 92)
    _loma(d, c - 34, 46, 34)
    _loma(d, c + 40, 40, 26)
    fondos.molino(d, c - 50, 90, 26, 0.5)
    fondos.molino(d, c - 22, 92, 20, 0.9)
    fondos.molino(d, c + 40, 100, 24, 0.2)
    for x in (c - 12, c + 8, c + 56):
        fondos.casa(d, x, 120, 14, 10, (240, 226, 196), (200, 84, 56), (160, 64, 40))


def isla_alvida(d, c):
    d.polygon((c - 62, 106, c + 62, 106, c + 46, 128, c - 48, 128), fill=(92, 104, 84), outline=(48, 56, 44))
    d.line((c - 59, 113, c + 57, 113), fill=(208, 176, 96), width=2)
    for x in (c - 24, c + 18):
        d.rectangle((x, 52, x + 3, 106), fill=(116, 80, 52))
        d.polygon((x - 22, 60, x + 24, 60, x + 20, 92, x - 18, 92), fill=(150, 128, 184), outline=(92, 76, 124))
        d.line((x - 20, 76, x + 22, 76), fill=(212, 196, 236), width=3)
        d.polygon((x + 3, 48, x + 18, 53, x + 3, 57), fill=(232, 168, 64))
    for x in range(c - 40, c + 44, 14):
        d.ellipse((x, 117, x + 5, 122), fill=(40, 40, 36))
    d.line((c - 68, 130, c + 68, 130), fill=(200, 230, 255))


def isla_shells(d, c):
    _playa(d, c, 92, (206, 196, 178), (140, 130, 116))
    d.rectangle((c - 62, 84, c + 62, 122), fill=(196, 198, 204), outline=(96, 100, 112))
    for x in range(c - 62, c + 60, 12):
        d.rectangle((x, 78, x + 7, 84), fill=(196, 198, 204), outline=(96, 100, 112))
    for x in (c - 56, c + 36):
        d.rectangle((x, 62, x + 20, 122), fill=(212, 214, 220), outline=(96, 100, 112))
        d.polygon((x - 3, 62, x + 10, 48, x + 23, 62), fill=(64, 96, 160), outline=(40, 56, 96))
    d.rectangle((c - 10, 100, c + 10, 122), fill=(112, 80, 56), outline=(64, 44, 32))
    d.ellipse((c - 10, 72, c + 10, 92), fill=(246, 246, 250), outline=(48, 72, 128))
    fondos.ancla(d, c, 83, (48, 72, 128))


def isla_orange(d, c):
    _playa(d, c, 92)
    for i, x in enumerate(range(c - 80, c + 70, 22)):
        if abs(x + 9 - c) < 26:
            continue
        fondos.casa(d, x, 120, 18, 12 + 6 * (i % 2), (244, 232, 208), (228, 124, 52), (168, 76, 40))
    d.polygon((c - 26, 122, c - 22, 92, c, 66, c + 22, 92, c + 26, 122), fill=(240, 236, 232), outline=(120, 88, 88))
    for x in (-20, -8, 4, 16):
        d.polygon((c, 66, c + x, 92, c + x + 6, 92), fill=(56, 148, 140))
        d.rectangle((c + x, 92, c + x + 6, 122), fill=(56, 148, 140))
    d.line((c, 66, c, 56), fill=(96, 72, 64))
    d.polygon((c, 56, c + 12, 60, c, 63), fill=(248, 208, 72))


def isla_syrup(d, c):
    _playa(d, c, 90)
    _loma(d, c, 74, 46, (112, 180, 96))
    d.rectangle((c - 24, 56, c + 24, 78), fill=(240, 236, 224), outline=(120, 112, 104))
    d.polygon((c - 28, 56, c - 16, 44, c + 16, 44, c + 28, 56), fill=(72, 104, 140), outline=(48, 64, 96))
    for x in range(c - 18, c + 16, 10):
        d.rectangle((x, 62, x + 4, 70), fill=(104, 152, 196))
    for x, y in ((c - 56, 112), (c - 40, 100), (c + 38, 98), (c + 56, 112), (c - 20, 116), (c + 18, 116)):
        _arbol(d, x, y)
    d.line((c, 78, c - 6, 100, c + 2, 122), fill=(226, 208, 152), width=3)


def isla_cucharon(d, c):
    d.polygon((c - 70, 110, c + 70, 110, c + 54, 128, c - 56, 128), fill=(160, 104, 60), outline=(80, 50, 32))
    d.rectangle((c - 44, 82, c + 44, 110), fill=(242, 226, 186), outline=(120, 88, 56))
    d.polygon((c - 52, 82, c, 58, c + 52, 82), fill=(188, 64, 56), outline=(104, 36, 32))
    for x in range(c - 36, c + 32, 16):
        d.rectangle((x, 90, x + 8, 100), fill=(248, 200, 96), outline=(120, 80, 48))
    d.ellipse((c - 12, 24, c + 12, 46), fill=(248, 204, 72), outline=(152, 112, 32))
    d.line((c, 46, c, 60), fill=(248, 204, 72), width=4)
    d.line((c - 80, 130, c + 80, 130), fill=(200, 230, 255))


def isla_conomi(d, c):
    _playa(d, c, 92)
    _loma(d, c - 30, 52, 30)
    _loma(d, c + 44, 36, 20)
    for x, y in ((c - 68, 110), (c - 54, 100), (c - 40, 108), (c - 22, 98), (c - 8, 112), (c + 8, 116)):
        _arbol(d, x, y, (248, 152, 40))
    d.rectangle((c + 30, 84, c + 70, 120), fill=(176, 196, 200), outline=(72, 96, 112))   # la fortaleza
    d.polygon((c + 24, 84, c + 50, 62, c + 76, 84), fill=(72, 128, 140), outline=(40, 80, 96))
    for x in (c + 36, c + 48, c + 60):
        d.rectangle((x, 92, x + 5, 104), fill=(56, 88, 112))


def isla_loguetown(d, c):
    _playa(d, c, 100, (190, 186, 190), (128, 124, 134))
    r = random.Random(3)
    x = c - 86
    while x < c + 80:
        an = r.randrange(14, 22)
        fondos.casa(d, x, 120, an, r.randrange(14, 26), r.choice(((206, 186, 168), (214, 200, 172))),
                    r.choice(((120, 80, 88), (88, 96, 128), (140, 96, 72))), (72, 56, 64))
        x += an + 4
    d.rectangle((c - 9, 58, c + 9, 120), fill=(214, 204, 188), outline=(96, 84, 76))
    d.polygon((c - 13, 58, c, 40, c + 13, 58), fill=(152, 72, 64), outline=(96, 44, 40))
    d.pieslice((c - 6, 62, c + 6, 78), 180, 360, fill=(72, 60, 64))
    d.polygon((c - 3, 66, c + 3, 66, c + 5, 74, c - 5, 74), fill=(236, 188, 72))


def isla_reverse(d, c):
    d.polygon((c - 92, 126, c - 30, 36, c - 14, 58, c + 2, 22, c + 36, 74, c + 52, 62, c + 94, 126),
              fill=(128, 116, 124), outline=(72, 60, 76))
    d.polygon((c - 30, 36, c - 40, 56, c - 30, 52, c - 22, 62, c - 14, 58), fill=(240, 244, 250))
    d.polygon((c + 2, 22, c - 8, 46, c + 2, 42, c + 10, 52, c + 16, 46), fill=(240, 244, 250))
    d.polygon((c - 6, 56, c + 4, 56, c + 16, 126, c - 18, 126), fill=(112, 184, 240), outline=(216, 240, 255))
    d.line((c - 100, 128, c + 100, 128), fill=(216, 240, 255), width=2)


def isla_cabos(d, c):
    d.polygon((c - 80, 128, c - 60, 98, c + 10, 92, c + 60, 108, c + 84, 128), fill=(150, 130, 110), outline=(88, 72, 64))
    d.polygon((c - 60, 98, c + 10, 92, c + 60, 108, c - 10, 106), fill=(112, 168, 96))
    d.polygon((c - 36, 100, c - 30, 40, c - 16, 40, c - 10, 100), fill=(244, 240, 232), outline=(112, 96, 88))
    for y in (52, 70, 88):
        d.line((c - 33, y, c - 13, y), fill=(200, 72, 64), width=4)
    d.rectangle((c - 32, 30, c - 14, 40), fill=(248, 224, 128), outline=(96, 80, 64))
    d.polygon((c - 34, 30, c - 23, 20, c - 12, 30), fill=(120, 72, 72))
    fondos.casa(d, c + 8, 100, 24, 14, (232, 214, 184), (96, 104, 136), (64, 72, 104))


def isla(clave):
    im = Image.new("RGBA", (512, 256))
    globals()["isla_" + clave](ImageDraw.Draw(im), 400)
    return im


def isla_little(d, c):
    _playa(d, c, 96)
    for x, alto in ((c - 26, 74), (c + 30, 60)):                        # los dos volcanes, humeando
        cima = 104 - alto
        d.polygon((x - 44, 108, x - 9, cima, x + 9, cima, x + 44, 108), fill=(116, 82, 64), outline=(64, 44, 36))
        d.polygon((x - 9, cima, x + 9, cima, x + 2, cima + 30, x - 3, cima + 18), fill=(240, 128, 40))
        for dx, dy, r in ((0, -10, 8), (8, -20, 10), (2, -30, 7)):
            d.ellipse((x + dx - r, cima + dy - r, x + dx + r, cima + dy + r), fill=(214, 212, 218), outline=(150, 146, 158))
    for x in range(c - 86, c + 92, 14):
        _arbol(d, x, 116 + (x // 14) % 2 * 4)
    d.line((c - 62, 92, c - 54, 66), fill=(104, 160, 80), width=5)       # un cuello largo entre la selva
    d.ellipse((c - 58, 60, c - 44, 70), fill=(104, 160, 80))
    d.point((c - 49, 63), fill=(32, 40, 32))


def isla_whiskey(d, c):
    _playa(d, c, 92, (214, 178, 122), (150, 112, 76))
    for x, ancho, alto in ((c - 46, 26, 62), (c + 6, 34, 80), (c + 52, 24, 54)):
        verde, sombra = (72, 140, 92), (44, 96, 68)
        d.rounded_rectangle((x - ancho // 2, 108 - alto, x + ancho // 2, 112), ancho // 2, fill=verde, outline=sombra)
        for lado, y in ((-1, 108 - alto // 2), (1, 108 - alto * 2 // 3)):
            bx = x + lado * (ancho // 2 + 7)
            d.rectangle((min(x, bx), y, max(x, bx), y + 7), fill=verde)
            d.rounded_rectangle((bx - 5, y - 16, bx + 5, y + 7), 5, fill=verde, outline=sombra)
    for x in (c - 62, c - 30, c - 2, c + 30, c + 60):
        fondos.casa(d, x - 8, 122, 16, 11, (232, 208, 168), (176, 84, 56), (132, 60, 44))


def isla_drum(d, c):
    _playa(d, c, 96, (240, 246, 255), (184, 198, 228))
    for x, ancho, alto in ((c - 48, 20, 56), (c + 4, 30, 84), (c + 52, 18, 48)):     # las montañas tambor
        d.rounded_rectangle((x - ancho, 108 - alto, x + ancho, 112), 12, fill=(144, 160, 198), outline=(96, 110, 156))
        d.rectangle((x - ancho + 5, 108 - alto + 12, x - ancho + 11, 108), fill=(122, 136, 178))
        d.chord((x - ancho, 108 - alto - 8, x + ancho, 108 - alto + 16), 180, 360, fill=(248, 251, 255))
    d.rectangle((c - 8, 14, c + 16, 26), fill=(232, 236, 244), outline=(110, 118, 146))   # el castillo arriba
    for x in (c - 10, c + 12):
        d.rectangle((x, 8, x + 7, 26), fill=(232, 236, 244), outline=(110, 118, 146))
        d.polygon((x - 1, 8, x + 3, 0, x + 8, 8), fill=(66, 100, 170))
    for x in range(c - 80, c + 86, 16):                                          # pinos nevados
        y = 112 + (x // 16) % 2 * 4
        d.polygon((x - 7, y, x, y - 18, x + 7, y), fill=(44, 92, 92))
        d.polygon((x - 3, y - 10, x, y - 18, x + 3, y - 10), fill=(244, 250, 255))


def isla_alabasta(d, c):
    _playa(d, c, 108, (240, 212, 144), (184, 144, 84))
    for x, ancho, alto in ((c - 66, 34, 26), (c + 62, 40, 30)):                       # dunas
        d.pieslice((x - ancho, 116 - alto, x + ancho, 116 + alto), 180, 360, fill=(228, 190, 120), outline=(184, 144, 84))
    d.polygon((c + 34, 114, c + 58, 68, c + 82, 114), fill=(212, 172, 96), outline=(140, 108, 60))   # la pirámide
    d.polygon((c + 58, 68, c + 82, 114, c + 66, 114), fill=(184, 144, 80))
    d.rectangle((c - 36, 88, c + 24, 114), fill=(238, 222, 184), outline=(160, 128, 88))             # la capital
    for x, r in ((c - 22, 11), (c + 8, 9)):
        d.rectangle((x - r + 2, 76, x + r - 2, 90), fill=(238, 222, 184), outline=(160, 128, 88))
        d.chord((x - r, 76 - r, x + r, 76 + r), 180, 360, fill=(232, 184, 64), outline=(150, 110, 40))
        d.line((x, 76 - r - 6, x, 76 - r), fill=(150, 110, 40))
    for x in range(c - 30, c + 24, 12):
        d.rounded_rectangle((x, 96, x + 5, 106), 2, fill=(72, 92, 140))
    for x in (c - 86, c - 52):                                                       # palmeras
        d.line((x, 116, x + 3, 92), fill=(140, 96, 56), width=3)
        for dx, dy in ((-12, 2), (-7, -8), (5, -9), (12, 0)):
            d.line((x + 3, 92, x + 3 + dx, 92 + dy), fill=(64, 140, 72), width=3)


# ---------------------------------------------------------------- abajo
def carta(destino):
    im = Image.new("RGB", (256, 192), (236, 214, 160))
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    r = random.Random(12)
    for _ in range(420):
        x, y = r.randrange(256), r.randrange(192)
        d.point((x, y), (222, 196, 140))
    for y in range(34, 184, 16):
        for x in range((y // 16 % 2) * 14 + 8, 248, 40):
            d.arc((x, y, x + 8, y + 6), 200, 340, fill=(190, 164, 116))
            d.arc((x + 8, y, x + 16, y + 6), 200, 340, fill=(190, 164, 116))
    d.rectangle((2, 2, 253, 189), outline=(120, 84, 48), width=3)
    d.rectangle((7, 7, 248, 184), outline=(176, 136, 88))
    for a, b in zip(CLAVES, CLAVES[1:]):                                 # la ruta, a trazos
        (x0, y0), (x1, y1) = CARTA[a], CARTA[b]
        pasos = max(abs(x1 - x0), abs(y1 - y0))
        for i in range(0, pasos, 7):
            d.line((x0 + (x1 - x0) * i // pasos, y0 + (y1 - y0) * i // pasos,
                    x0 + (x1 - x0) * min(i + 3, pasos) // pasos, y0 + (y1 - y0) * min(i + 3, pasos) // pasos),
                   fill=(200, 40, 40))
    for clave, (x, y) in CARTA.items():
        d.ellipse((x - 5, y - 4, x + 5, y + 4), fill=(112, 160, 88), outline=(84, 64, 40))
        if clave == destino:
            d.line((x - 7, y - 7, x + 7, y + 7), fill=(200, 40, 40), width=3)
            d.line((x - 7, y + 7, x + 7, y - 7), fill=(200, 40, 40), width=3)
    # rosa de los vientos
    cx, cy = 34, 62
    d.polygon((cx, cy - 16, cx + 4, cy, cx, cy + 16, cx - 4, cy), fill=(150, 104, 60))
    d.polygon((cx - 16, cy, cx, cy - 4, cx + 16, cy, cx, cy + 4), fill=(184, 136, 80))
    d.text((cx - 3, cy - 28), "N", font=ImageFont.truetype(FUENTE, 9), fill=(120, 84, 48))
    # cartela con el destino
    f = ImageFont.truetype(FUENTE, 12)
    texto = ROTULO[destino]
    ancho = int(d.textlength(texto, font=f))
    d.rectangle((128 - ancho // 2 - 10, 11, 128 + ancho // 2 + 10, 31), fill=(120, 76, 44), outline=(84, 64, 40), width=2)
    d.text((128 - ancho // 2, 14), texto, font=f, fill=(250, 232, 176))
    return im.convert("RGBA")


def marcador():
    im = Image.new("RGBA", (256, 256))
    d = ImageDraw.Draw(im)
    d.polygon((1, 9, 15, 9, 12, 14, 4, 14), fill=(150, 92, 52, 255), outline=(60, 36, 20, 255))
    d.line((8, 0, 8, 9), fill=(60, 36, 20, 255))
    d.polygon((9, 1, 15, 7, 9, 7), fill=(250, 248, 238, 255), outline=(60, 36, 20, 255))
    d.polygon((7, 2, 3, 7, 7, 7), fill=(250, 248, 238, 255), outline=(60, 36, 20, 255))
    return im


# ---------------------------------------------------------------- formato de la consola
def capa(im, paleta, ancho=256):
    """RGBA -> (casillas de 4 bits, mapa, 16 colores): como mucho 15 colores y 1024 casillas."""
    lienzo = Image.new("RGBA", (ancho, 256))
    lienzo.paste(im, (0, 0))
    if im.height < 256:                          # lo que queda bajo la pantalla repite la última fila
        lienzo.paste(im.crop((0, im.height - 8, im.width, im.height)).resize((im.width, 256 - im.height), Image.NEAREST), (0, im.height))
    a = np.array(lienzo)
    opaco = a[..., 3] >= 128
    exactos, cuales = np.unique(a[opaco][:, :3], axis=0, return_inverse=True)
    idx = np.zeros(a.shape[:2], np.uint8)
    if len(exactos) <= 15:                       # caben tal cual
        colores = [int(v) for v in exactos.reshape(-1)]
        idx[opaco] = cuales.reshape(-1) + 1
    else:
        px = Image.fromarray(a[opaco][:, :3].reshape(1, -1, 3))
        q = px.quantize(15, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        colores = q.getpalette()[:45]
        idx[opaco] = np.array(q)[0] + 1
    casillas, vistas, mapa = [bytes(32)], {bytes(32): 0}, []
    for parte in range(ancho // 256):            # un mapa de 512 va en dos bloques de 32x32
        for y in range(0, 256, 8):
            for x in range(parte * 256, parte * 256 + 256, 8):
                t = idx[y:y + 8, x:x + 8].reshape(32, 2)
                b = (t[:, 0] | t[:, 1] << 4).astype(np.uint8).tobytes()
                if b not in vistas:
                    vistas[b] = len(casillas)
                    casillas.append(b)
                mapa.append(vistas[b] | paleta << 12)
    assert len(casillas) <= 1024, "demasiadas casillas: %d" % len(casillas)
    pal = [0] + [(colores[i] >> 3) | (colores[i + 1] >> 3) << 5 | (colores[i + 2] >> 3) << 10
                 for i in range(0, len(colores), 3)]
    pal += [0] * (16 - len(pal))
    tiles = b"".join(casillas)
    mapa = struct.pack("<%dH" % len(mapa), *mapa)
    return struct.pack("<II16H", len(tiles), len(mapa), *pal) + tiles + mapa


def capas():
    """Los miembros nuevos, en el orden que espera el juego: cielo, balsa, olas, marcador, las
    islas y las cartas."""
    m = [capa(cielo(), 0), capa(barco(), 2, 512), capa(olas(), 3), capa(marcador(), 1)]
    assert struct.unpack_from("<I", m[0])[0] <= 0x4000, "el cielo no cabe en su banco"
    m += [capa(isla(clave), 1, 512) for clave in CLAVES]
    m += [capa(carta(clave), 0) for clave in CLAVES]
    return m


# ---------------------------------------------------------------- el juego
CODIGO = r"""
// ---- One-Piecemon: cinemática de viaje (op_tools/heartgold/viaje.py) ----
#define OP_VIAJE_PRIMERO %(primero)d
#define OP_VIAJE_ISLAS %(islas)d
#define OP_VIAJE_LLEGA 128  // va a 30 cuadros por segundo: unos cuatro segundos de travesía
#define OP_VIAJE_DURA 150
#define OP_VIAJE_HEAP HEAP_ID_BAG

typedef struct OpViajeArgs {
    u16 origen;
    u16 destino;
} OpViajeArgs;

typedef struct OpViajeWork {
    BgConfig *bg;
    int t;
} OpViajeWork;

static const u8 sOpViajeCarta[OP_VIAJE_ISLAS][2] = { %(carta)s };

static const GraphicsBanks sOpViajeBanks = {
    .bg = GX_VRAM_BG_128_A,
    .bgextpltt = GX_VRAM_BGEXTPLTT_NONE,
    .subbg = GX_VRAM_SUB_BG_128_C,
    .subbgextpltt = GX_VRAM_SUB_BGEXTPLTT_NONE,
    .obj = GX_VRAM_OBJ_NONE,
    .objextpltt = GX_VRAM_OBJEXTPLTT_NONE,
    .subobj = GX_VRAM_SUB_OBJ_NONE,
    .subobjextpltt = GX_VRAM_SUB_OBJEXTPLTT_NONE,
    .tex = GX_VRAM_TEX_NONE,
    .texpltt = GX_VRAM_TEXPLTT_NONE,
};

static const struct GraphicsModes sOpViajeModes = {
    .dispMode = GX_DISPMODE_GRAPHICS,
    .bgMode = GX_BGMODE_0,
    .subMode = GX_BGMODE_0,
    ._2d3dMode = GX_BG0_AS_2D,
};

#define OP_CAPA(ancho, tam, pantalla, casillas, prio)                                                        \
    {                                                                                                        \
        .x = 0, .y = 0, .bufferSize = ancho, .baseTile = 0, .size = tam, .colorMode = GX_BG_COLORMODE_16,    \
        .screenBase = pantalla, .charBase = casillas, .bgExtPltt = GX_BG_EXTPLTT_01, .priority = prio,       \
        .areaOver = GX_BG_AREAOVER_XLU, .dummy = 0, .mosaic = FALSE,                                         \
    }

// delante las olas, luego la balsa, la isla y al fondo el cielo
static const BgTemplate sOpViajeCapas[4] = {
    OP_CAPA(0x800, GF_BG_SCR_SIZE_256x256, GX_BG_SCRBASE_0x0000, GX_BG_CHARBASE_0x04000, 0),
    OP_CAPA(0x1000, GF_BG_SCR_SIZE_512x256, GX_BG_SCRBASE_0x0800, GX_BG_CHARBASE_0x0c000, 1),
    OP_CAPA(0x1000, GF_BG_SCR_SIZE_512x256, GX_BG_SCRBASE_0x1800, GX_BG_CHARBASE_0x14000, 2),
    OP_CAPA(0x800, GF_BG_SCR_SIZE_256x256, GX_BG_SCRBASE_0x2800, GX_BG_CHARBASE_0x1c000, 3),
};

static const BgTemplate sOpViajeAbajo[2] = {
    OP_CAPA(0x800, GF_BG_SCR_SIZE_256x256, GX_BG_SCRBASE_0x0000, GX_BG_CHARBASE_0x04000, 0),
    OP_CAPA(0x800, GF_BG_SCR_SIZE_256x256, GX_BG_SCRBASE_0x0800, GX_BG_CHARBASE_0x0c000, 1),
};

static void OpViaje_VBlank(void *p) {
    DoScheduledBgGpuUpdates(((OpViajeWork *)p)->bg);
    OS_SetIrqCheckFlag(OS_IE_V_BLANK);
}

static void OpViaje_Cargar(BgConfig *bg, NARC *narc, int miembro, u8 capaBg, int paleta) {
    u32 tam = NARC_GetMemberSize(narc, miembro);
    u32 *d = NARC_AllocAndReadWholeMember(narc, miembro, OP_VIAJE_HEAP);
    u8 *casillas = (u8 *)&d[2] + 32;

    DC_FlushRange(d, tam);
    BG_LoadPlttData(capaBg < GF_BG_LYR_SUB_0 ? GF_PAL_LOCATION_MAIN_BG : GF_PAL_LOCATION_SUB_BG, &d[2], 32, paleta * 32);
    BG_LoadCharTilesData(bg, capaBg, casillas, d[0], 0);
    BG_LoadScreenTilemapData(bg, capaBg, casillas + d[0], d[1]);
    BgCommitTilemapBufferToVram(bg, capaBg);
    Heap_Free(d);
}

static void OpViaje_Mover(OpViajeWork *work, OpViajeArgs *args) {
    static const s8 vaiven[8] = { 0, 0, 1, 2, 2, 2, 1, 0 };
    BgConfig *bg = work->bg;
    int t = work->t;
    int avance = t < OP_VIAJE_LLEGA ? t : OP_VIAJE_LLEGA;
    int falta = OP_VIAJE_LLEGA - avance;
    int llegada = 216 - falta * falta * 216 / (OP_VIAJE_LLEGA * OP_VIAJE_LLEGA);
    const u8 *a = sOpViajeCarta[args->origen];
    const u8 *b = sOpViajeCarta[args->destino];

    ScheduleSetBgPosText(bg, GF_BG_LYR_MAIN_0, BG_POS_OP_SET_X, (t * 4) & 255);
    ScheduleSetBgPosText(bg, GF_BG_LYR_MAIN_1, BG_POS_OP_SET_X, ((t / 8) & 1) * 256 - t / 3);
    ScheduleSetBgPosText(bg, GF_BG_LYR_MAIN_1, BG_POS_OP_SET_Y, vaiven[(t / 4) & 7]);
    // la isla entra por la derecha y frena al llegar
    ScheduleSetBgPosText(bg, GF_BG_LYR_MAIN_2, BG_POS_OP_SET_X, llegada);
    ScheduleSetBgPosText(bg, GF_BG_LYR_SUB_0, BG_POS_OP_SET_X, -(a[0] + (b[0] - a[0]) * avance / OP_VIAJE_LLEGA - 8));
    ScheduleSetBgPosText(bg, GF_BG_LYR_SUB_0, BG_POS_OP_SET_Y, -(a[1] + (b[1] - a[1]) * avance / OP_VIAJE_LLEGA - 12));
}

static BOOL OpViaje_Init(OverlayManager *man, int *state) {
    OpViajeArgs *args = OverlayManager_GetArgs(man);
    OpViajeWork *work;
    NARC *narc;
    int i;

    Main_SetVBlankIntrCB(NULL, NULL);
    Main_SetHBlankIntrCB(NULL, NULL);
    GfGfx_DisableEngineAPlanes();
    GfGfx_DisableEngineBPlanes();
    GX_SetVisiblePlane(0);
    GXS_SetVisiblePlane(0);

    Heap_Create(HEAP_ID_3, OP_VIAJE_HEAP, 0x30000);
    work = OverlayManager_CreateAndGetData(man, sizeof(OpViajeWork), OP_VIAJE_HEAP);
    work->t = 0;

    gSystem.screensFlipped = FALSE;
    GfGfx_SwapDisplay();
    G2_BlendNone();
    G2S_BlendNone();
    GX_SetVisibleWnd(GX_WNDMASK_NONE);
    GXS_SetVisibleWnd(0);
    GfGfx_SetBanks(&sOpViajeBanks);
    work->bg = BgConfig_Alloc(OP_VIAJE_HEAP);
    SetBothScreensModesAndDisable(&sOpViajeModes);
    for (i = 0; i < 4; i++) {
        InitBgFromTemplate(work->bg, GF_BG_LYR_MAIN_0 + i, &sOpViajeCapas[i], GF_BG_TYPE_TEXT);
    }
    for (i = 0; i < 2; i++) {
        InitBgFromTemplate(work->bg, GF_BG_LYR_SUB_0 + i, &sOpViajeAbajo[i], GF_BG_TYPE_TEXT);
    }

    narc = NARC_New(NARC_a_0_0_7, OP_VIAJE_HEAP);
    OpViaje_Cargar(work->bg, narc, OP_VIAJE_PRIMERO, GF_BG_LYR_MAIN_3, 0);
    OpViaje_Cargar(work->bg, narc, OP_VIAJE_PRIMERO + 4 + args->destino, GF_BG_LYR_MAIN_2, 1);
    OpViaje_Cargar(work->bg, narc, OP_VIAJE_PRIMERO + 1, GF_BG_LYR_MAIN_1, 2);
    OpViaje_Cargar(work->bg, narc, OP_VIAJE_PRIMERO + 2, GF_BG_LYR_MAIN_0, 3);
    OpViaje_Cargar(work->bg, narc, OP_VIAJE_PRIMERO + 4 + OP_VIAJE_ISLAS + args->destino, GF_BG_LYR_SUB_1, 0);
    OpViaje_Cargar(work->bg, narc, OP_VIAJE_PRIMERO + 3, GF_BG_LYR_SUB_0, 1);
    NARC_Delete(narc);

    OpViaje_Mover(work, args);
    DoScheduledBgGpuUpdates(work->bg);
    Main_SetVBlankIntrCB(OpViaje_VBlank, work);
    GfGfx_BothDispOn();
    PlayBGM(SEQ_GS_NAMINORI);
    BeginNormalPaletteFade(FADE_BOTH_SCREENS, FADE_TYPE_BRIGHTNESS_IN, FADE_TYPE_BRIGHTNESS_IN, RGB_BLACK, 12, 1, OP_VIAJE_HEAP);
    return TRUE;
}

static BOOL OpViaje_Main(OverlayManager *man, int *state) {
    OpViajeWork *work = OverlayManager_GetData(man);
    OpViajeArgs *args = OverlayManager_GetArgs(man);

    work->t++;
    OpViaje_Mover(work, args);
    switch (*state) {
    case 0:
        if (IsPaletteFadeFinished() && (work->t >= OP_VIAJE_DURA || (gSystem.newKeys & (PAD_BUTTON_A | PAD_BUTTON_B)))) {
            BeginNormalPaletteFade(FADE_BOTH_SCREENS, FADE_TYPE_BRIGHTNESS_OUT, FADE_TYPE_BRIGHTNESS_OUT, RGB_BLACK, 12, 1, OP_VIAJE_HEAP);
            *state = 1;
        }
        return FALSE;
    default:
        return IsPaletteFadeFinished();
    }
}

static BOOL OpViaje_Exit(OverlayManager *man, int *state) {
    OpViajeWork *work = OverlayManager_GetData(man);
    int i;

    Main_SetVBlankIntrCB(NULL, NULL);
    GfGfx_DisableEngineAPlanes();
    GfGfx_DisableEngineBPlanes();
    for (i = 0; i < 4; i++) {
        FreeBgTilemapBuffer(work->bg, GF_BG_LYR_MAIN_0 + i);
    }
    for (i = 0; i < 2; i++) {
        FreeBgTilemapBuffer(work->bg, GF_BG_LYR_SUB_0 + i);
    }
    Heap_Free(work->bg);
    OverlayManager_FreeData(man);
    Heap_Destroy(OP_VIAJE_HEAP);
    return TRUE;
}

static const OverlayManagerTemplate sOpViajeApp = { OpViaje_Init, OpViaje_Main, OpViaje_Exit, FS_OVERLAY_ID_NONE };

BOOL ScrCmd_OpViaje(ScriptContext *ctx) {
    u16 origen = ScriptGetVar(ctx);
    u16 destino = ScriptGetVar(ctx);
    OpViajeArgs **work = FieldSysGetAttrAddr(ctx->fieldSystem, SCRIPTENV_RUNNING_APP_DATA);

    *work = Heap_Alloc(HEAP_ID_FIELD2, sizeof(OpViajeArgs));
    (*work)->origen = origen;
    (*work)->destino = destino;
    FieldSystem_LaunchApplication(ctx->fieldSystem, &sOpViajeApp, *work);
    SetupNativeScript(ctx, ScrNative_WaitApplication_DestroyTaskData);
    return TRUE;
}
"""

INCLUDES = ["bg_window.h", "field_system.h", "filesystem.h", "gf_gfx_planes.h", "main.h", "overlay_manager.h",
            "screen_fade.h", "sound.h", "system.h", "constants/sndseq.h"]


def instalar(phg):
    ruta = os.path.join(phg, "files", "a", "0", "0", "7")
    miembros, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    miembros = [bytes(x) for x in miembros]
    primero = len(miembros)
    miembros += capas()
    open(ruta, "wb").write(nsbmd.narc_escribir(miembros, fnt))

    ruta = os.path.join(phg, "src", "data", "fieldmap", "script_cmd_table.h")
    with open(ruta) as f:
        t = f.read()
    ini = t.index("gScriptCmdTable[] = {")
    fin = t.index("\n};", ini)
    # el número del comando es su puesto en la tabla (no todas las entradas se llaman ScrCmd_algo)
    cuerpo = re.sub(r"//[^\n]*|/\*.*?\*/", "", t[t.index("{", ini) + 1:fin], flags=re.S)
    opcode = sum(1 for x in cuerpo.split(",") if x.strip())
    t = t[:fin] + "\n    ScrCmd_OpViaje," + t[fin:]
    ini = t.index("const ScrCmdFunc gScriptCmdTable[]")
    t = t[:ini] + "BOOL ScrCmd_OpViaje(ScriptContext *ctx);\n\n" + t[ini:]
    with open(ruta, "w") as f:
        f.write(t)

    ruta = os.path.join(phg, "asm", "macros", "script.inc")
    with open(ruta) as f:
        t = f.read()
    fin = t.rindex("\t.endif // ASM_SCRIPT_INC") if "\t.endif // ASM_SCRIPT_INC" in t else t.rindex(".endif")
    macro = "\t.macro OpViaje origen, destino\n\t.short %d\n\t.short \\origen\n\t.short \\destino\n\t.endm\n\n" % opcode
    with open(ruta, "w") as f:
        f.write(t[:fin] + macro + t[fin:])

    ruta = os.path.join(phg, "src", "scrcmd_c.c")
    with open(ruta) as f:
        t = f.read()
    faltan = "".join('#include "%s"\n' % h for h in INCLUDES if '#include "%s"' % h not in t)
    primera = t.index("#include ")
    t = t[:primera] + faltan + t[primera:]
    codigo = CODIGO % dict(primero=primero, islas=len(CLAVES),
                           carta=", ".join("{ %d, %d }" % CARTA[c] for c in CLAVES))
    with open(ruta, "w") as f:
        f.write(t + codigo)
    print("cinemática de viaje: %d islas, comando %d" % (len(CLAVES), opcode))


if __name__ == "__main__":
    if sys.argv[1] == "vista":
        hoja = Image.new("RGB", (5 * 258, 4 * 194), "black")
        base, b, o = cielo(), barco(), olas()
        for k, clave in enumerate(CLAVES):
            im = base.copy()
            im.alpha_composite(isla(clave).crop((216, 0, 472, 192)))
            im.alpha_composite(b.crop((0, 0, 256, 192)))
            im.alpha_composite(o.crop((0, 0, 256, 192)))
            hoja.paste(im, ((k % 5) * 258, (k // 5) * 194))
            c = carta(clave)
            c.alpha_composite(marcador().crop((0, 0, 16, 16)), (CARTA[clave][0] - 8, CARTA[clave][1] - 12))
            hoja.paste(c, ((k % 5) * 258, (2 + k // 5) * 194))
        hoja.save(sys.argv[2])
    else:
        instalar(sys.argv[1])
