#!/usr/bin/env python3
"""Fondos de combate propios, uno por zona de la aventura. Se pintan aquí (256x192), se meten en
los huecos de fondo del juego y cada mapa usa el suyo.

    python3 fondos.py CARPETA_DE_POKEHEARTGOLD        # los instala
    python3 fondos.py vista SALIDA.png                # solo la vista previa
"""
import math
import os
import random
import re
import struct
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nsbmd
import pantalla

AN, AL = 256, 192
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0


def degradado(d, y0, y1, c0, c1, pasos=8, x0=0, x1=AN):
    """Franjas de c0 a c1 con trama ordenada, como los fondos de la consola."""
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0 - 1) * (pasos - 1)
        for x in range(x0, x1):
            k = min(pasos - 1, int(t + BAYER[y % 4, x % 4]))
            d.point((x, y), tuple(int(a + (b - a) * k / (pasos - 1)) for a, b in zip(c0, c1)))


def nube(d, x, y, r, c=(246, 250, 255), s=(206, 224, 246)):
    for dx, dy, k in ((-r, 2, 0.7), (0, -2, 1.0), (r, 1, 0.8), (r * 2 - 3, 3, 0.55)):
        d.ellipse((x + dx - r * k, y + dy - r * k * 0.7 + 2, x + dx + r * k, y + dy + r * k * 0.7 + 2), fill=s)
        d.ellipse((x + dx - r * k, y + dy - r * k * 0.7, x + dx + r * k, y + dy + r * k * 0.6), fill=c)


def cielo(d, hasta=60, nubes=True):
    degradado(d, 0, hasta, (104, 168, 240), (200, 232, 255))
    if nubes:
        nube(d, 40, 16, 9)
        nube(d, 176, 26, 7)
        nube(d, 232, 10, 6)


def mar(d, y0, y1, semilla=3):
    degradado(d, y0, y1, (64, 136, 216), (40, 104, 184), 6)
    r = random.Random(semilla)
    for _ in range((y1 - y0) * 3):
        x, y = r.randrange(AN), r.randrange(y0 + 1, y1)
        largo = 2 + (y - y0) // 8
        d.line((x, y, x + largo, y), fill=(136, 192, 248))


def suelo_tablas(d, y0, base, junta, veta, fuga=128, semilla=5):
    """Tablas que se abren hacia la cámara desde el horizonte."""
    degradado(d, y0, AL, tuple(int(c * 0.82) for c in base), base, 6)
    for i in range(-18, 19):
        d.line((fuga + i * 7, y0, fuga + i * 46, AL), fill=junta)
    y, paso = y0, 3.0
    r = random.Random(semilla)
    while y < AL:
        for i in range(-18, 18, 2):
            a = fuga + (i + r.random()) * (7 + 39 * (y - y0) / (AL - y0))
            d.line((a, y, a + 8 + (y - y0) / 8, y), fill=junta)
            d.line((a + 2, y + 2, a + 5 + (y - y0) / 12, y + 2), fill=veta)
        y += paso
        paso *= 1.32


def suelo_losas(d, y0, base, junta, brillo=None, fuga=128):
    degradado(d, y0, AL, tuple(int(c * 0.84) for c in base), base, 6)
    y, paso = y0, 3.0
    fila = 0
    while y < AL:
        d.line((0, y, AN, y), fill=junta)
        k = (y - y0) / (AL - y0)
        ancho = 12 + 60 * k
        x = fuga % ancho - ancho + (fila % 2) * ancho / 2
        while x < AN:
            d.line((x, y, x + (x - fuga) * paso / max(12, y - y0 + 20), y + paso), fill=junta)
            if brillo:
                d.line((x + 2, y + 1, x + ancho * 0.5, y + 1), fill=brillo)
            x += ancho
        y += paso
        paso *= 1.28
        fila += 1


def matas(d, y0, y1, n, claro, oscuro, semilla=9):
    r = random.Random(semilla)
    for _ in range(n):
        x, y = r.randrange(AN), r.randrange(y0, y1)
        t = 1 + (y - y0) * 3 // max(1, y1 - y0)
        d.line((x - t, y, x, y - t), fill=oscuro)
        d.line((x, y - t, x + t, y), fill=claro)


