"""El acabado del paisaje: costas irregulares, bosques sin esquinas rectas, arboledas, flores, rocas y
jardines en las plazas. Solo toca lo que no afecta al recorrido: cada pieza nueva deja libre todo su contorno
y la arena que se gana al mar nunca une dos sitios separados (un cercado, un control, un canal).

Trabaja sobre isla["rejilla"], isla["adornos"] e isla["bloqueos"] una vez colocada la gente (gente.py)."""
import hashlib
import os
import pickle
import tempfile

from bordes import _ruido, azar

PISABLE = ".,:#a=fFdonpiszclhZD"
ARENA = {**dict.fromkeys(".,fFah", "a"), **dict.fromkeys("nzp", "n"), **dict.fromkeys("scZ", "s")}
CIMAS = {"M": 34.0, "Q": 40.0, "q": 66.0, "W": 44.0, "w": 66.0, "N": 34.0}
SIN_TOCAR = ("alvida", "cucharon")          # son barcos, no islas


def _cerca(puntos, radio, arriba=None):
    """Casillas a 'radio' o menos de alguno de los puntos."""
    return {(x + a, z + b) for x, z in puntos for a in range(-radio, radio + 1) for b in range(-radio, radio + 1)}


def _unidas(cosas):
    """True si todas las casillas se tocan (en cruz)."""
    if not cosas:
        return True
    quedan = set(cosas)
    cola = [quedan.pop()]
    while cola:
        x, z = cola.pop()
        for n in ((x + 1, z), (x - 1, z), (x, z + 1), (x, z - 1)):
            if n in quedan:
                quedan.remove(n)
                cola.append(n)
    return not quedan


