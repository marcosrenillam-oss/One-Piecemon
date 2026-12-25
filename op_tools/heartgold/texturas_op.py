#!/usr/bin/env python3
"""Texturas propias de One-Piecemon para los mapas 3D (dibujadas aquí, píxel a píxel).

Se añaden al juego de texturas del exterior (files/a/0/4/4, el 2) en formato de 16 colores.
Los materiales se copian de uno del juego del que solo cambian el tamaño y la repetición.
"""
import os
import random
import struct

from PIL import Image, ImageDraw

import nsbmd

NADA = (255, 0, 255)


def _lienzo(w, h, fondo=NADA):
    im = Image.new("RGB", (w, h), fondo)
    return im, ImageDraw.Draw(im)


def casco():
    im, d = _lienzo(32, 16, (112, 44, 36))
    d.rectangle((0, 0, 31, 2), fill=(222, 196, 140))
    d.line((0, 3, 31, 3), fill=(72, 28, 26))
    for y in (7, 11):
        d.line((0, y, 31, y), fill=(84, 32, 28))
        d.line((0, y + 1, 31, y + 1), fill=(140, 60, 46))
    for x, y in ((5, 5), (21, 5), (13, 9), (29, 9), (9, 13), (25, 13)):
        d.point((x, y), fill=(60, 24, 22))
    d.rectangle((0, 14, 31, 15), fill=(66, 44, 34))
    return im


def vela():
    im, d = _lienzo(32, 32)
    d.polygon([(2, 3), (29, 3), (31, 24), (27, 29), (16, 27), (5, 29), (0, 24)], fill=(240, 232, 208))
    d.polygon([(2, 3), (8, 3), (7, 28), (5, 29), (0, 24)], fill=(214, 204, 178))
    d.polygon([(26, 3), (29, 3), (31, 24), (27, 29), (24, 28)], fill=(206, 196, 170))
    for x in (12, 20):
        d.line((x, 4, x - 1, 27), fill=(222, 212, 188))
    d.rectangle((0, 1, 31, 3), fill=(150, 100, 56))
    d.line((0, 1, 31, 1), fill=(190, 136, 80))
    d.line((5, 29, 16, 27), fill=(170, 156, 130))
    d.line((16, 27, 27, 29), fill=(170, 156, 130))
    return im


def palo():
    im, d = _lienzo(8, 64, (150, 98, 54))
    d.line((0, 0, 0, 63), fill=(80, 50, 30))
    d.line((7, 0, 7, 63), fill=(80, 50, 30))
    d.line((2, 0, 2, 63), fill=(196, 142, 86))
    d.line((5, 0, 5, 63), fill=(118, 76, 42))
    for y in (10, 34, 56):
        d.rectangle((0, y, 7, y + 2), fill=(96, 96, 108))
        d.line((0, y, 7, y), fill=(150, 150, 162))
    return im


def caja():
    im, d = _lienzo(16, 16, (172, 122, 66))
    d.rectangle((0, 0, 15, 15), outline=(92, 62, 34))
    d.rectangle((2, 2, 13, 13), outline=(120, 82, 44))
    d.line((3, 3, 12, 12), fill=(212, 164, 96), width=2)
    d.line((1, 1, 14, 1), fill=(212, 164, 96))
    for p in ((2, 2), (13, 2), (2, 13), (13, 13)):
        d.point(p, fill=(70, 70, 80))
    return im


def barril():
    im, d = _lienzo(16, 16)
    d.rounded_rectangle((2, 0, 13, 15), radius=3, fill=(164, 108, 58), outline=(78, 48, 28))
    d.line((5, 2, 5, 13), fill=(204, 148, 88))
    d.line((10, 2, 10, 13), fill=(124, 80, 44))
    for y in (3, 11):
        d.rectangle((2, y, 13, y + 1), fill=(92, 92, 104))
        d.line((4, y, 9, y), fill=(150, 150, 162))
    return im


def canon():
    im, d = _lienzo(16, 16)
    d.rectangle((3, 9, 12, 13), fill=(140, 92, 50), outline=(74, 46, 26))
    d.ellipse((2, 12, 6, 15), fill=(60, 42, 30))
    d.ellipse((9, 12, 13, 15), fill=(60, 42, 30))
    d.rounded_rectangle((4, 1, 11, 11), radius=3, fill=(62, 66, 78), outline=(24, 26, 34))
    d.ellipse((5, 1, 10, 4), fill=(20, 20, 26))
    d.line((6, 5, 6, 9), fill=(120, 126, 142))
    return im


