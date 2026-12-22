#!/usr/bin/env python3
"""LUCKY ROUX en el mapa como un muñeco de Pokémon Esmeralda (lámina del usuario:
op_tools/sprites/referencias/lucky_roux_mapa.webp).

El cuerpo es el del GORDO de Esmeralda (people/fat_man.png, 9 fotogramas) y encima se pinta
a Lucky píxel a píxel: pañuelo de rayas verdes y blancas en la cabeza (con el nudo atrás),
gafas redondas doradas, camiseta de rayas verdes y blancas, pantalón oscuro.
Formas (cada una cambia la silueta, para que se note al andar):
  base     la camiseta de rayas
  combate  capa negra con charreteras doradas y un puro en la boca
  maximo   lo mismo con el aura roja de Haki (llamas y estelas)
Escribe graphics/object_events/pics/onepiece/luckyroux[_forma].png (32x32 x 9) y su .pal.
El NPC de Villa Foosha usa la forma base.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import monigote_comun as M

T, P1, P2, P3, P4 = 0, 1, 2, 3, 4
V_CL, V, V_OSC = 5, 6, 7          # verde de las rayas
B = 8                             # blanco
ORO = 9
PANT, PANT_OSC = 10, 11
CAPA, CAPA_CL = 12, 13
NEGRO = 14
ROJO = 15

PALETA = {"base": [(115, 197, 164), (255, 213, 180), (255, 197, 148), (222, 148, 115), (123, 65, 65),
                   (120, 200, 104), (48, 144, 64), (16, 80, 40), (248, 248, 240), (232, 184, 48),
                   (72, 64, 72), (40, 36, 44), (40, 40, 56), (80, 80, 104), (16, 16, 24), (216, 40, 48)]}
PALETA["combate"] = list(PALETA["base"])
PALETA["maximo"] = list(PALETA["base"])
PALETA["maximo"][CAPA_CL] = (112, 32, 48)          # la capa se tiñe del rojo del Haki
NOMBRE = {"base": "luckyroux", "combate": "luckyroux_combate", "maximo": "luckyroux_maximo"}

# índices del gordo: 1-4 piel, 11/12 pelo, 13 contorno, 8/9/10 camisa azul, 6/7 pantalón, 15 negro
CABEZA_FIN = 17       # filas < 17: cabeza (de pie; al andar baja 1)


def raya(x):
    return (x // 2) % 2 == 0


def lucky(s, vista, f):
    c = np.zeros_like(s)
    arriba = min(y for y in range(32) if s[y].any())
    cab = arriba + 6                       # fin de la cabeza (sin la cara de abajo)
    for y in range(32):
        for x in range(16):
            v = s[y, x]
            if v == 0:
                continue
            if v in (1, 2, 3, 4):
                n = v
            elif v in (11, 12):                       # el pelo: el pañuelo de rayas
                if vista == "espalda" and y >= arriba + 5:
                    n = PANT_OSC if v == 12 else PANT     # la nuca: pelo oscuro bajo el pañuelo
                else:
                    n = (V if v == 12 else V_CL) if raya(x + 1) else B
            elif v == 13:
                if vista == "espalda" and arriba + 5 <= y < arriba + 9:
                    n = NEGRO if M.toca_vacio(s, y, x) else PANT_OSC   # la nuca, pelo oscuro
                else:
                    n = V_OSC if y < arriba + 9 else NEGRO
            elif v in (8, 9):                         # camiseta de rayas verdes y blancas
                n = (V_CL if v == 8 else V) if raya(x) else B
            elif v == 10:
                n = V_OSC
            elif v == 6:
                n = PANT
            elif v == 7:
                n = PANT_OSC
            elif v == 15:
                n = NEGRO
            elif v == 14:
                n = B
            else:
                n = v
            c[y, x] = n
    # gafas redondas doradas sobre los ojos
    if vista == "frente":
        yo = arriba + 5
        for xl in (4, 9):
            for dx in range(4):
                c[yo - 1, xl + dx] = ORO if dx in (1, 2) else c[yo - 1, xl + dx]
                c[yo + 1, xl + dx] = ORO if dx in (1, 2) else c[yo + 1, xl + dx]
            c[yo, xl] = c[yo, xl + 3] = ORO
            c[yo, xl + 1] = NEGRO
            c[yo, xl + 2] = B if xl == 4 else NEGRO
        c[yo, 8] = ORO                                # el puente
        c[yo - 2, 3:13][c[yo - 2, 3:13] == P3] = V_OSC  # el borde del pañuelo
    elif vista == "lado":
        yo = arriba + 5
        for (yy, xx, v) in ((yo - 1, 5, ORO), (yo - 1, 6, ORO), (yo + 1, 5, ORO), (yo + 1, 6, ORO),
                            (yo, 4, ORO), (yo, 7, ORO), (yo, 5, B), (yo, 6, NEGRO)):
            c[yy, xx] = v
        # el nudo del pañuelo cuelga por detrás
        for k, (dy, dx) in enumerate(((2, 15), (3, 15), (4, 14))):
            if 0 <= arriba + dy < 32:
                c[arriba + dy, dx] = V if k % 2 == 0 else B
    else:
        # el borde del pañuelo, las gafas asomando a los lados y el nudo con sus dos puntas
        yo = arriba + 5
        for x in range(1, 15):
            if c[yo - 1, x] not in (T, NEGRO, V_OSC):
                c[yo - 1, x] = V_OSC
        for x in (1, 2, 13, 14):
            if c[yo, x] != T:
                c[yo, x] = ORO
        for dy, dx, v in ((4, 7, V), (4, 8, V), (5, 6, V), (5, 9, V), (6, 6, B), (6, 9, B), (7, 6, V), (7, 9, V)):
            c[arriba + dy, dx] = v
    return c, arriba


def main():
    fots = M.fotogramas("fat_man")
    hechas = {}
    for forma in ("base", "combate", "maximo"):
        fotos = []
        for f, s in enumerate(fots):
            vista = M.VISTA[f]
            c16, arriba = lucky(s, vista, f)
            c = M.lienzo(c16)
            fin = max(y for y in range(32) if c[y].any())
            hombro = arriba + 8
            if forma != "base":
                M.capa(c, vista, hombro + 1, fin - 1, CAPA, CAPA_CL, NEGRO, ancho=3,
                       ondea=1 if forma == "maximo" else 0, f=f)
                M.hombreras(c, vista, hombro, ORO, PANT, NEGRO)
                if vista == "frente":                 # el puro
                    yb = arriba + 8
                    c[yb, 8 + 10] = PANT
                    c[yb, 8 + 11] = PANT
                    c[yb, 8 + 12] = ROJO if forma == "combate" else ORO
                elif vista == "lado":
                    yb = arriba + 8
                    c[yb, 8 + 2] = PANT
                    c[yb, 8 + 1] = ORO
            if forma == "maximo":
                for (y, x) in zip(*np.nonzero(c == CAPA)):
                    if (y + x + f) % 5 == 0:
                        c[y, x] = CAPA_CL
                M.aura(c, f, fin, ROJO, ROJO, ORO)
            fotos.append(c)
        M.guardar(fotos, PALETA[forma], os.path.join(M.PICS, NOMBRE[forma] + ".png"),
                  os.path.join(M.PALS, NOMBRE[forma] + ".pal"))
        hechas[forma] = fotos
    print("LUCKY ROUX en el mapa: 3 formas x 9 fotogramas")
    if "--preview" in sys.argv:
        M.muestra(hechas, PALETA, sys.argv[-1])


if __name__ == "__main__":
    main()
