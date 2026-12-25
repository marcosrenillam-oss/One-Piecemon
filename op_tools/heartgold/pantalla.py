#!/usr/bin/env python3
"""Pantalla de abajo en modo pirata (dibujo propio): en el mapa, un timón sobre pergamino y
cubierta de tablas. Se ejecuta sobre la carpeta de pokeheartgold:

    python3 pantalla.py CARPETA            (o  python3 pantalla.py CARPETA vista.png)
"""
import math
import os
import struct
import sys

import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import nsbmd

ANCHO, ALTO = 256, 192

# los 16 colores de la fila de paleta que usa el fondo (el 0 es el de respaldo del juego)
COLORES = [
    None,                   # 0: se conserva
    (40, 24, 16),           # 1 contorno
    (88, 52, 28),           # 2 madera oscura
    (128, 80, 40),          # 3 madera
    (160, 108, 56),         # 4 madera clara
    (192, 140, 80),         # 5 brillo
    (232, 208, 152),        # 6 pergamino
    (216, 188, 128),        # 7 veta del pergamino
    (184, 148, 96),         # 8 sombra del pergamino
    (248, 232, 184),        # 9 luz del pergamino
    (152, 40, 40),          # 10 rojo
    (208, 168, 64),         # 11 latón
    (248, 216, 112),        # 12 latón claro
    (56, 88, 112),          # 13 azul tinta
    (104, 68, 36),          # 14 junta
    (248, 248, 232),        # 15 blanco
]


def lz10(d):
    """Compresión LZ77 de la BIOS (tipo 0x10)."""
    out = bytearray(struct.pack("<I", 0x10 | len(d) << 8))
    p = 0
    while p < len(d):
        marca, bloque, bits = len(out), bytearray(), 0
        out.append(0)
        for b in range(8):
            if p >= len(d):
                break
            largo, dist = 0, 0
            for q in range(max(0, p - 4096), p - 1):       # distancia mínima 2 (vale para VRAM)
                k = 0
                while k < 18 and p + k < len(d) and d[q + k] == d[p + k]:
                    k += 1
                if k > largo:
                    largo, dist = k, p - q
                    if k == 18:
                        break
            if largo >= 3:
                bits |= 0x80 >> b
                bloque += bytes([(largo - 3) << 4 | (dist - 1) >> 8, (dist - 1) & 255])
                p += largo
            else:
                bloque.append(d[p])
                p += 1
        out[marca] = bits
        out += bloque
    while len(out) % 4:
        out.append(0)
    return bytes(out)


def abre(m):
    """Descomprime LZ77 (tipo 0x10); si no lo está, lo devuelve tal cual."""
    if m[0] != 0x10:
        return bytearray(m)
    d = m[1] | m[2] << 8 | m[3] << 16
    out, p = bytearray(), 4
    while len(out) < d:
        f = m[p]
        p += 1
        for b in range(8):
            if len(out) >= d:
                break
            if f & (0x80 >> b):
                largo, dist = (m[p] >> 4) + 3, ((m[p] & 15) << 8 | m[p + 1]) + 1
                p += 2
                for _ in range(largo):
                    out.append(out[-dist])
            else:
                out.append(m[p])
                p += 1
    return out


