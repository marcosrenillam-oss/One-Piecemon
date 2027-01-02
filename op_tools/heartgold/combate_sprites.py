#!/usr/bin/env python3
"""Sprites de combate para HeartGold (frente y espalda de 80x80), sacados de las láminas del
usuario con los mismos recortes que ya se afinaron para Esmeralda, pero a más resolución.

dibujar(clave) -> (frente, espalda, paleta) como RGBA de 80x80 y 15 colores.
guardar(dir_phg, numero, clave) escribe los PNG de files/poketool/pokegra/pokegra/NNNN.
"""
import json, os, shutil, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "sprites"))
import desde_lamina as L
import retoque_combate as R
import tripulacion_combate as TC
import luffy_combate_usuario as LU
import arcos
import fieras
import recorte

TRANSP = (115, 197, 164)
LADO = 80
SUELO_FRENTE, SUELO_ESPALDA = 4, 0      # filas vacías bajo los pies (se anotan en height.narc)
ALZA_LUFFY = 8                          # su espalda es de medio cuerpo: subida para que el texto no lo tape

_luffy = None


def _lamina_luffy():
    global _luffy
    if _luffy is None:
        _luffy = np.array(Image.open(os.path.join(LU.REF, "luffy_formas_combate.webp")).convert("RGB")).astype(int)
    return _luffy


# jefes y tripulación nuevos: frente y espalda recortados de sus láminas de combate
# (op_tools/sprites/referencias/combate_<clave>.webp): clave -> (caja del frente, caja de la espalda)
HOJAS = {"buggy": ((8, 8, 174, 192), (182, 8, 347, 192)), "kuro": ((8, 8, 144, 260), (152, 8, 284, 260)),
         "arlong": ((8, 8, 238, 235), (246, 8, 441, 235)), "smoker": ((8, 8, 200, 155), (208, 8, 400, 156)),
         "usopp": ((22, 8, 163, 185), (171, 8, 319, 185)), "krieg": ((8, 8, 120, 111), (128, 8, 242, 115))}


# Grand Line: varios personajes por lámina: clave -> (lámina, caja del frente, caja de la espalda)
VARIOS = {
    "igaram": ("wp_01", (1262, 165, 1380, 310), (1386, 165, 1506, 310)),
    "missmonday": ("wp_01", (1262, 606, 1380, 768), (1386, 606, 1506, 768)),
    "mr5": ("wp_02", (912, 188, 1022, 428), (1046, 188, 1156, 428)),
    "valentine": ("wp_02", (902, 622, 1018, 878), (1042, 622, 1158, 878)),
    "robin": ("wp_03", (40, 728, 165, 1020), (200, 728, 338, 1020)),
    "mr9": ("wp_04", (236, 748, 346, 946), (346, 748, 446, 946)),
    "russell": ("wp_05", (18, 663, 138, 786), (140, 663, 262, 786)),
    "mira": ("wp_05", (276, 663, 398, 786), (400, 663, 522, 786)),
    "kato": ("wp_05", (530, 663, 652, 786), (654, 663, 774, 786)),
    "vela": ("wp_05", (784, 663, 906, 786), (908, 663, 1024, 786)),
    "mr13": ("wp_05", (1038, 663, 1158, 786), (1160, 663, 1274, 786)),
    "friday": ("wp_05", (1286, 663, 1410, 786), (1412, 663, 1526, 786)),
}


# Little Garden: las láminas están en heartgold/laminas (las mismas de los muñecos del mapa)
_LG = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "lg_")
VARIOS.update({
    "dorry": (_LG + "gigantes", (55, 781, 340, 962), (405, 781, 700, 962)),
    "brogy": (_LG + "gigantes", (812, 781, 1122, 964), (1178, 781, 1426, 964)),
    "mr3": (_LG + "agentes", (1025, 150, 1272, 350), (1285, 188, 1478, 350)),
    "goldenweek": (_LG + "agentes", (1022, 394, 1242, 570), (1282, 394, 1464, 570)),
    "mr3cera": (_LG + "agentes", (1022, 592, 1252, 836), (1282, 592, 1478, 836)),
})
FAUNA = {"trex": (94, 245), "tricera": (251, 404), "sauro": (411, 562), "ptero": (573, 679), "smilodon": (712, 846),
         "pez": (853, 1004)}
VARIOS.update({n: (_LG + "fauna", (1025, y0, 1268, y1), (1270, y0, 1506, y1)) for n, (y0, y1) in FAUNA.items()})


# Isla de Drum: recortes de sus láminas de personaje (heartgold/laminas/dr_*.webp)
_DR = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "dr_")
VARIOS.update({
    "chopper": (_DR + "chopper", (318, 564, 470, 724), (318, 775, 470, 940)),
    "wapol": (_DR + "wapol", (30, 383, 196, 532), (208, 383, 370, 532)),
    "wapol_casa": (_DR + "wapol", (776, 362, 942, 534), (956, 362, 1112, 534)),
    "wapol_arma": (_DR + "wapol", (1148, 352, 1332, 535), (1338, 352, 1518, 535)),
    "dalton": (_DR + "dalton", (1188, 108, 1334, 328), (1376, 108, 1516, 328)),
    "chess": (_DR + "chess", (20, 163, 166, 472), (192, 176, 345, 472)),
    "kuromarimo": (_DR + "chess", (490, 205, 682, 468), (678, 205, 842, 468)),
    "chessmarimo": (_DR + "chess", (975, 148, 1182, 468), (1200, 156, 1380, 468)),
    "lapahn": (_DR + "fauna", (476, 552, 576, 662), (577, 552, 670, 662)),
    "bear": (_DR + "fauna", (694, 552, 790, 664), (791, 552, 888, 664)),
    "walkie": (_DR + "fauna", (906, 555, 1008, 662), (1009, 555, 1108, 662)),
    "reno": (_DR + "fauna", (1128, 555, 1219, 664), (1219, 555, 1308, 664)),
    "cabra": (_DR + "fauna", (1345, 562, 1422, 662), (1423, 562, 1508, 662)),
    "soldado_dr": (_DR + "fauna", (45, 562, 134, 662), (137, 562, 230, 662)),
})
# papel encerrado que no es clavado al color de fuera (puntos de la lámina)
SEMILLAS = {"chopper_heavy": ((1475, 652), (1390, 654), (1387, 879))}     # papel entre brazo y cuerpo
TOLERANCIA = {"dorry": 9, "brogy": 9}          # hojas de espada y hacha casi del color del papel
CLAROS = ("lapahn", "walkie", "cabra")          # blancos: no hay sombra que buscar bajo los pies
HUECO_DR = {"wapol": 3, "lapahn": 3}             # contornos con roturas más grandes
PIES_DR = ("dalton", "chess", "kuromarimo", "chessmarimo")


# Alabasta: recortes de sus láminas (heartgold/laminas/al_*.webp)
_AL = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "al_")
VARIOS.update({
    "crocodile": (_AL + "crocodile", (1092, 205, 1262, 462), (1296, 205, 1474, 462)),
    "crocodile_arena": (_AL + "crocodile", (1090, 610, 1272, 862), (1288, 610, 1476, 862)),
    "mr1": (_AL + "agentes", (1182, 159, 1296, 278), (1360, 157, 1480, 280)),
    "mr1_acero": (_AL + "agentes", (1160, 344, 1304, 466), (1290, 346, 1470, 470)),
    "doublefinger": (_AL + "agentes", (1196, 628, 1312, 757), (1366, 628, 1476, 757)),
    "puas": (_AL + "agentes", (1172, 838, 1302, 972), (1332, 828, 1484, 970)),
    "bonclay": (_AL + "bonclay", (905, 132, 1140, 396), (1232, 132, 1494, 396)),
    "bon_nami": (_AL + "bonclay", (916, 748, 1122, 985), (1248, 748, 1432, 985)),
    "mr4": (_AL + "mr4", (920, 100, 1116, 298), (1160, 100, 1352, 298)),
    "merry": (_AL + "mr4", (606, 394, 744, 518), (608, 552, 744, 652)),
    "merry_topo": (_AL + "mr4", (1374, 394, 1512, 518), (1374, 552, 1512, 648)),
    "lassoo": (_AL + "mr4", (648, 756, 806, 852), (660, 874, 794, 974)),
    "lassoo_arma": (_AL + "mr4", (1145, 756, 1312, 850), (1174, 866, 1304, 966)),
    "pell": (_AL + "guardianes", (18, 772, 106, 946), (116, 772, 202, 946)),
    "pell_alado": (_AL + "guardianes", (226, 772, 350, 946), (354, 772, 468, 946)),
    "chaka": (_AL + "guardianes", (796, 764, 884, 950), (896, 764, 990, 950)),
    "chacal": (_AL + "guardianes", (1036, 764, 1146, 950), (1146, 764, 1254, 950)),
    "vivi": (_AL + "reino", (416, 190, 500, 356), (502, 190, 584, 356)),
    "koza": (_AL + "reino", (484, 504, 582, 662), (618, 504, 722, 662)),
    "ace_al": (_AL + "marina", (762, 144, 924, 302), (952, 144, 1068, 302)),
    "tashigi": (_AL + "marina", (772, 634, 924, 812), (952, 634, 1064, 812)),
    "dugong": (_AL + "fauna", (22, 172, 128, 314), (132, 172, 238, 314)),
    "camello": (_AL + "fauna", (800, 165, 896, 312), (896, 165, 990, 312)),
    "pato": (_AL + "fauna", (22, 415, 132, 580), (138, 415, 236, 580)),
    "bananawani": (_AL + "fauna", (780, 428, 908, 560), (902, 428, 1012, 560)),
    "sandora": (_AL + "fauna", (14, 686, 134, 872), (134, 686, 254, 872)),
    "soldado_al": (_AL + "fauna", (882, 676, 962, 787), (964, 690, 1038, 787)),
    "rebelde": (_AL + "fauna", (880, 798, 960, 912), (968, 806, 1040, 912)),
    "warusagi": (_AL + "npcs", (1318, 842, 1440, 976), (1428, 856, 1526, 976)),
    "karoo": (_AL + "karoo", (1228, 146, 1330, 282), (1390, 146, 1484, 282)),
})
PIES_AL = ("crocodile", "crocodile_arena", "mr1", "mr1_acero", "doublefinger", "puas", "bonclay", "bon_nami",
           "pell", "pell_alado", "chaka", "chacal", "koza", "ace_al", "tashigi", "vivi")