def reja():
    im, d = _lienzo(32, 32, (44, 30, 22))
    for k in range(3, 32, 6):
        d.rectangle((k, 0, k + 1, 31), fill=(150, 102, 58))
        d.rectangle((0, k, 31, k + 1), fill=(176, 124, 72))
    d.rectangle((0, 0, 31, 31), outline=(120, 82, 46), width=3)
    d.rectangle((0, 0, 31, 31), outline=(82, 54, 32))
    return im


def bandera():
    im, d = _lienzo(32, 32)
    d.polygon([(0, 4), (10, 2), (20, 6), (31, 3), (29, 22), (19, 25), (9, 21), (0, 23)], fill=(30, 30, 38))
    d.line((4, 7, 27, 21), fill=(232, 232, 224), width=2)      # huesos en aspa
    d.line((4, 21, 27, 7), fill=(232, 232, 224), width=2)
    d.ellipse((10, 6, 21, 17), fill=(240, 240, 232))
    d.rectangle((13, 15, 18, 19), fill=(240, 240, 232))
    d.rectangle((12, 10, 14, 13), fill=(30, 30, 38))
    d.rectangle((17, 10, 19, 13), fill=(30, 30, 38))
    d.point((15, 15), fill=(30, 30, 38))
    d.point((16, 15), fill=(30, 30, 38))
    return im


def muro():
    im, d = _lienzo(32, 32, (222, 222, 214))
    for k, y in enumerate(range(0, 32, 8)):
        d.line((0, y + 7, 31, y + 7), fill=(166, 168, 168))
        d.line((0, y, 31, y), fill=(240, 240, 232))
        for x in range(4 + 8 * (k % 2), 32, 16):
            d.line((x, y, x, y + 6), fill=(172, 174, 174))
    return im


def ventanal():
    im = muro()
    d = ImageDraw.Draw(im)
    d.rectangle((9, 7, 22, 25), fill=(96, 84, 72))
    d.rectangle((11, 9, 20, 23), fill=(92, 140, 196))
    d.line((11, 9, 20, 9), fill=(176, 214, 244))
    d.line((15, 9, 15, 23), fill=(232, 232, 224), width=2)
    d.line((11, 16, 20, 16), fill=(232, 232, 224))
    d.rectangle((8, 26, 23, 27), fill=(250, 250, 244))
    return im


def tejado():
    im, d = _lienzo(32, 32, (44, 88, 160))
    for k, y in enumerate(range(0, 32, 8)):
        d.line((0, y, 31, y), fill=(92, 144, 208))
        d.line((0, y + 6, 31, y + 6), fill=(30, 58, 112))
        d.line((0, y + 7, 31, y + 7), fill=(24, 44, 88))
        for x in range(3 + 4 * (k % 2), 32, 8):
            d.line((x, y + 1, x, y + 5), fill=(32, 66, 124))
    return im


def portal():
    im = muro()
    d = ImageDraw.Draw(im)
    d.ellipse((3, 1, 28, 24), fill=(96, 84, 72))
    d.rectangle((3, 12, 28, 31), fill=(96, 84, 72))
    d.ellipse((5, 3, 26, 22), fill=(150, 98, 54))
    d.rectangle((5, 12, 26, 31), fill=(150, 98, 54))
    for x in (9, 13, 18, 22):
        d.line((x, 6, x, 31), fill=(110, 70, 40))
    d.line((15, 3, 15, 31), fill=(72, 46, 28), width=2)
    for x in (12, 19):
        d.rectangle((x, 19, x + 1, 21), fill=(240, 200, 80))
    return im


def _ancla(d, x, y, color):
    """Ancla de 14x18 con la esquina en (x, y)."""
    d.ellipse((x + 4, y, x + 9, y + 5), outline=color, width=2)
    d.rectangle((x + 6, y + 5, x + 7, y + 17), fill=color)
    d.rectangle((x + 3, y + 7, x + 10, y + 8), fill=color)
    d.line((x, y + 11, x + 3, y + 16), fill=color, width=2)
    d.line((x + 13, y + 11, x + 10, y + 16), fill=color, width=2)
    d.line((x + 3, y + 16, x + 10, y + 16), fill=color, width=2)


def escudo():
    im, d = _lienzo(32, 32)
    d.polygon([(3, 1), (28, 1), (28, 20), (16, 31), (15, 31), (3, 20)], fill=(232, 196, 90))
    d.polygon([(5, 3), (26, 3), (26, 19), (16, 28), (15, 28), (5, 19)], fill=(244, 244, 236))
    _ancla(d, 9, 6, (36, 66, 128))
    return im


def estandarte():
    im, d = _lienzo(16, 32)
    d.rectangle((0, 0, 15, 1), fill=(150, 100, 56))
    d.polygon([(1, 2), (14, 2), (14, 30), (8, 25), (7, 25), (1, 30)], fill=(244, 244, 236))
    d.line((1, 4, 14, 4), fill=(36, 66, 128))
    _ancla(d, 1, 6, (36, 66, 128))
    return im


