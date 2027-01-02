"""Arco 45: Isla Engranaje, de diseño propio. Una ciudad redonda con una gran torre en medio y calles en
rueda; a levante, el desguace del inventor y un bosque con ruinas que nadie recuerda haber construido."""
import math

from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "engranaje", "Isla Engranaje", (8, 22)
MUSICA, FONDO = "SEQ_GS_C_YAMABUKI", "CITY"
NIVEL = 59
FONDOS = {"torre": "BUILDING_2"}


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(60, 46, 53, 40, semilla=151, playa=3, onda=0.05)
    # ---- la ciudad en rueda: una plaza, un anillo y los radios
    o.mancha(46, 44, 30, 27, ":", 1, 0.0, solo=".,fFa")
    o.mancha(46, 44, 27, 24, ".", 1, 0.0, solo=":")
    o.mancha(46, 44, 13, 11, "#", 1, 0.0)
    o.senda([(46, 16), (46, 78)], "#", 4, solo=".:,fFa")
    o.senda([(16, 46), (78, 46)], "#", 4, solo=".:,fFa")
    o.grande(I.CASA_CUPULA, 46, 41, (43, 38, 49, 44), "torre", (45, 44))
    for k in range(8):
        a = math.pi * (k + .5) / 4
        o.faroles((round(46 + 11 * math.cos(a)), round(45 + 9 * math.sin(a))))
    for x, k, modelo, nombre in ((32, 30, I.CASA_AZUL, None), (39, 25, I.CASA_TEJA_ROJA, None), (55, 25, I.CASA_AZUL, "taller"),
                                 (62, 31, I.CASA_TEJA_ROJA, None), (26, 38, I.CASA_TEJA_ROJA, None), (67, 39, I.CASA_AZUL, None),
                                 (28, 55, I.CASA_AZUL, None), (36, 61, I.CASA_TEJA_ROJA, "posada"), (56, 61, I.CASA_AZUL, None),
                                 (64, 55, I.CASA_TEJA_ROJA, None)):
        p.casa(modelo, x, k, nombre)
    o.bancos((40, 49), (53, 49))
    o.pon(I.ESTATUA, (40, 41), (52, 41))
    # ---- el desguace, a levante
    o.mancha(94, 34, 13, 10, "c", 5, 0.05)
    o.pon(I.ROCA_GRIS, (86, 30), (100, 29), (102, 38), (88, 40))
    o.pon(I.TRONCOS, (92, 30), (97, 39), huella=((0, 0), (1, 0)))
    o.senda([(76, 46), (88, 46), (90, 42)], ":", 3)
    # ---- el bosque de las ruinas, al sureste
    o.mancha(92, 64, 10, 7, ":", 6, 0.05, solo=".,fF")
    o.pon(I.RUINA_1, (86, 62))
    o.pon(I.RUINA_2, (98, 62))
    o.pon(I.ESTATUA, (92, 60))
    o.senda([(88, 48), (92, 60)], ":", 2)
    o.bosques((76, 52, 86, 70), (100, 52, 110, 66), (80, 14, 92, 24), (70, 70, 84, 80))
    # ---- puerto
    o.caja(44, 70, 49, 88, ":", solo=".a,fF")
    o.muelle(44, 80, 49, 95)
    o.hierba((96, 46, 104, 50), (22, 66, 32, 72), (12, 34, 17, 42), (86, 72, 98, 77))
    o.carteles((42, 78), (84, 43), (90, 56), (43, 50))
    o.prado((8, 8, 112, 86), dens=.25)
    return o.fin()


CARTELES = (
    (42, 78, "Isla Engranaje. Pague el impuesto de leer carteles."),
    (84, 43, "Desguace. Si algo tose, es que todavía funciona."),
    (90, 56, "Bosque viejo. Las ruinas no salen en ningún plano."),
    (43, 50, "Plaza de la Rueda. La torre da la hora cuando quiere."),
)

GENTE = """
henzo 94 34 abajo quieto | Henzo: Treinta años con este invento. Ya calienta el té. A veces.
flip 86 36 der quieto | Flip: Aprieto los tornillos que el viejo olvida. O sea, todos.
rapanui 92 62 abajo quieto | Rapanui: De niños jugábamos aquí. Las piedras no han cambiado. Nosotros sí.
wetton 47 47 izq quieto | Wetton: Bienvenido a mi ciudad. Pisar la acera se cobra aparte.
aldeana_a 34 47 der | Vecina: Hay impuesto de ventanas. Por eso miramos por la puerta.
aldeano_a 58 45 izq | Vecino: No silbes. El silbido cotiza.
nino 46 57 abajo | Niño: ¡La torre se ha movido! Nadie me cree.
"""

INTERIORES = {
    "torre": ("laboratorio", """
wetton | Wetton: ¿Quién te ha dejado subir? ¡La entrada a la torre cuesta el doble!
"""),
    "taller": ("casa", """
henzo_j | Retrato: (Un joven con gafas de aviador. Detrás, tres niños sacan la lengua.)
"""),
    "posada": ("posada", """
aldeana_a cura | Posadera: Dormir es gratis. Soñar, todavía también.
"""),
}

LUCHA = """
wetton_f | WETTON | 84 | magico 124 | fuego | 45:wetton
lake | LAKE | 84 | rapido 124 | rayo acero
calabaza | CALABAZA | 80 | magico 112 | planta sombra | 45:dynamo_a
"""
PELEAS = """
wetton_f | Wetton: ¡Este traje escupe fuego! ¡Y no desgrava! | Wetton: ¡Me he quemado el bigote! | Wetton: Multa por perder: todo lo que lleves. | Wetton: Devuelvo los impuestos. La mitad. Un tercio.
lake | Lake: No te acerques. En serio, doy calambre. | Lake: Me he quedado sin batería. | Lake: Ya te avisé. | Lake: Estoy recargando.
calabaza | Calabaza: ¡Truco! ¡Y luego otro truco! | Calabaza: ¡Me has vaciado! | Calabaza: ¡Ni trato ni trata! | Calabaza: Esta cabeza se cultiva, no se compra.
"""
GENTE += """
wetton_f 46 34 abajo quieto | Wetton: ¡Aparta, que pruebo el modelo nuevo!
lake 74 47 izq quieto | Lake: Nadie va al desguace sin permiso.
calabaza 84 74 arriba quieto | Calabaza: Je, je. ¿Te has perdido en el bosque?
"""

RECUERDOS = [("noche", [("luffy", 92, 178, 2, 12), ("henzo", 172, 178, 2, 0)], "El reloj parado", [
    "En mi pueblo el reloj se paró a la hora de comer. Nadie quiso arreglarlo.",
    "Henzo: Gente sabia. Yo habría hecho lo mismo."])]
