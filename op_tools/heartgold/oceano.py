"""La carta del océano: un solo mar continuo en el que están todas las islas a las que se llega
navegando. Las medidas van en trozos de 32x32 casillas.

Tres franjas, de norte a sur: el East Blue, la primera mitad de la Grand Line y el Nuevo Mundo,
separadas por la muralla de roca roja. Del East Blue a la Grand Line solo se pasa por el canal del
Monte Remolino. Los arrecifes parten cada franja en zonas; cada uno tiene un paso que vigila una
patrulla hasta que se gana la bandera que toca (PASOS).

Ningún aviso ni escena al cruzar: el juego cambia de isla (gente, música, tiempo, texturas) en
alta mar, donde solo se ven piezas comunes a todas (COMUNES). Ver heartgold/oceano_op.c.
"""
import math
import random

import arcos

ANCHO, ALTO = 62, 63                 # en casillas x 16 píxeles, todo cabe en 32768
MATRIZ = "map_matrix_0010"

# isla -> trozo de su esquina noroeste (con el marco de mar que lleva alrededor)
CARTA = {
    # East Blue
    "foosha": (1, 2), "alvida": (2, 8), "shells": (8, 5),
    "orange": (15, 2), "syrup": (16, 7), "cucharon": (22, 3),
    "conomi": (29, 2), "loguetown": (34, 7), "reverse": (47, 9),
    # Grand Line
    "cabos": (47, 13), "whiskey": (40, 15), "little": (33, 14),
    "drum": (25, 14), "alabasta": (16, 14),
    "jaya": (15, 21), "cormoran": (22, 22),
    "anillo": (31, 21), "duermevela": (38, 22), "temporal": (45, 21),
    "azud": (54, 29), "sentencia": (46, 30),
    "carambano": (37, 29), "penumbra": (29, 30), "coral": (22, 29),
    "manglares": (5, 29),
}
# la muralla de roca roja: filas enteras, y el macizo del Monte Remolino (rectángulos en casillas)
CARTA.update({a.clave: a.carta for a in arcos.LISTA})
MURALLA = [(-40, 12 * 32 + 4, ANCHO * 32 + 40, 13 * 32 - 4),
           (46 * 32 + 8, 9 * 32 + 6, 52 * 32 - 8, 15 * 32 + 3),
           (-40, 44 * 32 + 4, 59 * 32 + 4, 45 * 32 - 4),            # la segunda muralla, con el paso al
           (60 * 32 - 4, 44 * 32 + 4, ANCHO * 32 + 40, 45 * 32 - 4)]  # Nuevo Mundo en su punta este
MEDIO_PASO = 3                       # el paso mide 7 casillas
# arrecifes verticales (trozo x, desde z, hasta z, trozo z del paso, bandera que lo abre) y
# horizontales (trozo z, desde x, hasta x, trozo x del paso, bandera); sin bandera, siempre abierto
VERTICALES = [(13, 0, 12, 4, 2), (27, 0, 12, 5, 5), (40, 0, 12, 9, 7),
              (39, 13, 20, 16, 8), (31, 13, 20, 16, 9), (23, 13, 20, 17, 10), (14, 13, 20, 16, 11),
              (21, 20, 28, 24, 13), (29, 20, 28, 24, 14), (37, 20, 28, 24, 15), (44, 20, 28, 24, 16), (52, 20, 28, 24, 18),
              (53, 28, 36, 32, 20), (44, 28, 36, 32, 23), (36, 28, 36, 32, 25), (28, 28, 36, 32, 27), (20, 28, 36, 32, 28)]
HORIZONTALES = [(20, 0, ANCHO, 3, None), (28, 0, ANCHO, 57, None), (36, 0, ANCHO, 2, 30)]


def _jefe(arco):
    """La última bandera de un arco (o None, paso tapiado, mientras no esté hecho)."""
    k = [n for n, j in enumerate(arcos.JEFES) if arcos.POR_CLAVE[j[1]].num == arco]
    return 31 + k[-1] if k else CERRADO


