#!/usr/bin/env python3
"""Saca de las láminas del usuario el efecto de cada técnica (columna «VFX» de la tabla de
movimientos) y lo deja como sprite de combate en heartgold/efectos/<personaje>_NN.png: los
fotogramas uno debajo de otro, fondo transparente y 15 colores.

    python3 efectos_recortar.py CARPETA_DE_LAS_LAMINAS [--hoja salida.png]

CARPETA_DE_LAS_LAMINAS es la de los zip del usuario ya descomprimidos. Los de Zoro, Nami,
Alvida y Morgan ya estaban sacados para Esmeralda (graphics/battle_anims/sprites/onepiece)."""
import json
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sprites"))
from recorte import doble

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, "..", ".."))
DEST = os.path.join(RAIZ, "heartgold", "efectos")
ESMERALDA = os.path.join(RAIZ, "graphics", "battle_anims", "sprites", "onepiece")

C = "03-Personajes-combate-y-recursos-GBA/"
# personaje: (lámina, x0, x1, las 22 líneas de la tabla, ¿la casilla son fotogramas?)
TABLAS = {
    "luffy": ("01-Villa-Foosha/04-Personajes-y-combate-DS/Luffy-combate.png", 793, 958, None, True),
    "buggy": ("04-Orange-Town/" + C + "Buggy- combate y recursos en pixel art.png", 592, 702,
              [414, 443, 471, 495, 523, 549, 574, 602, 628, 653, 677, 702, 727, 752, 777, 802, 827, 853, 878,
               906, 934, 1003], False),
    "usopp": ("05-Villa-Syrup/" + C + "Usopp- combate y recursos en pixel art.png", 825, 1005,
              [123, 152, 183, 213, 242, 271, 300, 333, 362, 393, 425, 457, 487, 514, 541, 570, 598, 625, 653,
               685, 716, 756], False),
    "kuro": ("05-Villa-Syrup/" + C + "Kuro- combate y recursos pixel art.png", 1124, 1254,
             [121, 164, 204, 245, 284, 321, 356, 394, 434, 473, 511, 550, 585, 621, 659, 696, 734, 771, 812,
              859, 913, 968], False),
    "krieg": ("06-Baratie/" + C + "Hoja de movimientos de Don Krieg.png", 464, 645,
              [93, 138, 180, 221, 261, 303, 345, 384, 424, 468, 509, 549, 589, 631, 671, 710, 748, 789, 829,
               869, 918, 980], False),
    "sanji": ("06-Baratie/" + C + "Compendio pixelado de combate de Sanji.png", 1003, 1270,
              [113, 148, 183, 218, 253, 287, 321, 354, 388, 424, 458, 494, 527, 561, 594, 629, 670, 709, 748,
               790, 831, 896], False),
    "arlong": ("07-Isla-Conomi/" + C + "Arlong en pixel art- sprites y movimientos.png", 1374, 1522,
               [63, 91, 118, 145, 171, 198, 224, 250, 277, 305, 331, 357, 384, 410, 436, 462, 488, 514, 540,
                569, 597, 636], False),
    "smoker": ("08-Loguetown/" + C + "Hoja de sprites RPG de Smoker.png", 962, 1124,
               [58, 92, 120, 152, 184, 216, 248, 280, 312, 343, 374, 406, 437, 468, 500, 531, 561, 590, 621,
                651, 683, 722], False),
    "higuma": ("01-Villa-Foosha/04-Personajes-y-combate-DS/Higuma-y-bandidos-combate.png", 394, 488,
               [529, 553, 575, 597, 620, 642, 664, 686, 708, 731, 753, 775, 797, 820, 842, 864, 887, 909, 931,
                954, 976, 1002], False),
    # ---- Grand Line: la casilla trae tres fotogramas (a veces con flechitas entre ellos) ----
    "igaram": ("11-Whiskey-Peak/Combate/01-Igaram.png", 318, 481,
               [527, 579, 624, 668, 713, 756, 801, 845, 890, 934, 977, 1019, 1061, 1105, 1147, 1189, 1232, 1274,
                1317, 1361, 1405, 1460], True),
    "missmonday": ("11-Whiskey-Peak/Combate/02-Miss-Monday.png", 378, 582,
                   [376, 431, 485, 539, 592, 645, 698, 751, 802, 853, 903, 953, 1003, 1052, 1100, 1147, 1193,
                    1242, 1292, 1343, 1398, 1456], True),
    "mr5": ("11-Whiskey-Peak/Combate/03-Mr5.png", 546, 683,
            [106, 176, 241, 306, 371, 436, 501, 565, 629, 694, 757, 823, 886, 950, 1011, 1070, 1127, 1185,
             1242, 1308, 1371, 1437], True),
    "valentine": ("11-Whiskey-Peak/Combate/04-Miss-Valentine.png", 337, 503,
                  [366, 416, 471, 525, 580, 633, 685, 736, 787, 838, 889, 940, 991, 1039, 1086, 1135, 1182,
                   1231, 1279, 1328, 1380, 1437], True),
    "robin": ("11-Whiskey-Peak/Combate/05-Nico-Robin.png", 636, 774,
              [133, 203, 268, 334, 399, 465, 529, 590, 651, 711, 767, 826, 881, 935, 990, 1049, 1105, 1158,
               1213, 1271, 1331, 1402], True),
    # ---- Little Garden ----
    "dorry": ("12-Little-Garden/Combate/01-Dorry.png", 523, 715,
              [147, 203, 263, 322, 382, 441, 501, 562, 622, 681, 737, 793, 851, 909, 964, 1020, 1076, 1133,
               1190, 1248, 1311, 1388], True),
    "brogy": ("12-Little-Garden/Combate/02-Brogy.png", 379, 678,
              [282, 324, 366, 410, 458, 504, 548, 593, 634, 676, 717, 762, 804, 844, 884, 924, 960, 1001, 1042,
               1088, 1138, 1203], True),
    "mr3": ("12-Little-Garden/Combate/03-Mr3.png", 331, 594,
            [398, 435, 470, 505, 540, 574, 606, 640, 670, 700, 732, 764, 796, 827, 858, 890, 922, 956, 988,
             1022, 1054, 1102], True),
    "goldenweek": ("12-Little-Garden/Combate/05-Miss-Goldenweek.png", 325, 503,
                   [328, 372, 414, 455, 495, 537, 579, 621, 662, 702, 742, 782, 823, 862, 902, 943, 984, 1025,
                    1063, 1114, 1171, 1252], True),
    # ---- Isla de Drum: los tres fotogramas en columnas fijas (ver COLUMNAS) ----
    "chopper": ("13-Isla-de-Drum/Combate/07-chopper-combate.png", None, None,
                [325, 366, 406, 447, 487, 528, 568, 608, 648, 687, 723, 761, 798, 837, 874, 912, 950, 987, 1024, 1062,
                 1104, 1165], True),
    "wapol": ("13-Isla-de-Drum/Combate/09-wapol-combate.png", None, None,
              [362, 412, 462, 511, 562, 608, 655, 701, 749, 798, 846, 892, 940, 986, 1035, 1087, 1135, 1185, 1239,
               1297, 1363, 1463], True),
    "dalton": ("13-Isla-de-Drum/Combate/11-dalton-combate.png", None, None,
               [510, 552, 597, 642, 685, 730, 773, 817, 859, 901, 943, 987, 1030, 1072, 1116, 1158, 1204, 1250, 1297,
                1343, 1394, 1457], True),
    # ---- Alabasta: también en columnas fijas ----
    "crocodile": ("14-Alabasta/Combate/09-crocodile-combate.png", None, None,
                  [92, 143, 194, 246, 296, 348, 399, 450, 501, 551, 604, 654, 704, 757, 815, 868, 920, 972, 1023,
                   1078, 1130, 1191], True),
    "mr1": ("14-Alabasta/Combate/11-mr1-combate.png", None, None,
            [88, 130, 172, 215, 257, 300, 343, 383, 419, 457, 494, 535, 575, 612, 651, 690, 730, 770, 811, 855,
             897, 951], True),
    "doublefinger": ("14-Alabasta/Combate/12-doublefinger-combate.png", None, None,
                     [76, 121, 163, 205, 248, 290, 331, 374, 415, 457, 498, 538, 580, 621, 662, 700, 737, 773, 809,
                      850, 895, 983], True),
    "bonclay": ("14-Alabasta/Combate/14-bon-clay-combate.png", None, None,
                [80, 122, 164, 206, 248, 289, 328, 368, 409, 448, 486, 527, 568, 607, 645, 686, 730, 769, 809, 853,
                 918, 993], True),
    "ace_al": ("14-Alabasta/Combate/21-ace-combate.png", None, None,
               [226, 272, 317, 362, 405, 451, 496, 540, 584, 628, 672, 716, 761, 805, 849, 890, 932, 973, 1018,
                1067, 1117, 1169], True),
    "vivi": ("14-Alabasta/Recurrentes/Vivi en combate- lámina RPG 16-bit.png", None, None,
             [(124, 146), (151, 173), (178, 201), (206, 230), (233, 257), (261, 282), (287, 309), (313, 337),
              (339, 363), (367, 390), (393, 416), (419, 442), (447, 469), (473, 495), (498, 519), (523, 546),
              (550, 572), (576, 599), (603, 625), (630, 655), (660, 700)], True),
}
# ---- Jaya (las rayas de sus tablas, medidas en la lámina) ----
_JY = "15-Jaya/Combate/"
for _q, _f, _y in (
        ("bellamy", "07-bellamy", (70, 115, 159, 206, 250, 293, 335, 377, 418, 461, 502, 543, 583, 623, 663, 701,
                                   740, 781, 825, 866, 915, 1010)),
        ("sarquiss", "13-sarquiss", (263, 319, 377, 436, 494, 552, 608, 665, 721, 775, 829, 881, 933, 985, 1038,
                                     1090, 1145, 1199, 1253, 1311, 1375, 1473)),
        ("cricket", "14-cricket", (258, 317, 376, 436, 494, 554, 611, 670, 729, 790, 851, 909, 966, 1021, 1074,
                                   1128, 1185, 1240, 1298, 1355, 1420, 1521)),
        ("augur", "19-van-augur", (283, 338, 393, 448, 505, 561, 619, 674, 730, 787, 843, 899, 955, 1010, 1065,
                                   1117, 1170, 1221, 1275, 1332, 1391, 1471)),
        ("docq", "20-doc-q", (322, 381, 438, 497, 554, 611, 668, 725, 780, 834, 888, 942, 995, 1047, 1100, 1151,
                              1203, 1256, 1310, 1366, 1433, 1525))):
    TABLAS[_q] = (_JY + _f + "-combate.png", None, None, list(_y), True)