def farol():
    im, d = _lienzo(16, 32)
    d.rectangle((7, 9, 8, 31), fill=(62, 66, 78))
    d.rectangle((4, 29, 11, 31), fill=(62, 66, 78))
    d.rectangle((4, 1, 11, 9), fill=(252, 220, 120), outline=(62, 66, 78))
    d.line((3, 1, 12, 1), fill=(62, 66, 78))
    d.rectangle((6, 3, 9, 7), fill=(255, 246, 200))
    return im


def banco():
    im, d = _lienzo(32, 16)
    for y in (2, 7):
        d.rectangle((1, y, 30, y + 3), fill=(176, 118, 62), outline=(96, 62, 34))
    for x in (3, 27):
        d.rectangle((x, 11, x + 2, 15), fill=(62, 66, 78))
    return im


def poste():
    im, d = _lienzo(8, 16)
    d.rectangle((1, 1, 6, 15), fill=(166, 114, 62), outline=(86, 54, 30))
    d.ellipse((1, 0, 6, 4), fill=(212, 166, 100), outline=(86, 54, 30))
    d.rectangle((1, 6, 6, 8), fill=(222, 206, 160))
    return im


def escalera():
    im, d = _lienzo(32, 32, (196, 196, 188))
    for y in range(0, 32, 8):
        d.rectangle((0, y, 31, y + 2), fill=(232, 232, 224))
        d.rectangle((0, y + 6, 31, y + 7), fill=(130, 132, 134))
    return im


def carpa():
    im, d = _lienzo(32, 32, (240, 236, 224))
    for x in range(0, 32, 8):
        d.rectangle((x, 0, x + 3, 31), fill=(204, 56, 52))
        d.line((x + 3, 0, x + 3, 31), fill=(150, 36, 40))
        d.line((x + 7, 0, x + 7, 31), fill=(196, 190, 176))
    return im


def pico_carpa():
    im, d = _lienzo(64, 32)
    for k in range(8):
        color = (204, 56, 52) if k % 2 == 0 else (240, 236, 224)
        d.polygon([(32, 4), (k * 8, 31), (k * 8 + 7, 31)], fill=color)
    d.line((32, 0, 32, 5), fill=(130, 90, 50))
    d.polygon([(33, 0), (40, 2), (33, 4)], fill=(252, 200, 60))
    return im


def tienda():
    im, d = _lienzo(32, 32)
    d.polygon([(16, 2), (31, 30), (0, 30)], fill=(228, 212, 170))
    d.polygon([(16, 2), (31, 30), (22, 30)], fill=(190, 170, 130))
    d.polygon([(16, 9), (21, 30), (11, 30)], fill=(92, 70, 48))
    d.line((16, 2, 0, 30), fill=(150, 128, 92))
    d.line((16, 2, 31, 30), fill=(126, 104, 72))
    d.line((16, 0, 16, 3), fill=(126, 84, 48))
    return im


def toldo():
    im, d = _lienzo(32, 16, (240, 236, 224))
    for x in range(0, 32, 8):
        d.rectangle((x, 0, x + 3, 11), fill=(204, 56, 52))
        d.ellipse((x, 9, x + 3, 15), fill=(204, 56, 52))
        d.ellipse((x + 4, 9, x + 7, 15), fill=(240, 236, 224))
    d.line((0, 0, 31, 0), fill=(126, 84, 48))
    return im


def balas():
    im, d = _lienzo(16, 16)
    for x, y in ((1, 9), (6, 9), (11, 9), (3, 5), (9, 5), (6, 1)):
        d.ellipse((x, y, x + 4, y + 5), fill=(52, 56, 68), outline=(22, 24, 32))
        d.point((x + 1, y + 2), fill=(150, 156, 170))
    return im


def roca():
    im, d = _lienzo(32, 32, (168, 116, 74))
    r = random.Random(11)
    for x in range(0, 32, 6):
        d.line((x, 0, x + r.choice((-1, 0, 1)), 31), fill=(112, 74, 48))
        d.line((x + 1, 0, x + 1 + r.choice((-1, 0, 1)), 31), fill=(204, 154, 104))
    for _ in range(18):
        x, y = r.randrange(32), r.randrange(32)
        d.line((x, y, x + r.randrange(2, 5), y), fill=(96, 62, 42))
    d.rectangle((0, 0, 31, 1), fill=(120, 184, 96))
    d.line((0, 2, 31, 2), fill=(86, 134, 70))
    return im


