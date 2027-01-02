#!/usr/bin/env python3
"""Construye los mapas de One-Piecemon dentro del código de HeartGold.

Cada mapa es una rejilla de texto (una letra por casilla) más una lista de edificios del
propio juego. Con eso se genera el modelo 3D con las texturas originales del exterior
(files/a/0/4/4, juego de texturas 2), las colisiones, las alturas y la matriz.

    python3 mapas.py CARPETA_DE_POKEHEARTGOLD
"""
import os
import re
import struct
from collections import Counter
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import barcos3d
import bordes
import objetos3d
import nsbmd
import fieras
import gente                                # cierra las casillas que ocupan los gigantes
import oceano
import texturas_op
from islas import ISLAS, MUNDOS, EDIFICIOS_DE_AREA, TEXTURAS_DE_AREA

TOPE_DE_TEXTURAS = 66000       # con más, se pisan otros gráficos (se ven rayas)
LAND_ORIGINALES = 676        # miembros del NARC de mapas del juego sin tocar
ARBOL_Z = -40.8
SUELO = 16.0
MAR = 12.0
MAX_LADO = 3                 # rectángulos de suelo pequeños: si no, la DS tapa trozos de árbol


def partes(x):
    p, b, m, h = struct.unpack_from("<4I", x, 0)
    off = 16
    if struct.unpack_from("<H", x, 16)[0] == 0x1234:
        off = 20 + struct.unpack_from("<H", x, 18)[0]
    return x[off + p + b:off + p + b + m]


def materiales(lands, nombres):
    """Busca en los mapas del juego el material que usa cada textura."""
    u16, u32 = nsbmd.u16, nsbmd.u32

    def dic(d, o):
        n = d[o + 1]
        ref = o + u16(d, o + 6)
        elem, nom = u16(d, ref), ref + u16(d, ref + 2)
        return [(d[nom + 16 * i:nom + 16 * i + 16].rstrip(b"\0").decode("latin1"),
                 d[ref + 4 + elem * i:ref + 4 + elem * (i + 1)]) for i in range(n)]

    hallados, base = {}, None
    for x in lands:
        d = partes(x)
        s = u32(d, 16)
        m = s + u32(dic(d, s + 8)[0][1], 0)
        if base is None:
            base = (d[m + 20:m + 64], d[m + 64:m + u32(d, m + 4)])
        mat = m + u32(d, m + 8)
        lista = [(n, mat + u32(v, 0)) for n, v in dic(d, mat + 4)]

        def asigna(o):
            r = {}
            for n, v in dic(d, o):
                io, num = u16(v, 0), v[2]
                for k in range(num):
                    r[d[mat + io + k]] = n
            return r

        tx, pl = asigna(mat + u16(d, mat)), asigna(mat + u16(d, mat + 2))
        for i, (nom, o) in enumerate(lista):
            t = tx.get(i)
            if t in nombres and t not in hallados:
                hallados[t] = dict(mat=nom, tex=t, plt=pl[i], bloque=d[o:o + u16(d, o + 2)])
        if len(hallados) == len(nombres):
            break
    falta = set(nombres) - set(hallados)
    assert not falta, "texturas sin material: %s" % falta
    return hallados, base


# ------------------------------------------------------------------ geometría
class Lienzo:
    def __init__(self):
        self.caras = {}
        self.casillas = {}

    def cara(self, tex, vertices):
        self.caras.setdefault(tex, []).append(vertices)

    def suelo(self, tex, tx, ty, y=SUELO, tam=32):
        """Casilla plana; (tx,ty) en casillas locales 0..31. tam = lado de la textura."""
        self.casillas.setdefault((tex, y, tam), set()).add((tx, ty))

    def fundir(self):
        """Une casillas iguales vecinas en rectángulos (la textura se repite sola)."""
        for (tex, y, tam), quedan in self.casillas.items():
            quedan = set(quedan)
            for ty in range(32):
                for tx in range(32):
                    if (tx, ty) not in quedan:
                        continue
                    w = 1
                    while w < MAX_LADO and (tx + w, ty) in quedan:
                        w += 1
                    h = 1
                    while h < MAX_LADO and all((tx + i, ty + h) in quedan for i in range(w)):
                        h += 1
                    quedan -= {(tx + i, ty + j) for i in range(w) for j in range(h)}
                    x0, z0, x1, z1 = -256 + 16 * tx, -256 + 16 * ty, -256 + 16 * (tx + w), -256 + 16 * (ty + h)
                    s0, t0 = (16 * tx) % tam, (16 * ty) % tam
                    s1, t1 = s0 + 16 * w, t0 + 16 * h
                    self.cara(tex, [((x0, y, z0), (s0, t0)), ((x0, y, z1), (s0, t1)),
                                    ((x1, y, z1), (s1, t1)), ((x1, y, z0), (s1, t0))])
        self.casillas = {}

    def mata(self, tex, cx, cz, ancho, alto, caida, base=SUELO, uv=None):
        """Cartel inclinado hacia la cámara (árbol, roca, valla), centrado en (cx,cz) de mundo."""
        s0, t0, s1, t1 = uv or (0, 0, ancho, alto)
        x0, x1 = cx - ancho / 2, cx + ancho / 2
        v = [((x0, base, cz), (s0, t1)), ((x1, base, cz), (s1, t1)),
             ((x1, base + alto, cz - caida), (s1, t0)), ((x0, base + alto, cz - caida), (s0, t0))]
        self.cara(tex, v)


