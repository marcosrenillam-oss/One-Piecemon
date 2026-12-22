#!/usr/bin/env python3
"""BENN BECKMAN en el mapa como un muñeco de Pokémon Esmeralda (lámina del usuario:
op_tools/sprites/referencias/benn_mapa.webp).

El cuerpo es el de un hombre de Esmeralda (people/man_4.png, 9 fotogramas) y encima se pinta
a Benn píxel a píxel: pelo gris peinado hacia atrás y largo por la nuca, camisa azul marino,
cinturón, pantalón marrón con botas y el cigarro.
Formas (cada una cambia la silueta, para que se note al andar):
  base       camisa y pantalón, sin abrigo
  haki       abrigo largo oscuro con dibujos morados de Haki
  haki_av    el abrigo al viento y llamas moradas de Haki alrededor
Escribe graphics/object_events/pics/onepiece/benn[_forma].png (32x32 x 9) y su .pal.
El NPC de Villa Foosha usa la forma base.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import monigote_comun as M

T, P1, P2, P3, P4 = 0, 1, 2, 3, 4
H_CL, H, H_OSC = 5, 6, 7
S_CL, S = 8, 9
OUT = 10
PANT, PANT_OSC = 11, 12
ORO, B, MOR = 13, 14, 15

PALETA = {"base": [(115, 197, 164), (255, 213, 180), (255, 197, 148), (222, 148, 115), (123, 65, 65),
                   (216, 216, 224), (160, 160, 176), (96, 96, 116),
                   (80, 88, 136), (44, 48, 80), (16, 16, 24),
                   (160, 120, 72), (100, 72, 44), (216, 176, 64), (240, 240, 240), (168, 80, 232)]}
PALETA["haki"] = list(PALETA["base"])
PALETA["haki_av"] = list(PALETA["base"])
PALETA["haki_av"][MOR] = (192, 104, 248)          # el Haki brilla más
NOMBRE = {"base": "benn", "haki": "benn_haki", "haki_av": "benn_haki_av"}


def benn(s, vista):
    c = np.zeros_like(s)
    arriba = min(y for y in range(32) if s[y].any())
    cuello = arriba + 10
    for y in range(32):
        for x in range(16):
            v = s[y, x]
            if v == 0:
                continue
            borde = M.toca_vacio(s, y, x)
            if v in (1, 2, 3, 4):
                n = v
            elif y < cuello and v in (5, 6, 7):          # pelo gris
                n = {5: H_CL, 6: H, 7: OUT if borde else H_OSC}[v]
            elif v == 15:
                n = OUT
            elif v == 14:
                n = B
            elif v in (11, 12):                          # camisa azul marino
                n = S_CL if v == 11 else S
            elif v == 13:
                n = OUT
            elif v == 9:
                n = PANT_OSC                             # el cinturón
            elif v == 10:
                n = OUT
            elif v == 8:
                n = ORO                                  # la hebilla
            elif v in (5, 6):
                n = PANT
            elif v == 7:
                n = OUT if borde else PANT_OSC
            else:
                n = v
            if y >= arriba + 17 and v in (12, 9):        # las botas
                n = PANT_OSC
            c[y, x] = n
    # pelo peinado hacia atrás: sin flequillo sobre la frente y largo por la nuca
    if vista == "frente":
        for x in range(4, 12):
            if c[arriba + 4, x] in (H, H_OSC, OUT) and c[arriba + 5, x] in (P1, P2, P3, OUT):
                c[arriba + 4, x] = H_CL if x % 3 else H
        c[arriba + 8, 10], c[arriba + 8, 11], c[arriba + 8, 12] = B, B, ORO    # el cigarro
    elif vista == "espalda":
        for k in range(3):
            y = cuello + k
            for x in range(4 + k, 12 - k):
                c[y, x] = OUT if x in (4 + k, 11 - k) or k == 2 else (H if (x + k) % 3 else H_OSC)
    else:
        for k in range(3):
            y = cuello - 1 + k
            for x in range(8, 11 - k):
                if c[y, x] not in (P1, P2, P3, P4):
                    c[y, x] = OUT if x == 10 - k or k == 2 else H
        c[arriba + 8, 3], c[arriba + 8, 2], c[arriba + 8, 1] = B, B, ORO
    return c, arriba


def main():
    fots = M.fotogramas("man_4")
    hechas = {}
    for forma in ("base", "haki", "haki_av"):
        fotos = []
        for f, s in enumerate(fots):
            vista = M.VISTA[f]
            c16, arriba = benn(s, vista)
            c = M.lienzo(c16)
            fin = max(y for y in range(32) if c[y].any())
            if forma != "base":
                M.capa(c, vista, arriba + 10, fin + 1 if fin < 31 else fin, S, MOR, OUT, ancho=3,
                       ondea=1 if forma == "haki_av" else 0, f=f)
                for (y, x) in zip(*np.nonzero(c == S)):      # remolinos morados en el abrigo
                    if y > arriba + 12 and (x * 3 + y * 5) % 13 == 0:
                        c[y, x] = MOR
            if forma == "haki_av":
                M.aura(c, f, fin, MOR, MOR, B, fuerte=False)
            fotos.append(c)
        M.guardar(fotos, PALETA[forma], os.path.join(M.PICS, NOMBRE[forma] + ".png"),
                  os.path.join(M.PALS, NOMBRE[forma] + ".pal"))
        hechas[forma] = fotos
    print("BENN en el mapa: 3 formas x 9 fotogramas")
    if "--preview" in sys.argv:
        M.muestra(hechas, PALETA, sys.argv[-1])


if __name__ == "__main__":
    main()
