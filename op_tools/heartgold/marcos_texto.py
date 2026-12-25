"""Marcos de texto piratas, dibujados aquí: tablón de madera, cabo trenzado, remaches de latón y
pergamino por dentro. Las 20 opciones de marco del juego pasan a ser 4 maderas x 5 cabos, y las
ventanas de menú (sí/no, listas) llevan el mismo borde de madera."""
import os
import struct

import numpy as np
from PIL import Image

import nsbmd

# índices de la paleta de los mensajes (el texto usa 1 y 2; el fondo es el 15)
TRANSP, TINTA, SOMBRA = 0, 1, 2
MADERA_O, MADERA, CABO_O, CABO, MADERA_C, LATON_O, LATON, BORDE, PAPEL = 6, 7, 8, 9, 11, 12, 13, 14, 15

MADERAS = [((86, 50, 26), (130, 80, 40), (170, 112, 60)),      # roble
           ((96, 28, 24), (148, 44, 36), (192, 72, 52)),       # caoba roja (camarote del capitán)
           ((24, 40, 72), (40, 66, 112), (68, 104, 156)),      # azul de alta mar
           ((28, 28, 34), (52, 52, 62), (86, 86, 98))]         # ébano
CABOS = [((168, 112, 32), (240, 196, 80)),                     # dorado
         ((150, 130, 96), (232, 216, 176)),                    # cáñamo
         ((140, 36, 32), (224, 88, 64)),                       # rojo
         ((120, 140, 160), (232, 240, 248)),                   # blanco
         ((40, 104, 72), (112, 184, 120))]                     # verde


def _rgb(c):
    return sum((v >> 3) << (5 * i) for i, v in enumerate(c))


def _paleta(ruta, cambios):
    with open(ruta, "rb") as f:
        d = bytearray(f.read())
    o = d.index(b"TTLP") + 0x18
    for i, color in cambios.items():
        struct.pack_into("<H", d, o + 2 * i, _rgb(color))
    with open(ruta, "wb") as f:
        f.write(d)


def _png(ruta, a):
    with Image.open(ruta) as viejo:
        pal = viejo.getpalette()
        assert viejo.size == (a.shape[1], a.shape[0]), (ruta, viejo.size, a.shape)
    im = Image.fromarray(a.astype(np.uint8), "P")
    im.putpalette(pal)
    im.save(ruta, bits=4)


def mensaje():
    """Las 18 casillas del cuadro de diálogo (48x24): 0-1 borde izquierdo, 2 centro que se repite
    a lo ancho, 3-5 borde derecho con la flecha; la fila de en medio se repite a lo alto."""
    a = np.zeros((24, 48), np.uint8)

    def caja(x0, y0, x1, y1, c):
        a[y0:y1 + 1, x0:x1 + 1] = c

    def redonda(x0, y0, x1, y1, c, r):
        caja(x0 + r, y0, x1 - r, y1, c)
        caja(x0, y0 + r, x1, y1 - r, c)
        for k in range(1, r):
            caja(x0 + k, y0 + r - k, x1 - k, y1 - r + k, c)

    redonda(1, 0, 46, 23, BORDE, 3)                    # contorno
    redonda(2, 1, 45, 22, MADERA, 2)                   # tablón
    caja(4, 1, 43, 1, MADERA_C)                        # canto claro arriba
    caja(4, 22, 43, 22, MADERA_O)
    for y in range(4, 20):                             # cabo trenzado alrededor del pergamino
        for x in (6, 7, 26, 27):
            a[y, x] = CABO if (x + y) % 4 < 2 else CABO_O
    for x in range(6, 28):
        for y in (3, 4, 19, 20):
            a[y, x] = CABO if (x + y) % 4 < 2 else CABO_O
    redonda(8, 5, 25, 18, PAPEL, 1)                    # pergamino
    caja(8, 8, 25, 15, PAPEL)
    for x, y in ((29, 8), (29, 15)):                   # vetas del tablón derecho (se repiten)
        caja(x, y, x + 3, y, MADERA_O)
    caja(2, 11, 4, 11, MADERA_O)
    caja(2, 13, 3, 13, MADERA_C)
    caja(30, 11, 43, 11, MADERA_O)
    caja(28, 4, 28, 19, BORDE)                         # junta entre el cabo y el tablón derecho
    for x, y in ((3, 3), (42, 3), (3, 18), (42, 18)):  # remaches de latón en las esquinas
        caja(x, y, x + 2, y + 2, LATON_O)
        caja(x, y, x + 1, y + 1, LATON)
    a[0:2, 16:24] = a[0:2, 8:16]                       # el centro se repite cada 8 píxeles
    return a