# letra -> (textura del suelo, bloqueada)
TERRENO = {
    ".": ("grass01gs", False),
    ",": ("grass02", False),
    ":": ("road01", False),       # camino de tierra
    "#": ("roadkk_01", False),    # empedrado de la plaza
    "a": ("beach01", False),      # arena
    "=": ("bridge_c", False),     # tablas del muelle
    "~": ("sea_un", False),       # mar abierto: se navega (comportamiento AGUA)
    "f": ("grass01gs", False),    # flores
    "F": ("grass01gs", False),
    "T": ("grass01gs", True),     # árbol (se dibuja en bloques de 2x2)
    "t": ("grass01gs", True),     # resto del árbol
    "v": ("grass01gs", True),     # valla horizontal
    "R": ("sea_un", True),        # roca en el mar
    "r": ("grass01gs", True),     # roca en tierra
    "B": ("grass01gs", True),     # hueco de edificio
    "b": ("road01", True),
    "M": ("cliffkn", True),       # montaña
    "h": ("grass01gs", False),    # hierba alta
    "H": ("grass02", True),       # huerto
    "d": ("bridge_c", False),     # cubierta de barco
    "D": ("a_tablas", False),     # cubierta del barco de Alvida
    "o": ("op_rocaroja", False),  # saliente de roca roja por el que se camina
    "Q": ("op_rocaroja", True),   # acantilado rojo
    "q": ("op_rocaroja", True),   # acantilado rojo, segundo escalón
    "n": ("op_nieve", False),     # nieve
    "p": ("op_nievep", False),    # senda pisada en la nieve
    "i": ("op_hielo", False),     # hielo que se pisa
    "I": ("op_hielo", True),      # río helado: hay que ir por el puente
    "z": ("op_nieve", False),     # matas nevadas: salen enemigos
    "u": ("op_nieve", True),      # repecho nevado
    "W": ("op_nieve", True),      # acantilado nevado
    "w": ("op_nieve", True),      # acantilado nevado, segundo escalón
    "s": ("op_arena", False),     # arena del desierto
    "c": ("op_arenap", False),    # camino apisonado
    "l": ("op_losa", False),      # empedrado de las ciudades del desierto
    "Z": ("op_arena", False),     # matojos secos: salen enemigos
    "A": ("sea_un", True),        # agua de río y canales: no se navega
    "X": ("op_cimaar", True),     # murete de arenisca
    "Y": ("op_cimaar", True),     # muralla
    "y": ("op_cimaar", True),     # muralla alta
    "N": ("cliffkn", True),       # meseta del desierto
}
ALTOS = "TtMQqWwXYyNB"         # casillas cuyo dibujo sube lo bastante como para tapar un barco
AGUA = 0x0015                  # TILE_BEHAVIOR_WATER_SEA, sin bloquear: solo entra la balsa
ORILLA_DEL_MUNDO = 12          # casillas cerradas en el borde del mundo, para no ver el vacío
TAM = {"grass02": 16, "flower01": 16, "flower02": 16, "egrass": 16}


def adornos(lz, lista, ox, oz):
    """Piezas sueltas de un mapa en casillas del mapa entero; (ox, oz) = origen del trozo."""
    def mundo(x, z):
        return -256 + 16 * (x - ox), -256 + 16 * (z - oz)

    for a in lista:
        tipo, tex = a[0], a[1]
        za = a[6] if tipo in ("pared", "muro", "techo", "falda") else a[3]      # fila que decide el trozo
        if not (ox <= a[2] < ox + 32 and oz < za <= oz + 32):
            continue
        if tipo == "mata":                       # (x, z, ancho, alto, caída, altura de la base)
            x, z, ancho, alto, caida, base, uv = a[2:]
            cx, cz = mundo(x, z)
            lz.mata(tex, cx, cz, ancho, alto, caida, base=base, uv=uv)
        elif tipo == "cubo":                     # (x, z, alto): tapa y cara sur de una casilla
            x, z, alto = a[2:]
            x0, z0 = mundo(x, z)
            y = SUELO + alto
            lz.cara(tex, [((x0 + 1, y, z0 + 2), (0, 0)), ((x0 + 1, y, z0 + 15), (0, 16)),
                          ((x0 + 15, y, z0 + 15), (16, 16)), ((x0 + 15, y, z0 + 2), (16, 0))])
            lz.cara(tex, [((x0 + 1, SUELO, z0 + 15), (0, 16)), ((x0 + 15, SUELO, z0 + 15), (16, 16)),
                          ((x0 + 15, y, z0 + 15), (16, 0)), ((x0 + 1, y, z0 + 15), (0, 0))])
        elif tipo == "pared":                    # (x0, x1, y abajo, y arriba, z): cara que mira al sur
            xa, xb, y0, y1, z = a[2:]
            wa, wz = mundo(xa, z)
            wb = mundo(xb, z)[0]
            s0, s1 = 0, 16 * (xb - xa)
            lz.cara(tex, [((wa, y0, wz), (s0, 16)), ((wb, y0, wz), (s1, 16)), ((wb, y1, wz), (s1, 0)),
                          ((wa, y1, wz), (s0, 0))])
        elif tipo == "falda":                    # (x0, x1, y agua, y borde, z borde, casillas que avanza)
            xa, xb, y0, y1, z, avance = a[2:]
            wa, wz = mundo(xa, z)
            wb = mundo(xb, z)[0]
            s0 = (16 * xa) % 32
            s1, pie = s0 + 16 * (xb - xa), wz + 16 * avance
            lz.cara(tex, [((wa, y0, pie), (s0, 32)), ((wb, y0, pie), (s1, 32)), ((wb, y1, wz), (s1, 0)),
                          ((wa, y1, wz), (s0, 0))])
        elif tipo == "muro":                     # (x0, x1, y abajo, y arriba, z, tapa): la textura se repite
            xa, xb, y0, y1, z, tapa = a[2:]
            wa, wz = mundo(xa, z)
            wb = mundo(xb, z)[0]
            s1, t1 = round(16 * (xb - xa)), y1 - y0
            lz.cara(tex, [((wa, y0, wz), (0, t1)), ((wb, y0, wz), (s1, t1)), ((wb, y1, wz), (s1, 0)),
                          ((wa, y1, wz), (0, 0))])
            if tapa:
                lz.cara("op_muro", [((wa, y1, wz - tapa), (0, 0)), ((wa, y1, wz), (0, tapa)),
                                    ((wb, y1, wz), (s1, tapa)), ((wb, y1, wz - tapa), (s1, 0))])
        elif tipo == "techo":                    # (x0, x1, y alero, y cumbrera, z alero, z cumbrera)
            xa, xb, y0, y1, za, zb = a[2:]
            wa, wza = mundo(xa, za)
            wb = mundo(xb, za)[0]
            wzb = mundo(xa, zb)[1]
            s1, t1 = round(16 * (xb - xa)), round(16 * (za - zb))
            lz.cara(tex, [((wa, y0, wza), (0, t1)), ((wb, y0, wza), (s1, t1)), ((wb, y1, wzb), (s1, 0)),
                          ((wa, y1, wzb), (0, 0))])
        elif tipo == "lado":                     # (x, z0, z1, y abajo, y arriba): costado de un edificio
            x, z0, z1, y0, y1 = a[2:]
            wx, w0 = mundo(x, z0)
            w1 = mundo(x, z1)[1]
            largo, h = round(abs(w1 - w0)), y1 - y0
            for wa, wb in ((w0, w1), (w1, w0)):          # se ve desde cualquiera de los dos lados
                lz.cara(tex, [((wx, y0, wa), (0, h)), ((wx, y0, wb), (largo, h)),
                              ((wx, y1, wb), (largo, 0)), ((wx, y1, wa), (0, 0))])
        elif tipo == "losa":                     # (x, z, ancho, fondo) sobre el suelo, sin estirar
            x, z, an, fo = a[2:6]
            x0, z0 = mundo(x, z)
            y = a[6] if len(a) > 6 else SUELO + 0.3
            s1, t1 = (a[7], a[7]) if len(a) > 7 else (16 * an, 16 * fo)      # con lado: la textura entera
            x1, z1 = x0 + round(16 * an), z0 + round(16 * fo)
            lz.cara(tex, [((x0, y, z0), (0, 0)), ((x0, y, z1), (0, t1)), ((x1, y, z1), (s1, t1)), ((x1, y, z0), (s1, 0))])
        elif tipo == "piso":                     # (x, z, ancho, fondo) sobre el suelo
            x, z, an, fo = a[2:]
            x0, z0 = mundo(x, z)
            y = SUELO + 0.4
            lz.cara(tex, [((x0, y, z0), (0, 0)), ((x0, y, z0 + 16 * fo), (0, 32)),
                          ((x0 + 16 * an, y, z0 + 16 * fo), (32, 32)), ((x0 + 16 * an, y, z0), (32, 0))])