# ---- Skypiea (los demás usan animaciones del juego) ----
_SK = "16-Skypiea/03-Combate/"
for _q, _f, _y in (
        ("satori", "20-satori", (225, 283, 346, 409, 473, 537, 596, 657, 717, 776, 835, 893, 949, 1005, 1063, 1119, 1170, 1224, 1280, 1338, 1400, 1484)),
        ("gedatsu", "22-gedatsu", (223, 281, 342, 404, 467, 528, 589, 650, 706, 763, 822, 882, 939, 995, 1050, 1108, 1160, 1213, 1272, 1338, 1402, 1502)),
        ("ohm", "23-ohm", (279, 337, 394, 448, 505, 561, 618, 672, 729, 787, 840, 895, 950, 1005, 1060, 1114, 1167, 1222, 1276, 1338, 1402, 1518)),
        ("genbo", "28-genbo", (216, 274, 331, 389, 449, 508, 568, 628, 688, 744, 801, 861, 915, 972, 1031, 1086, 1141, 1195, 1252, 1311, 1366, 1474)),
        ("raki", "29-raki", (244, 302, 359, 417, 475, 534, 593, 652, 707, 765, 823, 881, 939, 995, 1051, 1109, 1165, 1219, 1277, 1335, 1402, 1513))):
    TABLAS[_q] = (_SK + _f + "-combate.png", None, None, list(_y), True)

