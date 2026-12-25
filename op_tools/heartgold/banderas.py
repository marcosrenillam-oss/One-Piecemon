"""Las ocho banderas piratas que se ganan a los jefes (ocupan el sitio de las medallas). Diseños
propios: una calavera corriente y un motivo distinto para cada una. Van en la pantalla de la ficha
(a/0/4/9): miembro 46, 12 dibujos de 32x32 por bandera; miembro 30, su paleta."""

import math
import struct

import numpy as np
from PIL import Image

# en el orden de las medallas (= orden de los jefes)
# nivel máximo de la tripulación según las banderas ganadas (de 0 a 8): un par de niveles por encima
# del jefe que toca; con las ocho, 45, que es cuando Luffy puede llegar a Gear 2
TOPES = [9, 13, 18, 22, 26, 30, 34, 37, 45]

# en el orden de las medallas (= orden de los jefes)
NOMBRES = ["la Montaña", "la Maza de Hierro", "el Hacha", "la Función", "la Noche", "la Armadura",
           "el Canal", "el Humo"]

#          transparente   borde          negro         blanco           hueso           rojo
PALETA = [(0, 0, 0), (32, 24, 24), (56, 56, 72), (248, 248, 248), (200, 200, 208), (216, 56, 48),
          (144, 32, 40), (144, 96, 56), (248, 208, 64), (56, 144, 80), (56, 104, 192), (240, 128, 168),
          (40, 168, 168), (128, 136, 152), (184, 192, 208), (128, 80, 176)]
BORDE, NEGRO, BLANCO, HUESO, ROJO, GRANATE, MADERA, ORO, VERDE, AZUL, ROSA, MAR, GRIS, PLATA, MORADO = range(1, 16)

CALAVERA = [
    "..#####..",
    ".#######.",
    "#########",
    "#..###..#",
    "#..###..#",
    "####.####",
    ".#######.",
    "..#.#.#..",
]
HUESOS = [
    "##.........##",
    "###.......###",
    "..###...###..",
    "....#####....",
    "..###...###..",
    "###.......###",
    "##.........##",
]
HACHAS = [
    "###.........###",
    "####.......####",
    "#####.....#####",
    ".##.#.....#.##.",
    "....##...##....",
    "......###......",
    "....##...##....",
    "..##.......##..",
    ".##.........##.",
]


def _pinta(a, dibujo, x, y, color):
    for j, fila in enumerate(dibujo):
        for i, v in enumerate(fila):
            if v == "#" and 0 <= y + j < a.shape[0] and 0 <= x + i < a.shape[1]:
                a[y + j, x + i] = color


def pano(k):
    """La tela (24x19) de la bandera k, sin ondear."""
    fondo = [MADERA, ROSA, AZUL, ROJO, NEGRO, VERDE, MAR, GRIS][k]
    a = np.full((19, 24), fondo, np.uint8)
    if k == 0:                                               # montañas al pie
        for x in range(24):
            alto = max(0, 6 - abs(x - 6)) + max(0, 5 - abs(x - 17))
            a[19 - alto:, x] = VERDE
    if k == 4:                                               # luna creciente
        y, x = np.mgrid[0:19, 0:24]
        a[((x - 19) ** 2 + (y - 4) ** 2 <= 12) & ~((x - 17) ** 2 + (y - 3) ** 2 <= 9)] = ORO
    if k == 5:                                               # escudo redondo detrás
        y, x = np.mgrid[0:19, 0:24]
        r = np.hypot(x - 11.5, y - 9)
        a[r <= 9.2] = ORO
        a[r <= 7.6] = fondo
    if k == 6:                                               # olas
        for x in range(24):
            alto = 3 + int(round(1.5 * math.sin(x * math.pi / 4)))
            a[19 - alto:, x] = AZUL
            a[19 - alto, x] = BLANCO
    if k == 7:                                               # nubes de humo
        y, x = np.mgrid[0:19, 0:24]
        for cx, cy, r in ((4, 15, 4), (10, 17, 3), (19, 15, 4), (21, 4, 3)):
            a[(x - cx) ** 2 + (y - cy) ** 2 <= r * r] = PLATA
    if k == 2:
        _pinta(a, HACHAS, 4, 6, PLATA)
    else:
        _pinta(a, HUESOS, 5, 8, HUESO)
    _pinta(a, CALAVERA, 7, 3, BLANCO)
    if k == 1:                                               # un corazón y la maza
        _pinta(a, [".#.#.", "#####", "#####", ".###.", "..#.."], 1, 1, ROJO)
    if k == 3:                                               # estrella de circo
        _pinta(a, ["..#..", "..#..", "#####", ".###.", "#...#"], 18, 1, ORO)
    return a


def cuadro(k, f):
    """Bandera k, fotograma f de 12: 32x32 índices, ondeando."""
    a = np.zeros((32, 32), np.uint8)
    tela = pano(k)
    for x in range(24):
        fase = math.sin(x / 3.6 - f * math.pi / 6)
        dy = int(round(1.7 * fase * min(1.0, x / 9)))
        a[5 + dy:5 + dy + 19, 5 + x] = tela[:, x]
        if math.cos(x / 3.6 - f * math.pi / 6) < -0.45 and x > 3:      # pliegue en sombra
            col = a[5 + dy:5 + dy + 19, 5 + x]
            col[np.isin(col, (ROJO,))] = GRANATE
            col[np.isin(col, (BLANCO,))] = HUESO
    lleno = a > 0
    borde = np.zeros_like(lleno)
    borde[1:] |= lleno[:-1]
    borde[:-1] |= lleno[1:]
    borde[:, 1:] |= lleno[:, :-1]
    borde[:, :-1] |= lleno[:, 1:]
    a[borde & ~lleno] = BORDE
    a[3:31, 3] = MADERA                                     # el asta
    a[3:31, 4] = BORDE
    a[3:31, 2] = BORDE
    a[1:4, 2:5] = ORO
    return a


def _teselas(a):
    """32x32 índices -> 16 casillas de 4 bits."""
    d = bytearray()
    for ty in range(4):
        for tx in range(4):
            t = a[8 * ty:8 * ty + 8, 8 * tx:8 * tx + 8].ravel()
            d += bytes(int(t[2 * i]) | int(t[2 * i + 1]) << 4 for i in range(32))
    return bytes(d)


def poner(m, datos):
    o = datos(46, b"RAHC", 0x20)
    for k in range(8):
        d = b"".join(_teselas(cuadro(k, f)) for f in range(12))
        m[46][o + 6144 * k:o + 6144 * (k + 1)] = d
    o = datos(30, b"TTLP", 0x18)
    for i, c in enumerate(PALETA):
        struct.pack_into("<H", m[30], o + 2 * i, c[0] >> 3 | (c[1] >> 3) << 5 | (c[2] >> 3) << 10)


def vista(ruta):
    pal = np.array([(160, 200, 200)] + PALETA[1:], np.uint8)
    hoja = np.concatenate([np.concatenate([pal[cuadro(k, f)] for f in (0, 3, 6, 9)], 1) for k in range(8)], 0)
    Image.fromarray(hoja).resize((hoja.shape[1] * 5, hoja.shape[0] * 5), Image.NEAREST).save(ruta)


if __name__ == "__main__":
    import sys
    vista(sys.argv[1])