ALTO_ROCA = {"N": 34.0, "M": 34.0, "Q": 40.0, "q": 66.0, "u": 28.0, "W": 44.0, "w": 66.0, "X": 27.0, "Y": 40.0, "y": 62.0}
# letra de acantilado -> (textura de arriba, textura de la pared)
ROCAS = {"N": ("cliffkn", "op_paredar"), "M": ("cliffkn", "wall01_g"), "Q": ("op_rocaroja", "op_paredroja"), "q": ("op_rocaroja", "op_paredroja"),
         "u": ("op_nieve", "op_pnieve"), "W": ("op_nieve", "op_pnieve"), "w": ("op_nieve", "op_pnieve"),
         "X": ("op_cimaar", "op_paredar"), "Y": ("op_cimaar", "op_paredar"), "y": ("op_cimaar", "op_paredar")}


def _costados(lz, rejilla, mar, lados=None):
    """Las paredes de los lados de un acantilado (la cámara las ve de refilón): sin ellas queda una raja
    negra. Se juntan las casillas seguidas de una misma columna en una sola cara."""
    def alto(tx, ty):
        c = rejilla[ty][tx] if 0 <= tx < 32 else lados[tx > 0][ty]
        return ALTO_ROCA.get(c, mar if c in "~R=" else SUELO)

    for tx in range(32):
        for lado in (-1, 1):
            if not 0 <= tx + lado < 32 and not lados:
                continue
            ty = 0
            while ty < 32:
                c = rejilla[ty][tx]
                y, base = ALTO_ROCA.get(c), alto(tx + lado, ty)
                if y is None or base >= y:
                    ty += 1
                    continue
                fin = ty + 1
                while (fin < 32 and fin - ty < 8 and ALTO_ROCA.get(rejilla[fin][tx]) == y
                       and alto(tx + lado, fin) == base):
                    fin += 1
                x = -256 + 16 * tx + (16 if lado > 0 else 0)
                z0, z1 = -256 + 16 * ty, -256 + 16 * fin
                if lado > 0:                                    # el orden da la cara hacia fuera
                    z0, z1 = z1, z0
                largo, h = abs(z1 - z0), y - base
                lz.cara(ROCAS[c][1], [((x, base, z0), (0, h)), ((x, base, z1), (largo, h)),
                                      ((x, y, z1), (largo, 0)), ((x, y, z0), (0, 0))])
                ty = fin


