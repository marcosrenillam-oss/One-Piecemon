"""Equilibrio de los duelos: juega miles de combates en el ordenador (cálculo de daño del juego, sin trucos)
entre cada rival y la banda que se tiene al llegar a él, y ajusta las características del rival hasta que
desgasta lo justo. Deja los factores en heartgold/datos/equilibrio.json, que combate.py aplica.

    python3 equilibrio.py CARPETA_DE_POKEHEARTGOLD_COMPILADA [ajusta]
"""
import json
import os
import random
import re
import struct
import sys

import banderas
import combate
import duelos
import gente
import nsbmd

RUTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "heartgold", "datos", "equilibrio.json")
CURAS = {"ITEM_POTION": 20, "ITEM_SUPER_POTION": 50, "ITEM_HYPER_POTION": 200, "ITEM_FULL_RESTORE": 999}
# cuántos de los nuestros se lleva por delante, de media, según cuántos somos (jugando sin pensar)
JEFE = {1: .5, 2: .9, 3: 1.2, 4: 1.5, 5: 1.8, 6: 2.1}
PEON = {1: .2, 2: .35, 3: .45, 4: .5, 5: .55, 6: .65}
MULTI = 29                                                     # efecto de «de 2 a 5 golpes»


def lee(phg):
    global TABLA, LISTAS, NUM, EFICAZ
    TABLA = nsbmd.narc_leer(open(os.path.join(phg, "files/poketool/waza/waza_tbl.narc"), "rb").read())[0]
    LISTAS = nsbmd.narc_leer(open(os.path.join(phg, "files/poketool/personal/wotbl.narc"), "rb").read())[0]
    NUM = combate._constantes(phg, "species.h", "SPECIES_")
    c = open(os.path.join(phg, "src/battle/overlay_12_0224E4FC.c")).read()
    i = c.index("sTypeEffectiveness[][3]")
    tipos = {n: k for k, n in enumerate(["NORMAL", "FIGHTING", "FLYING", "POISON", "GROUND", "ROCK", "BUG", "GHOST", "STEEL",
                                         "MYSTERY", "FIRE", "WATER", "GRASS", "ELECTRIC", "PSYCHIC", "ICE", "DRAGON", "DARK"])}
    EFICAZ = {}
    for a, b, x in re.findall(r"\{ TYPE_(\w+),\s*TYPE_(\w+),\s*TYPE_MUL_(\w+)\s*\}", c[i:c.index("};", i)]):
        if a in tipos and b in tipos:
            EFICAZ[tipos[a], tipos[b]] = {"NOT_EFFECTIVE": .5, "SUPER_EFFECTIVE": 2, "NO_EFFECT": 0}[x]


def tecnicas(especie, nivel, _ya={}):
    if (especie, nivel) not in _ya:
        sabe = []
        for v, in struct.iter_unpack("<I", LISTAS[NUM[especie]]):
            if v == 0xFFFFFFFF:
                break
            if v >> 16 <= nivel and v & 0xFFFF not in sabe:
                sabe = (sabe + [v & 0xFFFF])[-4:]
        res = []
        for m in sabe:
            efecto, clase, pot, tipo, prec, _, _, _, prio = struct.unpack_from("<HBBBBBBHb", TABLA[m], 0)
            res.append((clase, 60 if pot == 1 else pot, tipo, (prec or 100) / 100, prio, 3 if efecto == MULTI else 1))
        _ya[especie, nivel] = res
    return _ya[especie, nivel]


