#!/usr/bin/env python3
"""Efectos de las técnicas de SHANKS a partir de las láminas del usuario
(op_tools/sprites/referencias/shanks_vfx.webp: "VFX de combate"; el barco Red Force
sale del recuadro de la técnica en shanks_combate_formas.webp).

Genera en graphics/battle_anims/sprites/onepiece/ un png + pal por efecto (nombre,
tamaño y caja en EFECTOS). Todos miran a la derecha: OP_AnimLineal los voltea cuando
ataca el rival.
"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import desde_lamina as L

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
VFX = os.path.join(RAIZ, "op_tools/sprites/referencias/shanks_vfx.webp")
COMBATE = os.path.join(RAIZ, "op_tools/sprites/referencias/shanks_combate_formas.webp")
DEST = os.path.join(RAIZ, "graphics/battle_anims/sprites/onepiece")
TRANSP = (0, 0, 0)

# nombre: (lámina, caja, ancho, alto)
EFECTOS = {
    "sh_corte":      (VFX, (465, 125, 575, 200), 32, 32),    # corte de espada blanco (fotograma 5)
    "sh_corte_rojo": (VFX, (1125, 120, 1225, 200), 32, 32),  # corte avanzado rojo, Hakokū (5)
    "sh_conquistador": (VFX, (650, 255, 785, 365), 64, 64),  # explosión del Haki del Conquistador (8)
    "sh_pulso":      (VFX, (1390, 265, 1520, 362), 64, 32),  # pulso de Haki, onda expansiva (6)
    "sh_aura":       (VFX, (398, 430, 478, 515), 32, 32),    # aura de Haki, llamas (6)
    "sh_rayo":       (VFX, (1365, 442, 1522, 512), 64, 32),  # rayo de Haki (6)
    "sh_choque":     (VFX, (700, 596, 780, 660), 32, 32),    # choque de espadas (3)
    "sh_rafaga":     (VFX, (1418, 585, 1522, 660), 32, 32),  # ráfaga de cortes (6)
    "sh_onda":       (VFX, (428, 712, 522, 792), 64, 32),    # onda de choque en el suelo (6)
    "sh_velocidad":  (VFX, (840, 730, 930, 790), 32, 32),    # líneas de velocidad (4)
    "sh_destello":   (VFX, (760, 885, 830, 950), 32, 32),    # destello de impacto (3)
    "sh_barco":      (COMBATE, (1022, 778, 1164, 836), 64, 32),  # el Red Force entre olas
}


def recorta(A, caja, oscuro):
    x0, y0, x1, y1 = caja
    a = A[y0:y1, x0:x1]
    mx, mn = a.max(axis=2), a.min(axis=2)
    if oscuro:                                   # fondo gris casi negro (con cuadros)
        cand = (mx < 75) & (mx - mn < 28)
    else:                                        # fondo crema de la lámina de combate
        cand = (mn > 150) & (mx - mn < 45)
    etq, _ = L._componentes(cand)
    borde = set(np.unique(np.concatenate([etq[0], etq[-1], etq[:, 0], etq[:, -1]]))) - {0}
    fig = ~np.isin(etq, list(borde))
    if oscuro:
        fig &= ~((mx < 45) & (mx - mn < 20))       # los cuadros oscuros sueltos dentro del efecto
    etiq, tam = L._componentes(fig)
    mayor = max(tam[1:])
    fig = np.isin(etiq, [i for i in range(1, len(tam)) if tam[i] >= max(4, mayor * 0.01)])
    ys, xs = np.nonzero(fig)
    rgba = np.dstack([a, fig * 255]).astype(np.uint8)[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return Image.fromarray(rgba, "RGBA")


# los efectos blancos llevan contorno oscuro: si no, sobre el cielo claro del combate no se ven
CONTORNO = {"sh_corte": (56, 64, 104), "sh_velocidad": (56, 64, 104)}


def contorno(im, color):
    a = np.array(im)
    op = a[..., 3] > 0
    vec = np.zeros_like(op)
    vec[1:] |= op[:-1]; vec[:-1] |= op[1:]; vec[:, 1:] |= op[:, :-1]; vec[:, :-1] |= op[:, 1:]
    borde = vec & ~op
    a[borde] = list(color) + [255]
    return Image.fromarray(a, "RGBA")


def main():
    laminas = {VFX: np.array(Image.open(VFX).convert("RGB")).astype(int),
               COMBATE: np.array(Image.open(COMBATE).convert("RGB")).astype(int)}
    os.makedirs(DEST, exist_ok=True)
    hechas = []
    for nombre, (lam, caja, w, h) in EFECTOS.items():
        im = L.reducir(recorta(laminas[lam], caja, lam == VFX), w, h, margen=1 if nombre in CONTORNO else 0, abajo=False)
        if nombre in CONTORNO:
            im = contorno(im, CONTORNO[nombre])
        pal = L.paleta_croma([im])
        L.guardar(L.indexar(im, pal), TRANSP, pal, os.path.join(DEST, nombre + ".png"))
        L.jasc(os.path.join(DEST, nombre + ".pal"), [TRANSP] + pal)
        hechas.append(im)
    print("efectos de Shanks:", ", ".join(EFECTOS))
    if "--preview" in sys.argv:
        c = Image.new("RGB", (len(hechas) * 136, 136), (40, 60, 120))
        for i, im in enumerate(hechas):
            g = im.resize((im.width * 2, im.height * 2), 0)
            c.paste(g, (i * 136, 0), g)
        c.save(sys.argv[-1])


if __name__ == "__main__":
    main()