def casco_azul():
    im, d = _lienzo(32, 16, (38, 62, 104))
    d.rectangle((0, 0, 31, 2), fill=(232, 190, 96))
    d.line((0, 3, 31, 3), fill=(22, 36, 66))
    for y in (7, 11):
        d.line((0, y, 31, y), fill=(28, 46, 80))
        d.line((0, y + 1, 31, y + 1), fill=(62, 92, 140))
    for x in (7, 23):
        d.ellipse((x - 3, 5, x + 3, 11), fill=(232, 190, 96))
        d.ellipse((x - 2, 6, x + 2, 10), fill=(150, 204, 236))
    d.rectangle((0, 14, 31, 15), fill=(66, 44, 34))
    return im


def madera():
    im, d = _lienzo(32, 32, (176, 112, 66))
    for x in range(0, 32, 8):
        d.line((x, 0, x, 31), fill=(116, 70, 42))
        d.line((x + 1, 0, x + 1, 31), fill=(206, 144, 90))
    d.rectangle((0, 0, 31, 2), fill=(236, 214, 168))
    d.line((0, 3, 31, 3), fill=(104, 62, 38))
    d.rectangle((11, 9, 20, 22), fill=(236, 214, 168))
    d.rectangle((13, 11, 18, 20), fill=(250, 208, 110))
    d.line((15, 11, 15, 20), fill=(150, 100, 56))
    return im


def tejas():
    im, d = _lienzo(32, 32, (206, 102, 40))
    for k, y in enumerate(range(0, 32, 8)):
        d.line((0, y, 31, y), fill=(244, 152, 72))
        d.line((0, y + 7, 31, y + 7), fill=(122, 54, 26))
        for x in range(2 + 4 * (k % 2), 32, 8):
            d.arc((x, y, x + 7, y + 7), 0, 180, fill=(154, 70, 30))
    return im


def mesa():
    im, d = _lienzo(32, 24)
    for x in (1, 24):                                      # dos sillas
        d.rectangle((x, 4, x + 6, 16), fill=(136, 84, 48), outline=(64, 38, 24))
        d.rectangle((x + 1, 17, x + 2, 22), fill=(64, 38, 24))
        d.rectangle((x + 4, 17, x + 5, 22), fill=(64, 38, 24))
    d.rectangle((14, 14, 17, 22), fill=(92, 58, 36))
    d.ellipse((7, 7, 24, 17), fill=(244, 244, 236), outline=(96, 96, 104))
    d.ellipse((13, 9, 18, 12), fill=(222, 96, 60), outline=(96, 40, 30))
    return im


def rotulo():
    im, d = _lienzo(64, 24)
    d.rounded_rectangle((0, 2, 63, 21), 6, fill=(38, 62, 104), outline=(232, 190, 96), width=2)
    d.ellipse((12, 6, 27, 17), fill=(240, 196, 84), outline=(120, 80, 30))       # un cucharón
    d.line((25, 10, 52, 7), fill=(240, 196, 84), width=4)
    d.ellipse((15, 8, 23, 13), fill=(176, 120, 40))
    return im


def arrozal():
    im, d = _lienzo(16, 16, (86, 156, 158))
    d.rectangle((0, 0, 15, 1), fill=(150, 120, 70))
    d.rectangle((0, 0, 1, 15), fill=(150, 120, 70))
    for x in (4, 9, 13):
        for y in (5, 10, 14):
            d.line((x, y - 2, x, y), fill=(190, 224, 92))
            d.point((x - 1, y - 2), fill=(120, 184, 60))
            d.point((x + 1, y - 1), fill=(120, 184, 60))
    return im


def lapida():
    im, d = _lienzo(16, 24)
    d.rounded_rectangle((3, 2, 12, 20), 4, fill=(188, 190, 196), outline=(80, 82, 92))
    d.line((7, 6, 7, 13), fill=(96, 98, 108))
    d.line((5, 8, 9, 8), fill=(96, 98, 108))
    d.rectangle((1, 19, 14, 22), fill=(142, 144, 152), outline=(80, 82, 92))
    for x, c in ((2, (236, 120, 130)), (13, (248, 224, 96))):
        d.point((x, 18), fill=c)
        d.point((x, 17), fill=c)
    return im


def naranjo():
    im, d = _lienzo(32, 32)
    d.rectangle((14, 21, 17, 30), fill=(120, 80, 44), outline=(66, 44, 30))
    d.ellipse((2, 2, 29, 25), fill=(52, 128, 60), outline=(28, 72, 40))
    d.ellipse((6, 4, 22, 17), fill=(78, 160, 68))
    d.ellipse((9, 6, 17, 12), fill=(122, 190, 78))
    for x, y in ((7, 12), (14, 7), (21, 9), (11, 18), (19, 16), (24, 17), (15, 22)):
        d.ellipse((x, y, x + 4, y + 4), fill=(244, 150, 40), outline=(160, 82, 24))
        d.point((x + 1, y + 1), fill=(255, 214, 120))
    return im