CERRADO = -1                         # el arrecife no tiene paso
# del Paraíso a la segunda muralla, de oeste a este; y el Nuevo Mundo, primero hacia el oeste y luego de vuelta
VERTICALES += [(13, 37, 44, 40, _jefe(28)), (25, 37, 44, 40, _jefe(29)), (37, 37, 44, 40, _jefe(30)), (49, 37, 44, 40, _jefe(31)),
               (50, 45, 53, 48, _jefe(33)), (40, 45, 53, 48, _jefe(34)), (29, 45, 53, 48, _jefe(35)), (17, 45, 53, 48, _jefe(36)),
               (13, 54, ALTO, 58, _jefe(38)), (25, 54, ALTO, 58, _jefe(39)), (38, 54, ALTO, 58, _jefe(40)),
               (50, 54, ALTO, 58, _jefe(41))]
HORIZONTALES += [(44, 59, 60, 59, _jefe(32)), (53, 0, ANCHO, 3, _jefe(37))]

# lo que se dibuja en alta mar: va al principio de las texturas de todas las islas
COMUNES = ("sea_un", "fence_b", "swave_p", "sea_rock", "beach01", "grass01gs", "tree01gs", "rock01", "egrass",
           "op_rocaroja", "op_paredroja", "swave_un", "beach01_r", "grass01_a", "beach_sub", "op_onieve", "op_oarena")


def _onda(t, semilla, alto=3):
    """Un vaivén suave que se repite cada cuatro trozos (así se reaprovechan los dibujos)."""
    t = 2 * math.pi * t / 128
    return alto * (0.6 * math.sin(4 * t + semilla) + 0.4 * math.sin(9 * t + 2.7 * semilla))


def pasos():
    """Los pasos entre arrecifes: [(casilla x, casilla z, "v" o "h", bandera)]"""
    v = [(32 * x + 16, 32 * p + 16, "v", b) for x, _, _, p, b in VERTICALES]
    return [p for p in v + [(32 * p + 16, 32 * z + 16, "h", b) for z, _, _, p, b in HORIZONTALES] if p[3] != CERRADO]


def _roca(x, z):
    for n, (x0, z0, x1, z1) in enumerate(MURALLA):
        if not (x0 - 4 <= x <= x1 + 4 and z0 - 4 <= z <= z1 + 4):
            continue
        dentro = min(x - x0 - _onda(z, n + 1), x1 - x - _onda(z, n + 4), z - z0 - _onda(x, n + 2), z1 - z - _onda(x, n + 7))
        if dentro >= 9:
            return "q"
        if dentro >= 0:
            return "Q"
    return None


def _prolonga(z0, z1):
    """Cada arrecife vertical sigue hasta tocar la muralla o el arrecife que cruza por arriba y por
    abajo: si se queda corto, por la rendija se pasa sin bandera (lo vigila recorrido.py)."""
    return 32 * z0 - (0 if any(h == z0 for h, *_ in HORIZONTALES) else 17), 32 * z1 + 17


def _arrecife(x, z, entero=True):
    for xt, z0, z1, paso, k in VERTICALES:
        centro = 32 * xt + 16
        arriba, abajo = _prolonga(z0, z1) if entero else (32 * z0, 32 * z1)
        if arriba <= z < abajo and abs(x - centro) < 8:
            lejos = abs(z - (32 * paso + 16)) if k != CERRADO else 99
            d = x - centro - round(_onda(z, xt) * min(1, lejos / 14))
            if lejos > MEDIO_PASO and abs(d) <= 1 + (lejos < 7):
                return "R" if (x + z) % 2 == 0 else "A"
    for zt, x0, x1, paso, k in HORIZONTALES:
        centro = 32 * zt + 16
        if 32 * x0 <= x < 32 * x1 and abs(z - centro) < 8:
            lejos = abs(x - (32 * paso + 16)) if k != CERRADO else 99
            d = z - centro - round(_onda(x, zt) * min(1, lejos / 14))
            if lejos > MEDIO_PASO and abs(d) <= 1 + (lejos < 7):
                return "R" if (x + z) % 2 == 0 else "A"
    return None


