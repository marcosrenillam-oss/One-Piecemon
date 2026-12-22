#!/usr/bin/env python3
"""BONK PUNCH en el mapa como un muñeco de Pokémon Esmeralda (lámina del usuario:
op_tools/sprites/referencias/bonk_mapa.webp).

El cuerpo es el del KARATEKA de Esmeralda (people/black_belt.png, 9 fotogramas: hombros
anchos y brazos gordos) y encima se pinta a Bonk píxel a píxel: pelo negro de punta, camisa
clara abierta en pico, faja roja, pantalón oliva y botas marrones.
Formas (cada una cambia la silueta, para que se note al andar):
  base     camisa clara y faja roja
  combate  chaleco negro sin mangas, brazos al aire y vendas en los puños
  maximo   el chaleco con el abrigo negro de borde dorado y guantes marrones
Escribe graphics/object_events/pics/onepiece/bonk[_forma].png (32x32 x 9) y su .pal.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import monigote_comun as M

T, P1, P2, P3, P4 = 0, 1, 2, 3, 4
S_CL, S, OUT = 5, 6, 7
F_CL, F, F_OSC = 8, 9, 10          # la faja roja
H, H_OSC = 11, 12                  # pelo negro (y el chaleco)
PANT, PANT_OSC, BOTA = 13, 14, 15

PALETA = {"base": [(115, 197, 164), (255, 213, 180), (255, 197, 148), (222, 148, 115), (123, 65, 65),
                   (240, 236, 220), (196, 188, 168), (32, 28, 32),
                   (216, 72, 64), (160, 40, 40), (96, 20, 24),
                   (80, 72, 72), (44, 40, 44), (112, 104, 68), (68, 62, 42), (128, 76, 40)]}
PALETA["combate"] = list(PALETA["base"])
PALETA["maximo"] = list(PALETA["base"])
PALETA["maximo"][S] = (232, 176, 40)               # el borde dorado del abrigo y la hebilla
NOMBRE = {"base": "bonk", "combate": "bonk_combate", "maximo": "bonk_maximo"}


def bonk(s, vista, forma):
    c = np.zeros_like(s)
    arriba = min(y for y in range(32) if s[y].any())
    cabeza = arriba + 10                     # hasta aquí, pelo y cara
    filas_cinto = [y for y in range(32) if (s[y] == 10).any() and y > arriba + 10]
    cinto = min(filas_cinto) if filas_cinto else None
    fin = max(y for y in range(32) if s[y].any())
    filas_x = [np.nonzero(s[y])[0] for y in range(32)]
    for y in range(32):
        for x in range(16):
            v = s[y, x]
            if v == 0:
                continue
            borde = M.toca_vacio(s, y, x)
            if v in (11, 12, 13):                           # pelo (cinta incluida): negro
                n = {11: H, 12: H, 13: H_OSC}[v] if y < cabeza else F_OSC
            elif v == 15:
                n = OUT
            elif v in (1, 2, 3, 4):
                n = v
                if y >= fin - 1:
                    n = BOTA if v != 4 else OUT          # botas
            elif v in (8, 9, 10):                           # cinturón verde: faja roja
                n = {8: F_CL, 9: F, 10: F_OSC}[v]
            elif y < cabeza and v in (5, 14, 6) and vista != "frente":
                n = OUT if borde else (H if v != 6 else H_OSC)   # la nuca: pelo negro
            elif y < arriba + 7 and v in (5, 14) and 4 <= x <= 11 and vista != "lado":
                n = P1                                      # la frente (sin cinta)
            elif y < arriba + 7 and v == 6 and 4 <= x <= 11 and vista != "lado":
                n = P3
            elif v in (5, 14, 6, 7):
                abajo = (cinto is not None and y > cinto) or (cinto is None and y >= fin - 5)
                if abajo:                                   # pantalón oliva
                    n = {5: PANT, 14: PANT, 6: PANT_OSC, 7: OUT}[v]
                else:                                       # camisa clara
                    n = {5: S_CL, 14: S_CL, 6: S, 7: OUT}[v]
                    if forma != "base":
                        xs = filas_x[y]
                        brazo = vista != "lado" and (x <= xs.min() + 2 or x >= xs.max() - 2) and y >= cabeza
                        if brazo or (vista != "lado" and y < cabeza):
                            n = {5: P1, 14: P1, 6: P3, 7: P4}[v]     # brazos y hombros al aire
                            if borde:
                                n = OUT
                        else:
                            n = {5: H, 14: H, 6: H_OSC, 7: OUT}[v]   # chaleco negro
            else:
                n = v
            c[y, x] = n
    if forma != "base":                                     # vendas (combate) o guantes (máximo)
        for y in range(cabeza, fin - 2):
            for x in range(16):
                if c[y, x] in (P1, P2) and s[y, x] in (1, 2) and y >= cabeza + 2:
                    xs = filas_x[y]
                    if x <= xs.min() + 1 or x >= xs.max() - 1:
                        c[y, x] = (S_CL if (y % 2) else S) if forma == "combate" else BOTA
    return c, arriba, cabeza


def main():
    fots = M.fotogramas("black_belt")
    hechas = {}
    for forma in ("base", "combate", "maximo"):
        fotos = []
        for f, s in enumerate(fots):
            vista = M.VISTA[f]
            c16, arriba, cabeza = bonk(s, vista, forma)
            c = M.lienzo(c16)
            fin = max(y for y in range(32) if c[y].any())
            if forma == "maximo":
                M.capa(c, vista, cabeza - 1, fin, H_OSC, H, S, ancho=3, ondea=0, f=f)
            fotos.append(c)
        M.guardar(fotos, PALETA[forma], os.path.join(M.PICS, NOMBRE[forma] + ".png"),
                  os.path.join(M.PALS, NOMBRE[forma] + ".pal"))
        hechas[forma] = fotos
    print("BONK PUNCH en el mapa: 3 formas x 9 fotogramas")
    if "--preview" in sys.argv:
        M.muestra(hechas, PALETA, sys.argv[-1])


if __name__ == "__main__":
    main()