def palmera():
    im, d = _lienzo(32, 64)
    for y in range(20, 62, 4):
        x = 15 + (y - 20) // 16
        d.rectangle((x - 2, y, x + 2, y + 3), fill=(168, 116, 66), outline=(96, 64, 36))
    hojas = ((15, 16, 1, 24), (15, 16, 31, 25), (15, 16, 3, 7), (15, 16, 29, 7), (15, 16, 16, 2))
    for x0, y0, x1, y1 in hojas:
        mx, my = (x0 + x1) // 2, min(y0, y1) - 3
        d.line((x0, y0, mx, my, x1, y1), fill=(34, 104, 52), width=6)
        d.line((x0, y0, mx, my, x1, y1), fill=(84, 172, 66), width=3)
    d.ellipse((12, 14, 17, 19), fill=(146, 100, 56), outline=(86, 56, 30))
    d.ellipse((16, 15, 21, 20), fill=(146, 100, 56), outline=(86, 56, 30))
    return im


def sillar():
    im, d = _lienzo(32, 16, (132, 160, 156))
    for k, y in enumerate((0, 8)):
        d.line((0, y, 31, y), fill=(176, 204, 196))
        d.line((0, y + 7, 31, y + 7), fill=(82, 108, 110))
        for x in ((0, 16) if k == 0 else (8, 24)):
            d.line((x, y + 1, x, y + 6), fill=(82, 108, 110))
    for x, y in ((5, 3), (22, 4), (13, 12), (28, 11)):
        d.point((x, y), fill=(104, 132, 132))
    return im


def alero():
    im, d = _lienzo(32, 32, (40, 112, 116))
    for x in range(0, 32, 8):
        d.line((x, 0, x, 31), fill=(22, 70, 78))
        d.line((x + 3, 0, x + 3, 31), fill=(76, 160, 156))
        d.line((x + 4, 0, x + 4, 31), fill=(60, 138, 138))
    for y in range(6, 32, 8):
        d.line((0, y, 31, y), fill=(28, 86, 92))
    d.rectangle((0, 29, 31, 31), fill=(232, 190, 96))
    return im


def olas():
    im, d = _lienzo(32, 24)
    d.rectangle((2, 1, 29, 20), fill=(34, 96, 110), outline=(232, 190, 96))
    for y in (6, 11, 16):
        d.line((6, y, 10, y - 2, 15, y, 20, y - 2, 25, y), fill=(236, 244, 240), width=2)
    return im


def escombro():
    im, d = _lienzo(32, 16)
    for x, y, w, h, c in ((1, 9, 9, 6, (150, 142, 132)), (8, 6, 8, 9, (182, 172, 158)), (17, 10, 7, 5, (150, 142, 132)),
                          (22, 8, 9, 7, (116, 108, 102))):
        d.rectangle((x, y, x + w, y + h), fill=c, outline=(70, 62, 58))
    d.line((3, 7, 20, 13), fill=(120, 80, 44), width=3)
    d.line((14, 3, 27, 12), fill=(146, 100, 56), width=2)
    return im


def ruina():
    im, d = _lienzo(32, 32, (214, 200, 176))
    d.polygon([(0, 0), (6, 0), (9, 7), (14, 3), (18, 11), (23, 6), (27, 9), (31, 0), (31, 0)], fill=NADA)
    for y in (13, 21, 28):
        d.line((0, y, 31, y), fill=(160, 144, 122))
    for x, y in ((7, 13), (22, 13), (14, 21), (27, 21), (4, 28), (19, 28)):
        d.line((x, y, x, y + 6), fill=(160, 144, 122))
    d.rectangle((12, 17, 19, 31), fill=(72, 56, 48), outline=(116, 80, 50))
    d.line((3, 15, 8, 26), fill=(130, 114, 96))
    return im


def _tabla():
    im, d = _lienzo(32, 16)
    d.rectangle((0, 1, 31, 14), fill=(150, 100, 56), outline=(84, 52, 30))
    d.rectangle((2, 3, 29, 12), fill=(236, 216, 170))
    return im, d


def letrero_espada():
    im, d = _tabla()
    d.line((9, 11, 21, 4), fill=(90, 100, 120), width=2)
    d.line((8, 8, 13, 13), fill=(184, 134, 54), width=2)
    d.line((23, 11, 11, 4), fill=(90, 100, 120), width=2)
    d.line((24, 8, 19, 13), fill=(184, 134, 54), width=2)
    return im


def letrero_jarra():
    im, d = _tabla()
    d.rectangle((11, 5, 18, 12), fill=(236, 172, 56), outline=(84, 52, 30))
    d.rectangle((11, 4, 18, 6), fill=(250, 248, 238))
    d.arc((16, 6, 23, 11), 270, 90, fill=(84, 52, 30), width=2)
    return im


