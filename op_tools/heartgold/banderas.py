"""Las ocho banderas piratas que se ganan a los jefes (ocupan el sitio de las medallas). Diseños
propios: una calavera corriente y un motivo distinto para cada una. Van en la pantalla de la ficha
(a/0/4/9): miembro 46, 12 dibujos de 32x32 por bandera; miembro 30, su paleta."""

import math
import struct

import numpy as np
from PIL import Image

import arcos

# en el orden de las medallas (= orden de los jefes)
# nivel máximo de la tripulación según las banderas ganadas (de 0 a 8): un par de niveles por encima
# del jefe que toca; con las ocho del East Blue, 45, que es cuando Luffy puede llegar a Gear 2.
# De la novena en adelante, las de la Grand Line (medallas 9 a 12 del juego)
TOPES = [9, 13, 18, 22, 26, 30, 34, 37, 45, 52, 60, 70, 72, 74, 76, 78, 80, 82, 84, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98]

# en el orden de las medallas (= orden de los jefes)
NOMBRES = ["la Montaña", "la Maza de Hierro", "el Hacha", "la Función", "la Noche", "la Armadura",
           "el Canal", "el Humo", "la Pólvora", "la Cera", "el Invierno", "la Arena",
           "el Resorte", "el Trueno", "el Baluarte", "la Pradera", "la Bruma", "la Tormenta", "la Escarcha",
           "el Astillero", "la Paloma",
           "el Lobo", "el Fallo",
           "el Abuelo", "el Fénix", "el Cazador",
           "la Aparición", "la Sombra", "la Gema",
           "la Máscara", "el Destello"]


def nivel(n):
    """Los niveles de los 27 primeros arcos se escribieron para acabar en 98: se aprietan (de 45 en
    adelante) para que lleguen a 72 y el Nuevo Mundo tenga sitio hasta el 100."""
    return n if n <= 45 else 45 + round((n - 45) * 27 / 53)


TOPES = [nivel(t) for t in TOPES]
# los jefes de los arcos nuevos: su bandera y un tope que sube a partes iguales hasta el 100
NOMBRES += [b for _, _, _, b in arcos.JEFES]
TOPES += [72 + round(28 * (k + 1) / max(len(arcos.JEFES), 1)) for k in range(len(arcos.JEFES))]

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
    fondo = [MADERA, ROSA, AZUL, ROJO, NEGRO, VERDE, MAR, GRIS, GRANATE, MORADO, PLATA, ORO, VERDE, AZUL, GRIS, VERDE][k % 16]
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
    if k == 8:                                               # estallidos
        y, x = np.mgrid[0:19, 0:24]
        for cx, cy in ((3, 4), (20, 5), (19, 16), (3, 15)):
            a[(np.abs(x - cx) + np.abs(y - cy) <= 3) | ((x == cx) & (np.abs(y - cy) <= 4))] = ORO
            a[np.abs(x - cx) + np.abs(y - cy) <= 1] = BLANCO
    if k == 9:                                               # velas
        for x in (2, 20):
            a[8:17, x:x + 3] = HUESO
            a[5:8, x + 1] = ORO
            a[16:19, x - 1:x + 4] = PLATA
    if k == 10:                                              # nieve
        for x, y in ((2, 2), (6, 14), (19, 3), (21, 13), (12, 0), (3, 9), (17, 17), (22, 8)):
            a[y, x] = BLANCO
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if 0 <= x + dx < 24 and 0 <= y + dy < 19:
                    a[y + dy, x + dx] = AZUL
    if k == 11:                                              # dunas
        for x in range(24):
            alto = 4 + int(round(2 * math.sin(x * math.pi / 8)))
            a[19 - alto:, x] = MADERA
    if k == 12:                                              # muelles a los lados
        for x0 in (1, 19):
            for y in range(2, 18):
                x = x0 + (0, 1, 2, 3, 2, 1)[y % 6]
                a[y, x:x + 2] = PLATA
    if k == 13:                                              # nubes abajo y dos chispas
        y, x = np.mgrid[0:19, 0:24]
        for cx, cy, r in ((2, 18, 4), (8, 19, 4), (15, 19, 4), (22, 18, 4)):
            a[(x - cx) ** 2 + (y - cy) ** 2 <= r * r] = BLANCO
        for x0 in (1, 19):
            _pinta(a, ["..##", ".##.", "###.", ".##.", "##..", "#..."], x0, 1, ORO)
    if k == 14:                                              # dos torres de piedra y la marea
        for x0 in (0, 19):
            a[5:19, x0:x0 + 5] = PLATA
            for x in (x0, x0 + 2, x0 + 4):
                a[3:5, x] = PLATA
            a[9:12, x0 + 2] = NEGRO
        for x in range(24):
            a[17 - (x // 3) % 2:, x] = AZUL
    if k == 15:                                              # un corro de arena sobre la hierba
        y, x = np.mgrid[0:19, 0:24]
        r = np.hypot(x - 11.5, (y - 9) * 1.25)
        a[(r <= 11.2) & (r > 8.6)] = ORO
        for x0 in (1, 20):
            _pinta(a, [".#.", "###", ".#.", ".#."], x0, 1, BLANCO)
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


# El juego solo tiene 16 medallas: de la 17 en adelante la bandera se apunta en un flag de evento
# (cuenta para el tope de nivel y para zarpar, pero la ficha ya no tiene sitio para dibujarla).
MEDALLAS = 16
PRIMER_FLAG = 0x900            # FLAG_UNK_900..90F, que el juego no usa


def flag_de(k):
    return "FLAG_UNK_%03X" % (PRIMER_FLAG + k - MEDALLAS)


def poner(m, datos):
    o = datos(46, b"RAHC", 0x20)
    for k in range(min(MEDALLAS, len(NOMBRES))):          # las 8 de Johto y las 8 de Kanto
        d = b"".join(_teselas(cuadro(k, f)) for f in range(12))
        m[46][o + 6144 * k:o + 6144 * (k + 1)] = d
    o = datos(30, b"TTLP", 0x18)
    for i, c in enumerate(PALETA):
        color = c[0] >> 3 | (c[1] >> 3) << 5 | (c[2] >> 3) << 10
        for fila in (0, 1):               # la paleta 0 es la de Johto; la 1, la de la segunda fila
            struct.pack_into("<H", m[30], o + 32 * fila + 2 * i, color)


def vista(ruta):
    pal = np.array([(160, 200, 200)] + PALETA[1:], np.uint8)
    hoja = np.concatenate([np.concatenate([pal[cuadro(k, f)] for f in (0, 3, 6, 9)], 1) for k in range(len(NOMBRES))], 0)
    Image.fromarray(hoja).resize((hoja.shape[1] * 5, hoja.shape[0] * 5), Image.NEAREST).save(ruta)


if __name__ == "__main__":
    import sys
    vista(sys.argv[1])
