"""Arco 32: Muelles Pompa, de diseño propio. Un archipiélago de manglares unido por pasarelas: la plaza de
las cúpulas, el recinto de las carpas donde se reclutan piratas, el taller y el gran muelle del sur."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "pompas", "Muelles Pompa", (52, 38)
MUSICA, FONDO = "SEQ_GS_C_KOGANE", "FOREST"
JEFES = "caribou | Caribou | Caribou"
BARCOS = [("pesquero", 30, 88, ["Una barca cargada de resina.", "Todo lo que toca se pega."]),
          ("marina", 108, 88, ["Un buque de la Marina.", "Buscan a alguien con sombrero."])]
ISLETAS = ((26, 22, 17, 11), (64, 26, 19, 14), (102, 22, 17, 11), (24, 52, 15, 11), (64, 58, 18, 10), (104, 52, 16, 11),
           (64, 82, 24, 7))


def plano(I):
    o = Obra(I)
    p = o.p
    for k, (x, z, rx, rz) in enumerate(ISLETAS):
        o.isla(x, z, rx, rz, semilla=320 + k, playa=1, onda=0.05)
    # ---- pasarelas de piedra entre isletas
    for r in ((40, 21, 90, 24), (34, 51, 92, 54), (25, 30, 28, 44), (102, 30, 105, 44), (63, 36, 66, 78)):
        o.caja(*r, "=", solo="~aA")
        o.caja(*r, "#", solo=".")
    # ---- plaza central: cúpulas alrededor de la fuente
    o.mancha(64, 27, 15, 10, "#", 3, 0.02)
    o.fuente(64, 30)
    o.grande(I.CASA_CUPULA, 64, 20, (61, 17, 67, 23))
    o.grande(I.CASA_CUPULA, 54, 24, (51, 21, 57, 27), "bar", (53, 27))
    o.grande(I.CASA_CUPULA, 75, 24, (72, 21, 78, 27))
    o.pon(I.ESTATUA_BLANCA, (59, 30), (69, 30))
    # ---- barrio norte y barrio de levante
    for x, z, nombre, modelo in ((18, 20, None, I.CASA_TEJA_ROSA), (26, 18, "posada", I.CASA_TEJA_ROSA),
                                 (34, 20, None, I.CASA_BLANCA), (94, 20, None, I.CASA_BLANCA),
                                 (102, 18, "botica", I.CASA_TEJA_ROSA), (110, 20, None, I.CASA_TEJA_ROSA)):
        p.casa(modelo, x, z, nombre)
        o.senda([(x - 1, z + 2), (x - 1, 24), (64, 24)], ":", 2)
    # ---- las carpas del reclutamiento
    o.mancha(24, 53, 12, 7, ":", 4, 0.03)
    o.grande(I.CARPA_MORADA, 24, 50.5, (22, 48, 27, 52), "carpa", (23, 52))
    o.puestos(I.PUESTO_FRUTA, (16, 52))
    o.puestos(I.PUESTO_FLORES, (31, 52))
    o.pon(I.ANTORCHA, (19, 50), (29, 50))
    # ---- el parque de la resina
    o.mancha(64, 57, 12, 6, ":", 5, 0.03)
    o.pon(I.TRONCOS, (55, 54), (72, 60), huella=((0, 0), (1, 0)))
    o.pon(I.TOCON, (58, 61), (70, 55), (74, 57))
    # ---- el taller, a levante
    o.mancha(104, 53, 12, 7, "#", 6, 0.02)
    p.casa(I.CASA_PIZARRA, 104, 49, "taller")
    o.pon(I.TRONCOS, (96, 53), (110, 54), (98, 57), huella=((0, 0), (1, 0)))
    o.pon(I.ROCA_GRIS, (112, 51))
    # ---- el gran muelle del sur
    o.caja(44, 79, 84, 84, "#", solo=".:a")
    o.muelle(62, 84, 67, 95)
    o.muelle(40, 82, 46, 92)
    o.muelle(82, 82, 88, 92)
    p.casa(I.CASA_AZUL, 54, 78, "almacen")
    o.pon(I.BARCA, (36, 84), huella=((-1, 0), (0, 0), (1, 0)))
    o.faroles((61, 79), (67, 79), (45, 79), (83, 79), (62, 38), (67, 38), (42, 20), (88, 20), (44, 50), (88, 50))
    o.bancos((56, 32), (72, 32), (98, 27), (28, 27))
    o.carteles((60, 80), (61, 38), (30, 56), (98, 50), (58, 30))
    # ---- manglares: bosque en cada orilla, e islotes sueltos
    o.bosques(*((x - rx, z - rz, x + rx, z - rz + 6) for x, z, rx, rz in ISLETAS[:6]))
    o.bosques((8, 44, 15, 64), (112, 56, 120, 64), (46, 62, 62, 68), (68, 62, 82, 68), (10, 26, 24, 33), (104, 26, 118, 33))
    for k, (x, z) in enumerate(((44, 38), (84, 38), (10, 74), (118, 74), (44, 66), (86, 66), (46, 10), (84, 10))):
        o.isla(x, z, 4, 3, semilla=340 + k, playa=0, onda=0.1)
        o.bosques((x - 4, z - 3, x + 5, z + 4))
    o.hierba((34, 54, 40, 60), (88, 56, 94, 62), (76, 54, 82, 62))
    o.prado((8, 10, 120, 90), dens=.14)
    return o.fin()


CARTELES = (
    (60, 80, "Muelles Pompa. Bienvenidos... otra vez."),
    (61, 38, "Plaza de las Cúpulas. Prohibido pinchar."),
    (30, 56, "Se buscan piratas. Imprescindible traer cartel propio."),
    (98, 50, "Taller. Se recubren cascos. Se recubre lo que haga falta."),
    (58, 30, "Hoy: concierto en la plaza. Mañana: silencio, por favor."),
)

GENTE = """
luffy_32 66 76 abajo quieto | (Un chico con sombrero de paja te mira. Es clavado al del espejo.)
zoro_32 48 82 der quieto | Zoro: He llegado el primero. No me he perdido ni una vez. Bueno, una.
nami_32 74 27 izq quieto | Nami: Dos islas, tres tiendas y todo rebajado. Un día redondo.
usopp_32 58 56 der quieto | Usopp: Planté una semilla y salió una planta con dientes. La llamo Lola.
sanji_32 71 81 izq quieto | Sanji: He aprendido noventa y nueve recetas nuevas. Hoy toca la número uno.
chopper_32 96 24 abajo quieto | Chopper: ¡He crecido! El sombrero también, por eso no se nota.
robin_32 31 24 abajo quieto | Robin: Leí un libro tan viejo que tosía al abrirlo.
franky_32 108 56 izq quieto | Franky: ¡He puesto una nevera en el taller! ¡Y otra en mi hombro!
brook_32 64 33 abajo quieto | Brook: Hoy toco para ustedes. Se me ponen los pelos de punta. Los tengo todos.
demalo 24 56 abajo quieto | Demalo: Soy el capitán de la banda más famosa. ¿Cuál? Pues... la mía.
falso_zoro 20 55 der quieto | Espadachín dudoso: Llevo tres espadas. Dos son paraguas.
falsa_nami 28 54 izq quieto | Navegante dudosa: El norte está... por ahí. O por allá.
falso_usopp 18 57 arriba quieto | Tirador dudoso: Nunca fallo. Nunca disparo, por eso.
falso_sanji 31 56 izq quieto | Cocinero dudoso: Mi plato estrella es abrir latas.
falsa_robin 16 55 der | Arqueóloga dudosa: Ese libro lo tengo sin abrir, para que no se gaste.
falso_chopper 27 58 arriba | Mascota dudosa: ¡Guau! Digo... ¿Mu?
falso_franky 21 59 der quieto | Carpintero dudoso: Todo lo arreglo con cinta.
caribou 84 82 arriba quieto | Caribou: Kehihihi... Qué barco tan bonito tienes. ¿Cabe en mi bolsillo?
coribou 86 80 izq quieto | Coribou: Hermano, ¿este también nos lo llevamos?
marino_c 87 82 arriba | Marino: Buscamos a un chico con sombrero. Hemos encontrado once.
rayleigh_e 58 34 abajo | Rayleigh: Tu barco está recubierto. Cuídalo ahí abajo.
"""

INTERIORES = {
    "bar": ("taberna", """