BLANCOS_AL = ("mr4", "merry", "merry_topo", "dugong", "pato", "soldado_al", "rebelde", "pell", "pell_alado")


# Vestuario: la ropa de invierno (Drum) y de desierto (Alabasta) de la banda, frente y espalda
_INV = {"luffy": ((42, 325, 114, 401), (154, 325, 227, 401)), "zoro": ((560, 325, 634, 401), (670, 325, 742, 401)),
        "nami": ((1072, 325, 1140, 401), (1180, 325, 1258, 401)), "usopp": ((42, 652, 114, 733), (154, 652, 227, 733)),
        "sanji": ((560, 652, 634, 733), (670, 652, 742, 733))}
VARIOS.update({n + "_inv": (_DR + "invierno", f, e) for n, (f, e) in _INV.items()})
_DES = {"luffy": ((270, 165, 375, 312), (383, 165, 488, 312)), "zoro": ((1003, 165, 1112, 312), (1114, 165, 1232, 312)),
        "nami": ((270, 400, 375, 546), (382, 400, 488, 546)), "usopp": ((998, 400, 1108, 546), (1108, 400, 1220, 546)),
        "sanji": ((262, 636, 376, 777), (382, 636, 482, 777)), "chopper": ((1014, 645, 1138, 772), (1140, 645, 1250, 772))}
VARIOS.update({n + "_des": (_AL + "tripulacion", f, e) for n, (f, e) in _DES.items()})


PIES_AL = PIES_AL + tuple(n + "_des" for n in _DES)       # sin la sombra del suelo


# Jaya: recortes de sus láminas (heartgold/laminas/jy_*.webp, a 1536 de ancho)
_JY = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "jy_")
VARIOS.update({
    "bellamy": (_JY + "bellamy", (750, 140, 950, 415), (968, 150, 1146, 415)),
    "bellamy_resorte": (_JY + "bellamy", (1182, 138, 1346, 350), (1356, 138, 1506, 350)),
    "sarquiss": (_JY + "bellamy", (748, 640, 960, 952), (975, 640, 1190, 952)),
    "cricket": (_JY + "monos", (930, 55, 1222, 308), (1242, 55, 1495, 308)),
    "masira": (_JY + "monos", (938, 355, 1215, 636), (1238, 355, 1500, 636)),
    "shoujou": (_JY + "monos", (928, 672, 1220, 955), (1248, 672, 1498, 955)),
    "teach": (_JY + "teach", (704, 92, 884, 286), (904, 92, 1072, 286)),
    "burgess": (_JY + "teach", (704, 340, 878, 530), (912, 340, 1064, 530)),
    "augur": (_JY + "teach", (716, 582, 884, 766), (904, 582, 1052, 766)),
    "docq": (_JY + "teach", (696, 828, 890, 1010), (910, 828, 1080, 1010)),
    "stronger": (_JY + "teach", (1134, 828, 1290, 990), (1326, 828, 1470, 990)),
    "jy_bruto": (_JY + "fauna", (14, 122, 152, 274), (164, 122, 284, 274)),
    "jy_espada": (_JY + "fauna", (788, 122, 912, 274), (924, 122, 1042, 274)),
    "jy_artillero": (_JY + "fauna", (26, 352, 162, 500), (170, 352, 288, 500)),
    "jy_grumete": (_JY + "fauna", (794, 352, 908, 500), (924, 352, 1038, 500)),
    "escarabajo": (_JY + "fauna", (12, 576, 162, 716), (166, 576, 292, 716)),
    "reptil": (_JY + "fauna", (772, 576, 922, 720), (932, 576, 1048, 704)),
    "southbird": (_JY + "fauna", (598, 806, 698, 988), (704, 806, 804, 988)),
})
PIES_AL = PIES_AL + ("bellamy", "bellamy_resorte", "sarquiss", "cricket", "masira", "shoujou", "teach", "burgess",
                     "augur", "docq", "stronger", "jy_bruto", "jy_espada", "jy_artillero", "jy_grumete", "southbird")
BLANCOS_AL = BLANCOS_AL + ("stronger", "jy_grumete")


# Skypiea (heartgold/laminas/sk_*.webp)
_SK = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "sk_")
_SKY = {
    "enel": ("enel", (606, 180, 812, 466), (606, 516, 812, 818)),
    "amaru": ("enel", (1262, 182, 1514, 462), (1262, 510, 1514, 808)),
    "satori": ("sacerdotes", (702, 145, 872, 350), (886, 152, 1064, 350)),
    "shura": ("sacerdotes", (694, 478, 892, 642), (902, 478, 1060, 642)),
    "gedatsu": ("sacerdotes", (724, 732, 862, 920), (912, 732, 1062, 920)),
    "ohm": ("sacerdotes", (698, 1046, 872, 1212), (916, 1046, 1056, 1212)),
    "wyper": ("shandia", (1132, 160, 1264, 302), (1276, 160, 1402, 302)),
    "kamakiri": ("shandia", (1126, 346, 1270, 484), (1296, 346, 1530, 484)),
    "braham": ("shandia", (1136, 522, 1282, 658), (1302, 522, 1474, 658)),
    "genbo": ("shandia", (1132, 688, 1288, 818), (1332, 688, 1484, 818)),
    "raki": ("shandia", (1138, 866, 1308, 998), (1326, 866, 1484, 998)),
    "ganfall": ("ganfall", (1104, 172, 1248, 320), (1254, 172, 1392, 320)),
    "pierre": ("ganfall", (1096, 336, 1250, 470), (1250, 336, 1402, 470)),
    "pierre_caballo": ("ganfall", (1106, 488, 1228, 628), (1264, 488, 1364, 628)),
    "pierre_alado": ("ganfall", (1096, 632, 1252, 788), (1246, 632, 1393, 788)),
    "yama": ("yama", (4, 132, 180, 378), (192, 228, 338, 382)),
    "hotori": ("npcs", (19, 521, 171, 641), (179, 521, 309, 641)),
    "kotori": ("npcs", (25, 662, 171, 776), (182, 662, 309, 776)),
    "noland": ("noland", (1048, 191, 1238, 334), (1318, 186, 1497, 334)),
    "kalgara": ("noland", (1022, 374, 1218, 542), (1286, 374, 1442, 542)),
    "nola": ("fauna", (12, 128, 186, 258), (188, 130, 342, 258)),
    "holy": ("fauna", (1036, 122, 1190, 258), (1214, 126, 1348, 258)),
    "fuza": ("fauna", (522, 124, 704, 262), (704, 124, 860, 262)),
    "su": ("fauna", (1166, 586, 1278, 712), (1282, 586, 1398, 712)),
    "tiburon_cielo": ("bestiario", (954, 236, 1132, 316), (1138, 240, 1284, 316)),
    "pez_cielo": ("bestiario", (952, 322, 1098, 392), (1146, 322, 1268, 392)),
    "camaron": ("fauna", (8, 580, 142, 712), (146, 580, 258, 712)),
    "ejecutor": ("yama", (212, 578, 300, 722), (210, 742, 304, 892)),
    "ejecutora": ("yama", (400, 578, 472, 722), (396, 742, 474, 892)),
    "shandia_a": ("yama", (972, 578, 1050, 722), (968, 742, 1054, 892)),
    "shandia_b": ("yama", (1158, 588, 1243, 740), (1170, 742, 1255, 902)),
}
VARIOS.update({n: (_SK + h, f, e) for n, (h, f, e) in _SKY.items()})

# Bastión Cormorán: el «sprite de encuentro» (frente y espalda) de las láminas de caminar
_NV = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "nv_")
_CORMORAN = {
    "jonathan": ("oficiales", (492, 74, 592, 336), (620, 74, 722, 336)),
    "drake": ("oficiales", (1231, 62, 1378, 334), (1366, 62, 1518, 334)),
    "shepherd": ("visita", (394, 172, 551, 458), (574, 178, 733, 458)),
    "marino_nv": ("marines", (924, 172, 994, 280), (1006, 172, 1078, 280)),
    "oficial_nv": ("marines", (924, 288, 994, 396), (1006, 288, 1078, 396)),
    "centinela": ("marines", (924, 404, 994, 512), (1006, 404, 1078, 512)),
    "mecanico": ("marines", (924, 520, 994, 630), (1006, 520, 1078, 630)),
}
VARIOS.update({n: (_NV + h, f, e) for n, (h, f, e) in _CORMORAN.items()})


# Praderas del Anillo: los sprites de combate de las láminas (frente y espalda)
_AN = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "lr_")
_ANILLO = {
    "foxy": ("foxy", (255, 618, 333, 712), (524, 620, 596, 712)),
    "porche": ("porche", (718, 48, 822, 165), (846, 48, 962, 165)),
    "hamburg": ("groggy", (24, 360, 263, 575), (279, 362, 492, 575)),
    "pickles": ("groggy", (541, 358, 769, 575), (786, 362, 1002, 575)),
    "bigpan": ("groggy", (1078, 345, 1245, 580), (1316, 345, 1473, 578)),
    "capote": ("tripulacion", (264, 138, 396, 272), (400, 138, 496, 272)),
    "chiqi": ("guepardo", (16, 232, 146, 356), (158, 232, 272, 356)),
    "chiqi_animal": ("guepardo", (288, 250, 444, 356), (462, 248, 558, 356)),
}
VARIOS.update({n: (_AN + h, f, e) for n, (h, f, e) in _ANILLO.items()})


# Isla Duermevela: el caballito de los recuerdos, pequeño e hinchado, de la lámina de combate
_OD = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "od_")
VARIOS.update({"tatsu": (_OD + "combate", (448, 186, 496, 275), (376, 186, 428, 275)),
               "tatsu_g": (_OD + "combate", (605, 178, 694, 274), (522, 182, 604, 276))})


