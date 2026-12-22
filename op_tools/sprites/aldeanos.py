#!/usr/bin/env python3
"""Habitantes de Villa Foosha, piratas de Shanks y bandidos de Higuma en el mapa, a partir de
las láminas del usuario (op_tools/sprites/referencias/habitantes_1.webp, habitantes_2.webp,
aldeanos_ninos.webp, aldeanos_adultos.webp, bandidos.webp, piratas_shanks.webp, higuma_mapa.webp).

Cada uno es un muñeco de Pokémon Esmeralda de 16x32 (9 fotogramas) repintado: se coge el
personaje de Esmeralda que más se parece y se le cambian los colores por zonas (pelo, camisa,
pantalón...) y, si hace falta, se le pone el sombrero o el pañuelo de la lámina.

Cada entrada:
  base     el muñeco de graphics/object_events/pics/people
  pal      {índice: (r, g, b)} colores nuevos
  zonas    [(fila0, fila1, {índice: índice})] cambios de índice por filas (contadas desde la
           primera fila con dibujo del muñeco; todos los cambios de una zona a la vez)
  dentro   igual que zonas, pero solo en los píxeles que no son el contorno
  gorro    sombrero dibujado encima de la cabeza: {"tipo": "cubo"|"ala", "colores": (borde,
           claro, oscuro), "rayas": bool, "baja": filas que tapa de la cabeza}
Lo usan npcs.py (registro) y este mismo script (PNG y paleta).
"""
import os, sys
import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
PEOPLE = os.path.join(RAIZ, "graphics/object_events/pics/people")
PICS = os.path.join(RAIZ, "graphics/object_events/pics/onepiece")
PALS = os.path.join(RAIZ, "graphics/object_events/palettes/onepiece")

# --- colores que se repiten ---
NEGRO_PELO = [(80, 72, 80), (48, 40, 48), (20, 16, 24)]
CASTANO = [(168, 112, 64), (128, 80, 40), (72, 48, 24)]
RUBIO = [(248, 216, 96), (208, 160, 48), (112, 72, 24)]
CREMA = [(240, 228, 196), (204, 184, 140), (120, 96, 64)]
MARINO = [(80, 96, 168), (48, 64, 128), (24, 32, 72)]
ROJO = [(216, 64, 56), (160, 40, 40), (88, 16, 24)]
MARRON = [(160, 104, 56), (120, 72, 40), (64, 40, 24)]


def p3(i0, cols):
    return {i0 + k: c for k, c in enumerate(cols)}


def p(**kw):
    """p(b=(..), c=(..)) -> {11: (..), 12: (..)}"""
    return {int(k, 16): v for k, v in kw.items()}