class Paisaje:
    def __init__(self, isla, mapa, zonas):
        self.isla = isla
        self.g = [list(f) for f in isla["rejilla"]]
        self.w, self.h = len(self.g[0]), len(self.g)
        self.semilla = sum(ord(c) * (k + 7) for k, c in enumerate(isla["clave"])) * 41
        ox, oz = 32 * isla["cx"], 32 * isla["cz"]
        self.gente = {(g[1] - ox, g[2] - oz) for g in mapa.get("gente", ())}
        self.puertas = set(isla["puertas"].values()) | {(p[0][0] - ox, p[0][1] - oz) for p in mapa.get("puertas", ())}
        self.carteles = {(c[0] - ox, c[1] - oz) for c in mapa.get("carteles", ())}
        self.objetos = {(int(e[1]), int(e[2])) for e in isla["edificios"]}
        mx, mz = isla["marco"]
        self.barcos = {(b[1] + mx, b[2] + mz) for b in isla.get("barcos", ())}
        self.barcos |= {(int(e[1]), int(e[2])) for e in isla["edificios"] if self.letra(int(e[1]), int(e[2])) in "~R"}
        self.adornos = [a for a in isla.get("adornos", ())]
        self.sueltos = {(int(a[2]), int(a[6] if a[0] in ("pared", "muro", "techo", "falda") else a[3])) for a in self.adornos}
        self.hierba = {(x, z) for x0, z0, x1, z1 in zonas for z in range(z0 - 1, z1 + 1) for x in range(x0 - 1, x1 + 1)}
        self.cerradas = set(isla["bloqueos"])
        self.nuevos, self.nuevas = [], set()

    def letra(self, x, z):
        return self.g[z][x] if 0 <= x < self.w and 0 <= z < self.h else "~"

    def ruido(self, x, z, n=0):
        return _ruido(x + self.semilla + 977 * n, z + 31 * self.semilla + 613 * n)

    def azar(self, x, z, n=0):
        return azar(x + self.semilla, z, n)

    # ---- costas
    def comer_bosque(self):
        """Los bosques que llegan al mar en línea recta: se quitan árboles enteros del borde."""
        troncos = {(x, z) for z in range(self.h) for x in range(self.w) if self.g[z][x] == "T"
                   and all(self.letra(x + a, z + b) == "t" for a, b in ((1, 0), (0, 1), (1, 1)))}
        otros = {(x, z) for z in range(self.h) for x in range(self.w) if self.g[z][x] not in "Tt~"}
        otros |= self.gente | self.puertas | self.objetos | self.cerradas | self.sueltos
        vedado = _cerca(otros, 4)
        muelles = _cerca({(x, z) for x, z in otros if self.letra(x, z) in "=~"}, 6)
        for vuelta in range(5):
            fuera = []
            for x, z in troncos:
                suyas = [(x + a, z + b) for a in (0, 1) for b in (0, 1)]
                if any(c in vedado or c in muelles for c in suyas):
                    continue
                if not any(self.letra(x + a, z + b) == "~" for a in (-1, 0, 1, 2) for b in (-1, 0, 1, 2)):
                    continue
                if vuelta < 6.5 * (self.ruido(x, z, 1) - 0.18) + 0.8 * self.azar(x, z, 1):
                    fuera.append((x, z))
            for x, z in fuera:
                troncos.discard((x, z))
                for a in (0, 1):
                    for b in (0, 1):
                        self.g[z + b][x + a] = "~"

    def ganar_arena(self):
        """Lenguas de arena (o de nieve) que rompen las costas rectas."""
        muelles = {(x, z) for z in range(self.h) for x in range(self.w) if self.g[z][x] in "=dDB"
                   and any(self.letra(x + a, z + b) == "~" for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))}
        vedado = (_cerca(muelles, 7) | _cerca(self.barcos, 9) | _cerca(self.gente, 7) | _cerca(self.puertas, 6)
                  | _cerca({(x, z) for z in range(self.h) for x in range(self.w) if self.g[z][x] == "R"}, 1)
                  | _cerca({c for c in self.sueltos if self.letra(*c) == "~"}, 2)
                  | _cerca({(x, z) for z in range(self.h) for x in range(self.w) if self.g[z][x] == "A"}, 5))
        for vuelta in range(4):
            ganadas = []
            for z in range(2, self.h - 2):
                for x in range(2, self.w - 2):
                    if self.g[z][x] != "~" or (x, z) in vedado:
                        continue
                    lados = [self.g[b][a] for a, b in ((x + 1, z), (x - 1, z), (x, z + 1), (x, z - 1))]
                    letra = next((ARENA[c] for c in lados if c in ARENA), None)
                    if letra is None or vuelta + 0.4 > 5.2 * (self.ruido(x, z, 2) - 0.3):
                        continue
                    ganadas.append((x, z, letra))
            for x, z, letra in ganadas:
                cerca = [(a, b) for b in range(z - 5, z + 6) for a in range(x - 5, x + 6)
                         if max(abs(a - x), abs(b - z)) <= 5 and self.letra(a, b) not in "~R"]
                if not _unidas(cerca + [(x, z)]):
                    continue
                libres = [c for c in cerca if self.letra(*c) in PISABLE and c not in self.cerradas]
                if not _unidas(libres + [(x, z)]):
                    continue
                self.g[z][x] = letra
        # picos de una sola casilla: fuera (no caben los bordes)
        original = self.isla["rejilla"]
        for _ in range(3):
            for z in range(1, self.h - 1):
                for x in range(1, self.w - 1):
                    if original[z][x] == "~" and self.g[z][x] in "ans":
                        n = [self.g[b][a] in "~R" for a, b in ((x + 1, z), (x - 1, z), (x, z + 1), (x, z - 1))]
                        if sum(n) >= 3 or (n[0] and n[1]) or (n[2] and n[3]):
                            self.g[z][x] = "~"

    # ---- piezas sueltas
    def libre(self, x, z, w, h, sobre, margen=1):
        """La huella w x h y todo su contorno son suelo despejado de esas letras."""
        for b in range(z - margen, z + h + margen):
            for a in range(x - margen, x + w + margen):
                dentro = x <= a < x + w and z <= b < z + h
                c = self.letra(a, b)
                if (a, b) in self.cerradas or (a, b) in self.nuevas or (a, b) in self.hierba:
                    return False
                if c not in (sobre if dentro else PISABLE):
                    return False
        return True

    def mata(self, tex, x, z, ancho, alto, caida, base, uv, cierra=True):
        self.nuevos.append(("mata", tex, x, z, ancho, alto, caida, base, uv))

    def cerrar(self, x, z, w=1, h=1):
        for a in range(w):
            for b in range(h):
                self.nuevas.add((x + a, z + b))

    def poblar(self):
        # árboles y demás piezas altas tapan lo que tienen al norte: nada de gente ni puertas ahí
        alto = {(x + a, z + b) for x, z in self.gente | self.puertas | self.carteles for a in range(-3, 4) for b in range(-3, 6)}
        alto |= {(x + a, z + b) for x, z in self.objetos for a in range(-2, 3) for b in range(-2, 5)}
        bajo = _cerca(self.gente, 2) | _cerca(self.puertas, 3) | _cerca(self.carteles | self.sueltos | self.objetos, 1)
        camino = {(x + a, z + b) for z in range(self.h) for x in range(self.w) if self.g[z][x] in ":p="
                  for a in range(-1, 2) for b in range(-1, 3)}
        palmera = next((a for a in self.adornos if a[0] == "mata" and a[1] == "op_palmera"), None)
        for z in range(2, self.h - 2):
            for x in range(2, self.w - 2):
                c, r, zona = self.g[z][x], self.azar(x, z, 3), self.ruido(x, z, 4)
                if c in ".,":
                    if (x, z) in alto or (x, z) in camino:
                        if (x, z) not in bajo and zona > 0.62 and r < 0.3 and c == ".":
                            self.g[z][x] = "f" if self.ruido(x, z, 5) > 0.5 else "F"
                        continue
                    if zona > 0.52 and r < 0.34 and self.libre(x, z, 2, 2, ".,fF"):
                        for a, b, t in ((0, 0, "T"), (1, 0, "t"), (0, 1, "t"), (1, 1, "t")):
                            self.g[z + b][x + a] = t
                    elif r < 0.035 and self.libre(x, z, 1, 1, ".,fF"):
                        self.g[z][x] = "r"
                    elif r < 0.10 and self.libre(x, z, 1, 1, ".,fF"):       # matas redondas
                        self.mata("etc_a", x + 0.5, z + 0.95, 16, 16, 8, 16.0, (16, 0, 32, 16))
                        self.cerrar(x, z)
                    elif 0.30 < zona < 0.44 and r > 0.55 and c == ".":     # macizos de flores
                        self.g[z][x] = "f" if self.ruido(x, z, 5) > 0.5 else "F"
                elif c == "n" and (x, z) not in alto and (x, z) not in camino:
                    if zona > 0.48 and r < 0.30 and self.libre(x, z, 2, 1, "n"):
                        self.mata("op_pino", x + 1.0, z + 0.9, 48, 48, 16, 16.0, (8, 16, 56, 64))
                        self.cerrar(x, z, 2, 1)
                    elif r < 0.02 and self.libre(x, z, 1, 1, "n"):
                        self.mata("op_rnieve", x + 0.5, z + 0.9, 32, 32, 10, 16.0, (0, 0, 32, 32))
                        self.cerrar(x, z)
                elif c == "a" and (x, z) not in alto:
                    if r < 0.05 and palmera and self.libre(x, z, 1, 1, "a"):
                        self.nuevos.append(palmera[:2] + (x + palmera[2] % 1, z + palmera[3] % 1) + palmera[4:])
                        self.cerrar(x, z)
                    elif r < 0.02 and self.libre(x, z, 1, 1, "a"):
                        self.g[z][x] = "r" if False else c
                        self.mata("rock01", x + 0.5, z + 1.0, 24, 22, 14, 16.0, (0, 0, 32, 32))
                        self.cerrar(x, z)

    def jardines(self):
        """Arriates en las plazas grandes: césped, flores y una mata recortada en medio."""
        estorbo = (_cerca(self.gente | self.puertas, 3) | _cerca(self.objetos | self.carteles | self.sueltos, 2)
                   | self.cerradas)
        for z in range(3, self.h - 6):
            for x in range(3, self.w - 7):
                if self.azar(x, z, 8) > 0.5:
                    continue
                w, h = (4, 3) if self.azar(x, z, 9) < 0.7 else (3, 3)
                zona = [(a, b) for b in range(z - 3, z + h + 3) for a in range(x - 3, x + w + 3)]
                if any(self.letra(*c) != "#" or c in estorbo for c in zona):
                    continue
                flor = "fF"[self.azar(x, z, 10) < 0.5]
                for b in range(h):
                    for a in range(w):
                        self.g[z + b][x + a] = "." if b == 1 and 0 < a < w - 1 else flor
                for a in range(1, w - 1):
                    self.mata("etc_a", x + a + 0.5, z + 1.95, 16, 16, 8, 16.0, (16, 0, 32, 16))
                    self.cerrar(x + a, z + 1)

    def cimas(self):
        """Las mesetas de roca: árboles, piedras o pinos arriba, por donde no se pasa."""
        for z in range(2, self.h - 2):
            for x in range(2, self.w - 2):
                c = self.g[z][x]
                if c not in CIMAS or any(self.letra(x + a, z + b) != c for a in (-1, 0, 1, 2) for b in (-1, 0, 1, 2)):
                    continue
                if any((x + a, z + b) in self.nuevas for a in (-1, 0, 1, 2) for b in (-1, 0, 1, 2)):
                    continue
                if {(x + a, z + b) for a in range(-2, 4) for b in range(-3, 3)} & (self.sueltos | self.objetos):
                    continue
                r, zona, y = self.azar(x, z, 6), self.ruido(x, z, 7), CIMAS[c]
                if c in "Ww":
                    if zona > 0.45 and r < 0.35:
                        self.mata("op_pino", x + 1.0, z + 1.4, 48, 48, 16, y, (8, 16, 56, 64))
                        self.cerrar(x, z, 2, 2)
                elif c == "M" and zona > 0.5 and r < 0.4:
                    self.mata("tree01gs", x + 1.0, z + 1.75, 64, 50, 24, y, (0, 0, 64, 64))
                    self.cerrar(x, z, 2, 2)
                elif r < 0.07:
                    self.mata("rock01", x + 0.5, z + 1.0, 24, 22, 14, y, (0, 0, 32, 32))
                    self.cerrar(x, z)

    def hacer(self):
        self.comer_bosque()
        self.ganar_arena()
        self.jardines()
        self.poblar()
        self.cimas()
        return ["".join(f) for f in self.g], self.nuevos, self.nuevas


