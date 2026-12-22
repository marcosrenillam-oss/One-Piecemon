#!/usr/bin/env python3
"""Red Force a partir de la lámina dibujada por el usuario
(op_tools/sprites/referencias/red_force_usuario.png).

Objeto de 128x64 con 9 fotogramas (formato de los personajes del mapa):
  0 de frente (abajo), 1 de popa (arriba), 2 de lado mirando a la izquierda
  (la derecha es su espejo), 3-8 los mismos para los pasos.
Genera graphics/object_events/pics/onepiece/red_force.png y su paleta.
Sustituye a op_tools/sprites/red_force.py (el dibujo hecho por código).
"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import desde_lamina as L

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
LAMINA = os.path.join(RAIZ, "op_tools/sprites/referencias/red_force_usuario.png")
FONDOS = [(250, 250, 250), (243, 243, 243)]
TRANSP = (115, 197, 164)

IZQUIERDA = (790, 10, 1450, 445)
FRENTE = (280, 490, 580, 975)
POPA = (965, 450, 1220, 980)


def main():
    lam = Image.open(LAMINA)
    ver = lambda caja: L.recortar(lam, caja, FONDOS, tolerancia=24, desde_borde=True)
    lado = L.reducir(ver(IZQUIERDA), 128, 64)
    frente = L.reducir(ver(FRENTE), 128, 64)
    popa = L.reducir(ver(POPA), 128, 64)
    pal = L.paleta_comun([lado, frente, popa])
    fot = [frente, popa, lado, frente, frente, popa, popa, lado, lado]
    L.guardar(np.vstack([L.indexar(f, pal) for f in fot]), TRANSP, pal,
              os.path.join(RAIZ, "graphics/object_events/pics/onepiece/red_force.png"))
    L.jasc(os.path.join(RAIZ, "graphics/object_events/palettes/onepiece/red_force.pal"), [TRANSP] + pal)
    print("Red Force (lámina del usuario): 9 fotogramas de 128x64")
    if "--preview" in sys.argv:
        im = Image.open(os.path.join(RAIZ, "graphics/object_events/pics/onepiece/red_force.png")).convert("RGB")
        c = Image.new("RGB", (128 * 3 * 3, 64 * 3), TRANSP)
        for k in range(3):
            c.paste(im.crop((0, 64 * k, 128, 64 * k + 64)).resize((384, 192), 0), (k * 384, 0))
        c.save(sys.argv[-1])


if __name__ == "__main__":
    main()
