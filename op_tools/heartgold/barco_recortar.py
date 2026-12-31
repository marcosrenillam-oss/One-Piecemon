#!/usr/bin/env python3
"""Saca de la lámina del barco de Alvida las piezas con las que se monta en 3D (una sola vez).

Cada pieza se perfila con su silueta (sin suelo ni mar), se reduce al tamaño de píxel del juego
con 15 colores y línea limpia, y se guarda como textura en heartgold/barco/.

    python3 barco_recortar.py CARPETA_DE_LAS_LAMINAS [--hoja salida.png]
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

import munecos
import desde_lamina as L

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
DESTINO = os.path.join(RAIZ, "heartgold", "barco")
NADA = (255, 0, 255)


def caja(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def ovalo(x0, y0, x1, y1, n=24):
    cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    return [(cx + rx * np.cos(t), cy + ry * np.sin(t)) for t in np.linspace(0, 2 * np.pi, n, endpoint=False)]


def barril(x0, y0, x1, y1):
    alto = (x1 - x0) * 0.45
    return [ovalo(x0, y0, x1, y0 + alto), caja(x0 + 1, y0 + alto / 2, x1 - 1, y1 - alto / 2),
            ovalo(x0, y1 - alto, x1, y1)]


# nombre: (siluetas, escala (píxeles de lámina por píxel de juego), tamaño de la textura, ajuste)
# "abajo": la pieza apoya en la fila de abajo de la textura; "llena": ocupa la textura entera
PIEZAS = {
    "palo1": ([caja(556, 22, 590, 62), caja(543, 63, 610, 134), caja(553, 40, 590, 478),
               [(461, 84), (672, 172), (668, 190), (458, 102)],
               [(470, 100), (556, 128), (590, 142), (662, 176), (648, 192), (646, 240), (656, 264), (600, 240),
                (545, 228), (500, 204), (464, 165), (458, 130)],
               [(452, 182), (668, 278), (662, 294), (448, 198)],
               [(454, 200), (540, 232), (600, 260), (660, 290), (643, 330), (645, 365), (658, 376), (610, 352),
                (562, 345), (500, 326), (455, 304), (436, 270), (440, 225)],
               [(538, 135), (558, 138), (518, 505), (462, 505)], caja(451, 497, 524, 540)],
              4.3, (64, 128), "abajo"),
    "palo2": ([caja(1106, 8, 1137, 62), caja(1090, 74, 1156, 140), caja(1103, 40, 1137, 478),
               [(1130, 24), (1170, 8), (1205, 18), (1250, 12), (1242, 40), (1248, 82), (1210, 70), (1170, 84),
                (1130, 80)],
               [(1012, 92), (1238, 186), (1233, 205), (1008, 108)],
               [(1014, 108), (1095, 134), (1150, 164), (1226, 200), (1216, 236), (1224, 278), (1170, 262),
                (1100, 240), (1045, 210), (1012, 182), (1008, 145)],
               [(988, 180), (1238, 286), (1232, 302), (984, 196)],
               [(985, 198), (1080, 234), (1150, 262), (1220, 296), (1204, 346), (1226, 398), (1180, 388),
                (1142, 362), (1105, 342), (1060, 346), (1005, 322), (978, 284), (974, 244)],
               [(1092, 140), (1112, 142), (1072, 505), (1012, 505)], caja(999, 497, 1071, 540)],
              4.3, (64, 128), "abajo"),
    "camarote": ([[(1437, 188), (1478, 165), (1500, 134), (1520, 114), (1545, 111), (1596, 111), (1626, 122),
                   (1652, 150), (1698, 190), (1699, 264), (1660, 250), (1640, 236), (1608, 204), (1575, 197),
                   (1545, 198), (1520, 214), (1496, 250), (1480, 262), (1437, 264)],
                  [(1478, 250), (1500, 214), (1545, 196), (1600, 198), (1645, 245), (1645, 262), (1478, 262)],
                  caja(1446, 250, 1692, 321), caja(1415, 238, 1448, 286)],
                 3.3, (128, 64), "abajo"),
    "castillo": ([[(1416, 352), (1426, 340), (1442, 372), (1500, 383), (1570, 386), (1632, 376), (1640, 390),
                   (1640, 521), (1430, 521), (1430, 440), (1416, 420)]], 3.3, (128, 64), "abajo"),
    "escalera": ([[(1416, 522), (1440, 522), (1470, 530), (1478, 545), (1455, 600), (1450, 692), (1362, 692),
                   (1360, 640), (1378, 620)]], 4.0, (32, 64), "abajo"),
    "cajas": ([caja(582, 557, 633, 622), caja(634, 592, 686, 620), *barril(637, 535, 682, 590),
               *barril(687, 546, 730, 603)], 4.0, (64, 32), "abajo"),
    "cajas2": ([caja(395, 572, 466, 626), caja(464, 576, 512, 640)], 4.0, (32, 32), "abajo"),
    "apilada": ([caja(1317, 613, 1364, 681)], 4.0, (16, 32), "abajo"),
    "barriles": ([*barril(958, 364, 996, 416), *barril(987, 346, 1029, 404)], 4.0, (32, 32), "abajo"),
    "barril": (barril(281, 282, 324, 336), 3.6, (16, 16), "abajo"),
    "cabrestante": ([*barril(300, 427, 343, 480), ovalo(286, 503, 338, 545)], 4.0, (32, 32), "abajo"),
    "bote": ([ovalo(960, 537, 1127, 620), caja(945, 533, 966, 606), caja(968, 605, 984, 641), caja(1076, 605, 1093, 641),
              [(1035, 575), (1108, 536), (1119, 547), (1045, 590)]], 3.6, (64, 32), "abajo"),
    "canon": ([caja(596, 690, 632, 716), ovalo(597, 735, 631, 756), caja(600, 705, 628, 746),
               caja(588, 708, 601, 745), caja(627, 708, 640, 745)], 3.8, (16, 32), "abajo"),
    "bauprés": ([[(12, 336), (30, 330), (205, 420), (196, 440), (18, 357)],
                 [(42, 376), (75, 392), (112, 436), (108, 476), (62, 438), (44, 402)],
                 [(182, 392), (216, 420), (214, 452), (190, 450)]], 3.6, (64, 64), "abajo"),
    "poste": ([caja(555, 648, 577, 700)], 3.6, (8, 16), "abajo"),
    "baranda": ([caja(576, 658, 662, 672), caja(582, 668, 596, 697), caja(612, 668, 626, 697), caja(642, 668, 656, 697),
                 caja(576, 690, 662, 700)], (86 / 16.0, 3.6), (16, 16), "abajo"),
    "escotilla": ([caja(781, 414, 894, 508)], (113 / 32.0, 94 / 32.0), (32, 32), "llena"),
    "rejilla": ([caja(383, 368, 445, 416)], (62 / 16.0, 48 / 16.0), (16, 16), "llena"),
    "bodega": ([caja(1240, 489, 1330, 578)], (90 / 16.0, 89 / 16.0), (16, 16), "llena"),
    "pie_palo": ([caja(527, 426, 624, 513)], (97 / 32.0, 87 / 32.0), (32, 32), "llena"),
    "tablas": ([caja(742, 515, 870, 643)], 4.0, (32, 32), "llena"),
    "casco": ([caja(808, 702, 906, 800)], (98 / 32.0, 98 / 32.0), (32, 32), "llena"),
    "borda": ([caja(793, 258, 881, 322)], (88 / 32.0, 4.0), (32, 16), "llena"),
}


def pieza(lamina, siluetas, escala, tam, ajuste):
    ex, ey = escala if isinstance(escala, tuple) else (escala, escala)
    mascara = Image.new("L", lamina.size, 0)
    d = ImageDraw.Draw(mascara)
    for s in siluetas:
        d.polygon([(float(x), float(y)) for x, y in s], fill=255)
    bb = mascara.getbbox()
    rgb, m = lamina.crop(bb), np.array(mascara.crop(bb)) > 0
    q = rgb.quantize(15, method=Image.MEDIANCUT, dither=Image.NONE)
    pal = np.array(q.getpalette()[:45], np.uint8).reshape(-1, 3)
    idx = np.where(m, np.array(q) + 1, 0).astype(np.uint8)
    nw, nh = max(1, round(idx.shape[1] / ex)), max(1, round(idx.shape[0] / ey))
    if ajuste == "llena":
        nw, nh = tam
    # primero se iguala la proporción (los dos ejes pueden reducirse distinto) y luego se reduce
    idx = np.array(Image.fromarray(idx).resize((nw * 4, nh * 4), Image.NEAREST))
    mini = munecos._reducir(idx, 0.25, pal.mean(axis=1) < 62, len(pal))
    w, h = tam
    assert mini.shape[0] <= h and mini.shape[1] <= w, ("no cabe", mini.shape, tam)
    out = np.zeros((h, w, 3), np.uint8)
    out[:] = NADA
    ox, oy = (w - mini.shape[1]) // 2, h - mini.shape[0]
    for y, x in zip(*np.nonzero(mini)):
        out[oy + y, ox + x] = pal[mini[y, x] - 1]
    return Image.fromarray(out)


def merry(laminas):
    """El Going Merry en sus cuatro direcciones (3 fotogramas cada una), en una tira de 12 cuadros
    de 64x64 igual que la de la balsa: abajo, arriba, izquierda y derecha."""
    lam = Image.open(os.path.join(laminas, "05-Villa-Syrup", "03-Personajes-combate-y-recursos-GBA",
                                  "Going Merry y Bezan Black- cuatro direcciones.png")).convert("RGB")
    cuadros = []
    for y0, y1 in ((218, 410), (420, 606), (616, 804), (814, 988)):
        for x0, x1 in ((172, 355), (367, 553), (563, 744)):
            cuadros.append(np.array(L.recortar(lam, (x0, y0, x1, y1), [(254, 250, 235)], tolerancia=26,
                                               desde_borde=True, huecos=False)))
    esc = max(max(c.shape[1] / 62.0, c.shape[0] / 58.0) for c in cuadros)
    junto = np.concatenate([c[c[..., 3] > 0][:, :3] for c in cuadros])
    azul = (junto[:, 2].astype(int) > junto[:, 0].astype(int) + 70)          # las salpicaduras
    rojo = (junto[:, 0].astype(int) > junto[:, 1].astype(int) + 90)          # la cinta del sombrero
    pal = Image.fromarray(junto[~azul & ~rojo][None, :, :]).quantize(13, method=Image.MEDIANCUT, dither=Image.NONE)
    colores = np.array(pal.getpalette()[:39], np.uint8).reshape(-1, 3)
    colores = np.vstack([colores] + [np.median(junto[m], axis=0).astype(np.uint8) for m in (azul, rojo)])
    pal = Image.new("P", (1, 1))
    pal.putpalette([int(v) for c in colores for v in c])
    tira = np.zeros((64 * 12, 64), np.uint8)
    for n, c in enumerate(cuadros):
        q = np.array(Image.fromarray(c[..., :3]).quantize(palette=pal, dither=Image.NONE))
        idx = np.where(c[..., 3] > 0, q + 1, 0).astype(np.uint8)
        mini = munecos._reducir(idx, 1.0 / esc, colores.mean(axis=1) < 62, len(colores))
        h, w = mini.shape
        tira[64 * n + 58 - h:64 * n + 58, (64 - w) // 2:(64 - w) // 2 + w] = mini
    im = Image.fromarray(tira, "P")
    im.putpalette([255, 0, 255] + [int(v) for c in colores for v in c])
    im.save(os.path.join(RAIZ, "graphics", "field_effects", "pics", "onepiece", "merry.png"))


_SUNNY = os.path.join(RAIZ, "heartgold", "laminas", "pe_sunny.webp")


def _sin_mar(img):
    """Fuera el azul del mar de la casilla que entra desde el borde (la espuma blanca se queda)."""
    a = np.array(img.convert("RGBA"))
    r, g, b = (a[..., i].astype(int) for i in range(3))
    mar = (b - r >= 70) & (r < 150)
    hueco = mar | ((r > 225) & (g > 225) & (b > 215) & (np.arange(a.shape[0])[:, None] < a.shape[0] // 3))
    etq, tam = L._componentes(hueco)
    for i in set(etq[0]) | set(etq[-1]) | set(etq[:, 0]) | set(etq[:, -1]):
        if i:
            a[etq == i, 3] = 0
    etq, tam = L._componentes(a[..., 3] > 0)
    for i in range(1, len(tam)):
        if tam[i] < 0.06 * max(tam):
            a[etq == i, 3] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


def _nave(lam, caja):
    """Una de las "vistas principales": fuera el papel crema (entra desde el borde)."""
    a = np.array(lam.crop(caja).convert("RGBA"))
    rgb = a[..., :3].astype(int)
    papel = np.abs(rgb - (254, 243, 224)).max(axis=2) <= 22
    etq, tam = L._componentes(papel)
    for i in set(etq[0]) | set(etq[-1]) | set(etq[:, 0]) | set(etq[:, -1]):
        if i:
            a[etq == i, 3] = 0
    etq, tam = L._componentes(a[..., 3] > 0)
    for i in range(1, len(tam)):
        if tam[i] < 0.04 * max(tam):
            a[etq == i, 3] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


def _espuma(lam, caja):
    """La espuma blanca del pie de una casilla "animación en mapa" (sin el barco ni el mar)."""
    a = np.array(lam.crop(caja).convert("RGBA"))
    r, g, b = (a[..., i].astype(int) for i in range(3))
    blanca = (r > 165) & (g > 205) & (b > 215)
    blanca[: int(a.shape[0] * 0.62)] = False
    a[~blanca, 3] = 0
    a[blanca, :3] = np.where((r[blanca] > 222)[:, None], (248, 252, 255), (170, 214, 244))
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


def sunny():
    """El Thousand Sunny de las "vistas principales" de la lámina (lateral, frontal y trasera; la
    derecha es la lateral vuelta) con la espuma de las casillas de navegación, a su tamaño final."""
    lam = Image.open(_SUNNY).convert("RGB")
    lado = _nave(lam, (702, 43, 1010, 221))
    vuelta = lam.copy()                                  # al volver el barco, el número se lee igual
    vuelta.paste(lam.crop((857, 195, 878, 216)).transpose(Image.FLIP_LEFT_RIGHT), (857, 195))
    vistas = [(_nave(lam, (1108, 43, 1262, 221)), 50, ((693, 754), (758, 819), (822, 883))),     # abajo
              (_nave(lam, (1344, 43, 1496, 221)), 50, ((693, 754), (758, 819), (822, 883))),     # arriba
              (lado, 58, ((1315, 1378), (1385, 1448), (1455, 1517))),                            # izquierda
              (_nave(vuelta, (702, 43, 1010, 221)).transpose(Image.FLIP_LEFT_RIGHT), 58, ((1104, 1164), (1171, 1232), (1237, 1299)))]
    cuadros = []
    for nave, tam, casillas in vistas:
        k = min(tam / nave.width, tam / nave.height)
        for n, (x0, x1) in enumerate(casillas):
            cuadros.append((nave, k, _espuma(lam, (x0, 327, x1, 408)), -(n == 1)))
    junto = np.concatenate([np.array(v[0])[np.array(v[0])[..., 3] > 0][:, :3] for v in vistas])
    r, g, b = (junto[:, i].astype(int) for i in range(3))
    fijos = [(248, 252, 255), (170, 214, 244)]                                          # la espuma
    for m in ((r > 150) & (g < 70) & (b < 70), (r > 220) & (g > 170) & (b < 90), (g > r + 25) & (g > b + 25),
              r + g + b < 130):                                               # rojo, sol, verde y línea
        fijos.append(tuple(int(v) for v in np.median(junto[m], axis=0)))
    pal = Image.fromarray(junto[None, :, :]).quantize(9, method=Image.MEDIANCUT, dither=Image.NONE)
    colores = np.vstack([np.array(pal.getpalette()[:27], np.uint8).reshape(-1, 3), np.array(fijos, np.uint8)])
    pal = Image.new("P", (1, 1))
    pal.putpalette([int(v) for c in colores for v in c])
    tira = np.zeros((64 * 12, 64), np.uint8)
    for n, (nave, k, espuma, salto) in enumerate(cuadros):
        c = np.array(nave)
        q = np.array(Image.fromarray(c[..., :3]).quantize(palette=pal, dither=Image.NONE))
        idx = np.where(c[..., 3] > 0, q + 1, 0).astype(np.uint8)
        mini = munecos._reducir(idx, k, colores.mean(axis=1) < 62, len(colores))
        h, w = mini.shape
        cuadro = tira[64 * n:64 * n + 64]
        cuadro[60 - h + salto:60 + salto, (64 - w) // 2:(64 - w) // 2 + w] = mini
        ancho = min(62, int(w * 1.05))
        ola = np.array(espuma.resize((ancho, max(5, min(9, round(espuma.height * ancho / espuma.width)))),
                                     Image.NEAREST))
        y0, x0 = 63 - ola.shape[0], (64 - ancho) // 2
        trozo = cuadro[y0:y0 + ola.shape[0], x0:x0 + ancho]
        for y, x in zip(*np.nonzero(ola[..., 3])):
            trozo[y, x] = 10 if ola[y, x, 0] > 200 else 11
    im = Image.fromarray(tira, "P")
    im.putpalette([255, 0, 255] + [int(v) for c in colores for v in c])
    im.save(os.path.join(RAIZ, "graphics", "field_effects", "pics", "onepiece", "sunny.png"))

    # para la travesía (viaje.py): de perfil hacia la derecha, dos fotogramas de 192x128
    nave = vistas[3][0]
    k = min(176 / nave.width, 116 / nave.height)
    nave = nave.resize((round(nave.width * k), round(nave.height * k)), Image.LANCZOS)
    a = np.array(nave)
    a[..., 3] = np.where(a[..., 3] >= 128, 255, 0)
    nave = Image.fromarray(a, "RGBA")
    tira = Image.new("RGBA", (384, 128))
    for n, (x0, x1) in enumerate(((1104, 1164), (1237, 1299))):
        ola = _espuma(lam, (x0, 327, x1, 408))
        ola = ola.resize((nave.width + 6, 18), Image.NEAREST)
        tira.alpha_composite(nave, (192 * n + (192 - nave.width) // 2, 120 - nave.height - 2 * n))
        tira.alpha_composite(ola, (192 * n + (192 - ola.width) // 2, 108))
    tira.save(os.path.join(RAIZ, "graphics", "field_effects", "pics", "onepiece", "sunny_viaje.png"))

    # para la travesía (viaje.py): de perfil hacia la derecha, dos fotogramas de 192x128
    nave = vistas[3][0]
    k = min(176 / nave.width, 120 / nave.height)
    nave = nave.resize((round(nave.width * k), round(nave.height * k)), Image.LANCZOS)
    a = np.array(nave)
    a[..., 3] = np.where(a[..., 3] >= 128, 255, 0)
    nave = Image.fromarray(a, "RGBA")
    tira = Image.new("RGBA", (384, 128))
    for n, (x0, x1) in enumerate(((1104, 1164), (1237, 1299))):
        ola = _espuma(lam, (x0, 327, x1, 408))
        ola = ola.resize((nave.width + 6, 18), Image.NEAREST)
        tira.alpha_composite(nave, (192 * n + (192 - nave.width) // 2, 122 - nave.height - 2 * n))
        tira.alpha_composite(ola, (192 * n + (192 - ola.width) // 2, 108))
    tira.save(os.path.join(RAIZ, "graphics", "field_effects", "pics", "onepiece", "sunny_viaje.png"))


def merry_viaje(laminas):
    """Para la travesía (viaje.py): el Merry mirando a la derecha, dos fotogramas de 128x128."""
    lam = Image.open(os.path.join(laminas, "05-Villa-Syrup", "03-Personajes-combate-y-recursos-GBA",
                                  "Going Merry y Bezan Black- cuatro direcciones.png")).convert("RGB")
    cuadros = [L.recortar(lam, (x0, 814, x1, 988), [(254, 250, 235)], tolerancia=26, desde_borde=True, huecos=False)
               for x0, x1 in ((172, 355), (563, 744))]
    cuadros = [c.crop(c.getbbox()) for c in cuadros]
    k = min(124 / max(c.width for c in cuadros), 120 / max(c.height for c in cuadros), 1.0)
    tira = Image.new("RGBA", (256, 128))
    for n, c in enumerate(cuadros):
        c = c.resize((round(c.width * k), round(c.height * k)), Image.BOX)
        a = np.array(c)
        a[..., 3] = np.where(a[..., 3] >= 128, 255, 0)
        tira.paste(Image.fromarray(a), (128 * n + (128 - c.width) // 2, 124 - c.height))
    a = np.array(tira)
    opaco = a[..., 3] > 0
    q = Image.fromarray(a[opaco][:, :3].reshape(1, -1, 3)).quantize(14, method=Image.MEDIANCUT, dither=Image.NONE)
    idx = np.zeros(opaco.shape, np.uint8)
    idx[opaco] = np.array(q)[0] + 1
    im = Image.fromarray(idx, "P")
    im.putpalette([255, 0, 255] + q.getpalette()[:42])
    im.save(os.path.join(RAIZ, "graphics", "field_effects", "pics", "onepiece", "merry_viaje.png"))


# el molino de la plaza en la lámina del mapa de Foosha: su silueta (aspas, tejado y torre), en
# coordenadas de la lámina multiplicadas por 6 y con el origen en (730, 310)
MOLINO = (
    [(92, 185), (213, 62), (232, 68), (420, 325), (345, 395), (330, 385)],
    [(455, 345), (645, 85), (662, 90), (775, 212), (768, 232), (515, 445)],
    [(55, 640), (295, 420), (385, 505), (180, 755), (158, 758)],
    [(445, 525), (520, 465), (755, 650), (750, 670), (660, 772), (640, 765)],
    [(360, 380), (470, 380), (480, 500), (350, 500)],
    [(400, 255), (450, 262), (470, 300), (465, 360), (570, 400), (655, 510), (650, 545), (600, 580), (545, 680),
     (280, 680), (250, 600), (215, 460), (260, 400), (330, 390), (395, 300)],
    [(240, 665), (590, 665), (635, 780), (650, 940), (640, 1070), (500, 1085), (350, 1085), (250, 1040),
     (212, 960), (212, 860), (225, 760)],
)


def molino(laminas):
    """El molino de viento, con su silueta recortada de la lámina de Villa Foosha: 64x128."""
    lam = Image.open(os.path.join(laminas, "01-Villa-Foosha", "02-Mapas-e-interiores-DS",
                                  "Foosha-mapa-con-etiquetas.png")).convert("RGB")
    zoom = lam.crop((730, 310, 880, 500)).resize((900, 1140), Image.LANCZOS)
    mascara = Image.new("L", zoom.size)
    for forma in MOLINO:
        ImageDraw.Draw(mascara).polygon(forma, fill=255)
    caja = mascara.getbbox()
    zoom, mascara = zoom.crop(caja), mascara.crop(caja)
    ancho, alto = 64, round(zoom.height * 64 / zoom.width)
    a = np.array(zoom)
    dentro = np.array(mascara) > 0
    q = Image.fromarray(a[dentro][None, :, :]).quantize(15, method=Image.MEDIANCUT, dither=Image.NONE)
    colores = np.array(q.getpalette()[:45], np.uint8).reshape(-1, 3)
    idx = np.zeros(dentro.shape, np.uint8)
    idx[dentro] = np.array(q)[0] + 1
    mini = munecos._reducir(idx, ancho / zoom.width, colores.mean(axis=1) < 62, len(colores))
    out = np.zeros((128, 64, 3), np.uint8)
    out[:] = NADA
    mini = mini[:128, :64]
    y0, x0 = 128 - mini.shape[0], (64 - mini.shape[1]) // 2
    for y, x in zip(*np.nonzero(mini)):
        out[y0 + y, x0 + x] = colores[mini[y, x] - 1]
    Image.fromarray(out).save(os.path.join(DESTINO, "molino.png"))
    return mini.shape


def main():
    lamina = Image.open(os.path.join(sys.argv[1], "02-Alvida", "01-Mapas-DS", "Barco-de-Alvida.png")).convert("RGB")
    os.makedirs(DESTINO, exist_ok=True)
    hechas = {}
    for nombre, datos in PIEZAS.items():
        hechas[nombre] = pieza(lamina, *datos)
        hechas[nombre].save(os.path.join(DESTINO, nombre.replace("é", "e") + ".png"), optimize=True)
    merry(sys.argv[1])
    merry_viaje(sys.argv[1])
    molino(sys.argv[1])
    print("barco: %d piezas y el Going Merry" % len(hechas))
    if "--hoja" in sys.argv:
        hoja = Image.new("RGB", (6 * 130, 4 * 130), (40, 100, 160))
        for k, im in enumerate(hechas.values()):
            a = np.array(im.convert("RGBA"))
            a[(a[..., 0] == 255) & (a[..., 1] == 0) & (a[..., 2] == 255), 3] = 0
            t = Image.fromarray(a)
            hoja.paste(t, ((k % 6) * 130 + 1, (k // 6) * 130 + 1), t)
        hoja.resize((hoja.width * 2, hoja.height * 2), Image.NEAREST).save(sys.argv[sys.argv.index("--hoja") + 1])


if __name__ == "__main__":
    main()