def arreglar(islas, mapas, zonas):
    """Cambia las islas en el sitio. El resultado se guarda: lo piden casi todos los pasos de la compilación."""
    aqui = os.path.dirname(os.path.abspath(__file__))
    datos = [open(os.path.join(aqui, f), "rb").read() for f in ("paisaje.py", "bordes.py")]
    for i in islas:
        m = mapas.get(i["clave"], {})
        datos.append(repr((i["clave"], i["rejilla"], i["edificios"], sorted(i["bloqueos"]), sorted(i["puertas"].items()),
                           i.get("barcos"), i.get("adornos"), m.get("gente"), m.get("carteles"), m.get("puertas"),
                           zonas.get(i["clave"]))).encode())
    ruta = os.path.join(tempfile.gettempdir(), "op_paisaje_%s.pkl" % hashlib.sha1(b"\0".join(datos)).hexdigest()[:16])
    if os.path.exists(ruta):
        with open(ruta, "rb") as f:
            hechas = pickle.load(f)
    else:
        hechas = {i["clave"]: Paisaje(i, mapas.get(i["clave"], {}), zonas.get(i["clave"], ())).hacer()
                  for i in islas if i["clave"] not in SIN_TOCAR}
        with open(ruta + ".%d" % os.getpid(), "wb") as f:
            pickle.dump(hechas, f)
        os.replace(ruta + ".%d" % os.getpid(), ruta)
    for i in islas:
        if i["clave"] in hechas:
            i["rejilla"], adornos, cerradas = hechas[i["clave"]]
            i["adornos"] = list(i.get("adornos", ())) + adornos
            i["bloqueos"] |= cerradas
