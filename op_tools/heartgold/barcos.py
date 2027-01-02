#!/usr/bin/env python3
"""Los barcos amarrados de cada puerto: dónde va cada uno y qué se lee al mirarlo.

Se ven como modelos 3D hechos con la vista de perfil de las láminas de cada banda (barcos3d.py).
No hay lámina del barco de Buggy, de Wapol ni de Baroque Works: en esos puertos queda un pesquero."""
import arcos
import barcos3d

# dónde amarra cada uno (casillas del plano de su isla): (barco, x, z, lo que se lee)
_PESCA = ["Una barca de pesca.", "Huele a sardina."]
PUERTOS = {
    "azud": [("pesquero", 112, 80, ["Una barca del astillero,", "recién calafateada."])],
    "sentencia": [("marina", 22, 80, ["Un buque de la Marina.", "Nadie vigila la pasarela."])],
    "carambano": [],
    "penumbra": [],
    "coral": [],
    "manglares": [],
    "foosha": [("redforce", 38, 32, ["El Red Force, el barco de los", "Piratas del Pelirrojo."]),
               ("pesquero", 22, 29, _PESCA)],
    "shells": [("marina", 23, 56, ["Un buque de la Marina.", "Lo vigilan día y noche."])],
    "orange": [("pesquero", 22, 55, _PESCA)],
    "syrup": [("bezan", 24, 3, ["El Bezan Black, el barco de los", "Piratas del Gato Negro."])],
    "cucharon": [("dreadnaught", 55, 16, ["El Dreadnaught Sabre, el buque", "de Don Krieg. Está hecho trizas."]),
                 ("sabagashira", 32, 27, ["El Sabagashira I, el barco", "con cabeza de pez del Baratie."]),
                 ("mihawk", 8, 14, ["Una barca negra como un ataúd,", "con velas verdes encendidas."]),
                 ("fullbody", 14, 27, ["El barco del capitán Fullbody,", "de la Marina."])],
    "conomi": [("shark", 86, 53, ["El Shark Superb, el barco de", "los Piratas de Arlong."])],
    "loguetown": [("marina", 40, 59, ["Un buque de la Marina.", "Es el puerto de Smoker."]),
                  ("pesquero", 72, 59, _PESCA)],
    "whiskey": [("pesquero", 68, 55, _PESCA)],
    "alabasta": [("marina", 63, 90, ["Un buque de la Marina.", "Siguen a alguien."])],
    "duermevela": [("pesquero", 72, 86, ["Una barca de pesca. Dentro hay", "una almohada y una manta."])],
    "cormoran": [("marina", 39, 47, ["Un buque de la Marina.", "Acaba de salir del astillero."]),
                 ("marina", 72, 47, ["Un buque de la Marina.", "Está cargando provisiones."])],
    "jaya": [("pesquero", 6, 39, ["Una barca de Mock Town.", "Le faltan tablas y le sobra ron."]),
             ("pesquero", 6, 56, ["Alguien ha remendado la vela", "con un mantel."])],
}


def casco(a, b, escala=1.0):
    """Las casillas que tapa un barco amarrado en (a, b)."""
    ancho, fondo = max(2, round(3 * escala)), max(1, round(1.6 * escala))
    return {(a + dx, b + dz) for dx in range(-ancho, ancho + 1) for dz in range(-fondo, fondo)}


def sitio(rejilla, x, z, ocupado=(), escala=1.0):
    """La casilla más cercana a (x, z) con agua libre de sobra para un barco."""
    def libre(a, b):
        return all(0 <= d < len(rejilla) and 0 <= c < len(rejilla[0]) and rejilla[d][c] == "~" and (c, d) not in ocupado
                   for c, d in casco(a, b, escala))
    cerca = sorted(((dx * dx + dz * dz, x + dx, z + dz) for dx in range(-16, 17) for dz in range(-16, 17)))
    for _, a, b in cerca:
        if libre(a, b):
            return a, b
    raise AssertionError("no hay sitio para un barco cerca de %d, %d" % (x, z))


def amarrar(isla):
    """Apunta en la isla dónde queda cada barco (en casillas de su plano) y cierra el agua que ocupa.
    Se llama con el mapa ya enmarcado: así caben también en el mar abierto de alrededor."""
    mx, mz = isla["desfase"], isla["desfase_z"]
    isla["marco"], isla["barcos"], ocupado = (mx, mz), [], set()
    puertos = PUERTOS.get(isla["clave"]) or getattr(getattr(arcos.POR_CLAVE.get(isla["clave"]), "mod", None), "BARCOS", ())
    for nombre, x, z, lineas in puertos:
        escala = barcos3d.BARCOS[nombre][0]
        a, b = sitio(isla["rejilla"], x + mx, z + mz, ocupado, escala)
        ocupado |= casco(a, b, escala)
        isla["barcos"].append((nombre, a - mx, b - mz, arcos.linea(" ".join(lineas)) if isla["clave"] in arcos.POR_CLAVE else lineas))
    isla["bloqueos"] = isla["bloqueos"] | ocupado


def arrimos(isla):
    """Las casillas de cada barco que dan a tierra o a un muelle: ahí se puede mirar. [(x, z, texto)]"""
    mx, mz = isla["marco"]
    r, bloqueos = isla["rejilla"], isla["bloqueos"]
    pisable = lambda c, d: 0 <= d < len(r) and 0 <= c < len(r[0]) and r[d][c] in "=:.ad" and (c, d) not in bloqueos
    out = []
    for nombre, x, z, lineas in isla["barcos"]:
        casillas = casco(x + mx, z + mz, barcos3d.BARCOS[nombre][0])
        junto = [(c, d) for c, d in sorted(casillas)
                 if any(pisable(c + dx, d + dz) for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
        if not junto:                    # amarrado en mar abierto: se mira desde la barca, por el costado sur
            sur = max(d for _, d in casillas)
            junto = [(c, d) for c, d in sorted(casillas) if d == sur]
        out += [(c - mx, d - mz, lineas) for c, d in junto]
    return out