# fotogramas en columnas fijas (dibujos hechos de varios trozos: flechas, lazos...)
COLUMNAS = {
    "bellamy": ((848, 904), (930, 992), (1016, 1082)), "sarquiss": ((372, 479), (487, 594), (602, 708)),
    "cricket": ((345, 447), (453, 558), (565, 668)), "augur": ((320, 406), (412, 514), (520, 605)),
    "docq": ((470, 584), (589, 686)),           # la primera casilla es él tirando el frasco
    "chopper": ((546, 592), (592, 638), (638, 694)), "wapol": ((236, 300), (300, 366), (366, 440)),
    "dalton": ((266, 322), (322, 378), (378, 443)), "chess": ((90, 140), (140, 188), (188, 247)),
    "kuromarimo": ((600, 648), (648, 697), (697, 754)), "chessmarimo": ((1110, 1158), (1158, 1204), (1204, 1262)),
    "crocodile": ((536, 600), (600, 664), (664, 731)), "mr1": ((797, 862), (866, 930), (932, 1004)),
    "doublefinger": ((766, 818), (818, 866), (866, 942)), "bonclay": ((766, 834), (834, 904), (904, 975)),
    "ace_al": ((244, 296), (296, 344), (344, 398)),
    "vivi": ((991, 1038), (1039, 1088), (1089, 1133)),
    # Skypiea
    "satori": ((380, 476), (482, 588), (594, 678)),
    "gedatsu": ((380, 474), (481, 590), (598, 698)),
    "ohm": ((332, 440), (448, 564), (570, 676)),
    "genbo": ((374, 466), (474, 572), (579, 676)),
    "raki": ((378, 462), (465, 560), (564, 636)),
}
# casillas sueltas sobre azul marino: por cada técnica, las cajas de sus fotogramas
_MR4 = "14-Alabasta/Combate/16-mr4-merry-lassoo-combate.png"
_PELL = "14-Alabasta/Combate/18-pell-chaka-combate.png"
_TRIOS = ((373, 424, 474), (537, 588, 639), (704, 755, 807), (869, 920, 971), (1034, 1086, 1137),
          (1202, 1254, 1306), (1370, 1422, 1474))
