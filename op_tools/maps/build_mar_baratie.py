#!/usr/bin/env python3
"""Mar del Baratie (Fase 5): el BARATIE, el restaurante flotante con forma de pez, en medio del mar.

  - Por la izquierda se llega desde el Mar de Syrup (su corriente del este sigue aquí).
  - El barco: cabeza de pez en la proa, cola en la popa, aletas a los lados, el restaurante
    (edificio de Portual con ojos de buey) en la cubierta y la trampilla de la bodega.
  - Se sube por la pasarela del costado sur.
  - Por la derecha se sigue hacia el Mar de Arlong (Fase 6).

Uso: python3 op_tools/maps/build_mar_baratie.py [--preview out.png]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base_mapa as B
import arte_baratie as A
import arte_shells as AS

M = B.Mapa("MarBaratie", "mar_baratie", w=64, h=40, relleno=B.AGUA)

# corrientes (a 6 o más casillas de los bordes con conexión)
M.corriente(6, 27, 10, 2, "E")
M.corriente(48, 6, 2, 10, "S")
M.corriente(48, 16, 10, 2, "E")
for (t, x, y) in (("roca_g", 8, 6), ("remolino", 14, 14), ("roca_p", 4, 33), ("roca_g", 52, 30),
                  ("remolino", 34, 30), ("roca_p", 26, 4), ("roca_p", 56, 24), ("remolino", 40, 2),
                  ("roca_g", 10, 20)):
    M.pieza(t, x, y)

# --- el Baratie ---
X, Y = 22, 10          # esquina de arriba a la izquierda del casco
L = 20                 # largo del casco (columnas X..X+L-1)
for x in range(X + 1, X + L - 1):
    M.sobre(x, Y, A.borda_arriba(), 1)
    M.sobre(x, Y + 8, A.casco(0), 1)
    M.sobre(x, Y + 9, A.casco(1), 1)
    for y in range(Y + 1, Y + 8):
        M.sobre(x, y, A.cubierta((x + y) % 2), 0)
for y in range(Y + 1, Y + 8):
    M.sobre(X, y, A.borda_lado(0), 1)
    M.sobre(X + L - 1, y, A.borda_lado(1), 1)
M.sobre(X, Y, A.esquina(0, 0), 1)
M.sobre(X + L - 1, Y, A.esquina(1, 0), 1)
M.sobre(X, Y + 8, A.esquina(0, 1), 1)
M.sobre(X + L - 1, Y + 8, A.esquina(1, 1), 1)
M.sobre(X, Y + 9, A.casco(1), 1)
M.sobre(X + L - 1, Y + 9, A.casco(1), 1)
M.sobre_grande(X - 4, Y + 1, A.cabeza_pez(), 1)
M.sobre_grande(X + L, Y + 1, A.cola_pez(), 1)
for x in (X + 4, X + 14):
    M.sobre_grande(x, Y - 1, A.aleta_lado(1), 1)
    M.sobre_grande(x, Y + 10, A.aleta_lado(0), 1)
# el restaurante (edificio de Portual con ojos de buey), puerta en (X+9, Y+5)
M.copy(B.SP, 25, 8, 7, 5, X + 6, Y + 1)
c = AS.cartel("BARATIE", fondo=(40, 90, 150), luz=(80, 140, 200), letras=(255, 239, 173), w=48)
for i in range(3):
    M.sobre(X + 8 + i, Y + 2, c.crop((i * 16, 0, i * 16 + 16, 16)))
# pasarela del costado sur (se sube desde la barca) y trampilla de la bodega
PAS = X + 9
for x in (PAS, PAS + 1):
    M.sobre(x, Y + 8, A.pasarela(0), 0)
    M.sobre(x, Y + 9, A.pasarela(1), 0)
M.sobre(X + 16, Y + 6, A.escotilla(), 0, behavior=0x60)
M.put(X + 3, Y + 6, B.SIGN)        # carta del día

if __name__ == "__main__":
    M.main()