def ventana():
    """Las 9 casillas (24x24) de las ventanas de menú: 4 contorno, 3 madera, 11 cabo, 1 fondo."""
    a = np.zeros((24, 24), np.uint8)
    a[2:22, 3:21] = 4
    a[3:21, 2:22] = 4
    a[3:21, 3:21] = 3
    for y in range(5, 19):
        for x in range(5, 19):
            a[y, x] = 11 if (x + y) % 4 < 2 else 12
    a[6:18, 6:18] = 4
    a[7:17, 7:17] = 1
    for x, y in ((3, 3), (19, 3), (3, 19), (19, 19)):
        a[y:y + 2, x:x + 2] = 11
    return a


def letra_sobre_pergamino(phg):
    """Las ventanas de texto pintan su fondo con la paleta de la letra: el blanco pasa a pergamino.
    (font.narc viene ya montado: se cambian sus dos paletas, miembros 7 y 8.)"""
    ruta = os.path.join(phg, "files", "graphic", "font.narc")
    with open(ruta, "rb") as f:
        miembros, fnt = nsbmd.narc_leer(f.read())
    for n in (7, 8):
        d = bytearray(miembros[n])
        assert d[:4] == b"RLCN", n
        struct.pack_into("<H", d, d.index(b"TTLP") + 0x18 + 2 * 15, _rgb((248, 234, 198)))
        miembros[n] = bytes(d)
    with open(ruta, "wb") as f:
        f.write(nsbmd.narc_escribir(miembros, fnt))


def construir(phg):
    base = os.path.join(phg, "files", "graphic", "gs_winframe")
    a = mensaje()
    for k in range(20):
        _png(os.path.join(base, "%05d.png" % (2 + k)), a)
        madera, cabo = MADERAS[(k // 5) % 4], CABOS[k % 5]
        _paleta(os.path.join(base, "%05d.NCLR" % (26 + k)), {
            TINTA: (56, 36, 24), SOMBRA: (206, 186, 142), MADERA_O: madera[0], MADERA: madera[1],
            MADERA_C: madera[2], CABO_O: cabo[0], CABO: cabo[1], LATON_O: (160, 104, 32),
            LATON: (248, 216, 104), BORDE: (32, 20, 16), PAPEL: (248, 234, 198)})
    v = ventana()
    _png(os.path.join(base, "00000.png"), v)
    for n in (25, 46):
        _paleta(os.path.join(base, "%05d.NCLR" % n), {
            3: (130, 80, 40), 4: (32, 20, 16), 11: (240, 196, 80), 12: (168, 112, 32)})
    letra_sobre_pergamino(phg)
    print("marcos: 20 de diálogo y las ventanas de menú")


if __name__ == "__main__":
    import sys
    a = mensaje()
    colores = {0: (120, 190, 120), MADERA_O: MADERAS[0][0], MADERA: MADERAS[0][1], MADERA_C: MADERAS[0][2],
               CABO_O: CABOS[0][0], CABO: CABOS[0][1], LATON_O: (160, 104, 32), LATON: (248, 216, 104),
               BORDE: (32, 20, 16), PAPEL: (248, 234, 198)}
    t = lambda x0: a[:, x0:x0 + 8]
    fila = np.hstack([t(0), t(8)] + [t(16)] * 27 + [t(24), t(32), t(40)])
    caja = np.vstack([fila[:8]] + [fila[8:16]] * 4 + [fila[16:]])
    rgb = np.array([colores.get(i, (255, 0, 255)) for i in range(16)], np.uint8)[caja]
    Image.fromarray(rgb).resize((rgb.shape[1] * 4, rgb.shape[0] * 4), Image.NEAREST).save(sys.argv[1])