def timon_de_combate(phg):
    """La pantalla de espera del combate: el timón en lugar de la Pokéball, con sus mismos
    colores (9 relleno, 14 borde, 11 fondo). Solo se tocan las casillas que ninguna otra
    pantalla usa."""
    ruta = os.path.join(phg, "files", "a", "0", "0", "7")
    narc, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    narc = list(narc)
    cg, sc = abre(narc[28]), abre(narc[43])
    mapa = list(struct.unpack_from("<1024H", sc, 36))
    otras = set()
    for i in (36, 41, 37, 38, 42, 39):
        otras |= {e & 0x3FF for e in struct.unpack_from("<1024H", abre(narc[i]), 36)}
    relleno = mapa[32 * 4]                      # la casilla lisa del fondo
    libres = sorted({e & 0x3FF for e in mapa[32 * 3:32 * 21]} - otras - {relleno & 0x3FF})

    a = np.full((ALTO, ANCHO), 11, np.uint8)
    cx, cy, radio = 128.0, 96.0, math.pi / 4
    for y in range(40, 152):
        for x in range(72, 184):
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            r, ang = math.hypot(dx, dy), math.atan2(dy, dx)
            lado = r * math.sin(abs((ang + radio / 2) % radio - radio / 2))
            c = None
            if 24 <= r <= 33:
                c = 14 if r < 26 or r > 31 else 9
            elif 8 < r < 24 and lado <= 3.5:
                c = 14 if lado > 2 else 9
            elif 33 < r <= 45:
                grueso = 2.5 if r < 36 else 4.0 if r < 42 else 4.0 - (r - 42) * 0.8
                if lado <= grueso:
                    c = 14 if lado > grueso - 1.5 or r > 43.5 else 9
            if r <= 9:
                c = 14 if r > 7 or 2 < r <= 4 else 9 if r > 4 else 11
            if c is not None:
                a[y, x] = c

    celdas = [(tx, ty) for ty in range(40 // 8, 152 // 8) for tx in range(72 // 8, 184 // 8)]
    vistos = {}
    for tx, ty in celdas:
        t = a[8 * ty:8 * ty + 8, 8 * tx:8 * tx + 8]
        if (t == 11).all():
            mapa[32 * ty + tx] = relleno
            continue
        if t.tobytes() not in vistos:
            assert libres, "no quedan casillas para el timón"
            n = libres.pop(0)
            f = t.reshape(64)
            cg[48 + 32 * n:80 + 32 * n] = bytes(int(f[k]) | int(f[k + 1]) << 4 for k in range(0, 64, 2))
            for h in (0, 1):
                for v in (0, 1):
                    vistos.setdefault(t[::-1 if v else 1, ::-1 if h else 1].tobytes(), n | h << 10 | v << 11)
        mapa[32 * ty + tx] = vistos[t.tobytes()]
    struct.pack_into("<1024H", sc, 36, *mapa)
    narc[28] = lz10(bytes(cg)) if narc[28][0] == 0x10 else bytes(cg)
    narc[43] = lz10(bytes(sc)) if narc[43][0] == 0x10 else bytes(sc)
    open(ruta, "wb").write(nsbmd.narc_escribir(narc, fnt))
    return a


def campo():
    """256x192 en índices de COLORES: cubierta de tablas, pergamino y timón."""
    a = np.zeros((ALTO, ANCHO), np.uint8)
    # tablas horizontales de 16 px
    for y in range(ALTO):
        for x in range(ANCHO):
            f = y % 16
            c = 3
            if f == 0:
                c = 4
            elif f == 15:
                c = 14
            elif f in (5, 11) and (x // 8) % 4 == 1:
                c = 2
            junta = 64 if (y // 16) % 2 else 192
            if x % 256 == junta:
                c = 14
            elif x % 256 in (junta - 4, junta + 4) and f == 7:
                c = 1
            a[y, x] = c

    # pergamino
    x0, y0, x1, y1 = 8, 8, 160, 184
    for y in range(y0, y1):
        for x in range(x0, x1):
            d = min(x - x0, x1 - 1 - x, y - y0, y1 - 1 - y)
            if (x - x0 < 8 or x1 - 1 - x < 8) and (y - y0 < 8 or y1 - 1 - y < 8):
                # esquinas redondeadas
                ex = x0 + 7.5 if x - x0 < 8 else x1 - 8.5
                ey = y0 + 7.5 if y - y0 < 8 else y1 - 8.5
                r = math.hypot(x - ex, y - ey)
                if r > 8:
                    continue
                d = min(d, int(8 - r))
            if d == 0:
                c = 1
            elif d <= 2:
                c = 8
            elif d == 3:
                c = 9
            elif d == 5:
                c = 10
            else:
                c = 7 if (x % 8, y % 8) in ((1, 2), (5, 6)) else 6
            a[y, x] = c

    # timón, centrado en un cruce de casillas para aprovechar los espejos
    cx, cy = 84.0 - 4, 96.0
    for y in range(y0 + 8, y1 - 8):
        for x in range(x0 + 8, x1 - 8):
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            r, ang = math.hypot(dx, dy), math.atan2(dy, dx)
            radio = math.pi / 4
            giro = abs((ang + radio / 2) % radio - radio / 2)     # separación al radio más cercano
            lado = r * math.sin(giro)
            c = None
            if 34 <= r <= 46:                                     # aro
                c = 1 if r < 35.5 or r > 44.5 else (5 if r > 42 else 3 if r > 37 else 2)
                if 39 <= r <= 40.5:
                    c = 11
            elif r < 34 and r > 12 and lado <= 4.5:               # radios
                c = 1 if lado > 3.2 else (5 if lado < 1 else 3)
            elif 46 < r <= 62:                                    # cabillas
                grueso = 3.0 if r < 50 else 4.8 if r < 58 else 4.8 - (r - 58) * 0.8
                if lado <= grueso:
                    c = 1 if lado > grueso - 1.3 or r > 60.8 else (5 if lado < 1.2 else 4)
            if r <= 13:                                           # buje de latón
                c = 1 if r > 11.5 else (11 if r > 6 else 12 if r > 3.5 else 1 if r > 2.2 else 10)
            if c is not None:
                a[y, x] = c

    # listón con remaches entre el pergamino y los botones
    for y in range(ALTO):
        for x in range(164, 172):
            c = 1 if x in (164, 171) else (4 if x == 165 else 2)
            if y % 32 in (15, 16) and x in (167, 168):
                c = 12 if y % 32 == 15 else 11
            a[y, x] = c
    return a


def casillas(a, maximo):
    """Parte la imagen en casillas de 8x8 sin repetidas (contando los espejos) y devuelve
    (casillas, mapa de 32 columnas)."""
    lista, vistos, mapa = [], {}, []
    for ty in range(a.shape[0] // 8):
        for tx in range(a.shape[1] // 8):
            t = a[8 * ty:8 * ty + 8, 8 * tx:8 * tx + 8]
            clave = t.tobytes()
            if clave not in vistos:
                n = len(lista)
                lista.append(t)
                for h in (0, 1):
                    for v in (0, 1):
                        g = t[::-1 if v else 1, ::-1 if h else 1]
                        vistos.setdefault(g.tobytes(), n | h << 10 | v << 11)
            mapa.append(vistos[clave])
    assert len(lista) <= maximo, "demasiadas casillas: %d de %d" % (len(lista), maximo)
    return lista, mapa


def _bgr(c):
    return (c[0] >> 3) | (c[1] >> 3) << 5 | (c[2] >> 3) << 10


def poner(phg, ruta_narc, paleta, dibujo, pantalla, imagen):
    """Cambia un fondo (NCLR + NCGR y NSCR comprimidos) por 'imagen', en la fila 0 de la paleta."""
    ruta = os.path.join(phg, ruta_narc)
    narc, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    narc = list(narc)
    pal = bytearray(narc[paleta])
    for i, c in enumerate(COLORES):
        if c:
            struct.pack_into("<H", pal, 40 + 2 * i, _bgr(c))
    narc[paleta] = bytes(pal)

    cg = abre(narc[dibujo])
    total = struct.unpack_from("<I", cg, 40)[0]
    sc = abre(narc[pantalla])
    entradas = struct.unpack_from("<I", sc, 32)[0] // 2
    del_fondo = {e & 0x3FF for e in struct.unpack_from("<%dH" % entradas, sc, 36)}
    # la casilla 0 es la transparente de todas las capas; las pintadas que este fondo no usa
    # son de los botones
    libres = [i for i in range(1, total // 32) if i in del_fondo or not any(cg[48 + 32 * i:80 + 32 * i])]

    lista, mapa = casillas(imagen, len(libres))
    for n, t in zip(libres, lista):
        f = t.reshape(64)
        cg[48 + 32 * n:80 + 32 * n] = bytes(int(f[k]) | int(f[k + 1]) << 4 for k in range(0, 64, 2))
    narc[dibujo] = lz10(bytes(cg))

    for i in range(entradas):
        e = mapa[i] if i < len(mapa) else mapa[0]
        struct.pack_into("<H", sc, 36 + 2 * i, libres[e & 0x3FF] | e & 0xC00)
    narc[pantalla] = lz10(bytes(sc))
    open(ruta, "wb").write(nsbmd.narc_escribir(narc, fnt))
    return len(lista)


def construir(phg):
    n = poner(phg, "files/a/0/1/4", 7, 8, 9, campo())
    timon_de_combate(phg)
    print("pantalla de abajo: timón en el mapa (%d casillas) y en el combate" % n)


if __name__ == "__main__":
    if len(sys.argv) > 2:           # solo la vista previa
        a = campo()
        rgb = np.array([(0, 0, 0)] + COLORES[1:], np.uint8)[a]
        Image.fromarray(rgb).resize((ANCHO * 3, ALTO * 3), Image.NEAREST).save(sys.argv[2])
        print(len(casillas(a, 4096)[0]), "casillas")
    else:
        construir(sys.argv[1])
