"""Arco 33: Arrecife Nácar, de diseño propio. Un atolón redondo con una plaza en el centro de la que salen
cinco paseos: el palacio, la cala, el bosque del norte, el barrio de las cúpulas y los muelles."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "nacar", "Arrecife Nácar", (53, 46)
MUSICA, FONDO = "SEQ_GS_C_TANBA", "GENERAL"
JEFES = "hody | Hody | Hody"
BARCOS = [("dreadnaught", 20, 84, ["Un casco negro cubierto de lapas.", "Dentro alguien tararea."])]


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(64, 48, 56, 41, semilla=36, playa=5, onda=0.05)
    # ---- la laguna que rodea la plaza, cruzada por los paseos
    o.mancha(64, 50, 31, 20, "~", 5, 0.03)
    o.mancha(64, 50, 20, 12, "a", 7, 0.02)
    o.mancha(64, 50, 18, 10.5, "#", 7, 0.02)
    for r in ((62, 24, 67, 42), (62, 58, 67, 74), (30, 48, 48, 52), (80, 48, 98, 52)):
        o.caja(*r, "=", solo="~")
        o.caja(*r, "#", solo=".a")
    o.fuente(64, 50)
    o.pon(I.ESTATUA_BLANCA, (56, 46), (71, 46), (56, 55), (71, 55))
    o.puestos(I.PUESTO_FLORES, (52, 49))
    o.puestos(I.PUESTO_FRUTA, (76, 49))
    o.bancos((59, 44), (69, 44), (59, 57), (69, 57))
    # ---- el palacio del norte, entre fosos
    o.mancha(64, 20, 20, 10, "#", 9, 0.02)
    o.grande(I.PALACIO, 64.5, 15.5, (58, 9, 71, 21), "palacio", (63, 21))
    for x in (50, 78):
        o.mancha(x, 20, 5, 4, "~", x, 0.03)
    o.pon(I.ESTATUA_BLANCA, (59, 24), (69, 24))
    o.faroles((60, 28), (68, 28), (46, 24), (82, 24))
    # ---- la cala de poniente
    o.mancha(24, 46, 15, 11, "a", 4, 0.05)
    o.mancha(20, 44, 8, 6, "~", 4, 0.06)
    o.senda([(36, 50), (30, 50), (30, 62), (36, 66)], ":", 3, solo=".a")
    p.casa(I.CASA_TEJA_ROSA, 30, 37, "cafe")
    p.casa(I.CASA_TEJA_ROSA, 20, 56)
    o.palma((12, 44), (14, 52), (26, 52), (30, 44), (18, 36), (12, 38))
    # ---- el barrio de las cúpulas, a levante
    o.mancha(106, 50, 13, 17, "#", 8, 0.03)
    for x, z, nombre in ((101, 40, "posada"), (111, 40, None), (101, 58, "taller"), (111, 58, None), (113, 49, None)):
        o.grande(I.CASA_CUPULA, x, z, (x - 3, z - 3, x + 3, z + 3), nombre, (x - 1, z + 3) if nombre else None)
    o.pon(I.MACETA, (105, 45), (108, 45), (105, 55), (108, 55))
    o.faroles((98, 46), (98, 54))
    # ---- el jardín del recuerdo, al suroeste
    o.caja(34, 68, 50, 80, "v", solo=".")
    o.caja(35, 69, 49, 79, ",", solo="v.")
    o.caja(40, 68, 44, 69, ".")
    o.caja(40, 69, 44, 76, ":")
    o.pon(I.PEDESTAL, (42, 75))
    o.pon(I.MACETA, (39, 75), (45, 75), (39, 71), (45, 71))
    o.senda([(64, 70), (64, 66), (42, 66), (42, 68)], ":", 3, solo=".aF,f")
    # ---- muelles del sur y levante
    o.caja(56, 74, 74, 80, "#")
    o.caja(62, 70, 67, 76, "#")
    o.muelle(62, 80, 67, 95)
    o.muelle(84, 78, 88, 92)
    o.caja(74, 76, 88, 79, "#", solo=".a")
    p.casa(I.CASA_AZUL, 80, 73, "botica")
    o.pon(I.TRONCOS, (58, 77), (72, 78), huella=((0, 0), (1, 0)))
    o.faroles((60, 80), (68, 80), (83, 80))
    o.carteles((60, 72), (61, 25), (34, 53), (96, 46), (39, 67))
    # ---- el bosque y los prados de flores
    o.bosques((22, 16, 46, 34), (82, 14, 104, 34), (14, 62, 34, 78), (92, 70, 110, 82))
    o.hierba((26, 22, 36, 30), (90, 20, 100, 28), (96, 72, 106, 79))
    o.prado((10, 10, 120, 92), dens=.3)
    return o.fin()


CARTELES = (
    (60, 72, "Arrecife Nácar. No corran: el suelo está recién pulido."),
    (61, 25, "Palacio. Audiencias por la mañana, siestas por la tarde."),
    (34, 53, "Cala de las Sirenas. El agua está a su gusto, no al suyo."),
    (96, 46, "Barrio de las Cúpulas. Cuidado con el eco."),
    (39, 67, "Jardín del Recuerdo. Se habla bajito."),
)

GENTE = """
sirena_a 26 41 abajo | Sirena: ¿Vienes de arriba? ¿Es verdad que allí la lluvia cae?
sirena_b 23 51 der | Sirena: La cala es nuestra. Bueno, hoy te la prestamos.
camie_g 33 45 izq quieto | Camie: ¡Los bollos salen a las cinco! ¡Y se acaban a las cinco y uno!
sirena_c 67 46 abajo | Sirena: Mi cola no es de quita y pon. Me lo preguntan mucho.
shirahoshi 50 27 abajo quieto | Shirahoshi: Me gustaría ver un bosque de verdad. ¿Los árboles saludan?
megalo 46 29 der quieto | (El tiburón te olfatea. Decide que eres amigo.)
aldeano_g 57 52 der | Vecino: La plaza se friega con agua de mar. Ahorra un montón.
aldeano_h 73 53 izq | Vecino: Vendo conchas. Si te la pones al oído oyes al vendedor de al lado.
aldeano_i 104 50 abajo | Vecino: En las cúpulas el eco te contesta. El mío es un maleducado.
ryuboshi 56 23 der quieto | Ryuboshi: Do, re, mi... ¿Te gusta? La he escrito mientras venías.
manboshi 72 23 izq quieto | Manboshi: ¡Yo bailo todo lo que él canta!
guardia_g 61 30 der quieto | Guardia: El tridente es de adorno. Casi siempre.
guardia_g 67 30 izq quieto | Guardia: Alto... Ah, eres tú. Sigue, sigue.
fisher_tiger 42 72 abajo quieto | Viejo lobo de mar: Este jardín lo plantamos entre todos. Por eso crece torcido y fuerte.
jinbe 64 62 arriba quieto | Jinbe: Aquí aprendí a nadar y a pedir perdón. En ese orden.
den 86 76 abajo | (El caracol mensajero te mira con un ojo. Con el otro mira el correo.)
pappag 30 54 arriba quieto | Pappag: Sí, soy una estrella. En todos los sentidos.
hody 100 32 abajo quieto | Hody: Este arrecife será mío. Lo demás son burbujas.
"""

INTERIORES = {
    "palacio": ("santuario", """
