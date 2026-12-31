"""Planos de las islas. Cada casilla del juego mide 16 unidades; cada trozo, 32x32 casillas.

Se levantan siguiendo las láminas del usuario y solo con piezas del propio HeartGold
(texturas del exterior y edificios). Las letras del suelo están explicadas en mapas.TERRENO.
"""
import random

import barcos

MAR_DEL_MUNDO = 12.0                 # altura del mar (la misma que mapas.MAR)

# modelos de casa del juego con la misma planta (5x4 casillas) y su puerta aparte
CASA_TEJA_ROJA, CASA_TEJA_ROSA, CASA_AZUL, CASA_VERDE = 41, 37, 22, 279
PUERTA = 25
# más edificios del juego (files/a/0/4/0)
CASA_BLANCA, PUERTA_MADERA, CASA_CUPULA, PALACIO, CARPA_MORADA, CASINO = 272, 273, 282, 146, 87, 283
TORRE, RUINA, RUINA_CON_PUERTA, ROCA_GRIS, PUESTO_FLORES, PUESTO_FRUTA = 113, 155, 158, 235, 175, 174
ROCA_PARDA = 196
# edificios grandes: el puerto de la Marina, las casas de tejado azul, las mansiones, el castillo
NAVE_AZUL, CASA_PIZARRA, CASA_GABLETE, CASA_GABLETE_2, VILLA_VERDE, CASA_NEVADA = 167, 102, 312, 313, 317, 335
CASTILLO, PAGODA, SALON_ROJO, ARCO_BLANCO, ATALAYA, LONJA = 263, 10, 6, 97, 249, 181
RUINA_1, RUINA_2, TOCON = 156, 160, 193
MOLINO, TABERNA, CASONA, BARCA, PUESTO, CARTEL, BUZON, MACETA, TRONCOS = 27, 118, 21, 119, 174, 29, 30, 52, 93
# del cielo: chozas de paja, estatuas, tótems, antorchas, pilares, pedestales
CHOZA, ESTATUA, TOTEM, ANTORCHA, PILAR, ESTATUA_BLANCA, PEDESTAL = 132, 208, 64, 328, 65, 169, 200
# adornos del propio juego: la farola (se enciende de noche), el banco y el remolino que gira
FAROL, BANCO, REMOLINO = 95, 115, 43
BARCO_DEL_JUEGO = 168                  # el barco grande del puerto (modelo del juego)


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

    def edificio(self, modelo, x, z, x0, z0, x1, z1):
        """Edificio del juego en (x, z); cierra las casillas [x0, x1) x [z0, z1)."""
        self.edificios.append((modelo, x, z))
        self.bloqueos.update((xx, zz) for xx in range(x0, x1) for zz in range(z0, z1))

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
    p.puertas["alcalde"] = (41, 15)
    p.poner(41, 16, ":")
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
    return dict(nombre="Villa Foosha", clave="foosha", mapa=60, mapa_nombre="MAP_NEW_BARK", matriz="map_matrix_0010", ancho=2, alto=1, norte=monte_colubo(),
                rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos)


# cubierta del barco de Alvida por filas: fila -> (primera columna, columna de después). Proa
# redonda a la izquierda y, a popa, el castillo que sube hacia el norte, como en la lámina
CUBIERTA_DE_ALVIDA = {9: (23, 28), 10: (22, 29), 11: (7, 29), 12: (5, 30), 13: (4, 30), 14: (4, 30),
                      15: (4, 30), 16: (5, 30), 17: (6, 30), 18: (8, 29)}
PASARELA_DE_ALVIDA = (15, 17)          # columnas por las que se sube y se baja de la balsa


def barco_alvida():
    """El barco de la capitana Alvida, con las piezas de la lámina del usuario (ver
    barco_recortar.py): bauprés, dos palos con sus velas y la bandera, cañones, cajas, barriles,
    el bote, las rejillas y el castillo de popa con el camarote de tejado rojo."""
    p = Plano(1, 1, fondo="~")
    cubierta = {(x, z) for z, (x0, x1) in CUBIERTA_DE_ALVIDA.items() for x in range(x0, x1)}
    for x, z in cubierta:
        p.poner(x, z, "D")
    for x in range(*PASARELA_DE_ALVIDA):
        p.poner(x, 19, "=")
    a = []
    mar = MAR_DEL_MUNDO
    columnas = sorted({x for x, _ in cubierta})
    for x in columnas:
        norte = min(z for cx, z in cubierta if cx == x)
        sur = max(z for cx, z in cubierta if cx == x) + 1
        if x not in range(*PASARELA_DE_ALVIDA):
            a.append(("falda", "a_casco", x, x + 1, mar, 16.0, sur, 0.8))        # casco rojo
            a.append(("mata", "a_baranda", x + 0.5, sur - 0.04, 16, 11, 3, 16.0, (0, 5, 16, 16)))
        a.append(("pared", "a_borda", x, x + 1, 16.0, 27.0, norte))               # borda con troneras
    for x in columnas[::2]:
        norte = min(z for cx, z in cubierta if cx == x)
        sur = max(z for cx, z in cubierta if cx == x) + 1
        a.append(("mata", "a_poste", x + 0.08, norte + 0.12, 8, 16, 5, 22.0, (0, 0, 8, 16)))
        if x not in range(*PASARELA_DE_ALVIDA):
            a.append(("mata", "a_poste", x + 0.08, sur - 0.02, 8, 16, 5, 16.0, (0, 0, 8, 16)))

    def pieza(nombre, x, z, ancho, alto, huella=(), base=16.0, caida=None):
        a.append(("mata", "a_" + nombre, x, z, ancho, alto, round(alto * 0.42) if caida is None else caida,
                  base, (0, 0, ancho, alto)))
        p.bloqueos.update(huella)

    pieza("baupres", 3.9, 15.2, 64, 64, base=17.0)
    pieza("palo1", 11.3, 15.6, 64, 128, huella=((11, 15), (10, 15)), caida=46)
    pieza("palo2", 20.0, 15.6, 64, 128, huella=((20, 15), (19, 15)), caida=46)
    pieza("castillo", 26.4, 17.0, 128, 64, huella=[(x, z) for x in range(23, 30) for z in range(13, 17)])
    pieza("camarote", 26.8, 13.0, 128, 64, huella=[(x, z) for x in range(23, 30) for z in range(9, 13)], base=24.0)
    pieza("escalera", 23.4, 18.0, 32, 64, huella=((23, 17),))
    pieza("bote", 18.6, 17.9, 64, 32, huella=((17, 17), (18, 17), (19, 17), (20, 17)))
    # los barriles y las cajas son los 3D del juego (objetos3d.py), no recortes planos
    for tex, casillas in (("op_caja", ((22, 17), (9, 17), (10, 17), (12, 17), (14, 17), (8, 11), (9, 11))),
                          ("op_barril", ((13, 17), (17, 13), (18, 13), (7, 12)))):
        for x, z in casillas:
            a.append(("mata", tex, x + 0.5, z + 0.5, 16, 16, 8, 16.0, (0, 0, 16, 16)))
            p.bloqueos.add((x, z))
    pieza("cabrestante", 7.5, 15.9, 32, 32, huella=((7, 15),))
    for x in (12.3, 14.4, 17.6, 20.4):                                   # cañones de la banda sur
        a.append(("mata", "a_canon", x, 19.75, 16, 32, 9, 8.0, (0, 0, 16, 32)))
    for x in (14.3, 15.8, 17.3):                                         # y los de la borda norte
        pieza("canon", x, 11.8, 16, 32, huella=((int(x), 11),), base=12.0, caida=8)
    for nombre, x, z, ancho, fondo, lado in (("escotilla", 15.0, 14.0, 2, 2, 32), ("rejilla", 9.0, 13.0, 1, 1, 16),
                                             ("bodega", 21.6, 16.0, 1.3, 1.4, 16),
                                             ("pie_palo", 10.6, 14.7, 1.5, 1.5, 32), ("pie_palo", 19.4, 14.7, 1.5, 1.5, 32)):
        a.append(("losa", "a_" + nombre, x, z, ancho, fondo, 16.3, lado))

    # nadie se cae por la borda: el canto de la cubierta queda cerrado salvo junto a la pasarela
    pisable = cubierta | {(x, 19) for x in range(*PASARELA_DE_ALVIDA)}
    for x, z in cubierta:
        if any((x + dx, z + dz) not in pisable for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1))):
            p.bloqueos.add((x, z))
    p.puertas = {}
    return dict(nombre="Barco de Alvida", clave="alvida", mapa=67, mapa_nombre="MAP_CHERRYGROVE",
                matriz="map_matrix_0011", ancho=1, alto=1, rejilla=p.rejilla(), edificios=p.edificios,
                puertas=p.puertas, bloqueos=p.bloqueos, adornos=a, mar=mar, orilla=False)


# modelos de Shells Town
CASA_PUERTO, TABERNA_GRANDE, FARO, FUENTE, BARCO_VELA, TOLDO_AZUL, TOLDO_ROSA, ARCO = 41, 112, 113, 78, 119, 173, 174, 97


def shells_town():
    """El pueblo con la base de la Marina al norte, según el plano: faro arriba a la
    izquierda, patio de entrenamiento arriba a la derecha, plaza con fuente y puerto al sur."""
    p = Plano(2, 2)
    a = []
    # costa
    p.caja(0, 46, 9, 52, "a")
    p.caja(55, 46, 64, 52, "a")
    p.caja(0, 52, 64, 64, "~")
    for x, z in ((2, 55), (4, 60), (9, 57), (56, 54), (61, 58), (38, 61), (22, 61)):
        p.poner(x, z, "R")
    # calles y plaza
    for x0, z0, x1, z1 in ((6, 21, 58, 23), (6, 33, 58, 35), (6, 43, 58, 45), (6, 21, 8, 45), (56, 21, 58, 45),
                           (47, 21, 49, 45), (17, 21, 19, 45), (53, 17, 56, 21)):
        p.caja(x0, z0, x1, z1, ":")
    p.caja(24, 24, 40, 40, "#")
    p.caja(29, 13, 35, 50, "#")
    a.append(("losa", "op_escalera", 30, 16, 4, 5))
    # puerto: tablas y tres pantalanes
    p.caja(9, 46, 55, 52, "=")
    p.caja(30, 52, 34, 59, "=")
    p.caja(16, 52, 19, 56, "=")
    p.caja(45, 52, 48, 56, "=")
    # montañas y arboleda del fondo
    p.caja(0, 0, 4, 6, "M")
    p.caja(60, 0, 64, 6, "M")
    p.bosque(4, 0, 18, 4)
    p.bosque(46, 0, 60, 4)
    p.bosque(0, 6, 2, 44)
    p.bosque(62, 6, 64, 44)
    # base de la Marina: cuerpo, pabellón central con portón y dos torres
    for x in range(18, 46):
        for z in range(4, 13):
            p.bloqueos.add((x, z))
    p.edificio(NAVE_AZUL, 32.0, 10.0, 27, 6, 37, 13)         # el cuartel
    for x in (24.5, 39.5):                                   # los barracones
        p.edificio(CASA_PIZARRA, x, 10.75, int(x) - 2, 9, int(x) + 3, 13)
    for x in (20.5, 43.5):                                   # las torres
        p.edificio(TORRE, x, 9.5, int(x) - 1, 8, int(x) + 2, 12)
    # muro bajo de la explanada, con la entrada en el centro
    for x0, x1 in ((12, 29), (35, 46)):
        a.append(("muro", "op_muro", x0, x1, 16, 28, 17.0, 6))
        for x in range(x0, x1):
            p.bloqueos.add((x, 16))
    for x in (28.5, 35.5):
        a.append(("mata", "op_estandarte", x, 19.6, 16, 32, 10, 24.0, (0, 0, 16, 32)))
        a.append(("mata", "op_poste", x, 19.8, 8, 16, 4, 16.0, (0, 0, 8, 16)))
    for x in (28, 35):
        p.bloqueos.add((x, 19))
    for x in (13, 15, 22, 25, 38, 41, 44):
        p.arbol(x, 17)
    # faro, con su valla
    p.objeto(FARO, 7, 9, huella=tuple((dx, dz) for dx in range(-2, 3) for dz in range(-1, 3)))
    p.valla(4, 6, 12, 15, puerta=(8, 14))
    p.poner(7, 14, "."), p.poner(8, 14, ".")
    p.caja(8, 14, 9, 21, ":")
    # patio de entrenamiento
    p.caja(48, 5, 61, 17, "a")
    p.valla(47, 4, 62, 18, puerta=(54, 17))
    for x in (53, 55):
        p.poner(x, 17, "a")
    p.objeto(ARCO, 54, 17, huella=((-3, 0), (-2, 0), (2, 0), (3, 0)))
    for x, z in ((50, 7), (50, 9), (50, 11), (58, 7), (58, 9), (58, 11), (53, 7), (55, 7)):
        a.append(("mata", "op_poste", x + 0.5, z + 0.8, 8, 16, 4, 16.0, (0, 0, 8, 16)))
        p.bloqueos.add((x, z))
    # taberna de Ririka
    p.caja(10, 25, 17, 30, ".")
    for x in range(10, 17):
        for z in range(25, 29):
            p.bloqueos.add((x, z))
    p.edificios.append((TABERNA_GRANDE, 13.3, 27.5))
    p.puertas["taberna"] = (15, 29)
    p.caja(15, 30, 16, 33, ":")
    for x in (10, 16):
        a.append(("mata", "op_barril", x + 0.5, 29.8, 14, 16, 8, 16.0, (0, 0, 16, 16)))
        p.bloqueos.add((x, 29))
    # casas
    for x, k, nombre in ((23, 29, "casa1"), (43, 29, "casa2"), (52, 27, "casa3"), (61, 30, "casa4"),
                         (12, 39, "casa5"), (23, 39, "casa6"), (43, 39, "casa7"), (52, 39, "casa8"),
                         (61, 40, "casa9")):
        p.casa(CASA_PUERTO, x - 1, k, nombre)
    # almacenes del puerto y puestos
    for x in (14, 24, 41, 52):
        p.casa(CASA_PUERTO, x, 47, "almacen%d" % x)
    p.objeto(TOLDO_ROSA, 9, 48, huella=((-2, 0), (-1, 0), (0, 0), (1, 0)))
    p.objeto(TOLDO_AZUL, 58, 48, huella=((-2, 0), (-1, 0), (0, 0), (1, 0)))
    # huerto
    p.caja(10, 36, 16, 40, ".")
    # fuente con su arriate, faroles y bancos
    p.objeto(FUENTE, 31, 30, huella=tuple((dx, dz) for dx in range(-1, 2) for dz in range(-1, 2)))
    for x, z in ((25, 25), (38, 25), (25, 38), (38, 38), (27, 50), (36, 50)):
        p.objeto(FAROL, x, z)
    for x, z in ((26, 27), (36, 27), (26, 37), (36, 37)):
        p.edificios.append((BANCO, x + 1.0, z + 0.5))
        p.bloqueos.update(((x, z), (x + 1, z)))
    # cajas y barriles del muelle, barcas
    for x, z, alto in ((19, 46, 14), (20, 46, 10), (36, 46, 12), (37, 46, 14), (47, 49, 12), (10, 51, 10)):
        a.append(("cubo", "op_caja", x, z, alto))
        p.bloqueos.add((x, z))
    for x, z in ((18, 49), (29, 46), (46, 46), (54, 49)):
        a.append(("mata", "op_barril", x + 0.5, z + 0.8, 14, 16, 8, 16.0, (0, 0, 16, 16)))
        p.bloqueos.add((x, z))
    p.objeto(CARTEL, 28, 23)
    p.objeto(CARTEL, 36, 20)
    # árboles sueltos y flores
    for x, z in ((3, 17), (10, 18), (50, 19), (59, 19), (2, 25), (59, 25), (20, 25), (45, 25), (9, 30),
                 (50, 30), (20, 36), (59, 35), (2, 37), (45, 36), (9, 24), (21, 12), (50, 41), (10, 41)):
        if all(p.g[z + j][x + i] == "." and (x + i, z + j) not in p.bloqueos for i in (0, 1) for j in (0, 1)):
            p.arbol(x, z)
    p.flores(4, 5, 60, 45, 0.06, 5)
    for x, z in p.puertas.values():
        p.poner(x, z + 1, ":")
    puertas = {"taberna": p.puertas["taberna"]}            # las demás casas, por ahora cerradas
    for x, z in p.puertas.values():
        if (x, z) != puertas["taberna"]:
            p.bloqueos.add((x, z))
    return dict(nombre="Shells Town", clave="shells", mapa=73, mapa_nombre="MAP_VIOLET", matriz="map_matrix_0009",
                ancho=2, alto=2, rejilla=p.rejilla(), edificios=p.edificios, puertas=puertas,
                bloqueos=p.bloqueos, adornos=a)


CASA_ALCALDE = 165


def pieza(a, p, tex, x, z, ancho, alto, caida=8, base=16.0, ocupa=((0, 0),)):
    """Un objeto plano (cartel inclinado) apoyado en la casilla (x, z)."""
    a.append(("mata", tex, x + 0.5, z + 0.8, ancho, alto, caida, base, (0, 0, ancho, alto)))
    p.bloqueos.update((x + dx, z + dz) for dx, dz in ocupa)


def orange_town():
    """El puerto de la ciudad naranja según el plano: campamento arriba, casa del alcalde,
    la taberna grande, la plaza con sus árboles, el patio del circo y los tres muelles."""
    p = Plano(2, 2)
    a = []
    p.caja(0, 47, 64, 64, "~")
    for x, z in ((2, 49), (5, 52), (58, 50), (61, 53), (60, 48), (8, 48), (55, 57)):
        p.poner(x, z, "R")
    # suelo: la ciudad entera va empedrada
    p.caja(3, 17, 61, 47, "#")
    p.caja(27, 2, 40, 10, ":")
    # terrazas con sus escaleras
    for z in (10, 16):
        p.caja(0, z, 64, z + 1, "M")
    for x0, x1, z in ((30, 34, 10), (29, 33, 16), (10, 13, 16), (52, 55, 16), (53, 56, 10)):
        p.caja(x0, z, x1, z + 1, ".")
        a.append(("losa", "op_escalera", x0, z - 1, x1 - x0, 3))
    p.bosque(0, 0, 22, 10)
    p.bosque(44, 0, 52, 10)
    p.bosque(56, 0, 64, 10)
    p.bosque(0, 11, 2, 46)
    p.bosque(62, 11, 64, 46)
    for x in (16, 20, 38, 42, 46, 60):
        p.arbol(x, 12)
    # campamento de lo alto
    p.valla(22, 1, 45, 10, puerta=(31, 9))
    p.poner(32, 9, ":"), p.poner(33, 9, ":")
    for x, z in ((26, 3), (29, 2), (36, 3), (40, 4)):
        a.append(("mata", "op_tienda", x + 0.5, z + 0.9, 52, 44, 16, 16.0, (0, 0, 32, 32)))
        p.bloqueos.update((x + dx, z) for dx in (-1, 0, 1))
    for x, z in ((19, 5), (43, 6), (25, 7), (41, 7)):
        pieza(a, p, "op_caja", x, z, 16, 16)
    # casa del alcalde, tras su verja de piedra
    p.caja(5, 11, 17, 16, ".")
    p.caja(7, 11, 15, 14, "B")
    p.edificios.append((CASA_ALCALDE, 11.0, 12.8))
    for x0, x1 in ((4, 10), (13, 18)):
        a.append(("muro", "op_muro", x0, x1, 16, 28, 16.0, 6))
    # la taberna grande
    p.caja(21, 18, 31, 24, "B")
    p.edificios.append((TABERNA_GRANDE, 26.0, 21.5))
    for x, z in ((20, 22), (31, 22), (20, 23), (31, 23), (21, 24), (30, 24)):
        pieza(a, p, "op_barril", x, z, 16, 16)
    # patio del circo: carpa, cañón, balas y la bandera
    p.caja(36, 17, 49, 27, "a")
    for x0, x1 in ((36, 41), (44, 49)):
        a.append(("muro", "op_muro", x0, x1, 16, 26, 27.0, 5))
        p.bloqueos.update((x, 26) for x in range(x0, x1))
    a.append(("mata", "op_circo", 44.5, 20.0, 16, 16, 8, 16.0, (0, 0, 16, 16)))    # la carpa (objetos3d.py)
    p.bloqueos.update((x, z) for x in range(43, 47) for z in range(18, 22))
    for x in (39, 40):                                                   # los cañones de la lámina
        pieza(a, p, "a_canon", x, 21, 16, 32)
    pieza(a, p, "op_caja", 37, 23, 16, 16)
    # casas: izquierda (librería y tienda de mascotas entre ellas) y derecha
    for x, k in ((6, 20), (6, 27), (10, 25), (17, 24), (7, 34), (11, 38), (6, 43), (52, 20), (58, 22),
                 (59, 28), (48, 32), (44, 34), (47, 39), (59, 41), (52, 41)):
        p.casa(CASA_PUERTO, x, k)
    libreria = (16, 25)                 # la casa de Poro es la única que se abre
    for x, z in p.puertas.values():
        if (x, z) != libreria:
            p.bloqueos.add((x, z))
    p.puertas = {"libreria": libreria}
    # toldos de la tienda y del mercado
    for x, k in ((11, 38), (17, 24), (44, 34)):
        a.append(("mata", "op_toldo", x + 0.0, k + 2.2, 48, 16, 6, 38.0, (0, 0, 48, 16)))
    for x, z in ((53, 33), (58, 33), (54, 37)):
        p.objeto(TOLDO_ROSA, x, z, huella=((-2, 0), (-1, 0), (0, 0), (1, 0)))
    # plaza: árboles en sus alcorques, faroles, bancos, parterres y barricadas
    for x, z in ((24, 28), (38, 28), (20, 36), (40, 36)):
        p.caja(x, z, x + 2, z + 2, ".")
        p.arbol(x, z)
    for x, z in ((22, 29), (36, 29), (18, 31), (43, 31), (18, 39), (25, 39), (37, 39), (43, 39)):
        p.objeto(FAROL, x, z)
    for x, z in ((20, 30), (40, 30), (22, 40), (40, 40)):
        p.edificios.append((BANCO, x + 1.0, z + 0.5))
        p.bloqueos.update(((x, z), (x + 1, z)))
    for x, z in ((18, 28), (27, 29), (33, 29), (29, 38), (34, 38)):
        p.caja(x, z, x + 2, z + 1, "F")
    # muelle de piedra y los tres pantalanes
    for x0, x1 in ((0, 13), (16, 30), (34, 46), (49, 64)):
        a.append(("pared", "op_muro", x0, x1, 8.0, 16.0, 47.0))
    for x0, x1, z1 in ((13, 16, 55), (30, 34, 58), (46, 49, 55)):
        p.caja(x0, 47, x1, z1, "=")
    for x, z in ((6, 45), (9, 46), (19, 45), (20, 45), (26, 46), (38, 45), (41, 46), (55, 45)):
        pieza(a, p, "op_caja", x, z, 16, 16)
    p.objeto(CARTEL, 28, 25)
    p.flores(2, 2, 62, 16, 0.08, 7)
    return dict(nombre="Orange Town", clave="orange", mapa=74, mapa_nombre="MAP_AZALEA", matriz="map_matrix_0001",
                ancho=2, alto=2, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=a)