def _muelle(lz, rejilla, tx, ty, mar, debajo, lados):
    """Canto del muelle como en los puertos del juego (textura bridge_a): viga con las cabezas
    de los pilotes en los lados que dan al agua, costado de madera al sur y norays."""
    agua = "~R"
    x0, z0 = -256 + 16 * tx, -256 + 16 * ty
    z1, y, v = z0 + 16, SUELO + 0.4, (16 * ty) % 32
    oeste = (rejilla[ty][tx - 1] if tx > 0 else lados[0][ty] if lados else "=") in agua
    este = (rejilla[ty][tx + 1] if tx < 31 else lados[1][ty] if lados else "=") in agua
    abajo = rejilla[ty + 1][tx] if ty + 1 < 32 else (debajo[tx] if debajo else "=")
    for hay, xa, xb, ua, ub in ((oeste, x0 - 2, x0 + 7, 24, 15), (este, x0 + 9, x0 + 18, 15, 24)):
        if hay:
            lz.cara("bridge_a", [((xa, y, z0), (ua, v)), ((xa, y, z1), (ua, v + 16)),
                                 ((xb, y, z1), (ub, v + 16)), ((xb, y, z0), (ub, v))])
    if abajo in agua:
        lz.cara("bridge_a", [((x0, mar, z1), (32, 0)), ((x0 + 16, mar, z1), (32, 16)),
                             ((x0 + 16, y, z1), (24, 16)), ((x0, y, z1), (24, 0))])
        lz.cara("bridge_a", [((x0, y, z1 - 6), (15, 0)), ((x0, y, z1 + 1), (22, 0)),
                             ((x0 + 16, y, z1 + 1), (22, 16)), ((x0 + 16, y, z1 - 6), (15, 16))])
    # norays en las esquinas y cada tres casillas del canto
    for hay, px in ((oeste, x0 + 2), (este, x0 + 14)):
        if hay and (ty % 3 == 0 or abajo in agua):
            lz.mata("fence_b", px, z0 + 13, 8, 13, 5, uv=(8, 0, 16, 16))


def geometria(rejilla, mar=MAR, orilla=True, extras=(), origen=(0, 0), debajo=None, lados=None, bordes_de=None, encima=None):
    """rejilla: 32 cadenas de 32 letras -> (Lienzo, permisos)"""
    lz = Lienzo()
    permisos = [0] * 1024
    for ty, fila in enumerate(rejilla):
        for tx, c in enumerate(fila):
            tex, bloq = TERRENO[c]
            cx, cz = -256 + 16 * tx + 8, -256 + 16 * ty + 8
            if c == "~" or c == "R":
                lz.suelo(tex, tx, ty, y=mar)
                arriba = rejilla[ty - 1][tx] if ty else encima[tx] if encima else "~"
                if orilla and arriba in "#lBDdiIHb":                         # orilla: baja hasta el agua con espuma
                    x0, z0 = -256 + 16 * tx, -256 + 16 * ty
                    s0 = (16 * tx) % 32
                    # agua también bajo el borde de tierra: por lo transparente de la espuma
                    # se veía el vacío (una raya negra en la orilla)
                    if ty:
                        lz.suelo(tex, tx, ty - 1, y=mar)
                    lz.cara("swave_p", [((x0, SUELO, z0), (s0, 0)), ((x0, mar, z0 + 6), (s0, 16)),
                                        ((x0 + 16, mar, z0 + 6), (s0 + 16, 16)), ((x0 + 16, SUELO, z0), (s0 + 16, 0))])
            elif c == "=":
                lz.suelo("sea_un", tx, ty, y=mar)
                lz.suelo(tex, tx, ty)
                _muelle(lz, rejilla, tx, ty, mar, debajo, lados)
            elif c in ROCAS:
                y = ALTO_ROCA[c]
                cima, pared = ROCAS[c]
                lz.suelo(cima, tx, ty, y=y)
                sur = rejilla[ty + 1][tx] if ty + 1 < 32 else (debajo[tx] if debajo else c)
                base = ALTO_ROCA.get(sur, mar if sur in "~R=" else SUELO)
                if base < y:                                   # pared hasta lo que haya delante
                    z, x0 = -256 + 16 * (ty + 1), -256 + 16 * tx
                    s0, alto = (16 * tx) % 32, y - base
                    lz.cara(pared, [((x0, base, z), (s0, alto)), ((x0 + 16, base, z), (s0 + 16, alto)),
                                             ((x0 + 16, y, z), (s0 + 16, 0)), ((x0, y, z), (s0, 0))])
            elif c == "o":
                lz.suelo(tex, tx, ty)
                if (rejilla[ty + 1][tx] if ty + 1 < 32 else (debajo or "o" * 32)[tx]) in "~R=":
                    z, x0 = -256 + 16 * (ty + 1), -256 + 16 * tx
                    s0 = (16 * tx) % 32
                    lz.cara("op_paredroja", [((x0, mar, z), (s0, SUELO - mar)), ((x0 + 16, mar, z), (s0 + 16, SUELO - mar)),
                                             ((x0 + 16, SUELO, z), (s0 + 16, 0)), ((x0, SUELO, z), (s0, 0))])
            else:
                lz.suelo(tex, tx, ty, tam=TAM.get(tex, 32))
                if orilla and ty == 31 and debajo and debajo[tx] in "~R" and c in "#lBDdiIHb":   # la orilla del trozo de abajo
                    lz.suelo("sea_un", tx, ty, y=mar)
            if c == "f":
                lz.suelo("flower01", tx, ty, y=17.0, tam=16)
            elif c == "F":
                lz.suelo("flower02", tx, ty, y=17.0, tam=16)
            elif c == "h":
                lz.mata("egrass", cx, cz + 4, 16, 14, 8)
            elif c == "z":
                lz.mata("op_mnieve", cx, cz + 4, 16, 14, 8)
            elif c == "Z":
                lz.mata("op_matojo", cx, cz + 4, 16, 14, 8)
            elif c == "v":
                lz.mata("fence_b", cx, cz + 6, 16, 16, 11, uv=(8, 0, 24, 16))
            elif c == "R":
                lz.mata("sea_rock", cx, cz + 8, 32, 26, 18, base=MAR, uv=(0, 0, 32, 32))
            elif c == "r":
                lz.mata("rock01", cx, cz + 8, 24, 22, 14, uv=(0, 0, 32, 32))
            elif c == "H":
                lz.mata("egrass_u", cx, cz + 5, 16, 12, 6)
            if bloq:
                permisos[32 * ty + tx] = 0x8000
            elif c in "hzZ":
                permisos[32 * ty + tx] = 0x0002                 # hierba alta: salen enemigos salvajes
            elif c == "~":
                permisos[32 * ty + tx] = AGUA
    _costados(lz, rejilla, mar, lados)
    if bordes_de:
        bordes_de(lz)
    # un segundo suelo debajo, a grandes trozos: entre casillas la DS deja puntos sin pintar
    for ty in range(0, 32, 4):
        for tx in range(0, 32, 4):
            bloque = "".join(f[tx:tx + 4] for f in rejilla[ty:ty + 4])
            if not set(bloque) & set("~R=A"):
                tex = Counter(TERRENO[c][0] for c in bloque).most_common(1)[0][0]
                x0, z0, tam = -256 + 16 * tx, -256 + 16 * ty, 64
                lz.cara(tex, [((x, SUELO - 1, z), (x - x0, z - z0)) for x, z in
                              ((x0, z0), (x0, z0 + tam), (x0 + tam, z0 + tam), (x0 + tam, z0))])
    lz.fundir()                 # el suelo va antes que los árboles en la lista de dibujo
    # árboles, de atrás hacia delante
    for ty, fila in enumerate(rejilla):
        for tx, c in enumerate(fila):
            if c == "T":
                lz.mata("tree01gs", -256 + 16 * tx + 16, -256 + 16 * ty + 28, 64, 50, abs(ARBOL_Z) * 0.8,
                        uv=(0, 0, 64, 64))
    adornos(lz, extras, *origen)
    return lz, permisos