neptune | Neptune: Pasa, pasa. El trono pincha, pero la corona abriga.
ministro | Ministro: Majestad, otra vez ha perdido las llaves del palacio.
ministro_b | Ministro: Apunto todo. También que usted pestañea mucho.
"""),
    "cafe": ("cafe", """
sirena_c | Camarera: Tenemos té de alga, café de alga y alga.
aldeano_h | Cliente: Pido alga. Me gusta arriesgar.
"""),
    "posada": ("posada", """
aldeano_i | Huésped: La cama es de agua. Literalmente.
"""),
    "taller": ("laboratorio", """
aldeano_g | Inventor: Estoy fabricando un paraguas para debajo del agua.
"""),
    "botica": ("botiquin", """
sirena_b cura | Curandera: Respira hondo. Si puedes. Si no, también tengo algo para eso.
shyarly | Adivina: Veo en mi bola... que vas a salir por esa puerta.
"""),
}

LUCHA = """
hody | HODY | 84 | fuerte 126 | mar lucha
hody_r | HODY | 90 | fuerte 136 | mar sombra | hody
decken | DECKEN | 84 | rapido 110 | sombra mar | decker
hyouzou | HYOUZOU | 84 | rapido 114 | acero mar
zeo | ZEO | 76 | rapido 100 | sombra
dosun | DOSUN | 84 | fuerte 104 | acero tierra
daruma | DARUMA | 78 | rapido 104 | tierra lucha
ikaros | IKAROS | 86 | tanque 104 | mar sombra
neptune | NEPTUNE | 92 | tanque 122 | mar rayo
fukaboshi | FUKABOSHI | 84 | rapido 110 | mar acero
guardia_g | GUARDIA | 78 | normal 92 | mar acero | royal_guard
surume | SURUME | 86 | tanque 108 | mar
"""

PELEAS = """
hody | Hody: Has llegado hasta mi corriente. No vas a salir de ella. | Hody: ¿Cómo... puedes nadar contra todo? | Hody: Húndete despacio. | Hody: El mar ya no me escucha.
decken | Decken: Lo que toco, lo encuentro. ¡Y a ti te acabo de tocar! | Decken: ¡Mi puntería! ¡Mi sombrero! | Decken: Diana. Siempre diana. | Decken: Voy a lanzar una carta. Seguro que llega.
hyouzou | Hyouzou: Ocho brazos, ocho copas, ocho espadas. Hip. | Hyouzou: Veo dos como tú. Y los dos me han ganado. | Hyouzou: Hip... siguiente. | Hyouzou: Guárdame una silla.
zeo | Zeo: No me ves. No me ves. ¿Me ves? | Zeo: ¡Me has visto! | Zeo: Te ha ganado el aire. | Zeo: Aquí no hay nadie.
dosun | Dosun: ¡Pum! Así saludo yo, pum. | Dosun: ¡Ay, pum! | Dosun: ¡Pum, pum, pum! | Dosun: Me he dado en el dedo, pum.
daruma | Daruma: ¡Voy a salir por donde menos te lo esperas! | Daruma: Me he equivocado de agujero. | Daruma: ¡Sorpresa! | Daruma: Estoy tapando agujeros. Es un castigo.
ikaros | Ikaros: Tengo la boca seca. Dame agua. O pelea. | Ikaros: Me has dejado hecho pasa. | Ikaros: Se te ve deshidratado. | Ikaros: Agua, por favor.
fukaboshi | Fukaboshi: Por el honor de esta casa, mide tu fuerza conmigo. | Fukaboshi: Bien luchado. Mis hermanos te harán una canción. | Fukaboshi: Levanta. Nadie se ríe del que lo intenta. | Fukaboshi: Cuando vuelvas, habrá fiesta.
guardia_g | Guardia: ¡Entrenamiento sorpresa! | Guardia: La sorpresa me la he llevado yo. | Guardia: ¡Firmes! | Guardia: Descanso.
surume | (Un pulpo inmenso asoma junto al muelle. Quiere jugar.) | (El pulpo te choca los cinco. Y los otros tres.) | (El pulpo te moja de arriba abajo.) | (El pulpo saluda con medio brazo.)
neptune | Neptune: ¡Un baile de tridentes! ¡Cuánto tiempo! | Neptune: ¡Jo, jo! Ay, mi espalda. | Neptune: El rey aún tiene corriente. | Neptune: Quédate a cenar. Hay de todo.
"""
GENTE += """
decken 24 82 der quieto | Decken: Busco novia. Requisito: que esquive bien.
hyouzou 97 50 izq quieto | Hyouzou: Hip. ¿Esta cúpula se mueve o soy yo?
zeo 82 31 der quieto | Zeo: (Una piedra te mira.)
dosun 105 64 arriba quieto | Dosun: Arreglo calles, pum. A martillazos, pum.
daruma 60 69 der quieto | Daruma: He hecho tres túneles hoy. Todos dan al mismo sitio.
ikaros 16 50 arriba quieto | Ikaros: ¿Me echas un cubo por encima?
fukaboshi 64 32 abajo quieto | Fukaboshi: Bienvenido. Aquí nadie es de fuera más de un día.
surume 90 84 izq quieto | (El pulpo gigante dormita. Ocupa medio muelle.)
"""

FASES = {"hody": [("hody_r", "Hody: ¡Más! ¡Dame más corriente!")]}
SALVAJES = ("guardia_g",)

RECUERDOS = [("puerto", [("luffy", 92, 178, 2, 12), ("jinbe", 172, 178, 2, 0)], "El farol del muelle", [
    "Una noche vi una luz muy lejos, mar adentro. Le hice señas con una lámpara.",
    "La luz contestó. Nunca supe quién era. Seguimos saludándonos todo el verano."])]