CASILLAS = {q: (_MR4, [[(x, y0, x + 48, y1) for x in trio] for trio in _TRIOS])
            for q, y0, y1 in (("mr4", 158, 206), ("merry", 457, 503), ("lassoo", 748, 791))}
# Pell y Chaka traen tres efectos cada uno, que se reparten entre sus siete técnicas
_GARRA, _PLUMAS, _ALAS = (131, 597, 297, 673), (325, 599, 490, 672), (521, 597, 686, 673)
_TAJO, _ESTELA, _AURA = (897, 596, 1066, 674), (1094, 598, 1264, 672), (1290, 596, 1464, 673)
CASILLAS["pell"] = (_PELL, [[c] for c in (_GARRA, _GARRA, _ALAS, _PLUMAS, _PLUMAS, _GARRA, _ALAS)])
CASILLAS["chaka"] = (_PELL, [[c] for c in (_TAJO, _TAJO, _ESTELA, _AURA, _ESTELA, _AURA, _AURA)])
# las tres tablas de la lámina 13: siete técnicas, con los fotogramas debajo del nombre
_BANDAS = [(392, 440), (478, 528), (566, 616), (654, 704), (741, 791), (826, 874), (914, 972)]
for _q in ("chess", "kuromarimo", "chessmarimo"):
    TABLAS[_q] = ("13-Isla-de-Drum/Combate/13-chess-kuromarimo-combate.png", None, None, _BANDAS, True)


def sobre_marino(rgb):
    """En la lámina de Dorry los efectos van sobre casillas azul marino: se queda lo claro."""
    a = rgb.astype(int)
    m = (a[..., 0] + a[..., 1] + a[..., 2] > 270) | (a[..., 2] > 170)
    m[:, :2] = m[:, -2:] = False
    return sin_rayas(m)


def sin_flechas(rgb, m):
    """Borra las flechitas ▶ aunque queden pegadas a un fotograma: manchas sueltas, pequeñas,
    oscuras y macizas."""
    m = m.copy()
    visto = np.zeros(m.shape, bool)
    for y0, x0 in zip(*np.nonzero(m)):
        if visto[y0, x0]:
            continue
        pila, trozo = [(y0, x0)], []
        visto[y0, x0] = True
        while pila:
            y, x = pila.pop()
            trozo.append((y, x))
            for yy in (y - 1, y, y + 1):
                for xx in (x - 1, x, x + 1):
                    if 0 <= yy < m.shape[0] and 0 <= xx < m.shape[1] and m[yy, xx] and not visto[yy, xx]:
                        visto[yy, xx] = True
                        pila.append((yy, xx))
        ys, xs = np.array(trozo).T
        ancho, alto = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
        if 5 <= ancho <= 14 and 7 <= alto <= 18 and len(trozo) > 0.4 * ancho * alto and \
                (rgb[ys, xs].max(axis=1) < 170).mean() > 0.45:
            m[ys, xs] = False
    return m


def flecha_negra(t):
    a = np.asarray(t)
    return (a[a[..., 3] > 0][:, :3].max(axis=1) < 120).mean() > 0.3


def es_flecha(t):
    """Lo que no es del efecto: las flechitas ▶ entre fotogramas (pequeñas y oscuras) y las
    rayas verticales de la tabla."""
    a = np.asarray(t)
    op = a[..., 3] > 0
    if t.width <= 4:
        return True
    return t.width <= 14 and t.height <= 18 and (a[op][:, :3].max(axis=1) < 170).mean() > 0.4


# la de Luffy: centro de cada fila y los tres fotogramas (entre ellos van flechas que no son del efecto)
LUFFY_Y = [141, 164, 187, 207, 228, 254, 279, 303, 327, 352, 376, 400, 425, 447, 470, 492, 515, 539, 563, 588, 614]
LUFFY_X = [(793, 843), (857, 901), (915, 958)]
# nuestras claves de la tripulación de Esmeralda
YA_SACADOS = {"zoro": "zo", "nami": "na", "alvida": "av", "morgan": "mg"}


def quitar_fondo(rgb):
    """Máscara de lo que no es papel: se inunda desde los bordes por los colores del fondo."""
    a = rgb.astype(int)
    h, w, _ = a.shape
    claros = a.reshape(-1, 3)
    claros = claros[claros.sum(axis=1) > 690]           # el papel es lo que más hay de claro
    papel = np.median(claros, axis=0) if len(claros) else np.array([250, 246, 232])
    parecido = np.abs(a - papel).max(axis=2) <= 15
    fondo = np.zeros((h, w), bool)
    orla = np.ones((h, w), bool)
    orla[4:-4, 3:-3] = False
    pila = [(int(y), int(x)) for y, x in zip(*np.nonzero(orla & parecido))]
    for y, x in pila:
        fondo[y, x] = True
    while pila:
        y, x = pila.pop()
        for yy, xx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= yy < h and 0 <= xx < w and not fondo[yy, xx] and parecido[yy, xx]:
                fondo[yy, xx] = True
                pila.append((yy, xx))
    return sin_rayas(~fondo)


