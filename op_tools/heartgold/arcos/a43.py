"""Arco 43: Isla Tresoficios, de diseño propio. Tres barrios, tres talleres: el del papel junto al arroyo,
el de la cocina en el puerto y el de los fuegos artificiales en lo alto."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "tresoficios", "Isla Tresoficios", (5, 13)
MUSICA, FONDO = "SEQ_GS_C_KIKYOU", "GENERAL"
NIVEL = 57


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(62, 48, 54, 40, semilla=131, playa=3, onda=0.06)
    # ---- el arroyo, de la sierra al mar
    o.caja(18, 14, 60, 22, "M", solo=".")
    o.senda([(44, 20), (44, 52), (34, 64), (34, 94)], "~", 4, solo=".aM")
    o.caja(42, 40, 50, 43, "=", solo="~")
    o.caja(30, 72, 40, 75, "=", solo="~")
    # ---- barrio del papel, a poniente
    o.mancha(25, 44, 13, 9, ":", 3, 0.04)
    p.casa(I.CASA_VERDE, 24, 41, "papel")
    p.casa(I.CHOZA, 31, 38)
    p.casa(I.CHOZA, 17, 42)
    o.pon(I.TRONCOS, (20, 48), (28, 49), (32, 46), huella=((0, 0), (1, 0)))
    o.pon(I.MACETA, (21, 44), (28, 44))
    # ---- barrio de la cocina, en el centro, junto al puerto
    o.mancha(64, 64, 20, 11, "#", 4, 0.04)
    for x, k, modelo, nombre in ((54, 60, I.CASA_TEJA_ROSA, None), (64, 58, I.CASA_TEJA_ROJA, "cocina"), (75, 60, I.CASA_TEJA_ROSA, None)):
        p.casa(modelo, x, k, nombre)
    o.puestos(I.PUESTO_FRUTA, (55, 67), (73, 67))
    o.puestos(I.PUESTO_FLORES, (60, 71))
    o.fuente(64, 66)
    o.bancos((59, 64), (70, 64))
    o.faroles((50, 65), (78, 65), (57, 73), (71, 73))
    # ---- barrio de los fuegos, en el alto de levante
    o.mancha(93, 34, 17, 12, ":", 5, 0.04)
    p.casa(I.CASA_TEJA_ROJA, 88, 30, "fuegos")
    p.casa(I.CASA_TEJA_ROSA, 99, 31)
    o.pon(I.ANTORCHA, (84, 35), (93, 30), (103, 35), (93, 40))
    o.pon(I.PEDESTAL, (89, 38), (97, 38))
    o.mancha(68, 32, 12, 8, "a", 6, 0.05, solo=".,fF")
    o.pon(I.TOCON, (60, 31), (68, 27), (76, 31))
    # ---- caminos y puerto
    o.senda([(36, 41), (64, 41), (64, 54)], ":", 3)
    o.senda([(64, 41), (84, 38)], ":", 3)
    o.senda([(26, 52), (26, 73), (50, 73)], ":", 3)
    o.senda([(68, 38), (68, 41)], ":", 2)
    o.caja(62, 74, 67, 88, ":", solo=".a,fF")
    o.muelle(62, 82, 67, 95)
    o.bosques((48, 24, 56, 38), (84, 48, 108, 62), (74, 14, 86, 24), (16, 56, 24, 70), (82, 72, 96, 80))
    o.hierba((52, 44, 60, 50), (70, 46, 80, 51), (38, 78, 50, 83), (10, 50, 15, 56))
    o.carteles((60, 80), (37, 44), (81, 41), (50, 58))
    o.prado((8, 10, 116, 86), dens=.3)
    return o.fin()


CARTELES = (
    (60, 80, "Isla Tresoficios. Aquí todo el mundo es aprendiz de algo."),
    (37, 44, "Barrio del Papel. No soplar cerca del tendedero."),
    (81, 41, "Barrio de los Fuegos. No fumar. NO FUMAR."),
    (50, 58, "Barrio de la Cocina. Se aceptan catadores valientes."),
)

GENTE = """
papelero 22 46 der quieto | Papelero: Una hoja buena tarda una semana. Una mala, la misma semana.
kodama 92 35 abajo quieto | Kodama: Esta noche lanzo el grande. Tápate un oído. El otro no, que se pierde.
tajiyo 66 62 abajo quieto | Tajiyo: Mi sopa sabe a madera. Sigo probando.
aldeana_a 56 69 der | Vecina: Cuando explota el barrio de arriba, aquí se aplaude.
aldeano_a 72 70 izq | Vecino: Las cometas de papel llegan hasta el desierto.
nino 84 41 der | Niño: ¡Yo enciendo la mecha! Bueno, yo miro.
johnny 64 84 izq quieto | Johnny: ¡Hermano! Ese del claro lleva nuestro cartel del revés.
yosaku 65 86 arriba quieto | Yosaku: Vamos a cazarlo. Mañana. Después de comer.
"""

INTERIORES = {
    "papel": ("casa", """
papelero | Papelero: Agua, fibra y paciencia. Yo pongo el agua.
"""),
    "cocina": ("taberna", """
tajiyo | Tajiyo: ¿Más sal? ¿Menos? ¡No me mires así, dilo!
sanji | Sanji: El secreto es querer que se lo coman. Y bajar el fuego.
"""),
    "fuegos": ("posada", """
kodama cura | Kodama: Descansa en el almacén. Tranquilo, casi nada está cargado.
"""),
}

LUCHA = """
dick | DICK | 84 | fuerte 118 | acero sombra
"""
PELEAS = """
dick | Dick: La bolsa, el sombrero y los zapatos. Por ese orden. | Dick: ¡Quédate los zapatos! | Dick: Bonito sombrero. | Dick: Estoy pensando en aprender un oficio honrado.
"""
GENTE += """
dick 68 31 abajo quieto | Dick: Este claro es mío. Y el camino también.
"""

RECUERDOS = [("feria", [("luffy", 92, 178, 2, 12), ("kodama", 172, 178, 2, 0)], "El cohete mojado", [
    "Un año llovió en la fiesta y el único cohete salió de lado. Rompió una sandía.",
    "Kodama: Eso es un éxito. La sandía ya no moja."])]