def _escollos(azar):
    """Unas rocas sueltas, siempre en el centro del trozo."""
    g = [["~"] * 32 for _ in range(32)]
    for _ in range(azar.randint(3, 7)):
        g[azar.randint(4, 27)][azar.randint(4, 27)] = "R"
    return g


def _islote(azar, rx, rz, arboles, matas):
    """Un islote con su playa, sus árboles y, a veces, hierba alta."""
    g = [["~"] * 32 for _ in range(32)]
    cx, cz, s = 15.5 + azar.uniform(-2, 2), 15.5 + azar.uniform(-2, 2), azar.random() * 9
    for z in range(3, 29):
        for x in range(3, 29):
            a = math.atan2(z - cz, x - cx)
            r = math.hypot((x - cx) / rx, (z - cz) / rz) + 0.12 * math.sin(3 * a + s)
            if r < 1:
                g[z][x] = "a" if r > 0.66 else "."
    huecos = [(x, z) for z in range(4, 27, 2) for x in range(4, 27, 2)
              if all(g[z + j][x + i] == "." for j in (0, 1) for i in (0, 1))]
    azar.shuffle(huecos)
    for x, z in huecos[:arboles]:
        g[z][x], g[z][x + 1], g[z + 1][x], g[z + 1][x + 1] = "Tttt"
    for x, z in huecos[arboles:arboles + matas]:
        g[z][x] = g[z][x + 1] = g[z + 1][x] = g[z + 1][x + 1] = "h"
    for _ in range(4):
        x, z = azar.randint(3, 28), azar.randint(3, 28)
        if all(g[z + j][x + i] == "~" for j in (-1, 0, 1) for i in (-1, 0, 1)):
            g[z][x] = "R"
    return g


def _coleccion():
    """Los dibujos de alta mar: unos pocos, repartidos por todo el océano."""
    azar = random.Random(20)
    filas = lambda g: ["".join(f) for f in g]
    return ([filas(_escollos(azar)) for _ in range(14)],
            [filas(_islote(azar, azar.uniform(4.5, 7), azar.uniform(3.5, 5.5), azar.randint(1, 3), 0)) for _ in range(12)]
            + [filas(_islote(azar, azar.uniform(9, 11), azar.uniform(8, 10), azar.randint(5, 9), azar.randint(4, 7)))
               for _ in range(9)])


def _islotes(libres):
    """Islotes y escollos en alta mar: {trozo: [filas]}"""
    azar = random.Random(7)
    escollos, islotes = _coleccion()
    out = {}
    for c in sorted(libres):
        suerte = azar.random()
        if suerte < 0.42:
            out[c] = azar.choice(escollos)
        elif suerte < 0.74:
            out[c] = azar.choice(islotes)
    return out


def trozos(ocupados):
    """Los trozos de mar con algo dentro: {(x, z): 32 filas}. El resto es mar liso."""
    out, libres = {}, set()
    for cz in range(ALTO):
        for cx in range(ANCHO):
            if (cx, cz) in ocupados:
                continue
            filas = []
            for z in range(32 * cz, 32 * cz + 32):
                filas.append("".join(_roca(x, z) or _arrecife(x, z) or "~" for x in range(32 * cx, 32 * cx + 32)))
            lleno = set("".join(filas)) != {"~"}
            if lleno:
                out[cx, cz] = filas
            if lleno and any(_roca(x, z) or _arrecife(x, z, False) for z in range(32 * cz, 32 * cz + 32)
                             for x in range(32 * cx, 32 * cx + 32)):
                continue
            if 0 < cx < ANCHO - 1 and 0 < cz < ALTO - 1:
                libres.add((cx, cz))
    for c, g in _islotes(libres).items():
        out.setdefault(c, g)                   # donde acaba un arrecife no cabe además un islote
    return out


def franja(z):
    return 0 if z <= 12 else 1 if z <= 44 else 2


def zona(x, z):
    """La zona (entre arrecifes) de un trozo, para que cada trozo de mar sea de una isla de su zona."""
    n = franja(z)
    filas = [h for h, *_ in HORIZONTALES if h <= z]
    cols = [v for v, z0, z1, *_ in VERTICALES if z0 <= z < z1 and v <= x]
    return n, len(filas), len(cols)


