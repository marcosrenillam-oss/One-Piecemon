#!/usr/bin/env python3
"""Transición de entrada al combate: la bandera pirata de los Sombrero de Paja
(calavera con sombrero de paja y tibias cruzadas) que aparece ondeando sobre el
mapa, en lugar del logo del Team Aqua.

Genera graphics/battle_transitions/team_aqua.png (teselas), team_aqua.bin (mapa
32x32, paleta 15) y evil_team.pal. Se usa con B_TRANSITION_AQUA.
Uso: python3 op_tools/sprites/transicion.py [vista.png]
"""
import os
import struct
import sys

import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
D = os.path.join(RAIZ, "graphics/battle_transitions")
W, H = 240, 160

PAL = [(0, 0, 0), (28, 18, 16), (250, 246, 232), (214, 206, 186), (156, 146, 128),
       (250, 220, 104), (226, 178, 58), (166, 118, 34), (210, 36, 36), (130, 18, 26),
       (16, 12, 12), (120, 84, 40), (0, 0, 0), (0, 0, 0), (0, 0, 0), (255, 255, 255)]
CONT, HUESO, HUESO_M, HUESO_S, PAJA, PAJA_M, PAJA_S, CINTA, CINTA_S, NEGRO = range(1, 11)

yy, xx = np.mgrid[0:H, 0:W].astype(float)


def elipse(cx, cy, rx, ry):
    return ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1.0


def capsula(x0, y0, x1, y1, r):
    dx, dy = x1 - x0, y1 - y0
    t = np.clip(((xx - x0) * dx + (yy - y0) * dy) / (dx * dx + dy * dy), 0, 1)
    return (xx - (x0 + t * dx)) ** 2 + (yy - (y0 + t * dy)) ** 2 <= r * r


def mover(m, dx, dy):
    out = np.zeros_like(m)
    ys = slice(max(dy, 0), H + min(dy, 0)); yd = slice(max(-dy, 0), H + min(-dy, 0))
    xs = slice(max(dx, 0), W + min(dx, 0)); xd = slice(max(-dx, 0), W + min(-dx, 0))
    out[ys, xs] = m[yd, xd]
    return out


def borde(m):
    vec = mover(m, 1, 0) & mover(m, -1, 0) & mover(m, 0, 1) & mover(m, 0, -1)
    return m & ~vec


def pintar(img, m, claro, medio, sombra):
    """Rellena con luz desde arriba-izquierda y perfila el borde."""
    img[m] = medio
    img[m & ~mover(m, 3, 3)] = claro
    img[m & ~mover(m, -4, -4)] = sombra
    img[borde(m)] = CONT


def tibia(x0, y0, x1, y1):
    v = np.array([x1 - x0, y1 - y0], float); v /= np.hypot(*v)
    n = np.array([-v[1], v[0]])
    m = capsula(x0, y0, x1, y1, 6)
    for (px, py) in ((x0, y0), (x1, y1)):
        for s in (-1, 1):
            m |= elipse(px + n[0] * 6 * s - v[0] * 2 * (1 if (px, py) == (x0, y0) else -1),
                        py + n[1] * 6 * s - v[1] * 2 * (1 if (px, py) == (x0, y0) else -1), 8, 8)
    return m


def dibujar():
    img = np.zeros((H, W), np.uint8)
    # tibias cruzadas por detrás
    pintar(img, tibia(62, 44, 178, 138), HUESO, HUESO_M, HUESO_S)
    pintar(img, tibia(178, 44, 62, 138), HUESO, HUESO_M, HUESO_S)
    # calavera: cráneo + mandíbula
    craneo = elipse(120, 82, 36, 32)
    mand = (np.abs(xx - 120) <= 21) & (yy >= 96) & (yy <= 120) & elipse(120, 104, 24, 18)
    calavera = craneo | mand
    pintar(img, calavera, HUESO, HUESO_M, HUESO_S)
    # pómulos marcados
    img[borde(mand) & ~craneo] = CONT
    # cuencas, nariz y dientes
    for cx in (105, 135):
        ojo = elipse(cx, 86, 10, 11)
        img[ojo] = NEGRO
        img[elipse(cx - 3, 82, 2.5, 2.5)] = HUESO_S
    nariz = (yy >= 97) & (yy <= 105) & (np.abs(xx - 120) <= (yy - 96) * 0.6)
    img[nariz] = NEGRO
    dientes = (yy >= 109) & (yy <= 118) & (np.abs(xx - 120) <= 15)
    img[dientes & ((xx.astype(int) - 105) % 6 == 0)] = CONT
    img[(yy == 113) & (np.abs(xx - 120) <= 15)] = CONT
    # sombrero de paja: copa y ala con cinta roja
    copa = elipse(120, 58, 30, 20) & (yy <= 64)
    ala = elipse(120, 64, 62, 11)
    sombrero = copa | ala
    pintar(img, sombrero, PAJA, PAJA_M, PAJA_S)
    img[borde(ala) & ~mover(ala, 0, 0) | (borde(ala) & ~copa)] = CONT
    cinta = copa & (yy >= 54) & (yy <= 61) & ~borde(copa)
    img[cinta] = CINTA
    img[cinta & (yy >= 59)] = CINTA_S
    # trenzado de la paja
    trenza = sombrero & ~borde(sombrero) & ~cinta & (((xx.astype(int) + yy.astype(int) * 2) % 9) == 0)
    img[trenza & (img == PAJA_M)] = PAJA_S
    return img


def teselar(img):
    teselas = [bytes(64)]
    mapa = []
    for ty in range(32):
        for tx in range(32):
            if ty >= 20 or tx >= 30:
                mapa.append(0xF000)
                continue
            t = img[ty * 8:(ty + 1) * 8, tx * 8:(tx + 1) * 8].astype(np.uint8).tobytes()
            if t not in teselas:
                teselas.append(t)
            mapa.append(0xF000 | teselas.index(t))
    return teselas, mapa


def main():
    img = dibujar()
    teselas, mapa = teselar(img)
    assert len(teselas) <= 256, len(teselas)
    filas = (len(teselas) + 7) // 8
    hoja = np.zeros((filas * 8, 64), np.uint8)
    for i, t in enumerate(teselas):
        hoja[(i // 8) * 8:(i // 8) * 8 + 8, (i % 8) * 8:(i % 8) * 8 + 8] = np.frombuffer(t, np.uint8).reshape(8, 8)
    plano = sum((list(c) for c in PAL), [])
    out = Image.fromarray(hoja, "P"); out.putpalette(plano + [0] * (768 - len(plano)))
    out.save(os.path.join(D, "team_aqua.png"))
    with open(os.path.join(D, "team_aqua.bin"), "wb") as f:
        f.write(struct.pack("<1024H", *mapa))
    with open(os.path.join(D, "evil_team.pal"), "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n" + "".join("%d %d %d\n" % c for c in PAL))
    print("Bandera pirata: %d teselas" % len(teselas))
    if len(sys.argv) > 1:
        v = Image.fromarray(img, "P"); v.putpalette(plano + [0] * (768 - len(plano)))
        v = v.convert("RGB"); bg = Image.new("RGB", (W, H), (90, 150, 200))
        bg.paste(v, mask=Image.fromarray(((img > 0) * 255).astype(np.uint8)))
        bg.resize((W * 3, H * 3), Image.NEAREST).save(sys.argv[1])


if __name__ == "__main__":
    main()
