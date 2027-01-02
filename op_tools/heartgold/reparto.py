"""Dónde se ponen el tendero y los cofres de cada isla. Busca casillas a las que se llega andando desde el
muelle, que no cortan el paso ni quedan tapadas por un tejado: el tendero, cerca del muelle y de espaldas a
algo; los dos cofres, en rincones apartados; y el cofre azul, el secreto, en el rincón más escondido.
Deja el resultado en heartgold/datos/reparto.json (coordenadas del mundo), que gente.py lee.

    python3 reparto.py CARPETA_DE_POKEHEARTGOLD
"""
import collections
import json
import os
import sys

RUTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "heartgold", "datos", "reparto.json")
VECINAS = ((1, 0), (-1, 0), (0, 1), (0, -1))
ANILLO = ((-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0))
# islas donde ya había alguien vendiendo: la tienda es suya
CON_TENDERO = {"foosha": "comerciante", "shells": "vendedora", "orange": "vendedora_o", "syrup": "tendera",
               "loguetown": "mercader", "alabasta": "mercader_al", "azud": "comerciante_w7", "castanuela": "mercader_d",
               "merengue": "cocinero_h", "farolillo": "yasuie", "probeta": "york"}
SIN_NADA = ("reverse",)                                    # la montaña de paso


def principal(phg):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import numpy as np

    import fieras
    import gente
    import guia
    import nsbmd
    import vista
    from islas import ISLAS
    from mapas import geometria

    modelos = nsbmd.narc_leer(open(os.path.join(phg, "files/a/0/4/0"), "rb").read())[0]
    cajas = {}

    def caja(n):
        if n not in cajas:
            pts = np.array([v[0] for _, _, c in vista.modelo_caras(modelos[n]) for v in c])
            cajas[n] = pts.min(0) / 16, pts.max(0) / 16
        return cajas[n]

    res = {}
    for isla in ISLAS:
        k = isla["clave"]
        if k in SIN_NADA:
            continue
        d = {c: [e for e in v if not e[0].startswith(("tendero", "cofre"))] if c == "gente" else v
             for c, v in gente.MAPAS[k].items()}
        ox, oz = guia.origen(k)
        g = fieras.sembrar(k, isla["rejilla"])
        ancho, alto = 32 * isla["ancho"], 32 * isla["alto"]
        pared, agua = set(isla["bloqueos"]), set()
        for cy in range(isla["alto"]):
            for cx in range(isla["ancho"]):
                _, per = geometria([f[32 * cx:32 * cx + 32] for f in g[32 * cy:32 * cy + 32]])
                for i, p in enumerate(per):
                    c = (32 * cx + i % 32, 32 * cy + i // 32)
                    if p & 0x8000:
                        pared.add(c)
                    elif p == 0x15:
                        agua.add(c)
        quietos = {(e[1] - ox, e[2] - oz) for e in d["gente"]} | {(x - ox, z - oz) for x, z, *_ in d["carteles"]}
        libre = {(x, z) for x in range(ancho) for z in range(alto)} - pared - agua - quietos
        puertas = set(isla["puertas"].values())
        rects = []
        for n, x, z, *resto in isla["edificios"]:
            lo, hi = caja(n)
            esc = resto[1] if len(resto) > 1 else 1.0
            if hi[1] * esc >= 1.2:
                rects.append((x + lo[0] * esc, x + hi[0] * esc, z + lo[2] * esc - .55 * hi[1] * esc, z + hi[2] * esc - .3))

        def tapada(a, b):
            return any(x0 < a + .5 < x1 and z0 < b + .5 < z1 for x0, x1, z0, z1 in rects)

        # el muelle: la tabla con más mar delante que pisa tierra de la zona más grande
        zonas, vistas = [], set()
        for c in libre:
            if c in vistas:
                continue
            cola, zona = [c], {c}
            vistas.add(c)
            while cola:
                x, z = cola.pop()
                for a, b in VECINAS:
                    n = (x + a, z + b)
                    if n in libre and n not in vistas:
                        vistas.add(n)
                        zona.add(n)
                        cola.append(n)
            zonas.append(zona)
        tierra = max(zonas, key=len)
        muelles = [c for c in tierra if g[c[1]][c[0]] == "=" and sum((c[0] + a, c[1] + b) in agua for a, b in VECINAS) >= 1]
        inicio = max(muelles or tierra, key=lambda c: (c[1], -abs(c[0] - ancho // 2)))
        pasos, cola = {inicio: 0}, collections.deque([inicio])
        while cola:
            c = cola.popleft()
            for a, b in VECINAS:
                n = (c[0] + a, c[1] + b)
                if n in tierra and n not in pasos:
                    pasos[n] = pasos[c] + 1
                    cola.append(n)

        def estorba(c):
            """Ocupar la casilla parte el paso a su alrededor."""
            x, z = c
            anillo = [(x + a, z + b) in pasos for a, b in ANILLO]
            saltos = sum(anillo[i] != anillo[i - 1] for i in range(8))
            return saltos > 2 or not any(anillo[i] for i in (1, 3, 5, 7))

        ocupadas = set(quietos)

        def lejos(c, cuanto, de):
            return all(abs(c[0] - a) + abs(c[1] - b) >= cuanto for a, b in de)

        buenas = [c for c in pasos if g[c[1]][c[0]] not in "=hzZHR" and not estorba(c) and not tapada(*c)
                  and (c[0], c[1] + 1) in pasos and lejos(c, 3, puertas) and lejos(c, 2, quietos)
                  and lejos(c, 2, agua & {(c[0] + a, c[1] + b) for a in (-1, 0, 1) for b in (-1, 0, 1)})]
        muros = lambda c: sum((c[0] + a, c[1] + b) not in pasos for a, b in VECINAS)
        fila = {}
        if k in CON_TENDERO:
            assert any(e[0] == CON_TENDERO[k] for e in d["gente"]), k
        else:
            sitio = min(buenas, key=lambda c: (pasos[c] < 5) * 50 + pasos[c] + 6 * ((c[0], c[1] - 1) in pasos)
                        + 8 * (not lejos(c, 4, quietos)))
            fila["tendero"] = sitio
            ocupadas.add(sitio)
        puestos = []
        for nombre, quiere in (("secreto", 3), ("cofre1", 2), ("cofre2", 2)):
            def nota(c):
                n = min(pasos[c], 140) / 10 + 4 * min(muros(c), quiere)
                n += 3 * sum(tapada(c[0] + a, c[1]) for a in (-2, 2)) * (nombre == "secreto")
                return n + min(min((abs(c[0] - a) + abs(c[1] - b) for a, b in puestos + list(ocupadas)), default=40), 40) / 4
            sirven = [c for c in buenas if c not in ocupadas and lejos(c, 14, puestos) and lejos(c, 4, ocupadas)]
            if not sirven:
                sirven = [c for c in buenas if c not in ocupadas and lejos(c, 4, puestos)]
            if not sirven:
                print(k, "sin sitio para", nombre)
                continue
            sitio = max(sirven, key=nota)
            fila[nombre] = sitio
            puestos.append(sitio)
        res[k] = {n: [x + ox, z + oz] for n, (x, z) in fila.items()}
        print("%-12s muelle %s  %s" % (k, (inicio[0] + ox, inicio[1] + oz),
                                       "  ".join("%s %s a %d" % (n, tuple(res[k][n]), pasos[c]) for n, c in fila.items())))
    json.dump(res, open(RUTA, "w"), indent=0, sort_keys=True)


if __name__ == "__main__":
    principal(sys.argv[1])
