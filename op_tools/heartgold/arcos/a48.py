"""Isla Sobremesa, de diseño propio: el sitio donde la banda echa el ancla cuando no hay prisa. Una plaza con
fuente, un corro de piedra para medirse y una playa larga con hogueras. Quien se une a la banda al final del
juego se pasea por aquí (refugio.py)."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "sobremesa", "Isla Sobremesa", (54, 22)
MUSICA, FONDO = "SEQ_GS_C_HANADA", "FOREST"
NIVEL = 62
BARCOS = []


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(64, 45, 56, 39, semilla=211, playa=5, onda=0.05)
    # ---- la plaza, con la taberna al fondo y las casas a los lados
    o.caja(46, 34, 82, 54, "#")
    o.grande(I.TABERNA_GRANDE, 64, 27, (58, 23, 70, 29), "taberna", (64, 29))
    p.casa(I.CASA_TEJA_ROJA, 50, 31, "dormitorio")
    p.casa(I.CASA_AZUL, 78, 31)
    o.caja(62, 29, 67, 34, "#")
    o.fuente(64, 43)
    o.faroles((47, 36), (80, 36), (47, 52), (80, 52))
    o.bancos((56, 37), (72, 37), (56, 50), (72, 50))
    o.puestos(I.PUESTO_FRUTA, (52, 36))
    # ---- el corro de piedra, a levante
    o.mancha(98, 42, 11, 9, "c", 3, 0.02, solo=".,fF")
    o.pon(I.ANTORCHA, (91, 37), (105, 37), (91, 47), (105, 47))
    o.senda([(80, 43), (90, 43)], ":", 4)
    # ---- el bosque y el prado, a poniente
    o.bosques((20, 22, 42, 34), (90, 18, 108, 30), (16, 52, 30, 62))
    o.senda([(46, 43), (28, 43)], ":", 4)
    o.mancha(28, 43, 8, 6, ":", 5, 0.05, solo=".,fF")
    o.pon(I.TRONCOS, (26, 41), huella=((0, 0), (1, 0)))
    o.pon(I.TOCON, (24, 45), (32, 45))
    # ---- la playa de las hogueras y el puerto
    o.mancha(64, 68, 34, 9, "a", 7, 0.05, solo=".,fF")
    o.caja(62, 54, 67, 76, ":", solo=".a,fF")
    o.muelle(62, 74, 67, 92)
    o.pon(I.ANTORCHA, (46, 68), (54, 68), (76, 68), (84, 68))
    o.pon(I.TRONCOS, (49, 66), (79, 66), huella=((0, 0), (1, 0)))
    o.palma((38, 66), (90, 66), (42, 72), (87, 72))
    o.carteles((60, 72), (88, 40), (60, 31))
    o.hierba((20, 50, 27, 52), (98, 54, 106, 60))
    o.prado((14, 14, 114, 64), dens=.3)
    return o.fin()


CARTELES = (
    (60, 72, "Isla Sobremesa. Aquí no manda nadie, así que friega quien pierde."),
    (88, 40, "El Corro. Cuatro combates seguidos y sin curarse entre medias."),
    (60, 31, "La Última Ronda. Se sirve hasta que se cae el cocinero."),
)

GENTE = """
usopp_sb 58 64 der quieto | Usopp: Si alguien espera a bordo, yo hago el relevo.
pirata_b 90 43 izq quieto | Juez: Bienvenidos al Corro.
aldeana_a 54 39 abajo cura | Posadera: ¡Qué caras! Sentaos, que os curo.
aldeano_b 74 40 izq | Vecino: Vine a pasar una tarde. Hace once años.
nina 60 47 abajo | Niña: De mayor quiero perder aquí, como los grandes.
pescador 44 76 abajo quieto | Pescador: Hoy no pican. Mejor: hoy no cocino.
cabrita 30 47 abajo | (Mastica una cuerda. Ojalá no sea del barco.)
"""
# los sitios donde se pone quien se haya unido a la banda
CORRILLOS = ((52, 44), (57, 52), (70, 46), (76, 50), (60, 39), (69, 38), (28, 39), (34, 43), (48, 69), (52, 70),
             (78, 69), (82, 70), (70, 65), (57, 67))
GENTE += "".join("fichaje %d %d abajo | ...\n" % c for c in CORRILLOS)

INTERIORES = {
    "taberna": ("taberna", """
comerciante | Tabernero: La casa invita a la primera. Y a la segunda paga quien perdió en el Corro.
aldeano_a | Cliente: Yo una vez gané dos seguidos. Luego me desperté.
"""),
    "dormitorio": ("literas", """
aldeana_a cura | Posadera: Camas limpias y sin goteras. Casi todas.
"""),
}
