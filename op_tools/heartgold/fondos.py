#!/usr/bin/env python3
"""Fondos de combate (256x192): las zonas que tienen escena de combate en las láminas del usuario usan
esa escena; las demás, el fondo original del juego. 

    python3 fondos.py CARPETA_DE_POKEHEARTGOLD        # los instala
    python3 fondos.py vista SALIDA.png                # solo la vista previa
"""
import math
import os
import random
import re
import struct
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import arcos
import nsbmd
import pantalla
import paralelo

AN, AL = 256, 192
LAMINAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "heartgold", "laminas")


# pinceles que usan el título, los recuerdos y los viajes
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0


def degradado(d, y0, y1, c0, c1, pasos=8, x0=0, x1=AN):
    """Franjas de c0 a c1 con trama ordenada, como los fondos de la consola."""
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0 - 1) * (pasos - 1)
        for x in range(x0, x1):
            k = min(pasos - 1, int(t + BAYER[y % 4, x % 4]))
            d.point((x, y), tuple(int(a + (b - a) * k / (pasos - 1)) for a, b in zip(c0, c1)))


def nube(d, x, y, r, c=(246, 250, 255), s=(206, 224, 246)):
    for dx, dy, k in ((-r, 2, 0.7), (0, -2, 1.0), (r, 1, 0.8), (r * 2 - 3, 3, 0.55)):
        d.ellipse((x + dx - r * k, y + dy - r * k * 0.7 + 2, x + dx + r * k, y + dy + r * k * 0.7 + 2), fill=s)
        d.ellipse((x + dx - r * k, y + dy - r * k * 0.7, x + dx + r * k, y + dy + r * k * 0.6), fill=c)


def molino(d, x, y, al, giro):
    d.polygon((x - 5, y, x - 3, y - al, x + 3, y - al, x + 5, y), fill=(238, 232, 214), outline=(120, 104, 88))
    d.polygon((x - 5, y - al, x, y - al - 6, x + 5, y - al), fill=(168, 80, 56))
    for k in range(4):
        a = giro + k * math.pi / 2
        px, py = x + math.cos(a) * al * 0.8, y - al + math.sin(a) * al * 0.8
        d.line((x, y - al, px, py), fill=(104, 88, 72), width=1)
        qx, qy = math.cos(a + 1.35) * 5, math.sin(a + 1.35) * 5
        d.polygon((x + (px - x) * 0.3, y - al + (py - y + al) * 0.3, px, py, px + qx, py + qy,
                   x + (px - x) * 0.3 + qx, y - al + (py - y + al) * 0.3 + qy), fill=(250, 246, 232),
                  outline=(152, 136, 112))