def sin_rayas(m):
    """Quita las rayas de la tabla que hayan entrado en la casilla: finas y de lado a lado."""
    m = m.copy()
    h, w = m.shape
    for y in list(range(min(4, h))) + list(range(max(0, h - 4), h)):
        if m[y].mean() > 0.55:
            m[y] = False
    for x in range(w):
        if m[:, x].mean() > 0.85 and all(m[:, v].mean() < 0.3 for v in (x - 3, x + 3) if 0 <= v < w):
            m[:, x] = False
    for x in range(w):                  # restos sueltos de raya pegados al borde
        if h > 8 and not m[3, x]:
            m[:3, x] = False
        if h > 8 and not m[h - 4, x]:
            m[h - 3:, x] = False
    return m


def _borde(m):
    """Píxeles de la máscara que tocan el fondo (o el filo de la imagen)."""
    p = np.pad(m, 1)
    return m & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])


def sin_halo(rgb, m, pasadas=3):
    """El ribete blanco: los píxeles del borde que todavía son casi papel (el suavizado de la lámina).
    Se pelan desde fuera y se para en cuanto aparece color, o si el dibujo entero fuese claro."""
    a = rgb.astype(int)
    claros = a[~m]
    claros = claros[claros.sum(axis=1) > 660] if len(claros) else claros
    if len(claros) == 0:                        # casillas azul marino: no hay papel que pelar
        return m
    papel = np.median(claros, axis=0)
    casi = (np.abs(a - papel).max(axis=2) < 78) & (a.min(axis=2) > 165)
    total = m.sum()
    m = m.copy()
    for _ in range(pasadas):
        fuera = _borde(m) & casi
        if (m & ~fuera).sum() < 0.45 * total:
            break
        m &= ~fuera
    return m


def ribete(rgba):
    """Los bordes que se han quedado claros se pintan del tono del propio efecto, más oscuro, como el
    contorno de los sprites: así no parece una pegatina con el borde blanco."""
    a = np.asarray(rgba).copy()
    op = a[..., 3] >= 128
    if not op.any():
        return rgba
    rgb = a[..., :3].astype(float)
    lum = rgb @ np.array([0.299, 0.587, 0.114])
    sat = rgb.max(axis=2) - rgb.min(axis=2)
    vivos = op & (sat > 70) & (lum < 215)
    tono = np.median(rgb[vivos], axis=0) if vivos.sum() >= 6 else np.array([128.0, 134.0, 168.0])
    luz = float(tono @ np.array([0.299, 0.587, 0.114]))
    linea = tono * min(0.78, 118.0 / max(luz, 1.0))
    claros = _borde(op) & (lum > 158)
    a[claros, :3] = linea.astype(np.uint8)
    return Image.fromarray(a, "RGBA")


def solo_efecto_de_sanji(rgb, m):
    """En su tabla el efecto va pegado al muñeco: se quedan solo los colores de las estelas
    (azul claro, fuego naranja-rojo y llama morada), no el traje, la piel ni el pelo."""
    hsv = np.asarray(Image.fromarray(rgb).convert("HSV")).astype(int)
    h, s, v = hsv[..., 0] * 360 // 255, hsv[..., 1], hsv[..., 2]
    azul = (h >= 185) & (h <= 232) & (v > 170) & (s > 40)
    fuego = ((h <= 33) | (h >= 340)) & (s > 190) & (v > 190)
    morado = (h >= 255) & (h <= 335) & (s > 110) & (v > 140)
    cerca = fuego.copy()                    # el corazón amarillo de las llamas, sin llegar al pelo
    for _ in range(3):
        c = cerca.copy()
        c[1:] |= cerca[:-1]
        c[:-1] |= cerca[1:]
        c[:, 1:] |= cerca[:, :-1]
        c[:, :-1] |= cerca[:, 1:]
        cerca = c
    corazon = cerca & (h >= 30) & (h <= 58) & (s > 90) & (v > 200)
    return m & (azul | fuego | morado | corazon)