def alargar(destino, partes, cuantos):
    """Las islas nuevas añaden miembros al final de un archivo de listas."""
    ruta = os.path.join(destino, "files", "a", "0", *partes)
    datos, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    while len(datos) < cuantos:
        datos.append(datos[2])
    with open(ruta, "wb") as f:
        f.write(nsbmd.narc_escribir(datos, fnt))


def areas_nuevas(destino):
    """Las áreas del East Blue: qué edificios y qué texturas carga cada una."""
    n = max(EDIFICIOS_DE_AREA) + 1
    alargar(destino, "43", max(EDIFICIOS_DE_AREA.values()) + 1)
    alargar(destino, "70", max(EDIFICIOS_DE_AREA.values()) + 1)
    alargar(destino, "44", max(TEXTURAS_DE_AREA.values()) + 1)
    alargar(destino, "42", n)
    ruta = os.path.join(destino, "files", "a", "0", "4", "2")
    datos, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    for a in EDIFICIOS_DE_AREA:
        datos[a] = struct.pack("<HHHBB", EDIFICIOS_DE_AREA[a], TEXTURAS_DE_AREA[a], 0, 1, 1)
    with open(ruta, "wb") as f:
        f.write(nsbmd.narc_escribir(datos, fnt))


def anadir_edificios(destino, juego, modelos, solo=False):
    """El exterior solo carga los modelos de su lista (files/a/0/4/3): añade los que faltan (con
    'solo', la lista queda únicamente con los nuestros)."""
    ruta = os.path.join(destino, "files", "a", "0", "4", "3")
    listas, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    d = listas[juego]
    ids = [] if solo else list(struct.unpack_from("<%dH" % struct.unpack_from("<H", d, 0)[0], d, 2))
    ids += [m for m in modelos if m not in ids]
    listas[juego] = struct.pack("<%dH" % (len(ids) + 1), len(ids), *ids)
    with open(ruta, "wb") as f:
        f.write(nsbmd.narc_escribir(listas, fnt))


def texturas_de_edificios(destino, juego, solo=False):
    """Los edificios del exterior toman sus texturas de un paquete común (files/a/0/7/0), no del
    modelo: junta en él las de todos los modelos de la lista."""
    base = os.path.join(destino, "files", "a", "0")
    listas, _ = nsbmd.narc_leer(open(os.path.join(base, "4", "3"), "rb").read())
    d = listas[juego]
    ids = struct.unpack_from("<%dH" % struct.unpack_from("<H", d, 0)[0], d, 2)
    modelos, _ = nsbmd.narc_leer(open(os.path.join(base, "4", "0"), "rb").read())
    ruta = os.path.join(base, "7", "0")
    paquetes, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    tex, plt = nsbmd.texturas(paquetes[juego], nsbmd.u32(paquetes[juego], 16))
    if solo:
        tex, plt = {}, {}
    for m in ids:
        x = modelos[m]
        if nsbmd.u16(x, 14) < 2:
            continue
        t, p = nsbmd.texturas(x, nsbmd.u32(x, 20))
        for n, v in t.items():
            tex.setdefault(n, v)
        for n, v in p.items():
            plt.setdefault(n, v)
    paquetes[juego] = nsbmd.btx_escribir(tex, plt)
    with open(ruta, "wb") as f:
        f.write(nsbmd.narc_escribir(paquetes, fnt))
    print("texturas de edificios: %d (%d bytes)" % (len(tex), len(paquetes[juego])))