# Cala del Temporal: Kibagaeru y sus piratas (lámina de combate), el cangrejo de Foxy y Kuzan
_RF = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "rf_")
_KZ = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "kz_")
VARIOS.update({n: (_RF + "combate", (318, y0, 498, y1), (612, y0, 792, y1))
               for n, y0, y1 in (("kiba", 130, 258), ("pira", 318, 442), ("pirb", 500, 626),
                                 ("muja", 682, 808), ("mujb", 866, 992))})
VARIOS.update({"cangrejo": (_RF + "maquina", (1060, 501, 1311, 647), (1312, 501, 1519, 647)),
               "kuzan": (_KZ + "personaje", (1008, 62, 1142, 196), (1178, 62, 1312, 196))})

# Water Seven: cada luchador en la cabecera de su lámina (frente y espalda)
_W7 = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "w7_")
_EL = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "el_")
VARIOS.update({n: (_W7 + h, f, e) for n, h, f, e in (
    ("franky", "franky", (32, 332, 205, 528), (212, 332, 385, 528)),
    ("paulie", "paulie", (36, 466, 150, 748), (165, 466, 285, 748)),
    ("lucci", "lucci", (36, 412, 160, 604), (170, 412, 295, 604)),
    ("lucci_leo", "lucci", (24, 684, 170, 890), (172, 684, 312, 890)),
    ("kalifa", "kalifa", (512, 62, 562, 202), (592, 62, 640, 202)),
    ("blueno", "blueno", (456, 10, 596, 192), (616, 10, 740, 192)),
    ("wanze", "wanze", (404, 8, 572, 192), (598, 8, 748, 192)),
    ("nero", "nero", (512, 6, 678, 164), (696, 6, 832, 164)),
    ("tbone", "tbone", (476, 12, 740, 200), (742, 12, 930, 200)),
    ("jerry", "jerry", (394, 6, 540, 208), (546, 6, 690, 208)))})


# Post-Enies Lobby: la Marina de visita (nombre, caja de frente, caja de espalda)
_PE = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "pe_marina")
VARIOS.update({n: (_PE, f, e) for n, f, e in (
    ("garp_v", (262, 396, 432, 531), (280, 536, 422, 668)),
    ("koby_v", (662, 408, 752, 536), (680, 547, 752, 668)),
    ("helmeppo_v", (1006, 410, 1136, 534), (1012, 540, 1132, 668)),
    ("bogard", (1363, 410, 1514, 532), (1398, 536, 1497, 668)),
)})

# Enies Lobby (nombre, lámina, caja de frente, caja de espalda)
VARIOS.update({n: (_EL + h, f, e) for n, h, f, e in (
    ("jabra", "zoan", (196, 722, 330, 962), (392, 722, 525, 962)),
    ("jabra_lobo", "zoan", (728, 706, 1012, 962), (1048, 706, 1292, 962)),
    ("lucci_neg", "zoan", (48, 16, 183, 298), (210, 16, 336, 298)),
    ("lucci_hib", "zoan", (745, 4, 945, 298), (948, 4, 1148, 298)),
    ("kaku", "zoan", (132, 386, 244, 644), (289, 386, 398, 644)),
    ("kaku_jirafa", "zoan", (1005, 356, 1155, 648), (1180, 344, 1340, 648)),
    ("kumadori", "cp9", (208, 166, 386, 384), (418, 166, 580, 384)),
    ("fukurou", "cp9", (208, 476, 397, 688), (420, 476, 584, 688)),
    ("spandam", "cp9", (258, 782, 386, 988), (414, 782, 546, 988)),
    ("funkfreed", "cp9", (1158, 478, 1345, 598), (1350, 478, 1500, 598)),
    ("chopper_monster", "estados", (1000, 515, 1180, 664), (1232, 525, 1412, 664)))})


