#!/usr/bin/env python3
"""Mueve al jugador por un mapa en el emulador: lee su posición de la memoria del juego y
busca el camino por las casillas libres (para las grabaciones y para comprobar que se puede
llegar a todas partes).
"""
import collections
import subprocess

import fieras
from gente import MAPAS
from islas import ISLAS
from mapas import geometria

PASOS = {"UP": (0, -1), "DOWN": (0, 1), "LEFT": (-1, 0), "RIGHT": (1, 0)}
LOCATION = 0x20                 # FieldSystem.location


def direccion_de(nef, simbolo="sFieldSysPtr"):
    for linea in subprocess.check_output(["nm", nef], text=True).splitlines():
        campos = linea.split()
        if campos[-1] == simbolo:
            return int(campos[0], 16)
    raise ValueError(simbolo)


def origen(clave):
    """Casilla del mundo donde empieza el plano de una isla."""
    isla = next(i for i in ISLAS if i["clave"] == clave)
    return 32 * isla["cx"], 32 * isla["cz"]


def cerradas(clave):
    """Casillas por las que no se puede pasar en el exterior de una isla."""
    isla = next(i for i in ISLAS if i["clave"] == clave)
    out = set(isla["bloqueos"])
    rejilla = fieras.sembrar(clave, isla["rejilla"])          # se rodea la hierba alta
    for cy in range(isla["alto"]):
        for cx in range(isla["ancho"]):
            _, permisos = geometria([f[32 * cx:32 * cx + 32] for f in rejilla[32 * cy:32 * cy + 32]])
            out |= {(32 * cx + i % 32, 32 * cy + i // 32) for i, p in enumerate(permisos) if p}
    ox, oz = origen(clave)                                    # la gente va en coordenadas del mundo
    out |= {(x - ox, z - oz) for _, x, z, *_ in MAPAS[clave]["gente"]}
    out |= set(isla["puertas"].values())      # solo se pisan si son el destino
    return out, 32 * isla["ancho"], 32 * isla["alto"]


def camino(origen, destino, pared, w, h):
    antes = {origen: None}
    cola = collections.deque([origen])
    while cola:
        c = cola.popleft()
        if c == destino:
            break
        for d, (dx, dz) in PASOS.items():
            n = (c[0] + dx, c[1] + dz)
            if n not in antes and 0 <= n[0] < w and 0 <= n[1] < h and (n == destino or n not in pared):
                antes[n] = (c, d)
                cola.append(n)
    assert destino in antes, "no se puede llegar de %s a %s" % (origen, destino)
    pasos = []
    c = destino
    while antes[c]:
        c, d = antes[c]
        pasos.append(d)
    return pasos[::-1]


class Guia:
    def __init__(self, emu, nef):
        self.e = emu
        self.ptr = direccion_de(nef)

    def posicion(self):
        m = self.e.e.memory.unsigned
        loc = m.read_long(m.read_long(self.ptr) + LOCATION)
        return m.read_long(loc + 8), m.read_long(loc + 12)

    def ir(self, clave, x, z, espera=8):
        """Camina hasta (x, z) del plano de la isla en tramos rectos."""
        pared, w, h = cerradas(clave)
        ox, oz = origen(clave)

        def local():
            gx, gz = self.posicion()
            return gx - ox, gz - oz

        for _ in range(4):
            aqui = local()
            if aqui == (x, z):
                return
            tramos = []
            for d in camino(aqui, (x, z), pared, w, h):
                if tramos and tramos[-1][0] == d:
                    tramos[-1][1] += 1
                else:
                    tramos.append([d, 1])
            for d, n in tramos:
                self.e.mantiene(d, 16 * n)
                self.e.espera(espera)
        assert local() == (x, z), "me he quedado en %s yendo a %s" % (local(), (x, z))
