"""Arco 28: Isla Nenúfar, de diseño propio. Una isla redonda y vallada con un lago en el centro, el
palacio al norte, la selva a poniente y la arena de combate a levante."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "nenufar", "Isla Nenúfar", (4, 38)
MUSICA, FONDO = "SEQ_GS_C_FUSUBE", "FOREST"
JEFES = "hancock | Hancock | Hancock"


def plano(I):
    o = Obra(I)
    o.isla(66, 48, 56, 41, semilla=28, playa=4)
    # ---- el vallado: por dentro de la playa, con salidas al sur, al este y al oeste
    o.cerco("v", puertas=((62, 76, 70, 96), (104, 50, 128, 58), (0, 44, 24, 50)), fuera="a")
    # ---- muelles: el del sur y el de levante, donde amarra el barco de la isla
    o.muelle(64, 82, 68, 95)
    o.muelle(112, 52, 127, 55)
    o.muelle(122, 48, 125, 60)
    # ---- el lago y su paseo de piedra
    o.mancha(66, 50, 18, 13, "#", 5, 0.03)
    o.mancha(66, 50, 15, 10, "A", 5, 0.03)
    o.mancha(66, 50, 5, 3.4, ".", 6, 0.02)
    o.caja(65, 52, 68, 62, "=", solo="A")
    o.prado((60, 46, 72, 54), dens=.55)
    # ---- caminos
    o.senda([(66, 94), (66, 62)], "#", 4)
    o.senda([(66, 38), (66, 30)], "#", 6)
    o.senda([(84, 50), (114, 53)], ":")
    o.senda([(48, 50), (16, 47)], ":")
    o.senda([(66, 72), (44, 72), (44, 64)], ":")
    o.senda([(66, 72), (90, 72), (90, 64)], ":")
    # ---- el palacio, en lo alto, con su escolta de estatuas y antorchas
    o.caja(54, 18, 80, 32, "#")
    o.grande(I.PALACIO, 67.0, 19.5, (61, 13, 74, 25))
    o.p.puertas["palacio"] = (66, 25)
    o.pon(I.ESTATUA, (58, 28), (75, 28), (58, 22), (75, 22))
    o.pon(I.ANTORCHA, (62, 28), (71, 28), (62, 33), (71, 33))
    # ---- la aldea de tejas rojas alrededor del lago
    for x, k, modelo, nombre in ((44, 61, I.CASA_TEJA_ROJA, "cuidados"), (91, 61, I.CASA_TEJA_ROJA, "anciana"),
                                 (52, 68, I.CASA_TEJA_ROSA, None), (80, 68, I.CASA_TEJA_ROSA, None),
                                 (40, 40, I.CASA_TEJA_ROSA, None), (92, 42, I.CASA_TEJA_ROJA, None)):
        o.p.casa(modelo, x, k, nombre)
    o.senda([(51, 70), (51, 72)], ":", 1)
    o.senda([(79, 70), (79, 72)], ":", 1)
    o.senda([(39, 42), (39, 48)], ":", 1)
    o.senda([(91, 44), (91, 51)], ":", 1)
    # ---- la arena de combate, a levante
    o.mancha(99, 32, 11, 9, "#", 9, 0.02)
    o.mancha(99, 32, 8, 6, "a", 9, 0.02)
    o.pon(I.ESTATUA_BLANCA, (90, 28), (108, 28), (90, 37), (108, 37))
    o.pon(I.ANTORCHA, (94, 25), (104, 25))
    o.senda([(99, 40), (99, 51)], ":")
    # ---- la selva de poniente, con claros de hierba alta
    o.caja(20, 34, 36, 44, "h", solo=".")
    o.caja(18, 52, 34, 62, "h", solo=".")
    for c in ((20, 26, 34, 34), (34, 26, 40, 38), (16, 38, 20, 44), (16, 62, 34, 70), (34, 54, 40, 66),
              (28, 70, 40, 78), (42, 20, 52, 30), (84, 14, 92, 22), (100, 60, 112, 70), (94, 70, 104, 76)):
        o.p.bosque(*c)
    # ---- la playa del naufragio: maderos y rocas
    o.pon(I.TRONCOS, (26, 79), (40, 83), huella=((0, 0), (1, 0)))
    o.palmeral(8, 20, 30, 84, 12, 3, solo="a")
    o.palmeral(84, 60, 122, 86, 10, 4, solo="a")
    o.palmeral(30, 78, 60, 92, 5, 5, solo="a")
    o.palmeral(72, 78, 96, 92, 5, 6, solo="a")
    o.palma((50, 36), (82, 36), (46, 44), (86, 58), (60, 78), (74, 78), (58, 34), (76, 34))
    # ---- lo que hay por las calles
    o.puestos(I.PUESTO_FRUTA, (74, 74))
    o.puestos(I.PUESTO_FLORES, (58, 74))
    o.faroles((63, 66), (70, 66), (46, 52), (86, 52), (63, 80), (70, 80))
    o.carteles((62, 82), (64, 35), (95, 42), (46, 65))
    o.bancos((58, 64), (76, 66))
    o.prado((42, 30, 58, 42), (76, 26, 90, 40), (48, 74, 62, 82), (70, 74, 88, 82), dens=.18)
    return o.fin()


CARTELES = (
    (62, 82, "Isla Nenúfar. Quien cruce la valla pelea, trabaja o se vuelve a casa."),
    (64, 35, "Palacio. Se entra con la cabeza alta y los pies limpios."),
    (95, 42, "Arena de combate. Entrenamiento a todas horas."),
    (46, 65, "Casa de cuidados. Pasa sin llamar."),
)

GENTE = """
kuja_guard 62 78 der | Guardia: La valla es para que no entren líos. ¿Tú eres un lío?
marguerite 72 70 izq | Marguerite: Hago flechas con ramas de la selva. Las rectas son un tesoro.
sweet_pea 58 77 der quieto | Sweet Pea: ¡Flores frescas! Y si tienes hambre, también se comen.
aphelandra 76 77 izq quieto | Aphelandra: Desde aquí arriba veo todos los puestos. Y los precios.
gloriosa 86 66 abajo | Gloriosa: He dado tres vueltas al mundo y el mejor banco sigue siendo este.
kikyo 99 30 abajo quieto | Kikyo: En la arena no hay rangos. Hay golpes.
sandersonia 57 30 der quieto | Sandersonia: Nadie sube al palacio sin pasar por mí.
marigold 75 31 izq quieto | Marigold: Mi hermana y yo guardamos la escalinata. Siempre.
bacura 30 46 der quieto | La pantera te mira sin pestañear.
momonga 120 50 izq quieto | Momonga: Traigo una carta sellada. Y mucha paciencia.
salome 62 36 der quieto | La serpiente ladea la cabeza y te saluda.
"""

INTERIORES = {
    "palacio": ("santuario", """
