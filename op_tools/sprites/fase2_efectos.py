#!/usr/bin/env python3
"""Efectos de las 21 técnicas de ZORO, NAMI, KOBY, HELMEPPO, MORGAN y ALVIDA: cada técnica usa el
efecto dibujado en su fila de la tabla de movimientos de la lámina del usuario
(op_tools/sprites/referencias/<nombre>_completo.webp, columna «Efecto»).

Genera graphics/battle_anims/sprites/onepiece/<pj>_NN.png/.pal; los da de alta
efectos_tripulacion.py (que importa EFECTOS de aquí).
Uso: python3 op_tools/sprites/fase2_efectos.py [--preview salida.png]
"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import desde_lamina as L

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
REF = os.path.join(RAIZ, "op_tools/sprites/referencias")

# prefijo: (lámina, [(x0, x1, líneas de la rejilla de la tabla)])
TABLAS = {
    "zo": ("zoro_completo", [(362, 468, [371, 393, 414, 437, 459, 481, 502, 522, 543, 564, 585, 605, 625, 645,
                                         666, 685, 706, 727, 747, 769, 790, 822])]),
    "na": ("nami_completo", [(1134, 1282, [75, 119, 157, 193, 225, 263, 299, 334, 369, 407, 442, 477, 512, 551,
                                           586, 621, 655, 692, 732, 771, 813, 864])]),
    "kb": ("koby_completo", [(300, 488, [465, 496, 522, 548, 573, 598, 622, 646, 669, 693, 716, 741, 765, 790,
                                         813, 835, 860, 883, 908, 934, 966, 995])]),
    "he": ("helmeppo_completo", [(586, 648, [396, 423, 445, 466, 486, 506, 527, 548, 569, 589, 611, 632, 653,
                                             675, 696, 717, 737, 757, 777, 798, 820, 841])]),
    "mg": ("morgan_completo", [(455, 592, [532, 574, 613, 654, 694, 733, 773, 813, 853, 893, 933, 988]),
                               (798, 928, [531, 574, 613, 654, 694, 733, 773, 813, 853, 905, 988])]),
    "av": ("alvida_completo", [(752, 858, [130, 163, 194, 225, 257, 288, 318, 348, 379, 410, 440, 471, 502,
                                           533, 564, 594, 625, 656, 686, 716, 749, 786])]),
}


def celdas(pref):
    lam, cols = TABLAS[pref]
    out = []
    for x0, x1, ys in cols:
        for a, b in zip(ys, ys[1:]):
            out.append((lam, (x0, a + 3, x1, b - 2)))
    assert len(out) == 21, (pref, len(out))
    return out


def recorta(A, caja):
    """Lo que no es fondo claro de la celda, unido o no, en su caja mínima."""
    x0, y0, x1, y1 = caja
    a = A[y0:y1, x0:x1]
    mx, mn = a.max(axis=2), a.min(axis=2)
    claro = (mn > 200) & (mx - mn < 40)            # fondo blanco/crema de la tabla
    rejilla = (mx - mn < 30) & (mn > 120) & (mn < 215)   # líneas grises
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    rejilla |= (g > r + 25) & (np.abs(g - b) < 35) & (mx < 150)   # marcos verde azulado
    etq, _ = L._componentes(claro | rejilla)
    borde = set(np.unique(np.concatenate([etq[0], etq[-1], etq[:, 0], etq[:, -1]]))) - {0}
    fig = ~np.isin(etq, list(borde))
    etiq, tam = L._componentes(fig)
    if len(tam) <= 1:
        return None
    for i in range(1, len(tam)):                    # rayas de la rejilla: finas y largas
        ys, xs = np.nonzero(etiq == i)
        alto, ancho = ys.max() - ys.min() + 1, xs.max() - xs.min() + 1
        if (ancho <= 3 and alto >= 6) or (alto <= 3 and ancho >= 14):
            tam[i] = 0
    mayor = max(tam[1:])
    if mayor == 0:
        return None
    fig = np.isin(etiq, [i for i in range(1, len(tam)) if tam[i] >= max(6, mayor * 0.04)])
    ys, xs = np.nonzero(fig)
    rgba = np.dstack([a, fig * 255]).astype(np.uint8)[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return Image.fromarray(rgba, "RGBA")


def encajar(im):
    """32x32 si es compacto, 64x32 si es alargado; hasta x2 con vecino más próximo."""
    w, h = im.size
    W, H = (64, 32) if w > 1.5 * h else (32, 32)
    esc = min((W - 2) / w, (H - 2) / h)
    if esc > 1:
        esc = min(2, int(esc))
        im = im.resize((w * esc, h * esc), Image.NEAREST)
        lienzo = Image.new("RGBA", (W, H))
        lienzo.paste(im, ((W - im.width) // 2, (H - im.height) // 2), im)
        return lienzo
    return L.reducir(im, W, H, margen=1, abajo=False)


EFECTOS = {}           # nombre: (prefijo, número 1..21, ancho, alto)


def generar(guardar=True):
    lams = {}
    hechos = []
    for pref in TABLAS:
        for n, (lam, caja) in enumerate(celdas(pref), 1):
            if lam not in lams:
                lams[lam] = np.array(Image.open(os.path.join(REF, lam + ".webp")).convert("RGB")).astype(int)
            im = encajar(recorta(lams[lam], caja))
            nombre = "%s_%02d" % (pref, n)
            EFECTOS[nombre] = (pref, n) + im.size
            hechos.append(im)
            if guardar:
                pal = L.paleta_croma([im])
                dest = os.path.join(RAIZ, "graphics/battle_anims/sprites/onepiece")
                L.guardar(L.indexar(im, pal), (115, 197, 164), pal, os.path.join(dest, nombre + ".png"))
                L.jasc(os.path.join(dest, nombre + ".pal"), [(115, 197, 164)] + pal)
    return hechos


def tamanos():
    """Tamaño de cada efecto sin escribir nada (para registrar y para las animaciones)."""
    if not EFECTOS:
        for nombre in sorted(os.listdir(os.path.join(RAIZ, "graphics/battle_anims/sprites/onepiece"))):
            if nombre.endswith(".png") and nombre[:3] in [p + "_" for p in TABLAS]:
                im = Image.open(os.path.join(RAIZ, "graphics/battle_anims/sprites/onepiece", nombre))
                EFECTOS[nombre[:-4]] = (nombre[:2], int(nombre[3:5])) + im.size
    return EFECTOS


if __name__ == "__main__":
    hechos = generar()
    print("efectos de la fase 2:", len(hechos))
    if "--preview" in sys.argv:
        c = Image.new("RGB", (21 * 136, len(TABLAS) * 72), (150, 190, 230))
        for i, im in enumerate(hechos):
            g = im.resize((im.width * 2, im.height * 2), 0)
            c.paste(g, ((i % 21) * 136, (i // 21) * 72), g)
        c.save(sys.argv[-1])
