"""Arco 30: Puerto Medialuna, de diseño propio. Una isla en media luna alrededor de una bahía: arriba el
cuartel y su gran plaza, a los lados los barrios de tejado azul y, en el agua, las flotas amarradas."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "medialuna", "Puerto Medialuna", (28, 38)
MUSICA, FONDO = "SEQ_GS_C_ASAGI", "CITY"
JEFES = "sengoku | Sengoku | Sengoku"
BARCOS = [("marina", 44, 66, ["Un buque de la Marina.", "Están puliendo los cañones."]),
          ("marina", 84, 66, ["Un buque de la Marina.", "Toca inspección cada hora."]),
          ("redforce", 48, 77, ["El Red Force descansa aquí.", "Huele a fiesta."]),
          ("pesquero", 82, 78, ["Una barca de pesca. El dueño", "duerme con un ojo abierto."])]


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(64, 50, 59, 42, semilla=30, playa=2, suelo="M", arena="a", onda=0.05)
    # ---- la bahía, rodeada por un paseo de piedra y abierta al sur
    o.mancha(64, 73, 53, 19, "#", 6, 0.01)
    o.mancha(64, 72, 38, 15, "~", 6, 0.02)
    o.caja(54, 80, 74, 96, "~")
    # ---- la gran plaza y el cuartel
    o.caja(38, 30, 90, 52, "#")
    o.mancha(64, 42, 7, 5, ":", 2, 0.01)
    o.fuente(64, 42)
    o.grande(I.PAGODA, 64, 28, (60, 23, 68, 29))
    o.caja(56, 23, 72, 31, "#")
    o.puerta("cuartel", 64, 29)
    for x in (47, 80):
        o.grande(I.NAVE_AZUL, x, 30, (x - 5, 26, x + 6, 32))
    o.pon(I.ESTATUA_BLANCA, (56, 32), (71, 32), (52, 38), (75, 38), (52, 46), (75, 46))
    o.pon(I.ANTORCHA, (60, 33), (67, 33))
    # ---- las dos torres de vigía
    o.grande(I.ATALAYA, 30, 30, (28, 27, 32, 31))
    o.grande(I.ATALAYA, 98, 30, (96, 27, 100, 31))
    o.caja(24, 31, 38, 36, "#")
    o.caja(90, 31, 104, 36, "#")
    # ---- barrios de tejado azul, en terrazas de hierba
    o.caja(13, 40, 26, 74, ".")
    o.caja(102, 40, 115, 74, ".")
    o.caja(22, 36, 27, 42, "#")
    o.caja(101, 36, 106, 42, "#")
    casas = ((17, 45, "posada"), (17, 54, None), (17, 63, None), (17, 71, None), (23, 49, None), (23, 67, None),
             (111, 45, "enfermeria"), (111, 54, None), (111, 63, None), (111, 71, None), (105, 49, None), (105, 67, None))
    for k, (x, z, nombre) in enumerate(casas):
        p.casa((I.CASA_PIZARRA, I.CASA_AZUL)[k % 2], x, z, nombre)
        o.senda([(x - 1, z + 2), (20 if x < 64 else 108, z + 2)], ":", 2)
    o.caja(19, 42, 21, 76, ":")
    o.caja(107, 42, 109, 76, ":")
    o.caja(19, 56, 30, 59, ":", solo=".:M")
    o.caja(98, 56, 109, 59, ":", solo=".:M")
    o.caja(21, 40, 27, 43, ":", solo=".:M")
    o.caja(101, 40, 108, 43, ":", solo=".:M")
    o.prado((13, 40, 26, 74), (102, 40, 115, 74), dens=.16)
    # ---- los muelles de la bahía
    for x in (34, 56, 70, 92):
        o.muelle(x, 56, x + 2, 68 if x in (56, 70) else 72)
    o.caja(54, 50, 74, 56, "#")
    o.caja(50, 55, 78, 58, "=")
    for x in (26, 100):
        o.muelle(x, 68, x + 3, 71)
    # ---- el dique del sur, con su entrada por el agua y el muelle de fuera
    o.muelle(22, 82, 25, 95)
    o.pon(I.FAROL, (31, 60), (96, 60), (100, 84), (38, 88), (42, 50), (85, 50), (20, 80), (28, 85), (54, 49), (73, 49))
    o.pon(I.BARCA, (40, 79), huella=((-1, 0), (0, 0), (1, 0)))
    o.puestos(I.PUESTO_FRUTA, (44, 46))
    o.puestos(I.PUESTO_FLORES, (84, 46))
    o.bancos((48, 40), (80, 40), (44, 36), (84, 36))
    o.pon(I.TRONCOS, (32, 54), (95, 54), (106, 78), huella=((0, 0), (1, 0)))
    o.carteles((61, 48), (66, 31), (24, 84), (24, 43), (103, 43))
    # ---- verde en lo alto de la roca
    for c in ((40, 14, 54, 24), (74, 14, 88, 24), (8, 78, 16, 84), (108, 78, 118, 84)):
        o.caja(*c, ".", solo="M")
        p.bosque(*c)
    return o.fin()


CARTELES = (
    (61, 48, "Puerto Medialuna. Amarre gratis. Molestar se cobra aparte."),
    (66, 31, "Cuartel general. Límpiese las botas."),
    (24, 84, "Muelle del dique. Para quien no cabe en la bahía."),
    (24, 43, "Barrio de Poniente. Casas con vistas."),
    (103, 43, "Barrio de Levante. Casas con mejores vistas."),
)

GENTE = """
marino_d 62 50 abajo | Marino: Hoy hay tregua de flotas. Mañana, Dios dirá.
tsuru 50 36 der | Tsuru: Colada tendida y piratas en el muelle. Un día completo.
hina 74 36 izq quieto | Hina: Hina vigila. Hina no sonríe.
garp_v 58 46 der quieto | Garp: ¡Galletas! ¿Has traído galletas? Entonces, ¿a qué vienes?
akainu 70 33 izq quieto | Akainu: El suelo quema por donde piso. Mira bien dónde te pones.
aokiji 82 42 abajo quieto | Aokiji: Uf... Cinco minutos más y me levanto.
whitebeard 64 55 abajo quieto | Barbablanca: Una flota es una familia que no cabe en casa.
marco 57 62 abajo quieto | Marco: Desde arriba la bahía parece una sonrisa.
jozu 71 62 arriba quieto | Jozu: Me apoyo en el muelle y el muelle se queja.
vista 34 66 der quieto | Vista: Dos espadas, un bigote y una rosa. Lo demás sobra.
izo 32 58 abajo quieto | Izo: El traje bien planchado es media puntería.
squard 20 60 abajo | Squard: Cuento los barcos cada noche. Hoy sobra uno.
doma 22 78 der | Doma: Mi mono elige el rumbo. No se ha equivocado nunca.
mcguy 93 68 arriba quieto | McGuy: Nadie se mueve hasta que suba la marea.
whitey 108 58 izq | Whitey Bay: En mi barco hace más frío que aquí. Y mejor sopa.
mihawk 98 34 abajo quieto | Mihawk: Busco un rival. Me conformo con un buen vino.
doflamingo 28 34 der quieto | Doflamingo: Todos miran el tablero. Yo miro quién mueve.
oars_jr 104 80 izq quieto | Oars Jr.: No quepo en el barrio. Me dejan dormir aquí.
"""

INTERIORES = {
    "cuartel": ("santuario", """
