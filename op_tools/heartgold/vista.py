#!/usr/bin/env python3
"""Dibuja el mapa completo de una isla (suelo y edificios) para revisarlo sin abrir el juego.

    python3 vista.py CARPETA_DE_POKEHEARTGOLD clave salida.png
"""
import math
import os
import struct
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nsbmd
from islas import ISLAS, MUNDOS, TEXTURAS_DE_AREA, EDIFICIOS_DE_AREA

PAR = {0x10: 1, 0x20: 1, 0x21: 1, 0x22: 1, 0x23: 2, 0x24: 1, 0x25: 1, 0x26: 1, 0x27: 1, 0x28: 1,
       0x40: 1, 0x41: 0, 0x14: 1, 0: 0, 0x11: 0, 0x12: 1, 0x13: 1, 0x1b: 3}
u16, u32 = nsbmd.u16, nsbmd.u32


def s10(v):
    return v - 1024 if v & 512 else v


def s16(v):
    return v - 65536 if v & 32768 else v


def caras_de(dl):
    o, out, vs, st, prim, last = 0, [], [], (0, 0), 0, (0, 0, 0)

    def cierra():
        if prim in (0, 1):
            n = 3 if prim == 0 else 4
            out.extend(vs[k:k + n] for k in range(0, len(vs) - n + 1, n))
        elif prim == 3:
            out.extend([vs[k], vs[k + 1], vs[k + 3], vs[k + 2]] for k in range(0, len(vs) - 3, 2))
        elif prim == 2:
            out.extend(vs[k:k + 3] for k in range(len(vs) - 2))

    while o + 4 <= len(dl):
        cmds = dl[o:o + 4]
        o += 4
        for c in cmds:
            p = [u32(dl, o + 4 * k) for k in range(PAR[c])]
            o += 4 * PAR[c]
            if c == 0x40:
                prim, vs = p[0] & 3, []
            elif c == 0x41:
                cierra()
                vs = []
            elif c == 0x22:
                st = (s16(p[0] & 0xFFFF) / 16, s16(p[0] >> 16) / 16)
            elif 0x23 <= c <= 0x28:
                x, y, z = last
                if c == 0x23:
                    x, y, z = s16(p[0] & 0xFFFF), s16(p[0] >> 16), s16(p[1] & 0xFFFF)
                elif c == 0x24:
                    x, y, z = [s10((p[0] >> (10 * k)) & 1023) * 64 for k in range(3)]
                elif c == 0x25:
                    x, y = s16(p[0] & 0xFFFF), s16(p[0] >> 16)
                elif c == 0x26:
                    x, z = s16(p[0] & 0xFFFF), s16(p[0] >> 16)
                elif c == 0x27:
                    y, z = s16(p[0] & 0xFFFF), s16(p[0] >> 16)
                else:
                    d = [s10((p[0] >> (10 * k)) & 1023) for k in range(3)]
                    x, y, z = x + d[0], y + d[1], z + d[2]
                last = (x, y, z)
                vs.append(((x / 64, y / 64, z / 64), st))      # unidades de modelo x 64
    return out


def modelo_caras(d):
    """[(textura, paleta, cara)] de un NSBMD, en unidades de mundo."""
    dic = nsbmd._entradas
    s = u32(d, 16)
    m = s + u32(dic(d, s + 8)[0][1], 0)
    mat, shp = m + u32(d, m + 8), m + u32(d, m + 12)
    escala = struct.unpack_from("<i", d, m + 28)[0] / 4096 / 64

    def asigna(o):
        r = {}
        for n, v in dic(d, o):
            for k in range(v[2]):
                r[d[mat + u16(v, 0) + k]] = n
        return r

    tx, pl = asigna(mat + u16(d, mat)), asigna(mat + u16(d, mat + 2))
    formas = [shp + u32(v, 0) for _, v in dic(d, shp)]
    sbc = d[m + u32(d, m + 4):m + u32(d, m + 8)]
    i, actual, out = 0, 0, []
    while i < len(sbc):
        c = sbc[i] & 0x1F
        if c == 6:
            i += {0: 4, 1: 5, 2: 5, 3: 6}[sbc[i] >> 5]
        elif c == 2:
            i += 3
        elif c == 4:
            actual = sbc[i + 1]
            i += 2
        elif c == 5:
            so = formas[sbc[i + 1]]
            dl = d[so + u32(d, so + 8):so + u32(d, so + 8) + u32(d, so + 12)]
            for cara in caras_de(dl):
                out.append((tx.get(actual), pl.get(actual),
                            [((v[0][0] * escala, v[0][1] * escala, v[0][2] * escala), v[1]) for v in cara]))
            i += 2
        elif c == 1:
            break
        else:
            i += 1
    return out


def decodificar(tex, plt, t, p):
    """Textura indexada o con alfa -> matriz RGBA."""
    param, _, px = tex[t]
    w, h = 8 << ((param >> 20) & 7), 8 << ((param >> 23) & 7)
    fmt, transparente = (param >> 26) & 7, (param >> 29) & 1
    col = np.frombuffer(plt[p][1], "<u2").astype(int)
    rgb = np.stack([(col & 31) << 3, ((col >> 5) & 31) << 3, ((col >> 10) & 31) << 3], 1).astype(np.uint8)
    raw = np.frombuffer(px, np.uint8)
    if fmt == 3:
        idx = np.stack([raw & 15, raw >> 4], 1).reshape(-1)
    elif fmt == 2:
        idx = np.stack([(raw >> (2 * k)) & 3 for k in range(4)], 1).reshape(-1)
    elif fmt == 4:
        idx = raw
    elif fmt == 1:
        idx = raw & 31
    else:
        idx = raw & 7
    img = np.zeros((h * w, 4), np.uint8)
    img[:, :3] = rgb[np.minimum(idx, len(rgb) - 1)]
    img[:, 3] = 255
    if fmt == 1:
        img[:, 3] = (raw >> 5) * 36
    elif fmt == 6:
        img[:, 3] = (raw >> 3) * 8
    elif transparente:
        img[idx == 0, 3] = 0
    return img.reshape(h, w, 4)


