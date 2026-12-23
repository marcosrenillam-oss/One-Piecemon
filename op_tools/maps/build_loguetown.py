#!/usr/bin/env python3
"""Loguetown (Fase 7): la ciudad del principio y del fin.

  - En el centro, la gran plaza empedrada con el patíbulo donde ejecutaron a GOLD ROGER.
  - Arriba a la izquierda, la base de la Marina de SMOKER (los grandes almacenes de Calagua con
    la gaviota de la Marina).
  - Alrededor de la plaza, casas de ladrillo de Algaria: la armería de IPPONMATSU, la tienda de
    ropa, la taberna y casas de vecinos.
  - Abajo, el puerto con su malecón y el muelle (se llega desde el Mar de Loguetown, abajo).

Uso: python3 op_tools/maps/build_loguetown.py [--preview out.png]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base_mapa as B
import arte_loguetown as A
import arte_shells as AS

W, H = 56, 48
g = [["," for _ in range(W)] for _ in range(H)]


def rect(x0, y0, w, h, ch):
    for y in range(y0, y0 + h):
        for x in range(x0, x0 + w):
            if 0 <= x < W and 0 <= y < H:
                g[y][x] = ch


rect(0, 0, W, 2, "t")
rect(0, 0, 2, 34, "t")
rect(54, 0, 2, 34, "t")
rect(2, 9, 52, 25, "e")            # calles y plaza empedradas
rect(2, 34, 52, 3, "e")            # malecón
rect(0, 37, W, 11, "~")
rect(0, 34, 2, 3, "~"); rect(54, 34, 2, 3, "~")
rect(16, 2, 4, 7, "e"); rect(32, 2, 6, 7, "e")
rect(44, 2, 9, 7, "e")

M = B.Mapa("Loguetown", "loguetown", "\n".join("".join(f) for f in g))
MD, LY = "LAYOUT_MOSSDEEP_CITY", B.LILY


def ladrillo(x, y):
    """Casa de ladrillo de Algaria (4x4). Puerta en (x+1, y+3)."""
    M.copy(MD, 18, 7, 4, 4, x, y)


def cartel(x, y, texto, fondo=(150, 92, 52), luz=(189, 123, 74)):
    c = AS.cartel(texto, fondo=fondo, luz=luz, w=48)
    for i in range(3):
        M.sobre(x + i, y, c.crop((i * 16, 0, i * 16 + 16, 16)))


# --- base de la Marina (puerta en (8, 8)) ---
M.copy(LY, 23, 0, 9, 7, 4, 2)
M.sobre(8, 6, AS.emblema_marine())                 # la gaviota tapa la Pokéball
cartel(7, 4, "MARINE", fondo=AS.AZUL_M, luz=AS.AZUL_L)
# --- tiendas y casas alrededor de la plaza ---
ladrillo(16, 5)          # ARMERÍA de Ipponmatsu, puerta (17, 8)
cartel(16, 4, "ARMAS")
ladrillo(32, 5)          # tienda de ROPA, puerta (33, 8)
cartel(32, 4, "ROPA")
ladrillo(44, 5)          # TABERNA, puerta (45, 8)
cartel(44, 4, "BAR")
ladrillo(48, 5)          # casa, puerta (49, 8)
ladrillo(4, 24)          # casa, puerta (5, 27)
ladrillo(46, 24)         # casa cerrada, puerta (47, 27)
M.bloquear(47, 27)
ladrillo(10, 24)         # casa cerrada, puerta (11, 27)
M.bloquear(11, 27)
# --- la plaza del patíbulo ---
M.sobre_grande(26, 14, A.cadalso(), 1, arriba=2)
for (x, y) in ((22, 14), (33, 14), (22, 20), (33, 20)):
    M.put(x, y, M.src(B.RB, 9, 19)); M.put(x, y + 1, M.src(B.RB, 9, 20))     # farolas
ladrillo(4, 12)          # casa, puerta (5, 15)
ladrillo(10, 12)         # casa cerrada, puerta (11, 15)
M.bloquear(11, 15)
ladrillo(42, 12)         # casa cerrada, puerta (43, 15)
M.bloquear(43, 15)
ladrillo(48, 12)         # casa cerrada, puerta (49, 15)
M.bloquear(49, 15)
for (x, y) in ((16, 24), (38, 24), (16, 10), (38, 10), (2, 30), (52, 30)):
    M.arbol(x, y)
for (x, y, w) in ((18, 25, 3), (35, 25, 3), (20, 11, 2), (34, 11, 2)):
    M.fill(x, y, w, 1, B.FLOWERS)
M.put(28, 21, B.SIGN)     # el patíbulo de Roger
M.put(30, 32, B.SIGN)     # LOGUETOWN
# --- el puerto ---
for x in range(2, 54):
    M.put(x, 36, M.src(B.SP, 34, 42))                # bordillo del malecón
M.muelle(28, 36, 5)        # punta (28..29, 41)
M.barco_vela(8, 38)
M.barco_vela(42, 39)

if __name__ == "__main__":
    M.main()