# (CONSTANTE, NombreC, datos)
ALDEANOS = [
    # ---------------- Habitantes I ----------------
    ("MAKINO", "Makino", dict(
        base="link_receptionist",
        pal={**p(a=(32, 72, 48)), 8: (248, 208, 72), 9: (200, 152, 32),
             0xb: (248, 168, 72), 0xc: (224, 112, 40), 0xd: (40, 32, 40),
             5: (160, 200, 240), 6: (104, 152, 208), 7: (56, 96, 152)},
        zonas=[(0, 4, {0xe: 8, 5: 8}),                       # pañuelo amarillo
               (5, 9, {9: 0xa, 8: 0xa}),                     # pelo verde oscuro
               (10, 13, {5: 0xb, 6: 0xc, 0xe: 0xb}),          # blusa naranja
               (14, 18, {0xc: 6, 0xb: 5, 0xe: 5})])),         # falda azul
    ("WOOP_SLAP", "WoopSlap", dict(
        base="mauville_old_man_2",
        pal={5: (208, 208, 208), 6: (152, 152, 160), 7: (40, 40, 48),
             8: (240, 208, 64), 9: (72, 144, 64),
             0xb: (240, 232, 200), 0xc: (200, 184, 144), 0xd: (80, 76, 88)},
        zonas=[(11, 16, {5: 0xb, 6: 0xc, 9: 0xc, 8: 0xb, 0xa: 7}),   # camisa crema
               (16, 20, {0xc: 0xd})],                                 # pantalón oscuro
        gorro=dict(tipo="cubo", colores=(7, 8, 9), rayas=True, baja=4))),
    ("GYORU", "Gyoru", dict(
        base="black_belt",
        pal={0xb: (88, 88, 104), 0xc: (56, 56, 72), 0xd: (24, 24, 32),
             0xe: (240, 236, 224), 5: (208, 208, 216), 6: (184, 168, 136), 7: (40, 40, 56),
             **p3(8, MARINO)},
        zonas=[(14, 19, {5: 9, 6: 9, 0xe: 8, 7: 0xa}), (18, 20, {2: 3, 3: 4})])),
    # ---------------- Habitantes II ----------------
    ("CHICKEN", "Chicken", dict(
        base="pokefan_f",
        pal={0xb: (80, 72, 80), 0xc: (48, 40, 48), 0xd: (24, 16, 24),
             8: (248, 248, 240), 9: (200, 200, 208), 0xa: (104, 104, 120),
             0xe: (48, 64, 128), 5: (208, 72, 64), 6: (160, 40, 48), 7: (88, 24, 32)},
        zonas=[(0, 3, {0xb: 8, 0xc: 9, 0xd: 0xa})],          # pañuelo blanco
        pix=[(2, 7, 0xe), (2, 8, 0xe)])),                    # el pez azul del pañuelo
    ("MINATOMO", "Minatomo", dict(
        base="black_belt",
        pal={0xb: (80, 72, 80), 0xc: (48, 40, 48), 0xd: (20, 16, 24),
             0xe: (240, 236, 224), 5: (208, 208, 216), 7: (24, 24, 56),
             6: (200, 160, 96), **p3(8, MARINO)},
        zonas=[(10, 14, {0xe: 8, 5: 9, 6: 0xa}),
               (15, 16, {0xe: 8, 5: 9, 6: 0xa, 0xa: 6, 9: 6, 8: 6}),
               (17, 19, {0xe: 8, 5: 9, 6: 0xa})],
        pix=[(8, 5, 0xc)])),                                 # la cicatriz
    # ---------------- Niños ----------------
    ("NINO", "Nino", dict(
        base="boy_1",
        pal={0xb: (168, 112, 64), 0xc: (128, 80, 40), 0xd: (72, 48, 24),
             5: (104, 144, 224), 6: (64, 96, 184), 7: (32, 48, 112),
             8: (232, 208, 152), 9: (200, 168, 112), 0xa: (120, 96, 56)})),
    ("NINA", "Nina", dict(
        base="twin",
        pal={8: (248, 144, 168), 9: (208, 88, 120), 0xa: (120, 40, 64),
             0xb: (168, 104, 64), 0xc: (120, 72, 40), 0xd: (64, 40, 24),
             5: (248, 176, 192), 6: (224, 128, 152), 7: (144, 64, 88)})),
    # ---------------- Adultos ----------------
    ("HOMBRE_1", "Hombre1", dict(
        base="man_2",
        pal={0xb: (168, 112, 64), 0xc: (128, 80, 40), 0xd: (72, 48, 24),
             8: (176, 208, 240), 9: (120, 160, 216), 0xa: (56, 80, 128),
             5: (216, 192, 144), 6: (168, 144, 96)},
        zonas=[(10, 14, {6: 0xe, 7: 9}), (15, 17, {9: 5, 0xa: 6})])),
    ("HOMBRE_2", "Hombre2", dict(
        base="man_4",
        pal={5: (96, 80, 72), 6: (64, 52, 48), 7: (32, 24, 24),
             0xb: (144, 176, 88), 0xc: (104, 136, 56), 0xd: (56, 80, 32),
             9: (120, 80, 40), 0xa: (72, 48, 24)})),
    ("MUJER_1", "Mujer1", dict(
        base="woman_1",
        pal={0xb: (176, 120, 72), 0xc: (128, 80, 48), 0xd: (72, 48, 24)})),
    ("MUJER_2", "Mujer2", dict(
        base="woman_2",
        pal={0xc: (88, 72, 72), 0xd: (40, 32, 36),
             8: (240, 224, 184), 9: (200, 176, 128), 0xa: (96, 72, 56),
             0xb: (152, 104, 64), 5: (120, 168, 88), 6: (80, 128, 56)},
        zonas=[(0, 9, {0xb: 0xc}), (14, 19, {8: 0xb, 9: 4, 0xe: 5, 5: 6})])),
    # ---------------- Bandidos de Higuma ----------------
    ("BANDIDO", "Bandido", dict(
        base="team_aqua/aqua_member_m",
        pal={5: (168, 112, 64), 6: (120, 72, 40), 7: (56, 32, 16),
             0xb: (240, 224, 192), 0xe: (248, 240, 216), 0xc: (152, 96, 56), 0xd: (96, 56, 32),
             8: (128, 128, 80), 9: (88, 88, 56)},
        zonas=[(0, 6, {0xe: 5, 0xb: 6}), (16, 19, {5: 8, 6: 9})])),
    ("BANDIDO_2", "Bandido2", dict(
        base="hiker",
        pal={5: (152, 96, 56), 6: (112, 64, 40), 7: (64, 40, 24),
             8: (176, 56, 64), 9: (128, 32, 48), 0xa: (72, 16, 32),
             0xb: (232, 216, 176), 0xc: (120, 120, 128), 0xd: (64, 64, 72)},
        zonas=[(7, 12, {0xc: 6, 0xd: 7}), (11, 12, {8: 0xb})])),
    ("BANDIDO_3", "Bandido3", dict(
        base="man_5",
        pal={**p3(5, RUBIO), 0xb: (240, 224, 184), 0xc: (200, 176, 128), 0xd: (88, 56, 32),
             8: (120, 152, 72), 9: (80, 112, 48), 0xa: (40, 64, 24)},
        zonas=[(10, 11, {0xb: 8, 0xc: 9, 0xd: 0xa}), (12, 14, {6: 0xc}), (15, 19, {9: 4, 0xa: 0xd, 6: 4})])),
    ("BANDIDO_4", "Bandido4", dict(
        base="boy_3",
        pal={5: (80, 72, 80), 6: (48, 40, 48), 7: (16, 16, 24),
             8: (152, 104, 64), 9: (112, 72, 40), 0xa: (64, 40, 24), 0xc: (168, 168, 176)},
        zonas=[(10, 10, {4: 0xc, 3: 0xc})])),
    # ---------------- Piratas de Shanks ----------------
    ("MARINERO", "Marinero", dict(
        base="team_aqua/aqua_member_m",
        pal={**p3(5, ROJO), 0xb: (240, 240, 232), 0xe: (255, 255, 255),
             0xc: (208, 208, 216), 0xd: (144, 144, 160), 8: (64, 64, 72), 9: (40, 40, 48)},
        zonas=[(0, 6, {0xe: 5, 0xb: 6}), (14, 15, {0xd: 6, 0xc: 5}), (16, 19, {5: 8, 6: 9})])),
    ("VIGIA", "Vigia", dict(
        base="man_5",
        pal={**p3(5, RUBIO), 0xb: (80, 80, 96), 0xc: (56, 56, 72), 0xd: (32, 32, 40),
             0xe: (248, 248, 240), 8: (176, 120, 64), 9: (120, 80, 48), 0xa: (72, 48, 24)},
        zonas=[(12, 14, {6: 0xe}), (15, 15, {9: 8})],
        gorro=dict(tipo="ala", colores=(0xa, 8, 9), rayas=False, baja=4))),
    ("ARTILLERO", "Artillero", dict(
        base="hiker",
        pal={**p3(5, ROJO), **p3(8, MARRON), 0xc: (80, 72, 72), 0xd: (48, 40, 40),
             0xe: (32, 24, 24)},
        zonas=[(7, 12, {0xc: 0xe, 0xd: 0xe})])),
    ("GRUMETE", "Grumete", dict(
        base="boy_1",
        pal={0xb: (240, 112, 64), 0xc: (200, 64, 40), 0xd: (112, 32, 24),
             5: (176, 64, 72), 6: (128, 40, 56), 7: (72, 24, 32),
             9: (136, 96, 56), 0xa: (80, 56, 32), 8: (120, 152, 216)},
        zonas=[(10, 11, {4: 8})])),
    # ---------------- Higuma ----------------
    ("HIGUMA", "Higuma", dict(
        base="team_aqua/archie",
        pal={8: (80, 72, 72), 9: (56, 48, 48), 0xa: (24, 20, 20),
             0xc: (176, 48, 56), 0xb: (232, 184, 72), 0xd: (112, 24, 32)},
        zonas=[(0, 6, {0xe: 8})],
        dentro=[(11, 17, {0xf: 0xc, 0xd: 0xd})])),
]
NOMBRES = {n for _, n, _ in ALDEANOS}