def pintar(tris, ancho, alto, x_min, z_min, k=1.0):
    """Proyección inclinada 45°, como la cámara del juego. tris: [(rgba | None, 3 vértices)]"""
    c = 0.7071
    img = np.zeros((alto, ancho, 3), np.uint8)
    zb = np.full((alto, ancho), -1e18)
    for tx, t in tris:
        s = np.array([((v[0][0] - x_min) * k, (v[0][2] - z_min - (v[0][1] - 16)) * k, v[0][1] * c + v[0][2] * c)
                      for v in t])
        x0, y0 = max(int(s[:, 0].min()), 0), max(int(s[:, 1].min()), 0)
        x1, y1 = min(int(s[:, 0].max()) + 1, ancho), min(int(s[:, 1].max()) + 1, alto)
        if x1 <= x0 or y1 <= y0:
            continue
        den = (s[1, 1] - s[2, 1]) * (s[0, 0] - s[2, 0]) + (s[2, 0] - s[1, 0]) * (s[0, 1] - s[2, 1])
        if abs(den) < 1e-9:
            continue
        X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5)
        l0 = ((s[1, 1] - s[2, 1]) * (X - s[2, 0]) + (s[2, 0] - s[1, 0]) * (Y - s[2, 1])) / den
        l1 = ((s[2, 1] - s[0, 1]) * (X - s[2, 0]) + (s[0, 0] - s[2, 0]) * (Y - s[2, 1])) / den
        l2 = 1 - l0 - l1
        z = l0 * s[0, 2] + l1 * s[1, 2] + l2 * s[2, 2]
        sel = (l0 >= -.001) & (l1 >= -.001) & (l2 >= -.001) & (z > zb[y0:y1, x0:x1])
        if tx is None or not sel.any():
            continue
        u = l0 * t[0][1][0] + l1 * t[1][1][0] + l2 * t[2][1][0]
        v = l0 * t[0][1][1] + l1 * t[1][1][1] + l2 * t[2][1][1]
        col = tx[np.floor(v).astype(int) % tx.shape[0], np.floor(u).astype(int) % tx.shape[1]]
        sel &= col[..., 3] > 0
        img[y0:y1, x0:x1][sel] = col[..., :3][sel]
        zb[y0:y1, x0:x1][sel] = z[sel]
    return Image.fromarray(img)


def vista(destino, clave, salida):
    base = os.path.join(destino, "files", "a", "0")
    lee = lambda *p: nsbmd.narc_leer(open(os.path.join(base, *p), "rb").read())[0]
    lands, mapas_tex, modelos, paquetes = lee("6", "5"), lee("4", "4"), lee("4", "0"), lee("7", "0")
    isla = next(i for i in ISLAS if i["clave"] == clave)
    mundo = MUNDOS[isla["mundo"]]
    tex = TEXTURAS_DE_AREA[mundo["area"]]
    casas = EDIFICIOS_DE_AREA[mundo["area"]]
    suelo_tex = nsbmd.texturas(mapas_tex[tex], u32(mapas_tex[tex], 16))
    casas_tex = nsbmd.texturas(paquetes[casas], u32(paquetes[casas], 16))
    m = open(os.path.join(destino, "files", "fielddata", "mapmatrix", "map_matrix", mundo["matriz"] + ".bin"), "rb").read()
    w, h = isla["ancho"], isla["alto"]
    todos = struct.unpack_from("<%dH" % (mundo["ancho"] * mundo["alto"]), m, len(m) - 2 * mundo["ancho"] * mundo["alto"])
    indices = [todos[(isla["cz"] + y) * mundo["ancho"] + isla["cx"] + x] for y in range(h) for x in range(w)]
    cache, tris = {}, []

    def anade(caras, fuente, dx, dy, dz):
        for t, p, cara in caras:
            tx = None
            if t in fuente[0] and p in fuente[1]:
                k = (id(fuente), t, p)
                if k not in cache:
                    cache[k] = decodificar(fuente[0], fuente[1], t, p)
                tx = cache[k]
            v = [((c[0][0] + dx, c[0][1] + dy, c[0][2] + dz), c[1]) for c in cara]
            for a in ((0, 1, 2), (0, 2, 3))[:len(v) - 2]:
                tris.append((tx, [v[j] for j in a]))

    for n, ind in enumerate(indices):
        x = lands[ind]
        p, b, mdl = struct.unpack_from("<3I", x, 0)
        o = 20 + u16(x, 18)
        dx, dz = 512 * (n % w), 512 * (n // w)
        anade(modelo_caras(x[o + p + b:o + p + b + mdl]), suelo_tex, dx, 0, dz)
        for e in range(b // 48):
            mid, px, py, pz = struct.unpack_from("<I3i", x, o + p + 48 * e)
            anade(modelo_caras(modelos[mid]), casas_tex, dx + px / 4096, py / 4096, dz + pz / 4096)
    pintar(tris, 512 * w, 512 * h, -256, -256).save(salida)


if __name__ == "__main__":
    vista(*sys.argv[1:4])