def casa(d, x, y, an, al, pared, tejado, sombra):
    d.rectangle((x, y - al, x + an, y), fill=pared, outline=(88, 72, 64))
    d.polygon((x - 4, y - al, x + an // 2, y - al - an * 0.42, x + an + 4, y - al), fill=tejado, outline=(104, 48, 32))
    d.line((x + an // 2, y - al - an * 0.42 + 2, x + an, y - al - 1), fill=sombra)
    for vx in range(x + 4, x + an - 5, 10):
        d.rectangle((vx, y - al + 5, vx + 4, y - al + 10), fill=(96, 144, 200), outline=(72, 56, 48))
    d.rectangle((x + an // 2 - 3, y - 8, x + an // 2 + 3, y), fill=(120, 80, 48))


def molino(d, x, y, al, giro):
    d.polygon((x - 5, y, x - 3, y - al, x + 3, y - al, x + 5, y), fill=(238, 232, 214), outline=(120, 104, 88))
    d.polygon((x - 5, y - al, x, y - al - 6, x + 5, y - al), fill=(168, 80, 56))
    for k in range(4):
        a = giro + k * math.pi / 2
        px, py = x + math.cos(a) * al * 0.8, y - al + math.sin(a) * al * 0.8
        d.line((x, y - al, px, py), fill=(104, 88, 72), width=1)
        qx, qy = math.cos(a + 1.35) * 5, math.sin(a + 1.35) * 5
        d.polygon((x + (px - x) * 0.3, y - al + (py - y + al) * 0.3, px, py, px + qx, py + qy,
                   x + (px - x) * 0.3 + qx, y - al + (py - y + al) * 0.3 + qy), fill=(250, 246, 232),
                  outline=(152, 136, 112))


def prado(d):
    cielo(d, 56)
    mar(d, 46, 66)
    d.ellipse((-70, 46, 110, 100), fill=(120, 184, 96))
    d.ellipse((150, 40, 330, 104), fill=(104, 172, 88))
    molino(d, 30, 56, 24, 0.5)
    molino(d, 62, 60, 16, 0.9)
    molino(d, 214, 54, 28, 0.2)
    degradado(d, 60, AL, (136, 200, 96), (176, 224, 120))
    d.polygon((112, 60, 126, 60, 214, AL, 130, AL), fill=(226, 208, 152))
    matas(d, 66, AL, 260, (200, 240, 144), (96, 160, 72))


def cubierta(d):
    cielo(d, 46)
    mar(d, 42, 70)
    for x in range(6, AN, 30):
        d.rectangle((x, 50, x + 5, 76), fill=(120, 76, 44), outline=(72, 44, 28))
    d.rectangle((0, 48, AN, 53), fill=(168, 112, 64), outline=(80, 50, 30))
    suelo_tablas(d, 74, (196, 148, 92), (124, 84, 50), (214, 170, 112))
    d.rectangle((0, 70, AN, 76), fill=(140, 92, 54), outline=(80, 50, 30))
    d.rectangle((212, 0, 222, 74), fill=(132, 88, 52), outline=(76, 46, 28))
    d.rectangle((176, 6, 256, 10), fill=(120, 80, 46))
    d.polygon((180, 10, 250, 10, 244, 40, 188, 36), fill=(238, 230, 208), outline=(150, 136, 110))
    for x in (176, 196):
        d.line((x, 8, 218, 70), fill=(92, 72, 52))
    for bx, by in ((12, 66), (30, 70), (236, 68)):
        d.ellipse((bx, by - 14, bx + 16, by + 8), fill=(156, 104, 60), outline=(76, 46, 28))
        d.line((bx + 1, by - 6, bx + 15, by - 6), fill=(96, 96, 104))
        d.line((bx + 1, by + 1, bx + 15, by + 1), fill=(96, 96, 104))


def ancla(d, x, y, c):
    d.ellipse((x - 2, y - 9, x + 2, y - 5), outline=c)
    d.line((x, y - 5, x, y + 6), fill=c, width=2)
    d.line((x - 4, y - 2, x + 4, y - 2), fill=c)
    d.arc((x - 7, y - 6, x + 7, y + 7), 20, 160, fill=c, width=2)


def cuartel(d):
    cielo(d, 40)
    d.rectangle((0, 30, AN, 70), fill=(196, 198, 204), outline=(96, 100, 112))
    for y in range(36, 70, 8):
        d.line((0, y, AN, y), fill=(168, 170, 180))
        for x in range((y // 8 % 2) * 10, AN, 20):
            d.line((x, y, x, y + 8), fill=(168, 170, 180))
    for x in range(0, AN, 16):
        d.rectangle((x, 24, x + 9, 30), fill=(196, 198, 204), outline=(96, 100, 112))
    for tx in (20, 206):
        d.rectangle((tx, 8, tx + 30, 70), fill=(212, 214, 220), outline=(96, 100, 112))
        d.polygon((tx - 3, 8, tx + 15, -6, tx + 33, 8), fill=(64, 96, 160), outline=(40, 56, 96))
        d.rectangle((tx + 11, 20, tx + 19, 32), fill=(56, 72, 104))
    d.rectangle((104, 36, 152, 70), fill=(120, 84, 56), outline=(64, 44, 32))
    d.line((128, 36, 128, 70), fill=(64, 44, 32))
    d.ellipse((116, 14, 140, 38), fill=(246, 246, 250), outline=(48, 72, 128))
    ancla(d, 128, 27, (48, 72, 128))
    suelo_losas(d, 70, (214, 196, 156), (170, 152, 116), (232, 218, 180))


def plaza(d):
    cielo(d, 72)
    colores = (((240, 226, 196), (224, 120, 56)), ((232, 208, 184), (208, 92, 48)), ((246, 236, 214), (232, 140, 64)))
    x = -10
    r = random.Random(4)
    while x < AN:
        an, al = r.randrange(30, 46), r.randrange(20, 34)
        pared, tejado = colores[r.randrange(3)]
        casa(d, x, 70, an, al, pared, tejado, (160, 72, 40))
        x += an + 8
    suelo_losas(d, 70, (222, 204, 168), (176, 156, 124), (238, 224, 190))
    for x in (8, 244):
        d.rectangle((x, 52, x + 3, 80), fill=(72, 64, 72))
        d.ellipse((x - 3, 46, x + 6, 56), fill=(248, 224, 136), outline=(72, 64, 72))


def jardin(d):
    cielo(d, 60)
    d.rectangle((66, 26, 190, 60), fill=(238, 234, 222), outline=(120, 112, 104))
    d.polygon((60, 26, 80, 10, 176, 10, 196, 26), fill=(72, 104, 140), outline=(48, 64, 96))
    d.polygon((110, 26, 128, 8, 146, 26), fill=(238, 234, 222), outline=(120, 112, 104))
    for x in range(74, 182, 14):
        for y in (31, 45):
            d.rectangle((x, y, x + 6, y + 9), fill=(104, 152, 196), outline=(96, 80, 64))
    d.rectangle((121, 44, 135, 60), fill=(136, 92, 56), outline=(72, 48, 32))
    for x in (20, 44, 212, 236):
        d.rectangle((x - 2, 44, x + 2, 64), fill=(104, 72, 48))
        d.ellipse((x - 14, 22, x + 14, 52), fill=(64, 132, 72), outline=(40, 92, 56))
        d.ellipse((x - 9, 26, x + 3, 36), fill=(96, 168, 88))
    d.rectangle((0, 58, AN, 70), fill=(56, 120, 68), outline=(36, 84, 52))
    for x in range(4, AN, 9):
        d.point((x, 61 + x % 5), (132, 188, 104))
    degradado(d, 70, AL, (120, 188, 100), (164, 214, 124))
    d.polygon((118, 70, 138, 70, 196, AL, 60, AL), fill=(206, 200, 188))
    d.line((118, 70, 60, AL), fill=(150, 144, 136))
    d.line((138, 70, 196, AL), fill=(150, 144, 136))
    r = random.Random(12)
    for _ in range(150):
        x, y = r.randrange(AN), r.randrange(76, AL)
        if not 118 - (y - 70) * 0.5 < x < 138 + (y - 70) * 0.5:
            d.point((x, y), r.choice(((250, 250, 255), (250, 208, 80), (232, 112, 128))))
            d.point((x, y + 1), (80, 136, 72))


def muelle(d):
    cielo(d, 52)
    mar(d, 46, 82)
    d.polygon((150, 58, 244, 58, 232, 72, 164, 72), fill=(150, 98, 56), outline=(80, 50, 32))
    d.rectangle((164, 40, 232, 58), fill=(240, 224, 184), outline=(120, 88, 56))
    d.polygon((158, 40, 198, 24, 238, 40), fill=(184, 64, 56), outline=(104, 36, 32))
    for x in range(169, 228, 11):
        d.rectangle((x, 45, x + 6, 52), fill=(248, 200, 96), outline=(120, 80, 48))
    d.ellipse((189, 8, 207, 22), fill=(248, 204, 72), outline=(152, 112, 32))     # la cuchara dorada
    d.line((198, 22, 198, 30), fill=(248, 204, 72), width=3)
    suelo_tablas(d, 82, (184, 140, 92), (112, 76, 48), (204, 162, 112), semilla=11)
    d.rectangle((0, 80, AN, 84), fill=(128, 84, 52), outline=(72, 44, 28))
    for x in (10, 60, 110, 238):
        d.rectangle((x, 66, x + 7, 88), fill=(116, 76, 46), outline=(68, 42, 26))
        d.ellipse((x - 1, 62, x + 8, 68), fill=(148, 104, 66), outline=(68, 42, 26))


def salon(d):
    degradado(d, 0, 74, (72, 92, 104), (128, 148, 152))
    for x in (18, 74, 130, 186):
        d.rectangle((x, 22, x + 38, 64), fill=(96, 176, 208), outline=(40, 56, 72))
        d.pieslice((x, 4, x + 38, 40), 180, 360, fill=(152, 212, 232), outline=(40, 56, 72))
        for y in (38, 50, 58):
            d.line((x + 5, y, x + 18, y), fill=(176, 228, 240))
            d.line((x + 22, y + 4, x + 33, y + 4), fill=(176, 228, 240))
        d.line((x + 19, 5, x + 19, 64), fill=(56, 80, 96))
    for x in (0, 60, 116, 172, 228):
        d.rectangle((x, 0, x + 12, 72), fill=(168, 176, 168), outline=(72, 80, 80))
        d.line((x + 3, 2, x + 3, 68), fill=(208, 214, 204))
        d.rectangle((x - 3, 66, x + 15, 74), fill=(136, 144, 140), outline=(72, 80, 80))
    suelo_losas(d, 74, (132, 168, 160), (84, 116, 116), (160, 196, 186))
    d.polygon((104, 74, 152, 74, 224, AL, 32, AL), outline=(196, 164, 96))
    d.polygon((110, 74, 146, 74, 204, AL, 52, AL), outline=(196, 164, 96))


def puerto(d):
    cielo(d, 70)
    x = -6
    r = random.Random(21)
    while x < AN:
        an, al = r.randrange(24, 38), r.randrange(22, 36)
        pared = r.choice(((206, 186, 168), (188, 176, 176), (214, 200, 172)))
        casa(d, x, 68, an, al, pared, r.choice(((120, 80, 88), (88, 96, 128), (140, 96, 72))), (72, 56, 64))
        x += an + 7
    d.rectangle((112, 12, 144, 68), fill=(214, 204, 188), outline=(96, 84, 76))   # torre de la campana
    d.polygon((108, 12, 128, -4, 148, 12), fill=(152, 72, 64), outline=(96, 44, 40))
    d.pieslice((118, 16, 138, 40), 180, 360, fill=(72, 60, 64))
    d.rectangle((118, 28, 138, 34), fill=(72, 60, 64))
    d.polygon((124, 22, 132, 22, 135, 31, 121, 31), fill=(236, 188, 72), outline=(128, 96, 32))
    for y in (44, 56):
        d.rectangle((124, y, 132, y + 7), fill=(96, 136, 184), outline=(72, 56, 48))
    for x in (24, 228):
        d.line((x, 2, x, 50), fill=(96, 72, 56), width=2)
        d.line((x - 10, 12, x + 10, 12), fill=(96, 72, 56))
        d.line((x - 10, 12, x, 2), fill=(150, 130, 110))
    suelo_losas(d, 68, (184, 180, 184), (130, 126, 136), (204, 200, 204))


def cactus_peak(d):
    """Whiskey Peak de día: los montes con forma de cactus y la plaza empedrada."""
    cielo(d, 62)
    for x, ancho, alto in ((34, 30, 46), (112, 22, 34), (206, 34, 52)):
        verde, sombra = (72, 140, 92), (48, 104, 72)
        d.rounded_rectangle((x - ancho // 2, 66 - alto, x + ancho // 2, 80), ancho // 2, fill=verde, outline=sombra)
        for lado, y in ((-1, 66 - alto // 2), (1, 66 - alto * 2 // 3)):
            bx = x + lado * (ancho // 2 + 7)
            d.rectangle((min(x, bx), y, max(x, bx), y + 7), fill=verde)
            d.rounded_rectangle((bx - 5, y - 16, bx + 5, y + 7), 5, fill=verde, outline=sombra)
        d.line((x, 66 - alto + 8, x, 62), fill=sombra)
    degradado(d, 58, 70, (196, 150, 104), (176, 128, 84), 4)
    for x, al in ((66, 18), (140, 22), (168, 16), (244, 20)):
        casa(d, x - 16, 70, 30, al, (232, 208, 168), (176, 84, 56), (132, 60, 44))
    suelo_losas(d, 70, (196, 170, 132), (140, 112, 84), (216, 196, 160))


def selva_volcanes(d):
    """Little Garden: los dos volcanes humeando, la selva cerrada y la tierra del claro."""
    cielo(d, 58)
    for x, ancho, alto in ((58, 58, 46), (190, 46, 38)):
        d.polygon([(x - ancho, 66), (x - 9, 66 - alto), (x + 9, 66 - alto), (x + ancho, 66)],
                  fill=(150, 112, 96), outline=(100, 72, 66))
        d.polygon([(x - ancho * 2 // 3, 66), (x - 4, 66 - alto + 2), (x + 2, 66)], fill=(172, 134, 112))
        d.polygon([(x - 9, 66 - alto), (x - 4, 66 - alto + 9), (x, 66 - alto + 3), (x + 5, 66 - alto + 12),
                   (x + 9, 66 - alto)], fill=(232, 112, 56))
        for k, (dx, dy, r) in enumerate(((0, -8, 6), (7, -15, 8), (18, -19, 7))):
            gris = 168 + 20 * k
            d.ellipse((x + dx - r, 66 - alto + dy - r, x + dx + r, 66 - alto + dy + r), fill=(gris, gris, gris + 8))
    r = random.Random(12)
    for y, c, sombra, radio in ((60, (86, 152, 96), (68, 128, 84), 9), (68, (56, 128, 72), (40, 100, 60), 12)):
        for x in range(-6, AN + 12, radio + 3):
            yy = y + r.randrange(-4, 5)
            d.ellipse((x - radio, yy - radio, x + radio, yy + radio), fill=c, outline=sombra)
            d.ellipse((x - radio + 3, yy - radio + 2, x + 2, yy - 2), fill=tuple(min(255, v + 22) for v in c))
        d.rectangle((0, y + 4, AN, y + 10), fill=c)
    degradado(d, 76, AL, (148, 116, 72), (188, 154, 100), 6)
    for _ in range(420):
        x, y = r.randrange(AN), r.randrange(80, AL)
        d.line((x, y, x + 1 + (y - 76) // 40, y), fill=(128, 98, 62) if r.random() < 0.6 else (208, 178, 124))
    matas(d, 77, 84, 90, (112, 184, 88), (52, 120, 64), 3)
    for x in (8, 238):                                    # helechos en las orillas
        for dx, dy in ((-22, -6), (-14, -20), (0, -26), (14, -20), (22, -6)):
            d.line((x, 112, x + dx // 2, 112 + dy, x + dx, 112 + dy + 8), fill=(48, 120, 60), width=3)
            d.line((x, 111, x + dx // 2, 111 + dy, x + dx, 111 + dy + 8), fill=(104, 180, 80), width=1)


def nevada(d):
    """Isla de Drum: montañas como tambores bajo la nieve, pinos y el suelo blanco."""
    degradado(d, 0, 66, (120, 148, 196), (206, 220, 242), 8)
    for x, ancho, alto in ((40, 24, 52), (196, 30, 58), (128, 40, 34)):
        d.rounded_rectangle((x - ancho, 66 - alto, x + ancho, 80), 14, fill=(150, 164, 200), outline=(104, 118, 160))
        d.rectangle((x - ancho + 6, 66 - alto + 10, x - ancho + 14, 70), fill=(128, 142, 182))
        d.chord((x - ancho, 66 - alto - 8, x + ancho, 66 - alto + 18), 180, 360, fill=(246, 250, 255))
        for dx in range(-ancho + 2, ancho - 6, 12):
            d.ellipse((x + dx, 66 - alto + 1, x + dx + 11, 66 - alto + 9), fill=(246, 250, 255))
    r = random.Random(17)
    for x in range(-4, AN + 8, 17):
        base = 74 + r.randrange(-3, 5)
        alto = 20 + r.randrange(0, 10)
        for k in range(3):
            y = base - k * alto // 4
            w = 10 - 2 * k
            d.polygon([(x - w, y), (x, y - alto // 2), (x + w, y)], fill=(52, 100, 100), outline=(32, 66, 76))
            d.polygon([(x - w // 2, y - alto // 4), (x, y - alto // 2), (x + w // 2, y - alto // 4)],
                      fill=(236, 244, 252))
    degradado(d, 74, AL, (208, 220, 240), (244, 248, 255), 6)
    for _ in range(260):
        x, y = r.randrange(AN), r.randrange(80, AL)
        d.line((x, y, x + 2 + (y - 74) // 30, y), fill=(188, 204, 232))
    for _ in range(90):                                    # la nieve que cae
        x, y = r.randrange(AN), r.randrange(0, 78)
        d.point((x, y), fill=(255, 255, 255))
        d.point((x + 1, y), fill=(232, 240, 252))


def desierto(d):
    """Alabasta: cielo sin una nube, dunas, cúpulas lejanas y arena."""
    degradado(d, 0, 70, (96, 168, 232), (232, 220, 188), 9)
    d.ellipse((204, 8, 224, 28), fill=(255, 246, 200))
    for x, ancho, alto in ((150, 9, 14), (166, 13, 20), (184, 8, 12)):       # la ciudad, a lo lejos
        d.rectangle((x - ancho, 62 - alto, x + ancho, 66), fill=(196, 160, 116))
        d.chord((x - ancho, 62 - alto - ancho, x + ancho, 62 - alto + ancho), 180, 360, fill=(212, 178, 120))
    for centro, radio, base, color in ((20, 90, 66, (214, 170, 108)), (236, 110, 70, (202, 156, 96)),
                                       (104, 130, 76, (228, 188, 122))):
        d.chord((centro - radio, base - 18, centro + radio, base + 40), 180, 360, fill=color)
    degradado(d, 74, AL, (220, 180, 112), (246, 214, 148), 6)
    r = random.Random(29)
    for _ in range(300):
        x, y = r.randrange(AN), r.randrange(78, AL)
        d.line((x, y, x + 3 + (y - 74) // 24, y), fill=(198, 156, 94) if r.random() < 0.6 else (252, 232, 178))
    for x in (14, 232):                                                      # cactus en las orillas
        d.rounded_rectangle((x - 4, 58, x + 4, 100), 4, fill=(84, 148, 88), outline=(44, 100, 60))
        d.rounded_rectangle((x - 14, 66, x - 8, 82), 3, fill=(84, 148, 88), outline=(44, 100, 60))
        d.rectangle((x - 9, 77, x - 3, 82), fill=(84, 148, 88))
        d.rounded_rectangle((x + 8, 72, x + 14, 88), 3, fill=(84, 148, 88), outline=(44, 100, 60))
        d.rectangle((x + 3, 83, x + 9, 88), fill=(84, 148, 88))


def casino(d):
    """Dentro de la pirámide: piedra oscura, ventanales al agua, lámparas y alfombra."""
    degradado(d, 0, 76, (30, 26, 52), (66, 48, 80), 8)
    for x in range(18, AN, 74):
        d.rounded_rectangle((x, 14, x + 44, 64), 18, fill=(40, 108, 132), outline=(200, 164, 72), width=2)
        for y in range(28, 62, 9):
            d.line((x + 6, y, x + 38, y), fill=(74, 156, 172))
        d.ellipse((x + 12, 36, x + 26, 43), fill=(30, 72, 76))               # algo nada ahí detrás
    for x in (2, 76, 150, 224):
        d.rectangle((x + 4, 0, x + 10, 76), fill=(96, 70, 92))
        d.ellipse((x, 22, x + 14, 36), fill=(255, 212, 112))
        d.ellipse((x + 4, 26, x + 10, 32), fill=(255, 248, 208))
    d.rectangle((0, 70, AN, 76), fill=(200, 164, 72))
    degradado(d, 76, AL, (116, 34, 52), (164, 52, 68), 5)
    for y in range(82, AL, 10):
        for x in range((y // 10 % 2) * 12, AN, 24):
            d.polygon([(x, y), (x + 4, y - 3), (x + 8, y), (x + 4, y + 3)], fill=(196, 120, 72))


def palacio(d):
    """El salón real de Alubarna: mármol claro, columnas, estandartes con un sol y alfombra."""
    degradado(d, 0, 76, (214, 196, 164), (244, 232, 204), 8)
    for x in (44, 108, 172):
        d.rectangle((x, 6, x + 40, 58), fill=(56, 92, 164), outline=(204, 164, 64))
        d.polygon([(x, 58), (x + 20, 68), (x + 40, 58)], fill=(56, 92, 164))
        d.ellipse((x + 12, 22, x + 28, 38), fill=(244, 204, 84))
        for dx, dy in ((0, -13), (13, 0), (0, 13), (-13, 0), (9, -9), (9, 9), (-9, 9), (-9, -9)):
            d.line((x + 20 + dx * 2 // 3, 30 + dy * 2 // 3, x + 20 + dx, 30 + dy), fill=(244, 204, 84), width=2)
    for x in (10, 88, 152, 230):
        d.rectangle((x, 0, x + 16, 76), fill=(236, 224, 200), outline=(168, 144, 112))
        for dx in (4, 8, 12):
            d.line((x + dx, 6, x + dx, 70), fill=(196, 176, 144))
        d.rectangle((x - 3, 68, x + 19, 76), fill=(204, 164, 64))
        d.rectangle((x - 3, 0, x + 19, 6), fill=(204, 164, 64))
    degradado(d, 76, AL, (176, 152, 128), (224, 204, 176), 5)
    for y in range(80, AL, 9):
        d.line((0, y, AN, y), fill=(160, 136, 112))
    d.polygon([(100, 76), (156, 76), (216, AL), (40, AL)], fill=(56, 92, 164))
    d.line((100, 76, 40, AL), fill=(204, 164, 64), width=2)
    d.line((156, 76, 216, AL), fill=(204, 164, 64), width=2)


# zona -> (pintor, fondo del juego que ocupa, mapas que lo usan)
ZONAS = {
    "prado": (prado, 0, ["NEW_BARK"]),
    "cubierta": (cubierta, 6, ["CHERRYGROVE"]),
    "cuartel": (cuartel, 2, ["VIOLET"]),
    "plaza": (plaza, 7, ["AZALEA"]),
    "jardin": (jardin, 3, ["ECRUTEAK"]),
    "muelle": (muelle, 1, ["MAHOGANY", "CIANWOOD"]),
    "salon": (salon, 8, ["ECRUTEAK_DANCE_THEATER", "PALLET_TOWN_REDS_HOUSE_1F", "PALLET_TOWN_BLUES_HOUSE_1F",
                         "PALLET_TOWN_REDS_HOUSE_2F", "PALLET_TOWN_BLUES_HOUSE_2F", "VIRIDIAN_NORTHEAST_HOUSE",
                         "VIRIDIAN_TRAINER_HOUSE_1F", "SAFFRON_FIGHTING_DOJO", "CERULEAN_EAST_HOUSE"]),
    "desierto": (desierto, 11, ["CERULEAN"]),
    "casino": (casino, 12, ["CELADON_GAME_CORNER"]),
    "palacio": (palacio, 13, ["BATTLE_FRONTIER_BATTLE_CASTLE"]),
    "puerto": (puerto, 4, ["GOLDENROD"]),
    "cactus": (cactus_peak, 10, ["PALLET"]),
    "selva": (selva_volcanes, 9, ["VIRIDIAN"]),
    "nevada": (nevada, 5, ["PEWTER", "SS_AQUA_1F_SOUTHEAST_ROOMS", "PEWTER_NORTHEAST_HOUSE", "PEWTER_SOUTHWEST_HOUSE"]),
}
HORAS = [(1.0, 1.0, 1.0), (1.0, 0.84, 0.72), (0.55, 0.62, 0.86)]     # día, tarde, noche


def pinta(zona):
    im = Image.new("RGB", (AN, AL))
    ZONAS[zona][0](ImageDraw.Draw(im))
    return im


def _indices(im):
    """(índices 1..150, paleta): el 0 queda para lo transparente."""
    q = im.quantize(150, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    pal = np.array(q.getpalette()[:450], np.uint8).reshape(-1, 3)
    return np.array(q) + 1, pal


def _casillas(idx):
    """1024 casillas de 8x8 a 8 bits: 24 filas de dibujo y las 8 de abajo repitiendo la última."""
    lleno = np.zeros((256, 256), np.uint8)
    lleno[:AL] = idx
    lleno[AL:] = idx[AL - 8:AL].repeat(1, axis=0)[np.arange(256 - AL) % 8]
    return b"".join(lleno[y:y + 8, x:x + 8].tobytes() for y in range(0, 256, 8) for x in range(0, 256, 8))


def _pantalla(vieja):
    """Mitad izquierda, las casillas en orden; mitad derecha, su espejo (se ve al entrar)."""
    izq = [r * 32 + c for r in range(32) for c in range(32)]
    der = [(r * 32 + 31 - c) | 0x400 for r in range(32) for c in range(32)]
    d = bytearray(pantalla.abre(vieja))
    struct.pack_into("<2048H", d, 36, *(izq + der))
    return pantalla.lz10(bytes(d))


def _paleta(vieja, pal, tinte):
    d = bytearray(vieja)
    ini = d.index(b"TTLP") + 24
    colores = [(0, 0, 0)] + [tuple(c) for c in pal]
    colores[0] = colores[1]
    for i, c in enumerate(colores):
        r, g, b = (min(255, int(v * t)) >> 3 for v, t in zip(c, tinte))
        struct.pack_into("<H", d, ini + 2 * i, r | g << 5 | b << 10)
    return bytes(d)


def instalar(phg):
    ruta = os.path.join(phg, "files", "a", "0", "0", "7")
    miembros, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    miembros = [bytes(x) for x in miembros]
    miembros[2] = _pantalla(miembros[2])
    huecos = {hueco: zona for zona, (_, hueco, _m) in ZONAS.items()}
    hecho = {}
    for fondo in range(23):                 # los huecos sin zona propia enseñan el prado
        zona = huecos.get(fondo, "prado")
        if zona not in hecho:
            idx, pal = _indices(pinta(zona))
            cab = pantalla.abre(miembros[3 + fondo])[:48]
            hecho[zona] = (pantalla.lz10(bytes(cab) + _casillas(idx)), pal)
        casillas, pal = hecho[zona]
        miembros[3 + fondo] = casillas
        for hora in range(3):
            tinte = HORAS[hora] if zona not in ("salon", "casino", "palacio") else HORAS[0]
            miembros[176 + 3 * fondo + hora] = _paleta(miembros[176 + 3 * fondo + hora], pal, tinte)
    open(ruta, "wb").write(nsbmd.narc_escribir(miembros, fnt))

    ruta = os.path.join(phg, "src", "data", "map_headers.h")
    with open(ruta) as f:
        c = f.read()
    nombres = {v: k for k, v in _fondos_del_juego(phg).items()}
    for zona, (_, hueco, mapas) in ZONAS.items():
        for mapa in mapas:
            i = c.index("[MAP_%s] = {" % mapa)
            j = c.index(".battleBg = ", i)
            k = c.index(",", j)
            c = c[:j] + ".battleBg = " + nombres[hueco] + c[k:]
    with open(ruta, "w") as f:
        f.write(c)
    ruta = os.path.join(phg, "src", "battle", "battle_setup.c")     # en la nieve, hasta las matas son nieve
    with open(ruta) as f:
        c = f.read()
    a = "    if (MetatileBehavior_IsTallGrass(behavior) || MetatileBehavior_IsVeryTallGrass(behavior)) {\n"
    assert c.count(a) == 1
    c = c.replace(a, "    if (battleBg == BATTLE_BG_SNOW) {\n        return TERRAIN_SNOW;\n    }\n" + a)
    # el casino y el palacio pintan en los huecos de dos salas del Alto Mando, cuyo suelo propio
    # deja el combate sin arrancar fuera de ellas: se pelea sobre suelo de interior
    for sala in ("WILL", "KOGA"):
        viejo = "[BATTLE_BG_%s] = TERRAIN_%s," % (sala, sala)
        assert viejo in c
        c = c.replace(viejo, "[BATTLE_BG_%s] = TERRAIN_BUILDING," % sala)
    with open(ruta, "w") as f:
        f.write(c)
    print("fondos de combate: %d zonas" % len(ZONAS))


def _fondos_del_juego(phg):
    with open(os.path.join(phg, "include", "constants", "battle.h")) as f:
        c = f.read()
    ini = c.index("BATTLE_BG_GENERAL")
    nombres = re.findall(r"BATTLE_BG_[A-Z0-9_]+", c[ini:c.index("}", ini)])
    return {n: i for i, n in enumerate(dict.fromkeys(nombres))}


if __name__ == "__main__":
    if sys.argv[1] == "vista":
        hoja = Image.new("RGB", (AN * 4 + 6, AL * 4 + 6), "black")
        for k, zona in enumerate(ZONAS):
            idx, pal = _indices(pinta(zona))
            hoja.paste(Image.fromarray(pal[idx - 1]), ((k % 4) * (AN + 2), (k // 4) * (AL + 2)))
        hoja.save(sys.argv[2])
    else:
        instalar(sys.argv[1])