def borde(a, y, x):
    h, w = a.shape
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        yy, xx = y + dy, x + dx
        if not (0 <= yy < h and 0 <= xx < w) or a[yy, xx] == 0:
            return True
    return False


def gorro(fr, g):
    """Sombrero encima de la cabeza del fotograma (16x32)."""
    filas = np.nonzero(fr.any(axis=1))[0]
    y0 = filas.min()
    baja = g["baja"]
    xs = np.nonzero(fr[y0 + baja])[0]
    x0, x1 = xs.min(), xs.max()
    if g["tipo"] == "cubo":
        x0, x1 = x0 + 1, x1 - 1
    ob, cl, os_ = g["colores"]
    fr[y0:y0 + baja] = 0                                   # quita el pelo que sobresale
    top = y0 - 1
    for k, y in enumerate(range(top, y0 + baja)):
        a, b = (x0 + 1, x1 - 1) if k == 0 else (x0, x1)
        for x in range(a, b + 1):
            if k == 0 or x in (a, b):
                fr[y, x] = ob
            else:
                fr[y, x] = (cl if (y % 2 == 0) else os_) if g["rayas"] else (cl if x < (x0 + x1) // 2 + 1 else os_)
    ala = y0 + baja
    ext = 2 if g["tipo"] == "ala" else 1
    for x in range(max(0, x0 - ext), min(15, x1 + ext) + 1):
        fr[ala, x] = ob if x in (max(0, x0 - ext), min(15, x1 + ext)) else (os_ if g["tipo"] == "ala" else cl)
    if g["tipo"] == "ala":
        for x in range(max(0, x0 - ext), min(15, x1 + ext) + 1):
            if fr[ala + 1, x] == 0:
                fr[ala + 1, x] = ob
    return fr


def construir(datos):
    im = Image.open(os.path.join(PEOPLE, datos["base"] + ".png"))
    a = np.array(im).copy()
    pal = im.getpalette()[:48]
    cols = [tuple(pal[i:i + 3]) for i in range(0, 48, 3)]
    for k, v in datos.get("pal", {}).items():
        cols[k] = v
    frames = []
    for f in range(9):
        fr = a[:, f * 16:(f + 1) * 16].copy()
        filas = np.nonzero(fr.any(axis=1))[0]
        top = filas.min()
        orig = fr.copy()
        for y0, y1, m in datos.get("zonas", []):
            for y in range(top + y0, min(32, top + y1 + 1)):
                for x in range(16):
                    v = orig[y, x]
                    if v in m:
                        fr[y, x] = m[v]
            orig = fr.copy()
        for y0, y1, m in datos.get("dentro", []):
            for y in range(top + y0, min(32, top + y1 + 1)):
                for x in range(16):
                    v = orig[y, x]
                    if v in m and not borde(orig, y, x):
                        fr[y, x] = m[v]
        if f in (0, 3, 4):                                 # detalles solo de frente
            for y, x, i in datos.get("pix", []):
                if fr[top + y, x] != 0:
                    fr[top + y, x] = i
        if "gorro" in datos:
            fr = gorro(fr, datos["gorro"])
        frames.append(fr)
    return np.hstack(frames), cols


def jasc(path, cols):
    with open(path, "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n")
        for c in cols:
            f.write("%d %d %d\n" % c)


def main():
    os.makedirs(PICS, exist_ok=True)
    for _c, n, datos in ALDEANOS:
        arr, cols = construir(datos)
        im = Image.fromarray(arr.astype(np.uint8), "P")
        im.putpalette([v for c in cols for v in c] + [0] * (768 - 48))
        im.save(os.path.join(PICS, n.lower() + ".png"))
        jasc(os.path.join(PALS, n.lower() + ".pal"), cols)
    print("aldeanos:", len(ALDEANOS))
    if "--preview" in sys.argv:
        S = sys.argv[-1]
        E = 4
        c = Image.new("RGB", (9 * 16 * E + 10, len(ALDEANOS) * 32 * E), (120, 184, 96))
        orden = [0, 3, 4, 1, 5, 6, 2, 7, 8]
        for r, (_c, n, _d) in enumerate(ALDEANOS):
            im = Image.open(os.path.join(PICS, n.lower() + ".png"))
            idx = np.array(im)
            rgba = im.convert("RGBA")
            for j, k in enumerate(orden):
                fr = rgba.crop((k * 16, 0, k * 16 + 16, 32)).resize((16 * E, 32 * E), 0)
                m = Image.fromarray(((idx[:, k * 16:k * 16 + 16] != 0) * 255).astype("uint8")).resize((16 * E, 32 * E), 0)
                c.paste(fr, (j * 16 * E, r * 32 * E), m)
        c.save(S)


if __name__ == "__main__":
    main()
