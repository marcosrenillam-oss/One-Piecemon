#!/usr/bin/env python3
"""Mar de la Red Line (Fase 7): el final del East Blue.

  - Tormenta. A la izquierda se llega desde el Mar de Loguetown.
  - En un islote, el faro cuya luz señala la entrada a la GRAND LINE.
  - A la derecha, la RED LINE: la muralla de roca roja que da la vuelta al mundo, con el canal de
    la REVERSE MOUNTAIN abierto en ella. Al llegar al canal se acaba el East Blue (de momento).

Uso: python3 op_tools/maps/build_grandline.py [--preview out.png]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base_mapa as B
import arte_loguetown as A

W, H = 64, 40
M = B.Mapa("MarGrandLine", "mar_grandline", w=W, h=H, relleno=B.AGUA)
X0 = 46                    # cara oeste de la Red Line
C0, C1 = 18, 21            # filas del canal
hecho = {}
for y in range(H):
    for x in range(X0, W):
        if C0 <= y <= C1:
            continue
        if x == X0:
            t = "oeste"
        elif y == C0 - 1:
            t = "norte"
        elif y == C1 + 1:
            t = "sur"
        else:
            t = "dentro"
        k = (t, (x * 5 + y * 3) % 16)
        if k in hecho:                     # misma pieza -> mismo metatile (caben 512)
            M.put(x, y, hecho[k])
        else:
            M.sobre(x, y, A.roca_roja(t, x, y), 1)
            hecho[k] = M.get(x, y)
M.corriente(56, C0, W - 56, C1 - C0 + 1, "E")     # el agua sube por la montaña (más allá del aviso)
M.pieza("roca_g", 20, 12)
M.sobre_grande(20, 9, A.faro(), 1, arriba=2)
for (t, x, y) in (("roca_p", 10, 4), ("remolino", 30, 26), ("roca_g", 36, 6), ("roca_p", 40, 32),
                  ("remolino", 14, 30), ("roca_p", 28, 18)):
    M.pieza(t, x, y)

if __name__ == "__main__":
    M.main()
