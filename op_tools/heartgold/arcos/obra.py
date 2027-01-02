"""Herramientas para dibujar el plano de una isla de los paquetes nuevos con pocas líneas."""
import math
import random


class Obra:
    def __init__(self, islas, ancho=4, alto=3, fondo="~"):
        self.I = islas
        self.p = islas.Plano(ancho, alto, fondo=fondo)
        self.a = []

    def fin(self):
        return self.p, self.a

    # ---- suelo
    def mancha(self, cx, cz, rx, rz, letra, semilla=1, onda=0.07, solo=None):
        """Una mancha redondeada de borde irregular: islas, lagos, claros."""
        r = random.Random(semilla)
        f = [r.uniform(0, 6.28) for _ in range(3)]
        for z in range(max(0, int(cz - rz * 1.3)), min(self.p.h, int(cz + rz * 1.3) + 1)):
            for x in range(max(0, int(cx - rx * 1.3)), min(self.p.w, int(cx + rx * 1.3) + 1)):
                a = math.atan2((z + .5 - cz) / rz, (x + .5 - cx) / rx)
                borde = 1 + onda * (math.sin(3 * a + f[0]) + .7 * math.sin(5 * a + f[1]) + .4 * math.sin(9 * a + f[2]))
                if math.hypot((x + .5 - cx) / rx, (z + .5 - cz) / rz) < borde and (solo is None or self.p.g[z][x] in solo):
                    self.p.g[z][x] = letra

    def isla(self, cx, cz, rx, rz, semilla=1, playa=3, suelo=".", arena="a", onda=0.07):
        self.mancha(cx, cz, rx, rz, arena, semilla, onda)
        self.mancha(cx, cz, rx - playa, rz - playa, suelo, semilla, onda)
        self.limpia(arena)

    def limpia(self, arena="a"):
        """Sin picos de una casilla en la costa."""
        g, p = self.p.g, self.p
        for _ in range(2):
            for z in range(1, p.h - 1):
                for x in range(1, p.w - 1):
                    v = [g[z][x - 1], g[z][x + 1], g[z - 1][x], g[z + 1][x]]
                    if g[z][x] != "~" and v.count("~") >= 3:
                        g[z][x] = "~"
                    elif g[z][x] == "~" and v.count("~") <= 1:
                        g[z][x] = arena

    def caja(self, *r, **k):
        self.p.caja(*r, **k)

    def senda(self, puntos, letra=":", ancho=3, solo=".fFa,"):
        """Un camino de tramos rectos por los puntos dados (se dobla en escuadra)."""
        m = ancho // 2
        for (x0, z0), (x1, z1) in zip(puntos, puntos[1:]):
            self.p.caja(min(x0, x1) - m, z0 - m, max(x0, x1) + ancho - m, z0 + ancho - m, letra, solo)
            self.p.caja(x1 - m, min(z0, z1) - m, x1 + ancho - m, max(z0, z1) + ancho - m, letra, solo)

    def muelle(self, x0, z0, x1, z1):
        self.p.caja(x0, z0, x1, z1, "=", solo="~a.:#A")

    def cerco(self, letra, puertas=(), dentro=".:#=hfFaMRTt", fuera="~", hueco=0):
        """Una hilera de `letra` en el borde de la tierra con lo de fuera; puertas son cajas que se respetan."""
        g, p = self.p.g, self.p
        dentro = "".join(d for d in dentro if d not in fuera)
        fila = [(x, z) for z in range(1, p.h - 1) for x in range(1, p.w - 1) if g[z][x] in dentro and any(
            g[z + j][x + i] in fuera for i in (-1, 0, 1) for j in (-1, 0, 1))]
        for x, z in fila:
            if not any(a <= x < c and b <= z < d for a, b, c, d in puertas):
                g[z][x] = letra

    # ---- cosas
    def mata(self, tex, x, z, ancho, alto, caida=8, base=16.0, uv=None):
        self.a.append(("mata", tex, x, z, ancho, alto, caida, base, uv or (0, 0, ancho, alto)))

    def palma(self, *sitios):
        for x, z in sitios:
            self.mata("op_palmera", x + 0.5, z + 0.9, 52, 60, 14, 16.0, (4, 0, 60, 64))
            self.p.bloqueos.add((x, z))

    def palmeral(self, x0, z0, x1, z1, cuantas, semilla=1, solo=".a"):
        r, puestas = random.Random(semilla), []
        for _ in range(cuantas * 12):
            x, z = r.randrange(x0, x1), r.randrange(z0, z1)
            if len(puestas) < cuantas and self.p.g[z][x] in solo and all(abs(x - a) + abs(z - b) > 3 for a, b in puestas):
                puestas.append((x, z))
        self.palma(*sorted(puestas, key=lambda s: s[1]))

    def puerta(self, nombre, x, z):
        """La puerta del juego al pie de una fachada; la casilla (x, z) es la entrada."""
        self.p.puertas[nombre] = (x, z)
        self.p.edificios.append((self.I.PUERTA, x + 1.126, z + 0.364))
        self.p.bloqueos.update((i, z - 1) for i in range(x - 1, x + 3))

    def grande(self, modelo, x, z, caja, nombre=None, puerta=None, hoja=True):
        """Un edificio del juego con su caja cerrada y, si se entra, la casilla de su puerta."""
        self.p.edificio(modelo, x, z, *caja)
        if nombre and hoja:
            self.puerta(nombre, *puerta)
        elif nombre:
            self.p.puertas[nombre] = tuple(puerta)

    def pon(self, modelo, *sitios, huella=((0, 0),)):
        for x, z in sitios:
            self.p.objeto(modelo, x, z, huella=huella)

    def faroles(self, *s):
        self.pon(self.I.FAROL, *s)

    def carteles(self, *s):
        self.pon(self.I.CARTEL, *s)

    def bancos(self, *s):
        self.pon(self.I.BANCO, *s, huella=((-1, 0), (0, 0)))

    def puestos(self, modelo, *s):
        self.pon(modelo, *s, huella=((-1, 0), (0, 0), (1, 0)))

    def fuente(self, x, z):
        self.p.objeto(self.I.FUENTE, x, z, huella=tuple((i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)))

    def prado(self, *cajas, dens=0.25, semilla=5):
        for k, c in enumerate(cajas):
            self.p.flores(*c, dens, semilla + k)

    def hierba(self, *cajas):
        for c in cajas:
            self.p.caja(*c, "h", solo=".fF")

    def bosques(self, *cajas, semilla=11):
        """Arboledas: las pequeñas, enteras; las grandes, con el contorno redondeado y algún claro."""
        g, p = self.p.g, self.p
        for k, (x0, z0, x1, z1) in enumerate(cajas):
            r = random.Random(semilla + k)
            f = [r.uniform(0, 6.28) for _ in range(3)]
            cx, cz, rx, rz = (x0 + x1) / 2, (z0 + z1) / 2, (x1 - x0) / 2, (z1 - z0) / 2
            grande = min(rx, rz) >= 4
            for z in range(z0, z1, 2):
                for x in range(x0, x1, 2):
                    dx, dz = (x + 1 - cx) / rx, (z + 1 - cz) / rz
                    a = math.atan2(dz, dx)
                    borde = 1.0 + .10 * (math.sin(3 * a + f[0]) + math.sin(5 * a + f[1]) + .6 * math.sin(8 * a + f[2]))
                    if grande and ((abs(dx) ** 3 + abs(dz) ** 3) ** (1 / 3) > borde or r.random() < .05):
                        continue
                    if all(0 <= x + i < p.w and 0 <= z + j < p.h and g[z + j][x + i] in ".,fF" for i in (0, 1) for j in (0, 1)):
                        p.arbol(x, z)

    def pinar(self, *cajas, dens=.8, semilla=3):
        """Pinos nevados al tresbolillo sobre la nieve."""
        g, p = self.p.g, self.p
        r = random.Random(semilla)
        for x0, z0, x1, z1 in cajas:
            for k, z in enumerate(range(z0, z1, 2)):
                for x in range(x0 + k % 2, x1 - 1, 2):
                    if r.random() < dens and all(0 <= x + i < p.w and 0 <= z < p.h and g[z][x + i] in "nsz"
                                                 and (x + i, z) not in p.bloqueos for i in (0, 1)):
                        self.mata("op_pino", x + 1.0, z + 0.9, 48, 48, 16, 16.0, (8, 16, 56, 64))
                        p.bloqueos.update(((x, z), (x + 1, z)))