TIENDA = 118


def acantilados(p, a, mar, alto_de="#:.,fFhHvrTtBa"):
    """Pone la cara de roca bajo cada borde de tierra que da al agua por el sur."""
    for z in range(p.h - 1):
        x = 0
        while x < p.w:
            if p.g[z][x] in alto_de and p.g[z + 1][x] == "~":
                x1 = x
                while x1 < p.w and x1 - x < 6 and p.g[z][x1] in alto_de and p.g[z + 1][x1] == "~":
                    x1 += 1
                a.append(("muro", "op_roca", x, x1, int(mar), 16, float(z + 1), 0))
                x = x1
            else:
                x += 1


def villa_syrup():
    """Isla con la aldea a la izquierda, la mansión de Kaya en el centro-derecha y el bosque
    al este, según el plano. Se llega por la playa del sur."""
    p = Plano(3, 2, fondo="~")
    a = []
    mar = 4.0
    # contorno de la isla: (fila inicial, fila final, x inicial, x final)
    for z0, z1, x0, x1 in ((6, 10, 16, 34), (6, 10, 44, 70), (6, 8, 80, 93), (10, 14, 12, 34), (10, 14, 44, 76),
                           (8, 14, 78, 94), (14, 20, 6, 34), (14, 20, 44, 94), (20, 46, 2, 94), (46, 50, 5, 90),
                           (50, 52, 14, 62), (50, 52, 72, 84)):
        p.caja(x0, z0, x1, z1, ".")
    # playas y caminos
    p.caja(32, 6, 46, 20, ".")
    p.caja(28, 2, 50, 8, "a")
    p.caja(36, 6, 42, 20, ":")
    for z in range(9, 18):                              # las empalizadas del paso del norte
        p.poner(35, z, "v")
        p.poner(42, z, "v")
    p.caja(28, 18, 49, 22, ":")
    p.caja(37, 20, 40, 52, ":")
    p.caja(26, 52, 52, 58, "a")
    for x0, z0, x1, z1 in ((20, 29, 50, 31), (20, 38, 66, 40), (20, 46, 52, 47), (20, 29, 22, 47), (50, 29, 52, 40),
                           (5, 36, 22, 37), (62, 33, 65, 40), (80, 12, 82, 30), (80, 29, 88, 31), (86, 30, 88, 44)):
        p.caja(x0, z0, x1, z1, ":", solo=".")
    a.append(("losa", "op_escalera", 37, 48, 3, 4))
    a.append(("losa", "op_escalera", 62, 33, 3, 4))
    for x, z in ((3, 57), (10, 55), (21, 55), (56, 56), (68, 57), (93, 52), (24, 4), (54, 4), (1, 12), (92, 4)):
        p.poner(x, z, "R")
    # aldea
    for x, k in ((9, 32), (24, 25), (35, 26), (46, 26), (27, 34), (48, 37), (32, 43), (46, 43)):
        p.casa(CASA_PUERTO, x, k)
    p.caja(33, 31, 37, 36, "B")
    p.edificios.append((TIENDA, 35.0, 34.0))
    for x, z in ((33, 36), (37, 35), (26, 26), (43, 25), (51, 27), (7, 33), (29, 44)):
        pieza(a, p, "op_barril", x, z, 16, 16)
    for x, z in ((34, 36), (44, 27), (12, 33), (30, 44), (36, 55), (35, 55)):
        pieza(a, p, "op_caja", x, z, 16, 16)
    # el árbol grande y su cercado, y el huerto
    for x, z in ((12, 26), (14, 26), (13, 24), (15, 28)):
        p.arbol(x, z)
    p.valla(4, 27, 20, 36, puerta=(12, 35))
    p.poner(13, 35, ".")
    p.caja(12, 42, 19, 46, "H")
    p.valla(11, 41, 20, 47, puerta=(19, 44))
    # la mansión de Kaya con su verja
    for x in range(53, 73):
        for z in range(17, 24):
            p.bloqueos.add((x, z))
    p.edificios.append((VILLA_VERDE, 63.0, 22.0))
    for x, modelo in ((56.0, CASA_GABLETE), (70.0, CASA_GABLETE_2)):
        p.edificios.append((modelo, x, 21.75))
    p.caja(62, 24, 65, 33, "#")
    p.caja(54, 25, 61, 27, "F")
    p.caja(66, 25, 72, 27, "F")
    for x0, x1 in ((52, 61), (66, 74)):
        a.append(("muro", "op_muro", x0, x1, 16, 30, 33.0, 6))
        p.bloqueos.update((x, 32) for x in range(x0, x1))
    for x in (52, 73):
        for z in range(14, 32):
            p.poner(x, z, "v")
    for x, z in ((53, 14), (53, 28), (71, 28), (70, 12)):
        p.arbol(x, z)
    for x in (60.5, 65.5):
        p.edificios.append((FAROL, x, 33.6))
    p.objeto(CARTEL, 35, 49)
    p.objeto(CARTEL, 60, 35)
    # bosque del este y árboles de la aldea
    for z in range(8, 48, 3):
        for x in range(74 + (z % 2) * 2, 92, 4):
            if all(p.g[z + j][x + i] == "." for i in (0, 1) for j in (0, 1)):
                p.arbol(x, z)
    for x, z in ((18, 7), (24, 7), (30, 7), (45, 7), (52, 7), (60, 7), (14, 11), (22, 12), (8, 15), (18, 16),
                 (28, 15), (46, 14), (50, 17), (4, 21), (8, 24), (18, 21), (30, 23), (41, 23), (4, 30), (42, 32),
                 (4, 40), (7, 44), (22, 42), (24, 48), (30, 48), (42, 48), (48, 48), (56, 42), (62, 44),
                 (68, 41), (70, 36), (56, 46), (66, 47), (16, 48), (90, 46)):
        if all(p.g[z + j][x + i] == "." and (x + i, z + j) not in p.bloqueos for i in (0, 1) for j in (0, 1)):
            p.arbol(x, z)
    p.flores(4, 8, 90, 50, 0.05, 9)
    for x, z in p.puertas.values():
        p.bloqueos.add((x, z))
    mansion = (63, 23)                  # la puerta de la mansión se abre
    p.bloqueos.discard(mansion)
    p.puertas = {"mansion": mansion}
    acantilados(p, a, mar)
    return dict(nombre="Villa Syrup", clave="syrup", mapa=78, mapa_nombre="MAP_ECRUTEAK", matriz="map_matrix_0033",
                ancho=3, alto=2, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=a, mar=mar, orilla=False)


def cucharon_dorado():
    """El restaurante flotante: diseño propio. Una gabarra de casco azul con el comedor de
    madera y teja naranja en el centro, mesas en cubierta y dos pantalanes al sur."""
    p = Plano(2, 1, fondo="~")
    filas = {z: (12, 52) for z in range(7, 23)}
    filas.update({7: (16, 48), 8: (14, 50), 21: (14, 50), 22: (16, 48)})
    for z, (x0, x1) in filas.items():
        p.caja(x0, z, x1, z + 1, "d")
    p.caja(19, 23, 23, 29, "=")
    p.caja(41, 23, 45, 29, "=")
    a = []
    mar = 4.0
    for x in range(12, 52):                                   # casco y barandillas
        sur = max(z for z, (x0, x1) in filas.items() if x0 <= x < x1) + 1
        norte = min(z for z, (x0, x1) in filas.items() if x0 <= x < x1)
        a.append(("pared", "op_casco_azul", x, x + 1, mar, 16.0, float(sur)))
        a.append(("mata", "fence_b", x + 0.5, norte + 0.1, 16, 12, 6, 16.0, (8, 4, 24, 16)))
        if not (19 <= x < 23 or 41 <= x < 45):
            a.append(("mata", "fence_b", x + 0.5, sur - 0.05, 16, 8, 3, 16.0, (8, 4, 24, 12)))
    # el comedor: dos alas y el cuerpo central, más alto
    p.edificio(LONJA, 34.0, 12.0, 23, 8, 41, 16)
    for x in (35, 39):
        p.edificios.append((FAROL, x + 0.5, 16.2))
    # mesas de la terraza
    for x, z in ((15, 11), (18, 14), (15, 18), (20, 19), (26, 19), (37, 19), (43, 19), (48, 18), (45, 14), (48, 11)):
        pieza(a, p, "op_mesa", x, z, 30, 22, ocupa=((0, 0), (-1, 0), (1, 0)))
    for x, z in ((13, 9), (13, 20), (50, 20), (50, 9), (22, 9), (41, 9)):
        pieza(a, p, "op_barril", x, z, 14, 16)
    for x, z in ((14, 8), (49, 8), (42, 9)):
        pieza(a, p, "op_caja", x, z, 14, 14)
    # dos mástiles con gallardetes
    for x in (17, 46):
        p.bloqueos.add((x, 9))
        a.append(("mata", "op_palo", x + 0.5, 9.8, 8, 88, 34, 16.0, (0, 0, 8, 64)))
        a.append(("mata", "op_vela", x + 0.5, 9.9, 26, 18, 8, 72.0, (0, 0, 32, 32)))
    p.puertas = {"comedor": (37, 15)}
    p.bloqueos.discard((37, 15))
    return dict(nombre="El Cucharón Dorado", clave="cucharon", mapa=87, mapa_nombre="MAP_MAHOGANY",
                matriz="map_matrix_0036", ancho=2, alto=1, rejilla=p.rejilla(), edificios=p.edificios,
                puertas=p.puertas, bloqueos=p.bloqueos, adornos=a, mar=mar, orilla=False)


def isla_conomi():
    """La isla del naranjal, según el plano: aldea al oeste, huerto de naranjos, lápida en lo
    alto, arrozales, ruinas al sur, muelles al sureste y la fortaleza del canal (diseño propio)."""
    p = Plano(3, 2, fondo="~")
    a = []
    mar = 4.0
    for z0, z1, x0, x1 in ((2, 4, 34, 70), (4, 8, 28, 72), (8, 12, 20, 64), (10, 16, 8, 64), (16, 22, 4, 62),
                           (22, 30, 2, 58), (30, 36, 4, 60), (36, 44, 8, 94), (44, 46, 14, 92),
                           (46, 52, 24, 60), (52, 58, 26, 58), (58, 60, 32, 48), (10, 30, 66, 94)):
        p.caja(x0, z0, x1, z1, ".")
    for x, z in ((1, 40), (4, 48), (10, 52), (19, 56), (64, 56), (93, 4), (20, 3), (76, 4), (64, 24), (90, 60)):
        p.poner(x, z, "R")
    # playas
    p.caja(3, 24, 7, 36, "a", solo=".")
    p.caja(26, 56, 58, 58, "a", solo=".")
    p.caja(14, 44, 24, 46, "a", solo=".")

    # caminos: aldea, camino grande, subida a la lápida, bajada a las ruinas y muelles
    for x0, z0, x1, z1 in ((6, 27, 28, 29), (6, 34, 28, 36), (26, 14, 28, 36), (27, 38, 84, 40), (26, 34, 28, 40),
                           (44, 4, 46, 40), (40, 40, 42, 54), (72, 40, 75, 44), (29, 20, 30, 23), (29, 22, 45, 23),
                           (34, 52, 52, 54)):
        p.caja(x0, z0, x1, z1, ":", solo=".")
    # el río y su puente
    p.caja(31, 30, 34, 46, "~")
    p.caja(31, 38, 34, 40, "=")
    # terrazas de la colina de la lápida
    for z, x0, x1, paso in ((9, 34, 64, 44), (14, 40, 60, 44)):
        p.caja(x0, z, x1, z + 1, "M")
        p.caja(paso, z, paso + 2, z + 1, ":")
        a.append(("losa", "op_escalera", paso, z - 1, 2, 3))
    a.append(("mata", "op_lapida", 50.5, 5.8, 32, 32, 8, 16.0, (0, 0, 32, 32)))
    p.bloqueos.add((50, 5))
    p.arbol(52, 3)
    p.flores(47, 3, 57, 8, 0.6, 11)

    # aldea
    for x, k in ((9, 24), (16, 24), (22, 24), (9, 31), (16, 31), (22, 31)):
        p.casa(CASA_PUERTO, x, k)
    for x, z in ((12, 28), (19, 35), (24, 27)):
        pieza(a, p, "op_barril", x, z, 16, 16)
    # la casa del naranjal y su huerta
    p.casa(CASA_PUERTO, 30, 18, "casa_nami")
    p.caja(34, 17, 38, 21, "H")
    for z in (12, 16, 20):
        for x in range(9, 41, 4):
            if all(p.g[z + j][x + i] == "." and (x + i, z + j) not in p.bloqueos for i in (0, 1) for j in (0, 1)):
                a.append(("mata", "op_naranjo", x + 1.0, z + 1.8, 56, 56, 16, 16.0, (4, 8, 60, 64)))
                p.bloqueos.update((x + i, z + j) for i in (0, 1) for j in (0, 1))
    # arrozales
    for x0, z0 in ((11, 36), (15, 36), (19, 36), (23, 36), (11, 41), (15, 41), (19, 41), (23, 41),
                   (48, 41), (52, 41), (56, 41), (48, 31), (52, 31), (48, 34), (52, 34)):
        alto = 2 if z0 in (31, 34, 36) else 3
        a.append(("losa", "op_arrozal", x0, z0, 3, alto))
        p.bloqueos.update((x0 + i, z0 + j) for i in range(3) for j in range(alto))

    # la fortaleza del canal: recinto de sillares, estanque y torre de tres alturas
    p.caja(68, 12, 92, 28, "#")
    p.caja(72, 20, 79, 25, "~")
    p.caja(82, 20, 88, 25, "~")
    p.caja(80, 28, 84, 37, "#")
    for x0, x1, z in ((67, 80, 28.0), (84, 93, 28.0), (68, 74, 12.0), (86, 92, 12.0)):
        a.append(("muro", "op_sillar", x0, x1, 16, 46, z, 7))
    p.bloqueos.update((x, 27) for x in list(range(67, 80)) + list(range(84, 93)))
    for x in (67, 92):
        for z in range(12, 27):
            a.append(("cubo", "op_sillar", x, z, 26))
            p.bloqueos.add((x, z))
    for x in (79, 84):
        a.append(("cubo", "op_sillar", x, 27, 46))
    for x in (70.5, 76.5, 87.5):
        a.append(("mata", "op_olas", x, 28.1, 32, 24, 4, 20.0, (0, 0, 32, 24)))
    for x in range(74, 86):
        for z in range(12, 17):
            p.bloqueos.add((x, z))
    p.edificios.append((PAGODA, 80.0, 16.0))
    for x in (73.5, 86.5):
        p.edificio(CASA_PIZARRA, x, 15.0, int(x) - 2, 13, int(x) + 3, 17)
    for x, z in ((69, 14), (69, 24), (90, 14), (90, 24), (71, 18), (89, 18)):
        a.append(("mata", "op_palmera", x + 0.5, z + 0.8, 56, 64, 16, 16.0, (4, 0, 60, 64)))
        p.bloqueos.add((x, z))
    for x, z in ((73, 27), (88, 26)):
        pieza(a, p, "op_barril", x, z - 1, 16, 16)

    # las ruinas del pueblo del sur
    for modelo, x, z in ((RUINA_1, 34.0, 48.0), (RUINA_2, 50.0, 48.0)):
        p.edificio(modelo, x, z, int(x) - 3, 46, int(x) + 3, 51)
    for x, z in ((30, 56), (46, 57), (54, 57), (38, 49)):
        p.objeto(ROCA_PARDA, x, z)
    for x, z in ((36, 56), (44, 55), (52, 56), (33, 55), (45, 49), (55, 50)):
        p.objeto(TOCON, x, z)
    # muelles
    p.caja(66, 44, 90, 46, "=")
    p.caja(72, 44, 75, 56, "=")
    p.caja(80, 44, 83, 56, "=")
    p.casa(CASA_PUERTO, 66, 40)
    for x, z, alto in ((69, 44, 14), (70, 44, 10), (77, 44, 12), (86, 44, 14), (87, 44, 10)):
        a.append(("cubo", "op_caja", x, z, alto))
        p.bloqueos.add((x, z))
    p.caja(1, 36, 8, 38, "=")

    for x, z in ((6, 22), (13, 21), (25, 22), (5, 33), (19, 22), (58, 20), (60, 27), (57, 33), (10, 44), (20, 45),
                 (28, 53), (57, 54), (38, 57), (90, 40), (62, 36), (86, 36), (31, 6), (66, 3)):
        if p.g[z][x] in ".a" and (x, z) not in p.bloqueos:
            a.append(("mata", "op_palmera", x + 0.5, z + 0.8, 56, 64, 16, 16.0, (4, 0, 60, 64)))
            p.bloqueos.add((x, z))
    for x0, z0, x1, z1 in ((34, 2, 44, 8), (56, 2, 68, 8), (22, 8, 34, 10), (48, 16, 62, 30), (48, 10, 62, 13),
                           (34, 24, 43, 36), (10, 10, 24, 11), (86, 30, 94, 30), (58, 30, 62, 36)):
        p.bosque(x0, z0, x1, z1)
    p.objeto(CARTEL, 30, 36)
    p.objeto(CARTEL, 77, 36)
    p.objeto(CARTEL, 43, 48)
    p.flores(4, 8, 62, 56, 0.04, 13)
    for k, (x, z) in list(p.puertas.items()):
        p.poner(x, z + 1, ":")
    casa = p.puertas["casa_nami"]
    for x, z in list(p.puertas.values()):
        if (x, z) != casa:
            p.bloqueos.add((x, z))
    fuerte = (80, 17)
    p.bloqueos.discard(fuerte)
    p.puertas = {"casa_nami": casa, "fortaleza": fuerte}
    acantilados(p, a, mar)
    return dict(nombre="Isla Conomi", clave="conomi", mapa=75, mapa_nombre="MAP_CIANWOOD", matriz="map_matrix_0038",
                ancho=3, alto=2, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=a, mar=mar, orilla=False)


def isla_loguetown():
    """El gran puerto antes de la Grand Line, según el plano: cuartel de la Marina al norte, la
    plaza con su tarima, calles de tiendas, el arco de entrada y los muelles (diseño propio)."""
    p = Plano(3, 2, fondo="~")
    a = []
    p.caja(0, 0, 96, 54, ".")
    p.caja(8, 12, 88, 54, "#")
    # montes del fondo, terrazas y arboleda de los lados
    p.caja(0, 0, 96, 2, "M")
    for x0, x1, paso in ((8, 24, 14), (72, 88, 80)):
        p.caja(x0, 11, x1, 12, "M")
        p.caja(paso, 11, paso + 2, 12, ".")
        a.append(("losa", "op_escalera", paso, 10, 2, 3))
    p.bosque(0, 2, 24, 10)
    p.bosque(72, 2, 96, 10)
    p.bosque(0, 10, 8, 46)
    p.bosque(88, 10, 96, 46)

    # el cuartel de la Marina
    p.bloqueos.update((x, z) for x in range(36, 60) for z in range(3, 12))
    p.edificio(NAVE_AZUL, 48.0, 9.0, 43, 5, 53, 12)
    for x in (40.5, 55.5):
        p.edificio(CASA_PIZARRA, x, 10.0, int(x) - 2, 8, int(x) + 3, 12)
    for x in (36.5, 59.5):
        p.edificio(CASA_PIZARRA, x, 10.0, int(x) - 2, 8, int(x) + 3, 12)
    for x in (32.5, 63.5):
        p.edificio(TORRE, x, 9.0, int(x) - 1, 8, int(x) + 2, 12)
    for x0, x1 in ((24, 31), (34, 38), (58, 62), (65, 72)):
        a.append(("muro", "op_muro", x0, x1, 16, 40, 12.0, 6))
    p.bloqueos.update((x, 11) for x in range(24, 72))
    a.append(("losa", "op_escalera", 46, 12, 4, 4))
    for x in (43, 52):
        pieza(a, p, "op_estandarte", x, 14, 16, 32, 8, 20.0)

    # la plaza y su tarima: la campana que despide a los barcos
    p.edificio(ATALAYA, 48.0, 24.5, 47, 23, 49, 26)
    for x, z in ((41, 20), (44, 20), (51, 20), (54, 20), (41, 24), (54, 24), (41, 29), (44, 30), (51, 30), (54, 29)):
        pieza(a, p, "op_poste", x, z, 8, 16, 4)
    for x, z in ((38, 18), (55, 18), (38, 32), (57, 32), (26, 45), (70, 45), (44, 52), (52, 52)):
        p.objeto(FAROL, x, z)

    # tiendas del norte; solo se abren la armería, el bar y la cocina
    p.casa(CASA_PUERTO, 16, 19, "armeria")
    p.casa(CASA_AZUL, 24, 19)
    p.casa(CASA_TEJA_ROJA, 32, 19)
    p.casa(CASA_TEJA_ROJA, 66, 19, "bar_raoul")
    p.casa(CASA_AZUL, 74, 19)
    p.casa(CASA_PUERTO, 82, 19, "cocina")
    for tex, x in (("op_espada", 16), ("op_jarra", 66), ("op_cocina", 82)):
        a.append(("mata", tex, x + 0.0, 21.2, 32, 16, 4, 38.0, (0, 0, 32, 16)))
    for x in (24, 32, 74):
        a.append(("mata", "op_toldo", x + 0.0, 21.2, 48, 16, 6, 36.0, (0, 0, 48, 16)))

    # la fuente al oeste y el mercado al este
    p.objeto(FUENTE, 22, 31, huella=tuple((dx, dz) for dx in range(-1, 2) for dz in range(-1, 2)))
    for x, z in ((18, 30), (26, 30), (18, 33), (26, 33)):
        p.edificios.append((BANCO, x + 1.0, z + 0.5))
        p.bloqueos.update(((x, z), (x + 1, z)))
    for tol, x, z in ((TOLDO_ROSA, 66, 29), (TOLDO_AZUL, 73, 29), (TOLDO_ROSA, 80, 29),
                      (TOLDO_AZUL, 66, 34), (TOLDO_ROSA, 73, 34), (TOLDO_AZUL, 80, 34)):
        p.objeto(tol, x, z, huella=((-2, 0), (-1, 0), (0, 0), (1, 0)))
    for x, z in ((69, 31), (77, 31), (83, 36), (62, 36)):
        pieza(a, p, "op_caja", x, z, 16, 16)

    # barrios del sur
    for modelo, x, k in ((CASA_PUERTO, 14, 28), (CASA_AZUL, 34, 28), (CASA_TEJA_ROJA, 14, 40), (CASA_VERDE, 22, 40),
                         (CASA_PUERTO, 30, 40), (CASA_AZUL, 62, 41), (CASA_TEJA_ROJA, 70, 41), (CASA_VERDE, 78, 41),
                         (CASA_PUERTO, 60, 28),
                         (CASA_PUERTO, 10, 19), (CASA_TEJA_ROSA, 59, 19), (CASA_AZUL, 11, 34), (CASA_TEJA_ROSA, 38, 40),
                         (CASA_TEJA_ROSA, 56, 40), (CASA_PUERTO, 32, 23), (CASA_TEJA_ROJA, 85, 28)):
        p.casa(modelo, x, k)
    # el arco del puerto
    for x0, x1 in ((34, 46), (50, 62)):
        a.append(("muro", "op_muro", x0, x1, 16, 56, 46.0, 8))
        p.bloqueos.update((x, 45) for x in range(x0, x1))
    p.edificios.append((ARCO_BLANCO, 48.0, 46.0))
    for x in (43.5, 52.5):
        a.append(("mata", "op_estandarte", x, 46.2, 16, 32, 4, 18.0, (0, 0, 16, 32)))

    # muelle y pantalanes, barcas y faro
    for x0, x1, z1 in ((14, 17, 60), (30, 33, 60), (46, 50, 62), (64, 67, 60), (80, 83, 60)):
        p.caja(x0, 54, x1, z1, "=")
    for x0, x1 in ((8, 14), (17, 30), (33, 46), (50, 64), (67, 80), (83, 88)):
        a.append(("pared", "op_muro", x0, x1, 8.0, 16.0, 54.0))
    for x, z, alto in ((19, 52, 14), (20, 52, 10), (40, 52, 12), (58, 52, 14), (59, 52, 10), (75, 52, 12)):
        a.append(("cubo", "op_caja", x, z, alto))
        p.bloqueos.add((x, z))
    for x, z in ((12, 52), (28, 52), (62, 52), (85, 52)):
        pieza(a, p, "op_barril", x, z, 16, 16)
    p.caja(89, 50, 96, 58, ".")
    p.objeto(FARO, 92, 53, huella=tuple((dx, dz) for dx in range(-2, 3) for dz in range(-1, 3)))
    for x, z in ((1, 56), (5, 60), (11, 58), (23, 62), (56, 62), (73, 61), (88, 59), (95, 60), (87, 56)):
        p.poner(x, z, "R")

    for x, z in ((39, 14), (56, 14), (10, 15), (84, 15), (84, 24), (10, 46),
                 (38, 26), (56, 26), (86, 46)):
        if all(p.g[z + j][x + i] in "#." and (x + i, z + j) not in p.bloqueos for i in (0, 1) for j in (0, 1)):
            p.caja(x, z, x + 2, z + 2, ".")
            p.arbol(x, z)
    p.objeto(CARTEL, 44, 49)
    p.objeto(CARTEL, 43, 28)
    p.flores(2, 2, 94, 11, 0.08, 17)
    abren = ("armeria", "bar_raoul", "cocina")
    puertas = {n: p.puertas[n] for n in abren}
    for x, z in p.puertas.values():
        p.poner(x, z + 1, ":")
        if (x, z) not in puertas.values():
            p.bloqueos.add((x, z))
    p.puertas = puertas
    return dict(nombre="Loguetown", clave="loguetown", mapa=76, mapa_nombre="MAP_GOLDENROD", matriz="map_matrix_0040",
                ancho=3, alto=2, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=a)