sengoku | Sengoku: La cabra, el mapa y la calma. No me toques ninguna.
marino_e | Marino: El almirante de la flota recibe. Sea breve.
tashigi | Tashigi: ¿Esa vaina...? Perdón. Deformación profesional.
"""),
    "posada": ("posada", """
namur | Namur: El agua del grifo está salada. Justo como me gusta.
pirata_b | Pirata: Comparto litera con un marino. Ronca en código.
"""),
    "enfermeria": ("botiquin", """
enfermera_nv cura | Enfermera: Aquí se cura igual a marinos que a piratas.
koby_v | Koby: Vengo por un vendaje... y a saludar, si se puede.
"""),
}

LUCHA = """
sengoku | SENGOKU | 82 | fuerte 122 | haki lucha
sengoku_b | SENGOKU | 94 | tanque 132 | haki lucha | sengoku
akainu | AKAINU | 84 | fuerte 122 | fuego tierra
aokiji | AOKIJI | 86 | magico 118 | hielo
whitebeard | BARBABLAN. | 94 | fuerte 130 | tierra lucha
marco | MARCO | 78 | rapido 116 | fuego cielo
jozu | JOZU | 90 | tanque 112 | tierra lucha
vista | VISTA | 84 | rapido 110 | acero planta
mihawk | MIHAWK | 84 | fuerte 126 | acero sombra
doflamingo | DOFLAMINGO | 82 | magico 118 | sombra
oars_jr | OARS JR. | 94 | tanque 112 | tierra lucha
"""

PELEAS = """
sengoku | Sengoku: La tregua acaba en mi puerta. Ponte en guardia. | Sengoku: Hacía mucho que no me quitaba las gafas. Adelante, pasa. | Sengoku: La experiencia también golpea. | Sengoku: La cabra te ha cogido cariño.
oars_jr | Oars Jr.: ¿Jugamos? Te prometo mirar por dónde piso. | Oars Jr.: ¡Ay! Me has dado en el dedo gordo. | Oars Jr.: ¿Estás ahí abajo? ¿Hola? | Oars Jr.: Súbete al hombro y verás la bahía.
vista | Vista: Un duelo limpio, de los de sombrero en mano. | Vista: Soberbio. Te regalo la rosa. | Vista: Te falta bigote, pero vas bien. | Vista: Un placer cruzar acero contigo.
jozu | Jozu: Pega donde quieras. Yo brillo. | Jozu: Me has sacado una esquirla. Guárdala. | Jozu: Te va a doler la mano un rato. | Jozu: Duro, tú. Casi como yo.
marco | Marco: ¿Volamos un poco? | Marco: Me has hecho bajar a tierra. Bien jugado. | Marco: Desde arriba se ven todos los huecos. | Marco: Cuídate. Y desayuna piña.
aokiji | Aokiji: Si te gano, me dejas dormir. ¿Trato? | Aokiji: Trato es trato... Me buscaré otro banco. | Aokiji: Brrr. Abrígate. | Aokiji: Zzz...
akainu | Akainu: Una tregua no es una amistad. Atrás. | Akainu: Hmpf. Te has mantenido en pie. | Akainu: Te avisé de que quemaba. | Akainu: No me hagas repetirlo.
mihawk | Mihawk: Enséñame tu filo. | Mihawk: Crece. Te estaré esperando. | Mihawk: Aún es pronto. | Mihawk: Ya hablaremos en otra orilla.
doflamingo | Doflamingo: Baila un poco para mí. | Doflamingo: Je. Has cortado el hilo. | Doflamingo: Todos acaban bailando. | Doflamingo: Nos veremos en mi casa.
whitebeard | Barbablanca: ¡Ven, mocoso! Enséñame lo que pesa tu bandera. | Barbablanca: ¡Gurararara! Esa bandera pesa de verdad. | Barbablanca: Descansa. El mar no se va a mover. | Barbablanca: Bebe agua, come y sigue tu rumbo.
"""

FASES = {"sengoku": [("sengoku_b", "Sengoku: Sujétame las gafas.")]}
SALVAJES = ()

RECUERDOS = [("puerto", [("luffy", 92, 178, 2, 12), ("garp_v", 172, 178, 2, 0)], "El nudo que no se suelta", [
    "El abuelo me enseñó un solo nudo marinero. Tardé un verano entero en aprenderlo.",
    "Garp: Un barco bien atado aguanta cualquier tormenta. Un nieto, también."])]