def casa(d, x, y, an, al, pared, tejado, sombra):
    d.rectangle((x, y - al, x + an, y), fill=pared, outline=(88, 72, 64))
    d.polygon((x - 4, y - al, x + an // 2, y - al - an * 0.42, x + an + 4, y - al), fill=tejado, outline=(104, 48, 32))
    d.line((x + an // 2, y - al - an * 0.42 + 2, x + an, y - al - 1), fill=sombra)
    for vx in range(x + 4, x + an - 5, 10):
        d.rectangle((vx, y - al + 5, vx + 4, y - al + 10), fill=(96, 144, 200), outline=(72, 56, 48))
    d.rectangle((x + an // 2 - 3, y - 8, x + an // 2 + 3, y), fill=(120, 80, 48))


# ---- fondos sacados de las escenas de combate de las láminas del usuario --------------------------
# Cada lámina enseña su escenario en varias escenas, con personajes y marcadores encima. Se toma una
# escena de base y lo tapado se cubre con trozos limpios del mismo escenario.
#   paneles: los recuadros en la lámina             base: el que se usa de fondo
#   parches: (recuadro, trozo (x0, y0, x1, y1), dónde (x, y), en espejo)
#   ventana: (x0, y0, x1, y1) de lo que se aprovecha   suelo: fila desde la que se repite el suelo
#   alargo: cuánto se estira en vertical
ESCENAS = {
    "jardin": dict(lamina="us_combate",            # Villa Syrup
                   paneles=[(1028, 99, 1521, 268), (1028, 280, 1521, 449), (1028, 464, 1521, 633), (1028, 647, 1521, 816)],
                   base=0, ventana=(196, 0, 493, 108), suelo=72, alargo=1.35, banda=(200, 72, 420, 108),
                   parches=[(2, (170, 62, 322, 108), (170, 62), False),
                            (2, (222, 58, 316, 108), (332, 58), False),
                            (0, (294, 30, 336, 58), (336, 30), True),
                            (0, (430, 28, 482, 58), (376, 28), False)]),
    "muelle": dict(lamina="sj_combate",            # el restaurante del mar
                   paneles=[(16, 614, 383, 800), (400, 614, 769, 800), (16, 819, 383, 1006), (400, 819, 769, 1006)],
                   base=0, ventana=(0, 0, 367, 148), suelo=104, alargo=1.25,
                   # los tablones se abren en abanico: a la izquierda del centro van los de la derecha en espejo
                   parches=[(0, (297, 0, 367, 28), (0, 0), True),
                            (0, (65, 42, 119, 74), (248, 42), True),
                            (2, (58, 96, 82, 148), (58, 96), False),
                            (2, (285, 96, 332, 148), (82, 96), True),
                            (2, (174, 96, 212, 148), (129, 96), False),
                            (2, (174, 96, 212, 148), (167, 96), True),
                            (2, (174, 96, 208, 148), (205, 96), False),
                            (2, (285, 96, 332, 148), (238, 96), False),
                            (2, (284, 96, 333, 148), (284, 96), False),
                            (2, (60, 56, 118, 96), (60, 56), False),
                            (2, (60, 56, 116, 96), (118, 56), False),
                            (2, (174, 56, 212, 96), (174, 56), False),
                            (2, (60, 56, 100, 96), (212, 56), True),
                            (2, (60, 56, 108, 96), (252, 56), False)]),
    "cubierta": dict(lamina="zr_combate",          # cubierta de un barco
                     paneles=[(766, 360, 1130, 580), (1149, 360, 1516, 580)],
                     base=0, ventana=(0, 0, 364, 186), suelo=130,
                     parches=[(0, (180, 0, 232, 44), (128, 0), True),       # el cielo bajo los marcadores
                              (0, (180, 0, 232, 44), (76, 0), False),
                              (0, (180, 0, 232, 44), (24, 0), True),
                              (0, (182, 0, 214, 44), (0, 0), False),
                              (0, (180, 0, 232, 44), (232, 0), True),
                              (0, (180, 0, 232, 44), (284, 0), False),
                              (0, (40, 40, 118, 92), (232, 40), False),     # la borda donde estaba el rival
                              (0, (76, 40, 100, 92), (310, 40), True),
                              (0, (40, 82, 116, 92), (118, 82), True),      # y donde pasaba el tajo
                              (0, (40, 82, 82, 92), (194, 82), False),
                              (0, (40, 82, 73, 92), (73, 82), False),
                              (0, (40, 82, 73, 92), (106, 82), True)]
                             + [(0, (242, 108, 362, 136), (x, y), False)
                                for y in (91, 119, 147, 175) for x in (0, 120, 240, 360)]
                             + [(0, (0, 57, 36, 97), (0, 57), False)]),     # el barril, por delante
    "arlong": dict(lamina="nm_combate",            # el parque de Arlong
                   paneles=[(13, 656, 405, 828), (415, 656, 805, 828), (13, 841, 405, 1015), (415, 841, 805, 1015)],
                   base=0, ventana=(74, 0, 386, 123), suelo=108, alargo=1.35,
                   parches=[(0, (310, 0, 386, 52), (74, 0), True),
                            (3, (145, 56, 222, 123), (145, 56), False),
                            (3, (206, 56, 222, 123), (222, 56), False),
                            (3, (160, 56, 222, 123), (238, 56), True),
                            (0, (340, 50, 386, 123), (290, 50), True),
                            (0, (340, 78, 386, 123), (74, 78), True),
                            (3, (140, 78, 165, 123), (120, 78), False)]),
    "puerto": dict(lamina="eb_smoker",             # Loguetown
                   paneles=[(14, 789, 377, 1007), (399, 789, 761, 1007), (1164, 789, 1525, 1007)],
                   base=2, ventana=(130, 20, 361, 164), suelo=128,
                   parches=[(2, (180, 0, 216, 46), (130, 0), True),        # el marcador de arriba
                            (2, (180, 62, 210, 170), (130, 62), True),
                            (2, (214, 52, 252, 130), (250, 52), True),
                            (0, (0, 52, 56, 100), (288, 52), True),
                            (2, (160, 98, 224, 134), (288, 98), False)]),
    "selva": dict(lamina="jy_fauna",               # el claro del bosque de Jaya
                  paneles=[(534, 141, 754, 292)],
                  base=0, ventana=(2, 9, 218, 151), suelo=125, alargo=1.16,
                  # los árboles de la mitad derecha, en espejo; el suelo, con retales de hierba limpia
                  parches=[(0, (2, 9, 112, 58), (110, 9), True)],
                  retales=(54, [(10, 45, 110, 60), (110, 84, 200, 106)])),
    "desierto": dict(lamina="al_fauna",            # Alabasta
                     paneles=[(562, 180, 750, 328), (1332, 180, 1520, 328), (570, 446, 756, 594), (1334, 446, 1520, 594)],
                     base=3, ventana=(0, 0, 186, 146), suelo=96,
                     parches=[(0, (0, 122, 120, 146), (x, y), bool((x // 120 + y // 24) % 2))
                              for y in (48, 72, 96, 120) for x in (0, 120)]),
    "canal": dict(lamina="w7_fondo",               # la ciudad de los canales: el muelle empedrado
                  paneles=[(1193, 117, 1515, 305)],
                  base=0, ventana=(0, 0, 322, 184), suelo=150,
                  parches=[(0, (100, 108, 176, 188), (18, 108), True),      # donde estaban los dos luchadores
                           (0, (134, 66, 200, 138), (214, 66), False)]),
    "cielo": dict(lamina="sk_npcs",                # el patio de nubes de Skypiea
                  paneles=[(845, 567, 1225, 760)],
                  base=0, ventana=(10, 0, 380, 193), suelo=98, alargo=1.2,
                  # fuera el rótulo del turno y lo que sobresale de los combatientes del panel
                  parches=[(0, (76, 0, 150, 27), (3, 0), True), (0, (297, 46, 372, 98), (211, 46), False),
                           (0, (148, 46, 213, 98), (6, 46), True), (0, (158, 46, 186, 98), (68, 46), False),
                           (0, (286, 80, 358, 98), (90, 80), False), (0, (186, 66, 200, 97), (208, 66), False)],
                  retales=(97, [(0, 156, 120, 190), (130, 157, 250, 190), (156, 134, 208, 152)])),
}

# zonas sin escena en las láminas: se quedan con el fondo original del juego
DEL_JUEGO = {
    "GENERAL": ["NEW_BARK", "CELADON"],
    "CAVE_1": ["SAFFRON_SILPH_CO_HQ", "CERULEAN_WEST_HOUSE"],
    "CITY": ["VIOLET", "AZALEA", "FUCHSIA", "SAFFRON", "ROUTE_5"],
    "BUILDING_1": ["ECRUTEAK_DANCE_THEATER", "CERULEAN_GYM", "PALLET_TOWN_OAKS_LAB", "PALLET_TOWN_REDS_HOUSE_1F", "PALLET_TOWN_BLUES_HOUSE_1F",
                   "PALLET_TOWN_REDS_HOUSE_2F", "PALLET_TOWN_BLUES_HOUSE_2F", "VIRIDIAN_NORTHEAST_HOUSE",
                   "VIRIDIAN_TRAINER_HOUSE_1F", "SAFFRON_FIGHTING_DOJO", "CERULEAN_EAST_HOUSE",
                   "VERMILION_CENTRAL_HOUSE", "VERMILION_SOUTH_HOUSE", "VERMILION_FISHING_DUDE_HOUSE",
                   "LAVENDER_SOUTHWEST_HOUSE", "LAVENDER_HOUSE_OF_MEMORIES", "LAVENDER_VOLUNTEER_POKEMON_HOUSE",
                   "FUCHSIA_SAFARI_ZONE_WARDEN_HOUSE", "SAFFRON_MR_PSYCHIC_HOUSE", "FUCHSIA_SOUTHWEST_HOUSE",
                   "FUCHSIA_POKEMART", "FUCHSIA_GYM", "FUCHSIA_PAL_PARK_ENTRANCE", "SAFFRON_COPYCAT_HOUSE_1F",
                   "CELADON_CONDOMINIUMS_1F", "CELADON_CONDOMINIUMS_2F", "SAFFRON_POKEMART", "SAFFRON_COPYCAT_HOUSE_2F",
                   "VERMILION_POKEMART", "CERULEAN_POKEMART", "LAVENDER_POKEMART",
                   "SAFFRON_GYM", "PEWTER_MUSEUM_OF_SCIENCE",
                   "ROUTE_16_HOUSE", "ROUTE_2_HOUSE", "ROUTE_28_HOUSE",
                   "VIRIDIAN_POKEMART", "PEWTER_POKEMART", "CERULEAN_BIKE_MANIAC_HOUSE"],
    "BUILDING_2": ["CELADON_GAME_CORNER"],
    "BATTLE_CASTLE": ["BATTLE_FRONTIER_BATTLE_CASTLE", "VIRIDIAN_ROUTE_1_GATEHOUSE"],
    "MOUNTAIN": ["PALLET", "INDIGO_PLATEAU", "CELADON_GYM", "ROUTE_5_HOUSE"],
    "FOREST": ["VIRIDIAN", "ROUTE_2"],
    "SNOW": ["PEWTER", "SS_AQUA_1F_SOUTHEAST_ROOMS", "PEWTER_NORTHEAST_HOUSE", "PEWTER_SOUTHWEST_HOUSE", "ROUTE_1",
             "PEWTER_GYM"],
}

for _a in arcos.LISTA:                       # los paquetes 28 en adelante: fuera, lo que diga el arco; dentro, su molde
    DEL_JUEGO.setdefault(getattr(_a.mod, "FONDO", "GENERAL"), []).append(_a.hueco["mapa"][4:])
    for _c, _d in _a.interiores.items():
        DEL_JUEGO[getattr(_a.mod, "FONDOS", {}).get(_c, arcos.MOLDES[_d["molde"]][4])].append(_d["hueco"]["mapa"][4:])

# zona -> (sala cuyo hueco ocupa —en esta aventura no hay Alto Mando—, suelo bajo los pies, mapas)
ZONAS = {
    "jardin": ("WILL", "PLAIN", ["ECRUTEAK"]),
    "muelle": ("KOGA", "BUILDING", ["MAHOGANY"]),
    "cubierta": ("BRUNO", "BUILDING", ["CHERRYGROVE", "CELADON_CONDOMINIUMS_3F",
                                      "CERULEAN_NORTH_HOUSE", "ROUTE_3"]),
    "arlong": ("KAREN", "BUILDING", ["CIANWOOD"]),
    "puerto": ("LANCE", "BUILDING", ["GOLDENROD"]),
    "desierto": ("DISTORTION_WORLD", "SAND", ["CERULEAN"]),
    "selva": ("BATTLE_TOWER", "GRASS", ["VERMILION", "ROUTE_4"]),
    "cielo": ("BATTLE_FACTORY", "BUILDING", ["LAVENDER", "LAVENDER_NAME_RATER"]),
    "canal": ("BATTLE_ARCADE", "BUILDING", ["CINNABAR_ISLAND"]),
}
HORAS = [(1.0, 1.0, 1.0), (1.0, 0.84, 0.72), (0.55, 0.62, 0.86)]     # día, tarde, noche


def pinta(zona):
    e = ESCENAS[zona]
    lam = Image.open(os.path.join(LAMINAS, e["lamina"] + ".webp")).convert("RGB")
    ancho, alto = e["paneles"][0][2] - e["paneles"][0][0], e["paneles"][0][3] - e["paneles"][0][1]
    paneles = [lam.crop(c).resize((ancho, alto), Image.BOX) for c in e["paneles"]]
    limpio = paneles[e["base"]].copy()
    for k, trozo, donde, espejo in e["parches"]:
        t = paneles[k].crop(trozo)
        limpio.paste(t.transpose(Image.FLIP_LEFT_RIGHT) if espejo else t, donde)
    if "retales" in e:
        _empedrar(limpio, *e["retales"])
    x0, y0, x1, y1 = e["ventana"]
    im = limpio.crop((x0, y0, x1, y1))
    # hacia abajo, el suelo se repite dándole la vuelta cada vez
    if "banda" in e:                             # un trozo limpio de suelo, puesto en fila y en espejo
        trozo = limpio.crop(e["banda"])
        banda = Image.new("RGB", (x1 - x0, trozo.height))
        for k, x in enumerate(range(0, x1 - x0, trozo.width)):
            banda.paste(trozo.transpose(Image.FLIP_LEFT_RIGHT) if k % 2 else trozo, (x, 0))
    else:
        banda = limpio.crop((x0, e["suelo"], x1, y1))
    escala = AN / (x1 - x0)
    alta = escala * e.get("alargo", 1.0)          # un poco más alta que ancha si la escena es apaisada
    while im.height * alta < AL:
        banda = banda.transpose(Image.FLIP_TOP_BOTTOM)
        junto = Image.new("RGB", (im.width, im.height + banda.height))
        junto.paste(im, (0, 0))
        junto.paste(banda, (0, im.height))
        im = junto
    return im.resize((AN, round(im.height * alta)), Image.LANCZOS).crop((0, 0, AN, AL))


def _empedrar(im, desde, fuentes, semilla=7):
    """Rellena de 'desde' para abajo con retales pequeños, solapados y difuminados, sacados de las
    zonas limpias del propio suelo: sin franjas repetidas."""
    r = random.Random(semilla)
    origen = im.copy()
    an, al = 16, 8
    yy, xx = np.mgrid[0:al, 0:an]
    alfa = np.clip(np.minimum(np.minimum(xx + 1, an - xx) / 5.0, np.minimum(yy + 1, al - yy) / 3.0), 0, 1)
    for y in range(desde - 2, im.height, al - 3):
        for x in range(-6 - r.randrange(6), im.width, an - 5):
            x0, y0, x1, y1 = fuentes[r.randrange(len(fuentes))]
            sx, sy = r.randrange(x0, x1 - an), r.randrange(y0, y1 - al)
            trozo = origen.crop((sx, sy, sx + an, sy + al))
            if r.random() < 0.5:
                trozo = trozo.transpose(Image.FLIP_LEFT_RIGHT)
            borde = alfa.copy()
            if y <= desde:                      # la primera fila se funde con el paisaje de arriba
                borde *= np.clip((np.arange(al) + 1) / 5.0, 0, 1)[:, None]
            im.paste(trozo, (x, y), Image.fromarray((borde * 255).astype(np.uint8)))


def _indices(im):
    """(índices 1..111, paleta): el 0 queda para lo transparente, y los colores de más arriba los
    pisa el combate con los de sus marcadores (los fondos del juego tampoco pasan de 111)."""
    q = im.quantize(111, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    pal = np.array(q.getpalette()[:333], np.uint8).reshape(-1, 3)
    return np.array(q) + 1, pal


def _casillas(idx):
    """1024 casillas de 8x8 a 8 bits: 24 filas de dibujo y las 8 de abajo repitiendo la última."""
    lleno = np.zeros((256, 256), np.uint8)
    lleno[:AL] = idx
    lleno[AL:] = idx[AL - 8:AL].repeat(1, axis=0)[np.arange(256 - AL) % 8]
    lleno[144:152, :8] = lleno[:8, :8]         # la casilla 0 la borra el juego: su copia, bajo el cuadro de texto
    return b"".join(lleno[y:y + 8, x:x + 8].tobytes() for y in range(0, 256, 8) for x in range(0, 256, 8))


def _pantalla(vieja):
    """Mitad izquierda, las casillas en orden; mitad derecha, su espejo (se ve al entrar)."""
    izq = [r * 32 + c for r in range(32) for c in range(32)]
    der = [(r * 32 + 31 - c) | 0x400 for r in range(32) for c in range(32)]
    for mitad, sitio, espejo in ((izq, 0, 0), (der, 31, 0x400)):
        mitad[576 + sitio] = 577 | espejo
        mitad[sitio] = 576 | espejo
    d = bytearray(pantalla.abre(vieja))
    struct.pack_into("<2048H", d, 36, *(izq + der))
    return pantalla.lz10(bytes(d))


def _paleta(vieja, pal, tinte):
    d = bytearray(vieja)
    ini = d.index(b"TTLP") + 24
    colores = [(0, 0, 0)] + [tuple(c) for c in pal]
    colores[0] = colores[1]
    for i, c in enumerate(colores):
        r, g, b = (min(255, int(v * t)) >> 3 for v, t in zip(c, tinte))
        struct.pack_into("<H", d, ini + 2 * i, r | g << 5 | b << 10)
    return bytes(d)


def instalar(phg):
    ruta = os.path.join(phg, "files", "a", "0", "0", "7")
    miembros, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    miembros = [bytes(x) for x in miembros]
    miembros[2] = _pantalla(miembros[2])
    numero = _fondos_del_juego(phg)
    for (zona, (sala, _suelo, _mapas)), (idx, pal) in zip(ZONAS.items(), paralelo.mapa(lambda z: _indices(pinta(z)), ZONAS, 1)):
        fondo = numero["BATTLE_BG_" + sala]
        miembros[3 + fondo] = pantalla.lz10(pantalla.abre(miembros[3 + fondo])[:48] + _casillas(idx))
        for hora in range(3):
            miembros[176 + 3 * fondo + hora] = _paleta(miembros[176 + 3 * fondo + hora], pal, HORAS[hora])
    open(ruta, "wb").write(nsbmd.narc_escribir(miembros, fnt))

    ruta = os.path.join(phg, "src", "data", "map_headers.h")
    with open(ruta) as f:
        c = f.read()
    reparto = [(sala, mapas) for sala, _suelo, mapas in ZONAS.values()] + list(DEL_JUEGO.items())
    for fondo, mapas in reparto:
        for mapa in mapas:
            i = c.index("[MAP_%s] = {" % mapa)
            j = c.index(".battleBg = ", i)
            k = c.index(",", j)
            c = c[:j] + ".battleBg = BATTLE_BG_" + fondo + c[k:]
    with open(ruta, "w") as f:
        f.write(c)
    ruta = os.path.join(phg, "src", "battle", "battle_setup.c")     # en la nieve, hasta las matas son nieve
    with open(ruta) as f:
        c = f.read()
    a = "    if (MetatileBehavior_IsTallGrass(behavior) || MetatileBehavior_IsVeryTallGrass(behavior)) {\n"
    assert c.count(a) == 1
    # y en las escenas de las láminas manda el suelo de la escena, haya hierba o no
    propios = " || ".join("battleBg == BATTLE_BG_%s" % sala for sala, _suelo, _mapas in ZONAS.values())
    c = c.replace(a, "    if (battleBg == BATTLE_BG_SNOW) {\n        return TERRAIN_SNOW;\n    }\n"
                  "    if (%s) {\n        return _020FC4C0[battleBg];\n    }\n" % propios + a)
    # los huecos prestados cambian también de suelo: el suyo no arranca fuera de su sala
    for sala, suelo in [z[:2] for z in ZONAS.values()] + [("BATTLE_CASTLE", "BUILDING")]:
        viejo = "[BATTLE_BG_%s] = TERRAIN_%s," % (sala, sala)
        assert viejo in c, viejo
        c = c.replace(viejo, "[BATTLE_BG_%s] = TERRAIN_%s," % (sala, suelo))
    # el cabo helado de la Cala del Temporal: su escena es la de nieve del juego, no la de la cala
    if '#include "constants/maps.h"' not in c:
        c = c.replace('#include "', '#include "constants/maps.h"\n#include "', 1)
    a = "    setup->battleBg = MapHeader_GetBattleBg(fieldSystem->location->mapId);\n"
    assert c.count(a) == 1
    c = c.replace(a, a + "    if (fieldSystem->location->mapId == MAP_INDIGO_PLATEAU && fieldSystem->location->x >= 148\n"
                  "        && fieldSystem->location->y <= 112) {\n        setup->battleBg = BATTLE_BG_SNOW;\n    }\n")
    with open(ruta, "w") as f:
        f.write(c)
    print("fondos de combate: %d escenas de las láminas" % len(ZONAS))


def _fondos_del_juego(phg):
    with open(os.path.join(phg, "include", "constants", "battle.h")) as f:
        c = f.read()
    ini = c.index("BATTLE_BG_GENERAL")
    nombres = re.findall(r"BATTLE_BG_[A-Z0-9_]+", c[ini:c.index("}", ini)])
    return {n: i for i, n in enumerate(dict.fromkeys(nombres))}


if __name__ == "__main__":
    if sys.argv[1] == "vista":
        hoja = Image.new("RGB", (AN * 3 + 4, (AL + 2) * ((len(ZONAS) + 2) // 3)), "black")
        for k, zona in enumerate(ZONAS):
            idx, pal = _indices(pinta(zona))
            hoja.paste(Image.fromarray(pal[idx - 1]), ((k % 3) * (AN + 2), (k // 3) * (AL + 2)))
        hoja.save(sys.argv[2])
    else:
        instalar(sys.argv[1])