def _rocas(p, x, z, alto=2):
    """Segundo escalón donde el acantilado es ancho."""
    for j in range(p.h):
        for i in range(p.w):
            if p.g[j][i] == "Q" and all(p.g[min(max(j + dj, 0), p.h - 1)][min(max(i + di, 0), p.w - 1)] in "Qq"
                                        for di in range(-x, x + 1) for dj in range(-alto, z + 1)):
                p.g[j][i] = "q"
    r = random.Random(5)
    salto = [r.randrange(4) for _ in range(p.w // 3 + 1)]
    for j in range(p.h):
        for i in range(p.w):
            if p.g[j][i] == "q" and (j + salto[i // 3]) % 6 < 2:
                p.g[j][i] = "Q"


def reverse_mountain():
    """Monte Remolino (diseño propio): un solo cañón en forma de S que cruza la montaña, con una
    poza redonda en medio donde gira el agua."""
    p = Plano(2, 2, fondo="~")
    a = []
    mar = 4.0
    p.caja(0, 0, 64, 52, "Q")

    def canal(x0, z0, x1, z1, medio=3.2):
        pasos = 4 * max(abs(x1 - x0), abs(z1 - z0))
        for k in range(pasos + 1):
            cx, cz = x0 + (x1 - x0) * k / pasos, z0 + (z1 - z0) * k / pasos
            for j in range(int(cz - medio), int(cz + medio) + 1):
                for i in range(int(cx - medio), int(cx + medio) + 1):
                    if 0 <= i < p.w and 0 <= j < p.h and (i + 0.5 - cx) ** 2 + (j + 0.5 - cz) ** 2 <= medio ** 2:
                        p.g[j][i] = "~"

    canal(44, 0, 46, 8, 3.4); canal(46, 8, 40, 15, 3.4); canal(40, 15, 32, 27, 3.4)
    canal(32, 27, 32, 56, 3.4)
    canal(32, 27, 32, 28, 6.5)                                    # la poza del remolino
    canal(36, 40, 45, 45, 2.6); canal(45, 45, 46, 56, 2.6)        # el brazo del sur
    _rocas(p, 3, 2, 4)
    # la cornisa de la orilla oeste, del embarcadero al remolino
    p.caja(25, 31, 29, 54, "o")
    p.caja(22, 31, 29, 35, "o")
    p.caja(20, 52, 29, 56, "o")
    p.caja(22, 56, 25, 61, "=")
    for z in range(31, 61):                                       # nada de la cornisa flota sobre el canal
        for x in range(29, 36):
            if p.g[z][x] == "o":
                p.g[z][x] = "~"
    p.edificios.append((REMOLINO, 32.0, 27.0, mar + 0.3))
    for z in range(34, 54, 4):
        a.append(("losa", "op_corriente", 30.5, z, 3, 3, mar + 0.3))
    for x, z in ((9, 58), (13, 61), (40, 59), (52, 55), (6, 54), (58, 58), (36, 61), (50, 61)):
        p.poner(x, z, "R")
    p.objeto(CARTEL, 24, 54)
    return dict(nombre="Monte Remolino", clave="reverse", mapa=77, mapa_nombre="MAP_OLIVINE",
                matriz="map_matrix_0047_D27R0101", ancho=2, alto=2, rejilla=p.rejilla(), edificios=p.edificios,
                puertas={}, bloqueos=p.bloqueos, adornos=a, mar=mar)


def cabos_gemelos():
    """Cabo del Farero (diseño propio): la casa de Crocus y su faro, la boca del monte al norte y la
    ballena esperando en el agua."""
    p = Plano(2, 2, fondo="~")
    a = []
    mar = 4.0
    for z0, z1, borde in ((0, 6, 27), (6, 12, 24), (12, 18, 19), (18, 23, 14), (23, 27, 9), (27, 31, 5), (31, 36, 2)):
        p.caja(0, z0, borde, z1, "Q")
        p.caja(64 - borde, z0, 64, z1, "Q")
    p.caja(0, 0, 64, 3, "Q")
    _rocas(p, 2, 1, 3)
    a.append(("muro", "op_cueva", 30, 34, int(mar), 68, 3.05, 0))
    # el cabo del oeste: la casa, el sendero y su faro
    p.caja(7, 26, 18, 35, "o")
    p.caja(7, 35, 11, 44, "o")
    p.caja(4, 43, 14, 52, "o")
    p.caja(5, 52, 11, 54, "o")
    p.caja(9, 30, 12, 35, ":")
    p.caja(8, 35, 10, 45, ":")
    p.caja(12, 30, 18, 32, ":")
    p.caja(18, 30, 24, 32, "=")
    p.casa(CASA_TEJA_ROJA, 13, 27, "casa_crocus")
    p.edificios.append((BANCO, 16.0, 33.5))
    p.bloqueos.update(((15, 33), (16, 33)))
    p.objeto(FARO, 7, 46, huella=tuple((dx, dz) for dx in range(-2, 3) for dz in range(-1, 3)))
    # la pasarela por la que se llega hasta la ballena
    p.caja(14, 22, 32, 24, "=")
    p.caja(15, 24, 17, 26, "=")
    # la ballena, en cuatro trozos de 64x64
    for i, j in ((0, 0), (1, 0), (0, 1), (1, 1)):
        abajo = 1 - j                    # la mitad de arriba se apoya sobre la de abajo
        a.append(("mata", "op_ballena%d%d" % (i, j), 36.5 + (i - 0.5) * 3.5, 23.0 - abajo * 10 / 16, 56, 56, 10,
                  mar + abajo * 56, (0, 0, 64, 64)))
    for x, z in ((3, 55), (12, 55), (16, 48), (2, 40), (20, 58), (48, 47), (50, 53), (61, 55), (46, 56), (42, 12),
                 (21, 16), (62, 38), (52, 56), (6, 58)):
        p.poner(x, z, "R")
    p.objeto(CARTEL, 16, 29)
    puertas = {"casa_crocus": p.puertas["casa_crocus"]}
    p.poner(puertas["casa_crocus"][0], puertas["casa_crocus"][1] + 1, ":")
    return dict(nombre="Cabo del Farero", clave="cabos", mapa=89, mapa_nombre="MAP_BLACKTHORN",
                matriz="map_matrix_0049_D27R0103", ancho=2, alto=2, rejilla=p.rejilla(), edificios=p.edificios,
                puertas=puertas, bloqueos=p.bloqueos, adornos=a, mar=mar, orilla=True)


def monte_colubo():
    """La ruta del monte, encima de Villa Foosha (32 filas más al norte), según su lámina:
    camino de tierra, puente sobre el río, escaleras entre cortados, la casa de Dadan arriba a la
    derecha y el claro del bosque arriba a la izquierda. Coordenadas propias: 0..31 de norte a sur."""
    p = Plano(2, 1)
    for z in range(32):                              # el río baja haciendo una curva
        x = 40 if z < 8 else 41 if z < 14 else 40 if z < 24 else 39
        p.caja(x, z, x + 3, z + 1, "~")
    # explanada de la casa, claro y orillas: se apartan de los árboles
    p.caja(46, 2, 62, 12, "_")
    p.caja(7, 4, 24, 14, "_")
    for x0, z0 in ((34, 21), (44, 21), (34, 28)):    # ensanches junto al camino (hierba alta y cartel)
        p.caja(x0, z0, x0 + 6, z0 + 3, "_", solo=".")
    # camino: entra por el sur, cruza el río por el puente y sube a la casa
    p.caja(31, 18, 34, 32, ":")
    p.caja(31, 18, 40, 20, ":")
    p.caja(40, 18, 43, 20, "=")
    p.caja(43, 18, 53, 20, ":")
    p.caja(50, 11, 53, 18, ":")
    p.caja(52, 9, 56, 11, ":")
    # desvío al claro
    p.caja(14, 24, 31, 26, ":")
    p.caja(14, 12, 16, 24, ":")
    # cortados: se suben por donde pasa el camino
    for x0, x1, z in ((44, 50, 13), (53, 62, 13), (6, 14, 16), (16, 26, 16)):
        p.caja(x0, z, x1, z + 1, "M")
    p.bosque(0, 0, 64, 32)
    p.caja(0, 0, 64, 32, ".", solo="_")
    p.caja(12, 7, 17, 10, ":")                       # calveros del claro
    p.caja(52, 8, 57, 10, ":")
    p.casa(CASA_TEJA_ROJA, 55, 5, "dadan")
    for x in range(47, 62):                          # cerca de la explanada, abierta donde llega el camino
        if not 50 <= x < 57:
            p.poner(x, 11, "v")
    for x, z in ((10, 6), (20, 11)):
        p.objeto(TRONCOS, x, z)
    p.objeto(CARTEL, 35, 29)
    for x, z in ((9, 12), (22, 5), (47, 4), (61, 9), (36, 23), (27, 20), (45, 24)):
        p.poner(x, z, "r")
    p.flores(2, 2, 62, 30, 0.09, 7)
    return p


def whiskey_peak():
    """El pueblo de la bienvenida, según su lámina: montañas con forma de cactus, el cementerio
    arriba a la izquierda, el almacén y el mirador a la derecha, la plaza con su gran taberna, el
    canal con sus puentes y tres muelles."""
    p = Plano(3, 2, fondo="~")
    a = []
    p.caja(4, 6, 92, 50, ".")
    # el monte del fondo y sus picos
    p.caja(4, 0, 92, 7, "M")
    for x, z, lado in ((12, 5.5, 88), (24, 4.0, 72), (37, 5.0, 96), (56, 5.0, 96), (68, 4.0, 72), (78, 5.5, 88)):
        a.append(("mata", "op_picocactus", x + 0.5, z, lado, lado, 18, 30.0, (0, 0, 64, 64)))
    # plaza y calles empedradas
    p.caja(14, 27, 60, 46, "#")
    p.caja(6, 22, 60, 27, "#")
    p.caja(6, 46, 90, 50, "#")
    p.caja(72, 30, 88, 46, "#")
    # el canal: cae del monte, baja en diagonal y sale al mar
    p.caja(45, 0, 49, 18, "~")
    for k in range(0, 14):
        p.caja(45 + k * 2 if k < 11 else 66, 18 + k, 49 + k * 2 if k < 11 else 70, 20 + k, "~")
    p.caja(66, 30, 70, 50, "~")
    a.append(("muro", "op_cascada", 45, 49, 16, 40, 7.02, 0))
    for x0, x1, z in ((44, 50, 14), (65, 71, 36), (65, 71, 44)):          # puentes
        p.caja(x0, z, x1, z + 2, "=")
    # cementerio: verja, lápidas y la capilla
    for x in range(8, 29):
        if not 17 <= x < 20:
            a.append(("mata", "op_verja", x + 0.5, 20.9, 16, 16, 3, 16.0, (0, 0, 16, 16)))
            p.bloqueos.add((x, 20))
        a.append(("mata", "op_verja", x + 0.5, 8.6, 16, 16, 3, 16.0, (0, 0, 16, 16)))
        p.bloqueos.add((x, 8))
    for z in range(9, 20):
        for x in (8, 28):
            a.append(("mata", "op_verja", x + 0.5, z + 0.9, 16, 16, 3, 16.0, (0, 0, 16, 16)))
            p.bloqueos.add((x, z))
    p.caja(17, 14, 20, 22, ":")
    for x in (11, 14, 22, 25):
        for z in (13, 16, 18):
            pieza(a, p, "op_lapida", x, z, 32, 32, 6)
    p.bloqueos.update((x, z) for x in range(14, 23) for z in range(9, 13))
    p.edificios.append((CASA_GABLETE, 18.5, 10.75))
    # almacén de los cazadores, con su grúa y sus cajas
    p.bloqueos.update((x, z) for x in range(54, 68) for z in range(9, 13))
    p.caja(52, 13, 78, 17, "#")
    p.edificios.append((SALON_ROJO, 60.5, 11.0))
    p.bloqueos.update((x, 13) for x in (57, 58, 59, 61, 62, 63))
    for x, z in ((53, 12), (68, 13), (69, 13), (68, 14), (75, 12), (76, 12), (76, 13)):
        pieza(a, p, "op_caja", x, z, 16, 16)
    for x, z in ((51, 13), (70, 12)):
        pieza(a, p, "op_barril", x, z, 16, 16)
    # el camino del acantilado hasta el mirador
    p.caja(82, 7, 85, 30, ":")
    p.caja(82, 7, 90, 10, ":")
    for z in range(10, 27, 1):
        for x in (81, 85):
            p.poner(x, z, "v")
    a.append(("muro", "op_madera", 85, 91, 16, 24, 9.0, 0))
    p.bloqueos.update((x, 8) for x in range(85, 91))
    # casas del pueblo
    p.caja(33, 16, 42, 22, "B")
    p.edificios.append((CASONA, 37.5, 20.5))
    p.puertas["taberna_wp"] = (35, 21)
    for x in (33.4, 41.6):
        a.append(("mata", "op_toldo", x, 22.2, 48, 16, 6, 36.0, (0, 0, 48, 16)))
    for modelo, x, k, nombre in ((CASA_PUERTO, 10, 24, "oficina"), (CASA_TEJA_ROJA, 23, 24, "posada"),
                                 (CASA_TEJA_ROSA, 56, 24, "casa_wp"), (CASA_PUERTO, 10, 34, "sotano"),
                                 (CASA_TEJA_ROJA, 10, 43, None), (CASA_AZUL, 56, 36, None),
                                 (CASA_TEJA_ROSA, 56, 44, None), (CASA_TEJA_ROJA, 76, 26, None),
                                 (CASA_PUERTO, 85, 34, None), (CASA_TEJA_ROJA, 76, 42, None),
                                 (CASA_AZUL, 86, 44, None)):
        p.casa(modelo, x, k, nombre)
    p.puertas["almacen"] = (60, 12)
    # la plaza: el árbol en su jardinera, cactus, bancos y farolas
    p.caja(34, 33, 40, 38, "f")
    p.bloqueos.update((x, z) for x in range(34, 40) for z in range(33, 38))
    p.arbol(36, 34)
    for x, z in ((34, 33), (39, 33), (34, 37), (39, 37), (22, 31), (22, 41), (50, 31), (50, 41)):
        a.append(("mata", "op_cactus", x + 0.5, z + 0.9, 20, 22, 6, 16.0, (0, 0, 32, 32)))
        p.bloqueos.add((x, z))
    for x, z in ((26, 31), (44, 31), (26, 40), (44, 40), (31, 43), (41, 43)):
        p.edificios.append((BANCO, x + 1.0, z + 0.5))
        p.bloqueos.update(((x, z), (x + 1, z)))
    for x, z in ((20, 28), (29, 28), (45, 28), (54, 28), (18, 45), (55, 45), (33, 30), (41, 30)):
        p.objeto(FAROL, x, z)
    # el malecón de piedra, la escalera y los muelles
    for x0, x1 in ((8, 24), (28, 44), (50, 66), (70, 92)):
        a.append(("pared", "op_sillar", x0, x1, 8.0, 16.0, 50.0))
    for x0, x1, z1 in ((24, 28, 61), (44, 50, 62), (60, 64, 61)):
        p.caja(x0, 50, x1, z1, "=")
    for x, z in ((12, 48), (13, 48), (20, 48), (33, 48), (34, 48), (55, 48), (78, 48), (79, 48)):
        pieza(a, p, "op_caja" if x % 2 else "op_barril", x, z, 16, 16)
    # cactus sueltos por las laderas y rocas en la orilla
    for x, z in ((5, 10), (6, 18), (31, 9), (41, 11), (51, 8), (79, 15), (88, 14), (90, 22), (5, 28), (5, 40),
                 (90, 30), (90, 40), (30, 12), (52, 20)):
        a.append(("mata", "op_cactus", x + 0.5, z + 0.9, 24, 30, 8, 16.0, (0, 0, 32, 32)))
        p.bloqueos.add((x, z))
    for x, z in ((2, 12), (1, 30), (3, 47), (5, 54), (14, 57), (36, 56), (55, 58), (74, 55), (86, 53), (93, 41),
                 (94, 20), (92, 58)):
        p.poner(x, z, "R")
    p.objeto(CARTEL, 42, 47)
    p.objeto(CARTEL, 16, 22)
    p.flores(5, 9, 91, 27, 0.05, 23)
    abren = ("taberna_wp", "posada", "oficina", "casa_wp", "sotano", "almacen")
    puertas = {n: p.puertas[n] for n in abren}
    for x, z in puertas.values():
        p.poner(x, z + 1, ":" if p.g[z + 1][x] == "." else p.g[z + 1][x])
    p.puertas = puertas
    return dict(nombre="Whiskey Peak", clave="whiskey", mapa=49, mapa_nombre="MAP_PALLET",
                matriz=None, ancho=3, alto=2, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=a)


def little_garden():
    """La isla prehistórica, según su mapa: la cala del sur, el río que sube hasta el lago del cráter,
    los dos volcanes, los claros de Dorry y de Brogy, el campamento de cera de Mr. 3, los dos fósiles
    gigantes y las ruinas del noreste."""
    p = Plano(3, 3, fondo="~")
    a = []
    r = random.Random(12)

    def mata(tex, x, z, ancho, alto, caida=8, base=16.0, uv=None):
        a.append(("mata", tex, x, z, ancho, alto, caida, base, uv or (0, 0, ancho, alto)))

    def claro(x0, z0, x1, z1, c=":"):
        """Un claro de esquinas redondeadas."""
        p.caja(x0 + 2, z0, x1 - 2, z1, c)
        p.caja(x0, z0 + 2, x1, z1 - 2, c)
        p.caja(x0 + 1, z0 + 1, x1 - 1, z1 - 1, c)

    def camino(*puntos):
        for (x0, z0), (x1, z1) in zip(puntos, puntos[1:]):
            p.caja(min(x0, x1), min(z0, z1), max(x0, x1) + 2, max(z0, z1) + 2, ":")

    # la isla, de costa irregular
    for z0, x0, x1, z1 in ((2, 14, 82, 6), (6, 8, 90, 14), (14, 5, 93, 30), (30, 3, 94, 52), (52, 5, 92, 72),
                           (72, 9, 88, 80), (80, 14, 34, 84), (80, 62, 82, 84)):
        p.caja(x0, z0, x1, z1, ".")
    # la montaña de los dos volcanes
    p.caja(30, 0, 66, 9, "M")
    mata("op_volcan", 39.0, 10.4, 176, 144, 34, 30.0, (0, 0, 64, 64))
    mata("op_volcan", 56.0, 11.6, 144, 120, 30, 30.0, (0, 0, 64, 64))

    # los claros y los caminos entre ellos
    claro(36, 14, 46, 25)                         # el claro del duelo, al pie de los volcanes
    claro(9, 33, 34, 52)                          # Dorry
    claro(62, 33, 88, 52)                         # Brogy
    claro(8, 59, 30, 76)                          # el campamento de cera
    claro(8, 13, 32, 22)                          # fósil norte
    claro(60, 62, 87, 77)                         # fósil sur
    claro(74, 6, 90, 15)                          # las ruinas
    camino((43, 80), (38, 80), (38, 70), (43, 70))            # de la cala al puente de abajo
    camino((43, 70), (53, 70), (53, 74), (62, 74))            # al fósil sur
    camino((38, 70), (38, 66), (28, 66))                      # al campamento de cera
    camino((38, 66), (38, 46), (32, 46))                      # al claro de Dorry
    camino((38, 46), (55, 46), (55, 42), (64, 42))            # puente del medio y claro de Brogy
    camino((38, 46), (38, 28), (41, 28), (41, 23))            # al claro del duelo
    camino((38, 28), (24, 28), (24, 21))                      # al fósil norte
    camino((41, 28), (74, 28), (74, 22), (78, 22), (78, 14))  # puente de arriba y las ruinas
    camino((20, 46), (20, 60))
    camino((76, 50), (76, 64))

    # el río: baja del lago en zigzag hasta la cala, con tres puentes de tablas
    claro(52, 14, 72, 27, "~")                    # el lago del cráter
    p.caja(48, 24, 54, 28, "~")
    for z0, z1, x in ((26, 38, 46), (38, 44, 45), (44, 56, 46), (56, 62, 48), (62, 68, 46), (68, 80, 44)):
        p.caja(x, z0, x + 4, z1, "~")
    for z in (28, 46, 70):
        x0 = next(x for x in range(36, 60) if p.g[z][x] == "~" or p.g[z][x] == ":" and p.g[z + 2][x] == "~" and x > 42)
        x1 = x0
        while p.g[z][x1] in "~:" and x1 < x0 + 8 and (p.g[z + 2][x1] == "~" or p.g[z - 1][x1] == "~"):
            x1 += 1
        p.caja(x0, z, x1, z + 2, "=")

    # la cala de llegada: arena, el muelle y el agua
    for z0, x0, x1, z1 in ((76, 33, 60, 79), (79, 34, 61, 85)):
        p.caja(x0, z0, x1, z1, "a")
    p.caja(36, 84, 60, 96, "~")
    p.caja(34, 87, 62, 96, "~")
    camino((43, 80), (43, 71))
    p.caja(44, 80, 46, 90, "=")                  # el muelle, encima del camino

    # ---- campamento de Dorry: el cráneo con cuernos, su carpa, la hoguera y la empalizada azul
    mata("op_craneo", 18.0, 36.6, 128, 112, 30, 16.0, (0, 0, 64, 64))
    p.bloqueos.update((x, z) for x in range(15, 21) for z in range(34, 37))
    mata("op_tienda", 28.5, 37.4, 56, 46, 14, 16.0, (0, 0, 32, 32))
    p.bloqueos.update((x, z) for x in (27, 28, 29) for z in (36, 37))
    mata("op_estaz", 31.0, 37.6, 24, 48, 10, 16.0, (0, 0, 16, 32))
    p.bloqueos.add((30, 37))
    mata("op_hoguera", 16.0, 44.0, 28, 26, 6, 16.0, (0, 0, 32, 32))
    p.bloqueos.update(((15, 43), (16, 43)))
    for x, z in ((13, 43), (18, 43), (15, 45), (13, 41)):
        pieza(a, p, "op_tocon", x, z, 14, 14, 3)
    # ---- campamento de Brogy: las costillas en arco, el fémur, su carpa y el estandarte rojo
    for k, x in enumerate((66.5, 70.0, 80.0, 83.5)):
        alto = 96 if k in (1, 2) else 80
        mata("op_costilla" if x < 75 else "op_costillb", x, 36.8, 44, alto, 22, 16.0, (0, 0, 32, 64))
        p.bloqueos.add((int(x), 36))
    mata("op_hueso", 68.0, 39.2, 80, 40, 14, 16.0, (0, 0, 64, 32))
    p.bloqueos.update((x, 38) for x in range(66, 70))
    mata("op_tienda", 78.5, 38.4, 56, 46, 14, 16.0, (0, 0, 32, 32))
    p.bloqueos.update((x, z) for x in (77, 78, 79) for z in (37, 38))
    mata("op_estro", 82.0, 38.6, 24, 48, 10, 16.0, (0, 0, 16, 32))
    p.bloqueos.add((81, 38))
    mata("op_hoguera", 72.0, 46.0, 28, 26, 6, 16.0, (0, 0, 32, 32))
    p.bloqueos.update(((71, 45), (72, 45)))
    for x, z in ((69, 45), (74, 45), (71, 47), (69, 43)):
        pieza(a, p, "op_tocon", x, z, 14, 14, 3)
    for x0, x1 in ((10, 33), (63, 87)):                       # las empalizadas, abiertas al sur
        medio = 19 if x0 == 10 else 75
        for x in range(x0, x1):
            if not medio - 2 <= x < medio + 4:
                mata("op_estacas", x + 0.5, 50.9, 16, 32, 6)
                p.bloqueos.add((x, 50))
        for z in range(36, 50):
            for x in (x0, x1 - 1):
                if z not in (45, 46, 47) or x not in (32, 63):
                    mata("op_estacas", x + 0.5, z + 0.9, 16, 32, 6)
                    p.bloqueos.add((x, z))
    # ---- el campamento de cera de Mr. 3
    for x, z, t in ((13.0, 62.4, 80), (17.5, 61.2, 96), (26.0, 63.0, 64)):
        mata("op_cera", x, z, t, t, 20, 16.0, (0, 0, 32, 32))
        p.bloqueos.update((int(x) + dx, int(z) - 1) for dx in (-1, 0))
    for x, z in ((13.0, 68.0), (25.0, 70.0)):
        mata("op_lila", x, z - 1.5, 96, 48, 16, 16.0, (0, 0, 64, 32))        # en 3D (objetos3d.py)
        p.bloqueos.update((int(x) + dx, int(z) - dz) for dx in (-2, -1, 0, 1) for dz in (0, 1, 2, 3))
    for x, z in ((21, 72), (10, 72), (28, 66)):
        pieza(a, p, "op_cera", x, z, 32, 32, 8)
    for x in range(8, 30):
        if not 18 <= x < 23:
            mata("op_estacas", x + 0.5, 75.9, 16, 32, 6)
            p.bloqueos.add((x, 75))
    # ---- el claro del duelo: el pedestal de cera
    mata("op_pedestal", 41.0, 19.6, 80, 40, 14, 16.0, (0, 0, 64, 32))
    p.bloqueos.update((x, z) for x in (39, 40, 41, 42) for z in (18, 19))
    # ---- los fósiles gigantes
    mata("op_fosiln", 16.0, 16.8, 192, 96, 28, 16.0, (0, 0, 64, 32))
    p.bloqueos.update((x, z) for x in range(10, 22) for z in (15, 16))
    mata("op_fosils", 70.0, 68.0, 192, 96, 28, 16.0, (0, 0, 64, 32))
    p.bloqueos.update((x, z) for x in range(64, 76) for z in (66, 67))
    # ---- las ruinas del noreste
    mata("op_arco", 82.0, 8.4, 96, 96, 20, 16.0, (0, 0, 64, 64))
    p.bloqueos.update(((79, 7), (80, 7), (83, 7), (84, 7)))
    for x, z in ((75, 9), (76, 12), (87, 9), (88, 12), (86, 7)):
        mata("op_arco", x + 1.0, z + 0.8, 40, 40, 8, 16.0, (0, 0, 64, 64))
        p.bloqueos.update(((x, z), (x + 1, z)))

    # la selva: palmeras y helechos sueltos, rocas y árboles en todo lo demás
    for x, z in ((34, 20), (33, 33), (58, 36), (60, 56), (33, 56), (34, 74), (57, 80), (36, 78), (62, 80),
                 (31, 64), (56, 66), (90, 40), (6, 40), (88, 56), (7, 56), (34, 10), (71, 30), (12, 26),
                 (57, 50), (86, 26)):
        if p.g[z][x] == "." and (x, z) not in p.bloqueos:
            mata("op_palmera", x + 0.5, z + 0.8, 56, 68, 20, 16.0, (4, 0, 60, 64))
            p.bloqueos.add((x, z))
    for _ in range(90):
        x, z = r.randrange(4, 92), r.randrange(6, 80)
        if p.g[z][x] == "." and (x, z) not in p.bloqueos and p.g[z][x + 1] == ".":
            mata("op_helecho", x + 0.5, z + 0.8, 28, 24, 7, 16.0, (2, 8, 30, 32))
    for x, z in ((33, 24), (50, 12), (73, 28), (58, 30), (35, 52), (64, 56), (52, 62), (10, 24), (90, 20), (4, 30),
                 (92, 66), (31, 82), (64, 82)):
        if p.g[z][x] == ".":
            p.poner(x, z, "r")
    for x, z in ((2, 20), (1, 44), (3, 66), (12, 88), (26, 89), (68, 90), (84, 87), (94, 62), (94, 30), (92, 8),
                 (6, 4), (30, 92), (66, 93)):
        p.poner(x, z, "R")
    libres = set(p.bloqueos)
    libres |= {(x, z) for x in range(30, 66) for z in range(9, 15)}      # al pie de los volcanes, sin árboles
    libres |= {(x, z) for x0, z0, x1, z1 in ((33, 56, 38, 62), (54, 30, 60, 36)) for x in range(x0, x1) for z in range(z0, z1)}
    antes = [fila[:] for fila in p.g]
    for x, z in libres:
        if 0 <= x < p.w and 0 <= z < p.h and p.g[z][x] == ".":
            p.g[z][x] = "r"
    p.bosque(3, 2, 93, 84)
    for x, z in libres:
        if antes[z][x] == ".":
            p.g[z][x] = "."
    for x, z in ((18, 41), (74, 41), (33, 12), (27, 20), (81, 72), (64, 71), (82, 12), (58, 26)):
        p.bloqueos.update(((x - 1, z), (x + 1, z)))          # los muñecos grandes abultan
    p.objeto(CARTEL, 41, 79)
    p.objeto(CARTEL, 40, 68)
    p.flores(8, 8, 90, 80, 0.04, 31)
    return dict(nombre="Little Garden", clave="little", mapa=50, mapa_nombre="MAP_VIRIDIAN",
                matriz=None, ancho=3, alto=3, rejilla=p.rejilla(), edificios=p.edificios, puertas={},
                bloqueos=p.bloqueos, adornos=a)


def isla_drum():
    """La isla de invierno, según su mapa: el muelle del sur entre témpanos, las tres aldeas de casas
    redondas (Bighorn al oeste, Cocoa Weed al este y Gyasta al sureste), la cabaña del médico con su
    árbol pelado, el río helado con sus puentes y la subida entre paredes de nieve hasta el castillo."""
    p = Plano(3, 3, fondo="~")
    a = []
    r = random.Random(21)

    def mata(tex, x, z, ancho, alto, caida=8, base=16.0, uv=None):
        a.append(("mata", tex, x, z, ancho, alto, caida, base, uv or (0, 0, ancho, alto)))

    def camino(*puntos):
        for (x0, z0), (x1, z1) in zip(puntos, puntos[1:]):
            p.caja(min(x0, x1), min(z0, z1), max(x0, x1) + 3, max(z0, z1) + 3, "p")

    def choza(x, z):
        """Casa nevada con la puerta en la casilla (x, z - 1)."""
        p.edificios.append((CASA_NEVADA, x + 1.0, z - 1.6))
        p.bloqueos.update((x + dx, z - dz) for dx in (-1, 0, 1, 2) for dz in (1, 2, 3))

    for z0, x0, x1, z1 in ((2, 22, 74, 6), (6, 12, 86, 16), (16, 6, 90, 44), (44, 3, 93, 70), (70, 6, 90, 78),
                           (78, 16, 80, 82)):
        p.caja(x0, z0, x1, z1, "n")

    # las montañas: la del castillo en el centro y los picos de los lados
    p.caja(28, 2, 68, 46, "W")
    p.caja(32, 2, 64, 40, "w")
    for x0, z0, x1, z1 in ((8, 16, 18, 28), (78, 20, 88, 34), (13, 34, 21, 40), (73, 8, 82, 16)):
        p.caja(x0, z0 + 1, x1, z1 - 1, "w")
        p.caja(x0 + 1, z0, x1 - 1, z1, "w")

    # el patio del castillo, la subida en zigzag y los caminos de las aldeas
    p.caja(37, 9, 60, 25, "#")
    camino((45, 44), (45, 40), (36, 40), (36, 33), (55, 33), (55, 27), (47, 27), (47, 23))
    camino((45, 80), (45, 43))
    camino((45, 54), (17, 54))
    camino((45, 54), (78, 54))
    camino((45, 72), (76, 72))
    camino((45, 68), (14, 68), (14, 70))

    # las paredes que quedarían delante del jugador se rebajan para no taparlo
    antes = [fila[:] for fila in p.g]
    for z in range(p.h):
        for x in range(p.w):
            if antes[z][x] in "Ww":
                for d, letra in ((1, "u"), (2, "u"), (3, "W"), (4, "W")):
                    if z - d >= 0 and antes[z - d][x] in "p#":
                        p.g[z][x] = letra if letra == "u" or antes[z][x] == "w" else antes[z][x]
                        break

    # el río helado, con sus dos puentes de piedra, y la laguna junto a Cocoa Weed
    p.caja(61, 46, 65, 78, "I")
    for z in (54, 72):
        p.caja(61, z, 65, z + 3, "#")
        for x in range(61, 65):
            mata("op_sillar", x + 0.5, z - 0.05, 16, 10, 3, 16.0, (0, 0, 16, 16))
    mata("op_hielofall", 63.0, 46.2, 56, 80, 8, 16.0, (0, 0, 32, 64))
    p.caja(68, 62, 76, 67, "i")

    # el muelle del sur y los témpanos
    p.caja(44, 80, 50, 91, "=")
    for x, z in ((34, 88), (38, 93), (56, 89), (62, 85), (28, 86), (8, 84), (86, 84), (70, 92), (20, 91),
                 (2, 40), (93, 30), (4, 8)):
        a.append(("losa", "op_tempano", x, z, 2, 2, 13.5))

    # ---- el castillo: la fachada, las dos torres, los tejados y los estandartes del copo
    p.bloqueos.update((x, z) for x in range(37, 60) for z in range(4, 9))
    p.edificios.append((CASTILLO, 48.0, 6.0))
    for x in (39.0, 58.0):
        p.edificio(TORRE, x, 8.0, int(x) - 2, 6, int(x) + 2, 11)
    for x0, x1 in ((42, 45), (50, 53)):                       # los torreones que asoman delante
        p.bloqueos.update((x, z) for x in range(x0, x1) for z in (9, 10))
    for x0 in (45, 50):                                       # los pilares de la entrada del patio
        a.append(("muro", "op_muro", x0, x0 + 2, 16, 44, 24.0, 0))
        mata("op_copo", x0 + 1.0, 24.1, 16, 32, 2, 16.0, (0, 0, 16, 32))
        p.bloqueos.update(((x0, 23), (x0 + 1, 23)))

    # ---- Bighorn (oeste): la casa de Dalton y las de alrededor
    for x, z in ((11, 52), (31, 52), (11, 64), (31, 64), (22, 64)):
        choza(x, z)
    choza(22, 52)                                # la casa de Dalton
    for x in list(range(6, 16)) + list(range(19, 28)):        # la valla de piedra, con su entrada
        if x not in (13, 14):
            mata("op_sillar", x + 0.5, 46.0, 16, 12, 3, 16.0, (0, 0, 16, 16))
            p.bloqueos.add((x, 45))
    # ---- Cocoa Weed (este), de tejados verdes
    for x, z in ((70, 52), (78, 51), (86, 54), (72, 61), (83, 62)):
        choza(x, z)
    # ---- Gyasta (sureste), de tejados azules
    for x, z in ((68, 70), (78, 69), (86, 72), (70, 78), (82, 78)):
        choza(x, z)
    # ---- la cabaña del médico y su árbol
    choza(17, 64)
    mata("op_aseco", 9.0, 68.0, 32, 64, 14)
    p.bloqueos.add((8, 67))

    # el pinar y las rocas: todo lo que no es camino, aldea ni claro
    claros = ((8, 46, 34, 66), (66, 45, 90, 80), (8, 60, 22, 72), (36, 76, 56, 82), (30, 56, 42, 70),
              (64, 42, 74, 50), (8, 42, 20, 50))
    ocupado = set(p.bloqueos)
    for z in range(4, 82, 2):
        for x in range(4 + (z // 2) % 2, 92, 2):
            if any(x0 <= x < x1 and z0 <= z < z1 for x0, z0, x1, z1 in claros):
                continue
            vecinas = [(x + i, z + j) for i in (-2, -1, 0, 1, 2) for j in (-2, -1, 0, 1)]
            if any(0 <= i < p.w and 0 <= j < p.h and p.g[j][i] in "p#=" for i, j in vecinas):
                continue
            if p.g[z][x] != "n" or (x, z) in ocupado or p.g[z][x + 1] != "n":
                continue
            if r.random() < 0.55:
                mata("op_pino", x + 1.0, z + 0.9, 48, 48, 16, 16.0, (8, 16, 56, 64))
                p.bloqueos.update(((x, z), (x + 1, z)))
    # el pinar de las cumbres: sin árboles encima, las mesetas se veían como bloques blancos
    for z in range(5, 44, 2):
        for x in range(8 + (z // 2) % 2, 88, 2):
            if 32 <= x < 64 and z < 30:                       # el castillo y su patio quedan despejados
                continue
            letra = p.g[z][x]
            if letra not in "wW" or any(p.g[j][i] != letra for i in (x, x + 1) for j in (z - 1, z, z + 1)):
                continue
            if r.random() < 0.7:
                mata("op_pino", x + 1.0, z + 0.9, 48, 48, 16, {"W": 44.0, "w": 66.0}[letra], (8, 16, 56, 64))
    for x, z in ((40, 46), (53, 46), (30, 50), (57, 66), (38, 60), (53, 62), (27, 73), (58, 80), (40, 75),
                 (88, 42), (6, 56), (89, 66), (56, 44), (33, 44)):
        if p.g[z][x] == "n" and (x, z) not in p.bloqueos:
            mata("op_rnieve", x + 0.5, z + 0.9, 32, 32, 10, 16.0, (0, 0, 32, 32))
            p.bloqueos.add((x, z))
    for x, z in ((2, 30), (1, 62), (12, 88), (94, 50), (92, 80), (76, 88)):
        p.poner(x, z, "R")
    p.objeto(CARTEL, 43, 79)
    p.objeto(CARTEL, 48, 46)
    p.puertas = {"dalton": (22, 51), "hiriluk": (14, 65), "clinica": (48, 8)}
    return dict(nombre="Isla de Drum", clave="drum", mapa=51, mapa_nombre="MAP_PEWTER",
                matriz=None, ancho=3, alto=3, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=a)

def alabasta():
    """El reino del desierto, según su atlas: al sur el puerto amurallado de Nanohana con su faro; al
    este el oasis de Katorea; el río Sandora cruzando de norte a sur con dos puentes; en el centro las
    ruinas de Erumalu y, al oeste, el Café de la Araña; más allá el oasis amurallado de Rainbase con su
    casino de la pirámide; al noroeste Yuba, medio enterrada; y al nordeste Alubarna sobre su muralla,
    con el palacio de las cúpulas doradas."""
    p = Plano(4, 3, fondo="~")
    a = []
    r = random.Random(14)

    def mata(tex, x, z, ancho, alto, caida=8, base=16.0, uv=None):
        a.append(("mata", tex, x, z, ancho, alto, caida, base, uv or (0, 0, ancho, alto)))

    def camino(*puntos):
        for (x0, z0), (x1, z1) in zip(puntos, puntos[1:]):
            p.caja(min(x0, x1), min(z0, z1), max(x0, x1) + 4, max(z0, z1) + 4, "c")

    def edificio(modelo, x, z, x0, z0, x1, z1):
        """Edificio del juego en (x, z); cierra las casillas [x0, x1) x [z0, z1)."""
        p.edificios.append((modelo, x, z))
        p.bloqueos.update((xx, zz) for xx in range(x0, x1) for zz in range(z0, z1))

    def blanca(x, k):
        """Casa blanca de azotea: la puerta queda en la casilla (x - 1, k + 1)."""
        edificio(CASA_BLANCA, x, k + 0.625, x - 2, k - 1, x + 3, k + 2)
        p.edificios.append((PUERTA_MADERA, x + 0.007, k + 0.664))

    def puesto(modelo, x, k):
        """Puesto con toldo y género (8 casillas de ancho)."""
        edificio(modelo, x, k + 0.5, x - 3, k, x + 4, k + 1)

    def palma(x, z):
        mata("op_palmera", x + 0.5, z + 0.9, 52, 60, 14, 16.0, (4, 0, 60, 64))
        p.bloqueos.add((x, z))

    def cosa(tex, x, z, ancho=16, alto=16, uv=None, ocupa=((0, 0),), caida=6):
        mata(tex, x + 0.5, z + 0.9, ancho, alto, caida, 16.0, uv or (0, 0, ancho, alto))
        p.bloqueos.update((x + i, z + j) for i, j in ocupa)

    # ---- la tierra: desierto hasta la costa
    for z0, x0, x1, z1 in ((3, 10, 118, 8), (8, 5, 122, 36), (36, 2, 125, 74), (74, 6, 122, 80),
                           (80, 40, 78, 84), (80, 96, 116, 83)):
        p.caja(x0, z0, x1, z1, "s")

    # ---- caminos del desierto
    camino((56, 58), (56, 46))                       # de Nanohana a Erumalu
    camino((56, 46), (34, 46))                       # al Café de la Araña
    camino((34, 46), (34, 52), (28, 52))             # y a Rainbase
    camino((56, 40), (102, 40))                      # el puente norte, hacia Alubarna
    camino((56, 46), (56, 40))
    camino((102, 40), (102, 34))
    camino((76, 70), (100, 70))                      # el puente sur, hacia Katorea
    camino((16, 38), (16, 22))                       # de Rainbase a Yuba

    # ---- Nanohana: el puerto amurallado
    p.caja(41, 62, 77, 82, "l")
    p.caja(40, 61, 78, 62, "X")
    p.caja(40, 62, 41, 82, "X")
    p.caja(77, 62, 78, 82, "X")
    p.caja(55, 61, 61, 62, "l")                      # la puerta norte
    p.caja(77, 70, 78, 74, "l")                      # la puerta este
    p.caja(55, 58, 61, 61, "c")
    for x in (54, 61):
        cosa("op_pilar", x, 62, 16, 40, (0, 0, 16, 32))
        mata("op_bandal", x + 0.5, 63.0, 16, 32, 2, 30.0, (0, 0, 16, 32))
    blanca(70, 68)                                   # la taberna del puerto
    mata("op_jarra", 71.5, 69.9, 32, 16, 0, 40.0)
    edificio(CARPA_MORADA, 47, 68.5, 45, 66, 50, 70)     # la perfumería
    for x in (44.5, 74.5):                           # las dos torres de cúpula
        edificio(CASA_CUPULA, x, 64.5, int(x) - 3, 62, int(x) + 3, 66)
    blanca(51, 65)
    blanca(65, 64)
    for x, k in ((46, 78), (50, 78), (66, 78), (71, 78), (45, 74), (73, 74)):
        blanca(x, k)                                 # los almacenes del muelle
    edificio(FUENTE, 63.5, 72.5, 62, 71, 65, 74)
    puesto(PUESTO_FLORES, 50, 71)
    for x, z in ((54, 68), (61, 68), (54, 79), (61, 79)):
        palma(x, z)
    for x, z in ((53, 81), (62, 81), (63, 81), (75, 78)):
        cosa("op_barril", x, z, 16, 16)
    p.objeto(CARTEL, 54, 64)

    # el muelle y el faro
    p.caja(56, 84, 60, 93, "=")
    edificio(TORRE, 35.5, 77.5, 34, 76, 38, 79)
    for x, z in ((30, 86), (68, 88), (90, 86), (20, 85)):
        p.poner(x, z, "R")

    # ---- el río Sandora, con sus dos puentes y la cascada del norte
    p.caja(82, 6, 87, 80, "A")
    for z in (40, 70):
        p.caja(82, z, 87, z + 4, "=")
    mata("op_cascada", 84.5, 6.2, 80, 72, 6, 16.0, (0, 0, 32, 64))
    for z in range(10, 78, 6):
        if not (38 <= z <= 46 or 66 <= z <= 76):
            palma(80 if z % 12 else 88, z)

    # ---- Katorea: el oasis verde y el fuerte rebelde
    p.caja(90, 56, 120, 78, ".")
    camino((90, 70), (112, 70))
    camino((104, 70), (104, 66))
    p.caja(92, 74, 118, 76, "A")                     # las acequias
    p.caja(102, 74, 106, 76, ".")
    for x0 in (90, 95):
        p.caja(x0, 58, x0 + 3, 64, "H")
    edificio(CASA_CUPULA, 106, 61, 104, 59, 109, 63)      # el fuerte
    blanca(102, 62)
    blanca(110, 62)
    for x in (101.5, 109.5):
        mata("op_bandal", x, 64.1, 16, 32, 2, 28.0, (0, 0, 16, 32))
    blanca(93, 67)
    blanca(116, 67)
    for x, z in ((90, 66), (98, 60), (116, 58), (119, 62), (113, 77), (93, 77), (108, 77), (97, 67), (112, 66)):
        palma(x, z)

    # ---- Erumalu: las ruinas enterradas
    edificio(RUINA_CON_PUERTA, 67, 49, 64, 46, 71, 52)
    edificio(RUINA, 50, 42, 47, 39, 54, 45)
    for x, z in ((60, 44), (64, 44), (70, 44), (74, 48), (50, 50), (52, 54), (64, 56), (70, 56), (76, 54),
                 (74, 38), (62, 38)):
        cosa("op_columna", x, z, 16, 28 + 4 * r.randrange(2), (0, 0, 16, 32))
    for x, z in ((48, 56), (66, 38), (78, 46), (46, 38)):
        cosa("op_adesierto", x, z, 32, 48, (0, 0, 32, 64), caida=12)
    for x, z in ((74, 55), (44, 44), (76, 44)):
        p.objeto(ROCA_GRIS, x, z, huella=((-1, 0), (0, 0)))
    p.objeto(CARTEL, 61, 56)

    # ---- el Café de la Araña
    edificio(TABERNA, 38, 42.8, 36, 41, 41, 43)
    for x, z in ((33, 44), (41, 44)):
        cosa("op_cactus", x, z, 32, 32, (0, 0, 32, 32))

    # ---- Rainbase: el oasis amurallado y el casino
    p.caja(4, 38, 30, 68, "l")
    p.caja(3, 37, 31, 38, "X")
    p.caja(3, 38, 4, 68, "X")
    p.caja(30, 38, 31, 68, "X")
    p.caja(3, 68, 31, 69, "X")
    p.caja(30, 52, 31, 56, "l")                      # la puerta este
    p.caja(16, 37, 20, 38, "l")                      # y la norte, hacia Yuba
    p.caja(5, 58, 29, 61, "A")                       # el canal y su puente
    p.caja(16, 58, 20, 61, "=")
    edificio(CASINO, 18, 45.5, 12, 40, 24, 48)
    for x in (12.0, 22.0):
        mata("op_bandal", x, 49.1, 16, 32, 2, 30.0, (0, 0, 16, 32))
    for x, k in ((7, 54), (26, 44), (7, 65), (26, 65)):
        blanca(x, k)
    puesto(PUESTO_FRUTA, 9, 61)
    puesto(PUESTO_FLORES, 24, 61)
    for x, z in ((8, 50), (27, 50), (12, 63), (22, 63), (6, 40), (27, 40), (13, 55), (21, 55)):
        palma(x, z)
    p.objeto(CARTEL, 26, 54)

    # ---- Yuba: el pozo, las casas medio enterradas y la excavación
    p.caja(7, 10, 30, 28, "s")
    cosa("op_pozo", 18, 18, 32, 32, (0, 0, 32, 32), ((-1, 0), (0, 0), (1, 0), (0, -1)))
    blanca(10, 14)
    blanca(25, 13)
    blanca(26, 23)
    for x0, z0, x1, z1 in ((8, 22, 14, 23), (8, 27, 14, 28), (8, 23, 9, 27)):
        p.caja(x0, z0, x1, z1, "X")                  # el borde de la zanja
    for x, z in ((6, 12), (30, 20), (14, 12)):
        cosa("op_adesierto", x, z, 32, 48, (0, 0, 32, 64), caida=12)
    for x, z in ((11, 25), (28, 29), (25, 32)):
        cosa("op_hueso", x, z, 32, 16, (0, 0, 64, 32))
    p.objeto(CARTEL, 20, 28)

    # ---- el paso rocoso, al norte
    for x0, z0, x1, z1 in ((34, 6, 46, 14), (38, 18, 52, 24), (50, 6, 66, 12), (62, 20, 74, 28), (34, 28, 48, 33),
                           (72, 8, 79, 16)):
        p.caja(x0, z0 + 1, x1, z1 - 1, "N")
        p.caja(x0 + 1, z0, x1 - 1, z1, "N")
        for x in range(x0 + 2, x1 - 2, 5):           # borde quebrado y peñascos encima
            zz = r.choice((z0 - 1, z1))
            p.caja(x, zz, x + r.choice((1, 2)), zz + 1, "N", solo="s")
            mata("rock01", x + r.random(), z0 + 1.5 + r.random() * (z1 - z0 - 2.5), 24, 22, 14, 34.0, (0, 0, 32, 32))
        for x, z in ((x0 - 1, z1 - 1), (x1, z0 + 2)):
            if p.g[z][x] == "s" and (x, z) not in p.bloqueos:
                p.objeto(ROCA_PARDA, x, z)

    # ---- Alubarna: la capital sobre su muralla
    p.caja(90, 6, 121, 33, "l")
    p.caja(89, 5, 122, 6, "y")
    p.caja(89, 6, 90, 34, "Y")
    p.caja(121, 6, 122, 34, "Y")
    p.caja(89, 33, 122, 34, "Y")
    p.caja(101, 33, 107, 34, "l")                    # la puerta, con su escalinata
    p.caja(102, 34, 106, 38, "#")
    for x in (100, 107):
        cosa("op_pilar", x, 34, 16, 48, (0, 0, 16, 32))
        mata("op_bandal", x + 0.5, 35.0, 16, 32, 2, 36.0, (0, 0, 16, 32))
    edificio(PALACIO, 105, 10.25, 99, 5, 112, 13)
    for x in (93.5, 115.5):
        edificio(CASA_CUPULA, x, 10, int(x) - 2, 7, int(x) + 3, 12)
    blanca(117, 20)
    edificio(TORRE, 93.5, 20.5, 92, 19, 96, 22)          # la torre del reloj
    blanca(94, 28)
    blanca(116, 28)
    puesto(PUESTO_FLORES, 101, 24)
    puesto(PUESTO_FRUTA, 115, 24)
    for x, z in ((98, 18), (110, 18), (98, 24), (110, 24), (101, 16), (107, 16), (91, 9), (120, 9)):
        palma(x, z)
    edificio(FUENTE, 101, 20.5, 100, 19, 103, 22)
    p.objeto(CARTEL, 108, 31)

    # ---- cactus, huesos y piedras por las dunas
    ocupado = set(p.bloqueos)
    for x, z in ((32, 60), (46, 58), (30, 70), (44, 74), (22, 74), (12, 72), (66, 30), (56, 22), (44, 40),
                 (76, 24), (94, 46), (116, 46), (120, 52), (96, 52), (34, 16), (26, 34), (44, 68), (72, 60),
                 (48, 30), (58, 32), (112, 42), (8, 34)):
        if p.g[z][x] == "s" and (x, z) not in ocupado:
            if r.random() < 0.7:
                cosa("op_cactus", x, z, 32, 24 + 8 * r.randrange(2), (0, 0, 32, 32))
            else:
                cosa("op_hueso", x, z, 32, 16, (0, 0, 64, 32))
    for x, z in ((30, 30), (54, 16), (68, 16), (78, 34), (94, 38), (110, 50), (14, 76), (38, 76)):
        if p.g[z][x] == "s" and (x, z) not in p.bloqueos:
            cosa("op_roca", x, z, 32, 24, (0, 0, 32, 32))

    p.puertas = {"taberna": (69, 69), "cafe": (37, 43), "casino": (17, 48), "palacio": (104, 13)}
    return dict(nombre="Alabasta", clave="alabasta", mapa=52, mapa_nombre="MAP_CERULEAN",
                matriz=None, ancho=4, alto=3, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=a)


def jaya():
    """Jaya, según su atlas: al oeste Mock Town, el pueblo de los piratas, con sus muelles, su plaza
    y sus tabernas; en el centro el bosque tropical donde se esconde el pájaro del sur; al norte la
    meseta y al sur los acantilados; al este la casa de Cricket, con su fachada de castillo; y mar
    adentro, al nordeste, la corriente que sube hasta el cielo."""
    p = Plano(4, 3, fondo="~")
    a = []
    r = random.Random(15)

    def mata(tex, x, z, ancho, alto, caida=8, base=16.0, uv=None):
        a.append(("mata", tex, x, z, ancho, alto, caida, base, uv or (0, 0, ancho, alto)))

    def camino(*puntos):
        for (x0, z0), (x1, z1) in zip(puntos, puntos[1:]):
            p.caja(min(x0, x1), min(z0, z1), max(x0, x1) + 3, max(z0, z1) + 3, ":")

    def palma(x, z):
        mata("op_palmera", x + 0.5, z + 0.9, 52, 60, 14, 16.0, (4, 0, 60, 64))
        p.bloqueos.add((x, z))

    def cosa(tex, x, z, ancho=16, alto=16, uv=None, ocupa=((0, 0),), caida=6):
        mata(tex, x + 0.5, z + 0.9, ancho, alto, caida, 16.0, uv or (0, 0, ancho, alto))
        p.bloqueos.update((x + i, z + j) for i, j in ocupa)

    # ---- la isla: hierba con su costa de arena
    for x0, z0, x1, z1 in ((24, 8, 100, 14), (14, 14, 112, 30), (10, 24, 116, 58), (14, 58, 112, 72),
                           (20, 72, 100, 78), (26, 78, 92, 82)):
        p.caja(x0 - 2, z0 - 2, x1 + 2, z1 + 2, "a")
    for x0, z0, x1, z1 in ((24, 8, 100, 14), (14, 14, 112, 30), (10, 24, 116, 58), (14, 58, 112, 72),
                           (20, 72, 100, 78), (26, 78, 92, 82)):
        p.caja(x0, z0, x1, z1, ".")

    # ---- la meseta del norte y los acantilados del sur
    for x0, z0, x1, z1 in ((42, 8, 60, 16), (64, 8, 86, 14), (48, 76, 66, 82), (70, 74, 90, 82)):
        p.caja(x0, z0 + 1, x1, z1 - 1, "M")
        p.caja(x0 + 1, z0, x1 - 1, z1, "M")
    for x in (61.5, 80.0):                                   # las cascadas
        mata("op_cascada", x, 16.2 if x < 70 else 14.2, 48, 40, 4, 16.0, (0, 0, 32, 64))

    # ---- los caminos: del pueblo a la casa de Cricket, por el borde del bosque y por dentro
    camino((40, 46), (50, 46), (50, 24), (66, 24), (66, 18), (92, 18), (92, 38), (104, 38), (104, 44))
    camino((50, 46), (50, 66), (68, 66), (68, 70), (96, 70), (96, 52), (104, 52), (104, 44))
    camino((50, 46), (68, 46))                               # hasta el claro del pájaro
    camino((68, 46), (68, 34), (80, 34))
    camino((68, 46), (68, 56), (82, 56))
    camino((82, 48), (82, 56))                               # al otro claro de hierba

    # ---- Mock Town: el empedrado, los muelles y las casas
    p.caja(14, 28, 44, 68, "l")
    camino((43, 46), (50, 46))
    for z in (32, 46, 62):
        p.caja(3, z, 14, z + 3, "=")
    p.caja(10, 28, 14, 68, "=")                              # la pasarela del puerto
    for x, z in ((10, 36), (10, 41), (10, 55), (12, 66)):
        cosa("op_barril", x, z)
    for x, z in ((12, 30), (13, 30), (11, 58), (12, 58)):
        cosa("op_caja", x, z)

    p.caja(19, 33, 26, 37, "B")                              # Pub and Pies
    p.edificios.append((TABERNA_GRANDE, 22.3, 35.5))
    p.puertas["pub"] = (24, 37)
    p.caja(32, 32, 41, 38, "B")                              # Wild Cherry
    p.edificios.append((CASONA, 36.5, 36.5))
    p.puertas["cherry"] = (34, 37)
    mata("op_toldo", 33.4, 38.2, 48, 16, 6, 36.0, (0, 0, 48, 16))
    p.casa(CASA_GABLETE, 23, 56, "hotel")                    # el Hotel Tropical
    p.casa(CASA_TEJA_ROJA, 37, 58)                           # el comercio, cerrado
    for x, k, modelo in ((18, 44, CASA_TEJA_ROJA), (39, 46, CASA_TEJA_ROSA), (18, 64, CASA_TEJA_ROSA),
                         (30, 64, CASA_TEJA_ROJA), (40, 66, CASA_TEJA_ROJA), (26, 30, CASA_TEJA_ROSA)):
        p.casa(modelo, x, k)
    p.objeto(FUENTE, 29, 46, huella=tuple((dx, dz) for dx in range(-1, 2) for dz in range(-1, 2)))
    for x, z in ((24, 42), (34, 42), (24, 51), (34, 51)):
        p.objeto(FAROL, x, z)
    for x, z in ((26, 42), (31, 42), (26, 51), (31, 51)):
        p.edificios.append((BANCO, x + 1.0, z + 0.5))
        p.bloqueos.update(((x, z), (x + 1, z)))
    for x, z in ((23, 44), (35, 44), (23, 49), (35, 49), (15, 30), (42, 30), (15, 52), (42, 54), (28, 58),
                 (15, 40)):
        palma(x, z)
    p.objeto(PUESTO_FRUTA, 30, 58, huella=tuple((dx, 0) for dx in range(-3, 4)))
    p.objeto(CARTEL, 16, 47)

    # ---- la casa de Cricket: su fachada de castillo, la mesa de trabajo y la barca
    p.caja(96, 26, 116, 50, "a")
    camino((92, 38), (104, 38), (104, 44))
    p.casa(CASA_TEJA_ROJA, 108, 33, "cricket")
    for x in (100.5, 116.0):
        p.edificio(TORRE, x, 32.0, int(x) - 2, 30, int(x) + 2, 35)
    for x0, x1 in ((103, 105), (111, 114)):
        p.caja(x0, 33, x1, 35, "X")
    cosa("op_mesa", 100, 42, 32, 24, (0, 0, 32, 24), ((0, 0), (1, 0)))
    cosa("op_barril", 113, 40)
    cosa("op_barril", 114, 40)
    cosa("op_caja", 98, 40)
    p.objeto(CARTEL, 110, 39)
    p.caja(116, 44, 123, 47, "=")
    for x, z in ((97, 28), (98, 47), (114, 47), (96, 56), (112, 28)):
        palma(x, z)

    # ---- el claro del pájaro del sur
    p.caja(66, 40, 76, 50, ".")
    camino((68, 46), (72, 46))
    p.flores(66, 40, 76, 50, 0.3, 5)
    cosa("op_tocon", 73, 42, 32, 24, (0, 0, 32, 24))

    # ---- hierba alta a los lados de los caminos (salen animales)
    for x0, z0, x1, z1 in ((53, 30, 60, 36), (74, 22, 82, 28), (54, 54, 62, 62), (76, 60, 88, 66),
                           (84, 42, 90, 50), (30, 72, 40, 76)):
        p.caja(x0, z0, x1, z1, "h", solo=".")

    # ---- el bosque: todo lo que queda de hierba lejos de los caminos
    for z in range(16, 74, 2):
        for x in range(44, 96, 2):
            if (66 <= x < 76 and 40 <= z < 50) or r.random() < 0.08:
                continue
            if all(p.g[z + j][x + i] == "." and (x + i, z + j) not in p.bloqueos for i in (0, 1) for j in (0, 1)):
                p.arbol(x, z)
    p.bosque(24, 10, 40, 24)
    p.bosque(14, 70, 28, 74)
    p.bosque(106, 58, 114, 70)
    for x, z in ((44, 22), (60, 72), (92, 62), (108, 56), (22, 76), (90, 26), (46, 74), (34, 14)):
        if p.g[z][x] in ".a":
            palma(x, z)

    # ---- el mar: arrecifes, y la corriente del nordeste con su remolino
    for x, z in ((6, 20), (8, 78), (30, 90), (70, 90), (100, 86), (122, 70), (118, 90), (50, 3), (90, 3),
                 (3, 74), (124, 34)):
        p.poner(x, z, "R")
    for x, z in ((116, 10), (121, 10)):
        mata("op_cascada", x + 0.5, z + 0.5, 56, 96, 6, 12.0, (0, 0, 32, 64))
        p.bloqueos.update((x + i, z + j) for i in (-1, 0, 1) for j in (-1, 0))
    for x, z in ((119.0, 14.0), (113.0, 12.0)):
        p.edificios.append((REMOLINO, x, z, MAR_DEL_MUNDO + 0.3))
    p.objeto(CARTEL, 46, 45)

    return dict(nombre="Jaya", clave="jaya", mapa=54, mapa_nombre="MAP_VERMILION",
                matriz=None, ancho=4, alto=3, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=a)


def skypiea():
    """La isla del cielo, según su atlas: el mar de nubes; al sur la Puerta del Cielo; al oeste Angel
    Island, la ciudad blanca de cúpulas con su playa y sus muelles; al norte la aldea shandian, de
    chozas sobre las nubes; y al este el Upper Yard, con su bosque, las ruinas doradas de Shandora,
    el santuario, el altar y el mirador de las nubes."""
    p = Plano(4, 3, fondo="~")
    a = []
    r = random.Random(16)

    def mata(tex, x, z, ancho, alto, caida=8, base=16.0, uv=None):
        a.append(("mata", tex, x, z, ancho, alto, caida, base, uv or (0, 0, ancho, alto)))

    def camino(c, *puntos):
        for (x0, z0), (x1, z1) in zip(puntos, puntos[1:]):
            p.caja(min(x0, x1), min(z0, z1), max(x0, x1) + 3, max(z0, z1) + 3, c)

    def nube(*cajas):
        """Tierra de nube: cada caja con las esquinas recortadas, para que se vea redondeada."""
        for x0, z0, x1, z1 in cajas:
            p.caja(x0, z0 + 2, x1, z1 - 2, "n")
            p.caja(x0 + 2, z0, x1 - 2, z1, "n")
            p.caja(x0 + 1, z0 + 1, x1 - 1, z1 - 1, "n")

    def palma(x, z):
        mata("op_palmera", x + 0.5, z + 0.9, 52, 60, 14, 16.0, (4, 0, 60, 64))
        p.bloqueos.add((x, z))

    def pieza(modelo, x, z, medio=1, fondo=1):
        """Objeto del juego de medio*2 x fondo casillas, centrado en x."""
        p.objeto(modelo, x, z, huella=tuple((dx, -dz) for dx in range(-medio, medio + 1) for dz in range(fondo)))

    # ---- la Puerta del Cielo, al sur, con su campanario y sus banderas
    nube((30, 76, 54, 90))
    p.caja(39, 80, 45, 90, "l")
    p.edificios.append((ARCO_BLANCO, 41.7, 83.5))
    p.bloqueos.update((x, z) for x in (38, 39, 44, 45) for z in (83, 84))
    for x in (33, 50):
        pieza(ESTATUA_BLANCA, x, 80, 0)
        pieza(ANTORCHA, x, 86, 0)
    p.objeto(CARTEL, 36, 84)

    # ---- Angel Island: la ciudad blanca
    nube((6, 34, 48, 62), (10, 30, 40, 40), (8, 56, 46, 68))
    p.caja(41, 66, 47, 78, "n")                              # el puente de nubes de la Puerta
    camino("p", (42, 64), (42, 79))
    p.caja(8, 58, 24, 66, "a")                               # la Playa del Ángel
    for z in (68, 72):
        p.caja(28, z - 2, 31, z + 3, "=")
    p.caja(28, 66, 40, 69, "=")
    p.caja(36, 68, 39, 75, "=")
    p.caja(20, 42, 36, 52, "l")                              # la plaza central
    camino("l", (26, 50), (26, 62), (31, 62), (31, 66))
    camino("p", (20, 46), (12, 46), (12, 58))
    camino("p", (34, 46), (46, 46))
    camino("p", (26, 42), (26, 40))
    camino("p", (34, 44), (38, 44), (38, 38), (42, 38))
    camino("p", (20, 44), (16, 44), (16, 38))
    p.edificio(CASA_CUPULA, 27.5, 37.0, 24, 34, 31, 40)      # el templo de la cúpula
    p.casa(CASA_BLANCA, 42, 35, "conis")                     # la casa de Conis y Pagaya
    for x, k in ((16, 35), (12, 40), (44, 52), (14, 53), (42, 59)):
        p.casa(CASA_BLANCA, x, k)
    p.edificio(CASA_CUPULA, 40.5, 42.5, 38, 40, 44, 45)
    p.edificio(CASA_CUPULA, 9.5, 49.0, 7, 46, 12, 51)
    for x in (18, 22, 34, 38):                               # Lovely Street: los puestos
        pieza(PUESTO_FRUTA if x % 4 == 2 else PUESTO_FLORES, x, 55, 1)
    pieza(FUENTE, 27, 47, 1, 2)
    for x, z in ((21, 43), (34, 43), (21, 50), (34, 50)):
        p.objeto(FAROL, x, z)
    for x, z in ((10, 60), (14, 58), (22, 60), (9, 55), (32, 58), (46, 56), (8, 38), (33, 32), (20, 32),
                 (46, 44), (45, 63), (18, 50), (36, 51)):
        palma(x, z)
    p.objeto(CARTEL, 33, 64)
    p.objeto(CARTEL, 45, 43)

    # ---- el puente de nubes que lleva al Upper Yard
    p.caja(46, 46, 68, 49, "n")
    p.caja(46, 47, 68, 48, "p")
    for x in (50, 62):
        pieza(ESTATUA_BLANCA, x, 45, 0)

    # ---- la aldea shandian, al norte
    nube((8, 6, 46, 26), (14, 2, 38, 10))
    p.caja(20, 14, 34, 22, "l")
    camino("p", (26, 21), (26, 24))
    p.caja(35, 24, 41, 33, "n")                              # el puente de nubes a la ciudad
    camino("p", (36, 22), (36, 33))
    for x, z, puerta in ((27, 9, "shandia"), (14, 12, None), (40, 12, None), (14, 21, None), (41, 21, None)):
        p.edificios.append((CHOZA, x + 1.0, z + 0.5))     # el hueco de la puerta queda sobre la casilla x
        p.bloqueos.update((x + dx, z + dz) for dx in range(-1, 3) for dz in range(-2, 2))
        p.caja(x - 1, z + 2, x + 2, z + 3, "p")
        if puerta:
            p.puertas[puerta] = (x, z + 1)
            p.bloqueos.discard((x, z + 1))
    for x in (21, 33):
        pieza(TOTEM, x, 15, 0)
        pieza(ANTORCHA, x, 20, 0)
    for x, z in ((19, 8), (34, 8), (10, 17), (44, 17), (32, 23), (18, 23)):
        palma(x, z)
    mata("op_hoguera", 27.5, 17.9, 24, 24, 6)
    p.bloqueos.add((27, 17))
    p.objeto(CARTEL, 23, 23)

    # ---- el Upper Yard: tierra de verdad, con su borde de nubes
    nube((64, 6, 124, 84), (60, 20, 70, 72))
    for x0, z0, x1, z1 in ((68, 10, 120, 76), (66, 22, 122, 70), (74, 74, 112, 80)):
        p.caja(x0, z0, x1, z1, ".")
    camino(":", (67, 46), (76, 46), (76, 58), (92, 58), (92, 70), (92, 74))
    camino(":", (76, 46), (76, 30), (78, 30), (78, 29))
    camino(":", (78, 30), (96, 30), (96, 36), (110, 36), (110, 20), (113, 20), (113, 18))
    camino(":", (92, 58), (110, 58), (110, 36))
    camino(":", (96, 36), (96, 58))

    # ---- Shandora: la ciudad de oro
    p.caja(78, 60, 108, 74, "l")
    camino("l", (92, 58), (92, 74))
    for x, z, m in ((82, 64, RUINA), (103, 64, RUINA_2), (83, 72, RUINA_1), (102, 72, RUINA)):
        p.edificio(m, x + 0.5, z + 0.5, x - 3, z - 3, x + 4, z + 3)
    p.edificio(RUINA_CON_PUERTA, 92.5, 64.0, 89, 61, 96, 67)  # la gran pirámide de ruinas
    camino("l", (86, 68), (98, 68), (98, 60))
    camino("l", (86, 68), (86, 60))
    for x, z in ((89, 71), (96, 71), (80, 68), (107, 68)):
        pieza(PEDESTAL, x, z, 0)

    # ---- el santuario de Dios, al noroeste del bosque
    p.caja(70, 14, 88, 31, "l")
    p.edificio(PALACIO, 78.5, 21.5, 73, 15, 85, 27)
    p.puertas["santuario"] = (78, 27)
    for x in (73, 83):
        pieza(ANTORCHA, x, 29, 0)
        pieza(ESTATUA, x, 28, 0)

    # ---- el Mirador de las Nubes: una plaza redonda de pilares con su estatua
    p.caja(94, 24, 104, 33, "l")
    p.caja(96, 22, 102, 33, "l")
    pieza(ESTATUA_BLANCA, 99, 25, 0)
    for x, z in ((96, 23), (102, 23), (95, 27), (103, 27), (96, 31), (102, 31)):
        pieza(PEDESTAL, x, z, 0)

    # ---- el altar, al nordeste
    p.caja(108, 10, 120, 20, "l")
    for x in (109, 118):
        for z in (11, 17):
            pieza(PEDESTAL, x, z, 0)
    pieza(ESTATUA, 114, 12, 0)
    for x in (111, 117):
        pieza(ANTORCHA, x, 14, 0)

    # ---- las cascadas contra la pared de piedra
    p.caja(108, 42, 120, 45, "M")
    for x in (111.0, 116.5):
        mata("op_cascada", x, 45.2, 48, 40, 4, 16.0, (0, 0, 32, 64))

    # ---- los claros de las cuatro pruebas
    for x0, z0, x1, z1 in ((80, 34, 90, 44), (80, 48, 90, 56), (112, 48, 120, 56), (100, 44, 108, 54)):
        p.caja(x0, z0, x1, z1, ".")
    camino(":", (84, 40), (94, 40), (96, 40))
    camino(":", (84, 52), (76, 52))
    camino(":", (114, 52), (110, 52))
    camino(":", (102, 48), (96, 48))
    for x0, z0, x1, z1 in ((101, 45, 104, 47), (105, 49, 107, 52), (101, 51, 103, 53)):
        p.caja(x0, z0, x1, z1, "A")                          # el pantano

    # ---- hierba alta junto a los caminos (salen animales)
    for x0, z0, x1, z1 in ((68, 34, 74, 42), (68, 56, 74, 64), (80, 31, 92, 34), (112, 24, 120, 32),
                           (112, 60, 120, 68), (68, 66, 76, 72)):
        p.caja(x0, z0, x1, z1, "h", solo=".")

    # ---- el bosque: todo lo que queda de hierba lejos de los caminos
    claros = ((80, 34, 90, 44), (80, 48, 90, 56), (112, 48, 120, 56), (100, 44, 108, 54))
    for z in range(10, 80, 2):
        for x in range(66, 122, 2):
            if any(x0 <= x < x1 and z0 <= z < z1 for x0, z0, x1, z1 in claros) or r.random() < 0.06:
                continue
            # la copa tapa la casilla de arriba: que no sea camino ni claro, o no se te vería
            if any(p.g[z - 1][x + i] in ":l" or any(x0 <= x + i < x1 and z0 <= z - 1 < z1 for x0, z0, x1, z1 in claros)
                   for i in (0, 1)):
                continue
            if all(p.g[z + j][x + i] == "." and (x + i, z + j) not in p.bloqueos for i in (0, 1) for j in (0, 1)):
                p.arbol(x, z)
    for x, z in ((66, 26), (66, 66), (120, 24), (120, 72), (70, 74), (114, 78)):
        if p.g[z][x] in ".n":
            palma(x, z)
    p.objeto(CARTEL, 70, 45)
    p.objeto(CARTEL, 95, 75)

    # ---- jirones de nube sueltos sobre el mar blanco
    for x, z, w, h in ((56, 6, 9, 6), (50, 24, 6, 5), (56, 62, 8, 6), (62, 88, 7, 5), (12, 80, 9, 6),
                       (116, 90, 8, 5), (2, 20, 6, 5), (20, 90, 6, 4), (74, 1, 8, 4), (103, 1, 9, 4)):
        nube((x, z, x + w, z + h))
        p.bloqueos.update((i, j) for j in range(z, z + h) for i in range(x, x + w)     # son de adorno: el
                          if p.g[j][i] == "n")                                          # barco no atraca

    # ---- la orilla del Upper Yard donde se deja el barco
    p.caja(91, 78, 94, 87, "=")

    return dict(nombre="Skypiea", clave="skypiea", mapa=53, mapa_nombre="MAP_LAVENDER",
                matriz=None, ancho=4, alto=3, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=a)


def cormoran():
    """Bastión Cormorán, una base de la Marina de diseño propio: un puerto en herradura con la bocana
    al oeste, entre dos puntas con sus torres; el mando arriba, al norte, sobre un escalón de roca;
    el astillero a levante y, al sur, el comedor, la enfermería y los barracones."""
    p = Plano(4, 3, fondo="~")
    a = []

    def mata(tex, x, z, ancho, alto, caida=8, base=16.0, uv=None):
        a.append(("mata", tex, x, z, ancho, alto, caida, base, uv or (0, 0, ancho, alto)))

    def cosa(tex, x, z, ancho=16, alto=16, ocupa=((0, 0),), caida=8):
        mata(tex, x + 0.5, z + 0.9, ancho, alto, caida)
        p.bloqueos.update((x + i, z + j) for i, j in ocupa)

    def roca(x0, z0, x1, z1):
        """Peñasco de esquinas recortadas."""
        p.caja(x0, z0 + 2, x1, z1 - 2, "M")
        p.caja(x0 + 2, z0, x1 - 2, z1, "M")
        p.caja(x0 + 1, z0 + 1, x1 - 1, z1 - 1, "M")

    # ---- la roca: el espinazo del norte, el costado de levante, la muralla del sur y las dos puntas
    roca(22, 4, 116, 15)
    roca(104, 8, 120, 88)
    roca(22, 78, 116, 90)
    roca(14, 8, 32, 34)
    roca(12, 64, 32, 88)
    # ---- los muelles de piedra, por dentro
    p.caja(32, 15, 104, 34, "#")                        # el del mando
    p.caja(88, 34, 104, 64, "#")                        # el del astillero
    p.caja(32, 64, 104, 78, "#")                        # el de servicios
    p.caja(22, 26, 32, 34, "#")                         # el pie de la torre norte
    p.caja(22, 64, 32, 72, "#")                         # y el de la torre sur
    # el escalón de roca del mando, con su escalera
    for x0, x1 in ((36, 58), (68, 90)):
        p.caja(x0, 25, x1, 27, "M")
    a.append(("losa", "op_escalera", 59, 25, 8, 2))
    # ---- los muelles de tablas: el de tu barco sale del sur
    p.caja(58, 50, 62, 64, "=")
    p.caja(52, 56, 68, 59, "=")
    for x0, z0, x1, z1 in ((80, 40, 88, 43), (80, 54, 88, 57), (42, 58, 45, 64), (76, 58, 79, 64),
                           (46, 34, 49, 40), (72, 34, 75, 40)):
        p.caja(x0, z0, x1, z1, "=")

    # ---- el mando
    p.edificio(NAVE_AZUL, 63.0, 17.0, 58, 15, 69, 20)
    p.casa(CASA_AZUL, 75, 17, "oficina")
    p.edificio(CASA_PIZARRA, 43.0, 17.0, 41, 15, 46, 19)
    p.edificio(CASA_GABLETE, 85.0, 17.0, 83, 15, 88, 19)
    p.edificio(CASA_CUPULA, 97.0, 18.0, 94, 16, 100, 20)     # la sala de señales
    for x in (53.5, 56.5, 69.5):
        mata("op_estandarte", x, 20.5, 16, 32, 10, 24.0)
    p.casa(CASA_VERDE, 40, 29, "prision")
    # las torres de las puntas
    for x, z in ((27.0, 30.0), (27.0, 68.0)):
        p.edificio(TORRE, x, z, int(x) - 1, int(z) - 1, int(x) + 2, int(z) + 2)
        mata("op_estandarte", x + 3.0, z + 0.5, 16, 32, 10, 24.0)

    # ---- el astillero, a levante
    p.edificio(LONJA, 98.0, 39.0, 94, 36, 103, 41)
    p.casa(CASA_TEJA_ROJA, 97, 49, "taller")
    p.casa(CASA_AZUL, 97, 72, "almacen")
    p.objeto(BARCA, 92, 58, huella=((-1, 0), (0, 0), (1, 0)))
    for x, z in ((100, 44), (101, 44), (101, 45), (90, 36), (91, 36), (101, 58), (100, 60), (102, 66), (92, 76)):
        a.append(("cubo", "op_caja", x, z, 14 if (x + z) % 2 else 10))
        p.bloqueos.add((x, z))

    # ---- el muelle de servicios, al sur
    p.casa(CASA_TEJA_ROJA, 42, 71, "comedor")
    p.casa(CASA_TEJA_ROSA, 52, 71, "enfermeria")
    p.objeto(PUESTO_FRUTA, 67, 70, huella=((-2, 0), (-1, 0), (0, 0), (1, 0)))
    p.casa(CASA_AZUL, 76, 71, "barracones")
    p.edificio(CASA_GABLETE_2, 86.0, 70.0, 84, 68, 89, 72)

    # ---- faroles, bancos, barriles y banderas
    for x, z in ((34, 33), (56, 33), (69, 33), (90, 33), (89, 48), (34, 65), (56, 65), (69, 65), (89, 65),
                 (48, 21), (78, 21)):
        p.objeto(FAROL, x, z)
    for x, z in ((51, 29), (73, 29)):
        p.edificios.append((BANCO, x + 1.0, z + 0.5))
        p.bloqueos.update(((x, z), (x + 1, z)))
    p.objeto(FUENTE, 62, 29, huella=tuple((dx, dz) for dx in range(-1, 2) for dz in range(-1, 2)))
    for x, z in ((33, 67), (34, 67), (61, 74), (62, 74), (92, 30), (93, 30), (45, 29), (94, 55)):
        cosa("op_barril", x, z, 14, 16)
    p.objeto(CARTEL, 56, 66)
    p.objeto(CARTEL, 66, 27)

    # ---- más pertrechos (sin árboles: en el empedrado se les veía un cuadro de hierba suelta)
    for x, z in ((35, 18), (36, 18), (35, 19), (90, 17), (58, 75), (71, 75)):
        if (x, z) not in p.bloqueos:
            cosa("op_barril", x, z, 14, 16)
    for x, z in ((50, 17), (51, 17), (37, 34), (89, 29), (90, 73), (91, 73)):
        a.append(("cubo", "op_caja", x, z, 14 if (x + z) % 2 else 10))
        p.bloqueos.add((x, z))
    # delante de un peñasco (al norte de él) no se puede estar: la roca taparía a quien pasara
    for z in range(93):
        for x in range(128):
            if p.g[z][x] == "#" and "M" in (p.g[z + 1][x], p.g[z + 2][x]):
                p.bloqueos.add((x, z))
    for x, z in p.puertas.values():
        p.poner(x, z + 1, "#")
        p.bloqueos.discard((x, z + 1))

    return dict(nombre="Bastión Cormorán", clave="cormoran", mapa=56, mapa_nombre="MAP_FUCHSIA",
                matriz=None, ancho=4, alto=3, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=a)


def anillo():
    """Las Praderas del Anillo, un archipiélago de diseño propio: cinco islotes de hierba cosidos por
    bancos de arena alrededor de una laguna. Se desembarca a poniente; al norte pasta el ganado, a
    levante está la cancha de los juegos, al sur la pista y, en la laguna, el barco de Foxy."""
    p = Plano(4, 3, fondo="~")

    def islote(x0, z0, x1, z1):
        """Orilla de arena de dos casillas y hierba dentro, con las esquinas recortadas."""
        for c, m in (("a", 0), (".", 3)):
            a0, b0, a1, b1 = x0 + m, z0 + m, x1 - m, z1 - m
            p.caja(a0 + 3, b0, a1 - 3, b1, c)
            p.caja(a0, b0 + 3, a1, b1 - 3, c)
            p.caja(a0 + 1, b0 + 1, a1 - 1, b1 - 1, c)

    # ---- los islotes
    islote(12, 34, 40, 64)          # el desembarcadero
    islote(38, 4, 84, 34)           # el prado del pastor
    islote(88, 24, 122, 64)         # la cancha
    islote(44, 62, 92, 92)          # la pista
    islote(12, 70, 36, 90)          # los juncos
    # ---- los bancos de arena que los cosen
    for x0, z0, x1, z1 in ((24, 20, 28, 36), (24, 20, 42, 24),                    # poniente - norte
                           (82, 16, 104, 20), (100, 16, 104, 27),                  # norte - levante
                           (100, 62, 104, 80), (90, 76, 104, 80),                  # levante - sur
                           (34, 80, 46, 84), (22, 62, 26, 72)):                    # sur - juncos - poniente
        p.caja(x0, z0, x1, z1, "a", solo="~")
    # ---- el muelle de tu barco
    p.caja(2, 48, 14, 51, "=")

    # ---- caminos
    for x0, z0, x1, z1 in ((14, 49, 37, 50), (26, 36, 27, 49), (25, 49, 26, 62),
                           (59, 19, 60, 31), (48, 23, 72, 24),
                           (93, 41, 94, 56), (93, 41, 97, 42), (93, 55, 103, 56), (101, 56, 102, 61),
                           (60, 66, 76, 67), (100, 27, 101, 33), (93, 33, 101, 34), (93, 33, 94, 41)):
        p.caja(x0, z0, x1, z1, ":", solo=".a")

    # ---- el prado del pastor: su cabaña, el cercado del ganado y hierba alta
    p.casa(CASA_TEJA_ROJA, 61, 16, "choza")
    p.valla(68, 9, 79, 18, puerta=(73, 17))
    for x, z in ((51, 14), (52, 26), (70, 29)):
        p.objeto(FAROL, x, z)
    p.objeto(CARTEL, 62, 23)

    # ---- la cancha de los juegos: valla, arena y graderío de cajas
    p.caja(96, 35, 114, 51, "a")
    p.valla(96, 35, 114, 51, puerta=(96, 41))
    p.poner(96, 42, "a")
    p.casa(CASA_TEJA_ROSA, 109, 57, "caseta")
    p.objeto(PUESTO_FRUTA, 99, 58, huella=((-2, 0), (-1, 0), (0, 0), (1, 0)))
    p.objeto(CARTEL, 95, 39)
    for x, z in ((116, 37), (116, 39), (116, 41), (116, 45), (116, 47), (116, 49)):
        p.objeto(BANCO, x, z, huella=((0, 0), (1, 0)))

    # ---- la pista: un óvalo de tierra alrededor de una charca
    p.caja(54, 68, 84, 86, ":")
    p.caja(58, 72, 80, 82, ".")
    p.caja(62, 74, 76, 80, "A")
    p.objeto(CARTEL, 66, 64)
    for x in (56, 82):
        for z in (66, 87):
            p.objeto(FAROL, x, z)

    # ---- la laguna: la pasarela que lleva al barco de Foxy
    p.caja(70, 52, 72, 64, "=")
    # el barco de la banda de Foxy es el barco grande que trae el propio juego
    p.edificios.append((BARCO_DEL_JUEGO, 71.0, 49.2, MAR_DEL_MUNDO))
    p.bloqueos.update((x, z) for x in range(64, 79) for z in range(44, 52))
    p.puertas["sexyfoxy"] = (70, 52)
    p.edificios.append((PUERTA, 71.126, 52.364))        # la escotilla, pegada al casco

    # ---- árboles largos, flores y rocas
    for x, z in ((16, 40), (18, 56), (32, 38), (34, 56), (30, 58), (16, 46),
                 (42, 10), (46, 8), (54, 8), (42, 22), (76, 24), (78, 28), (44, 28), (66, 28),
                 (92, 30), (108, 28), (114, 30), (116, 54), (92, 58),
                 (48, 66), (86, 66), (86, 82), (48, 84),
                 (16, 76), (28, 74), (22, 84), (28, 82)):
        if all(p.g[z + j][x + i] == "." for i in (0, 1) for j in (0, 1)):
            p.arbol(x, z)
    for x0, z0, x1, z1, d, semilla in ((12, 34, 40, 64, 0.06, 3), (38, 4, 84, 34, 0.08, 5),
                                       (88, 24, 122, 34, 0.08, 7), (44, 62, 92, 92, 0.04, 9),
                                       (12, 70, 36, 90, 0.10, 11)):
        p.flores(x0, z0, x1, z1, d, semilla)
    for x, z in ((36, 42), (50, 30), (80, 20), (118, 34), (90, 86), (20, 72)):
        if p.g[z][x] == ".":
            p.poner(x, z, "r")
    for x, z in p.puertas.values():
        if (x, z) != p.puertas["sexyfoxy"]:
            p.poner(x, z + 1, ":")
            p.bloqueos.discard((x, z + 1))

    return dict(nombre="Praderas del Anillo", clave="anillo", mapa=55, mapa_nombre="MAP_CELADON",
                matriz=None, ancho=4, alto=3, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=[])


def duermevela():
    """Isla Duermevela, de diseño propio: se desembarca por el sur, el pueblo de los soñadores rodea
    la fuente, un bosque de niebla con una sola senda que se retuerce sube hasta los riscos y arriba,
    metido en la montaña, está el palacio donde el caballito guarda los recuerdos."""
    p = Plano(4, 3, fondo="~")

    # ---- la isla: orilla de arena de tres casillas y hierba dentro, con las esquinas recortadas
    for c, m in (("a", 0), (".", 3)):
        a0, b0, a1, b1 = 18 + m, 6 + m, 110 - m, 80 - m
        p.caja(a0 + 6, b0, a1 - 6, b1, c)
        p.caja(a0, b0 + 6, a1, b1 - 6, c)
        p.caja(a0 + 3, b0 + 2, a1 - 3, b1 - 2, c)
        p.caja(a0 + 1, b0 + 4, a1 - 1, b1 - 4, c)
    p.caja(61, 77, 66, 92, "=", solo="~a")                    # el muelle

    # ---- los riscos y, entre ellos, la terraza del palacio
    for x0, z0, x1, z1 in ((38, 12, 90, 30), (42, 10, 86, 12), (44, 30, 60, 32), (68, 30, 84, 32)):
        p.caja(x0, z0, x1, z1, "M", solo=".")
    p.caja(50, 15, 78, 28, "#")
    p.caja(62, 28, 66, 33, ":")                               # la subida
    for x in range(57, 72):                                   # el palacio
        for z in range(15, 21):
            p.poner(x, z, "B")
    p.edificios.append((CASTILLO, 64.0, 17.625))
    p.edificios.append((PUERTA, 64.126, 20.364))
    p.puertas["palacio"] = (63, 20)
    for x in (55, 72):
        p.objeto(FAROL, x, 23)
    for x in (58, 69):
        p.objeto(ESTATUA_BLANCA, x, 23)

    # ---- el pueblo: la plaza con la fuente y las casas
    p.caja(52, 54, 76, 68, "#")
    p.objeto(PEDESTAL, 63, 60, huella=((-1, -1), (0, -1), (1, -1), (-1, 0), (0, 0), (1, 0)))
    p.casa(CASA_AZUL, 44, 58, "posada")
    p.casa(CASA_TEJA_ROJA, 86, 58, "tejedora")
    p.casa(CASA_BLANCA, 44, 69)
    p.casa(CASA_TEJA_ROSA, 86, 69)
    p.casa(CASA_GABLETE, 33, 58)
    p.casa(CASA_VERDE, 97, 58)
    for x0, z0, x1, z1 in ((62, 68, 66, 78), (32, 60, 52, 61), (76, 60, 98, 61), (33, 71, 52, 72),
                           (76, 71, 88, 72), (51, 61, 52, 72), (76, 61, 77, 72), (63, 44, 65, 54)):
        p.caja(x0, z0, x1, z1, ":", solo=".a")
    p.objeto(PUESTO_FRUTA, 56, 73, huella=tuple((dx, 0) for dx in range(-3, 4)))
    p.objeto(PUESTO_FLORES, 72, 73, huella=tuple((dx, 0) for dx in range(-3, 4)))
    p.objeto(CARTEL, 60, 76)
    for x in (52, 75):
        p.objeto(FAROL, x, 54)
    p.edificio(TORRE, 27.0, 70.0, 25, 68, 29, 73)             # el faro de los que vuelven

    # ---- el bosque de niebla: una sola senda, que da vueltas
    for x0, z0, x1, z1 in ((52, 44, 65, 46), (52, 36, 54, 45), (54, 36, 76, 38), (74, 36, 76, 42),
                           (63, 32, 65, 37)):
        p.caja(x0, z0, x1, z1, ":", solo=".")
    for x0, z0, x1, z1 in ((28, 32, 100, 34), (24, 34, 104, 36), (22, 36, 106, 44), (24, 44, 104, 46),
                           (28, 46, 100, 48), (34, 48, 46, 50), (82, 48, 94, 50)):     # sin esquinas rectas
        p.bosque(x0, z0, x1, z1)
    for x, z in ((24, 14), (30, 12), (28, 20), (34, 18), (24, 26), (32, 26), (92, 12), (98, 16),
                 (94, 22), (102, 24), (92, 28), (100, 30), (24, 52), (104, 68), (24, 62)):
        if all(p.g[z + j][x + i] == "." for i in (0, 1) for j in (0, 1)):
            p.arbol(x, z)

    # ---- flores, matas y rocas
    for x0, z0, x1, z1, d, semilla in ((22, 10, 38, 32, 0.12, 3), (90, 10, 106, 32, 0.12, 5),
                                       (28, 50, 100, 76, 0.05, 7), (50, 15, 78, 28, 0.0, 9)):
        p.flores(x0, z0, x1, z1, d, semilla)
    for x, z in ((10, 30), (12, 56), (116, 24), (118, 62), (44, 88), (82, 86), (112, 82), (14, 80)):
        p.poner(x, z, "R")
    for x, z in p.puertas.values():
        p.poner(x, z + 1, "#" if z < 30 else ":")
        p.bloqueos.discard((x, z + 1))

    return dict(nombre="Isla Duermevela", clave="duermevela", mapa=59, mapa_nombre="MAP_SAFFRON",
                matriz=None, ancho=4, alto=3, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=[])


def temporal():
    """La Cala del Temporal, de diseño propio: una ensenada donde fondeó el barco que los piratas de
    Kibagaeru le han quitado a Foxy, un farallón con su gruta a poniente y, al noreste, un cabo que
    amanece helado."""
    p = Plano(4, 3, fondo="~")

    def redonda(x0, z0, x1, z1, c, corte=3):
        p.caja(x0 + corte, z0, x1 - corte, z1, c)
        p.caja(x0, z0 + corte, x1, z1 - corte, c)
        p.caja(x0 + 1, z0 + 1, x1 - 1, z1 - 1, c)

    # ---- la cala: orilla de arena, hierba dentro y la ensenada abierta al sur
    redonda(16, 24, 82, 92, "a", 5)
    redonda(19, 27, 79, 89, ".", 4)
    p.caja(38, 60, 76, 82, "a")
    p.caja(40, 62, 74, 82, "~")
    for x0, z0, x1, z1 in ((40, 62, 43, 63), (40, 64, 41, 65), (71, 62, 74, 63), (73, 64, 74, 66),      # la ensenada,
                           (40, 80, 43, 82), (40, 78, 41, 79), (71, 80, 74, 82), (73, 77, 74, 79)):     # redondeada
        p.caja(x0, z0, x1, z1, "a")
    for x, z in ((45, 66), (70, 68), (68, 79)):
        p.poner(x, z, "R")
    p.caja(4, 52, 22, 55, "=")                                   # el muelle de poniente
    for x0, z0, x1, z1 in ((22, 53, 34, 54), (33, 40, 34, 58), (33, 40, 62, 41), (61, 32, 62, 58),
                           (34, 56, 38, 57), (37, 56, 38, 86), (38, 85, 74, 86), (62, 32, 78, 33)):
        p.caja(x0, z0, x1, z1, ":", solo=".a")

    # ---- el barco de Foxy (el grande del propio juego) y la pasarela desde la orilla
    p.caja(56, 77, 58, 85, "=")
    p.edificios.append((BARCO_DEL_JUEGO, 57.0, 74.2, MAR_DEL_MUNDO))
    p.bloqueos.update((x, z) for x in range(50, 65) for z in range(69, 77))
    p.puertas["cabina"] = (56, 77)
    p.edificios.append((PUERTA, 57.126, 77.364))

    # ---- el farallón y su gruta
    p.caja(21, 30, 34, 36, "M")
    p.caja(23, 28, 32, 29, "M")
    p.caja(25, 26, 29, 27, "M")
    p.caja(19, 33, 20, 38, "M")
    p.caja(35, 32, 36, 35, "M")
    for x, z in ((20, 41), (23, 38), (32, 38), (37, 36), (22, 46), (36, 47)):
        p.poner(x, z, "r")
    for x0, z0, x1, z1 in ((24, 43, 29, 48), (50, 52, 57, 56), (66, 28, 74, 30), (24, 68, 33, 69)):
        p.caja(x0, z0, x1, z1, ",", solo=".")
    p.puertas["gruta"] = (27, 36)
    p.edificios.append((PUERTA, 28.126, 36.364))
    p.caja(27, 37, 28, 41, ":")
    p.caja(27, 40, 34, 41, ":")

    # ---- el campamento de los de Kibagaeru y las casas de la cala
    p.casa(CASA_BLANCA, 46, 34, "cobertizo")
    p.casa(CASA_GABLETE, 25, 70, "lonja")
    p.objeto(PUESTO_FRUTA, 46, 52, huella=((-2, 0), (-1, 0), (0, 0), (1, 0)))
    for x, z in ((36, 38), (60, 38), (36, 62), (40, 84), (72, 84)):
        p.objeto(FAROL, x, z)
    p.objeto(CARTEL, 24, 50)
    p.objeto(CARTEL, 96, 30)

    # ---- el cabo helado, al noreste: nieve, placas de hielo y un paredón al norte
    redonda(86, 8, 120, 44, "n", 6)
    p.caja(78, 31, 87, 34, "n")                                  # el paso helado desde la cala
    for x0, z0, x1, z1 in ((90, 44, 99, 46), (101, 44, 103, 45), (118, 15, 121, 16), (121, 36, 123, 39),
                           (82, 36, 84, 37), (83, 27, 85, 28)):                     # témpanos
        p.caja(x0, z0, x1, z1, "i", solo="~")
    for x0, z0, x1, z1 in ((86, 32, 95, 33), (94, 20, 95, 33), (94, 20, 106, 21), (105, 14, 106, 21)):
        p.caja(x0, z0, x1, z1, "p", solo="n")
    p.caja(92, 6, 114, 10, "W")
    p.caja(96, 4, 110, 7, "w")
    for x0, z0, x1, z1 in ((88, 16, 90, 18), (114, 24, 116, 26), (90, 38, 92, 40), (112, 36, 115, 38),
                           (100, 30, 102, 32)):
        p.caja(x0, z0, x1, z1, "u")

    # ---- arbolado, flores y rocas
    for x0, z0, x1, z1 in ((38, 26, 56, 30), (64, 36, 76, 46), (66, 48, 78, 58), (20, 58, 32, 66),
                           (20, 76, 34, 86), (40, 44, 56, 50)):
        p.bosque(x0, z0, x1, z1)
    for x0, z0, x1, z1, d, semilla in ((19, 27, 79, 58, 0.04, 3), (19, 58, 37, 89, 0.06, 5)):
        p.flores(x0, z0, x1, z1, d, semilla)
    for x, z in ((12, 40), (10, 70), (84, 60), (92, 66), (46, 96 - 3), (114, 56), (6, 20), (124, 8), (81, 39), (122, 22), (124, 30), (112, 50),
                 (84, 22), (10, 80), (30, 14), (96, 80)):
        p.poner(x, z, "R")

    return dict(nombre="Cala del Temporal", clave="temporal", mapa=58, mapa_nombre="MAP_INDIGO_PLATEAU",
                matriz=None, ancho=4, alto=3, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=[])


def azud():
    """Puerto Azud, de diseño propio: una ciudad de canales y puentes, con la casa del astillero
    arriba, los astilleros a levante, el taller de la familia en un patio del sur y el andén del tren
    entrando en el mar."""
    p = Plano(4, 3, fondo="~")

    def redonda(x0, z0, x1, z1, c, corte=3):
        p.caja(x0 + corte, z0, x1 - corte, z1, c)
        p.caja(x0, z0 + corte, x1, z1 - corte, c)
        p.caja(x0 + 1, z0 + 1, x1 - 1, z1 - 1, c)

    redonda(16, 12, 104, 90, "a", 5)
    redonda(19, 15, 101, 87, ".", 4)
    p.caja(24, 20, 96, 82, "#")
    p.caja(4, 52, 24, 55, "=")                                   # el muelle de poniente
    p.caja(96, 52, 126, 55, "=")                                 # el andén del tren, mar adentro

    # ---- los canales (por ellos no pasa el barco) y sus puentes
    p.caja(24, 40, 96, 42, "A")
    p.caja(24, 62, 96, 64, "A")
    p.caja(44, 20, 46, 82, "A")
    p.caja(74, 20, 76, 82, "A")
    for x in (33, 58, 84):
        p.caja(x, 40, x + 3, 42, "=")
        p.caja(x, 62, x + 3, 64, "=")
    for z in (29, 51, 72):
        p.caja(44, z, 46, z + 3, "=")
        p.caja(74, z, 76, z + 3, "=")

    # ---- barrio alto: casas, la casa del astillero y el faro
    p.casa(CASA_TEJA_ROJA, 29, 24, "casa1")
    p.casa(CASA_AZUL, 38, 24, "casa2")
    p.casa(CASA_BLANCA, 29, 33, "casa3")
    p.casa(CASA_GABLETE, 38, 33, "casa4")
    p.edificio(PALACIO, 59.5, 27.5, 54, 21, 66, 33)
    p.puertas["oficina"] = (59, 33)
    for x in (50, 69):
        p.objeto(FUENTE, x, 27, huella=tuple((dx, dz) for dx in range(-1, 2) for dz in range(-1, 2)))
    p.casa(CASA_AZUL, 81, 24, "casa5")
    p.casa(CASA_TEJA_ROJA, 81, 34, "casa6")
    p.edificio(TORRE, 91.5, 25.0, 90, 23, 93, 27)

    # ---- barrio del medio: mercado, plaza de la fuente y estación
    p.casa(CASA_GABLETE, 30, 46, "taberna")
    for x, z in ((27, 57), (32, 57), (37, 57)):
        p.objeto(PUESTO_FRUTA, x, z, huella=((-2, 0), (-1, 0), (0, 0), (1, 0)))
    p.objeto(FUENTE, 60, 52, huella=tuple((dx, dz) for dx in range(-1, 2) for dz in range(-1, 2)))
    for x, z in ((55, 49), (65, 49), (55, 56), (65, 56)):
        p.objeto(BANCO, x, z)
    p.casa(CASA_BLANCA, 51, 46, "casa7")
    p.casa(CASA_AZUL, 69, 46, "casa8")
    p.edificio(NAVE_AZUL, 86.0, 47.0, 81, 45, 92, 50)

    # ---- barrio del sur: el taller de la familia, casas y el astillero
    p.edificio(CARPA_MORADA, 32.0, 70.5, 30, 68, 35, 72)
    p.puertas["taller"] = (32, 72)
    p.casa(CASA_TEJA_ROJA, 52, 68, "casa9")
    p.casa(CASA_BLANCA, 66, 68, "casa10")
    p.casa(CASA_GABLETE, 59, 77, "casa11")
    p.edificio(NAVE_AZUL, 86.0, 68.0, 81, 66, 92, 71)
    p.caja(79, 76, 106, 82, "A")                                 # la dársena, abierta al mar por levante
    p.objeto(BARCA, 101, 80, huella=((-1, 0), (0, 0), (1, 0)))   # fuera de la vista de quien pasea

    # ---- faroles, árboles, flores y rocas
    for x, z in ((35, 38), (53, 38), (66, 38), (87, 38), (35, 60), (53, 60), (67, 60), (87, 60),
                 (35, 80), (53, 80), (67, 80), (99, 51), (112, 51), (124, 51)):
        p.objeto(FAROL, x, z)
    for x, z in ((24, 50), (60, 35)):
        p.objeto(CARTEL, x, z)
    for x0, z0, x1, z1 in ((20, 20, 24, 40), (96, 22, 100, 40), (20, 64, 24, 80), (96, 66, 100, 75),
                           (30, 16, 72, 20), (30, 82, 66, 86)):
        p.bosque(x0, z0, x1, z1)
    for x0, z0, x1, z1, d, semilla in ((19, 42, 24, 50, 0.2, 7), (19, 56, 24, 62, 0.2, 8),
                                       (72, 15, 96, 20, 0.15, 9)):
        p.flores(x0, z0, x1, z1, d, semilla)
    for x, z in ((10, 30), (8, 72), (12, 92), (40, 96 - 2), (112, 20), (118, 40), (110, 72), (122, 88),
                 (60, 6), (30, 6), (98, 8), (6, 8)):
        p.poner(x, z, "R")

    return dict(nombre="Puerto Azud", clave="azud", mapa=57, mapa_nombre="MAP_CINNABAR_ISLAND",
                matriz=None, ancho=4, alto=3, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=[])


def sentencia():
    """Cabo Sentencia, de diseño propio: un tribunal blanco al norte de un patio enorme rodeado de
    foso, el cuartel y la torre de vigía al sur, y un faro en un islote al final de la pasarela."""
    p = Plano(4, 3, fondo="~")

    def redonda(x0, z0, x1, z1, c, corte=3):
        p.caja(x0 + corte, z0, x1 - corte, z1, c)
        p.caja(x0, z0 + corte, x1, z1 - corte, c)
        p.caja(x0 + 1, z0 + 1, x1 - 1, z1 - 1, c)

    # el embarcadero de poniente
    redonda(14, 36, 40, 70, "a", 4)
    redonda(17, 39, 37, 67, ".", 3)
    p.caja(20, 46, 37, 60, "#")
    p.caja(2, 52, 17, 55, "=")
    # la pasarela al patio
    p.caja(37, 50, 52, 56, "=")
    # el gran patio y su foso
    redonda(48, 8, 102, 90, "a", 6)
    redonda(51, 11, 99, 87, "#", 5)
    p.caja(51, 36, 99, 39, "A")                                  # el foso, ante el tribunal
    p.caja(72, 36, 78, 39, "=")
    # la pasarela al faro y el islote
    p.caja(99, 50, 111, 56, "=")
    redonda(108, 36, 126, 68, "a", 4)
    redonda(111, 39, 123, 65, "#", 3)

    # ---- el tribunal, entre atalayas
    p.edificio(PALACIO, 75.5, 22.5, 70, 16, 82, 28)
    p.puertas["tribunal"] = (75, 28)
    for x in (59, 92):
        p.edificio(ATALAYA, x + 0.0, 21.0, x - 2, 19, x + 2, 23)
    for x in (68, 82):
        p.objeto(ESTATUA_BLANCA, x, 33, huella=((0, 0), (1, 0)))
    # ---- el patio: fuente, bancos y pilares
    p.objeto(FUENTE, 75, 52, huella=tuple((dx, dz) for dx in range(-1, 2) for dz in range(-1, 2)))
    for x, z in ((68, 47), (82, 47), (68, 57), (82, 57)):
        p.objeto(BANCO, x, z)
    p.objeto(ESTATUA, 53, 48)
    p.objeto(ESTATUA, 53, 58)
    # parterres: hierba y flores a los lados de la fuente y junto al tribunal
    for x0, z0, x1, z1, semilla in ((58, 42, 66, 50, 21), (86, 42, 94, 50, 22), (58, 57, 66, 64, 23),
                                    (86, 57, 94, 64, 24), (60, 28, 66, 34, 25), (85, 28, 91, 34, 26)):
        p.caja(x0, z0, x1, z1, ".")
        p.flores(x0, z0, x1, z1, 0.35, semilla)
    # ---- el cuartel y el archivo, al sur
    p.edificio(NAVE_AZUL, 62.0, 72.0, 57, 70, 68, 75)
    p.puertas["cuartel"] = (62, 75)
    p.edificio(TORRE, 88.5, 72.0, 87, 70, 90, 74)
    p.puertas["torre"] = (88, 74)
    # ---- el faro del islote
    p.edificio(TORRE, 117.5, 43.0, 116, 41, 119, 45)

    for x, z in ((22, 48), (22, 57), (34, 48), (34, 57), (56, 45), (56, 61), (94, 45), (94, 61),
                 (70, 66), (80, 66), (70, 80), (80, 80), (113, 48), (113, 58)):
        p.objeto(FAROL, x, z)
    for x, z in ((21, 50), (71, 30), (96, 53)):
        p.objeto(CARTEL, x, z)
    for x0, z0, x1, z1 in ((18, 40, 34, 45), (18, 61, 34, 66), (52, 13, 56, 34), (94, 13, 98, 34),
                           (52, 62, 56, 82), (94, 62, 98, 82)):
        p.bosque(x0, z0, x1, z1)
    for x, z in ((8, 30), (10, 74), (44, 20), (42, 80), (106, 18), (112, 82), (122, 26), (64, 3), (90, 93)):
        p.poner(x, z, "R")

    return dict(nombre="Cabo Sentencia", clave="sentencia", mapa=13, mapa_nombre="MAP_ROUTE_5",
                matriz=None, ancho=4, alto=3, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=[])


def carambano():
    """Isla Carámbano, de diseño propio: un embarcadero nevado, un laberinto de canales helados y,
    al fondo, el palacio de los cazadores sobre su meseta. Al sur, el barco del capitán del Fénix."""
    p = Plano(4, 3, fondo="~")

    def redonda(x0, z0, x1, z1, c, corte=3):
        p.caja(x0 + corte, z0, x1 - corte, z1, c)
        p.caja(x0, z0 + corte, x1, z1 - corte, c)
        p.caja(x0 + 1, z0 + 1, x1 - 1, z1 - 1, c)

    # el embarcadero de poniente
    redonda(14, 40, 42, 72, "n", 6)
    p.caja(2, 52, 17, 55, "=")
    # el barco del Fénix y la lengua de hielo que lleva hasta su pasarela
    p.caja(17, 70, 21, 92, "n")
    p.caja(17, 88, 36, 92, "n")
    p.caja(29, 83, 31, 89, "=")
    p.edificios.append((BARCO_DEL_JUEGO, 30.0, 80.2, MAR_DEL_MUNDO))
    p.bloqueos.update((x, z) for x in range(23, 38) for z in range(75, 83))
    p.puertas["cabina"] = (29, 83)
    p.edificios.append((PUERTA, 30.126, 83.364))
    # el laberinto de canales
    p.caja(41, 55, 48, 58, "i")
    redonda(46, 18, 82, 74, "n", 4)
    for x0, z0, x1, z1 in ((53, 18, 56, 63), (63, 29, 66, 74), (73, 18, 76, 63),
                           (46, 34, 49, 37), (56, 46, 60, 49), (59, 29, 63, 32), (66, 52, 70, 55),
                           (69, 37, 73, 40), (76, 44, 79, 47)):
        p.caja(x0, z0, x1, z1, "~")
    for x0, z0, x1, z1 in ((48, 64, 58, 70), (56, 20, 64, 27), (66, 64, 74, 70), (76, 20, 80, 30)):
        p.caja(x0, z0, x1, z1, "i", solo="n")
    for x0, z0, x1, z1 in ((49, 40, 50, 41), (58, 38, 59, 39), (71, 47, 72, 48), (60, 60, 61, 61),
                           (68, 24, 69, 25), (78, 56, 79, 57)):
        p.caja(x0, z0, x1, z1, "i", solo="n")
    # la meseta del palacio
    p.caja(78, 22, 86, 28, "n")
    redonda(84, 10, 122, 48, "n", 6)
    p.caja(92, 5, 112, 10, "W")
    p.caja(96, 3, 108, 6, "w")
    p.caja(99, 28, 104, 46, "p", solo="n")
    p.caja(80, 24, 100, 26, "p", solo="n")
    p.caja(96, 44, 108, 46, "p", solo="n")
    p.edificio(PALACIO, 101.5, 22.5, 96, 16, 108, 28)
    p.puertas["mansion"] = (101, 28)
    for x in (90, 114):
        p.edificio(ATALAYA, x + 0.0, 21.0, x - 2, 19, x + 2, 23)
    for x, z in ((96, 32), (108, 32), (96, 40), (108, 40), (20, 46), (36, 46), (20, 66), (36, 66)):
        p.objeto(FAROL, x, z)
    p.objeto(CARTEL, 22, 50)
    p.objeto(CARTEL, 96, 46)
    # témpanos sueltos en el mar
    for x, z in ((8, 30), (10, 74), (34, 30), (42, 82), (58, 8), (86, 60), (96, 66), (118, 56), (126, 24),
                 (124, 72), (6, 10), (26, 14), (110, 84), (74, 86)):
        p.poner(x, z, "R")
    for x0, z0, x1, z1 in ((30, 34, 33, 36), (88, 52, 91, 54), (44, 10, 47, 12), (116, 62, 119, 64)):
        p.caja(x0, z0, x1, z1, "i", solo="~")

    a = []

    def mata(tex, x, z, ancho, alto, caida=8, base=16.0, uv=None):
        a.append(("mata", tex, x, z, ancho, alto, caida, base, uv or (0, 0, ancho, alto)))

    for x, z in ((18, 42), (38, 42), (16, 62), (38, 68), (48, 20), (58, 70), (68, 20), (78, 66), (86, 12),
                 (118, 14), (86, 38), (118, 38), (116, 44), (88, 44), (34, 60), (50, 50), (58, 56), (68, 44),
                 (78, 36), (112, 12)):
        if p.g[z][x] == "n" and p.g[z][x + 1] == "n" and (x, z) not in p.bloqueos:
            mata("op_pino", x + 1.0, z + 0.9, 48, 48, 16, 16.0, (8, 16, 56, 64))
            p.bloqueos.update(((x, z), (x + 1, z)))
    for x, z in ((24, 42), (32, 68), (52, 72), (70, 58), (110, 46), (92, 34)):
        if p.g[z][x] == "n" and (x, z) not in p.bloqueos:
            mata("op_rnieve", x + 0.5, z + 0.9, 32, 32, 10, 16.0, (0, 0, 32, 32))
            p.bloqueos.add((x, z))

    return dict(nombre="Isla Carámbano", clave="carambano", mapa=9, mapa_nombre="MAP_ROUTE_1",
                matriz=None, ancho=4, alto=3, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=a)


def penumbra():
    """Isla Penumbra, de diseño propio: un barco tan grande que lleva encima su bosque, su cementerio,
    su jardín y, a proa, la mansión. Se atraca por la popa."""
    p = Plano(4, 3, fondo="~")

    def borde(z):
        """Columnas [x0, x1) de la cubierta en la fila z: popa redonda a poniente y proa en punta."""
        d = abs(z - 48)
        return 16 + max(0, d - 24) * 2, int(122 - max(0, d - 8) * 1.3)

    for z in range(14, 83):
        x0, x1 = borde(z)
        p.caja(x0, z, x1, z + 1, "Y")
        if 16 <= z < 81:
            a0, a1 = max(borde(z - 2)[0], borde(z + 2)[0], x0) + 1, min(borde(z - 2)[1], borde(z + 2)[1], x1) - 1
            p.caja(a0, z, a1, z + 1, "d")
            if 18 <= z < 79 and a1 - a0 > 8:
                p.caja(a0 + 3, z, a1 - 3, z + 1, ".")
    # el muelle de popa y la abertura en la borda
    p.caja(2, 52, 21, 55, "=")
    p.caja(16, 52, 21, 55, "d")
    # los caminos: del muelle a la mansión, al cementerio y al jardín
    p.caja(19, 52, 100, 55, ":")
    p.caja(58, 30, 61, 52, ":")
    p.caja(44, 30, 74, 32, ":")
    p.caja(58, 55, 61, 68, ":")
    p.caja(34, 36, 37, 52, ":")
    p.caja(34, 55, 37, 68, ":")
    # los claros: la playa del muelle, el del norte del bosque y el del sur
    p.caja(20, 46, 32, 52, ":")
    p.caja(20, 55, 32, 61, ":")
    p.caja(29, 30, 43, 37, ":")
    p.caja(29, 66, 43, 73, ":")
    # el cementerio: calles de lápidas
    p.caja(46, 22, 74, 48, ",", solo=".")
    for z in (24, 28, 36, 40, 44):
        for x in (48, 52, 56, 64, 68, 72):
            if p.g[z][x] == ",":
                p.objeto(ROCA_GRIS, x, z, huella=((-1, 0), (0, 0)))
    for x in (45, 75):
        for z in (24, 34, 44):
            p.objeto(ESTATUA_BLANCA, x, z)
    # el jardín de la señora: setos, flores y una fuente seca
    p.valla(47, 60, 73, 74, puerta=(58, 60))
    p.poner(59, 60, ":"), p.poner(60, 60, ":")
    p.flores(49, 62, 71, 72, 0.45, 11)
    p.caja(58, 60, 61, 68, ":")
    p.caja(56, 66, 64, 70, "#")
    p.objeto(PEDESTAL, 59, 72)
    p.casa(CASA_TEJA_ROSA, 67, 68, "dama")
    # la mansión, a proa, con su plaza
    p.caja(86, 48, 108, 62, "#")
    p.edificios.append((CASTILLO, 98.0, 44.0))
    p.bloqueos.update((x, z) for x in range(91, 106) for z in range(36, 48))
    p.puertas["mansion"] = (97, 48)
    p.edificios.append((PUERTA, 98.126, 48.364))
    p.bloqueos.update((x, 47) for x in (96, 97, 98, 99))
    # la torre de la azotea y la enfermería del doctor
    p.edificio(TORRE, 109.5, 40.0, 108, 38, 112, 43)
    p.caja(106, 43, 114, 48, "#")
    p.puertas["torre"] = (109, 43)
    p.caja(76, 60, 86, 68, "#")
    p.casa(CASA_PIZARRA, 80, 62, "clinica")
    for x, z in ((88, 50), (105, 50), (88, 60), (105, 60), (24, 50), (24, 57), (44, 50), (44, 57), (76, 50),
                 (76, 57)):
        p.objeto(FAROL, x, z)
    p.objeto(CARTEL, 27, 50)
    p.objeto(CARTEL, 63, 33)
    p.objeto(CARTEL, 92, 56)
    # el bosque seco: árboles donde quede hierba
    p.bosque(22, 18, 46, 80)
    p.bosque(46, 16, 76, 22)
    p.bosque(46, 76, 76, 80)
    p.bosque(76, 18, 88, 46)
    p.bosque(76, 70, 108, 80)
    p.bosque(110, 44, 120, 66)
    p.bosque(62, 56, 74, 58)
    for x, z in ((27, 44), (39, 60), (33, 24), (41, 76), (78, 40), (82, 74), (90, 66), (104, 68)):
        if p.g[z][x] == "." and (x, z) not in p.bloqueos:
            p.objeto(TOCON, x, z)

    return dict(nombre="Isla Penumbra", clave="penumbra", mapa=10, mapa_nombre="MAP_ROUTE_2",
                matriz=None, ancho=4, alto=3, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos)


def coral():
    """Balneario Coral, de diseño propio: un recinto flotante de piedra blanca con sus piscinas, sus
    jardines, los edificios del balneario y, a levante, la plataforma de actos."""
    p = Plano(3, 3, fondo="~")
    a = []

    def mata(tex, x, z, ancho, alto, caida=8, base=16.0, uv=None):
        a.append(("mata", tex, x, z, ancho, alto, caida, base, uv or (0, 0, ancho, alto)))

    def palma(x, z):
        mata("op_palmera", x + 0.5, z + 0.9, 52, 60, 14, 16.0, (4, 0, 60, 64))
        p.bloqueos.add((x, z))

    def puerta(nombre, x, z):
        """La puerta del juego al pie de la fachada; la casilla (x, z) es la entrada."""
        p.puertas[nombre] = (x, z)
        p.edificios.append((PUERTA, x + 1.126, z + 0.364))
        p.bloqueos.update((i, z - 1) for i in range(x - 1, x + 3))

    # ---- la plataforma, con las esquinas redondeadas: valla, paseo de tablas y piedra blanca
    for x0, z0, x1, z1 in ((24, 14, 76, 18), (18, 18, 82, 26), (16, 26, 86, 70), (18, 70, 82, 78),
                           (24, 78, 76, 82)):
        p.caja(x0, z0, x1, z1, "=")
    for z in range(14, 82):
        for x in range(14, 88):
            if p.g[z][x] == "=" and any(p.g[z + j][x + i] == "~" for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                p.poner(x, z, "v")
    for x0, z0, x1, z1 in ((27, 18, 73, 22), (21, 22, 79, 28), (20, 28, 82, 68), (21, 68, 79, 74),
                           (27, 74, 73, 78)):
        p.caja(x0, z0, x1, z1, "#")
    # el muelle de poniente y su abertura en la valla
    p.caja(2, 46, 21, 49, "=")
    # ---- los jardines de las esquinas
    for x0, z0, x1, z1 in ((21, 29, 30, 40), (21, 54, 30, 66), (68, 62, 79, 72), (68, 22, 79, 30)):
        p.caja(x0, z0, x1, z1, ".")
        p.flores(x0 + 1, z0 + 1, x1 - 1, z1 - 1, 0.35, x0 + z0)
    # ---- las piscinas, con su valla alrededor
    for x0, z0, x1, z1 in ((32, 56, 46, 68), (50, 62, 64, 72)):
        p.caja(x0, z0, x1, z1, "v")
        p.caja(x0 + 1, z0 + 1, x1 - 1, z1 - 1, "~")
    # ---- la fuente de la plaza
    p.objeto(FUENTE, 45, 46, huella=tuple((dx, dz) for dx in range(-1, 2) for dz in range(-1, 2)))
    # ---- la recepción, al norte
    p.casa(CASA_BLANCA, 36, 30, "recepcion")
    # el taller de la cúpula
    p.edificio(CASA_CUPULA, 56.0, 29.0, 53, 26, 59, 32)
    puerta("taller", 55, 32)
    # la carpa de los espejos, al sur
    p.edificio(CARPA_MORADA, 71.0, 52.5, 69, 50, 74, 54)
    puerta("espejos", 70, 54)
    # ---- la plataforma de actos, a levante
    p.edificio(TORRE, 76.5, 35.0, 75, 33, 79, 38)
    puerta("actos", 76, 38)
    for x, z in ((72, 41), (80, 41), (72, 46), (80, 46)):
        p.objeto(ESTATUA_BLANCA, x, z)
    # puestos, bancos, faroles, carteles y palmeras
    p.objeto(PUESTO_FRUTA, 34, 50, huella=((-1, 0), (0, 0), (1, 0)))
    p.objeto(PUESTO_FLORES, 62, 50, huella=((-1, 0), (0, 0), (1, 0)))
    for x, z in ((40, 52), (52, 52), (40, 40), (52, 40), (30, 60), (48, 58), (58, 58), (33, 73)):
        p.objeto(BANCO, x, z, huella=((-1, 0), (0, 0)))
    for x, z in ((23, 44), (23, 51), (44, 36), (64, 44), (64, 58), (30, 72), (66, 36)):
        p.objeto(FAROL, x, z)
    p.flores(22, 30, 29, 39, 0.2, 7), p.flores(69, 63, 78, 71, 0.2, 9)
    p.objeto(CARTEL, 26, 45)
    p.objeto(CARTEL, 66, 51)
    p.objeto(CARTEL, 33, 54)
    for x, z in ((22, 30), (28, 38), (22, 56), (28, 64), (70, 70), (77, 64), (70, 23), (78, 28),
                 (44, 20), (62, 20), (40, 75), (62, 75), (30, 22), (20, 68)):
        palma(x, z)

    return dict(nombre="Balneario Coral", clave="coral", mapa=11, mapa_nombre="MAP_ROUTE_3",
                matriz=None, ancho=3, alto=3, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=a)


def manglares():
    """Manglares Pompa, de diseño propio: islotes redondos con arboleda unidos por pasarelas, con la
    cantina en el del centro, la casa de pujas, el puesto de la Marina, el taller del muelle y la
    plaza de levante."""
    p = Plano(4, 3, fondo="~")
    a = []

    def mata(tex, x, z, ancho, alto, caida=8, base=16.0, uv=None):
        a.append(("mata", tex, x, z, ancho, alto, caida, base, uv or (0, 0, ancho, alto)))

    def redonda(x0, z0, x1, z1, c, corte=3):
        p.caja(x0 + corte, z0, x1 - corte, z1, c)
        p.caja(x0, z0 + corte, x1, z1 - corte, c)
        p.caja(x0 + 1, z0 + 1, x1 - 1, z1 - 1, c)

    # ---- los islotes, cada uno con su paseo de tablas alrededor
    for x0, z0, x1, z1 in ((18, 42, 40, 68), (50, 34, 80, 66), (30, 6, 58, 30), (84, 6, 112, 30),
                           (30, 72, 58, 92), (80, 68, 110, 90), (94, 36, 120, 62)):
        redonda(x0 - 2, z0 - 2, x1 + 2, z1 + 2, "=", 7)
        redonda(x0, z0, x1, z1, ".", 6)
    # ---- las pasarelas
    for x0, z0, x1, z1 in ((2, 52, 18, 55), (40, 50, 50, 55), (50, 30, 55, 35), (73, 20, 78, 35),
                           (73, 20, 85, 24), (50, 66, 55, 74), (74, 66, 79, 80), (74, 76, 81, 80),
                           (79, 48, 95, 53)):
        p.caja(x0, z0, x1, z1, "=", solo="~")
    # ---- la entrada: un par de puestos y el camino de poniente
    p.caja(18, 52, 40, 55, ":", solo=".=")
    p.objeto(PUESTO_FLORES, 28, 47, huella=((-1, 0), (0, 0), (1, 0)))
    p.objeto(PUESTO_FRUTA, 28, 60, huella=((-1, 0), (0, 0), (1, 0)))
    # ---- el islote del centro: la plaza, la fuente, la cantina y la carpa
    p.caja(40, 50, 58, 55, ":", solo=".=")
    p.caja(58, 44, 74, 58, "#")
    p.objeto(FUENTE, 65, 50, huella=tuple((dx, dz) for dx in range(-1, 2) for dz in range(-1, 2)))
    p.casa(CASA_VERDE, 60, 40, "cantina")
    p.edificio(CARPA_MORADA, 73.0, 40.5, 71, 38, 76, 42)
    for x, z in ((60, 56), (70, 56)):
        p.objeto(BANCO, x, z, huella=((-1, 0), (0, 0)))
    # ---- la casa de pujas
    p.caja(36, 22, 52, 28, "#")
    p.edificio(PALACIO, 43.5, 16.5, 38, 10, 50, 22)
    p.puertas["pujas"] = (43, 22)
    p.caja(50, 26, 55, 30, ":", solo=".")
    # ---- el puesto de la Marina, entre atalayas
    p.caja(89, 19, 107, 27, "#")
    p.edificio(NAVE_AZUL, 95.0, 16.0, 90, 14, 101, 19)
    p.puertas["puesto"] = (95, 19)
    p.edificio(ATALAYA, 106.0, 17.0, 104, 15, 108, 19)
    # ---- el refugio: la casa donde se descansa
    p.casa(CASA_AZUL, 42, 80, "refugio")
    p.caja(40, 83, 54, 85, ":", solo=".")
    p.caja(51, 72, 54, 85, ":", solo=".=")
    # ---- el taller del muelle, con sus barcas y sus maderos
    p.caja(86, 74, 102, 86, "#")
    p.casa(CASA_PIZARRA, 96, 76, None)
    for x, z in ((88, 76), (88, 82), (100, 82)):
        p.objeto(TRONCOS, x, z, huella=((0, 0), (1, 0)))
    p.objeto(BARCA, 92, 83, huella=((-1, 0), (0, 0), (1, 0)))
    # ---- la plaza de levante
    p.caja(96, 42, 114, 57, "#")
    p.caja(95, 48, 97, 53, "#")
    for x, z in ((99, 43), (111, 43), (99, 55), (111, 55)):
        p.objeto(FAROL, x, z)
    # ---- faroles y carteles
    for x, z in ((20, 50), (20, 57), (52, 47), (56, 57), (76, 57), (76, 46), (40, 26), (88, 26), (50, 78)):
        p.objeto(FAROL, x, z)
    for x, z in ((24, 49), (57, 45), (48, 24), (91, 26), (101, 50)):
        p.objeto(CARTEL, x, z)
    # ---- la arboleda del manglar, donde quede hierba
    for x0, z0, x1, z1 in ((20, 42, 40, 46), (20, 64, 40, 68), (50, 34, 56, 46), (64, 34, 70, 40),
                           (50, 58, 58, 66), (62, 60, 78, 66), (30, 6, 36, 28), (52, 8, 58, 24),
                           (36, 6, 52, 10), (84, 8, 89, 28), (108, 20, 112, 28), (90, 6, 104, 12),
                           (30, 74, 36, 90), (36, 86, 56, 92), (48, 74, 50, 78), (80, 70, 86, 90),
                           (104, 72, 110, 88), (96, 36, 118, 40), (116, 42, 120, 60), (96, 58, 118, 62)):
        p.bosque(x0, z0, x1, z1)
    for semilla, (x0, z0, x1, z1) in enumerate(((20, 46, 40, 51), (20, 56, 40, 62), (50, 58, 78, 64),
                                                (32, 76, 40, 86), (86, 68, 106, 74), (58, 28, 60, 30))):
        p.flores(x0, z0, x1, z1, 0.3, 40 + semilla)

    return dict(nombre="Manglares Pompa", clave="manglares", mapa=12, mapa_nombre="MAP_ROUTE_4",
                matriz=None, ancho=4, alto=3, rejilla=p.rejilla(), edificios=p.edificios, puertas=p.puertas,
                bloqueos=p.bloqueos, adornos=a)


COSTA = 8          # casillas de bosque alrededor de cada isla antes de que empiece el mar


def _molinos(isla):
    """El molino del juego sin sus aspas era un palo pelado: en su sitio va el de la lámina de
    Villa Foosha (a_molino)."""
    viejos = [e for e in isla["edificios"] if e[0] == MOLINO]
    if not viejos:
        return
    isla["edificios"] = [e for e in isla["edificios"] if e[0] != MOLINO]
    adornos = list(isla.get("adornos") or ())
    for _, x, z in viejos:
        adornos.append(("mata", "a_molino", x, z + 0.3, 64, 128, 50, 16.0, (0, 0, 64, 128)))
        isla["bloqueos"] = isla["bloqueos"] | {(int(x) + i, int(z) - j) for i in (-1, 0, 1) for j in (0, 1)}
    isla["adornos"] = adornos


def enmarcar(isla):
    """Rodea el mapa con un trozo más por cada lado (bosque en tierra, mar en el agua) para que
    la cámara nunca enseñe el vacío. Todo lo que hay en el mapa se desplaza 32 casillas."""
    norte = isla.pop("norte", None)          # otra hilera de trozos por encima, con sus coordenadas
    _molinos(isla)
    if norte:
        n = norte.h
        isla["rejilla"] = norte.rejilla() + isla["rejilla"]
        isla["alto"] += norte.h // 32
        isla["edificios"] = norte.edificios + [(m, x, z + n, *y) for m, x, z, *y in isla["edificios"]]
        isla["puertas"] = dict(norte.puertas, **{k: (x, z + n) for k, (x, z) in isla["puertas"].items()})
        isla["bloqueos"] = norte.bloqueos | {(x, z + n) for x, z in isla["bloqueos"]}
        isla["adornos"] = [a for a in isla.get("adornos", ()) if a[1] == "a_molino"]
        for i, a in enumerate(isla["adornos"]):
            isla["adornos"][i] = a[:3] + (a[3] + n,) + a[4:]
    else:
        n = 0
    w, h, r, d = 32 * isla["ancho"], 32 * isla["alto"], isla["rejilla"], 32
    agua = "~R=dD"

    roca = any("Q" in f for f in r)

    def fuera(x, z):
        ax, az = x - x % 2, z - z % 2            # los árboles van en bloques de 2x2
        junto = r[min(max(z, 0), h - 1)][min(max(x, 0), w - 1)]
        if roca:                                 # los acantilados y el mar siguen hasta el borde
            return junto if junto in "Qq" else "~"
        if r[min(max(az, 0), h - 1)][min(max(ax, 0), w - 1)] in agua:
            return "~"
        if max(-ax, ax + 1 - (w - 1), -az, az + 1 - (h - 1)) > COSTA:
            return "~"                           # más allá de la costa, el mar abierto
        return "T" if (x, z) == (ax, az) else "t"

    isla["rejilla"] = ["".join(r[z][x] if 0 <= x < w and 0 <= z < h else fuera(x, z)
                               for x in range(-d, w + d)) for z in range(-d, h + d)]
    isla["ancho"], isla["alto"] = isla["ancho"] + 2, isla["alto"] + 2
    isla["edificios"] = [(m, x + d, z + d, *y) for m, x, z, *y in isla["edificios"]]
    isla["puertas"] = {n: (x + d, z + d) for n, (x, z) in isla["puertas"].items()}
    isla["bloqueos"] = {(x + d, z + d) for x, z in isla["bloqueos"]}
    adornos = []
    for a in isla.get("adornos", ()):
        a = list(a)
        a[2] += d
        if a[0] in ("pared", "muro", "falda"):
            a[3] += d
            a[6] += d
        elif a[0] == "techo":
            a[3] += d
            a[6] += d
            a[7] += d
        elif a[0] == "lado":
            a[3] += d
            a[4] += d
        else:
            a[3] += d
        adornos.append(tuple(a))
    isla["adornos"] = adornos
    isla["desfase"], isla["desfase_z"] = d, d + n
    barcos.amarrar(isla)
    return isla


EAST_BLUE = [enmarcar(i) for i in (villa_foosha(), barco_alvida(), shells_town(), orange_town(), villa_syrup(),
                                   cucharon_dorado(), isla_conomi(), isla_loguetown(), reverse_mountain(),
                                   cabos_gemelos())]
# la Grand Line: cada isla es un mundo aparte (su mar, sus texturas y sus edificios propios) y se
# pasa de una a otra navegando hasta el borde. (matriz que ocupa, juego de área del exterior, isla)
# El juego de área 3 usa los edificios 2 y las texturas 3; el 4, los 3 y 4; el 5, los 4 y 5; el 8, los 7 y 8
GRAND_LINE = [("map_matrix_0047_D27R0101", 3, enmarcar(whiskey_peak())),
              ("map_matrix_0002_D01R0101", 4, enmarcar(little_garden())),
              ("map_matrix_0003_D02R0101", 5, enmarcar(isla_drum())),
              ("map_matrix_0006_D05R0101", 8, enmarcar(alabasta())),
              ("map_matrix_0008_D10R0101", 6, enmarcar(jaya())),
              ("map_matrix_0005_D02R0103", 9, enmarcar(skypiea())),
              ("map_matrix_0009", 7, enmarcar(cormoran())),
              ("map_matrix_0012_D15R0101", 10, enmarcar(anillo())),
              ("map_matrix_0013_D15R0102", 11, enmarcar(duermevela())),
              ("map_matrix_0014_D15R0103", 12, enmarcar(temporal())),
              ("map_matrix_0015_D17R0101", 13, enmarcar(azud())),
              ("map_matrix_0016_D17R0102", 14, enmarcar(sentencia())),
              ("map_matrix_0017_D17R0103", 15, enmarcar(carambano())),
              ("map_matrix_0018_D17R0104", 16, enmarcar(penumbra())),
              ("map_matrix_0019_D17R0105", 17, enmarcar(coral())),
              ("map_matrix_0020_D17R0106", 18, enmarcar(manglares()))]
EDIFICIOS_DE_AREA = {2: 0, 3: 2, 4: 3, 5: 4, 8: 7, 6: 5, 9: 8, 7: 6,
                     10: 9, 11: 10, 12: 11, 13: 12, 14: 13, 15: 14, 16: 15, 17: 16, 18: 17}
TEXTURAS_DE_AREA = {2: 2, 3: 3, 4: 4, 5: 5, 8: 8, 6: 6, 9: 9, 7: 7,
                    10: 10, 11: 11, 12: 12, 13: 13, 14: 14, 15: 15, 16: 16, 17: 17, 18: 18}
# por dónde se cruza de un mundo al siguiente, en casillas del plano de cada isla (todo agua):
# "llegada", donde aparece el barco que viene de la isla anterior (por el oeste);
# "salida", donde aparece el que vuelve desde la isla siguiente (por el este)
EAST_BLUE[-1]["salida"] = (90, 44)          # Cabos Gemelos
GRAND_LINE[0][2]["llegada"] = (-6, 56)      # Whiskey Peak
GRAND_LINE[0][2]["salida"] = (101, 56)
GRAND_LINE[1][2]["llegada"] = (52, 92)      # Little Garden: en la cala
GRAND_LINE[1][2]["salida"] = (60, 92)
GRAND_LINE[2][2]["llegada"] = (53, 92)      # Isla de Drum: junto al muelle
GRAND_LINE[2][2]["salida"] = (41, 92)
GRAND_LINE[3][2]["llegada"] = (58, 94)      # Alabasta: al pie del muelle de Nanohana
GRAND_LINE[3][2]["salida"] = (66, 94)
GRAND_LINE[4][2]["llegada"] = (-6, 58)      # Jaya: frente a los muelles de Mock Town
GRAND_LINE[4][2]["salida"] = (133, 58)      # mar adentro, al este de la casa de Cricket
GRAND_LINE[5][2]["llegada"] = (-6, 82)      # Skypiea: ante la Puerta del Cielo
GRAND_LINE[5][2]["salida"] = (133, 82)
GRAND_LINE[6][2]["llegada"] = (-6, 50)      # Bastión Cormorán: ante la bocana
GRAND_LINE[6][2]["salida"] = (133, 50)
GRAND_LINE[7][2]["llegada"] = (-6, 50)      # Praderas del Anillo: ante el muelle de poniente
GRAND_LINE[7][2]["salida"] = (133, 50)
GRAND_LINE[8][2]["llegada"] = (-6, 80)      # Isla Duermevela: al sur, camino del muelle
GRAND_LINE[8][2]["salida"] = (133, 80)
GRAND_LINE[9][2]["llegada"] = (-6, 54)      # Cala del Temporal: ante el muelle de poniente
GRAND_LINE[9][2]["salida"] = (133, 54)
GRAND_LINE[10][2]["llegada"] = (-6, 54)     # Puerto Azud: ante el muelle de poniente
GRAND_LINE[10][2]["salida"] = (133, 30)
GRAND_LINE[11][2]["llegada"] = (-6, 54)     # Cabo Sentencia: ante el embarcadero de poniente
GRAND_LINE[11][2]["salida"] = (133, 54)
GRAND_LINE[12][2]["llegada"] = (-6, 54)     # Isla Carámbano: ante el muelle de poniente
GRAND_LINE[12][2]["salida"] = (133, 54)
GRAND_LINE[13][2]["llegada"] = (-6, 54)     # Isla Penumbra: por la popa, ante el muelle
GRAND_LINE[13][2]["salida"] = (133, 54)
GRAND_LINE[14][2]["llegada"] = (-6, 47)     # Balneario Coral: ante el muelle de poniente
GRAND_LINE[14][2]["salida"] = (101, 47)
GRAND_LINE[15][2]["llegada"] = (-6, 53)     # Manglares Pompa: ante la pasarela de poniente
GRAND_LINE[15][2]["salida"] = (133, 53)


def _mundo(islas):
    """Las islas de un mundo comparten un mar: una al lado de otra, en el orden de la historia, con
    un trozo de mar abierto alrededor. "desfase" pasa a dar coordenadas de ese mundo."""
    alto = max(i["alto"] for i in islas)
    cx = 1
    for i in islas:
        i["cx"], i["cz"] = cx, 1 + alto - i["alto"]        # alineadas por el sur
        i["desfase"] += 32 * i["cx"]
        i["desfase_z"] += 32 * i["cz"]
        cx += i["ancho"]
    return cx + 1, alto + 2


def _mundos():
    mundos = [dict(matriz="map_matrix_0010", area=2, islas=EAST_BLUE)]
    mundos += [dict(matriz=m, area=a, islas=[isla]) for m, a, isla in GRAND_LINE]
    for k, m in enumerate(mundos):
        m["ancho"], m["alto"] = _mundo(m["islas"])
        for i in m["islas"]:
            i["mundo"] = k
    return mundos


MUNDOS = _mundos()
ISLAS = [i for m in MUNDOS for i in m["islas"]]             # en el orden de la historia