def duenas(islas):
    """De qué isla es cada trozo del mar: la más cercana, mejor si está en la misma zona."""
    out = {}
    for z in range(ALTO):
        for x in range(ANCHO):
            def lejos(i):
                dx = max(i["cx"] - x, 0, x - i["cx"] - i["ancho"] + 1)
                dz = max(i["cz"] - z, 0, z - i["cz"] - i["alto"] + 1)
                if not dx and not dz:
                    return -1, 0
                suya = zona(i["cx"] + i["ancho"] // 2, i["cz"] + i["alto"] // 2)
                castigo = 0 if zona(x, z) == suya else 100 if franja(z) == suya[0] else 1000
                return castigo + max(dx, dz), dx + dz
            out[x, z] = min(islas, key=lejos)
    return out


# ------------------------------------------------------------------ quién navega por alta mar
# islas con tantos muñecos que solo cabe un tipo de barco en la memoria de vídeo
LLENAS = {"little", "azud", "alabasta", "manglares"} | {a.clave for a in arcos.LISTA if getattr(a.mod, "LLENA", False)}


def vida(islas, ocupados, lleno, de_quien):
    """Barcos en mar abierto: [(clave de la isla dueña, tipo, x, z)], en el centro de trozos lisos y
    separados entre sí. tipo: "pesca", "suministros" (cura a la banda) o "pirata"
    (combate); y "naufrago", que no es un barco: está en un islote y regala algo."""
    azar = random.Random(11)
    puestos, out = [], []
    for n, isla in enumerate(islas):
        libres = [c for c, d in de_quien.items() if d is isla and c not in ocupados and c not in lleno
                  and 0 < c[0] < ANCHO - 1 and 0 < c[1] < ALTO - 1]
        cerca = lambda c: max(isla["cx"] - c[0], c[0] - isla["cx"] - isla["ancho"] + 1,
                              isla["cz"] - c[1], c[1] - isla["cz"] - isla["alto"] + 1)
        for tipo in (("pirata",) if isla["clave"] in LLENAS else ("pesca",) if isla["clave"] in ("foosha", "cabos") else
                     ("pirata", "suministros") if n % 3 == 1 else ("pirata", "pesca")):
            opciones = sorted(c for c in libres if cerca(c) <= 3 and all(max(abs(c[0] - a), abs(c[1] - b)) > 1
                                                                        for a, b in puestos))
            if not opciones:
                continue
            c = azar.choice(opciones)
            puestos.append(c)
            out.append((isla["clave"], tipo, 32 * c[0] + 16, 32 * c[1] + 16))
        # un náufrago en la playa de un islote con árboles
        playas = []
        for c in sorted(c for c, d in de_quien.items() if d is isla and c not in ocupados and c in lleno and cerca(c) <= 4):
            g = lleno[c]
            if sum(f.count("T") for f in g) > 3 and not any(k in f for f in g for k in "qQ"):
                playas += [(32 * c[0] + x, 32 * c[1] + z) for z in range(8, 24) for x in range(8, 24)
                           if g[z][x] == "a" and g[z + 1][x] == "a" and g[z + 2][x] in "a~" and g[z - 1][x] in ".a"]
        if playas:
            out.append((isla["clave"], "naufrago") + azar.choice(playas))
    return out


_hecho = {}


def preparar(islas):
    """Todo lo del océano que no son las islas, una sola vez: trozos, dueña de cada trozo y barcos."""
    if not _hecho:
        ocupados = {(i["cx"] + a, i["cz"] + b) for i in islas for a in range(i["ancho"]) for b in range(i["alto"])}
        lleno = trozos(ocupados)
        de_quien = duenas(islas)
        _hecho.update(trozos=lleno, duenas=de_quien, vida=vida(islas, ocupados, lleno, de_quien))
    return _hecho


def casco(x, z):
    """Las casillas que tapa un barco parado en alta mar."""
    return [(x + a, z + b) for b in (-1, 0) for a in (-2, -1, 0, 1, 2)]
