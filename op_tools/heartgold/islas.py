"""Planos de las islas. Cada casilla del juego mide 16 unidades; cada trozo, 32x32 casillas.

Se levantan siguiendo las láminas del usuario y solo con piezas del propio HeartGold
(texturas del exterior y edificios). Las letras del suelo están explicadas en mapas.TERRENO.
"""
import random

# modelos de casa del juego con la misma planta (5x4 casillas) y su puerta aparte
CASA_TEJA_ROJA, CASA_TEJA_ROSA, CASA_AZUL, CASA_VERDE = 41, 37, 22, 279
PUERTA = 25
MOLINO, TABERNA, CASONA, BARCA, PUESTO, CARTEL, BUZON, MACETA, TRONCOS = 27, 118, 21, 119, 174, 29, 30, 52, 93


class Plano:
    def __init__(self, ancho, alto, fondo="."):
        self.ancho, self.alto = ancho, alto
        self.w, self.h = 32 * ancho, 32 * alto
        self.g = [[fondo] * self.w for _ in range(self.h)]
        self.edificios = []          # (modelo, x, z) en casillas (admite decimales)
        self.puertas = {}            # nombre -> (x, z) de la casilla de entrada
        self.bloqueos = set()        # casillas cerradas sin cambiar el suelo (bajo los objetos)

    def poner(self, x, z, c):
        if 0 <= x < self.w and 0 <= z < self.h:
            self.g[z][x] = c

    def caja(self, x0, z0, x1, z1, c, solo=None):
        """Rellena [x0,x1) x [z0,z1); con 'solo', solo sobre esas letras."""
        for z in range(z0, z1):
            for x in range(x0, x1):
                if 0 <= x < self.w and 0 <= z < self.h and (solo is None or self.g[z][x] in solo):
                    self.g[z][x] = c

    def arbol(self, x, z):
        self.poner(x, z, "T")
        for dx, dz in ((1, 0), (0, 1), (1, 1)):
            self.poner(x + dx, z + dz, "t")

    def bosque(self, x0, z0, x1, z1, paso=2):
        for z in range(z0, z1, 2):
            for x in range(x0 + (z // 2) % 2 * 0, x1, paso):
                if all(0 <= x + i < self.w and 0 <= z + j < self.h and self.g[z + j][x + i] in ".,fF"
                       for i in (0, 1) for j in (0, 1)):
                    self.arbol(x, z)

    def valla(self, x0, z0, x1, z1, puerta=None):
        for x in range(x0, x1):
            for z in (z0, z1 - 1):
                if (x, z) != puerta:
                    self.poner(x, z, "v")
        for z in range(z0 + 1, z1 - 1):
            for x in (x0, x1 - 1):
                if (x, z) != puerta:
                    self.poner(x, z, "r" if False else "v")

    def casa(self, modelo, x, k, nombre=None):
        """Casa de 5x3 casillas: x = centro, k = fila central. La entrada queda en (x-1, k+1)."""
        self.caja(x - 2, k - 1, x + 2, k + 2, "B")
        self.edificios.append((modelo, x, k + 0.625))
        self.edificios.append((PUERTA, x + 0.126, k + 1.364))
        self.poner(x - 1, k + 2, ":")
        if nombre:
            self.puertas[nombre] = (x - 1, k + 1)

    def objeto(self, modelo, x, z, huella=((0, 0),)):
        self.edificios.append((modelo, x + 0.5, z + 0.5))
        for dx, dz in huella:
            self.bloqueos.add((x + dx, z + dz))

    def flores(self, x0, z0, x1, z1, densidad, semilla=1):
        r = random.Random(semilla)
        for z in range(z0, z1):
            for x in range(x0, x1):
                if self.g[z][x] == "." and r.random() < densidad:
                    self.g[z][x] = r.choice("fF")

    def rejilla(self):
        return ["".join(f) for f in self.g]


def villa_foosha():
    p = Plano(2, 1)
    # costa: arena, mar y muelle
    p.caja(0, 24, 64, 27, "a")
    p.caja(0, 27, 64, 32, "~")
    for x in (2, 9, 15, 47, 55, 61):
        p.poner(x, 29 + x % 2, "R")
    for x in (5, 22, 44, 58):
        p.poner(x, 25, "r")
    # caminos y plaza
    p.caja(31, 0, 34, 24, ":")
    p.caja(5, 9, 59, 11, ":")
    p.caja(5, 17, 59, 19, ":")
    p.caja(6, 23, 58, 24, ":")
    p.caja(26, 9, 39, 17, "#")
    for x in (13, 46):
        p.caja(x, 10, x + 2, 23, ":")
    # muelle
    p.caja(30, 24, 35, 31, "=")
    p.caja(26, 28, 30, 30, "=")
    # montaña y bosque del norte y los lados
    p.caja(52, 0, 64, 4, "M")
    p.caja(0, 0, 4, 2, "M")
    p.bosque(4, 0, 30, 4)
    p.bosque(36, 0, 52, 4)
    p.bosque(0, 2, 4, 24)
    p.bosque(60, 4, 64, 24)
    # casas del norte
    p.casa(CASA_TEJA_ROSA, 9, 6, "casa1")
    p.casa(CASA_VERDE, 19, 6, "casa2")
    p.casa(CASA_TEJA_ROJA, 27, 5, "casa3")
    p.casa(CASA_AZUL, 40, 6, "casa4")
    p.casa(CASA_TEJA_ROJA, 49, 6, "casa5")
    # Partys Bar (izquierda de la plaza)
    p.caja(19, 12, 24, 15, "B")
    p.edificios.append((TABERNA, 21.5, 14))
    p.puertas["bar"] = (21, 14)
    p.caja(20, 15, 23, 17, ":")
    # casa del alcalde (derecha de la plaza)
    p.caja(40, 12, 47, 16, "B")
    p.edificios.append((CASONA, 43.5, 14.5))
    p.puertas["alcalde"] = (42, 15)
    p.poner(42, 16, ":")
    # casas del sur
    p.casa(CASA_AZUL, 9, 21, "casa6")
    p.casa(CASA_TEJA_ROJA, 20, 21, "casa7")
    p.casa(CASA_TEJA_ROSA, 27, 21, "casa8")
    p.casa(CASA_VERDE, 40, 21, "casa9")
    p.casa(CASA_TEJA_ROJA, 53, 21, "casa10")
    # huerto (izquierda) y jardín (derecha)
    p.caja(6, 12, 12, 17, "H")
    p.valla(5, 11, 13, 17, puerta=(12, 14))
    p.caja(51, 12, 57, 16, "F")
    p.flores(51, 12, 57, 16, 0.6, 3)
    p.valla(50, 11, 58, 17, puerta=(50, 14))
    # molinos, barcas, puestos y detalles
    p.objeto(MOLINO, 15, 5)
    p.objeto(MOLINO, 56, 8)
    p.caja(31, 12, 34, 15, "#")
    p.objeto(MOLINO, 32, 12, huella=((-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1), (1, 1)))
    p.objeto(BARCA, 39, 29, huella=())
    p.objeto(PUESTO, 36, 24, huella=((-3, 0), (-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0)))
    p.objeto(CARTEL, 29, 8)
    p.objeto(CARTEL, 24, 15)
    p.objeto(BUZON, 36, 17)
    for x, z in ((25, 14), (18, 14), (39, 14), (47, 14), (5, 22), (58, 22)):
        p.objeto(MACETA, x, z)
    p.objeto(TRONCOS, 48, 24)
    # árboles sueltos y flores
    for x, z in ((5, 4), (22, 2), (44, 2), (56, 5), (15, 12), (15, 20), (24, 6), (35, 5), (44, 8), (58, 12),
                 (5, 19), (34, 20), (45, 20), (58, 19), (16, 15), (36, 13)):
        if all(p.g[z + j][x + i] == "." for i in (0, 1) for j in (0, 1)):
            p.arbol(x, z)
    p.flores(4, 3, 60, 23, 0.07)
    return dict(nombre="Villa Foosha", clave="foosha", mapa=60, mapa_nombre="MAP_NEW_BARK", matriz="map_matrix_0010", ancho=2, alto=1,
                rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos)


ISLAS = [villa_foosha()]
