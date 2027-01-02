"""Arco 44: Isla Cencerro, de diseño propio. Prados con cercas y una casa en lo alto donde un viejo vive con
su rebaño; en la costa de poniente, un campamento de la Marina que no sabe qué hacer con tanta cabra."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "cencerro", "Isla Cencerro", (1, 22)
MUSICA, FONDO = "SEQ_GS_C_YOSHINO", "GENERAL"
NIVEL = 58
BARCOS = [("marina", 18, 84, ["Un buque de la Marina.", "Una cabra se ha comido la vela."])]


def _corral(o, x0, z0, x1, z1, puerta):
    """Un prado vallado con la entrada en `puerta` (dos casillas del lado sur)."""
    for x in range(x0, x1):
        for z in (z0, z1 - 1):
            if not (z == z1 - 1 and puerta <= x < puerta + 2):
                o.p.poner(x, z, "v")
    for z in range(z0, z1):
        o.p.poner(x0, z, "v")
        o.p.poner(x1 - 1, z, "v")


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(66, 46, 52, 39, semilla=143, playa=3, onda=0.06)
    # ---- el cerro del norte, con la casa del pastor en su repisa
    o.mancha(70, 20, 32, 11, "M", 2, 0.06)
    o.mancha(70, 27, 14, 8, ":", 3, 0.03)
    o.grande(I.VILLA_VERDE, 70, 25, (63, 17, 76, 28), "casa", (69, 28))
    o.pon(I.TOCON, (61, 31), (79, 31))
    o.senda([(69, 32), (69, 62)], ":", 3)
    # ---- los corrales
    _corral(o, 40, 42, 62, 56, 50)
    _corral(o, 76, 42, 100, 56, 86)
    o.senda([(51, 57), (87, 57)], ":", 2)
    o.pon(I.TRONCOS, (44, 46), (94, 52), huella=((0, 0), (1, 0)))
    # ---- el ahumadero y la aldea de tres casas
    o.mancha(69, 67, 14, 7, ":", 4, 0.04)
    p.casa(I.CHOZA, 62, 64, "queseria")
    p.casa(I.CHOZA, 77, 64)
    o.puestos(I.PUESTO_FRUTA, (70, 70))
    # ---- el campamento de la Marina, a poniente
    o.mancha(30, 62, 11, 9, "c", 5, 0.04)
    o.pon(I.ANTORCHA, (24, 57), (36, 57), (24, 68), (36, 68))
    o.pon(I.TRONCOS, (27, 60), (32, 66), huella=((0, 0), (1, 0)))
    o.senda([(40, 64), (56, 67)], ":", 3)
    # ---- puerto
    o.caja(67, 72, 72, 88, ":", solo=".a,fF")
    o.muelle(67, 80, 72, 95)
    o.bosques((24, 30, 40, 42), (100, 32, 110, 46), (90, 62, 104, 72), (42, 72, 56, 80))
    o.hierba((26, 44, 36, 50), (78, 74, 88, 80), (104, 50, 112, 58))
    o.carteles((65, 78), (66, 40), (40, 61))
    o.prado((10, 8, 120, 86), dens=.35)
    return o.fin()


CARTELES = (
    (65, 78, "Isla Cencerro. Habitantes: uno. Cabras: pregunte a las cabras."),
    (66, 40, "Casa del pastor. Llame fuerte: si no, contesta el rebaño."),
    (40, 61, "Campamento de la Marina. Prohibido comerse este cartel."),
)

GENTE = """
zenny 68 34 abajo quieto | Zenny: Prestaba dinero a piratas. Ahora presto pasto a cabras. Duermo mejor.
cabra_44 48 47 der | (Beee. Te mira fijamente mientras mastica algo de tela.)
cabrita 54 51 izq | (La cabrita da un salto, se asusta de su salto y da otro.)
cabrita 84 47 der | (Beee.)
cabrita 91 50 izq | (Te chupa la sandalia.)
minchey 31 58 der quieto | Minchey: Veinte marineros, cero gorras. Se las han comido.
marine_g 26 64 der | Marinero: ¿Esto cuenta como combate? Porque vamos perdiendo.
marine_g 34 70 arriba | Marinero: La de los cuernos grandes manda más que el capitán.
"""

INTERIORES = {
    "casa": ("casa", """
zenny cura | Zenny: Leche caliente y manta. Aquí no se cobran intereses.
"""),
    "queseria": ("choza", """
aldeana_a | Quesera: Veinte quesos al día. Los prueba la misma que da la leche.
"""),
}

LUCHA = """
cabra_44 | CABRA | 78 | tanque 112 | normal tierra | 44:goat_herd
moore | MOORE | 86 | fuerte 122 | acero lucha
"""
PELEAS = """
moore | Moore: Vengo por un pirata y me encuentro un rebaño. Alguien tiene que pagar. | Moore: Me rindo. ¡Pero ante ti, no ante ellas! | Moore: Por fin una victoria. | Moore: Apunta: retirada táctica por falta de gorras.
"""
GENTE += """
moore 29 64 abajo quieto | Moore: ¡Soldados, no alimentéis a la prisionera!
"""
SALVAJES = ("cabra_44",)

RECUERDOS = [("prado", [("luffy", 92, 178, 2, 12), ("cabrita", 172, 178, 2, 0)], "La siesta del rebaño", [
    "Me quedé dormido en un prado y desperté con doce cabras encima.",
    "Fue la siesta más calentita de mi vida. Perdí un calcetín."])]
