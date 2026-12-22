#!/usr/bin/env python3
"""YASOPP en el mapa como un muñeco de Pokémon Esmeralda (lámina del usuario:
op_tools/sprites/referencias/yasopp_mapa.webp).

El cuerpo es el de un hombre de Esmeralda (people/man_4.png, 9 fotogramas) y encima se pinta
a Yasopp píxel a píxel: melena larga castaña en rastas con cuentas doradas que le cae por los
hombros, camisa clara, cinturón, pantalón marrón y botas.
Formas (cada una cambia la silueta, para que se note al andar):
  base     camisa y pantalón
  combate  correas cruzadas en el pecho y el mosquete a la espalda
  haki     capa negra con estrellas doradas
  maximo   la capa con el borde dorado y el aura dorada de Haki
Escribe graphics/object_events/pics/onepiece/yasopp[_forma].png (32x32 x 9) y su .pal.
El NPC del bar de Villa Foosha usa la forma base.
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
ORO, CAPA, CAPA_CL = 13, 14, 15

PALETA = {"base": [(115, 197, 164), (255, 213, 180), (255, 197, 148), (222, 148, 115), (123, 65, 65),
                   (184, 128, 64), (136, 88, 40), (80, 48, 24),
                   (240, 232, 208), (200, 184, 144), (24, 16, 16),
                   (160, 112, 64), (104, 68, 40), (240, 192, 48), (44, 40, 56), (96, 88, 112)]}
for _f in ("combate", "haki", "maximo"):
    PALETA[_f] = list(PALETA["base"])
PALETA["maximo"][CAPA_CL] = (120, 96, 40)          # la capa brilla en dorado
NOMBRE = {"base": "yasopp", "combate": "yasopp_combate", "haki": "yasopp_haki", "maximo": "yasopp_maximo"}


def yasopp(s, vista):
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
            elif y < cuello and v in (5, 6, 7):          # pelo castaño
                n = {5: H_CL, 6: H, 7: OUT if borde else H_OSC}[v]
            elif v == 15:
                n = OUT
            elif v == 14:
                n = S_CL
            elif v in (11, 12):                          # camisa clara
                n = S_CL if v == 11 else S
            elif v in (13, 10):
                n = OUT
            elif v == 9:
                n = PANT_OSC                             # el cinturón
            elif v == 8:
                n = ORO                                  # la hebilla
            elif v in (5, 6):
                n = PANT
            elif v == 7:
                n = OUT if borde else PANT_OSC
            else:
                n = v
            if y >= arriba + 17 and v in (12, 9, 5, 6):  # las botas
                n = PANT_OSC
            c[y, x] = n
    return c, arriba


def melena(c, vista, arriba, f):
    """Rastas castañas con cuentas doradas: enmarcan la cara y caen sobre los hombros (de
    frente), tapan media espalda (de espaldas) o caen por detrás de la cabeza (de lado)."""
    fig = c != T
    xs = np.nonzero(fig[arriba + 6])[0]
    xl, xr = xs.min(), xs.max()
    if vista == "frente":
        for y in range(arriba + 3, arriba + 13):
            ultima = y == arriba + 12
            for x, fuera in ((xl - 1, True), (xl, False), (xl + 1, False),
                             (xr - 1, False), (xr, False), (xr + 1, True)):
                if fuera or ultima:
                    col = OUT
                elif y in (arriba + 8, arriba + 11) and x in (xl, xr):
                    col = ORO
                else:
                    col = H_OSC if x in (xl + 1, xr - 1) else H
                c[y, x] = col
    elif vista == "espalda":
        for x in range(xl - 1, xr + 2):
            largo = arriba + 11 + (1 if (x - xl) % 3 == 1 else 0)
            if x in (xl - 1, xr + 1):
                largo = arriba + 9                     # la melena se redondea por los lados
            for y in range(arriba + (4 if x in (xl - 1, xr + 1) else 2), largo + 1):
                if x in (xl - 1, xr + 1) or y == largo:
                    col = OUT
                elif y == arriba + 9 and (x - xl) % 4 == 1:
                    col = ORO
                elif y < arriba + 5:
                    col = H_CL if (x - xl) % 2 else H
                else:
                    col = H if (x - xl) % 2 else H_OSC
                if c[y, x] != T or y >= arriba + 3:
                    c[y, x] = col
    else:
        xm = (xl + xr) // 2 + 1
        for x in range(xm, xr + 2):
            largo = arriba + 11 + (x - xm) % 2
            for y in range(arriba + 3, largo + 1):
                if x == xr + 1 or y == largo:
                    col = OUT
                elif y == arriba + 9 and (x - xm) % 3 == 1:
                    col = ORO
                else:
                    col = H if (x - xm) % 2 else H_OSC
                c[y, x] = col


def correas(c, vista, arriba):
    """Correas de munición cruzadas en X sobre el pecho o la espalda."""
    if vista == "lado":
        for k in range(6):
            y = arriba + 11 + k
            xs = np.nonzero(c[y] != T)[0]
            c[y, (xs.min() + xs.max()) // 2 - 1 + k // 2] = PANT_OSC
        return
    xs = np.nonzero(c[arriba + 11] != T)[0]
    xm = (xs.min() + xs.max()) // 2
    for k in range(6):
        y = arriba + 11 + k
        for x in (xm - 3 + k, xm + 2 - k):
            if c[y, x] in (S_CL, S, P1, P2, P3):
                c[y, x] = PANT_OSC


def mosquete(c, vista, arriba):
    """El mosquete a la espalda: cañón gris que asoma por el hombro y culata marrón."""
    xs = np.nonzero(c[arriba + 11] != T)[0]
    x0, x1 = xs.min(), xs.max()
    if vista == "espalda":
        for k in range(12):
            y, x = arriba + 7 + k, x1 - 1 - k // 2
            c[y, x] = CAPA_CL if k < 6 else PANT_OSC
            if k >= 6:
                c[y, x + 1] = PANT
    elif vista == "frente":
        for k in range(4):
            c[arriba + 6 + k, x1 + 1 - k // 2] = OUT if k == 0 else CAPA_CL
    else:
        for k in range(10):
            y, x = arriba + 6 + k, x1 - 2 + k // 3
            M.pon(c, y, x, CAPA_CL if k < 5 else PANT_OSC, solo_vacio=False)


def estrellas(c, arriba):
    for (y, x) in zip(*np.nonzero(c == CAPA)):
        if y > arriba + 12 and (x * 5 + y * 3) % 11 == 0:
            c[y, x] = ORO


def main():
    fots = M.fotogramas("man_4")
    hechas = {}
    for forma in ("base", "combate", "haki", "maximo"):
        fotos = []
        for f, s in enumerate(fots):
            vista = M.VISTA[f]
            c16, arriba = yasopp(s, vista)
            c = M.lienzo(c16)
            fin = max(y for y in range(32) if c[y].any())
            if forma in ("combate", "haki", "maximo"):
                correas(c, vista, arriba)
            if forma == "combate":
                mosquete(c, vista, arriba)
            melena(c, vista, arriba, f)
            if forma in ("haki", "maximo"):
                M.capa(c, vista, arriba + 10, fin + 1 if fin < 31 else fin, CAPA, CAPA_CL,
                       ORO if forma == "maximo" else OUT, ancho=3, ondea=1 if forma == "maximo" else 0, f=f)
                estrellas(c, arriba)
                melena(c, vista, arriba, f)
            if forma == "maximo":
                M.aura(c, f, fin, H_OSC, ORO, S_CL)
            fotos.append(c)
        M.guardar(fotos, PALETA[forma], os.path.join(M.PICS, NOMBRE[forma] + ".png"),
                  os.path.join(M.PALS, NOMBRE[forma] + ".pal"))
        hechas[forma] = fotos
    print("YASOPP en el mapa: 4 formas x 9 fotogramas")
    if "--preview" in sys.argv:
        M.muestra(hechas, PALETA, sys.argv[-1])


if __name__ == "__main__":
    main()