def letrero_cocina():
    im, d = _tabla()
    d.line((10, 4, 10, 12), fill=(90, 100, 120))
    for x in (8, 10, 12):
        d.line((x, 4, x, 7), fill=(90, 100, 120))
    d.line((21, 4, 21, 12), fill=(90, 100, 120), width=2)
    d.ellipse((14, 5, 18, 10), fill=(204, 56, 52))
    return im


def campana():
    im, d = _lienzo(16, 16)
    d.rectangle((7, 0, 8, 3), fill=(84, 52, 30))
    d.polygon([(5, 3), (10, 3), (12, 11), (14, 13), (1, 13), (3, 11)], fill=(224, 176, 64), outline=(120, 80, 30))
    d.line((6, 5, 5, 10), fill=(250, 226, 140))
    d.rectangle((7, 14, 8, 15), fill=(84, 52, 30))
    return im


def rocaroja():
    im, d = _lienzo(32, 32, (104, 122, 112))
    r = random.Random(23)
    for y in range(0, 32, 8):
        for x in range(0, 32, 10):
            cx, cy = (x + r.randrange(-2, 3) + (5 if y % 16 else 0)) % 32, y + r.randrange(-1, 2)
            d.polygon([(cx, cy + 1), (cx + 4, cy), (cx + 8, cy + 2), (cx + 7, cy + 6), (cx + 2, cy + 6)],
                      fill=r.choice(((124, 146, 124), (114, 134, 120))), outline=(70, 86, 90))
            d.line((cx + 2, cy + 2, cx + 5, cy + 1), fill=(158, 180, 140))
    return im


def paredroja():
    im, d = _lienzo(32, 32, (82, 92, 110))
    r = random.Random(29)
    for x in range(0, 32, 4):
        x2 = x + r.choice((-1, 0, 1))
        d.line((x, 0, x2, 31), fill=(50, 58, 80))
        d.line((x + 1, 0, x2 + 1, 31), fill=(112, 124, 142))
    for _ in range(22):
        x, y = r.randrange(32), r.randrange(4, 30)
        d.line((x, y, x + r.randrange(2, 4), y), fill=(42, 48, 70))
    d.rectangle((0, 0, 31, 1), fill=(150, 176, 134))
    d.line((0, 2, 31, 2), fill=(50, 58, 80))
    return im


def cueva():
    im, d = _lienzo(64, 64)
    d.polygon([(2, 63), (5, 34), (14, 16), (32, 3), (50, 16), (59, 34), (62, 63)], fill=(50, 58, 80))
    d.polygon([(8, 63), (11, 36), (19, 21), (32, 10), (45, 21), (53, 36), (56, 63)], fill=(40, 40, 76))
    d.polygon([(14, 63), (17, 40), (24, 27), (32, 19), (40, 27), (47, 40), (50, 63)], fill=(22, 30, 62))
    d.polygon([(22, 63), (24, 46), (32, 34), (40, 46), (42, 63)], fill=(12, 16, 40))
    for y in (50, 55, 60):
        d.line((16, y, 30, y), fill=(52, 96, 160))
        d.line((36, y + 2, 48, y + 2), fill=(52, 96, 160))
    return im


def torbellino():
    im, d = _lienzo(64, 64)
    for k, (radio, color) in enumerate(((30, (150, 200, 248)), (23, (204, 232, 255)), (16, (150, 200, 248)),
                                        (9, (236, 248, 255)))):
        for ini in (20 + 37 * k, 200 + 37 * k):
            d.arc((32 - radio, 32 - radio, 32 + radio, 32 + radio), ini, ini + 130, fill=color, width=3)
    d.ellipse((28, 28, 36, 36), fill=(236, 248, 255))
    return im


def corriente():
    im, d = _lienzo(32, 32)
    r = random.Random(31)
    for x in (4, 13, 21, 28):
        y = r.randrange(32)
        for k in range(12):
            d.point((x, (y + k) % 32), fill=(204, 232, 255) if k < 8 else (150, 200, 248))
    return im


def laboon():
    """La ballena de la lámina del usuario, pasada a píxeles de juego: 16 colores y línea limpia."""
    import numpy as np
    import munecos
    lam = Image.open(os.path.join(munecos.LAMINAS, "cabos_laboon.webp")).convert("RGB")
    rec = munecos.limpiar(munecos.L.recortar(lam, (0, 0) + lam.size, None, tolerancia=14, desde_borde=True, huecos=False))
    a = np.array(rec)
    q = Image.fromarray(a[..., :3]).quantize(14, method=Image.MEDIANCUT, dither=Image.NONE)
    pal = np.array(q.getpalette()[:42], np.uint8).reshape(-1, 3)
    idx = np.where(a[..., 3] > 0, np.array(q) + 1, 0).astype(np.uint8)
    mini = munecos._reducir(idx, 124 / max(a.shape[:2]), pal.mean(axis=1) < 70, len(pal))
    im = Image.new("RGB", (128, 128), NADA)
    ox, oy = (128 - mini.shape[1]) // 2, 127 - mini.shape[0]          # la fila de abajo, libre
    for y, x in zip(*np.nonzero(mini)):
        im.putpixel((ox + int(x), oy + int(y)), tuple(int(v) for v in pal[mini[y, x] - 1]))
    return im


