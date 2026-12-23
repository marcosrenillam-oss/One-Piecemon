#!/usr/bin/env python3
"""Villa Syrup (Islas Gecko), Fase 4, con gráficos de Pokémon Esmeralda.

  - Arriba, en lo alto de la isla: la MANSIÓN DE KAYA (el edificio de Devon de Ciudad Férrica)
    dentro de su verja, y el pueblo con las casas de tejado rojo (las de Petalburgo): la casa
    de USOPP, el restaurante MESHI y las casas de los vecinos.
  - En medio: LA CUESTA, el camino estrecho que baja entre rocas desde el pueblo hasta la costa,
    donde USOPP y los Sombrero de Paja esperarán a los Piratas del Gato Negro.
  - Abajo: la costa con la playa y el muelle (aquí se atraca y aquí se presentará el Going Merry).
  - Al este, la playa por la que se llega desde el Mar de Syrup (conexión de la derecha).

Uso: python3 op_tools/maps/build_syrup.py [--preview out.png]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base_mapa as B
import arte_shells as AS

W, H = 50, 46
g = [["," for _ in range(W)] for _ in range(H)]


def rect(x0, y0, w, h, ch):
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            if 0 <= x < W and 0 <= y < H:
                g[y][x] = ch


# bosque, playa y mar
rect(0, 0, 42, 2, "t")
rect(0, 0, 2, 35, "t")
rect(38, 0, 4, 35, "t")
rect(42, 0, 2, 40, ".")
rect(0, 35, 44, 5, ".")
rect(44, 0, 6, H, "~")
rect(0, 40, 44, 6, "~")
# acantilados: el del pueblo (con la escalera de LA CUESTA) y el de la costa
rect(2, 28, 36, 1, "="); rect(30, 28, 2, 1, "s")
rect(2, 34, 36, 1, "="); rect(14, 34, 2, 1, "s")
# caminos de tierra del pueblo
rect(2, 21, 36, 2, ".")            # calle mayor
rect(10, 16, 2, 5, ".")            # de la verja de la mansión a la calle
rect(30, 23, 2, 5, ".")            # de la calle a la cuesta
rect(22, 13, 1, 8, ".")            # casa de Usopp
rect(26, 7, 2, 14, ".")            # hacia el norte del pueblo
rect(26, 7, 9, 1, ".")
rect(34, 13, 1, 8, ".")
# LA CUESTA: baja serpenteando entre rocas y árboles
rect(30, 29, 2, 3, ".")
rect(14, 31, 18, 2, ".")
rect(14, 33, 2, 1, ".")
# arboledas en la cuesta
for (x, y) in ((3, 29), (7, 29), (18, 29), (22, 29), (34, 31), (5, 32), (9, 32)):
    rect(x, y, 2, 2, "T")
rect(24, 29, 4, 1, "f"); rect(10, 30, 3, 1, "f")

M = B.Mapa("VillaSyrup", "villa_syrup", "\n".join("".join(f) for f in g))
P = "LAYOUT_PETALBURG_CITY"
RB = B.RB


def casa_grande(x, y):
    """Casa de tejado rojo de Petalburgo (5x4). Puerta en (x+2, y+3)."""
    M.copy(P, 5, 2, 5, 4, x, y)


def casa(x, y):
    """Casa pequeña de Petalburgo (4x4). Puerta en (x+1, y+3)."""
    M.copy(P, 9, 16, 4, 4, x, y)


# --- la mansión de Kaya dentro de su verja (suelo de losas de Férrica) ---
M.fill(3, 2, 16, 13, M.src(RB, 7, 20))
M.copy(RB, 7, 7, 10, 10, 5, 3)                  # edificio + sombra; puerta (10..11, 11)
for y in range(2, 15):
    M.put(3, y, M.src(RB, 6, 19))                # verja izquierda
    M.put(18, y, M.src(RB, 36, 19))              # verja derecha
M.put(3, 15, M.src(RB, 2, 54))                   # esquina
for x in range(4, 9):
    M.put(x, 15, M.src(RB, 3, 54))
M.put(9, 15, M.src(RB, 11, 54))                  # fin de la verja (a la izquierda de la entrada)
M.put(12, 15, M.src(RB, 20, 54))                 # fin de la verja (a la derecha)
for x in range(13, 18):
    M.put(x, 15, M.src(RB, 3, 54))
M.put(18, 15, M.src(RB, 31, 54))
for (x, y) in ((8, 13), (13, 13)):               # farolas a los lados del camino
    M.put(x, y, M.src(RB, 9, 19)); M.put(x, y + 1, M.src(RB, 9, 20))
# las dos hojas de la puerta son puerta (en Férrica solo lo es la izquierda)
from PIL import Image
M.sobre(11, 11, Image.new('RGBA', (16, 16)), coll=0, behavior=0x60)
# la mansión no lleva el emblema de Devon: se tapa con el tejado de al lado
M.put(9, 5, M.src(RB, 11, 8)); M.put(10, 5, M.src(RB, 12, 8))

# --- el pueblo ---
casa_grande(20, 9)       # casa de USOPP, puerta (22, 12)
casa(28, 3)              # puerta (29, 6)
casa_grande(32, 9)       # puerta (34, 12)
casa_grande(13, 17)      # restaurante MESHI, puerta (15, 20)
casa(4, 17)              # puerta (5, 20)
casa(3, 23)              # puerta (4, 26)
casa(9, 23)              # puerta (10, 26)
casa_grande(20, 23)      # puerta (22, 26)
casa(34, 23)             # puerta (35, 26): cerrada
M.bloquear(35, 26)
c = AS.cartel("MESHI", fondo=(156, 33, 33), luz=(214, 74, 66), letras=(255, 239, 173), w=48)
for i in range(3):
    M.sobre(14 + i, 18, c.crop((i * 16, 0, i * 16 + 16, 16)))
for (x, y) in ((24, 13), (19, 3), (30, 13), (36, 18), (16, 24), (26, 24)):
    M.arbol(x, y)
for (x, y, w) in ((19, 13, 3), (36, 13, 2), (13, 25, 3), (27, 25, 3)):
    M.fill(x, y, w, 1, B.FLOWERS)
M.put(29, 23, B.SIGN)    # VILLA SYRUP
M.put(32, 27, B.SIGN)    # LA CUESTA
M.put(23, 13, B.SIGN)    # casa de Usopp
M.put(17, 37, B.SIGN)    # costa
# --- la costa: muelle y barcas ---
M.muelle(24, 40, 3)      # punta (24..25, 43): se atraca
M.barco_vela(5, 41)

if __name__ == "__main__":
    M.main()
