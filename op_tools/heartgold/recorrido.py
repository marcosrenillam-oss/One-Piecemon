"""Comprueba que la partida se puede seguir entera: con las banderas de cada momento se navega el océano
casilla a casilla y se mira que la isla del siguiente jefe quede a mano, que no se pueda adelantar
ninguna zona y que los niveles de los rivales vayan con el tope de la tripulación.

    python3 recorrido.py
"""
import sys
from collections import deque

import numpy as np

import banderas
import gente
import oceano
from islas import ISLAS

LADO = 32


def mar():
    """(navegable, isla de cada casilla) para toda la carta."""
    en_carta = [i for i in ISLAS if i["clave"] in oceano.CARTA]
    alta = oceano.preparar(en_carta)
    agua = np.ones((oceano.ALTO * LADO, oceano.ANCHO * LADO), bool)
    de = np.full(agua.shape, -1, np.int16)
    for (cx, cz), filas in alta["trozos"].items():
        agua[cz * LADO:cz * LADO + LADO, cx * LADO:cx * LADO + LADO] = [[c == "~" for c in f] for f in filas]
    for n, i in enumerate(en_carta):
        g = np.array([[c == "~" for c in f] for f in i["rejilla"]])
        x, z = i["cx"] * LADO, i["cz"] * LADO
        agua[z:z + g.shape[0], x:x + g.shape[1]] = g
        de[z:z + g.shape[0], x:x + g.shape[1]] = n
    agua[0] = agua[-1] = agua[:, 0] = agua[:, -1] = False
    return agua, de, [i["clave"] for i in en_carta]


def recorre():
    agua, de, claves = mar()
    cerrado = {}
    for x, z, sentido, k in oceano.pasos():
        if k is None:
            continue
        m = oceano.MEDIO_PASO + 1
        zonas = (slice(z - m, z + m + 1), slice(x - 2, x + 3)) if sentido == "v" else (slice(z - 2, z + 3), slice(x - m, x + m + 1))
        cerrado.setdefault(k, []).append((zonas, agua[zonas].copy()))
        agua[zonas] = False
    ancho = agua.shape[1]
    visto = np.zeros(agua.size, bool)
    plano = agua.ravel()
    sitios = de.ravel()
    llegadas = {}

    def inunda(semillas, k):
        cola = deque(semillas)
        for p in cola:
            visto[p] = True
        while cola:
            p = cola.popleft()
            n = sitios[p]
            if n >= 0 and n not in llegadas:
                llegadas[n] = k
            for q in (p - 1, p + 1, p - ancho, p + ancho):
                if plano[q] and not visto[q]:
                    visto[q] = True
                    cola.append(q)

    inicio = claves.index("foosha")
    zs, xs = np.nonzero((de == inicio) & agua)
    inunda([int(zs[0]) * ancho + int(xs[0])], 0)
    fallos, arriba = 0, set()
    peleas = {}                                       # quien pelea dos veces da la bandera en la primera
    for m in gente.MAPAS.values():
        for q, c in m.get("combates", {}).items():
            peleas.setdefault(q, []).append(c[1])
    for k, (jefe, isla, nombre) in enumerate(gente.JEFES):
        # Skypiea no está en la carta: se sube por el remolino de Jaya
        llega = isla in arriba or (isla in claves and claves.index(isla) in llegadas)
        if not llega:
            fallos += 1
            print("NO SE LLEGA a %s (%s) con %d banderas" % (nombre, isla, k))
        suyo = gente.MAPAS[isla].get("combates", {}).get(jefe)
        nivel = suyo[1] if suyo else min(peleas[jefe], key=lambda n: abs(n - banderas.TOPES[k]))
        tope = banderas.TOPES[k]
        if not tope - 9 <= nivel <= tope + 2:
            fallos += 1
            print("nivel raro: %s %d con tope %d" % (nombre, nivel, tope))
        for zonas, antes in cerrado.pop(k, ()):
            agua[zonas] = antes
            z0, x0 = zonas[0].start, zonas[1].start
            nuevas = [(z0 + a) * ancho + x0 + b for a, b in zip(*np.nonzero(antes))]
            junto = [p for p in nuevas if any(visto[q] for q in (p - 1, p + 1, p - ancho, p + ancho))]
            inunda(junto[:1], k + 1)
        for de_, s in gente.SUBIDA.items():
            if de_ in claves and gente.JEFE_DE_ISLA[de_] <= k and claves.index(de_) in llegadas:
                arriba.add(s["va"])
    for n, c in enumerate(claves):
        if n not in llegadas:
            fallos += 1
            print("nunca se llega a", c)
    numero = {isla: k for k, (_, isla, _) in reversed(list(enumerate(gente.JEFES)))}
    for n, k in sorted(llegadas.items(), key=lambda t: t[1]):
        c = claves[n]
        if c in numero and k < numero[c] - 6:
            print("aviso: %s (jefe %d) se alcanza ya con %d banderas" % (c, numero[c], k))
    print("recorrido: %d jefes, %d islas en la carta, %d fallos" % (len(gente.JEFES), len(claves), fallos))
    return fallos, {claves[n]: k for n, k in llegadas.items()}


if __name__ == "__main__":
    fallos, llegadas = recorre()
    print(" ".join("%s:%d" % t for t in sorted(llegadas.items(), key=lambda t: t[1])))
    sys.exit(bool(fallos))
