#!/usr/bin/env python3
"""El resto de posturas del jugador (bici, pesca, usar una técnica en el mapa, regar,
decorar y surf) pasadas de Brendan a LUFFY, igual que su andar y correr
(op_tools/sprites/luffy_overworld.py): sombrero de paja, ojos, chaleco sin mangas,
pantalón azul y sandalias.

Cada fotograma se mira solo: se busca la copa del gorro de Brendan (la primera fila con
4 píxeles seguidos), se compara la cabeza con las de Brendan andando (abajo, arriba,
izquierda y derecha) y se le pone encima el sombrero de esa vista.
Lee los originales de Brendan desde git (commit anterior a la conversión) si existen en
op_tools/sprites/originales/brendan_<nombre>.png; si no, guarda allí una copia la primera vez.
Uso: python3 op_tools/sprites/luffy_posturas.py
"""
import os, shutil, sys
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import luffy_overworld as LO

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
BASE = os.path.join(RAIZ, "graphics/object_events/pics/people/brendan")
ORIG = os.path.join(RAIZ, "op_tools/sprites/originales")
HOJAS = {"acro_bike": 32, "mach_bike": 32, "field_move": 32, "fishing": 32,
         "surfing": 32, "watering": 32, "decorating": 16}
GORRO = (5, 9, 10, 11, 14)


def copa(f):
    """Fila y centro de la copa del gorro (la primera fila con 4 píxeles seguidos)."""
    for y in range(f.shape[0]):
        fila = f[y] != 0
        x = 0
        while x < len(fila):
            if fila[x]:
                x1 = x
                while x1 < len(fila) and fila[x1]:
                    x1 += 1
                if x1 - x >= 4:
                    return y, (x + x1) / 2
                x = x1
            else:
                x += 1
    return None, None


def cabeza(f, y, cx):
    """Ventana de 16x10 de la cabeza, centrada en la copa."""
    v = np.zeros((10, 16), np.uint8)
    x0 = int(round(cx - 8))
    for j in range(10):
        for i in range(16):
            yy, xx = y + j, x0 + i
            if 0 <= yy < f.shape[0] and 0 <= xx < f.shape[1]:
                v[j, i] = f[yy, xx]
    return v


def referencias():
    w = np.array(Image.open(os.path.join(ORIG, "brendan_walking.png")))
    refs = []
    for k, (nombre, tpl) in enumerate((("abajo", LO.HAT_DOWN), ("arriba", LO.HAT_UP), ("lado", LO.HAT_SIDE))):
        f = w[:, k * 16:(k + 1) * 16]
        y, cx = copa(f)
        refs.append((nombre, cabeza(f, y, cx), LO.parse(tpl), cx, False))
        if nombre == "lado":
            fm = f[:, ::-1]
            y, cxm = copa(fm)
            refs.append(("derecha", cabeza(fm, y, cxm), [r[::-1] for r in LO.parse(tpl)], cxm, True))
    return refs


def convertir(a, ancho, refs):
    out = a.copy()
    for k in range(a.shape[1] // ancho):
        f = out[:, k * ancho:(k + 1) * ancho]
        y, cx = copa(f)
        if y is None:
            continue
        v = cabeza(f, y, cx)
        nombre, _, tpl, cxr, _ = max(refs, key=lambda r: ((v == r[1]) & (v != 0)).sum())
        x0 = int(round(cx - cxr))
        top = y - 1
        for dy, fila in enumerate(tpl):
            for dx, ch in enumerate(fila):
                yy, xx = top + dy, x0 + dx
                if not (0 <= yy < 32 and 0 <= xx < ancho):
                    continue
                if ch == ".":
                    if f[yy, xx] in GORRO + (15, 4, 8, 12, 13):
                        f[yy, xx] = 0
                else:
                    f[yy, xx] = int(ch, 16)
        # la punta del gorro de Brendan que asoma por encima de la copa
        c0 = int(round(cx))
        for yy in range(max(0, y - 4), y):
            for xx in range(max(0, c0 - 4), min(ancho, c0 + 4)):
                if f[yy, xx] in GORRO + (8, 12, 13):
                    f[yy, xx] = 0
        for yy in range(max(0, y - 4), y):
            for xx in range(max(0, c0 - 4), min(ancho, c0 + 4)):
                if f[yy, xx] == 15:
                    vec = [f[yy + dy, xx + dx] for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1))
                           if 0 <= yy + dy < 32 and 0 <= xx + dx < ancho and (dy, dx) != (0, 0)]
                    if not any(v not in (0,) for v in vec if True) or yy == y - 1:
                        f[yy, xx] = 0
        h = top + len(tpl)
        for yy in range(h, min(32, h + 4)):            # restos del gorro bajo el ala: pelo
            for xx in range(max(0, x0), min(ancho, x0 + 16)):
                if f[yy, xx] in GORRO:
                    f[yy, xx] = 4
        for yy in range(h, min(32, h + 5)):            # ojos
            for xx in range(max(0, x0), min(ancho, x0 + 16)):
                if f[yy, xx] == 8:
                    f[yy, xx] = 6
        c = int(round(cx))
        cuerpo = [yy for yy in range(h, 32) if (f[yy, max(0, c - 6):c + 6] == 8).any()]
        if cuerpo:                                       # chaleco sin mangas
            r0 = cuerpo[0]
            for yy in range(r0, min(32, r0 + 4)):
                for xx in range(max(0, c - 8), min(ancho, c + 8)):
                    lateral = xx <= c - 5 or xx >= c + 4
                    if lateral and f[yy, xx] == 12:
                        f[yy, xx] = 2
                    elif lateral and f[yy, xx] == 13:
                        f[yy, xx] = 3
        for yy in range(26, 32):                         # pantalón azul y sandalias
            for xx in range(max(0, c - 6), min(ancho, c + 6)):
                if f[yy, xx] == 4:
                    f[yy, xx] = 7
                elif yy >= 29 and f[yy, xx] in (10, 13):
                    f[yy, xx] = 3
    return out


def main():
    os.makedirs(ORIG, exist_ok=True)
    refs = referencias()
    flat = [c for rgb in LO.LUFFY_PAL for c in rgb]
    for nombre, ancho in HOJAS.items():
        ruta = os.path.join(BASE, nombre + ".png")
        orig = os.path.join(ORIG, "brendan_" + nombre + ".png")
        if not os.path.exists(orig):
            shutil.copy(ruta, orig)
        a = np.array(Image.open(orig))
        im = Image.fromarray(convertir(a, ancho, refs), "P")
        im.putpalette(flat + [0] * (768 - len(flat)))
        im.save(ruta)
    print("posturas de LUFFY:", ", ".join(HOJAS))


if __name__ == "__main__":
    main()