def sin_hilos(m):
    """Fuera las rayitas verticales sueltas (restos del borde de la tabla)."""
    m = m.copy()
    visto = np.zeros(m.shape, bool)
    for y0, x0 in zip(*np.nonzero(m)):
        if visto[y0, x0]:
            continue
        pila, trozo = [(y0, x0)], []
        visto[y0, x0] = True
        while pila:
            y, x = pila.pop()
            trozo.append((y, x))
            for yy in (y - 1, y, y + 1):
                for xx in (x - 1, x, x + 1):
                    if 0 <= yy < m.shape[0] and 0 <= xx < m.shape[1] and m[yy, xx] and not visto[yy, xx]:
                        visto[yy, xx] = True
                        pila.append((yy, xx))
        ys, xs = np.array(trozo).T
        if xs.max() - xs.min() < 3 and ys.max() - ys.min() > 5:
            m[ys, xs] = False
    return m


def recortar(rgb, m):
    ys, xs = np.nonzero(m)
    if len(ys) == 0:
        return None
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    out = np.zeros((y1 - y0, x1 - x0, 4), np.uint8)
    out[..., :3] = rgb[y0:y1, x0:x1]
    out[..., 3] = m[y0:y1, x0:x1] * 255
    return Image.fromarray(out, "RGBA")


def fotogramas(ims_unida, rgb, m):
    """Las casillas sin fotogramas sueltos traen a veces dos o tres dibujos en fila: cada uno es un
    fotograma, y así se ven a su tamaño en vez de apretados en una sola casilla."""
    partes = [t for t in trozos(rgb, m, 5) if not es_flecha(t)]
    if len(partes) < 2:
        return [ims_unida]
    area = [np.asarray(t)[..., 3].astype(bool).sum() for t in partes]
    grandes = [t for t, ar in zip(partes, area) if ar >= 0.3 * max(area)]
    return grandes[:3] if len(grandes) >= 2 and ims_unida.width >= 1.5 * ims_unida.height else [ims_unida]


def trozos(rgb, m, hueco=3):
    """Separa los dibujos de una casilla por las columnas vacías."""
    lleno = m.any(axis=0)
    cortes, ini, vacias = [], None, 0
    for x, ok in enumerate(lleno):
        if ok:
            if ini is None:
                ini = x
            fin, vacias = x, 0
        elif ini is not None:
            vacias += 1
            if vacias >= hueco:
                cortes.append((ini, fin + 1))
                ini = None
    if ini is not None:
        cortes.append((ini, fin + 1))
    cortes = [(a, b) for a, b in cortes if m[:, a:b].sum() > 20]
    return [recortar(rgb[:, a:b], m[:, a:b]) for a, b in cortes]


def medida(ims):
    w = max(i.width for i in ims)
    h = max(i.height for i in ims)
    if w >= 1.55 * h:
        return (32, 16) if w <= 36 and h <= 18 else (64, 32)
    if max(w, h) <= 36:
        return 32, 32
    return 64, 64