def _cuarto_laboon(i, j):
    return lambda: laboon().crop((64 * i, 64 * j, 64 * i + 64, 64 * j + 64))


# ---------------- Grand Line: Whiskey Peak ----------------
def pico_cactus():
    """Una montaña con forma de cactus, con su cruz en lo alto."""
    im, d = _lienzo(64, 64)
    borde, verde, claro, oscuro = (36, 78, 44), (76, 150, 72), (122, 192, 98), (52, 114, 58)
    for caja, r in (((20, 14, 43, 66), 11), ((6, 28, 17, 48), 5), ((12, 40, 24, 49), 4),
                    ((47, 22, 58, 42), 5), ((40, 34, 52, 43), 4)):
        d.rounded_rectangle(caja, radius=r, fill=verde, outline=borde)
    d.rectangle((13, 41, 22, 47), fill=verde)
    d.rectangle((41, 35, 50, 41), fill=verde)
    for x, y0, y1 in ((25, 20, 63), (38, 18, 63), (9, 32, 45), (50, 26, 39)):
        d.line((x, y0, x, y1), fill=oscuro)
        d.line((x - 2, y0 + 2, x - 2, y1), fill=claro)
    d.line((31, 17, 31, 63), fill=claro, width=2)
    r = random.Random(3)
    for _ in range(40):
        x, y = r.randrange(22, 42), r.randrange(18, 62)
        d.point((x, y), fill=(214, 232, 164))
    d.rectangle((30, 1, 33, 15), fill=(170, 150, 122), outline=(92, 76, 60))
    d.rectangle((25, 4, 38, 7), fill=(170, 150, 122), outline=(92, 76, 60))
    d.rectangle((31, 5, 32, 6), fill=(170, 150, 122))
    return im


def cactus():
    im, d = _lienzo(32, 32)
    borde, verde, claro = (36, 78, 44), (76, 150, 72), (128, 196, 100)
    d.rounded_rectangle((12, 4, 20, 31), radius=4, fill=verde, outline=borde)
    d.rounded_rectangle((3, 10, 9, 21), radius=3, fill=verde, outline=borde)
    d.rectangle((6, 17, 13, 21), fill=verde, outline=borde)
    d.rounded_rectangle((23, 7, 29, 18), radius=3, fill=verde, outline=borde)
    d.rectangle((19, 14, 26, 18), fill=verde, outline=borde)
    for x, y0, y1 in ((14, 7, 29), (5, 12, 18), (25, 9, 15)):
        d.line((x, y0, x, y1), fill=claro)
    d.ellipse((14, 1, 18, 5), fill=(236, 120, 150), outline=(150, 60, 92))
    return im


def cascada():
    im, d = _lienzo(32, 32, (80, 150, 224))
    r = random.Random(9)
    for x in range(1, 32, 3):
        y = r.randrange(8)
        while y < 32:
            largo = r.randrange(5, 11)
            d.line((x, y, x, min(31, y + largo)), fill=(198, 230, 255) if x % 2 else (132, 190, 244), width=1)
            y += largo + r.randrange(3, 7)
    d.rectangle((0, 0, 31, 1), fill=(232, 248, 255))
    for x in range(0, 32, 5):
        d.ellipse((x - 2, 27, x + 4, 33), fill=(232, 248, 255))
    return im


def grua():
    im, d = _lienzo(32, 64)
    madera, clara, borde = (150, 100, 56), (192, 140, 84), (82, 52, 30)
    d.rectangle((4, 6, 9, 63), fill=madera, outline=borde)
    d.line((6, 8, 6, 62), fill=clara)
    d.rectangle((4, 4, 30, 9), fill=madera, outline=borde)
    d.line((6, 6, 28, 6), fill=clara)
    d.line((9, 24, 22, 9), fill=borde, width=3)
    d.line((27, 9, 27, 34), fill=(96, 96, 108))
    d.rectangle((20, 34, 31, 46), fill=(172, 122, 66), outline=(92, 62, 34))
    d.line((21, 35, 30, 45), fill=(212, 164, 96))
    return im


