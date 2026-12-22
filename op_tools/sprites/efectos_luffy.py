#!/usr/bin/env python3
"""Efectos de las técnicas de LUFFY a partir de las láminas del usuario
(op_tools/sprites/referencias/luffy_formas_combate.webp: el recuadro
"RECURSOS VISUALES (EFECTOS)" y el puño del ejemplo de Gigant Pistol).

Genera en graphics/battle_anims/sprites/onepiece/ un png + pal por efecto
(los nombres y tamaños están en EFECTOS). Todos miran a la derecha: el
proyectil se voltea solo cuando ataca el rival (OP_AnimLineal).
"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import desde_lamina as L

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
LAMINA = os.path.join(RAIZ, "op_tools/sprites/referencias/luffy_formas_combate.webp")
DEST = os.path.join(RAIZ, "graphics/battle_anims/sprites/onepiece")
TRANSP = (0, 0, 0)

# nombre: (caja en la lámina, ancho, alto, fondo) ; fondo "noche" = recuadro azul oscuro, "lila" = viñeta de combate
EFECTOS = {
    "fuego":      ((825, 788, 890, 828), 32, 16, "noche"),    # estela de fuego del puño (Jet)
    "estrella":   ((955, 788, 1002, 836), 32, 32, "noche"),   # destello del impacto
    "humo":       ((1008, 788, 1088, 836), 32, 32, "noche"),  # nube de vapor (Gear Second)
    "torbellino": ((825, 842, 903, 890), 32, 32, "noche"),    # remolino (Campana, Snake Man)
    "rocas":      ((905, 840, 1005, 896), 32, 32, "noche"),   # suelo que salta (Stamp)
    "estela":     ((1090, 840, 1180, 895), 64, 32, "noche"),  # puño rojo con estela (Dawn Rocket)
    "aura":       ((826, 900, 900, 972), 32, 32, "noche"),    # aura roja de Haki (Gear Fourth)
    "haki":       ((910, 905, 1005, 970), 64, 64, "noche"),   # puño gigante de Haki (King Kong Gun)
    "nube":       ((1012, 905, 1100, 970), 64, 64, "noche"),  # nubes blancas de Nika (Gear Fifth)
    "gigante":    ((990, 366, 1142, 421), 64, 32, "lila"),    # puño gigante (Gigant Pistol)
}


def recorta(A, caja, fondo):
    x0, y0, x1, y1 = caja
    a = A[y0:y1, x0:x1]
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    if fondo == "noche":
        bg = (a.max(axis=2) < 70) & (b >= r)          # azul marino casi negro
        etiq, _ = L._componentes(bg)                  # solo el que toca el borde: el puño de Haki es oscuro
        borde = set(np.unique(np.concatenate([etiq[0], etiq[-1], etiq[:, 0], etiq[:, -1]]))) - {0}
        bg = np.isin(etiq, list(borde))
    else:
        bg = (b - r > 40) & (b > 170) & (r < 215)     # lila de la viñeta
    fig = ~bg
    etiq, tam = L._componentes(fig)
    mayor = max(tam[1:])
    fig = np.isin(etiq, [i for i in range(1, len(tam)) if tam[i] >= mayor * 0.05])
    ys, xs = np.nonzero(fig)
    rgba = np.dstack([a, fig * 255]).astype(np.uint8)[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return Image.fromarray(rgba, "RGBA")


def main():
    A = np.array(Image.open(LAMINA).convert("RGB")).astype(int)
    os.makedirs(DEST, exist_ok=True)
    hechas = []
    for nombre, (caja, w, h, fondo) in EFECTOS.items():
        im = L.reducir(recorta(A, caja, fondo), w, h, margen=0, abajo=False)
        pal = L.paleta_croma([im])
        L.guardar(L.indexar(im, pal), TRANSP, pal, os.path.join(DEST, nombre + ".png"))
        L.jasc(os.path.join(DEST, nombre + ".pal"), [TRANSP] + pal)
        hechas.append(im)
    print("efectos de Luffy:", ", ".join(EFECTOS))
    if "--preview" in sys.argv:
        c = Image.new("RGB", (10 * 136, 136), (40, 60, 120))
        for i, im in enumerate(hechas):
            g = im.resize((im.width * 2, im.height * 2), 0)
            c.paste(g, (i * 136, 0), g)
        c.save(sys.argv[-1])


if __name__ == "__main__":
    main()