def encajar(ims):
    """Todos los fotogramas a la misma escala, centrados en una casilla de sprite y con 15 colores."""
    if max(i.width for i in ims) <= 32 and max(i.height for i in ims) <= 32:    # los menudos casi no se veían
        ims = [doble(i) for i in ims]
    W, H = medida(ims)
    escala = min(1.0, W / max(i.width for i in ims), H / max(i.height for i in ims))
    lienzo = Image.new("RGBA", (W, H * len(ims)), (0, 0, 0, 0))
    for k, im in enumerate(ims):
        if escala < 1:
            a = np.asarray(im).astype(float)
            a[..., :3] *= a[..., 3:] / 255
            a = np.asarray(Image.fromarray(a.astype(np.uint8), "RGBA").resize(
                (max(1, round(im.width * escala)), max(1, round(im.height * escala))), Image.BOX)).astype(float)
            alfa = a[..., 3]
            a[..., :3] *= np.where(alfa > 0, 255 / np.maximum(alfa, 1), 0)[..., None]
            a[..., 3] = (alfa >= 110) * 255
            im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
        im = ribete(im)
        lienzo.paste(im, ((W - im.width) // 2, k * H + (H - im.height) // 2))
    return quince(lienzo), (W, H, len(ims))


def quince(im):
    a = np.asarray(im).copy()
    op = a[..., 3] >= 128
    if op.any():
        pix = Image.fromarray(a[op][None, :, :3], "RGB")
        q = pix.quantize(15, method=Image.MEDIANCUT, dither=Image.NONE)
        a[op, :3] = np.asarray(q.convert("RGB"))[0]
    a[~op] = 0
    a[op, 3] = 255
    return Image.fromarray(a, "RGBA")


def casilla(A, caja):
    x0, y0, x1, y1 = caja
    rgb = A[y0:y1, x0:x1]
    return rgb, sin_halo(rgb, quitar_fondo(rgb))


def de_la_lamina(carpeta, quien):
    lamina, x0, x1, lineas, animado = TABLAS[quien]
    A = np.asarray(Image.open(os.path.join(carpeta, lamina)).convert("RGB"))
    out = []
    bandas = lineas if lineas and isinstance(lineas[0], tuple) else None
    for n in range(len(bandas) if bandas else 21):
        if quien in COLUMNAS:
            y0, y1 = bandas[n] if bandas else (lineas[n] + 4, lineas[n + 1] - 3)
            ims = []
            for a, b in COLUMNAS[quien]:
                rgb, m = casilla(A, (a, y0, b, y1))
                if quien == "vivi":                 # sus efectos van sobre casillas azul marino
                    fondo = np.array([18, 30, 80])
                    m = np.abs(rgb.astype(int) - fondo).max(axis=2) > 48
                    m[:2] = m[-2:] = False
                    if n == 20:                     # el estallido dorado, en óvalo y no en rectángulo
                        yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]
                        m &= ((xx - (m.shape[1] - 1) / 2) / (m.shape[1] / 2)) ** 2 + \
                             ((yy - (m.shape[0] - 1) / 2) / (m.shape[0] / 2)) ** 2 <= 1
                m = sin_hilos(m)
                im = recortar(rgb, m)
                if im is not None and m.sum() > 6:
                    ims.append(im)
        elif quien == "luffy":
            ims = []
            for a, b in LUFFY_X:
                rgb, m = casilla(A, (a, LUFFY_Y[n] - 10, b, LUFFY_Y[n] + 10))
                im = recortar(rgb, m)
                if im is not None:
                    ims.append(im)
        else:
            margen = 5 if animado else 3
            rgb, m = casilla(A, (x0, lineas[n] + margen, x1, lineas[n + 1] - margen + 1))
            if quien == "sanji":
                m = solo_efecto_de_sanji(rgb, m)
            if quien == "dorry":
                m = sobre_marino(rgb)
            if quien == "sanji":                # las tres estelas grandes, de izquierda a derecha
                partes = [(i, np.asarray(t)[..., 3].astype(bool).sum()) for i, t in enumerate(trozos(rgb, m, 6))]
                grandes = sorted(sorted(partes, key=lambda x: -x[1])[:3])
                todos = trozos(rgb, m, 6)
                ims = [todos[i] for i, area in grandes if area > 45] or [todos[grandes[0][0]]]
            elif animado:
                if quien != "mr5":                      # las bombas de Mr. 5 son oscuras: se quedan
                    m = sin_flechas(rgb, m)
                if quien == "dorry":                # sobre marino no hay flechas que quitar
                    m = sobre_marino(rgb)
                ims = [t for t in trozos(rgb, m, 6 if quien == "goldenweek" else 3) if not es_flecha(t)]
                if quien == "brogy":                # sus flechas son más grandes
                    ims = [t for t in ims if not (t.width <= 15 and t.height <= 21 and flecha_negra(t))]
                ims = ims[:3]
            else:
                im = recortar(rgb, m)
                ims = fotogramas(im, rgb, m) if im is not None else []
        assert ims, (quien, n + 1)
        out.append(encajar(ims))
    return out


def de_casillas(carpeta, quien):
    """Efectos dibujados en cuadritos azul marino: se quita el azul y queda el dibujo."""
    lamina, tecnicas = CASILLAS[quien]
    A = np.asarray(Image.open(os.path.join(carpeta, lamina)).convert("RGB"))
    out = []
    for cajas in tecnicas:
        ims = []
        for x0, y0, x1, y1 in cajas:
            rgb = A[y0 + 3:y1 - 3, x0 + 3:x1 - 3]
            fondo = np.median(np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]]), axis=0)
            m = np.abs(rgb.astype(int) - fondo).max(axis=2) > 34
            m[:, m.mean(axis=0) > 0.85] = False        # restos del marco de la casilla
            if m.sum() > 6:
                ims.append(recortar(rgb, m))
        assert ims, (quien, len(out) + 1)
        out.append(encajar(ims))
    return out


def de_esmeralda(pref):
    out = []
    for n in range(21):
        im = Image.open(os.path.join(ESMERALDA, "%s_%02d.png" % (pref, n + 1)))
        a = np.asarray(im.convert("RGB")).copy()
        indices = np.asarray(im) if im.mode == "P" else None
        fondo = indices == 0 if indices is not None else (a == a[0, 0]).all(axis=2)
        rgba = np.zeros(a.shape[:2] + (4,), np.uint8)
        rgba[..., :3], rgba[..., 3] = a, (~fondo) * 255
        rgba[fondo] = 0
        op = rgba[..., 3] > 0                       # el mismo ribete crema que traen de su lámina
        claro = (rgba[..., :3].min(axis=2) > 195) & (rgba[..., :3].astype(int).sum(axis=2) > 660)
        fuera = _borde(op) & claro
        if (op & ~fuera).sum() > 0.5 * op.sum():
            rgba[fuera] = 0
        im = quince(ribete(Image.fromarray(rgba, "RGBA")))
        out.append((im, (im.width, im.height, 1)))
    return out