shakky | Shakky: Te lo apunto en la cuenta. Llevas dos años sin pagarla.
pirata_a | Pirata: Yo vi salir a la banda de verdad. Iban corriendo.
"""),
    "posada": ("posada", """
aldeana_a | Huésped: Pedí una habitación con vistas y me dieron un árbol.
"""),
    "botica": ("botiquin", """
enfermera_nv cura | Boticaria: Tiritas de resina. Duran lo que dura un abrazo.
"""),
    "carpa": ("teatro", """
pirata_b | Recluta: Me apunté porque daban bocadillo.
pirata_d | Recluta: El capitán se parece al del cartel... si cierras un ojo.
"""),
    "taller": ("almacen", """
mecanico | Mecánico: Una capa de burbuja y tu barco respira bajo el agua.
"""),
    "almacen": ("almacen", """
marinero | Marinero: Resina, cuerda y más resina. Mis zapatos no salen de aquí.
"""),
}

LUCHA = """
caribou | CARIBOU | 84 | magico 124 | tierra sombra
demalo | DEMALO | 82 | tanque 106 | normal lucha
"""

PELEAS = """
caribou | Caribou: Kehihihi... Déjame tu barco. Solo para siempre. | Caribou: ¡Mi pantano! ¡Se me ha secado el pantano! | Caribou: Glu, glu. Te has hundido. | Caribou: Mejor me voy a pescar. Sin red. Sin nada.
demalo | Demalo: ¿No sabes quién soy? ¡Mira el cartel! | Demalo: ¡Vale, vale! ¡El cartel lo pinté yo! | Demalo: ¿Ves? Igualito que el de verdad. | Demalo: Voy a dedicarme a los bocadillos.
"""
SALVAJES = ()

RECUERDOS = [("puerto", [("luffy", 92, 178, 2, 12), ("chopper_32", 172, 178, 3, 0)], "Nueve sitios en la mesa", [
    "Durante mucho tiempo cené en una mesa enorme. Siempre ponía nueve platos.",
    "Chopper: Yo también los ponía. Y siempre sobraba postre."])]