def verja():
    """La verja de hierro del cementerio (transparente entre los barrotes)."""
    im, d = _lienzo(16, 16)
    for x in (2, 7, 12):
        d.line((x, 2, x, 15), fill=(52, 54, 66), width=2)
        d.point((x, 1), fill=(150, 154, 170))
    d.rectangle((0, 5, 15, 6), fill=(72, 76, 90))
    d.rectangle((0, 13, 15, 14), fill=(72, 76, 90))
    return im


DIBUJOS = {"op_casco": casco, "op_vela": vela, "op_palo": palo, "op_caja": caja, "op_barril": barril,
           "op_canon": canon, "op_reja": reja, "op_bandera": bandera,
           "op_muro": muro, "op_ventanal": ventanal, "op_tejado": tejado, "op_portal": portal,
           "op_escudo": escudo, "op_estandarte": estandarte, "op_farol": farol, "op_banco": banco,
           "op_poste": poste, "op_escalera": escalera, "op_carpa": carpa, "op_pico": pico_carpa,
           "op_tienda": tienda, "op_toldo": toldo, "op_balas": balas, "op_roca": roca,
           "op_casco_azul": casco_azul, "op_madera": madera, "op_tejas": tejas, "op_mesa": mesa, "op_rotulo": rotulo,
           "op_arrozal": arrozal, "op_lapida": lapida, "op_naranjo": naranjo, "op_palmera": palmera, "op_sillar": sillar,
           "op_alero": alero, "op_olas": olas, "op_escombro": escombro, "op_ruina": ruina,
           "op_espada": letrero_espada, "op_jarra": letrero_jarra, "op_cocina": letrero_cocina, "op_campana": campana,
           "op_rocaroja": rocaroja, "op_paredroja": paredroja, "op_cueva": cueva, "op_torbellino": torbellino,
           "op_corriente": corriente,
           "op_ballena00": _cuarto_laboon(0, 0), "op_ballena10": _cuarto_laboon(1, 0),
           "op_ballena01": _cuarto_laboon(0, 1), "op_ballena11": _cuarto_laboon(1, 1),
           "op_picocactus": pico_cactus, "op_cactus": cactus, "op_cascada": cascada, "op_grua": grua,
           "op_verja": verja}


# las piezas del barco de Alvida, recortadas de la lámina por barco_recortar.py ("a_" + nombre)
_BARCO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "heartgold", "barco")
for _archivo in sorted(os.listdir(_BARCO)):
    DIBUJOS["a_" + _archivo[:-4]] = (lambda ruta: lambda: Image.open(ruta).convert("RGB"))(os.path.join(_BARCO, _archivo))


def _bgr555(c):
    return (c[0] >> 3) | ((c[1] >> 3) << 5) | ((c[2] >> 3) << 10)


def textura(im):
    """(parámetro, extra, datos), (bandera, paleta) en formato de 16 colores."""
    w, h = im.size
    pix = [im.getpixel((x, y)) for y in range(h) for x in range(w)]
    transp = NADA in pix
    cols = ([NADA] if transp else []) + sorted(set(pix) - {NADA})
    assert len(cols) <= 16, "demasiados colores: %d" % len(cols)
    idx = [cols.index(p) for p in pix]
    datos = bytes(idx[i] | (idx[i + 1] << 4) for i in range(0, len(idx), 2))
    tam = lambda v: v.bit_length() - 4                              # 8 -> 0, 16 -> 1, 32 -> 2, 64 -> 3
    param = (tam(w) << 20) | (tam(h) << 23) | (3 << 26) | ((1 << 29) if transp else 0)
    extra = 0x80008000 | w | (h << 11)
    pal = b"".join(struct.pack("<H", _bgr555(c)) for c in cols)
    pal += b"\0" * (32 - len(pal))
    return (param, extra, datos), (0, pal)


def anadir(destino_btx):
    """Añade nuestras texturas a un BTX0 del juego y devuelve el nuevo."""
    tex, plt = nsbmd.texturas(destino_btx, nsbmd.u32(destino_btx, 16))
    for nombre, dibujo in DIBUJOS.items():
        tex[nombre], plt[nombre + "_pl"] = textura(dibujo())
    return nsbmd.btx_escribir(tex, plt)


def materiales(modelo_mat):
    """Materiales para las texturas propias, a partir de uno del juego."""
    out = {}
    for nombre, dibujo in DIBUJOS.items():
        w, h = dibujo().size
        bloque = bytearray(modelo_mat["bloque"])
        param = struct.unpack_from("<I", bloque, 20)[0] | (3 << 16)      # se repite en los dos sentidos
        struct.pack_into("<I", bloque, 20, param)
        struct.pack_into("<HH", bloque, 32, w, h)
        struct.pack_into("<ii", bloque, 36, 4096, 4096)
        out[nombre] = dict(mat="m_" + nombre, tex=nombre, plt=nombre + "_pl", bloque=bytes(bloque))
    return out
