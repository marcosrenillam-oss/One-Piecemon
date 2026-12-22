#!/usr/bin/env python3
"""MONSTER (el mono de Bonk Punch) en el mapa como un sprite de Pokémon Esmeralda (lámina del
usuario: op_tools/sprites/referencias/monster_mapa.webp).

La base es el mono que acompaña al jugador en el juego (graphics/pokemon/chimchar/overworld.png,
32x32: 2 fotogramas de frente, 2 de espaldas y 2 de lado) repintado de marrón: sin la llama,
con su cola larga enroscada por encima de la cabeza.
Formas:
  base     el mono marrón
  combate  cinta roja en la frente y muñequeras rojas
  maximo   cinta azul marino y muñequeras y tobilleras doradas
Se convierte a los 9 fotogramas de un NPC (0 frente, 1 espalda, 2 lado, 3-8 pasos).
Escribe graphics/object_events/pics/onepiece/monster[_forma].png (32x32 x 9) y su .pal.
"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import monigote_comun as M

T = 0
OUT, CUERPO, CUERPO_OSC, NEGRO = 1, 2, 3, 4
BANDA_OSC, BANDA, BANDA_CL = 13, 14, 15

BASE = [(115, 197, 164), (56, 32, 16), (160, 100, 52), (112, 68, 32), (0, 0, 0),
        (248, 224, 176), (216, 176, 120), (200, 120, 96), (96, 56, 24), (184, 128, 72),
        (152, 88, 72), (192, 192, 192), (232, 232, 248), (0, 0, 0), (0, 0, 0), (0, 0, 0)]
BANDAS = {"base": [(112, 68, 32), (160, 100, 52), (184, 128, 72)],
          "combate": [(120, 16, 24), (208, 40, 40), (248, 104, 88)],
          "maximo": [(24, 28, 64), (48, 56, 112), (88, 104, 168)]}
PUNOS = {"combate": "banda", "maximo": "oro"}
ORO = [(152, 96, 8), (232, 176, 40), (255, 232, 120)]
NOMBRE = {"base": "monster", "combate": "monster_combate", "maximo": "monster_maximo"}

# Cola enroscada (en un lienzo de 32): lista de puntos del trazo, de la raíz a la punta.
COLA = {
    "frente": [(27, 19), (27, 20), (26, 21), (25, 22), (24, 23), (23, 23), (22, 23), (21, 23), (20, 23), (19, 23), (18, 23),
               (17, 23), (16, 23), (15, 23), (14, 24), (13, 24), (12, 25), (11, 25), (10, 26), (10, 27),
               (11, 28), (12, 28), (13, 27)],
    "espalda": [(25, 16), (24, 16), (23, 17), (22, 17), (21, 17), (20, 17), (19, 17), (18, 17), (17, 17),
                (16, 17), (15, 17), (14, 17), (13, 17), (12, 17), (11, 17), (10, 18), (9, 18), (8, 19),
                (7, 20), (7, 21), (8, 22), (9, 22), (10, 21)],
    "lado": [(26, 18), (25, 19), (24, 20), (23, 21), (22, 22), (21, 22), (20, 23), (19, 23), (18, 23), (17, 23),
             (16, 23), (15, 23), (14, 24), (13, 24), (12, 25), (11, 25), (10, 26), (10, 27), (11, 28),
             (12, 28), (13, 27)],
}


def cabeza_redonda(c):
    """Quita el mechón puntiagudo del mono base: borra las filas estrechas de arriba y cierra
    la cabeza con una fila de contorno."""
    c = c.copy()
    ys = np.nonzero(c.any(axis=1))[0]
    for y in range(ys.min(), ys.min() + 6):
        if np.count_nonzero(c[y]) < 7:
            c[y] = T
        else:
            fila = np.nonzero(c[y])[0]
            c[y, fila.min() + 1:fila.max()] = OUT
            c[y, fila.min()] = T
            c[y, fila.max()] = T
            break
    return c


def tono(c):
    """Pasa los colores de la llama a pelaje marrón."""
    c = c.copy()
    c[c == 13] = CUERPO_OSC
    c[c == 14] = CUERPO
    c[c == 15] = CUERPO
    return c


def cola(c, vista, delante):
    """Trazo de 2 píxeles con contorno oscuro. De frente y de lado va detrás del cuerpo; de
    espaldas, delante (nace en el centro de la espalda)."""
    m = np.zeros_like(c, dtype=bool)
    for (y, x) in COLA[vista]:
        m[y, x] = True
    borde = np.zeros_like(m)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            borde |= np.roll(np.roll(m, dy, 0), dx, 1)
    borde &= ~m
    vacio = c == T
    if delante:                                  # encima del cuerpo
        c[borde] = OUT
        puede = np.ones_like(m)
    else:                                        # detrás: solo donde no hay cuerpo
        c[borde & vacio] = OUT
        puede = vacio
    trazo = np.zeros_like(m)
    for (y, x) in COLA[vista]:
        trazo[y, x] = True
    for k, (y, x) in enumerate(COLA[vista]):
        if puede[y, x]:
            c[y, x] = CUERPO if k % 4 else CUERPO_OSC


def bandas(c, vista, forma):
    """Cinta en la frente (fila de la frente) y muñequeras en las manos."""
    if forma == "base":
        return
    ys, xs = np.nonzero(c != T)
    arriba = ys.min()
    # la frente: la primera fila de la cabeza donde la cara ya tiene ancho
    for y in range(arriba, arriba + 14):
        fila = np.nonzero((c[y] == CUERPO) | (c[y] == CUERPO_OSC))[0]
        if len(fila) >= 8:
            break
    for yy, col in ((y, BANDA), (y + 1, BANDA_OSC)):
        fila = np.nonzero(c[yy] != T)[0]
        for x in fila:
            if c[yy, x] != OUT and c[yy, x] != NEGRO:
                c[yy, x] = col if x % 3 else BANDA_CL
    if vista == "espalda":                      # el nudo con las puntas de la cinta
        xm = (np.nonzero(c[y] != T)[0].min() + np.nonzero(c[y] != T)[0].max()) // 2
        for (dy, dx) in ((0, -1), (0, 1), (1, -2), (1, 2), (2, -1), (2, 1)):
            c[y + dy, xm + dx] = BANDA if dy < 2 else BANDA_OSC
        c[y, xm] = BANDA_OSC
    elif vista == "lado":
        x1 = np.nonzero(c[y] != T)[0].max()
        for (dy, dx) in ((0, 1), (1, 2), (2, 2), (1, 1)):
            if c[y + dy, x1 + dx] == T or c[y + dy, x1 + dx] == OUT:
                c[y + dy, x1 + dx] = BANDA
    # muñequeras: las filas de las manos (las más bajas con pelaje antes de los pies)
    abajo = ys.max()
    for y in (abajo - 5, abajo - 1):
        for x in np.nonzero((c[y] == CUERPO) | (c[y] == CUERPO_OSC) | (c[y] == 8) | (c[y] == 9))[0]:
            c[y, x] = BANDA_CL if forma == "maximo" else BANDA
    return


def main():
    src = np.array(Image.open(os.path.join(M.RAIZ, "graphics/pokemon/chimchar/overworld.png")))
    marcos = [tono(src[:, i * 32:(i + 1) * 32]) for i in range(6)]
    # NPC: 0 frente, 1 espalda, 2 lado, 3-4 andar de frente, 5-6 de espaldas, 7-8 de lado
    orden = [(0, False), (2, False), (4, False), (1, False), (1, True), (3, False), (3, True), (5, False), (4, False)]
    hechas, paletas = {}, {}
    for forma in ("base", "combate", "maximo"):
        pal = list(BASE)
        pal[BANDA_OSC:BANDA_CL + 1] = BANDAS[forma]
        if forma == "maximo":
            pal[BANDA_CL] = ORO[1]
        fotos = []
        for f, (i, espejo) in enumerate(orden):
            c = marcos[i].copy()
            if espejo:
                c = c[:, ::-1].copy()
            vista = M.VISTA[f]
            if f == 8:                            # segundo paso de lado: sube un píxel
                c = np.roll(c, -1, 0)
            c = cabeza_redonda(c)
            bandas(c, vista, forma)
            cola(c, vista, delante=(vista == "espalda"))
            fotos.append(c)
        M.guardar(fotos, pal, os.path.join(M.PICS, NOMBRE[forma] + ".png"),
                  os.path.join(M.PALS, NOMBRE[forma] + ".pal"))
        hechas[forma], paletas[forma] = fotos, pal
    print("MONSTER en el mapa: 3 formas x 9 fotogramas")
    if "--preview" in sys.argv:
        M.muestra(hechas, paletas, sys.argv[-1])


if __name__ == "__main__":
    main()