def aligerar_texturas(ruta, trozos, juego, todas, primeras=()):
    """La memoria de texturas de la DS es poca: el juego de texturas de cada mundo se queda solo
    con las texturas y paletas que nombran sus trozos de mapa (ningún otro mapa lo usa ya). Salen
    del paquete completo 'todas' (las del exterior de Johto más las nuestras)."""
    paquetes, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    tex, plt = nsbmd.texturas(todas, nsbmd.u32(todas, 16))
    todo = b"".join(trozos)
    usada = lambda n: n.encode() + b"\0" * (16 - len(n)) in todo
    tex = {n: v for n, v in tex.items() if usada(n)}
    plt = {n: v for n, v in plt.items() if usada(n)}
    palabras = list(dict.fromkeys(p for _, p in primeras))
    primeras = [t for t, _ in primeras]
    assert set(primeras) <= set(tex) and set(palabras) <= set(plt), (primeras, palabras)
    bytes_tex = sum(len(v[2]) for v in tex.values())
    assert bytes_tex <= TOPE_DE_TEXTURAS, "no caben las texturas: %d bytes" % bytes_tex
    paquetes[juego] = nsbmd.btx_escribir(tex, plt, list(primeras), palabras)
    with open(ruta, "wb") as f:
        f.write(nsbmd.narc_escribir(paquetes, fnt))
    print("texturas del exterior %d: %d (%d bytes)" % (juego, len(tex), bytes_tex))


# el cielo (juego de área 9): el mar es de nubes y las ruinas, de oro
NUBE = ((142, 180, 236), (255, 255, 255))           # del tono más oscuro del agua al más claro
ORO = ((112, 72, 24), (255, 236, 138))
SUELO_NUBE = ((196, 210, 236), (255, 255, 255))     # la tierra de nube, con algo de relieve
CIELO_SUELO = {"sea_un": NUBE, "op_losa": ORO, "op_nieve": SUELO_NUBE}
CIELO_EDIFICIOS = (155, 156, 158, 160)              # las ruinas de Shandora


