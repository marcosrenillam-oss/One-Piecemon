"""Arco 46: Isla Cascabullo, de diseño propio. Una isla tranquila al final del mar: un pueblo que copia
rincones de muchos puertos, huertos y un bosque donde viven escarabajos del tamaño de un carro."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "cascabullo", "Isla Cascabullo", (54, 55)
MUSICA, FONDO = "SEQ_GS_T_MASARA", "FOREST"
NIVEL = 97


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(62, 47, 54, 40, semilla=163, playa=3, onda=0.07)
    # ---- el pueblo, en una hondonada junto al puerto
    o.mancha(60, 62, 24, 12, ":", 2, 0.04)
    o.mancha(60, 62, 9, 6, "#", 3, 0.03)
    o.fuente(60, 61)
    for x, k, modelo, nombre in ((44, 58, I.CASA_TEJA_ROJA, "museo"), (53, 53, I.CASA_AZUL, None), (68, 53, I.CASA_VERDE, "cafe"),
                                 (77, 58, I.CASA_TEJA_ROSA, "posada"), (43, 68, I.CASA_BLANCA, None), (77, 68, I.CASA_TEJA_ROJA, None)):
        p.casa(modelo, x, k, nombre)
    o.pon(I.MOLINO, (88, 50), huella=tuple((i, j) for i in (-1, 0, 1) for j in (-1, 0)))
    o.faroles((52, 60), (68, 60), (52, 67), (68, 67))
    o.puestos(I.PUESTO_FRUTA, (55, 70))
    o.puestos(I.PUESTO_FLORES, (66, 70))
    # ---- los huertos de poniente
    for z in (40, 44, 48):
        o.caja(22, z, 38, z + 2, "c", solo=".,fF")
    o.caja(20, 52, 38, 56, "H", solo=".,fF")
    o.senda([(40, 46), (48, 62)], ":", 2)
    # ---- el bosque de los escarabajos, con su gran claro
    o.mancha(70, 26, 16, 9, "a", 5, 0.05, solo=".,fF")
    o.pon(I.TOCON, (57, 24), (62, 19), (78, 19), (84, 25), (64, 33), (76, 33))
    o.pon(I.TRONCOS, (59, 29), (80, 30), huella=((0, 0), (1, 0)))
    o.bosques((38, 14, 54, 36), (88, 16, 104, 40), (56, 8, 84, 16), (78, 36, 88, 46), (48, 38, 56, 48))
    o.senda([(68, 34), (68, 44), (61, 44), (61, 56)], ":", 3)
    # ---- la charca
    o.mancha(100, 60, 7, 5, "~", 6, 0.05, solo=".,fF")
    o.palmeral(88, 54, 112, 72, 7, 4, solo=".")
    # ---- puerto
    o.caja(58, 72, 63, 88, ":", solo=".a,fF")
    o.muelle(58, 80, 63, 95)
    o.bosques((26, 66, 38, 76), (82, 74, 96, 80))
    o.hierba((40, 38, 46, 44), (90, 42, 98, 47), (24, 58, 34, 64), (70, 76, 80, 81))
    o.carteles((56, 78), (64, 39), (40, 50))
    o.prado((8, 8, 116, 86), dens=.35)
    return o.fin()


CARTELES = (
    (56, 78, "Isla Cascabullo. Un trocito de cada puerto, sin salir del pueblo."),
    (64, 39, "Claro de los cuernos. Si uno embiste, súbase a un tocón."),
    (40, 50, "Huertos. Los escarabajos comen melón. Plante de más."),
)

GENTE = """
yoko 64 58 abajo quieto | Yoko: ¿Buscáis a Jefe? Está en el claro. Es un trozo de pan con cuernos.
fabre 66 29 der quieto | Fabre: ¡Ha mudado! ¡Mira qué brillo! ¡Mira qué patas! ¡No le mires a los ojos!
bicho_a 76 24 izq quieto | (Un escarabajo enorme mordisquea una cáscara de melón.)
vecina_46 50 64 der quieto | Vecina: Antes los contábamos para dormir. Ahora roncan ellos.
cocinero_46 70 65 izq quieto | Cocinero: Menú del día: melón. Mañana: lo que dejen ellos.
vecino_46 38 47 izq quieto | Hortelano: Aran mejor que un buey. Solo que eligen ellos el surco.
"""

INTERIORES = {
    "museo": ("santuario", """
fabre | Fabre: Cáscaras de tres siglos. Esa de ahí la uso de bañera.
"""),
    "cafe": ("cafe", """
cocinero_46 | Cocinero: Helado de melón. Receta mía. La cáscara sirve de cuchara.
vecino_46 | Vecino: Aquí se viene a no hacer nada. Y se nos da bien.
"""),
    "posada": ("posada", """
vecina_46 cura | Posadera: Si oyes patas en el tejado, es que va a hacer bueno.
"""),
}

LUCHA = """
bicho_b | JEFE | 88 | tanque 150 | acero planta | 46:boss
largo | LARGO | 84 | fuerte 142 | veneno acero
"""
PELEAS = """
bicho_b | (Jefe golpea el suelo con el cuerno. Quiere medirse contigo.) | (Jefe se sienta, resopla y te ofrece un trozo de melón.) | (Jefe da tres vueltas alrededor del claro. Está encantado.) | (Jefe te deja subirte al lomo. Un ratito.)
largo | Largo: ¡Con esta red cazo lo que sea! ¿Tú qué eres? ¿Mono? | Largo: ¡La red tiene un agujero! ¡Mi agujero! | Largo: ¡A la jaula! | Largo: Me dedicaré a las mariposas.
"""
GENTE += """
bicho_b 70 23 abajo quieto | (Un escarabajo rojo y negro, grande como una casa. Lleva flores en el cuerno.)
largo 60 74 arriba quieto | Largo: ¿Has visto un bicho grande? Es para un amigo.
corto_l 47 41 der quieto | Corto: El plan es bueno. Lo malo es todo lo demás.
"""

RECUERDOS = [("prado", [("luffy", 92, 178, 2, 12), ("yoko", 172, 178, 2, 0)], "El rey del tronco", [
    "Mi escarabajo ganó cien peleas de tronco. Luego se fue volando sin despedirse.",
    "Yoko: Seguro que es jefe en otro bosque."])]