hancock | Hancock: Mírame bien. Es lo último que verás de pie.
"""),
    "cuidados": ("botiquin", """
enfermera_nv cura | Curandera: Ungüento de hojas y a dormir. Mañana, como nuevos.
sweet_pea | Sweet Pea: Vengo a por vendas. Otra vez la pantera.
"""),
    "anciana": ("casa", """
gloriosa | Gloriosa: Los mapas de esa pared tienen más años que yo. Y ya es decir.
salome | La serpiente duerme enroscada junto a la estufa.
"""),
}

LUCHA = """
hancock | HANCOCK | 80 | magico 118 | haki lucha
sandersonia | SANDERSON. | 80 | rapido 98 | veneno lucha
sandersonia_h | SANDERSON. | 78 | rapido 108 | veneno lucha | sandersonia
marigold | MARIGOLD | 80 | fuerte 98 | fuego lucha
marigold_h | MARIGOLD | 78 | fuerte 108 | fuego veneno | marigold
marguerite | MARGUERITE | 74 | rapido 92 | planta lucha
momonga | MOMONGA | 80 | fuerte 100 | acero lucha
bacura | BACURA | 64 | rapido 88 | normal
sweet_pea | SWEET PEA | 74 | normal 82 | lucha
aphelandra | APHELANDRA | 80 | tanque 82 | lucha
kikyo | KIKYO | 74 | normal 90 | lucha planta
kuja_guard | GUERRERA | 72 | normal 78 | lucha
"""

PELEAS = """
hancock | Hancock: ¿Cruzar mi mar? Antes, arrodíllate. O gana. | Hancock: Te has ganado el paso... y mi curiosidad. | Hancock: Vuelve cuando sepas mirar al frente. | Hancock: La puerta del palacio está abierta. Solo para ti.
sandersonia | Sandersonia: ¿Al palacio? Primero baila conmigo. | Sandersonia: Ufff... Sube, anda. Te lo has ganado. | Sandersonia: Demasiado lento para esta isla. | Sandersonia: Mi hermana te espera arriba.
marigold | Marigold: La escalinata está caliente. Cuidado con los pies. | Marigold: ¡Qué golpe! Hacía años que no sudaba. | Marigold: Te falta sopa. Mucha sopa. | Marigold: Cuando quieras, repetimos.
marguerite | Marguerite: ¿Practicamos? Prometo apuntar al sombrero. | Marguerite: ¡Ni una en el blanco! Me has dejado sin flechas. | Marguerite: ¡Diana! Perdona por el sombrero. | Marguerite: Estoy tallando flechas nuevas.
kikyo | Kikyo: Pisas la arena: eso es un sí. | Kikyo: Buen combate. Mis guerreras tomarán nota. | Kikyo: Levántate. Aquí se aprende cayendo. | Kikyo: La arena está abierta para ti.
bacura | La pantera se agacha y enseña los dientes... | La pantera se sienta y ronronea. | La pantera bosteza y se aleja. | La pantera se deja rascar detrás de la oreja.
momonga | Momonga: Un pirata en el muelle. Qué pereza, y qué remedio. | Momonga: Diré que no te he visto. Por esta vez. | Momonga: Despejado el muelle. | Momonga: Sigo esperando respuesta a mi carta.
"""

FASES = {
    "sandersonia": [("sandersonia_h", "Sandersonia: ¡Ahora, con toda la piel!")],
    "marigold": [("marigold_h", "Marigold: ¡Ahora sí que quemo!")],
}
SALVAJES = ("kuja_guard", "sweet_pea", "aphelandra")

RECUERDOS = [("prado", [("luffy", 92, 178, 2, 12), ("gloriosa", 170, 178, 3, 8)], "La rama torcida", [
    "Quise aprender a tirar con arco. Partí once ramas y un sombrero de paja de repuesto.",
    "Gloriosa: La rama torcida también sirve. Solo hay que apuntar de otra manera."])]
