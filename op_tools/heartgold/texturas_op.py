#!/usr/bin/env python3
"""Texturas propias de One-Piecemon para los mapas 3D (dibujadas aquí, píxel a píxel).

Se añaden al juego de texturas del exterior (files/a/0/4/4, el 2) en formato de 16 colores.
Los materiales se copian de uno del juego del que solo cambian el tamaño y la repetición.
"""
import os
import random
import struct

import numpy as np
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
    _sin_recuadro(im)
    return im


def _sin_recuadro(im):
    """La lámina trae un recuadro y su raya asomaba por los lados de la ballena: en las filas donde
    aparece, la silueta vuelve a ir de la fila de encima a la de debajo."""
    def extremos(y):
        xs = [x for x in range(im.width) if im.getpixel((x, y)) != NADA]
        return (xs[0], xs[-1]) if xs else (0, -1)

    anchos = [b - a + 1 for a, b in (extremos(y) for y in range(im.height // 2))]
    malas = [y for y in range(1, len(anchos) - 6) if anchos[y - 1] and anchos[y] > anchos[y - 1] + 30]
    if not malas:
        return
    y0 = malas[0]
    y1 = next(y for y in range(y0 + 1, len(anchos)) if anchos[y] < anchos[y0] - 30)
    (a0, b0), (a1, b1) = extremos(y0 - 1), extremos(y1)
    for y in range(y0, y1):
        k = (y - y0 + 1) / (y1 - y0 + 1)
        desde, hasta = a0 + (a1 - a0) * k, b0 + (b1 - b0) * k
        for x in range(im.width):
            if not desde <= x <= hasta:
                im.putpixel((x, y), NADA)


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


# ---- Little Garden ----
HUESO, H_LUZ, H_SOMBRA, H_BORDE = (228, 216, 184), (248, 242, 220), (190, 174, 140), (104, 90, 70)


def volcan():
    """Un volcán con su boca de lava y la columna de humo."""
    im, d = _lienzo(64, 64)
    d.polygon([(0, 63), (22, 24), (26, 22), (38, 22), (42, 24), (63, 63)], fill=(112, 78, 62), outline=(58, 40, 34))
    d.polygon([(32, 23), (42, 25), (62, 63), (40, 63)], fill=(84, 58, 50))
    d.line((24, 28, 8, 58), fill=(146, 104, 80), width=2)
    d.ellipse((24, 20, 40, 26), fill=(240, 128, 40), outline=(140, 52, 24))
    for puntos in (((29, 24), (27, 33), (22, 40), (21, 50)), ((35, 24), (37, 31), (35, 38), (41, 46))):
        d.line(puntos, fill=(240, 128, 40), width=3)
        d.line(puntos, fill=(252, 216, 84), width=1)
    for x, y, r in ((31, 16, 6), (37, 10, 7), (31, 5, 5), (43, 5, 5)):
        d.ellipse((x - r, y - r, x + r, y + r), fill=(206, 202, 208), outline=(142, 138, 150))
    for x, y, r in ((30, 14, 3), (36, 8, 3)):
        d.ellipse((x - r, y - r, x + r, y + r), fill=(236, 234, 238))
    d.line((0, 63, 63, 63), fill=NADA)       # que no asome por arriba al repetirse
    return im


def craneo():
    """El cráneo gigante con cuernos que guarda el campamento de Dorry: la boca es una cueva."""
    im, d = _lienzo(64, 64)
    for s in (1, -1):
        x = lambda v: v if s == 1 else 63 - v
        d.polygon([(x(17), 18), (x(6), 14), (x(1), 3), (x(9), 8), (x(19), 8)], fill=HUESO, outline=H_BORDE)
        d.line((x(7), 8, x(13), 16), fill=(150, 106, 62), width=3)
    d.ellipse((12, 6, 51, 46), fill=HUESO, outline=H_BORDE)
    d.rectangle((17, 36, 46, 63), fill=HUESO, outline=H_BORDE)
    d.arc((15, 9, 42, 36), 180, 280, fill=H_LUZ, width=3)
    for x in (18, 35):
        d.ellipse((x, 22, x + 10, 33), fill=(56, 42, 38), outline=H_BORDE)
    d.polygon([(32, 33), (28, 40), (36, 40)], fill=(56, 42, 38))
    d.rounded_rectangle((22, 45, 41, 70), 8, fill=(46, 34, 32), outline=H_BORDE)
    for x in range(23, 41, 4):
        d.polygon([(x, 46), (x + 3, 46), (x + 1, 50)], fill=H_LUZ)
    for x, y in ((15, 40), (46, 34), (40, 10), (20, 12), (49, 56)):
        d.ellipse((x - 3, y - 2, x + 3, y + 3), fill=(92, 148, 66))
    d.line((0, 63, 63, 63), fill=NADA)
    return im


def _calavera_de_perfil(d, x, y, cuernos):
    d.ellipse((x, y, x + 20, y + 16), fill=HUESO, outline=H_BORDE)
    d.polygon([(x + 2, y + 6), (x - 12, y + 12), (x - 11, y + 18), (x + 8, y + 17)], fill=HUESO, outline=H_BORDE)
    d.ellipse((x + 6, y + 4, x + 11, y + 9), fill=(56, 42, 38))
    for k in range(-9, 8, 4):
        d.polygon([(x + k, y + 16), (x + k + 3, y + 16), (x + k + 1, y + 20)], fill=H_LUZ, outline=H_BORDE)
    if cuernos:
        d.polygon([(x + 12, y + 2), (x + 2, y - 10), (x + 17, y)], fill=H_LUZ, outline=H_BORDE)
        d.polygon([(x + 17, y + 3), (x + 12, y - 8), (x + 20, y + 6)], fill=H_SOMBRA, outline=H_BORDE)
        d.pieslice((x + 10, y - 8, x + 28, y + 14), 250, 30, fill=H_SOMBRA, outline=H_BORDE)


def _esqueleto(cuernos):
    """Un esqueleto de dinosaurio tumbado, de perfil: cráneo, espinazo y costillas."""
    im, d = _lienzo(64, 32)
    d.line((24, 14, 36, 9, 52, 14, 62, 24), fill=H_BORDE, width=4)
    d.line((24, 14, 36, 9, 52, 14, 62, 24), fill=HUESO, width=2)
    for k, x in enumerate(range(28, 54, 5)):
        alto = 27 - abs(k - 2) * 2
        d.arc((x - 5, 9, x + 4, alto + 4), 300, 90, fill=H_BORDE, width=3)
        d.arc((x - 5, 9, x + 3, alto + 3), 300, 90, fill=HUESO, width=1)
    for x in (34, 50):
        d.line((x, 14, x - 3, 30), fill=H_BORDE, width=4)
        d.line((x, 14, x - 3, 30), fill=HUESO, width=2)
    _calavera_de_perfil(d, 14, 8 if cuernos else 6, cuernos)
    return im


def fosil_norte():
    return _esqueleto(True)


def fosil_sur():
    return _esqueleto(False)


def costilla():
    """Un colmillo (o costilla) enorme clavado en el suelo, curvado."""
    im, d = _lienzo(32, 64)
    d.arc((8, 4, 56, 118), 180, 272, fill=H_BORDE, width=9)
    d.arc((9, 5, 55, 117), 181, 270, fill=HUESO, width=7)
    d.arc((10, 6, 54, 116), 185, 250, fill=H_LUZ, width=2)
    d.ellipse((2, 56, 18, 63), fill=(112, 104, 100), outline=(66, 60, 60))
    for x, y in ((12, 40), (18, 22)):
        d.ellipse((x - 2, y - 2, x + 3, y + 3), fill=(92, 148, 66))
    return im


def costilla_b():
    return costilla().transpose(Image.FLIP_LEFT_RIGHT)


def hueso():
    """El fémur gigante apoyado en las rocas."""
    im, d = _lienzo(64, 32)
    d.line((10, 24, 54, 8), fill=H_BORDE, width=11)
    for x, y in ((8, 21), (12, 27), (52, 5), (57, 11)):
        d.ellipse((x - 6, y - 5, x + 6, y + 5), fill=HUESO, outline=H_BORDE)
    d.line((10, 24, 54, 8), fill=HUESO, width=8)
    d.line((14, 20, 48, 8), fill=H_LUZ, width=2)
    return im


def cera():
    """Columnas de cera con sus goterones y su mecha."""
    im, d = _lienzo(32, 32)
    for x0, x1, y0 in ((2, 11, 11), (12, 23, 3), (24, 30, 16)):
        d.rounded_rectangle((x0, y0, x1, 31), 3, fill=(236, 232, 244), outline=(128, 120, 154))
        d.line((x0 + 2, y0 + 3, x0 + 2, 29), fill=(255, 255, 255))
        d.line((x1 - 2, y0 + 3, x1 - 2, 29), fill=(196, 190, 214))
        for k, gx in enumerate(range(x0 + 2, x1 - 1, 3)):
            d.line((gx, y0, gx, y0 + 4 + (k % 2) * 4), fill=(255, 255, 255), width=2)
        m = (x0 + x1) // 2
        d.line((m, y0 - 1, m, y0), fill=(70, 54, 48))
        d.polygon([(m - 1, y0 - 2), (m, y0 - 6), (m + 2, y0 - 3)], fill=(252, 176, 52))
    return im


def pedestal():
    """El pedestal redondo de cera del claro del duelo."""
    im, d = _lienzo(64, 32)
    for x0, y0, x1, y1, c in ((2, 20, 61, 31, (150, 146, 156)), (8, 14, 55, 24, (174, 170, 180))):
        d.rounded_rectangle((x0, y0, x1, y1), 4, fill=c, outline=(84, 80, 96))
    d.rounded_rectangle((16, 4, 47, 18), 5, fill=(236, 232, 244), outline=(128, 120, 154))
    d.ellipse((16, 1, 47, 9), fill=(255, 255, 255), outline=(128, 120, 154))
    d.ellipse((24, 3, 39, 7), fill=(196, 190, 214))
    for k, x in enumerate(range(19, 46, 5)):
        d.line((x, 8, x, 12 + (k % 2) * 4), fill=(255, 255, 255), width=2)
    return im


def tienda_lila():
    """La carpa lila del campamento de cera."""
    im, d = _lienzo(64, 32)
    d.polygon([(32, 1), (62, 14), (56, 31), (8, 31), (2, 14)], fill=(168, 130, 200), outline=(84, 56, 112))
    for k in range(0, 56, 14):
        d.polygon([(32, 1), (6 + k, 14), (13 + k, 14)], fill=(236, 228, 244))
    for k in range(2, 60, 8):
        d.polygon([(k, 13), (k + 7, 13), (k + 3, 18)], fill=(236, 228, 244), outline=(84, 56, 112))
    d.polygon([(32, 14), (23, 31), (41, 31)], fill=(70, 48, 96))
    return im


def empalizada():
    im, d = _lienzo(16, 24)
    for x in (1, 9):
        d.polygon([(x, 23), (x, 6), (x + 3, 1), (x + 6, 6), (x + 6, 23)], fill=(150, 102, 60), outline=(82, 52, 32))
        d.line((x + 2, 7, x + 2, 22), fill=(190, 140, 88))
    d.rectangle((0, 12, 15, 14), fill=(112, 76, 46))
    return im


def tocon():
    im, d = _lienzo(16, 16)
    d.rectangle((3, 6, 12, 14), fill=(134, 92, 54), outline=(76, 50, 30))
    d.ellipse((3, 2, 12, 9), fill=(212, 170, 112), outline=(76, 50, 30))
    d.ellipse((6, 4, 9, 7), outline=(150, 106, 62))
    return im


def hoguera():
    im, d = _lienzo(32, 32)
    for x, y in ((4, 23), (9, 27), (16, 28), (23, 27), (27, 23)):
        d.ellipse((x - 4, y - 3, x + 3, y + 3), fill=(150, 146, 150), outline=(76, 72, 82))
    d.line((8, 27, 23, 19), fill=(96, 62, 36), width=4)
    d.line((8, 19, 23, 27), fill=(120, 80, 44), width=4)
    d.polygon([(10, 23), (9, 14), (13, 17), (16, 4), (20, 14), (23, 11), (22, 23)], fill=(240, 112, 36),
              outline=(150, 48, 20))
    d.polygon([(13, 22), (13, 17), (16, 12), (19, 18), (19, 22)], fill=(252, 208, 68))
    return im


def arco():
    """El arco de piedra cubierto de musgo de las ruinas."""
    im, d = _lienzo(64, 64)
    piedra, luz, borde = (148, 148, 158), (184, 186, 196), (72, 72, 86)
    for x0 in (6, 44):
        for y in range(20, 60, 10):
            d.rectangle((x0, y, x0 + 13, y + 9), fill=piedra, outline=borde)
            d.line((x0 + 2, y + 2, x0 + 11, y + 2), fill=luz)
        d.rectangle((x0 - 2, 58, x0 + 15, 63), fill=piedra, outline=borde)
    d.pieslice((2, 2, 61, 48), 180, 360, fill=piedra, outline=borde)
    d.pieslice((18, 14, 45, 42), 180, 360, fill=NADA, outline=borde)
    d.rectangle((19, 28, 44, 33), fill=NADA)
    for a in (210, 240, 300, 330):
        import math
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        d.line((32 + 14 * c, 28 + 14 * s, 32 + 29 * c, 25 + 23 * s), fill=borde)
    for x, y in ((12, 22), (26, 5), (33, 4), (50, 20), (8, 44), (54, 38), (46, 10)):
        d.ellipse((x - 4, y - 2, x + 4, y + 3), fill=(92, 148, 66))
        d.point((x - 1, y - 1), fill=(150, 196, 96))
    return im


def estandarte_azul():
    im, d = _lienzo(16, 32)
    d.line((8, 0, 8, 31), fill=(112, 76, 46), width=2)
    d.rectangle((2, 3, 14, 21), fill=(48, 92, 168), outline=(24, 44, 92))
    d.line((3, 14, 6, 8, 8, 13, 11, 8, 13, 14), fill=(236, 240, 248), width=2)
    return im


def estandarte_rojo():
    im, d = _lienzo(16, 32)
    d.line((8, 0, 8, 31), fill=(112, 76, 46), width=2)
    d.rectangle((2, 3, 14, 21), fill=(176, 56, 52), outline=(96, 28, 30))
    d.line((3, 14, 6, 8, 8, 13, 11, 8, 13, 14), fill=(244, 228, 200), width=2)
    return im


def helecho():
    im, d = _lienzo(32, 24)
    for x1, y1 in ((2, 12), (7, 4), (16, 1), (25, 4), (30, 12), (4, 20), (28, 20)):
        mx, my = (16 + x1) // 2, min(23, y1) - 3
        d.line((16, 23, mx, my, x1, y1), fill=(30, 100, 52), width=5)
        d.line((16, 23, mx, my, x1, y1), fill=(96, 178, 72), width=2)
    return im


# ---- Isla de Drum ----
def _motas(im, d, colores, n, semilla, w=32, h=32):
    r = random.Random(semilla)
    for color in colores:
        for _ in range(n):
            x, y = r.randrange(w), r.randrange(h)
            d.point((x, y), fill=color)
            d.point(((x + 1) % w, y), fill=color)


def nieve():
    im, d = _lienzo(32, 32, (232, 240, 250))
    _motas(im, d, ((214, 226, 244), (248, 250, 255)), 18, 3)
    _motas(im, d, ((196, 212, 238),), 5, 4)
    return im


def nieve_pisada():
    im, d = _lienzo(32, 32, (200, 210, 228))
    _motas(im, d, ((182, 194, 216), (214, 224, 240)), 24, 5)
    for x, y in ((5, 6), (13, 11), (22, 20), (28, 27), (9, 24)):      # huellas
        d.rectangle((x, y, x + 2, y + 1), fill=(168, 180, 204))
    return im


def hielo():
    im, d = _lienzo(32, 32, (164, 208, 236))
    _motas(im, d, ((182, 222, 244),), 16, 7)
    for tramo in ((2, 4, 12, 10, 15, 18), (20, 2, 18, 12, 28, 17), (8, 22, 16, 28, 24, 26)):
        d.line(tramo, fill=(212, 238, 252))
        d.line(tuple(v + 1 for v in tramo), fill=(132, 178, 214))
    return im


def pared_nieve():
    im, d = _lienzo(32, 32, (124, 138, 172))
    for x, w in ((1, 5), (9, 4), (17, 6), (26, 4)):
        d.polygon([(x, 6), (x + w, 6), (x + w - 1, 31), (x + 1, 31)], fill=(146, 162, 196))
        d.line((x + w, 6, x + w - 1, 31), fill=(94, 106, 140))
    for y in (15, 24):
        d.line((0, y, 31, y + 1), fill=(104, 116, 150))
    d.rectangle((0, 0, 31, 4), fill=(236, 244, 252))            # el manto de nieve de arriba
    for x in range(0, 32, 8):
        d.polygon([(x, 5), (x + 7, 5), (x + 3, 9)], fill=(236, 244, 252))
        d.line((x + 1, 6, x + 3, 9), fill=(200, 214, 240))
    return im


def pino():
    im, d = _lienzo(32, 64)
    d.rectangle((13, 54, 18, 63), fill=(104, 70, 52))
    d.rectangle((13, 54, 14, 63), fill=(74, 48, 38))
    for k, (y0, y1, ancho) in enumerate(((34, 57, 15), (22, 44, 13), (11, 31, 10), (1, 18, 7))):
        d.polygon([(16, y0), (16 - ancho, y1), (16 + ancho, y1)], fill=(38, 96, 88), outline=(20, 52, 58))
        d.polygon([(16, y0), (16 - ancho + 4, y1 - 8), (15, y1 - 5), (16 + ancho - 4, y1 - 9)], fill=(236, 244, 252))
        d.line((16 - ancho + 4, y1 - 8, 15, y1 - 5), fill=(186, 204, 232))
        for x in range(16 - ancho + 2, 16 + ancho - 1, 6):
            d.line((x, y1 - 1, x + 2, y1 - 1), fill=(236, 244, 252))
    return im


def arbol_seco(nieve=True):
    im, d = _lienzo(32, 64)
    c, o = (112, 82, 68), (72, 50, 44)
    d.polygon([(13, 63), (15, 20), (18, 20), (20, 63)], fill=c, outline=o)
    for x0, y0, x1, y1 in ((15, 36, 3, 22), (18, 30, 29, 14), (16, 22, 9, 4), (17, 20, 22, 2), (4, 23, 2, 14),
                           (28, 15, 30, 6), (10, 8, 4, 6), (18, 44, 28, 34)):
        d.line((x0, y0, x1, y1), fill=o, width=3)
        d.line((x0, y0, x1, y1), fill=c)
        if nieve:
            d.line((x1 - 1, y1 - 1, x1 + 1, y1 - 1), fill=(236, 244, 252))
    if nieve:
        d.ellipse((8, 58, 25, 63), fill=(236, 244, 252))
    return im


def arbol_del_desierto():
    return arbol_seco(nieve=False)


def _choza(techo, sombra):
    """Casa redonda de piedra con cúpula nevada."""
    def dibuja():
        im, d = _lienzo(64, 64)
        d.rectangle((6, 30, 57, 61), fill=(176, 168, 164), outline=(70, 62, 66))
        for k, y in enumerate(range(36, 62, 8)):
            d.line((7, y, 56, y), fill=(132, 124, 126))
            for x in range(10 + 6 * (k % 2), 56, 12):
                d.line((x, y - 5, x, y - 1), fill=(132, 124, 126))
        d.rectangle((48, 31, 56, 60), fill=(150, 142, 142))
        d.pieslice((2, 4, 61, 62), 180, 360, fill=techo, outline=(50, 40, 56))
        d.arc((12, 12, 51, 56), 190, 350, fill=sombra, width=2)
        d.pieslice((12, 3, 51, 36), 180, 360, fill=(240, 246, 255))
        for x in (12, 20, 30, 40):
            d.ellipse((x, 16, x + 11, 23), fill=(240, 246, 255))
        for x in range(4, 58, 9):
            d.ellipse((x, 30, x + 8, 36), fill=(240, 246, 255))
        d.rectangle((26, 42, 38, 61), fill=(120, 80, 52), outline=(70, 46, 34))
        d.pieslice((26, 36, 38, 48), 180, 360, fill=(120, 80, 52), outline=(70, 46, 34))
        d.point((35, 52), fill=(244, 204, 90))
        for x in (11, 44):
            d.rectangle((x, 43, x + 9, 51), fill=(250, 210, 110), outline=(70, 46, 34))
            d.line((x + 4, 43, x + 4, 51), fill=(70, 46, 34))
        d.ellipse((0, 58, 14, 66), fill=(232, 240, 250))
        d.ellipse((50, 58, 64, 66), fill=(232, 240, 250))
        return im
    return dibuja


def cuernos_grandes():
    im, d = _lienzo(64, 32)
    c, o, s = (232, 220, 190), (92, 70, 54), (186, 168, 134)
    for s_, x in ((1, 26), (-1, 38)):
        pts = [(x, 28), (x - s_ * 10, 26), (x - s_ * 19, 18), (x - s_ * 24, 2), (x - s_ * 17, 13),
               (x - s_ * 8, 19), (x, 20)]
        d.polygon(pts, fill=c, outline=o)
        d.line((x - s_ * 2, 26, x - s_ * 11, 24, x - s_ * 19, 16), fill=s, width=2)
    d.rectangle((25, 20, 39, 31), fill=(120, 80, 52), outline=o)
    return im


def cabana_nevada():
    im, d = _lienzo(64, 64)
    d.rectangle((8, 32, 55, 61), fill=(150, 100, 64), outline=(64, 40, 30))
    for y in (39, 46, 53):
        d.line((9, y, 54, y), fill=(108, 70, 48))
    d.polygon([(2, 34), (32, 8), (61, 34)], fill=(122, 66, 58), outline=(60, 30, 30))
    d.polygon([(32, 6), (8, 27), (14, 29), (32, 15), (50, 29), (56, 27)], fill=(240, 246, 255))
    d.rectangle((44, 8, 51, 22), fill=(130, 126, 134), outline=(60, 56, 66))
    d.ellipse((43, 5, 53, 11), fill=(240, 246, 255))
    d.rectangle((27, 43, 38, 61), fill=(92, 60, 40), outline=(48, 30, 22))
    d.point((35, 53), fill=(244, 204, 90))
    for x in (13, 43):
        d.rectangle((x, 42, x + 8, 50), fill=(250, 214, 120), outline=(64, 40, 30))
        d.line((x + 4, 42, x + 4, 50), fill=(64, 40, 30))
    d.ellipse((2, 56, 18, 66), fill=(232, 240, 250))
    d.ellipse((46, 56, 62, 66), fill=(232, 240, 250))
    return im


def cruz_roja():
    im, d = _lienzo(16, 16)
    d.ellipse((0, 0, 15, 15), fill=(244, 246, 250), outline=(70, 76, 96))
    d.rectangle((6, 3, 9, 12), fill=(212, 56, 64))
    d.rectangle((3, 6, 12, 9), fill=(212, 56, 64))
    return im


def estandarte_copo():
    im, d = _lienzo(16, 32)
    d.rectangle((1, 0, 14, 1), fill=(196, 152, 76))
    d.polygon([(2, 2), (13, 2), (13, 30), (8, 24), (7, 24), (2, 30)], fill=(52, 90, 168), outline=(26, 44, 92))
    for x0, y0, x1, y1 in ((8, 6, 8, 18), (3, 12, 13, 12), (4, 8, 12, 16), (12, 8, 4, 16)):
        d.line((x0, y0, x1, y1), fill=(232, 242, 255))
    return im


def cascada_helada():
    im, d = _lienzo(32, 64, (176, 216, 240))
    for x, w, c in ((1, 4, (212, 238, 252)), (8, 3, (140, 188, 224)), (13, 5, (230, 246, 255)),
                    (21, 4, (140, 188, 224)), (26, 4, (212, 238, 252))):
        d.rectangle((x, 0, x + w, 63), fill=c)
        for y in range(50, 63, 4):
            d.polygon([(x, y), (x + w, y), (x + w // 2, y + 9)], fill=c)
    d.rectangle((0, 0, 31, 3), fill=(244, 250, 255))
    for x in range(0, 32, 6):
        d.polygon([(x, 3), (x + 5, 3), (x + 2, 9)], fill=(244, 250, 255))
    return im


def tempano():
    im, d = _lienzo(32, 32)
    d.polygon([(5, 8), (19, 3), (29, 11), (27, 23), (14, 29), (3, 20)], fill=(232, 244, 254), outline=(132, 180, 220))
    d.polygon([(9, 11), (19, 7), (24, 13), (13, 17)], fill=(250, 253, 255))
    d.line((3, 20, 14, 29, 27, 23), fill=(96, 148, 196), width=2)
    return im


def roca_nevada():
    im, d = _lienzo(32, 32)
    d.polygon([(2, 29), (5, 14), (13, 6), (23, 8), (30, 21), (28, 29)], fill=(132, 140, 164), outline=(66, 72, 98))
    d.polygon([(5, 14), (13, 6), (23, 8), (26, 15), (19, 13), (15, 18), (10, 14)], fill=(238, 245, 253))
    d.line((15, 19, 17, 29), fill=(94, 102, 130))
    return im


def mata_nevada():
    im, d = _lienzo(16, 16)
    for x0, y0, x1 in ((0, 4, 3), (4, 1, 8), (9, 3, 11), (12, 2, 15), (2, 8, 4), (11, 9, 13)):
        d.line((x1, 15, x0, y0), fill=(72, 130, 112))
        d.line((x1 + 1, 15, x0 + 1, y0), fill=(126, 184, 160))
        d.point((x0, y0), fill=(240, 248, 255))
    d.rectangle((0, 13, 15, 15), fill=(232, 240, 250))
    return im


def teleferico():
    im, d = _lienzo(32, 32)
    d.line((0, 4, 31, 0), fill=(60, 60, 70))
    d.line((15, 2, 15, 9), fill=(60, 60, 70), width=2)
    d.rounded_rectangle((5, 9, 26, 29), 4, fill=(196, 72, 60), outline=(88, 30, 34))
    d.rectangle((8, 13, 14, 20), fill=(186, 222, 244), outline=(88, 30, 34))
    d.rectangle((17, 13, 23, 20), fill=(186, 222, 244), outline=(88, 30, 34))
    d.rectangle((4, 8, 27, 10), fill=(240, 246, 255))
    return im


# ---------------- Grand Line: Alabasta ----------------
def _grano(base, motas, n, semilla, w=32, h=32):
    im, d = _lienzo(w, h, base)
    r = random.Random(semilla)
    for _ in range(n):
        x, y = r.randrange(w), r.randrange(h)
        c = motas[r.randrange(len(motas))]
        d.point((x, y), fill=c)
        d.point(((x + 1) % w, y), fill=c)
    return im


def arena():
    im = _grano((232, 204, 140), ((244, 220, 160), (218, 186, 122)), 34, 41)
    d = ImageDraw.Draw(im)
    for x, y in ((3, 8), (18, 22), (22, 5), (9, 27)):          # rizos del viento
        d.arc((x, y, x + 9, y + 5), 200, 340, fill=(214, 182, 118))
    return im


def arena_pisada():
    return _grano((208, 172, 112), ((222, 190, 130), (188, 152, 96), (160, 128, 84)), 46, 42)


def losa():
    im, d = _lienzo(32, 32, (214, 188, 140))
    for y in range(0, 32, 8):
        d.line((0, y, 31, y), fill=(178, 150, 108))
        for x in range((y // 8 % 2) * 4, 32, 8):
            d.line((x, y, x, y + 7), fill=(178, 150, 108))
            d.line((x + 1, y + 1, x + 6, y + 1), fill=(230, 208, 162))
    return im


def pared_arenisca():
    im, d = _lienzo(32, 32, (196, 150, 92))
    r = random.Random(43)
    for y in range(0, 32, 8):
        d.line((0, y, 31, y), fill=(132, 94, 58))
        d.line((0, y + 1, 31, y + 1), fill=(224, 184, 120))
        x = r.randrange(6)
        while x < 32:
            d.line((x, y + 1, x, y + 7), fill=(150, 110, 68))
            x += 9 + r.randrange(6)
    return im


def cima_arenisca():
    im = _grano((222, 186, 120), ((236, 204, 140), (196, 158, 98)), 30, 44)
    d = ImageDraw.Draw(im)
    d.line((0, 31, 31, 31), fill=(150, 110, 68))
    d.line((0, 30, 31, 30), fill=(244, 216, 156))
    return im


def adobe():
    im = _grano((236, 208, 156), ((244, 222, 172), (220, 190, 138)), 26, 45)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 31, 1), fill=(160, 112, 70))
    d.rectangle((0, 2, 31, 3), fill=(250, 232, 190))
    d.rectangle((0, 29, 31, 31), fill=(188, 146, 96))
    return im


def _azotea(suelo, borde, claro):
    def dibujo():
        im, d = _lienzo(32, 32, suelo)
        for y in range(4, 32, 8):
            d.line((0, y, 31, y), fill=borde)
            d.line((0, y + 1, 31, y + 1), fill=claro)
        return im
    return dibujo


def puerta_arco():
    im, d = _lienzo(16, 32)
    d.ellipse((0, 6, 15, 20), fill=(120, 72, 40))
    d.rectangle((0, 13, 15, 31), fill=(120, 72, 40))
    d.ellipse((2, 8, 13, 19), fill=(70, 44, 30))
    d.rectangle((2, 14, 13, 31), fill=(70, 44, 30))
    for x in (5, 8, 11):
        d.line((x, 12, x, 30), fill=(96, 62, 40))
    d.point((11, 22), fill=(232, 196, 96))
    return im


def ventana_arco():
    im, d = _lienzo(16, 16)
    d.ellipse((2, 0, 13, 9), fill=(150, 104, 64))
    d.rectangle((2, 4, 13, 14), fill=(150, 104, 64))
    d.ellipse((4, 2, 11, 9), fill=(56, 70, 104))
    d.rectangle((4, 5, 11, 13), fill=(56, 70, 104))
    d.line((7, 2, 7, 13), fill=(120, 160, 196))
    d.rectangle((1, 14, 14, 15), fill=(250, 232, 190))
    return im


def _cupula(tono, luz, sombra, borde, agujas=True):
    def dibujo():
        im, d = _lienzo(64, 64)
        d.chord((6, 14, 57, 76), 180, 360, fill=tono, outline=borde)      # media naranja
        d.chord((14, 18, 40, 56), 180, 320, fill=luz)
        for x in (20, 32, 44):
            d.arc((x - 9, 16, x + 9, 74), 250, 290, fill=sombra)
        d.rectangle((4, 45, 59, 50), fill=sombra, outline=borde)
        d.rectangle((8, 51, 55, 63), fill=(236, 208, 156), outline=borde)
        for x in range(12, 52, 8):
            d.rectangle((x, 54, x + 3, 61), fill=(56, 70, 104))
        if agujas:
            d.rectangle((30, 5, 33, 15), fill=sombra, outline=borde)
            d.ellipse((28, 0, 35, 7), fill=luz, outline=borde)
        return im
    return dibujo


def pilar():
    im, d = _lienzo(16, 32)
    d.rectangle((3, 4, 12, 31), fill=(214, 178, 118), outline=(128, 92, 56))
    d.rectangle((1, 0, 14, 4), fill=(244, 216, 156), outline=(128, 92, 56))
    d.rectangle((1, 28, 14, 31), fill=(196, 150, 92), outline=(128, 92, 56))
    d.line((6, 6, 6, 27), fill=(244, 216, 156))
    d.line((10, 6, 10, 27), fill=(170, 128, 80))
    return im


def estandarte_sol():
    im, d = _lienzo(16, 32)
    d.rectangle((1, 1, 14, 3), fill=(132, 94, 58))
    d.polygon((2, 4, 13, 4, 13, 28, 8, 22, 2, 28), fill=(186, 44, 44), outline=(112, 24, 30))
    d.ellipse((5, 9, 10, 14), fill=(248, 204, 80))
    for x0, y0, x1, y1 in ((7, 6, 7, 7), (7, 16, 7, 17), (3, 11, 3, 11), (12, 11, 12, 11)):
        d.line((x0, y0, x1, y1), fill=(248, 204, 80))
    return im


def fuente_plaza():
    im, d = _lienzo(32, 32)
    d.ellipse((1, 18, 30, 31), fill=(214, 188, 140), outline=(128, 92, 56))
    d.ellipse((4, 19, 27, 28), fill=(96, 168, 224), outline=(56, 112, 176))
    d.rectangle((13, 8, 18, 24), fill=(214, 188, 140), outline=(128, 92, 56))
    d.ellipse((9, 6, 22, 11), fill=(230, 208, 162), outline=(128, 92, 56))
    d.arc((5, 3, 16, 22), 180, 300, fill=(204, 232, 255), width=2)
    d.arc((15, 3, 26, 22), 240, 360, fill=(204, 232, 255), width=2)
    d.rectangle((15, 0, 16, 6), fill=(236, 248, 255))
    return im


def _toldo_de(a, b):
    def dibujo():
        im, d = _lienzo(64, 32)
        d.polygon((6, 2, 57, 2, 62, 14, 1, 14), fill=a, outline=(96, 48, 40))
        for x in range(10, 56, 12):
            d.polygon((x, 3, x + 6, 3, x + 7, 13, x - 1, 13), fill=b)
        for x in range(2, 60, 8):
            d.chord((x, 9, x + 7, 18), 0, 180, fill=a)
        for x in (5, 57):
            d.rectangle((x, 16, x + 1, 31), fill=(132, 94, 58))
        d.rectangle((9, 22, 54, 31), fill=(160, 112, 70), outline=(96, 64, 40))
        for x, c in ((14, (232, 140, 60)), (22, (120, 176, 72)), (30, (232, 140, 60)), (38, (208, 72, 64)),
                     (46, (120, 176, 72))):
            d.ellipse((x, 19, x + 6, 24), fill=c, outline=(96, 64, 40))
        return im
    return dibujo


def faro():
    im, d = _lienzo(32, 64)
    d.polygon((8, 63, 11, 18, 20, 18, 23, 63), fill=(240, 232, 212), outline=(110, 96, 80))
    for y0, y1 in ((28, 36), (46, 54)):
        d.polygon((10, y0, 21, y0, 22, y1, 9, y1), fill=(196, 68, 56))
    d.rectangle((8, 15, 23, 18), fill=(132, 94, 58), outline=(84, 56, 36))
    d.rectangle((11, 7, 20, 14), fill=(255, 232, 132), outline=(110, 96, 80))
    d.line((15, 7, 15, 14), fill=(110, 96, 80))
    d.polygon((9, 7, 15, 0, 22, 7), fill=(196, 68, 56), outline=(120, 40, 36))
    d.rectangle((13, 55, 18, 63), fill=(84, 56, 36))
    return im


def pared_fuerte():
    im, d = _lienzo(32, 32, (116, 108, 112))
    for y in range(0, 32, 8):
        d.line((0, y, 31, y), fill=(76, 70, 78))
        for x in range((y // 8 % 2) * 5, 32, 11):
            d.line((x, y, x, y + 7), fill=(76, 70, 78))
        d.line((0, y + 1, 31, y + 1), fill=(142, 134, 134))
    d.rectangle((13, 10, 18, 20), fill=(44, 40, 52))
    return im


def pared_dorada():
    im, d = _lienzo(32, 32, (240, 214, 150))
    for y in (0, 15, 16, 31):
        d.line((0, y, 31, y), fill=(188, 136, 56))
    for x in (7, 23):
        d.rectangle((x - 3, 4, x + 3, 13), fill=(190, 52, 56), outline=(188, 136, 56))
        d.ellipse((x - 3, 1, x + 3, 7), fill=(190, 52, 56), outline=(188, 136, 56))
        d.line((x, 5, x, 12), fill=(255, 228, 120))
        d.rectangle((x - 3, 20, x + 3, 30), fill=(56, 70, 104), outline=(188, 136, 56))
    d.line((0, 1, 31, 1), fill=(255, 240, 190))
    return im


def pared_palacio():
    im, d = _lienzo(32, 32, (250, 236, 204))
    d.rectangle((0, 0, 31, 3), fill=(232, 188, 72))
    d.line((0, 4, 31, 4), fill=(172, 128, 48))
    for x in (8, 24):
        d.ellipse((x - 5, 8, x + 5, 18), fill=(232, 188, 72))
        d.rectangle((x - 5, 13, x + 5, 27), fill=(232, 188, 72))
        d.ellipse((x - 3, 10, x + 3, 17), fill=(72, 108, 168))
        d.rectangle((x - 3, 14, x + 3, 25), fill=(72, 108, 168))
    d.rectangle((0, 29, 31, 31), fill=(214, 188, 140))
    d.line((16, 6, 16, 28), fill=(224, 204, 164))
    return im


def piramide():
    im, d = _lienzo(64, 64)
    d.polygon((32, 8, 2, 63, 32, 63), fill=(248, 204, 80), outline=(150, 100, 32))
    d.polygon((32, 8, 61, 63, 32, 63), fill=(212, 160, 52), outline=(150, 100, 32))
    for y in range(20, 63, 8):
        m = (y - 8) * 30 // 55
        d.line((32 - m, y, 32, y), fill=(196, 144, 44))
        d.line((32, y, 32 + m, y), fill=(168, 118, 36))
    d.line((32, 10, 10, 55), fill=(255, 236, 150))
    d.ellipse((24, 0, 40, 9), fill=(96, 148, 72), outline=(48, 88, 44))      # el cocodrilo de la cima
    d.polygon((38, 4, 50, 6, 38, 8), fill=(96, 148, 72), outline=(48, 88, 44))
    d.point((28, 2), fill=(255, 236, 150))
    return im


def pozo():
    im, d = _lienzo(32, 32)
    d.ellipse((2, 18, 29, 31), fill=(196, 150, 92), outline=(112, 80, 48))
    d.ellipse((6, 19, 25, 26), fill=(72, 60, 52))
    d.rectangle((3, 24, 28, 28), fill=(214, 178, 118), outline=(112, 80, 48))
    for x in (5, 25):
        d.rectangle((x, 6, x + 1, 24), fill=(132, 94, 58))
    d.polygon((1, 8, 16, 0, 30, 8), fill=(186, 112, 64), outline=(112, 64, 40))
    d.line((16, 8, 16, 18), fill=(112, 80, 48))
    d.rectangle((13, 17, 19, 21), fill=(150, 104, 60), outline=(96, 64, 36))
    return im


def cafe_arana():
    """El Café de la Araña: redondo, de adobe, con toldos rojos y una araña en el rótulo."""
    im, d = _lienzo(64, 64)
    d.chord((4, 6, 59, 52), 180, 360, fill=(224, 190, 132), outline=(128, 92, 56))
    d.rectangle((6, 28, 57, 63), fill=(236, 208, 156), outline=(128, 92, 56))
    d.rectangle((3, 26, 60, 31), fill=(160, 112, 70), outline=(112, 76, 48))
    for x in (8, 44):
        d.polygon((x, 36, x + 12, 36, x + 14, 44, x - 2, 44), fill=(188, 52, 52), outline=(112, 28, 32))
        d.line((x + 4, 37, x + 3, 43), fill=(236, 208, 156))
        d.line((x + 9, 37, x + 10, 43), fill=(236, 208, 156))
        d.rectangle((x + 2, 46, x + 10, 55), fill=(56, 70, 104), outline=(128, 92, 56))
    d.rectangle((26, 42, 37, 63), fill=(120, 72, 40), outline=(70, 44, 30))
    d.ellipse((26, 37, 37, 46), fill=(120, 72, 40), outline=(70, 44, 30))
    d.ellipse((24, 10, 39, 24), fill=(120, 72, 40), outline=(70, 44, 30))
    d.ellipse((29, 15, 34, 20), fill=(30, 24, 28))
    for dx, dy in ((-6, -3), (-6, 2), (6, -3), (6, 2)):
        d.line((31 + (dx > 0), 17, 31 + dx + (dx > 0), 17 + dy), fill=(30, 24, 28))
    return im


def columna():
    im, d = _lienzo(16, 32)
    d.rectangle((3, 8, 12, 31), fill=(190, 170, 132), outline=(112, 96, 72))
    d.polygon((3, 8, 6, 3, 8, 7, 12, 5, 12, 9), fill=(190, 170, 132), outline=(112, 96, 72))
    d.line((6, 10, 6, 28), fill=(214, 196, 156))
    d.line((10, 10, 10, 28), fill=(150, 132, 100))
    d.rectangle((1, 27, 14, 31), fill=(170, 150, 114), outline=(112, 96, 72))
    d.line((3, 18, 8, 20), fill=(112, 96, 72))
    return im


def reloj():
    im, d = _lienzo(32, 64)
    d.rectangle((6, 16, 25, 63), fill=(236, 208, 156), outline=(128, 92, 56))
    d.chord((5, 4, 26, 30), 180, 360, fill=(72, 132, 200), outline=(40, 76, 136))
    d.rectangle((14, 0, 17, 6), fill=(232, 188, 72))
    d.rectangle((3, 16, 28, 19), fill=(196, 150, 92), outline=(128, 92, 56))
    d.ellipse((8, 22, 23, 37), fill=(250, 246, 232), outline=(72, 108, 168))
    d.line((15, 30, 15, 24), fill=(48, 40, 40))
    d.line((15, 30, 20, 30), fill=(48, 40, 40))
    for y in (42, 52):
        d.rectangle((13, y, 18, y + 6), fill=(56, 70, 104), outline=(128, 92, 56))
    return im


def matojo():
    im, d = _lienzo(16, 16)
    for x0, x1, y in ((2, 0, 5), (5, 4, 1), (8, 9, 0), (11, 14, 3), (13, 15, 8), (7, 6, 3)):
        d.line((8, 15, x1, y), fill=(150, 120, 60))
        d.line((8, 15, x0, y + 3), fill=(186, 156, 84))
    d.line((5, 15, 11, 15), fill=(112, 88, 48))
    return im


DIBUJOS = {"op_nieve": nieve, "op_nievep": nieve_pisada, "op_hielo": hielo, "op_pnieve": pared_nieve,
           "op_pino": pino, "op_aseco": arbol_seco, "op_adesierto": arbol_del_desierto, "op_chozam": _choza((150, 96, 70), (116, 70, 54)),
           "op_chozav": _choza((74, 138, 96), (52, 104, 74)), "op_chozaa": _choza((74, 116, 188), (52, 86, 150)),
           "op_cuernos": cuernos_grandes, "op_cabana": cabana_nevada, "op_cruz": cruz_roja,
           "op_copo": estandarte_copo, "op_hielofall": cascada_helada, "op_tempano": tempano,
           "op_rnieve": roca_nevada, "op_mnieve": mata_nevada, "op_cable": teleferico,
           "op_casco": casco, "op_vela": vela, "op_palo": palo, "op_caja": caja, "op_barril": barril,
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
           "op_verja": verja,
           "op_volcan": volcan, "op_craneo": craneo, "op_fosiln": fosil_norte, "op_fosils": fosil_sur,
           "op_costilla": costilla, "op_costillb": costilla_b, "op_hueso": hueso, "op_cera": cera, "op_pedestal": pedestal,
           "op_lila": tienda_lila, "op_estacas": empalizada, "op_tocon": tocon, "op_hoguera": hoguera,
           "op_arco": arco, "op_estaz": estandarte_azul, "op_estro": estandarte_rojo, "op_helecho": helecho,
           "op_arena": arena, "op_arenap": arena_pisada, "op_losa": losa, "op_paredar": pared_arenisca,
           "op_cimaar": cima_arenisca, "op_adobe": adobe,
           "op_azotea": _azotea((214, 178, 118), (170, 128, 80), (236, 204, 140)),
           "op_azoteaz": _azotea((72, 120, 188), (48, 84, 144), (120, 168, 224)),
           "op_azoteao": _azotea((232, 188, 72), (172, 128, 48), (255, 228, 132)),
           "op_puertaar": puerta_arco, "op_ventar": ventana_arco,
           "op_cupulaz": _cupula((72, 128, 204), (152, 196, 244), (48, 84, 144), (32, 52, 96)),
           "op_cupulao": _cupula((236, 188, 64), (255, 236, 148), (184, 132, 40), (128, 88, 28)),
           "op_cupulam": _cupula((152, 96, 176), (208, 164, 228), (108, 64, 132), (68, 40, 88)),
           "op_cupulav": _cupula((168, 156, 132), (200, 188, 160), (124, 112, 92), (84, 76, 64), False),
           "op_pilar": pilar, "op_bandal": estandarte_sol, "op_fuente": fuente_plaza,
           "op_toldor": _toldo_de((188, 52, 52), (244, 224, 180)), "op_toldoa": _toldo_de((64, 116, 188), (244, 224, 180)),
           "op_faro": faro, "op_fuerte": pared_fuerte, "op_dorado": pared_dorada, "op_palacio": pared_palacio,
           "op_piramide": piramide, "op_pozo": pozo, "op_cafe": cafe_arana, "op_columna": columna,
           "op_reloj": reloj, "op_matojo": matojo}


# ---- árboles y matas: las texturas del propio juego -------------------------------------------------

_PAQUETES = []
_CASCADA = []


def cargar_juego(destino):
    """Lee los paquetes de texturas de terreno del juego (files/a/0/4/4)."""
    ruta = os.path.join(destino, "files", "a", "0", "4", "4")
    _PAQUETES[:] = [p for p in nsbmd.narc_leer(open(ruta, "rb").read())[0] if p[:4] == b"BTX0"]
    edificios = nsbmd.narc_leer(open(os.path.join(destino, "files", "a", "0", "4", "0"), "rb").read())[0]
    _CASCADA[:] = [edificios[144]]                       # la catarata del juego, para sus texturas


def _del_juego(nombre):
    import vista
    for p in _PAQUETES:
        tex, plt = nsbmd.texturas(p, nsbmd.u32(p, 16))
        if nombre in tex:
            sueltos = (nombre + "_pl", nombre, nombre.replace("gs", ""), nombre.replace("gs", "") + "_pl")
            paleta = next((c for c in sueltos if c in plt), None) or next(c for c in plt if c.startswith(nombre[:6]))
            return Image.fromarray(vista.decodificar(tex, plt, nombre, paleta))
    raise KeyError(nombre)


def _abajo(pieza, lado):
    """La pieza centrada y apoyada abajo en un cuadro de lado x lado, con el fondo transparente."""
    im = Image.new("RGB", (lado, lado), NADA)
    pieza = pieza.crop(pieza.getbbox())
    im.paste(pieza, ((lado - pieza.width) // 2, lado - pieza.height), pieza)
    return im


def pino_nevado():
    """El árbol de Johto con la paleta de invierno."""
    a = np.array(_del_juego("tree01gs"))
    luz = a[..., :3] @ np.array((0.3, 0.59, 0.11))
    cortes = sorted(np.percentile(luz[a[..., 3] > 0], (18, 42, 62, 80)))
    colores = np.array(((58, 82, 100), (82, 118, 134), (136, 174, 190), (196, 220, 232), (242, 248, 252)))
    a[..., :3] = colores[np.searchsorted(cortes, luz)]
    return _abajo(Image.fromarray(a), 64)


def palmera_del_juego():
    """La palmera del juego viene en dos piezas (copa y pie): se juntan en un cuadro de 64x64."""
    a = _del_juego("tree3_01")
    alfa = np.array(a)[..., 3]
    llenas = np.flatnonzero(alfa.any(1))
    corte = next(y for y in range(llenas[0], 64) if not alfa[y].any())          # fila vacía entre las dos
    copa, pie = a.crop((0, 0, 64, corte)), a.crop((0, corte, 64, 64))
    copa, pie = copa.crop(copa.getbbox()), pie.crop(pie.getbbox())
    tronco = pie.crop((0, 0, pie.width, pie.height - 9))                          # sin la sombra del suelo
    im = Image.new("RGB", (64, 64), NADA)
    x = (64 - pie.width) // 2
    im.paste(pie, (x, 64 - pie.height), pie)
    y = 64 - pie.height
    while y > copa.height - 14:
        y -= 8
        im.paste(tronco, (x, y), tronco)
    im.paste(copa, ((64 - copa.width) // 2, 0), copa)
    return im


def naranjo_del_juego():
    """El árbol redondo del juego con la flor naranja del juego haciendo de fruta."""
    arbol = _del_juego("treekn")
    arbol = arbol.crop(arbol.getbbox())
    flor = _del_juego("so_hana2").crop((8, 6, 16, 14))
    for x, y in ((8, 16), (22, 8), (30, 20), (14, 27), (27, 31)):
        arbol.paste(flor, (x, y), flor)
    return _a_16(_abajo(arbol, 64))


def _a_16(im):
    """Junta los tonos más parecidos hasta que quepan en una paleta de 16 (el transparente cuenta)."""
    a = np.array(im)
    cols, n = np.unique(a.reshape(-1, 3), axis=0, return_counts=True)
    cols, n = [tuple(int(v) for v in c) for c in cols], list(n)
    while len(cols) > 16:
        _, i, j = min((n[i] * sum((x - y) ** 2 for x, y in zip(cols[i], cols[j])), i, j)
                      for i in range(len(cols)) for j in range(len(cols))
                      if i != j and NADA not in (cols[i], cols[j]))
        a[(a == cols[i]).all(-1)] = cols[j]
        n[j] += n[i]
        del cols[i], n[i]
    return Image.fromarray(a)


def mata_del_juego():
    return _abajo(_del_juego("g02kusa_a"), 32)


def _trozo(nombre, ancho, alto, x=0, y=None):
    """Un recorte de una textura del juego del tamaño que pide la pieza. Con y=None se empieza en la
    primera fila que tenga dibujo."""
    a = np.array(_del_juego(nombre))
    if y is None:
        y = int(np.flatnonzero(a[..., 3].any(1))[0])
    a = a[y:y + alto, x:x + ancho]
    a = np.pad(a, ((0, alto - a.shape[0]), (0, ancho - a.shape[1]), (0, 0)))
    im = Image.new("RGB", (ancho, alto), NADA)
    pieza = Image.fromarray(a)
    im.paste(pieza, (0, 0), pieza)
    return im


def tempano_del_juego():
    """El témpano: su silueta de siempre rellena con el hielo del juego."""
    forma = np.array(tempano())
    hielo = np.array(_trozo("ice_fe01", 32, 32, y=0))
    dentro = (forma != NADA).any(-1)
    borde = dentro & ~(np.roll(dentro, 1, 0) & np.roll(dentro, -1, 0) & np.roll(dentro, 1, 1) & np.roll(dentro, -1, 1))
    forma[dentro] = hielo[dentro]
    forma[borde] = (64, 136, 192)
    return _a_16(Image.fromarray(forma))


def roca_nevada_del_juego():
    """La roca de Johto con la paleta de invierno."""
    a = np.array(_del_juego("rock01"))
    luz = a[..., :3] @ np.array((0.3, 0.59, 0.11))
    cortes = sorted(np.percentile(luz[a[..., 3] > 0], (20, 45, 65, 82)))
    colores = np.array(((70, 84, 104), (104, 122, 144), (150, 172, 192), (204, 222, 234), (244, 250, 254)))
    a[..., :3] = colores[np.searchsorted(cortes, luz)]
    return _abajo(Image.fromarray(a), 32)


def _lapida_del_juego():
    """La piedra tallada del juego, sola y centrada."""
    a = np.array(_del_juego("grow_saku"))[:, 8:]
    return _abajo(Image.fromarray(a), 32)


DIBUJOS.update({"op_pino": pino_nevado, "op_palmera": palmera_del_juego, "op_naranjo": naranjo_del_juego,
                "op_helecho": mata_del_juego, "op_rnieve": roca_nevada_del_juego,
                "op_tempano": tempano_del_juego,
                "op_sillar": lambda: _trozo("cliff02gs", 32, 16, y=0),           # la roca gris de Johto
                "op_estacas": lambda: _trozo("fence_b", 16, 32),                 # la valla de madera
                "op_verja": lambda: _trozo("fence_a", 16, 16),                   # la valla blanca
                "op_lapida": _lapida_del_juego})                                  # la piedra tallada


# ---- suelos, paredes y plantas: todo sale del propio juego ----------------------------------------
# El desierto es el de la Zona Safari (arena, rocas rojas y su planta espinosa: el juego no tiene
# cactus), la nieve y los acantilados nevados son los de las Ruinas Sinjoh y las columnas, sus ruinas.

def _suelo_del_juego(nombre, paquete=None):
    """Una textura de suelo del juego, repetida hasta 32x32."""
    if paquete is None:
        a = _del_juego(nombre)
    else:
        import vista
        p = _PAQUETES[paquete]
        tex, plt = nsbmd.texturas(p, nsbmd.u32(p, 16))
        paleta = next(c for c in (nombre + "_pl", nombre, nombre[:-2] + "_pl", nombre[:-2]) if c in plt)
        a = Image.fromarray(vista.decodificar(tex, plt, nombre, paleta))
    im = Image.new("RGB", (32, 32))
    for y in range(0, 32, a.height):
        for x in range(0, 32, a.width):
            im.paste(a, (x, y))
    return _a_16(im)


def _pared_del_juego(nombre):
    """La mitad de abajo de un acantilado del juego, sin la franja de suelo, para poder apilarla."""
    cara = _del_juego(nombre).crop((0, 16, 32, 32)).convert("RGB")
    im = Image.new("RGB", (32, 32))
    im.paste(cara, (0, 0))
    im.paste(cara, (0, 16))
    return _a_16(im)


def _pisada_en_nieve():
    """El camino de tierra del juego con la paleta de invierno."""
    a = np.array(_suelo_del_juego("road01")).astype(float)
    luz = a @ np.array((0.3, 0.59, 0.11))
    cortes = sorted(set(luz.ravel()))
    colores = np.linspace((168, 184, 208), (220, 230, 244), len(cortes)).astype(np.uint8)
    return Image.fromarray(colores[np.searchsorted(cortes, luz)])


def _pared_nevada():
    """La pared de roca de las rutas de montaña, con la paleta de invierno: sobre el suelo blanco
    la pared lisa de las Ruinas Sinjoh no se distinguía y la montaña parecía un bloque."""
    a = np.array(_pared_del_juego("wall01_g")).astype(float)
    luz = a @ np.array((0.3, 0.59, 0.11))
    tonos = sorted(set(luz.ravel()))
    paleta = np.array(((62, 76, 104), (92, 110, 140), (128, 148, 176), (170, 188, 210), (214, 228, 242), (248, 252, 255)))
    pos = np.array([tonos.index(v) for v in luz.ravel()]).reshape(luz.shape) * (len(paleta) - 1) / max(1, len(tonos) - 1)
    return Image.fromarray(paleta[np.rint(pos).astype(int)].astype(np.uint8))


def _caida_del_juego(helada=False):
    """El agua que cae y la espuma de la catarata del juego (modelo 144); helada, con su paleta en
    blanco azulado."""
    import vista
    x = _CASCADA[0]
    tex, plt = nsbmd.texturas(x, nsbmd.u32(x, 20))

    def saca(nombre):
        pal = next(c for c in (nombre + "_pl", nombre, nombre.split(".")[0] + "_pl", nombre.split(".")[0]) if c in plt)
        return Image.fromarray(vista.decodificar(tex, plt, nombre, pal)).convert("RGBA")

    im = Image.new("RGBA", (32, 64))
    im.paste(saca("wfall").resize((32, 64), Image.NEAREST), (0, 0))
    espuma = saca("wfall_c.1")
    for sitio in ((0, 48), (16, 47)):
        im.alpha_composite(espuma, sitio)
    a = np.array(im)[..., :3].astype(float)
    if helada:
        luz = a @ np.array((0.3, 0.59, 0.11))
        cortes = sorted(set(luz.ravel()))
        tonos = np.linspace((132, 180, 220), (244, 251, 255), len(cortes))
        a = tonos[np.searchsorted(cortes, luz)]
    im = Image.fromarray(a.astype(np.uint8))
    im.paste(NADA, (0, 63, 32, 64))                     # que la espuma no asome por arriba al repetirse
    return _a_16(im)


def _pieza(nombre, lado, ancho=None):
    """Una planta o roca del juego como pieza de pie, del tamaño pedido y con el fondo transparente."""
    a = _del_juego(nombre)
    a = a.crop(a.getbbox())
    k = min((ancho or lado) / a.width, lado / a.height)
    a = a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.NEAREST)
    im = Image.new("RGB", (ancho or lado, lado), NADA)
    im.paste(a, (((ancho or lado) - a.width) // 2, lado - a.height), a)
    return _a_16(im)


DIBUJOS.update({
    "op_arena": lambda: _suelo_del_juego("gsm_dsand01"),
    "op_arenap": lambda: _suelo_del_juego("road01"),
    "op_losa": lambda: _suelo_del_juego("ms05_03"),
    "op_cimaar": lambda: _suelo_del_juego("ms05_01"),
    "op_paredar": lambda: _pared_del_juego("ms10_03"),
    "op_rocaroja": lambda: _suelo_del_juego("ms11_02"),
    "op_paredroja": lambda: _pared_del_juego("ms05_02"),
    "op_nieve": lambda: _suelo_del_juego("grass01gs", paquete=100),
    "op_nievep": _pisada_en_nieve,
    "op_hielo": lambda: _a_16(_del_juego("ice_fe01").convert("RGB").resize((32, 32), Image.NEAREST)),
    "op_pnieve": _pared_nevada,
    "op_cascada": _caida_del_juego,
    "op_hielofall": lambda: _caida_del_juego(helada=True),
    "op_mnieve": lambda: _pieza("shin_yuki2", 16),
    "op_matojo": lambda: _pieza("ms10_05", 16),
    "op_cactus": lambda: _pieza("ms10_05", 32),
    "op_picocactus": lambda: _pieza("ms10_04", 64),
    "op_volcan": lambda: _pieza("ms05_06", 64),
    "op_columna": lambda: _trozo("colum_a", 16, 32, x=8, y=0),
    "op_muro": lambda: _trozo("cliff02gs", 32, 32, y=0),
})

# adornos que el juego no tiene de ninguna forma: no se ponen
def _borde_de(fuera, dentro):
    """El borde de camino del juego, con el dibujo de otros dos suelos a cada lado."""
    def dibujo():
        a = np.array(_del_juego("road01_r")).astype(int)
        f, d = (np.array(DIBUJOS[n]().convert("RGB")).astype(int) for n in (fuera, dentro))
        verde, camino = a[..., 1] > a[..., 0] + 24, (a[..., 0] > 215) & (a[..., 1] > 190)
        luz = a[..., :3].mean(axis=2)
        sombra = np.minimum(f, d).reshape(-1, 3).mean(axis=0) * 0.86
        out = np.where(verde[..., None], f, np.where(camino[..., None], d, 0))
        medio = ~verde & ~camino
        out[medio] = np.clip(sombra * (0.9 + 0.2 * (luz[medio, None] - 110) / 100), 0, 255)
        return Image.fromarray(out.astype(np.uint8), "RGB")
    return dibujo


def _orilla_de(suelo):
    """La orilla mojada del juego con el color de otro suelo."""
    def dibujo():
        a = np.array(_del_juego("swave_un"))[..., :3].astype(int)
        base = np.array(DIBUJOS[suelo]().convert("RGB")).reshape(-1, 3).mean(axis=0)
        agua = a[..., 2] > a[..., 0] + 40
        luz = a.mean(axis=2)
        k = (luz / luz[0].mean())[..., None]
        out = np.where(agua[..., None], a, np.clip(base * k, 0, 255))
        return Image.fromarray(out.astype(np.uint8), "RGB")
    return dibujo


DIBUJOS.update({"op_barena": _borde_de("op_arena", "op_arenap"), "op_bnieve": _borde_de("op_nieve", "op_nievep"),
                "op_oarena": _orilla_de("op_arena"), "op_onieve": _orilla_de("op_nieve")})

SIN_EQUIVALENTE = {"op_hueso", "op_costilla", "op_costillb", "op_craneo", "op_fosiln", "op_fosils", "op_cera",
                   "op_toldo", "op_tienda", "op_poste", "op_pedestal",
                   "op_cuernos", "op_cruz", "op_cable", "op_grua"}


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