def tenir(ruta, juego, colores):
    """Cambia las paletas de un paquete de texturas: cada color pasa a la rampa (oscuro, claro) según
    su luminosidad. 'colores' va por nombre de textura o de paleta (sin el sufijo "_pl")."""
    paquetes, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    tex, plt = nsbmd.texturas(paquetes[juego], nsbmd.u32(paquetes[juego], 16))
    hechas = 0
    for nombre, (bandera, datos) in plt.items():
        rampa = colores.get(nombre) or colores.get(nombre[:-3] if nombre.endswith("_pl") else nombre)
        if not rampa:
            continue
        v = struct.unpack("<%dH" % (len(datos) // 2), datos)
        luz = [(c & 31) * 3 + ((c >> 5) & 31) * 6 + ((c >> 10) & 31) for c in v]
        lo, hi = min(luz), max(max(luz), min(luz) + 1)
        nuevos = []
        for c, l in zip(v, luz):
            k = (l - lo) / (hi - lo)
            r, g, b = (int(round((a + (z - a) * k) / 8.23)) for a, z in zip(*rampa))
            nuevos.append(r | g << 5 | b << 10 | (c & 0x8000))
        plt[nombre] = (bandera, struct.pack("<%dH" % len(nuevos), *nuevos))
        hechas += 1
    assert hechas, ("nada que teñir", sorted(plt))
    paquetes[juego] = nsbmd.btx_escribir(tex, plt)
    with open(ruta, "wb") as f:
        f.write(nsbmd.narc_escribir(paquetes, fnt))
    print("paletas del cielo: %d" % hechas)


def paletas_de_modelos(destino, ids):
    """Los nombres de las paletas que traen unos modelos de edificio."""
    modelos, _ = nsbmd.narc_leer(open(os.path.join(destino, "files", "a", "0", "4", "0"), "rb").read())
    nombres = set()
    for m in ids:
        nombres |= set(nsbmd.texturas(modelos[m], nsbmd.u32(modelos[m], 20))[1])
    return nombres


def usar_matriz(destino, mapa, matriz, area):
    """Apunta la cabecera del mapa a nuestra matriz (src/data/map_headers.h)."""
    ruta = os.path.join(destino, "src", "data", "map_headers.h")
    s = open(ruta).read()
    i = s.index("[%s] = {" % mapa)
    j = s.index("}", i)
    bloque = re.sub(r"(\.matrixId = )NARC_map_matrix_\w+_bin", r"\1NARC_map_matrix_%s_bin" % matriz, s[i:j])
    bloque = re.sub(r"(\.areaDataBank = )\d+", r"\g<1>%d" % area, bloque)   # exterior con nuestras texturas
    open(ruta, "w").write(s[:i] + bloque + s[j:])


def construir_mundo(destino, mundo, lands, mats, info, nodos, ruta_tex, todas):
    ancho_m, alto_m = mundo["ancho"], mundo["alto"]
    es_mar = mundo["matriz"] == oceano.MATRIZ

    def cerrar_borde(permisos, x, y):
        """Cierra las casillas del trozo (x, y) del mundo que quedan junto al borde."""
        for tz in range(32):
            for tx in range(32):
                gx, gz = 32 * x + tx, 32 * y + tz
                if (min(gx, gz) < ORILLA_DEL_MUNDO or gx >= 32 * ancho_m - ORILLA_DEL_MUNDO
                        or gz >= 32 * alto_m - ORILLA_DEL_MUNDO):
                    permisos[32 * tz + tx] = 0x8000

    def trozo_de_tierra(nombre, lz, permisos, edif):
        # el juego desplaza la textura de los ocho primeros materiales de cada trozo (así se
        # mueve el mar): el mar va el primero y, detrás, rellenos sin superficie hasta ocho,
        # para que el suelo y los dibujos se queden quietos
        nada = [[((-256, 0, -256), (0, 0))] * 4]
        grupos = [dict(mats[t], caras=c) for t, c in lz.caras.items() if t == "sea_un"]
        grupos += [dict(mats["fence_b"], mat="m_relleno%d" % k, caras=nada) for k in range(8 - len(grupos))]
        grupos += [dict(mats[t], caras=c) for t, c in lz.caras.items() if t != "sea_un"]
        mdl = nsbmd.modelo(nombre, grupos, info, nodos)
        assert len(mdl) <= 60000, "trozo demasiado grande: %d bytes en %s" % (len(mdl), nombre)
        lands.append(nsbmd.land_data(permisos, edif, mdl, nsbmd.bdhc_plano(SUELO)))
        return len(lands) - 1

    # todas las casillas del mundo: las islas y lo que hay en alta mar
    filas, de_isla = {}, {}
    for isla in mundo["islas"]:
        rejilla = fieras.sembrar(isla["clave"], isla["rejilla"])
        assert len(rejilla) == 32 * isla["alto"] and all(len(f) == 32 * isla["ancho"] for f in rejilla), isla["nombre"]
        for cy in range(isla["alto"]):
            for cx in range(isla["ancho"]):
                c = isla["cx"] + cx, isla["cz"] + cy
                assert c not in de_isla, "dos islas en el mismo trozo: %s" % (c,)
                de_isla[c] = isla
                filas[c] = [f[32 * cx:32 * cx + 32] for f in rejilla[32 * cy:32 * cy + 32]]
    parados = set()
    if es_mar:
        alta = oceano.preparar(mundo["islas"])
        filas.update(alta["trozos"])
        parados = {c for _, tipo, x, z in alta["vida"] if tipo in ("pesca", "suministros") for c in oceano.casco(x, z)}
    liso = ["~" * 32] * 32
    filas = bordes.praderas(filas, de_isla)
    trozo = lambda x, y: filas.get((x, y), liso)
    casilla = lambda gx, gz: trozo(gx // 32, gz // 32)[gz % 32][gx % 32]

    def levantar(x, y, mar, orilla, extras, origen):
        """El suelo y los permisos del trozo (x, y), casando con los de alrededor."""
        columna = lambda gx: "".join(casilla(gx, 32 * y + k) for k in range(32))
        lz, permisos = geometria(trozo(x, y), mar=mar, orilla=orilla, lados=(columna(32 * x - 1), columna(32 * x + 32)),
                                 extras=extras, origen=origen, debajo=trozo(x, y + 1)[0], encima=trozo(x, y - 1)[31],
                                 bordes_de=lambda lz: bordes.poner(lz, casilla, 32 * x, 32 * y, SUELO, mar, orilla))
        # el barco no entra donde lo taparía algo alto que tiene justo delante (árboles,
        # montañas, murallas, casas): esas casillas de agua quedan cerradas
        for tz in range(32):
            for tx in range(32):
                if trozo(x, y)[tz][tx] == "~" and any(casilla(32 * x + tx, 32 * y + tz + d) in ALTOS for d in (1, 2)):
                    permisos[32 * tz + tx] = 0x8000
        return lz, permisos

    celdas, tierra = {}, {}                        # (x, y) -> trozo del juego; área -> sus trozos
    for isla in mundo["islas"]:
        n = 0
        for cy in range(isla["alto"]):
            for cx in range(isla["ancho"]):
                x, y = isla["cx"] + cx, isla["cz"] + cy
                lz, permisos = levantar(x, y, isla.get("mar", MAR), isla.get("orilla", True),
                                        [a for a in isla.get("adornos", ()) if a[1] not in texturas_op.SIN_EQUIVALENTE],
                                        (32 * cx, 32 * cy))
                for bx, bz in isla.get("bloqueos", ()):
                    if 32 * cx <= bx < 32 * cx + 32 and 32 * cy <= bz < 32 * cy + 32:
                        permisos[32 * (bz - 32 * cy) + bx - 32 * cx] = 0x8000
                for px, pz in isla["puertas"].values():        # casillas que disparan la entrada
                    if 32 * cx <= px < 32 * cx + 32 and 32 * cy <= pz < 32 * cy + 32:
                        permisos[32 * (pz - 32 * cy) + px - 32 * cx] = 0x8069
                cerrar_borde(permisos, x, y)
                # edificios de este trozo: (modelo, casilla x, casilla y) en coordenadas del mapa
                edif = [(mid, -256 + 16 * (bx - 32 * cx), h[0] if h else SUELO, -256 + 16 * (by - 32 * cy), *h[1:])
                        for mid, bx, by, *h in isla["edificios"]
                        if 32 * cx <= bx < 32 * cx + 32 and 32 * cy <= by < 32 * cy + 32]
                assert len(edif) <= objetos3d.POR_TROZO, "%s: %d objetos en un trozo" % (isla["clave"], len(edif))
                celdas[x, y] = trozo_de_tierra("op_%s%d" % (isla["clave"], n), lz, permisos, edif)
                tierra.setdefault(isla["area"], []).append(celdas[x, y])
                n += 1
        print("isla %-10s %d trozos" % (isla["nombre"], n))

    # lo que queda es alta mar; cada trozo es de la isla que dice la carta
    duenas = alta["duenas"] if es_mar else {}
    mares, cabeceras, indices = {}, [], []
    for y in range(alto_m):
        for x in range(ancho_m):
            duena = duenas.get((x, y), mundo["islas"][0])
            cabeceras.append(duena["mapa"])
            if (x, y) not in celdas:
                lz, permisos = levantar(x, y, MAR, True, (), (0, 0))
                cerrar_borde(permisos, x, y)
                for bx, bz in parados:                         # los barcos parados ocupan su sitio
                    if (bx // 32, bz // 32) == (x, y):
                        permisos[32 * (bz % 32) + bx % 32] = 0x8000
                clave = struct.pack("<1024H", *permisos), repr(sorted(lz.caras.items()))
                if clave not in mares:
                    mares[clave] = trozo_de_tierra("op_mar%d" % len(mares), lz, permisos, [])
                celdas[x, y] = mares[clave]
            indices.append(celdas[x, y])
    print("alta mar: %d trozos distintos" % len(mares))

    # el juego cambia de texturas en alta mar, al pasar de un trozo a otro: nada de lo que se ve en
    # ese momento puede ser propio de una isla
    en_mar = b"".join(lands[k] for k in mares.values())
    if es_mar:                          # y van en todas las islas, se usen o no en mar abierto
        en_mar += b"".join(n.encode().ljust(16, b"\0") for c in oceano.COMUNES for n in (c, mats[c]["plt"]))
    comunes = [n for n in oceano.COMUNES if n.encode() + b"\0" * (16 - len(n)) in en_mar]
    if es_mar:
        propias = {n for n in mats if n not in comunes}
        liso_ = {k: not any(n.encode() + b"\0" * (16 - len(n)) in lands[k] for n in propias)
                 and not struct.unpack_from("<I", lands[k], 4)[0] for k in set(indices)}
        for (x, y), d in duenas.items():
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    v = duenas.get((x + dx, y + dy))
                    assert not v or v["area"] == d["area"] or liso_[celdas[x, y]], \
                        "se ve %s al cambiar a %s en %s" % (d["clave"], v["clave"], (x, y))

    for area in sorted(tierra):
        aligerar_texturas(ruta_tex, [lands[k] for k in tierra[area]] + [en_mar], TEXTURAS_DE_AREA[area], todas,
                          [(n, mats[n]["plt"]) for n in comunes])
        if area == 9:
            tenir(ruta_tex, TEXTURAS_DE_AREA[9], CIELO_SUELO)

    nombre = b"op_mundo"
    matriz = struct.pack("<5B", ancho_m, alto_m, 1, 0, len(nombre)) + nombre
    matriz += struct.pack("<%dH" % len(cabeceras), *cabeceras)
    matriz += struct.pack("<%dH" % len(indices), *indices)
    with open(os.path.join(destino, "files", "fielddata", "mapmatrix", "map_matrix",
                           mundo["matriz"] + ".bin"), "wb") as f:
        f.write(matriz)


def construir(destino):
    ruta = os.path.join(destino, "files", "a", "0", "6", "5")
    lands, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    lands = lands[:LAND_ORIGINALES]
    usadas = {"grass01gs", "grass02", "road01", "roadkk_01", "beach01", "bridge_c", "bridge_a", "sea_un", "flower01",
              "flower02", "tree01gs", "fence_b", "sea_rock", "swave_p", "rock01", "cliffkn", "wall01_g", "egrass", "egrass_u"} | bordes.USADAS
    mats, (info, nodos) = materiales(lands, usadas)
    texturas_op.cargar_juego(destino)
    mats.update(texturas_op.materiales(mats["fence_b"]))
    ruta_tex = os.path.join(destino, "files", "a", "0", "4", "4")
    paquetes, fnt_tex = nsbmd.narc_leer(open(ruta_tex, "rb").read())
    paquetes[2] = texturas_op.anadir(paquetes[2])
    with open(ruta_tex, "wb") as f:
        f.write(nsbmd.narc_escribir(paquetes, fnt_tex))

    with open(ruta_tex, "rb") as f:
        todas = nsbmd.narc_leer(f.read())[0][2]
    laminas = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "heartgold", "laminas")
    naves = barcos3d.anadir_modelos(destino, laminas, info, nodos, mats["fence_b"]["bloque"])
    assert not {e[0] for isla in ISLAS for e in isla["edificios"]} & set(barcos3d.HUECOS + objetos3d.HUECOS), \
        "hueco prestado en uso"
    objetos3d.poner(ISLAS, objetos3d.anadir_modelos(destino))
    barcos3d.dibujar_enteros(destino, barcos3d.HUECOS + objetos3d.HUECOS)
    objetos3d.poner(ISLAS, {"a_molino": (naves["molino"][0][0], 1.0)})     # los molinos, también en 3D
    for isla in ISLAS:                             # los barcos amarrados: casco y velas, a ras de agua
        for nombre, x, z, _ in isla.get("barcos", ()):
            piezas, escala = naves[nombre]
            mx, mz = isla["marco"]
            isla["edificios"] = isla["edificios"] + [(m, x + mx + 0.5, z + mz + 0.5, isla.get("mar", MAR), escala)
                                                     for m in piezas]
    areas_nuevas(destino)
    for area in sorted({i["area"] for i in ISLAS}):
        suyas = [i for i in ISLAS if i["area"] == area]
        juego = EDIFICIOS_DE_AREA[area]
        solo = True       # la memoria de texturas es poca: solo nuestros edificios
        anadir_edificios(destino, juego, sorted({e[0] for isla in suyas for e in isla["edificios"]}), solo)
        texturas_de_edificios(destino, juego, solo)
        if area == 9:
            tenir(os.path.join(destino, "files", "a", "0", "7", "0"), juego,
                  {n: ORO for n in paletas_de_modelos(destino, CIELO_EDIFICIOS)})
    for mundo in MUNDOS:
        for isla in mundo["islas"]:
            usar_matriz(destino, isla["mapa_nombre"], mundo["matriz"], isla["area"])
        construir_mundo(destino, mundo, lands, mats, info, nodos, ruta_tex, todas)
    # la partida nueva empieza en la misma casilla de Villa Foosha, ya dentro del mundo
    ruta_inicio = os.path.join(destino, "src", "location_backup.c")
    foosha = ISLAS[0]
    codigo = open(ruta_inicio).read()
    codigo, a = re.subn(r"\.x = \d+, // 23 [^\n]*", ".x = %d, // 23 en el plano" % (23 + foosha["desfase"]), codigo)
    codigo, b = re.subn(r"\.y = \d+, // 16 [^\n]*", ".y = %d, // 16 en el plano" % (16 + foosha["desfase_z"]), codigo)
    assert a == 1 and b == 1, "no encuentro la casilla de partida"
    open(ruta_inicio, "w").write(codigo)

    with open(ruta, "wb") as f:
        f.write(nsbmd.narc_escribir(lands, fnt))


if __name__ == "__main__":
    construir(sys.argv[1])
