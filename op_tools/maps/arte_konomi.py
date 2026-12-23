#!/usr/bin/env python3
"""Arte de la Isla Konomi (Fase 6): Cocoyashi y Arlong Park.

  mandarinas(i)    frutas naranjas para pintar encima de los árboles redondos (mandarinos)
  muro()           muro de piedra gris de Arlong Park (se pinta en casillas de 16x16)
  bandera_arlong() calavera con dientes de tiburón (32x32)
  verdeazul(img)   tejados dorados -> verde azulado (el palacio de Arlong Park)
"""
import colorsys
from PIL import Image, ImageDraw

NEGRO, BLANCO, GRIS = (24, 24, 32), (240, 240, 232), (120, 120, 128)
PIEDRA = [(64, 68, 80), (104, 108, 120), (144, 148, 160), (184, 188, 196)]
NAR = [(176, 74, 18), (236, 128, 40), (255, 190, 90)]
HOJA = (56, 120, 48)


def _img(w=16, h=16):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def mandarinas(i):
    """Frutas para la casilla i (0..3) de un árbol 2x2 (arriba-izq, arriba-der, abajo-izq, abajo-der)."""
    im = _img()
    d = ImageDraw.Draw(im)
    sitios = [[(7, 8), (11, 12), (4, 13)], [(4, 9), (9, 6), (8, 12)], [(6, 2), (11, 4), (3, 6)], [(4, 3), (9, 2), (7, 7)]][i]
    for (x, y) in sitios:
        d.ellipse((x - 1, y - 1, x + 1, y + 1), fill=NAR[1] + (255,))
        d.point((x - 1, y - 1), fill=NAR[2] + (255,))
        d.point((x + 1, y + 1), fill=NAR[0] + (255,))
        d.point((x, y - 2), fill=HOJA + (255,))
    return im


def muro(cara=True):
    """Muro de sillares. cara=False: la parte de arriba del muro (vista desde encima)."""
    im = _img()
    d = ImageDraw.Draw(im)
    if cara:
        d.rectangle((0, 0, 15, 15), fill=PIEDRA[1] + (255,))
        d.rectangle((0, 0, 15, 2), fill=PIEDRA[3] + (255,))
        d.line((0, 3, 15, 3), fill=PIEDRA[0] + (255,))
        for y, off in ((7, 0), (11, 4), (15, 0)):
            d.line((0, y, 15, y), fill=PIEDRA[0] + (255,))
            for x in range(off, 16, 8):
                d.line((x, y - 3, x, y - 1), fill=PIEDRA[0] + (255,))
        for y in (4, 8, 12):
            d.line((0, y, 15, y), fill=PIEDRA[2] + (255,))
    else:
        d.rectangle((0, 0, 15, 15), fill=PIEDRA[2] + (255,))
        d.rectangle((0, 0, 1, 15), fill=PIEDRA[0] + (255,))
        d.rectangle((14, 0, 15, 15), fill=PIEDRA[0] + (255,))
        d.line((2, 0, 2, 15), fill=PIEDRA[3] + (255,))
        for y in (3, 11):
            d.line((2, y, 13, y), fill=PIEDRA[1] + (255,))
    return im


def bandera_arlong():
    """Bandera de los Piratas de Arlong: calavera con dientes de tiburón sobre tela negra. 32x32."""
    img = _img(32, 32)
    d = ImageDraw.Draw(img)
    d.rectangle((3, 3, 28, 27), fill=NEGRO + (255,), outline=GRIS + (255,))
    d.ellipse((9, 6, 23, 18), fill=BLANCO + (255,))
    d.rectangle((11, 15, 21, 22), fill=BLANCO + (255,))
    d.rectangle((12, 10, 14, 12), fill=NEGRO + (255,))
    d.rectangle((18, 10, 20, 12), fill=NEGRO + (255,))
    d.line((12, 18, 20, 18), fill=NEGRO + (255,))
    for x in range(12, 21, 2):                       # dientes de tiburón
        d.polygon([(x, 18), (x + 1, 21), (x + 2, 18)], fill=BLANCO + (255,))
        d.point((x + 1, 19), fill=GRIS + (255,))
    d.polygon([(4, 24), (9, 18), (11, 22)], fill=BLANCO + (255,))     # aleta de tiburón
    return img


def verdeazul(img):
    """Tejados amarillos/dorados -> verde azulado oscuro."""
    img = img.copy()
    px = img.load()
    for y in range(img.size[1]):
        for x in range(img.size[0]):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            if 0.09 < h < 0.19 and s > 0.35 and v > 0.3:
                rr, gg, bb = colorsys.hsv_to_rgb(0.48, min(1, s * 0.9), v * 0.8)
                px[x, y] = (int(rr * 255), int(gg * 255), int(bb * 255), a)
    return img
