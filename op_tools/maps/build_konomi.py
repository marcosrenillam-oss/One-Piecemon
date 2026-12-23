#!/usr/bin/env python3
"""Isla Konomi (Fase 6): el pueblo de COCOYASHI, el mandarinar de NAMI y ARLONG PARK.

  - Norte: playa y muelle (se llega desde el Mar de Arlong, conexión de arriba).
  - Oeste: Cocoyashi (casas de tejado rojo de Petalburgo), la consulta del doctor NAKO, la casa
    de GENZO, y al sur la casa de NAMI y NOJIKO entre los mandarinos de BELLEMERE; su tumba
    mira al mar.
  - Este: ARLONG PARK, amurallado, con el palacio (el Palacio Batalla de Esmeralda con los
    tejados verde azulados) y la piscina de agua de mar abierta al océano.

Uso: python3 op_tools/maps/build_konomi.py [--preview out.png]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base_mapa as B
import arte_konomi as A
import arte_orange as AO
import arte_shells as AS

W, H = 64, 56
g = [["~" for _ in range(W)] for _ in range(H)]


def rect(x0, y0, w, h, ch):
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            if 0 <= x < W and 0 <= y < H:
                g[y][x] = ch


rect(2, 12, 56, 39, ".")          # la isla (arena en la orilla)
rect(4, 14, 52, 35, ",")          # hierba
rect(31, 14, 9, 12, "t")          # bosque entre el pueblo y Arlong Park
rect(22, 30, 18, 17, "t")
rect(4, 14, 1, 35, "t")
rect(4, 46, 16, 2, "t")
# caminos de Cocoyashi
rect(16, 14, 2, 6, ".")           # del muelle a la calle
rect(5, 20, 26, 2, ".")           # calle mayor
rect(11, 22, 2, 8, ".")           # hacia la casa de Nami
rect(12, 27, 28, 2, ".")          # camino a Arlong Park
rect(5, 34, 16, 1, ".")           # entre los mandarinos
rect(5, 38, 16, 1, ".")
rect(5, 42, 16, 1, ".")
rect(20, 34, 1, 11, ".")          # bajada a la tumba de Bellemere
# Arlong Park: patio empedrado con la piscina abierta al mar
rect(41, 16, 16, 28, "e")
rect(46, 31, 11, 9, "~")
rect(57, 33, 1, 4, "~")
rect(24, 13, 3, 1, "f"); rect(7, 18, 3, 1, "f")

M = B.Mapa("IslaKonomi", "isla_konomi", "\n".join("".join(f) for f in g))
P = "LAYOUT_PETALBURG_CITY"


def casa_grande(x, y):
    M.copy(P, 5, 2, 5, 4, x, y)          # puerta (x+2, y+3)


def casa(x, y):
    M.copy(P, 9, 16, 4, 4, x, y)         # puerta (x+1, y+3)


def mandarino(x, y):
    M.arbol(x, y)
    for i in range(4):
        M.sobre(x + i % 2, y + i // 2, A.mandarinas(i))


# --- Cocoyashi ---
casa_grande(6, 15)       # GENZO, puerta (8, 18)
casa(13, 15)             # consulta del doctor NAKO, puerta (14, 18)
casa_grande(20, 15)      # puerta (22, 18)
casa(6, 23)              # puerta (7, 26)
casa(24, 22)             # puerta (25, 25): cerrada
casa(10, 30)             # casa de NAMI y NOJIKO, puerta (11, 33)
for y in (35, 39):
    for x in (5, 8, 14, 17):
        mandarino(x, y)
for x in (5, 8, 14, 17):
    mandarino(x, 43)
M.fill(19, 45, 3, 1, B.FLOWERS)
M.put(20, 45, B.SIGN)     # tumba de Bellemere
M.put(18, 13, B.SIGN)     # COCOYASHI
M.put(13, 33, B.SIGN)     # mandarinar
M.bloquear(25, 25)
casa_grande(15, 23)      # puerta (17, 26): cerrada
M.bloquear(17, 26)
M.arbol(27, 16); M.arbol(28, 22)

# --- Arlong Park ---
for x in range(40, 58):
    M.sobre(x, 15, A.muro(True), 1)
    M.sobre(x, 44, A.muro(True), 1)
for y in range(16, 44):
    if y not in (27, 28):
        M.sobre(40, y, A.muro(False), 1)
    if y not in (33, 34, 35, 36):
        M.sobre(57, y, A.muro(False), 1)
M.copy(B.BFE, 40, 49, 14, 8, 42, 16, recolor=A.verdeazul)      # palacio, puerta (47, 23)
M.sobre_grande(38, 24, A.bandera_arlong(), 1)
M.sobre_grande(38, 29, A.bandera_arlong(), 1)
M.put(39, 26, B.SIGN)     # ARLONG PARK
M.put(37, 26, B.SIGN)     # Marine corrupto Nezumi... (cartel de la carretera)

# --- muelle del norte ---
M.muelle_arriba(16, 11, 4)        # punta (16..17, 7)
M.barco_vela(30, 6)

if __name__ == "__main__":
    M.main()
