#!/usr/bin/env python3
"""LUFFY en el mapa y su balsa, a partir de las láminas del usuario
(op_tools/sprites/referencias/):
  luffy_mapa_4_formas.webp  base, Gear Second, Gear Fourth y Gear Fifth (3 pasos x 4 direcciones)
  luffy_mapa_5_formas.webp  de aquí sale Gear Third (4 pasos x 4 direcciones)
  balsa_mapa.webp           la balsa (3 fotogramas x 4 direcciones)

Genera:
  graphics/object_events/pics/onepiece/luffy_<forma>.png        12 fotogramas 32x32:
      0 abajo, 1 arriba, 2 izquierda, 3 derecha (quieto), 4-5 abajo, 6-7 arriba,
      8-9 izquierda, 10-11 derecha (pasos)
  graphics/object_events/pics/onepiece/luffy_<forma>_balsa.png  8 fotogramas 32x32:
      0-3 vacíos (navegando solo se ve el barco), 4-7 de cuerpo entero (al subir y bajar)
  graphics/object_events/palettes/onepiece/luffy_<forma>.pal
  graphics/field_effects/pics/onepiece/balsa.png  12 fotogramas 64x64 (abajo, arriba,
      izquierda, derecha; 3 fotogramas cada una, con las olas)
  graphics/object_events/pics/onepiece/balsa_muelle.png  la balsa amarrada (9 fotogramas 64x64)
  graphics/object_events/palettes/onepiece/balsa.pal
Uso: python3 op_tools/sprites/luffy_mapa_usuario.py [--preview salida.png]
"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import desde_lamina as L

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
REF = os.path.join(RAIZ, "op_tools/sprites/referencias")
PICS = os.path.join(RAIZ, "graphics/object_events/pics/onepiece")
PALS = os.path.join(RAIZ, "graphics/object_events/palettes/onepiece")
FLD = os.path.join(RAIZ, "graphics/field_effects/pics/onepiece")
TRANSP = (115, 197, 164)
BLANCOS = [(254, 254, 254), (249, 249, 249), (244, 244, 244), (238, 238, 238)]
ALTO_LUFFY = 21            # altura de Luffy (forma base) en el mapa: la de Brendan en Esmeralda
BASE_BALSA = 14            # navegando: la base de la balsa queda a estos píxeles del borde de abajo
BASE_MUELLE = 1            # amarrada en el muelle

# filas en las dos láminas de Luffy: abajo, arriba, derecha, izquierda
FILAS4 = [(205, 372), (378, 548), (552, 725), (738, 905)]
FILAS5 = [(255, 377), (416, 547), (583, 708), (748, 872)]
FORMAS = {   # forma: (lámina, x0, x1, nº de pasos dibujados, qué pasos usar: quieto, paso1, paso2)
    "base": ("luffy_mapa_4_formas", 110, 442, 3, (0, 1, 2)),
    "g2": ("luffy_mapa_4_formas", 446, 796, 3, (0, 1, 2)),
    "g3": ("luffy_mapa_5_formas", 640, 942, 4, (0, 1, 3)),
    "g4": ("luffy_mapa_4_formas", 800, 1170, 3, (0, 1, 2)),
    "g5": ("luffy_mapa_4_formas", 1172, 1536, 3, (0, 1, 2)),
}
BASE5 = (88, 372)   # Luffy base en la lámina de 5 formas (para igualar la escala)


def recorte(lam, caja):
    return L.recortar(lam, caja, BLANCOS, tolerancia=26, desde_borde=True, huecos=False)


def filas_forma(lam, x0, x1, filas, n):
    """[fila][paso] -> RGBA recortado"""
    return [[recorte(lam, c) for c in L.celdas(lam, (x0, y0, x1, y1), n)] for y0, y1 in filas]


def luffy():
    lams = {k: Image.open(os.path.join(REF, k + ".webp")).convert("RGB")
            for k in ("luffy_mapa_4_formas", "luffy_mapa_5_formas")}
    # escala de cada lámina: Luffy base de frente, quieto, mide ALTO_LUFFY
    esc = {}
    b4 = filas_forma(lams["luffy_mapa_4_formas"], 110, 442, FILAS4[:1], 3)[0][0]
    esc["luffy_mapa_4_formas"] = ALTO_LUFFY / b4.size[1]
    b5 = filas_forma(lams["luffy_mapa_5_formas"], *BASE5, FILAS5[:1], 4)[0][0]
    esc["luffy_mapa_5_formas"] = ALTO_LUFFY / b5.size[1]
    hechas = {}
    for forma, (lam_n, x0, x1, n, (q, p1, p2)) in FORMAS.items():
        lam = lams[lam_n]
        filas = filas_forma(lam, x0, x1, FILAS4 if lam_n.endswith("4_formas") else FILAS5, n)
        abajo, arriba, derecha, izquierda = [[L.escalar(f, esc[lam_n]) for f in fila] for fila in filas]
        por_dir = [abajo, arriba, izquierda, derecha]
        quietos = [d[q] for d in por_dir]
        pasos = [x for d in por_dir for x in (d[p1], d[p2])]
        andar = [L.colocar(f, 32, 32, abajo=1) for f in quietos + pasos]   # pies a 1 px del borde, como Brendan
        # navegando solo se ve el barco (petición del usuario): Luffy no se dibuja encima;
        # de cuerpo entero solo al subir y al bajar de la balsa
        dentro = [Image.new("RGBA", (32, 32), (0, 0, 0, 0)) for _ in quietos]
        balsa = dentro + [L.colocar(f, 32, 32, abajo=1) for f in quietos]
        pal = L.paleta_comun(andar + balsa)
        L.guardar(np.vstack([L.indexar(f, pal) for f in andar]), TRANSP, pal, os.path.join(PICS, "luffy_%s.png" % forma))
        L.guardar(np.vstack([L.indexar(f, pal) for f in balsa]), TRANSP, pal, os.path.join(PICS, "luffy_%s_balsa.png" % forma))
        L.jasc(os.path.join(PALS, "luffy_%s.pal" % forma), [TRANSP] + pal)
        hechas[forma] = (andar, balsa, pal)
    return hechas


def balsa():
    lam = Image.open(os.path.join(REF, "balsa_mapa.webp")).convert("RGB")
    filas = [(120, 372), (374, 618), (618, 842), (846, 1070)]       # abajo, arriba, izquierda, derecha
    fot = [[L.recortar(lam, c, None, tolerancia=34) for c in L.celdas(lam, (300, y0, 1260, y1), 3)]
           for y0, y1 in filas]
    esc = 44 / fot[0][0].size[1]
    esc_f = [[L.escalar(f, esc) for f in fila] for fila in fot]
    peq = [[L.colocar(f, 64, 64, abajo=BASE_BALSA) for f in fila] for fila in esc_f]
    todas = [f for fila in peq for f in fila]
    pal = L.paleta_comun(todas)
    os.makedirs(FLD, exist_ok=True)
    L.guardar(np.vstack([L.indexar(f, pal) for f in todas]), TRANSP, pal, os.path.join(FLD, "balsa.png"))
    # amarrada en el muelle: formato estándar de 9 fotogramas (la derecha es el espejo)
    # (más abajo en el lienzo: flota en la casilla de agua donde está amarrada)
    ab, ar, iz = [L.colocar(esc_f[d][0], 64, 64, abajo=BASE_MUELLE) for d in range(3)]
    muelle = [ab, ar, iz, ab, ab, ar, ar, iz, iz]
    L.guardar(np.vstack([L.indexar(f, pal) for f in muelle]), TRANSP, pal, os.path.join(PICS, "balsa_muelle.png"))
    L.jasc(os.path.join(PALS, "balsa.pal"), [TRANSP] + pal)
    return peq


def main():
    # LUFFY en el mapa ya no sale de aquí: es un muñeco de Esmeralda (op_tools/sprites/luffy_monigote.py)
    hechas = luffy() if "--luffy-antiguo" in sys.argv else {}
    peq = balsa()
    print("Luffy en el mapa:", ", ".join(hechas), "| balsa: 12 fotogramas 64x64")
    if "--preview" in sys.argv:
        Z = 3
        c = Image.new("RGBA", (12 * 34 * Z, 5 * 100 * Z), TRANSP + (255,))
        for k, (forma, (andar, balsa_f, _)) in enumerate(hechas.items()):
            for i, f in enumerate(andar):
                c.alpha_composite(f.resize((32 * Z, 32 * Z), 0), (i * 34 * Z, k * 100 * Z))
            # Luffy dentro de la balsa, como en el juego: el barco debajo, Luffy encima
            for d in range(4):
                b = peq[d][0].copy()
                b.alpha_composite(balsa_f[d], (16, 8))
                c.alpha_composite(b.resize((64 * Z, 64 * Z), 0), (d * 68 * Z, k * 100 * Z + 34 * Z))
            for d in range(4):
                c.alpha_composite(balsa_f[4 + d].resize((32 * Z, 32 * Z), 0), ((8 + d) * 34 * Z, k * 100 * Z + 50 * Z))
        c.save(sys.argv[-1])

if __name__ == "__main__":
    main()