# Bastión Cormorán: el efecto de cada técnica es el icono de su fila en la lámina de combate
_NV = "17-G8-Navarone/03-Combate/"
ICONOS = {   # personaje: (lámina, x del centro de la columna de iconos, y del centro de cada fila)
    "jonathan": ("11-jonathan-combate.png", 65, (327, 367, 406, 447, 488, 525, 563, 600, 635, 670, 704, 739, 775,
                                                  811, 847, 882, 918, 953, 988, 1027, 1072)),
    "drake": ("12-drake-combate.png", 285, (290, 335, 378, 421, 465, 509, 553, 594, 635, 676, 717, 759, 801, 843,
                                             884, 925, 967, 1010, 1053, 1099, 1146)),
    "shepherd": ("13-shepherd-combate.png", 79, (272, 314, 355, 398, 440, 481, 524, 570, 609, 651, 694, 737, 779,
                                                  821, 863, 905, 943, 983, 1029, 1085, 1143)),
}


def de_iconos(carpeta, quien):
    """Busca el cuadro azul marino de cada icono y se queda con su dibujo."""
    lamina, x, centros = ICONOS[quien]
    A = np.asarray(Image.open(os.path.join(carpeta, _NV + lamina)).convert("RGB")).astype(int)
    out = []
    for y in centros:
        v = A[y - 18:y + 19, x - 24:x + 25]
        marino = (v[..., 2] > 45) & (v[..., 0] < 70) & (v[..., 2] - v[..., 0] > 30)
        filas = np.nonzero(marino.sum(axis=1) > 5)[0]
        cols = np.nonzero(marino.sum(axis=0) > 5)[0]
        assert len(filas) and len(cols), (quien, len(out) + 1)
        rgb = v[filas[0] + 2:filas[-1] - 1, cols[0] + 2:cols[-1] - 1]
        claro = (rgb[..., 0] > 90) | (rgb.sum(axis=2) > 330)          # el dibujo del icono
        for _ in range(3):                              # fuera el marco que asome por las esquinas
            for yy in (0, -1):
                for xx in (0, -1):
                    claro[yy if yy == 0 else claro.shape[0] - 3:(3 if yy == 0 else None),
                          xx if xx == 0 else claro.shape[1] - 3:(3 if xx == 0 else None)] = False
        assert claro.sum() > 20, (quien, len(out) + 1)
        im = recortar(rgb.astype(np.uint8), claro)
        f = 56 / max(im.size)                            # todos a la misma talla
        out.append(encajar([im.resize((max(1, round(im.width * f)), max(1, round(im.height * f))), Image.NEAREST)]))
    return out

def main():
    carpeta = sys.argv[1]
    os.makedirs(DEST, exist_ok=True)
    indice, todas = {}, []
    quienes = list(TABLAS) + list(CASILLAS) + list(ICONOS) + list(YA_SACADOS)
    if "--solo" in sys.argv:            # solo personajes nuevos: los demás se quedan como están
        quienes = sys.argv[sys.argv.index("--solo") + 1].split(",")
        with open(os.path.join(DEST, "indice.json")) as f:
            indice = json.load(f)
    for quien in quienes:
        efectos = (de_esmeralda(YA_SACADOS[quien]) if quien in YA_SACADOS else
                   de_iconos(carpeta, quien) if quien in ICONOS else
                   de_casillas(carpeta, quien) if quien in CASILLAS else de_la_lamina(carpeta, quien))
        for n, (im, (w, h, f)) in enumerate(efectos):
            nombre = "%s_%02d" % (quien, n + 1)
            im.save(os.path.join(DEST, nombre + ".png"))
            indice[nombre] = [w, h, f]
        todas.append((quien, efectos))
    with open(os.path.join(DEST, "indice.json"), "w") as f:
        json.dump(indice, f, indent=1, sort_keys=True)
    if "--hoja" in sys.argv:
        hoja = Image.new("RGB", (21 * 68, len(todas) * 68 * 2), (96, 150, 110))
        for j, (quien, efectos) in enumerate(todas):
            for n, (im, (w, h, f)) in enumerate(efectos):
                hoja.paste(im.crop((0, 0, w, h)), (n * 68, j * 136), im.crop((0, 0, w, h)))
                ult = im.crop((0, (f - 1) * h, w, f * h))
                hoja.paste(ult, (n * 68, j * 136 + 68), ult)
        hoja.save(sys.argv[sys.argv.index("--hoja") + 1])
    print("%d efectos de %d personajes" % (len(indice), len(todas)))


if __name__ == "__main__":
    main()