def _sin_suelo_pardo(img):
    """La sombra parda o crema que la lámina pinta a ras de suelo (las botas, oscuras, se quedan)."""
    a = np.array(img).copy()
    r, g, b = (a[..., i].astype(int) for i in range(3))
    pardo = (a[..., 3] > 0) & (r >= 95) & (r - b >= 8) & (r - b <= 100) & (r - g >= 0) & (r - g <= 55)
    pardo[: a.shape[0] - a.shape[0] // 9] = False
    a[pardo, 3] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


def _sin_raya_suelo(img):
    """Las rayas finas sueltas que quedan de la línea del suelo, a ras de pies."""
    a = np.array(img).copy()
    lleno = a[..., 3] > 0
    libre = np.pad(~lleno, ((4, 4), (0, 0)), constant_values=True)
    arriba = libre[2:-6] | libre[1:-7] | libre[:-8]
    abajo = libre[6:-2] | libre[7:-1] | libre[8:]
    raya = lleno & arriba & abajo
    raya[: a.shape[0] - a.shape[0] // 8] = False
    a[raya, 3] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


def _sin_crema_baja(img):
    """El papel crema que queda encerrado bajo los faldones del abrigo."""
    a = np.array(img).copy()
    r, g, b = (a[..., i].astype(int) for i in range(3))
    crema = (a[..., 3] > 0) & (r > 215) & (g > 195) & (b > 150) & (r - b > 12)
    crema[: a.shape[0] // 2] = False
    a[crema, 3] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


def _sin_sombra_azul(img):
    a = np.array(img).copy()
    r, g, b = (a[..., i].astype(int) for i in range(3))
    mx = np.maximum(np.maximum(r, g), b)
    sombra = (a[..., 3] > 0) & (b - r >= 12) & (b - r <= 90) & (mx >= 95) & (mx <= 225)
    sombra[: a.shape[0] - a.shape[0] // 8] = False
    a[sombra, 3] = 0
    # y el filo claro que queda del borde de esa sombra: rayas de uno o dos puntos de alto
    lleno = a[..., 3] > 0
    claro = lleno & (a[..., :3].min(axis=2) > 110)
    libre = np.pad(~lleno, ((3, 3), (0, 0)), constant_values=True)
    arriba = libre[2:-4] | libre[1:-5] | libre[:-6]
    abajo = libre[4:-2] | libre[5:-1] | libre[6:]
    filo = claro & arriba & abajo
    filo[: a.shape[0] - a.shape[0] // 4] = False
    a[filo, 3] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


# papel blanco encerrado entre las piernas: clave -> parte de abajo de la figura donde se quita
PAPEL_ENTRE_PIES = {"genbo": .17, "urouge": .12, "urouge_big": .12, "law": .17, "bepo": .12}


def _sin_papel_bajo(img, parte):
    a = np.array(img).copy()
    t = a[..., :3].astype(int)
    papel = (a[..., 3] > 0) & (t.min(axis=2) > 165) & (t.max(axis=2) - t.min(axis=2) < 50)
    papel[: int(a.shape[0] * (1 - parte))] = False
    a[papel, 3] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


def _sin_suelo_noche(img):
    """El suelo azul oscuro pintado bajo los pies (la mitad de abajo; la línea negra se queda)."""
    a = np.array(img).copy()
    r, g, b = (a[..., i].astype(int) for i in range(3))
    suelo = (a[..., 3] > 0) & (b - r >= 18) & (b >= 38) & (r < 90)
    suelo[: a.shape[0] // 2] = False
    a[suelo, 3] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


def _marina_recorte(lamina, caja, dentro=True):
    """La lámina de la Marina: papel crema (la ropa blanca es azulada) y sombra gris en el suelo."""
    a = np.array(lamina.crop(caja).convert("RGBA"))
    r, g, b = (a[..., i].astype(int) for i in range(3))
    crema = (r >= 236) & (g >= 232) & (r - b >= 7) & (r - b <= 40)
    etq, tam = L._componentes(crema)
    borde = set(etq[0]) | set(etq[-1]) | set(etq[:, 0]) | set(etq[:, -1])
    for i in range(1, len(tam)):
        if i in borde or (dentro and tam[i] >= 30):
            a[etq == i, 3] = 0
    gris = (np.maximum(np.maximum(r, g), b) - np.minimum(np.minimum(r, g), b) < 24) & (r >= 140)
    gris[: a.shape[0] - a.shape[0] // 9] = False
    a[gris, 3] = 0
    for _ in range(4):                               # el filo claro por fuera del contorno negro
        libre = np.pad(a[..., 3] == 0, 1, constant_values=True)
        junto = libre[:-2, 1:-1] | libre[2:, 1:-1] | libre[1:-1, :-2] | libre[1:-1, 2:]
        a[junto & (a[..., :3].astype(int).mean(axis=2) > 185), 3] = 0
    etq, tam = L._componentes(a[..., 3] > 0)
    for i in range(1, len(tam)):                    # motas, rótulos y las rayas del suelo
        if tam[i] < 0.08 * max(tam):
            a[etq == i, 3] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


def _hielo_recorte(lamina, caja, dentro=True):
    """Como la de la Marina, y además la sombra lila (o rojiza, la del calor) que la lámina pinta bajo
    los pies. Sin 'dentro' no se vacían los blancos cerrados por el contorno (la barriga del pingüino)."""
    out = _marina_recorte(lamina, caja, dentro)
    a = np.array(out)
    r, g, b = (a[..., i].astype(int) for i in range(3))
    lila = (b - r >= 12) & (r >= 105) & (g >= 100) & (b >= 160) & (b - r <= 90)
    lila |= (r >= 200) & (g >= 90) & (g <= 160) & (b >= 70) & (b <= 140) & (r - g >= 70)
    lila[: a.shape[0] - a.shape[0] // 7] = False
    for _ in range(a.shape[0] // 7):             # solo desde fuera: lo que cierra el contorno se queda
        libre = np.pad(a[..., 3] == 0, 1, constant_values=True)
        junto = libre[:-2, 1:-1] | libre[2:, 1:-1] | libre[1:-1, :-2] | libre[1:-1, 2:]
        cae = junto & lila & (a[..., 3] > 0)
        if not cae.any():
            break
        a[cae, 3] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


_IHF = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "ih_familia")
_IHX = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "ih_fenix")
VARIOS.update({n: (_IHF, f, e) for n, f, e in (
    ("accino", (181, 474, 294, 594), (290, 474, 374, 594)),
    ("accino_calor", (205, 626, 352, 768), (366, 626, 508, 768)),
    ("campacino", (382, 492, 461, 587), (468, 492, 534, 587)),
    ("brindo", (549, 492, 621, 587), (630, 492, 701, 587)),
    ("arbell", (713, 473, 795, 594), (799, 473, 874, 594)),
    ("salchow", (888, 473, 968, 594), (972, 473, 1048, 594)),
    ("hockera", (1060, 473, 1125, 594), (1141, 473, 1200, 594)))})
VARIOS.update({n: (_IHX, f, e) for n, f, e in (
    ("puzzle", (1042, 482, 1187, 663), (1202, 482, 1337, 663)),
    ("domo", (1362, 548, 1440, 627), (1448, 548, 1527, 627)))})


_TB = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "tb_")
VARIOS.update({n: (_TB + lam, f, e) for n, lam, f, e in (
    ("brook", "brook", (1046, 174, 1268, 373), (1316, 174, 1524, 373)),
    ("moria", "moria", (336, 140, 455, 318), (458, 140, 590, 318)),
    ("perona", "moria", (336, 362, 455, 540), (458, 362, 590, 540)),
    ("absalom", "moria", (336, 590, 455, 766), (458, 590, 590, 766)),
    ("oars", "oars", (770, 204, 960, 346), (965, 204, 1134, 346)),
    ("ryuma", "oars", (775, 356, 932, 498), (958, 356, 1134, 498)),
    ("kuma", "oars", (776, 502, 946, 662), (972, 502, 1142, 662)),
    ("luffy_pesadilla", "oars", (770, 670, 958, 828), (966, 670, 1142, 828)),
    ("cindry", "zombis", (10, 170, 113, 306), (114, 170, 207, 306)),
    ("jigoro", "zombis", (390, 170, 489, 306), (494, 170, 588, 306)),
    ("cerbero", "zombis", (772, 392, 892, 534), (890, 392, 992, 534)),
    ("john_z", "zombis", (386, 636, 503, 772), (503, 636, 598, 772)),
    ("general_z", "zombis", (780, 636, 892, 772), (894, 636, 994, 772)),
    ("soldado_z", "zombis", (1188, 636, 1280, 772), (1286, 636, 1382, 772)))})
# el balneario: Doran, de su lámina de personajes
_SPA = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "sp_personajes")
VARIOS["doran"] = (_SPA, (610, 243, 639, 299), (712, 243, 741, 299))


# el archipiélago: los de las láminas 03 a 06 de su paquete (frente y espalda de combate)
_SB = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "sb_")
VARIOS.update({k: (_SB + lam[3:], fr, es) for k, lam, fr, es in (
    ("law", "sb_novas_a", (252, 810, 344, 900), (386, 810, 486, 899)),
    ("kid", "sb_novas_a", (520, 810, 611, 902), (641, 810, 731, 902)),
    ("killer", "sb_novas_a", (772, 810, 872, 901), (885, 810, 982, 901)),
    ("bonney", "sb_novas_a", (1035, 810, 1101, 902), (1169, 810, 1227, 901)),
    ("bepo", "sb_novas_a", (1300, 810, 1389, 900), (1416, 810, 1500, 900)),
    ("hawkins", "sb_novas_b", (266, 413, 320, 505), (326, 414, 374, 505)),
    ("x_drake", "sb_novas_b", (648, 404, 704, 502), (707, 409, 759, 502)),
    ("urouge", "sb_novas_b", (1033, 400, 1142, 502), (1036, 738, 1145, 818)),
    ("apoo", "sb_novas_b", (1402, 408, 1461, 502), (1465, 409, 1522, 501)),
    ("hawkins_paja", "sb_novas_b", (275, 632, 378, 728), (275, 736, 378, 818)),
    ("x_drake_dino", "sb_novas_b", (660, 632, 760, 711), (674, 716, 737, 816)),
    ("urouge_big", "sb_novas_b", (1036, 630, 1145, 730), (1036, 738, 1145, 818)),
    ("hatchan", "sb_aliados", (22, 315, 104, 388), (122, 315, 203, 388)),
    ("duval", "sb_aliados", (549, 508, 642, 605), (650, 507, 740, 605)),
    ("motobaro", "sb_aliados", (530, 731, 617, 826), (632, 733, 724, 826)),
    ("rayleigh", "sb_aliados", (1298, 725, 1390, 826), (1419, 725, 1500, 826)),
    ("bege", "sb_marina", (26, 496, 99, 580), (115, 496, 185, 580)),
    ("kizaru", "sb_marina", (342, 490, 415, 585), (427, 490, 496, 585)),
    ("sentomaru", "sb_marina", (641, 490, 725, 582), (725, 490, 810, 582)),
    ("pacifista", "sb_marina", (928, 490, 1008, 585), (1013, 490, 1086, 585)))})


def _sin_sombra_gris(img):
    """La sombra gris del suelo de esas láminas: se quita solo al pie y si no toca el dibujo oscuro."""
    a = np.array(img.convert("RGBA")).copy()
    rgb = a[..., :3].astype(int)
    gris = (rgb.max(axis=2) - rgb.min(axis=2) <= 28) & (rgb.min(axis=2) >= 75) & (rgb.max(axis=2) <= 215)
    sombra = gris & (a[..., 3] > 0)
    sombra[: a.shape[0] - max(3, a.shape[0] // 10)] = False
    a[sombra, 3] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


def _anillo_recorte(lamina, caja, huecos=False, bajo=0.0):
    """Fuera el fondo liso del panel (azul noche o crema) y las motas sueltas."""
    claro = np.median(np.array(lamina.crop(caja))[0]) > 190          # panel crema o azul noche
    im = L.recortar(lamina, caja, None, tolerancia=40 if claro else 26, desde_borde=True, huecos=False)
    a = np.array(im.convert("RGBA"))
    etq, tam = L._componentes(a[..., 3] > 0)
    for i in range(1, len(tam)):                    # motas y la raya del marco
        if tam[i] < 0.02 * max(tam) or np.ptp(np.nonzero(etq == i)[0]) < 5:
            a[etq == i, 3] = 0
    if huecos:                                      # y el papel encerrado (entre piernas y brazos)
        orig = np.array(lamina.crop(caja)).astype(int)
        papel = np.median(np.concatenate([orig[0], orig[:, 0], orig[:, -1]]), axis=0)
        rgb = a[..., :3].astype(int)
        igual = (np.abs(rgb - papel).max(axis=2) <= 16) & (a[..., 3] > 0)
        etq, tam = L._componentes(igual)
        for i in range(1, len(tam)):
            if tam[i] >= 30 and np.nonzero(etq == i)[0].max() >= bajo * a.shape[0]:
                a[etq == i, 3] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


def _cormoran_recorte(lamina, caja, clave):
    """Quita el papel crema de esas láminas. La marinería tiene un papel manchado (tolerancia ancha);
    a los oficiales, de abrigo blanco, hay que tratarlos con la justa y limpiarles aparte los huecos."""
    ancha = clave in ("marino_nv", "oficial_nv", "centinela", "mecanico")
    im = L.recortar(lamina, caja, None, tolerancia=30 if ancha else 14, desde_borde=True, huecos=ancha)
    a = np.array(im.convert("RGBA")).astype(int)
    orig = np.array(lamina.crop(caja)).astype(int)
    papel = np.median(np.concatenate([orig[0], orig[:, 0], orig[:, -1]]), axis=0)
    if a.shape[:2] == orig.shape[:2]:
        igual = (np.abs(orig - papel).max(axis=2) <= 9) & (a[..., 3] > 0)
    else:
        igual = (np.abs(a[..., :3] - papel).max(axis=2) <= 9) & (a[..., 3] > 0)
    etq, tam = L._componentes(igual)
    for i in range(1, len(tam)):                    # el papel que queda entre las piernas
        if tam[i] >= 25 and np.nonzero(etq == i)[0].min() > 0.5 * a.shape[0]:
            a[etq == i, 3] = 0
    etq, tam = L._componentes(a[..., 3] > 0)
    for i in range(1, len(tam)):                    # motas y rayas sueltas
        if tam[i] < 0.02 * max(tam):
            a[etq == i, 3] = 0
    out = Image.fromarray(a.astype(np.uint8), "RGBA")
    return out.crop(out.getbbox())


# los jefes de East Blue que tienen otro estado de combate en su lámina (fases del jefe)
_EB = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "eb_")
VARIOS.update({"buggy_festival": (_EB + "buggy", (690, 126, 884, 309), (890, 126, 1076, 309)),
               "buggy_mini": (_EB + "buggy", (1100, 126, 1288, 309), (1300, 126, 1508, 309)),
               "smoker_parcial": (_EB + "smoker", (304, 137, 508, 283), (304, 289, 508, 441)),
               "smoker_humo": (_EB + "smoker", (514, 137, 712, 283), (514, 289, 712, 441))})


def _crece(m):
    n = m.copy()
    n[1:] |= m[:-1]
    n[:-1] |= m[1:]
    n[:, 1:] |= n[:, :-1].copy()
    n[:, :-1] |= n[:, 1:].copy()
    return n


def _por_contorno(lamina, caja, hueco=1, pies=False):
    """Recorte para las láminas de la nieve: el papel llega hasta el contorno oscuro y lo de dentro,
    aunque sea tan claro como el papel (pieles blancas), es del personaje. hueco = cuántos píxeles
    se engorda el contorno para tapar sus roturas. pies: fuera también el papel y la sombra gris
    que quedan entre las piernas."""
    A = np.array(lamina.crop(caja)).astype(int)
    mx, mn = A.max(axis=2), A.min(axis=2)
    claro = (mn > 175) & (mx - mn < 45)
    muro = ~claro
    for _ in range(hueco):
        muro = _crece(muro)
    etq, _ = L._componentes(~muro)
    borde = set(np.concatenate([etq[0], etq[-1], etq[:, 0], etq[:, -1]])) - {0}
    fuera = np.isin(etq, list(borde))
    for _ in range(hueco + 1):
        fuera = _crece(fuera) & claro
    if pies:
        alto = A.shape[0]
        bajo = np.zeros(claro.shape, bool)
        bajo[int(alto * 0.84):] = True
        gris = (mn > 95) & (mx - mn < 34)
        etq, tam = L._componentes(claro | gris)
        for i in range(1, len(tam)):
            ys = np.nonzero(etq == i)[0]
            if ys.max() > alto * 0.9 and ys.min() > alto * 0.7:
                fuera |= etq == i
        fuera |= gris & bajo
    a = np.dstack([A, np.where(fuera, 0, 255)]).astype(np.uint8)
    return Image.fromarray(a, "RGBA")


def _sin_rayas(img, grueso=4):
    """Fuera la línea del suelo que queda entre los zapatos (más fina que cualquier parte del dibujo)."""
    a = np.array(img).copy()
    lleno = a[..., 3] > 0
    alto = lleno.shape[0]
    for x in range(lleno.shape[1]):
        y = int(alto * 0.85)
        while y < alto:
            fin = y
            while fin < alto and lleno[fin, x]:
                fin += 1
            if 0 < fin - y <= grueso and not lleno[y - 1, x]:
                a[y:fin, x, 3] = 0
            y = max(fin, y + 1)
    return Image.fromarray(a, "RGBA")


def _la_mayor(img):
    a = np.array(img).copy()
    etq, tam = L._componentes(a[..., 3] > 0)
    a[etq != int(np.argmax(tam[1:])) + 1, 3] = 0
    ys, xs = np.nonzero(a[..., 3])
    return Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


def _sin_papel(img, lamina, caja, margen=10, desde=0.0, minimo=45):
    """Fuera el papel que queda encerrado (entre las piernas, bajo el arma): es del mismo color
    que el del borde del recorte, así que la ropa blanca, que es más azulada, se salva."""
    A = np.array(lamina.crop(caja)).astype(int)
    orla = np.concatenate([A[0], A[-1], A[:, 0], A[:, -1]])
    orla = orla[orla.min(axis=1) > 175]
    papel = np.median(orla, axis=0)
    a = np.array(img).copy()
    rgb = a[..., :3].astype(int)
    crema = rgb[..., 0] - rgb[..., 2] >= papel[0] - papel[2] - 9
    cerca = (np.abs(rgb - papel).max(axis=2) <= margen) & crema & (a[..., 3] > 0)
    etq, tam = L._componentes(cerca)
    for i in range(1, len(tam)):
        if tam[i] >= minimo and np.nonzero(etq == i)[0].min() >= desde * a.shape[0]:
            a[etq == i, 3] = 0
    ys, xs = np.nonzero(a[..., 3])
    return Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


def _rellena_arriba(img, parte=0.45):
    """La capucha blanca de Wapol de espaldas casi no tiene contorno: se rellena de lado a lado."""
    a = np.array(img).copy()
    filas = np.nonzero(a[..., 3].any(axis=1))[0]
    for y in range(filas[0], filas[0] + int((filas[-1] - filas[0]) * parte)):
        xs = np.nonzero(a[y, :, 3])[0]
        if len(xs):
            a[y, xs.min():xs.max() + 1, 3] = 255
    return Image.fromarray(a, "RGBA")


SOMBRA_AZUL = ("ace_al", "tashigi", "koza", "karoo")


def _sin_suelo(img, clave):
    """Lo que la lámina pinta bajo los pies y hacía que el personaje pareciera pegado encima:
    la sombra azulada de Alabasta y el papel y la hierba de entre las patas de la fauna."""
    a = np.array(img).copy()
    alto = a.shape[0]
    r, g, b = (a[..., i].astype(int) for i in range(3))
    mx, mn = np.maximum(np.maximum(r, g), b), np.minimum(np.minimum(r, g), b)
    lleno = a[..., 3] > 0
    fuera = np.zeros(lleno.shape, bool)
    if clave in SOMBRA_AZUL:
        sombra = lleno & (b - r >= 24) & (b - r <= 72) & (mx >= 100) & (mx <= 180) & (np.abs(g - r) <= 24)
        sombra[: alto - alto // 12] = False
        if clave == "karoo":                            # la suya es gris
            gris = lleno & (mx - mn <= 40) & (mx >= 80) & (mx <= 170)
            gris[: alto - alto // 10] = False
            sombra |= gris
        fuera |= sombra
    elif clave in FAUNA and clave not in ("pez", "ptero"):
        papel = lleno & (mn > 190) & (mx - mn < 60)
        etq, tam = L._componentes(papel)
        for i in range(1, len(tam)):                    # las garras y los dientes son trozos pequeños
            if tam[i] >= 90 and np.nonzero(etq == i)[0].min() > alto * 0.6:
                fuera |= etq == i
        hierba = lleno & (g - r >= 10) & (mx < 150)
        hierba[: alto - alto // 9] = False
        fuera |= hierba
    a[fuera, 3] = 0
    etq, tam = L._componentes(a[..., 3] > 0)
    for i in range(1, len(tam)):
        if tam[i] < 0.03 * max(tam):
            a[etq == i, 3] = 0
    ys, xs = np.nonzero(a[..., 3])
    return Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


def _sin_matas(img, clave):
    """Quita la hierba (o la sombra azul del que vuela) que la lámina pinta bajo la fauna."""
    a = np.array(img).copy()
    r, g, b = (a[..., i].astype(int) for i in range(3))
    if clave == "ptero":
        fuera = (b > r + 25) & (a[..., 3] > 0)
    else:
        fuera = (g > r + 12) & (g > b + 8) & (a[..., 3] > 0)
    fuera[: int(a.shape[0] * 0.72)] = False
    if clave != "pez":
        a[fuera, 3] = 0
        etq, tam = L._componentes(a[..., 3] > 0)                # las briznas que quedan sueltas
        for i in range(1, len(tam)):
            if tam[i] < 0.04 * max(tam):
                a[etq == i, 3] = 0
    ys, xs = np.nonzero(a[..., 3])
    return Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


# Monte Colubo: primer fotograma de cada fila de su lámina (heartgold/laminas/colubo_combate.webp)
# los estados de la PULSERA: clave -> (lámina, caja del frente, caja de la espalda)
_LAM = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "")
VARIOS.update({
    "sanji": (_LAM + "sj_combate", (215, 140, 272, 212), (215, 220, 272, 292)),
    "sanji_diable": (_LAM + "sj_combate", (400, 140, 455, 212), (400, 220, 455, 292)),
    "sogeking": (_LAM + "us_combate", (118, 316, 278, 526), (278, 318, 412, 528)),
    "nami_clima": (_LAM + "nm_combate", (491, 125, 660, 263), (660, 128, 815, 263)),
    "chopper_heavy": (_LAM + "chopper_formas", (1350, 540, 1505, 718), (1350, 762, 1505, 944)),
    # más estados, cada uno de la lámina de su personaje
    "zoro_asura": (_LAM + "zr_combate", (513, 81, 749, 303), (756, 81, 995, 303)),
    "zoro_rey": (_LAM + "zr_combate", (1008, 100, 1238, 303), (1266, 100, 1501, 303)),
    "sanji_ifrit": (_LAM + "sj_combate", (484, 140, 557, 212), (484, 220, 557, 292)),
    "sanji_raid": (_LAM + "sj_combate", (560, 140, 632, 212), (560, 220, 632, 292)),
    "usopp_kabuto": (_LAM + "us_combate", (122, 533, 268, 731), (272, 533, 420, 731)),
    "chopper_walk": (_LAM + "chopper_formas", (822, 555, 970, 722), (822, 776, 970, 942)),
    "chopper_jump": (_DR + "rumble", (362, 786, 470, 990), (486, 786, 585, 990)),
    "chopper_guard": (_DR + "rumble", (632, 798, 782, 978), (784, 798, 930, 978)),
    "chopper_horn": (_DR + "rumble", (937, 790, 1083, 990), (1083, 790, 1228, 990)),
    "chopper_arm": (_DR + "rumble", (1237, 798, 1386, 988), (1388, 798, 1524, 988)),
})

# los enemigos salvajes, a toda resolución desde sus láminas (frente y espalda de verdad)
VARIOS.update({
    "marine_a": ("marines_shells", (718, 800, 818, 1002), (813, 800, 908, 1002)),
    "marine_b": ("marines_shells", (918, 800, 1028, 1002), (1023, 800, 1117, 1002)),
    "pirata_a": ("alvida_tripulacion", (768, 188, 864, 383), (866, 188, 952, 383)),
    "pirata_b": ("alvida_tripulacion", (953, 188, 1067, 383), (1064, 188, 1147, 383)),
    "bandido": ("bandidos", (224, 440, 324, 598), (562, 440, 664, 598)),
})

PAPEL_DENTRO = ("zoro_asura", "zoro_rey", "chopper_jump", "chopper_arm", "chopper_horn",
                "sanji", "sanji_diable", "sanji_ifrit", "sanji_raid")

COLUBO = {"garp": ((105, 311, 199, 397), (105, 401, 199, 489)), "dadan": ((616, 311, 710, 397), (616, 401, 710, 489)),
          "ace": ((1126, 311, 1219, 397), (1126, 401, 1219, 489)), "sabo": ((105, 737, 199, 831), (105, 836, 199, 925))}


def _sin_tarima(img):
    """Fuera la tarima parda que la casilla de Garp trae entre las botas."""
    a = np.array(img).copy()
    r, g, b = (a[..., i].astype(int) for i in range(3))
    pardo = (r > 140) & (r < 210) & (g > 115) & (g < 175) & (b > 85) & (b < 145) & (r - b > 35)
    papel = (r > 230) & (g > 215) & (b > 180) & (r - b > 30) & (r - b < 60)
    fuera = pardo | papel
    fuera[: a.shape[0] - a.shape[0] // 8] = False
    a[fuera, 3] = 0
    ys, xs = np.nonzero(a[..., 3])
    return Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


def _sin_sombra(img, recorta=True):
    """Fuera la sombra gris que la lámina pinta bajo los pies."""
    a = np.array(img).copy()
    alto = a.shape[0]
    mx, mn = a[..., :3].max(axis=2).astype(int), a[..., :3].min(axis=2).astype(int)
    sombra = (mn > 80) & (mx - mn < 60) & (a[..., 3] > 0)
    sombra[: alto - max(4, alto // 14)] = False
    a[sombra, 3] = 0
    if recorta:
        ys, xs = np.nonzero(a[..., 3])
        a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return Image.fromarray(a, "RGBA")


def _limpia(img, sombra=True, crema_fuera=True):
    """Quita lo que se cuela de la lámina: el crema encerrado (entre las piernas), la sombra
    de los pies y los trozos sueltos pequeños. sombra=False para los que son grises o blancos,
    que si no se quedan sin pies."""
    a = np.array(img).copy()
    r, g, b = (a[..., i].astype(int) for i in range(3))
    crema = (r >= 232) & (g >= 226) & (b >= 195) & (r - b >= 5) & (a[..., 3] > 0)
    etq, tam = L._componentes(crema if crema_fuera else crema & False)
    for i in range(1, len(tam)):
        if tam[i] >= 40:
            a[etq == i, 3] = 0
    if sombra:
        a = np.array(_sin_sombra(Image.fromarray(a, "RGBA"), recorta=False))
    etq, tam = L._componentes(a[..., 3] > 0)
    for i in range(1, len(tam)):
        if tam[i] < 0.03 * max(tam):
            a[etq == i, 3] = 0
    ys, xs = np.nonzero(a[..., 3])
    return Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


def _encaja(pieza, ancho, alto, abajo):
    esc = min(ancho / pieza.size[0], alto / pieza.size[1])
    if esc > 1.05:
        pieza = recorte.agrandar(pieza)
        esc /= 2
    return L.colocar(L.escalar(pieza, esc), LADO, LADO, abajo=abajo)


# Los personajes de la lámina de Esmeralda: clave -> (quién, forma)
def _suelto(carpeta, cara):
    """Los enemigos salvajes ya tienen su dibujo de 64x64 de la versión de Esmeralda."""
    im = Image.open(os.path.join(AQUI, "..", "..", "graphics", "pokemon", "onepiece", carpeta, cara + ".png"))
    a = np.array(im.convert("RGBA")).copy()
    a[np.array(im) == 0, 3] = 0
    a = a[:64]
    ys, xs = np.nonzero(a[..., 3])
    return Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


def _corta(ruta, caja, clave, **kw):
    lamina = Image.open(ruta).convert("RGB")
    return recorte.cortar(lamina, caja, SEMILLAS.get(clave, ()), sombra=clave not in FAUNA,
                          tolerancia=TOLERANCIA.get(clave, 17), **kw)


def _sobre_oscuro(im):
    """Una figura blanca y dorada pintada sobre azul noche con rayos: se queda la mancha clara mayor."""
    a = np.array(im.convert("RGB")).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    claro = ((r > 135) & (g > 150)) | ((r > 170) & (g > 110) & (b < 140))
    # cerrar los surcos del dibujo (dilatar y erosionar) y soltar los hilos de los rayos
    m = Image.fromarray(np.where(claro, 255, 0).astype(np.uint8), "L")
    m = m.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(7))
    m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
    fondo = m.copy()
    ancho, alto = fondo.size
    for x in range(ancho):                       # lo que no toca el borde queda dentro de la figura
        for y in (0, alto - 1):
            if fondo.getpixel((x, y)) == 0:
                ImageDraw.floodfill(fondo, (x, y), 128)
    for y in range(alto):
        for x in (0, ancho - 1):
            if fondo.getpixel((x, y)) == 0:
                ImageDraw.floodfill(fondo, (x, y), 128)
    lleno = np.array(fondo) != 128
    out = np.dstack([a, np.where(lleno, 255, 0)]).astype(np.uint8)
    im = _la_mayor(Image.fromarray(out, "RGBA"))
    return im.crop(im.getbbox())


# sin blanco propio abajo: se puede limpiar a fondo el papel entre las piernas
_SK_PIERNAS = ("enel", "shandia_a", "shandia_b", "genbo", "noland", "kalgara", "pierre_caballo", "wyper", "kamakiri",
               "braham", "raki")


def _sin_fondo(lamina, caja, piernas=False, aros=False, hueco=1):
    """Recorte para las láminas de Skypiea: muchos blancos del dibujo son casi el color del papel,
    así que manda el contorno. El papel entra desde el borde hasta lo que no es claro (engordado
    hueco píxeles para tapar roturas) y el encerrado solo se quita abajo, entre las piernas."""
    A = np.array(lamina.crop(caja)).astype(int)
    mx, mn = A.max(axis=2), A.min(axis=2)
    claro = (mn > 205) & (mx - mn < 45)
    muro = ~claro
    for _ in range(hueco):
        muro = _crece(muro)
    etq, _ = L._componentes(~muro)
    borde = set(np.concatenate([etq[0], etq[-1], etq[:, 0], etq[:, -1]])) - {0}
    fuera = np.isin(etq, list(borde))
    for _ in range(hueco + 1):
        fuera |= _crece(fuera) & claro
    papel = np.median(A[fuera], axis=0)
    igual = (np.abs(A - papel).max(axis=2) <= 5) & ~fuera
    etq, tam = L._componentes(igual)
    for i in range(1, len(tam)):                    # el papel que queda entre las piernas
        if tam[i] >= 30 and (aros or np.nonzero(etq == i)[0].min() > 0.68 * A.shape[0]):
            fuera |= etq == i
    if piernas:
        etq, tam = L._componentes(claro & ~fuera)
        for i in range(1, len(tam)):
            if tam[i] >= 8 and np.nonzero(etq == i)[0].min() > 0.76 * A.shape[0]:
                fuera |= etq == i
    a = np.dstack([A, np.where(fuera, 0, 255)]).astype(np.uint8)
    etq, tam = L._componentes(a[..., 3] > 0)
    for i in range(1, len(tam)):                    # rayas del marco del panel y motas
        ys, xs = np.nonzero(etq == i)
        if min(np.ptp(ys), np.ptp(xs)) <= 5 or tam[i] < 0.02 * max(tam):
            a[etq == i, 3] = 0
    im = Image.fromarray(a, "RGBA")
    return im.crop(im.getbbox())


# las cajas de las láminas, ajustadas para que la figura entre entera (espadas, capas, pies y sombreros)
with open(os.path.join(AQUI, "cajas_combate.json")) as _f:
    for _k, _c in json.load(_f).items():
        VARIOS[_k] = (VARIOS[_k][0],) + tuple(tuple(q) for q in _c)


# las formas de Luffy de las láminas 40 y 41 que se activan con la pulsera: lámina, frente y espalda
LUFFY_NUEVO = {"luffy_vapor": ("ar40_ancianos", (183, 702, 293, 764), (106, 728, 160, 787)),
               "luffy_nube": ("ar41_nube", (6, 2, 102, 86), (110, 2, 200, 86)),
               "luffy_simio": ("ar41_formas", (878, 138, 1040, 262), (1052, 138, 1204, 262))}


def _sin_crema(im):
    """El papel crema que queda encerrado entre brazos, cola y nubes; el pelo, blanco azulado, se queda."""
    a = np.array(im)
    c = a[..., :3].astype(int)
    crema = (c.min(2) > 205) & (c[..., 0] - c[..., 2] > 9) & (c[..., 0] - c[..., 1] < 22) & (a[..., 3] > 0)
    vistos = ~crema
    for z, x in zip(*np.nonzero(crema)):                 # solo las manchas grandes: ojos y dientes se quedan
        if vistos[z, x]:
            continue
        cola, mancha = [(z, x)], []
        vistos[z, x] = True
        while cola:
            j, i = cola.pop()
            mancha.append((j, i))
            for m, n in ((j - 1, i), (j + 1, i), (j, i - 1), (j, i + 1)):
                if 0 <= m < a.shape[0] and 0 <= n < a.shape[1] and not vistos[m, n]:
                    vistos[m, n] = True
                    cola.append((m, n))
        if len(mancha) >= 24:
            a[tuple(zip(*mancha)) + (3,)] = 0
    return Image.fromarray(a, "RGBA")


def _piezas(clave, forma):
    if clave in LUFFY_NUEVO:
        lam, *cajas = LUFFY_NUEVO[clave]
        lam = Image.open(os.path.join(AQUI, "..", "..", "heartgold", "laminas", lam + ".webp")).convert("RGB")
        fr, es = (_sin_crema(arcos._sin_sombra(arcos.recorta(lam, c, 1))) for c in cajas)
        return tuple(recorte.agrandar(im, 48) if im.height < 86 else im for im in (fr, es)) + ({},)
    if clave in arcos.FIGURAS:
        fr, es = (recorte.agrandar(im, 48) if im.height < 78 else im for im in arcos.piezas(clave))
        return fr, es, {}
    if clave == "luffy":
        A = _lamina_luffy()
        fcaja, suelo, ecaja = LU.FORMAS[forma]
        ecaja = {"g4": (15, 519, 205, 598), "g5": (15, 661, 205, 735)}.get(forma, ecaja)   # con la coronilla
        espalda = LU.corta(A, ecaja)
        if forma == "g5":                       # el rótulo de la lámina le corta la coronilla en recto: se redondea
            a = np.array(espalda)
            for z, quita in enumerate((10, 7, 4, 2, 1)):
                xs = np.nonzero(a[z, :, 3])[0]
                a[z, xs.min():xs.min() + quita, 3] = a[z, xs.max() + 1 - quita:xs.max() + 1, 3] = 0
            espalda = Image.fromarray(a, "RGBA")
        return LU.corta(A, fcaja, suelo), espalda, {}
    if clave in COLUBO:
        ruta = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "colubo_combate.webp")
        fr, es = (_corta(ruta, c, clave) for c in COLUBO[clave])
        if clave == "garp":
            fr, es = _sin_tarima(fr), _sin_tarima(es)
        return fr, es, {}
    if clave in HOJAS:
        fr, es = (_corta(os.path.join(TC.REF, "combate_" + clave + ".webp"), c, clave) for c in HOJAS[clave])
        return fr, es, {}
    if clave in VARIOS:
        if VARIOS[clave][0].startswith(_EB):        # las partes sueltas de Buggy y el humo se quedan
            lam = Image.open(VARIOS[clave][0] + ".webp").convert("RGB")
            piezas = [_por_contorno(lam, c, 1) for c in VARIOS[clave][1:]]
            if clave.startswith("buggy"):           # el papel y la sombra del suelo, bajo los pies
                piezas = [_sin_sombra(_sin_papel(im, lam, c, 14, 0.7)) for im, c in zip(piezas, VARIOS[clave][1:])]
                piezas = [_sin_rayas(im) for im in piezas]
            fr, es = (_limpia(im, sombra=False, crema_fuera=False) for im in piezas)
            return fr, es, {}
        if VARIOS[clave][0].startswith(_W7):
            lam = Image.open(VARIOS[clave][0] + ".webp").convert("RGB")
            if clave == "jerry":                    # su cabecera tiene el marco en diagonal
                ImageDraw.Draw(lam).polygon([(350, 0), (431, 0), (388, 212), (350, 212)], fill=(250, 238, 214))
            fr, es = (_anillo_recorte(lam, c, True, 0.0) for c in VARIOS[clave][1:])
            if clave in ("franky", "nero", "jerry", "lucci_leo", "lucci", "wanze", "blueno"):
                fr, es = (_sin_suelo_pardo(_sin_sombra_azul(im)) for im in (fr, es))      # la sombra del suelo
            if clave in ("nero", "jerry", "lucci"):
                fr, es = (_sin_crema_baja(im) for im in (fr, es))
            if clave in ("nero", "jerry", "tbone", "franky"):
                fr, es = (_sin_raya_suelo(im) for im in (fr, es))
            return fr, es, {}
        if VARIOS[clave][0].startswith(_SB):         # papel claro; con blancos propios no se vacían huecos
            lam = Image.open(VARIOS[clave][0] + ".webp").convert("RGB")
            blancos = ("bepo", "urouge", "urouge_big", "kizaru", "sentomaru", "pacifista", "law")
            if clave in ("law", "bepo"):                # gorro y filo blancos: manda el contorno
                fr, es = (_por_contorno(lam, c, 1) for c in VARIOS[clave][1:])
            elif clave == "urouge":           # blanco sobre crema: con la tolerancia justa
                fr, es = (L.recortar(lam, c, None, tolerancia=11, desde_borde=True, huecos=False)
                          for c in VARIOS[clave][1:])
                fr, es = (im.crop(im.getbbox()) for im in (fr, es))
            else:
                fr, es = (_anillo_recorte(lam, c, clave not in blancos, 0.0) for c in VARIOS[clave][1:])
            fr, es = (recorte.agrandar(_sin_sombra_gris(im), 48) for im in (fr, es))
            return fr, es, {}
        if VARIOS[clave][0] == _SPA:                 # papel crema liso
            lam = Image.open(VARIOS[clave][0] + ".webp").convert("RGB")
            fr, es = (_anillo_recorte(lam, c, True, 0.0) for c in VARIOS[clave][1:])
            fr, es = (recorte.agrandar(im, 64) for im in (fr, es))     # con 64 colores no se pierde el azul
            return fr, es, {"muestra": [(190, 40, 48), (72, 98, 140)]}      # la pajarita y el chaleco
        if VARIOS[clave][0].startswith(_TB):         # papel crema liso
            lam = Image.open(VARIOS[clave][0] + ".webp").convert("RGB")
            fr, es = (_anillo_recorte(lam, c, True, 0.0) for c in VARIOS[clave][1:])
            if VARIOS[clave][0].endswith("zombis"):  # la sombra morada del suelo
                fr, es = (_sin_sombra_azul(im) for im in (fr, es))
            return fr, es, {}
        if VARIOS[clave][0] in (_IHF, _IHX):
            lam = Image.open(VARIOS[clave][0] + ".webp").convert("RGB")
            fr, es = (_hielo_recorte(lam, c, clave != "domo") for c in VARIOS[clave][1:])
            return fr, es, {}
        if VARIOS[clave][0] == _PE:
            lam = Image.open(_PE + ".webp").convert("RGB")
            fr, es = (_marina_recorte(lam, c) for c in VARIOS[clave][1:])
            return fr, es, {}
        if VARIOS[clave][0].startswith(_EL):
            lam = Image.open(VARIOS[clave][0] + ".webp").convert("RGB")
            fr, es = (_anillo_recorte(lam, c, True, 0.0) for c in VARIOS[clave][1:])
            if clave in ("fukurou", "spandam", "funkfreed", "chopper_monster"):   # la sombra azul del suelo
                fr, es = (_sin_sombra_azul(im) for im in (fr, es))
            elif VARIOS[clave][0].endswith("zoan"):
                fr, es = (_sin_suelo_pardo(im) for im in (fr, es))
            return fr, es, {}
        if VARIOS[clave][0].startswith((_AN, _OD, _RF, _KZ)):
            lam = Image.open(VARIOS[clave][0] + ".webp").convert("RGB")
            if clave == "bigpan":                   # el pelo toca el cartel de arriba: se tapa el cartel
                d = ImageDraw.Draw(lam)
                for x0, x1 in ((1060, 1143), (1186, 1360), (1428, 1490)):
                    d.rectangle((x0, 336, x1, 351), fill=lam.getpixel((1090, 375)))
                d.rectangle((1060, 336, 1490, 347), fill=lam.getpixel((1090, 375)))
            fr, es = (_anillo_recorte(lam, c, clave in ("porche", "kuzan", "cangrejo", "bigpan"),
                                  0.82 if clave == "cangrejo" else 0.0) for c in VARIOS[clave][1:])
            if clave in ("kuzan", "cangrejo", "porche"):    # fuera la raya de sombra del suelo
                fr, es = (_sin_sombra_azul(im) for im in (fr, es))
            if clave.startswith("chiqi") or clave == "foxy":           # el suelo azul noche del panel
                fr, es = (_sin_suelo_noche(im) for im in (fr, es))
            return fr, es, {}
        if VARIOS[clave][0].startswith((_DR, _AL, _JY, _SK, _NV)):       # pieles blancas: manda el contorno
            lam = Image.open(VARIOS[clave][0] + ".webp").convert("RGB")
            if clave == "chopper_arm":                  # el borde de su panel toca casi el dibujo
                lam.paste((252, 248, 238), (1530, 760, lam.width, lam.height))
            if clave.startswith("amaru"):               # sobre azul noche: manda la luz, no el contorno
                fr, es = (_sobre_oscuro(lam.crop(c)) for c in VARIOS[clave][1:])
                return fr, es, {}
            if VARIOS[clave][0].startswith(_NV):
                fr, es = (_cormoran_recorte(lam, c, clave) for c in VARIOS[clave][1:])
                return fr, es, {}
            if VARIOS[clave][0].startswith(_SK):
                fr, es = (_sin_sombra(_sin_fondo(lam, c, clave in _SK_PIERNAS, clave == "enel", 2 if clave == "kotori" else 1))
                          for c in VARIOS[clave][1:])
                return fr, es, {}
            cajas = [c if clave == "warusagi" else recorte.ajusta_caja(lam, c) for c in VARIOS[clave][1:]]
            piezas = [_por_contorno(lam, c, HUECO_DR.get(clave, 1), clave in PIES_DR + PIES_AL) for c in cajas]
            if VARIOS[clave][0].startswith((_AL, _JY)):    # se quita antes de recortar al contenido
                margen = 18 if clave == "karoo" else 10       # el papel de Karoo es más oscuro y manchado
                desde = 0.76 if clave in BLANCOS_AL else 0  # en los de blanco, solo entre las piernas
                piezas = [_sin_papel(im, lam, c, margen, desde) for im, c in zip(piezas, cajas)]
                if clave == "warusagi":                     # las alas del otro dibujo asoman en el borde
                    piezas = [_la_mayor(im) for im in piezas]
            if clave in PAPEL_DENTRO:
                piezas = [_sin_papel(im, lam, c, 14) for im, c in zip(piezas, cajas)]
            if clave.endswith("_des"):                  # la lámina les pinta sombra en el suelo
                piezas = [_sin_sombra(_la_mayor(im)) for im in piezas]
            fr, es = (_limpia(im, sombra=False, crema_fuera=False) for im in piezas)
            if clave in SOMBRA_AZUL:
                fr, es = _sin_suelo(fr, clave), _sin_suelo(es, clave)
            if clave == "wapol":
                es = _rellena_arriba(es)
            return fr, es, {}
        v = VARIOS[clave][0]
        ruta = v + ".webp" if os.path.isabs(v) or os.sep in v else os.path.join(TC.REF, v + ".webp")
        cajas = VARIOS[clave][1:]
        if VARIOS[clave][0].startswith(_LG) and clave not in FAUNA:
            nuevas = [recorte.ajusta_caja(Image.open(ruta).convert("RGB"), c) for c in cajas]
            if clave in ("dorry", "brogy"):             # encima tienen la barra del rótulo
                nuevas = [(n[0], c[1], n[2], n[3]) for c, n in zip(cajas, nuevas)]
            cajas = nuevas
        fr, es = (_corta(ruta, c, clave) for c in cajas)
        if clave in PAPEL_DENTRO:
            lam = Image.open(ruta).convert("RGB")
            fr, es = (_sin_papel(im, lam, c, 14) for im, c in zip((fr, es), cajas))
            if clave.startswith("sanji"):                   # y las motas claras de entre los pies
                fr, es = (_sin_papel(im, lam, c, 40, 0.75, 6) for im, c in zip((fr, es), cajas))
        if clave in FAUNA:
            fr, es = (_sin_suelo(_sin_matas(im, clave), clave) for im in (fr, es))
        return fr, es, {}
    cfg = TC.PERSONAJES[clave]["formas"][forma]
    if clave in ("lucky", "benn"):
        (nf, cf), (ne, ce) = ((TC.LUCKY_FRENTE, TC.LUCKY_ESPALDA) if clave == "lucky" else
                              (TC.BENN_FRENTE, TC.BENN_ESPALDA))
    else:
        (nf, cf), (ne, ce) = cfg["frente"], cfg["espalda"]
    morado = cfg.get("quitar_morado", False)
    a = _corta(os.path.join(TC.REF, nf + ".webp"), cf, clave, quitar_morado=morado)
    b = _corta(os.path.join(TC.REF, ne + ".webp"), ce, clave, quitar_morado=morado)
    if TC.PERSONAJES[clave].get("espejo_frente"):
        a = a.transpose(Image.FLIP_LEFT_RIGHT)
    return a, b, cfg


# forma -> (escala, columnas del cuerpo en la lámina, cuánto se arriman el humo de la izquierda y el de la derecha)
_ESPALDA_L = {"base": (0.70, None, 0, 0), "g2": (0.63, (46, 137), 14, 14), "g3": (0.55, None, 0, 0),
              "g4": (0.60, (41, 114), 9, 9), "g5": (0.62, (16, 95), 0, 10)}


def _espalda_luffy(pieza, forma):
    """Las cinco espaldas de la lámina, de medio cuerpo. El humo y los brazos entran enteros: los de los
    lados se arriman por detrás del cuerpo en vez de cortarse contra el borde."""
    esc, cuerpo, izda, dcha = _ESPALDA_L[forma]
    a = np.array(pieza).copy()
    raya = (a[..., 3] > 0).sum(axis=1) > 0.97 * a.shape[1]        # la línea del borde del panel
    raya[: a.shape[0] - 4] = False
    if forma == "g2":
        a = a[: int(np.nonzero(raya)[0][0]) if raya.any() else a.shape[0]]
    pieza = Image.fromarray(a, "RGBA")
    if cuerpo:
        x0, x1 = cuerpo
        nuevo = Image.new("RGBA", pieza.size, (0, 0, 0, 0))
        for caja, dx in (((0, 0, x0, pieza.height), izda), ((x1, 0, pieza.width, pieza.height), x1 - dcha)):
            lado = pieza.crop(caja)
            nuevo.paste(lado, (dx, 0), lado)
        centro = pieza.crop((x0, 0, x1, pieza.height))
        nuevo.paste(centro, (x0, 0), centro)
        pieza = nuevo
    pieza = pieza.crop(pieza.getbbox())
    p = L.escalar(pieza, min(esc, LADO / pieza.width))
    lienzo = Image.new("RGBA", (LADO, LADO), (0, 0, 0, 0))
    lienzo.paste(p, ((LADO - p.width) // 2, LADO - p.height - ALZA_LUFFY), p)
    return lienzo


# Los sprites de combate del juego, medidos en sus 493 criaturas: luz media 124, un 13 % de negro,
# colores vivos y manchas de color lisas. Las láminas son más oscuras, apagadas y granuladas.
def _tono(img):
    a = np.array(img).astype(float)
    rgb = a[..., :3]
    lum = rgb.mean(axis=2, keepdims=True)
    sat = rgb.max(axis=2, keepdims=True) - rgb.min(axis=2, keepdims=True)
    vivo = lum + (rgb - lum) * np.where(sat > 14, 1.34, 1.0)
    sube = 255 * (np.clip(vivo, 0, 255) / 255) ** 0.80
    k = np.clip((lum - 26) / 34, 0, 1)                     # la línea negra se queda como está
    a[..., :3] = np.clip(rgb * (1 - k) + sube * k, 0, 255)
    return Image.fromarray(a.round().astype(np.uint8), "RGBA")


def _sin_motas(img):
    """Fuera las motas sueltas y las rayas de suelo que no tocan a la figura."""
    a = np.array(img)
    etiq, _ = L._componentes(a[..., 3] > 0)
    for i in range(1, int(etiq.max()) + 1):
        m = etiq == i
        ys, xs = np.nonzero(m)
        alto, ancho = (np.ptp(ys) + 1, np.ptp(xs) + 1) if len(ys) else (0, 0)
        raya = ancho * 6 < alto or alto * 6 < ancho
        if len(ys) and (len(ys) <= 12 or raya and len(ys) < 0.1 * (a[..., 3] > 0).sum()):
            a[m] = 0
    return Image.fromarray(a, "RGBA")


def _alisar(img, pal):
    """Colores planos: el punto suelto toma el color de sus vecinos si se le parece, y la línea negra
    de dentro pasa a ser la sombra del color que separa. El contorno no se toca."""
    idx = L.indexar(img, pal)
    cols = np.array(pal).astype(float)
    lum = cols.mean(axis=1)
    sombra = [1 + int((((cols - c * 0.52) ** 2).sum(axis=1) + 1e5 * (lum < 34)).argmin()) for c in cols]
    r, v_, b = cols.T
    cara = ((r > 165) & (v_ > 105) & (r > v_ + 12) & (v_ > b + 5)) | (lum > 212)      # piel y blanco del ojo
    for vuelta in range(2):
        g, sale = np.pad(idx, 1), idx.copy()
        filas = np.nonzero(idx.any(axis=1))[0]
        cabeza = filas[0] + 0.42 * (filas[-1] - filas[0])
        for y, x in zip(*np.nonzero(idx)):
            v = g[y:y + 3, x:x + 3]
            if (v == 0).any():
                continue
            if y < cabeza and any(cara[q - 1] for q in v.ravel().tolist()):
                continue                                    # los ojos y la boca, como en la lámina
            c = int(v[1, 1])
            cruz = [int(v[0, 1]), int(v[1, 0]), int(v[1, 2]), int(v[2, 1])]
            todos = v.ravel().tolist()
            if lum[c - 1] < 46 and vuelta == 0:
                claros = [q for q in todos if lum[q - 1] >= 46]
                if len(claros) >= 5 and sum(bool(cara[q - 1]) for q in claros) < 2:
                    sale[y, x] = sombra[max(set(claros), key=claros.count) - 1]
            elif c not in cruz:
                q = max(set(cruz), key=todos.count)
                if todos.count(q) >= 3 and abs(lum[q - 1] - lum[c - 1]) < 42:
                    sale[y, x] = q
        idx = sale
    rgba = np.zeros(idx.shape + (4,), np.uint8)
    m = idx > 0
    rgba[m, :3] = np.array(pal, np.uint8)[idx[m] - 1]
    rgba[m, 3] = 255
    return Image.fromarray(rgba, "RGBA")


def dibujar(clave, forma="base", alto=72):
    """alto = altura del frente en píxeles (los grandes, hasta 76)."""
    if clave in fieras.DEL_JUEGO:           # solo para las hojas de prueba: en el juego van los suyos
        fr = L.colocar(_suelto(clave, "anim_front"), LADO, LADO, abajo=SUELO_FRENTE)
        es = L.colocar(_suelto(clave, "back"), LADO, LADO, abajo=SUELO_ESPALDA)
        return fr, es, L.paleta_croma([fr, fr, es])
    im_fr, im_es, cfg = _piezas(clave, forma)
    if clave in PAPEL_ENTRE_PIES:
        im_fr, im_es = (_sin_papel_bajo(im, PAPEL_ENTRE_PIES[clave]) for im in (im_fr, im_es))
    if "aura" not in cfg and clave != "luffy":
        im_fr, im_es = _sin_raya_suelo(im_fr), _sin_raya_suelo(im_es)
    fr = R.contorno(_encaja(im_fr, LADO - 4, min(alto, LADO - SUELO_FRENTE), SUELO_FRENTE))
    es = R.contorno(_espalda_luffy(im_es, forma) if clave == "luffy" else
                    _encaja(im_es, LADO - 2, LADO - 2, SUELO_ESPALDA))
    if "aura" in cfg:
        fr = R.aura(fr, *cfg["aura"], nivel=cfg["nivel"], semilla=3)
        es = R.aura(es, *cfg["aura"], nivel=cfg["nivel"], semilla=9)
    if "aura" not in cfg:
        fr, es = _sin_motas(fr), _sin_motas(es)
    fr, es = _tono(fr), _tono(es)
    imgs = [fr, fr, es]
    if cfg.get("muestra"):
        m = np.zeros((24, 24 * len(cfg["muestra"]), 4), np.uint8)
        for k, col in enumerate(cfg["muestra"]):
            m[:, 24 * k:24 * k + 24] = list(col) + [255]
        imgs.append(Image.fromarray(m, "RGBA"))
    pal = L.paleta_croma(imgs)
    return _alisar(fr, pal), _alisar(es, pal), pal


def guardar(phg, numero, clave, forma="base", alto=72):
    """Los dos fotogramas de 80x80 (el segundo, respirando 1 px) en male/ y female/."""
    fr, es, pal = dibujar(clave, forma, alto)
    carpeta = os.path.join(phg, "files", "poketool", "pokegra", "pokegra", "%04d" % numero)
    for nombre, img in (("front", fr), ("back", es)):
        suelo = LADO - img.getbbox()[3]                       # filas vacías que ya tiene por debajo
        dos = np.hstack([L.indexar(img, pal),
                         L.indexar(L.colocar(img.crop(img.getbbox()), LADO, LADO, abajo=max(0, suelo - 1),
                                             dx=img.getbbox()[0] + (img.getbbox()[2] - img.getbbox()[0]) // 2 - LADO // 2),
                                   pal)])
        # hay especies del juego de un solo sexo, con la otra carpeta vacía: aquí se llenan las dos,
        # que el personaje puede ser de cualquiera
        rutas = [os.path.join(carpeta, sexo, nombre + ".png") for sexo in ("male", "female")]
        llena = next((r for r in rutas if os.path.exists(r) and os.path.getsize(r)), None)
        for ruta in rutas:
            if llena:
                if ruta != llena and os.path.exists(llena + ".key"):
                    shutil.copyfile(llena + ".key", ruta + ".key")
                # el juego espera 4 bits y 16 colores; con 8 bits el sprite sale deshecho
                im = Image.fromarray(np.ascontiguousarray(dos), "P")
                im.putpalette([v for col in [TRANSP] + list(pal) for v in col])
                im.save(ruta, bits=4)
    return fr, es, pal


if __name__ == "__main__":            # hoja de control: python3 combate_sprites.py salida.png clave:forma ...
    casos = [a.split(":") for a in sys.argv[2:]]
    hoja = Image.new("RGB", (160 * len(casos), 80), (200, 220, 200))
    for k, c in enumerate(casos):
        fr, es, pal = dibujar(c[0], c[1] if len(c) > 1 else "base")
        for j, img in enumerate((fr, es)):
            idx = L.indexar(img, pal)
            rgb = np.array([(200, 220, 200)] + list(pal), np.uint8)[idx]
            hoja.paste(Image.fromarray(rgb), (160 * k + 80 * j, 0))
    hoja.resize((hoja.width * 4, 320), Image.NEAREST).save(sys.argv[1])