class Luchador:
    def __init__(self, especie, nivel, iv, factor=1.0):
        d = combate.ESPECIES[especie]
        b = [combate.escala(x, factor) for x in d.get("de_serie", d["stats"])]
        self.nivel, self.tipos = nivel, set(d["tipos"])
        self.max = self.ps = (2 * b[0] + iv + 12) * nivel // 100 + 10 + nivel
        self.at, self.df, self.ve, self.ae, self.de = ((2 * x + iv + 12) * nivel // 100 + 5 for x in b[1:])
        self.sabe = tecnicas(especie, nivel)


def dano(a, b, m):
    clase, pot, tipo, _, _, golpes = m
    if clase == 2 or not pot:
        return 0
    x = ((2 * a.nivel // 5 + 2) * pot * (a.ae if clase else a.at) // (b.de if clase else b.df)) // 50 + 2
    if tipo in a.tipos:
        x *= 1.5
    for t in b.tipos:
        x *= EFICAZ.get((tipo, t), 1)
    return x * golpes


def lucha(mios, suyos, curas=(), pociones=0):
    """(ganamos, cuántos de los nuestros han caído contando a los tocados por lo que les falta)"""
    mios, suyos, curas = list(mios), list(suyos), list(curas)
    todos, a, b = list(mios), mios.pop(0), suyos.pop(0)
    for _ in range(300):
        ma = max(a.sabe, key=lambda m: dano(a, b, m) * m[3])
        mb = max(b.sabe, key=lambda m: dano(b, a, m) * m[3])
        orden = [(a, b, ma), (b, a, mb)]
        if (mb[4], b.ve) > (ma[4], a.ve):
            orden.reverse()
        for x, y, m in orden:
            if x.ps <= 0 or y.ps <= 0:
                continue
            if x is b and not suyos and curas and x.ps < x.max / 4:
                x.ps = min(x.max, x.ps + curas.pop(0))
            elif x is a and pociones and x.ps < x.max * .3:
                x.ps, pociones = min(x.max, x.ps + 200), pociones - 1
            elif random.random() < m[3]:
                y.ps -= dano(x, y, m) * random.uniform(.85, 1) * (2 if random.random() < 1 / 16 else 1)
        if b.ps <= 0:
            if not suyos:
                break
            b = suyos.pop(0)
        if a.ps <= 0:
            if not mios:
                break
            a = max(mios, key=lambda q: max(dano(q, b, m) for m in q.sabe) - .5 * max(dano(b, q, m) for m in b.sabe))
            mios.remove(a)
    return b.ps <= 0, sum(1 - max(q.ps, 0) / q.max for q in todos)


def banda(banderas_, nivel):
    """Los nuestros con ese número de banderas: Luffy, los dos primeros y los tres últimos que se unieron."""
    l = ["BULBASAUR"] + [e for j, (_, e, _, _) in gente.UNE.items() if gente.NUMERO_DE_JEFE[j] < banderas_]
    if len(l) > 6:
        l = l[:3] + l[-3:]
    res = []
    for e in l:
        while combate.ESPECIES[e]["evo"] and combate.ESPECIES[e]["evo"][0] <= nivel:
            e = combate.ESPECIES[e]["evo"][1]
        res.append((e, nivel))
    return res


def desgaste(mios, especie, nivel, jefe, factor, veces=60):
    random.seed(7)
    curas = [CURAS[c] for c in duelos._cura(nivel, jefe)]
    return sum(lucha([Luchador(e, n, 15) for e, n in mios], [Luchador(especie, nivel, duelos.iv(jefe), factor)], curas)[1]
               for _ in range(veces)) / veces


def usos():
    """especie -> (nivel, es jefe, banderas que se tienen al pelear); manda la pelea de jefe y, si no, la primera."""
    u = {}
    for k, (q, _, _) in enumerate(gente.JEFES):
        m = next(m for m in gente.MAPAS.values() if q in m.get("combates", {}))
        n = banderas.TOPES[k]
        u.setdefault(m["combates"][q][0], (n, True, k))
        fases = m.get("fases", {}).get(q) or []
        for f in [fases] if isinstance(fases, tuple) else fases:
            u.setdefault(f[0], (n - 3, True, k))
    for k, (q, _, _) in enumerate(gente.JEFES):
        for e, n in duelos.equipo(q, "", banderas.TOPES[k])[:-1]:
            u.setdefault(e, (n, False, k))
    for m in gente.MAPAS.values():
        for q, c in m.get("combates", {}).items():
            fases = m.get("fases", {}).get(q) or []
            for e, n in [(c[0], c[1])] + [(f[0], c[1] - 3) for f in ([fases] if isinstance(fases, tuple) else fases)]:
                u.setdefault(e, (n, False, sum(t < n for t in banderas.TOPES)))
    return {e: v for e, v in u.items() if e not in combate.RASOS}


def ajusta():
    res = {}
    for e, (n, jefe, k) in usos().items():
        mios = banda(k, n)
        meta = (JEFE if jefe else PEON)[len(mios)]
        a, b = .45, 1.6
        for _ in range(9):
            f = (a + b) / 2
            if desgaste(mios, e, n, jefe, f) < meta:
                a = f
            else:
                b = f
        res[e] = round((a + b) / 2, 2)
    # y ahora el combate entero, con los suyos delante: al tope y sin curarse se ha de ganar 6 o 7 de cada 10
    for vuelta in range(5):
        for k, (q, _, _) in enumerate(gente.JEFES):
            for caso in casos_de(q, k):
                for _ in range(25):
                    g = victorias(k, caso, res, banderas.TOPES[k], 0, 80)
                    solo = k < 3 and victorias(k, caso, res, banderas.TOPES[k] - 2, 0, 80) < 50      # Luffy solo: sin muro
                    if g < 62 or solo:
                        for e, _ in caso:
                            res[e] = max(.45, res.get(e, 1) * .97) if e in res else 1
                    elif vuelta < 3 and g > 88 and k > 2 and res[caso[-1][0]] < 2.2:
                        res[caso[-1][0]] *= 1.03
                    else:
                        break
    res = {e: round(f, 3) for e, f in res.items() if e not in combate.RASOS}
    json.dump(res, open(RUTA, "w"), indent=0, sort_keys=True)
    print("%d rivales ajustados; factor de %.2f a %.2f" % (len(res), min(res.values()), max(res.values())))
    return res


def casos_de(q, k):
    """El combate del jefe (con su banda) y cada una de sus fases."""
    m = next(m for m in gente.MAPAS.values() if q in m.get("combates", {}))
    n, fases = banderas.TOPES[k], m.get("fases", {}).get(q) or []
    return [duelos.equipo(q, m["combates"][q][0], n)] + [[(f[0], n - 3)] for f in ([fases] if isinstance(fases, tuple) else fases)]


def victorias(k, caso, factores, nivel, pociones, veces=200):
    random.seed(3)
    curas = [CURAS[c] for c in duelos._cura(banderas.TOPES[k], True)]
    return 100 * sum(lucha([Luchador(e, x, 15) for e, x in banda(k, nivel)],
                           [Luchador(e, x, duelos.iv(True), factores.get(e, 1)) for e, x in caso], curas, pociones)[0]
                     for _ in range(veces)) / veces


def informe(factores):
    for k, (q, _, _) in enumerate(gente.JEFES):
        n, casos = banderas.TOPES[k], casos_de(q, k)
        print("%-14s n%-3d somos %d, son %d: gana (2 niveles menos / al tope / con 3 pociones) %s"
              % (q, n, len(banda(k, n)), len(casos[0]),
                 [[round(victorias(k, c, factores, *x)) for x in ((n - 2, 0), (n, 0), (n, 3))] for c in casos]))


if __name__ == "__main__":
    lee(sys.argv[1])
    f = ajusta() if sys.argv[2:] else json.load(open(RUTA))
    informe(f)
