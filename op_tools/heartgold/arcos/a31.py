"""Arco 31: Isla Dosvientos, de diseño propio. A poniente, la selva donde se entrena: ruinas, un claro con
dianas y las bestias gigantes. A levante, una ciudad amurallada en lo alto y el desguace a sus pies."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "dosvientos", "Isla Dosvientos", (40, 38)
MUSICA, FONDO = "SEQ_GS_D_IWAYAMA", "FOREST"
JEFES = "rayleigh_e | Rayleigh | Rayleigh"
BARCOS = [("pesquero", 92, 92, ["La barca del desguace.", "Flota de milagro."])]


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(98, 30, 29, 26, semilla=33, playa=3, onda=0.03)
    o.isla(98, 72, 24, 18, semilla=35, playa=3, onda=0.03)
    o.isla(64, 48, 59, 42, semilla=31, playa=3, onda=0.06)
    o.mancha(98, 30, 26, 23, ".", 33, 0.03)
    o.mancha(98, 72, 21, 15, ".", 35, 0.03)
    # ---- la sierra del norte y el río que parte la isla en dos
    o.caja(8, 6, 58, 20, "M", solo=".")
    o.mancha(18, 26, 10, 7, "M", 3, 0.04, solo=".")
    o.senda([(66, 4), (66, 30), (62, 40), (62, 58), (66, 70), (66, 89)], "~", 4, solo=".aM")
    for z in (34, 66):
        o.caja(58, z, 72, z + 3, "=")
    # ---- muelle y camino principal
    o.muelle(34, 82, 38, 95)
    o.senda([(36, 82), (36, 68), (74, 67), (84, 67), (84, 58), (96, 58), (96, 40)], ":", 3)
    o.senda([(36, 68), (36, 35), (74, 35), (84, 35)], ":", 3)
    o.senda([(36, 56), (20, 56), (20, 44), (26, 36), (36, 36)], ":", 3)
    # ---- el campamento del árbol, en el centro de la selva
    o.mancha(36, 46, 9, 6, ":", 4, 0.03)
    p.casa(I.CHOZA, 36, 42, "campamento")
    o.pon(I.TRONCOS, (41, 47), huella=((0, 0), (1, 0)))
    o.pon(I.TOCON, (31, 47), (33, 49))
    o.pon(I.ANTORCHA, (29, 43), (43, 43))
    # ---- el claro de entrenamiento, vallado
    o.caja(44, 54, 58, 64, "v")
    o.caja(45, 55, 57, 63, "a")
    o.caja(44, 58, 45, 61, "a")
    o.senda([(36, 59), (46, 59)], ":", 3)
    o.pon(I.TOCON, (48, 56), (51, 56), (54, 56))
    # ---- ruinas antiguas y el claro de las bestias
    o.mancha(18, 40, 7, 5, "#", 6, 0.05)
    o.pon(I.RUINA_1, (14, 38))
    o.pon(I.RUINA_2, (22, 38))
    o.pon(I.ROCA_GRIS, (13, 42), (23, 42))
    o.mancha(48, 26, 9, 5, "a", 8, 0.06)
    o.senda([(40, 35), (44, 28)], ":", 3)
    o.pon(I.ROCA_PARDA, (41, 24), (55, 25))
    # ---- la ciudad amurallada, sobre la meseta
    o.caja(74, 4, 124, 50, "M", solo=".")
    o.caja(77, 11, 116, 47, "#", solo="M.a")
    o.caja(94, 46, 99, 52, "#")
    o.caja(74, 34, 78, 37, "#")
    o.grande(I.VILLA_VERDE, 97, 17, (90, 9, 103, 20))
    o.caja(88, 20, 106, 23, "#")
    o.fuente(97, 29)
    o.pon(I.ESTATUA_BLANCA, (92, 24), (101, 24))
    casas = ((81, 16, "sala"), (88, 28, None), (81, 28, None), (81, 42, "taberna"), (88, 42, None),
             (107, 28, None), (113, 28, None), (107, 42, None), (113, 42, "botica"), (111, 16, None))
    for k, (x, z, nombre) in enumerate(casas):
        p.casa((I.CASA_BLANCA, I.CASA_TEJA_ROJA)[k % 2], x, z, nombre)
    o.pon(I.MACETA, (84, 31), (104, 31), (84, 45), (104, 45), (93, 37), (100, 37))
    o.puestos(I.PUESTO_FLORES, (91, 35))
    o.puestos(I.PUESTO_FRUTA, (103, 35))
    o.bancos((94, 33), (99, 33))
    # ---- el desguace, entre vallas
    o.caja(84, 64, 114, 82, ":")
    for r in ((88, 63, 114, 64), (113, 64, 114, 82), (84, 82, 114, 83)):
        o.caja(*r, "v")
    o.pon(I.TRONCOS, (90, 67), (97, 70), (104, 66), (108, 74), (92, 78), (101, 79), huella=((0, 0), (1, 0)))
    o.pon(I.ROCA_GRIS, (94, 67), (88, 74), (99, 75), (110, 69), (106, 80))
    p.casa(I.CHOZA, 108, 70, "desguace")
    # ---- selva, prados y hierba alta
    o.palma((30, 84), (44, 84), (52, 86), (24, 80))
    o.pon(I.FAROL, (33, 81), (40, 81), (93, 53), (100, 53), (78, 33), (78, 38))
    o.carteles((40, 72), (34, 64), (92, 55), (86, 66), (76, 33))
    o.hierba((22, 60, 32, 70), (46, 40, 56, 50), (12, 48, 18, 58), (50, 70, 60, 78), (100, 56, 112, 61))
    o.bosques((8, 46, 34, 80), (40, 36, 58, 56), (38, 62, 62, 84), (70, 54, 82, 62), (70, 72, 82, 86), (20, 22, 34, 34))
    o.prado((68, 52, 92, 64), (100, 52, 118, 64), (24, 66, 60, 82), dens=.2)
    return o.fin()


CARTELES = (
    (40, 72, "Isla Dosvientos. A un lado, la selva. Al otro, la ciudad."),
    (34, 64, "Claro de entrenamiento a la derecha. Devuelvan las dianas."),
    (92, 55, "Ciudad Alta. Se entra por la puerta, no por la muralla."),
    (86, 66, "Desguace. Lo que tiras, aquí es un tesoro."),
    (76, 33, "Puente viejo. La selva empieza donde acaba la baranda."),
)

GENTE = """
rayleigh_e 48 60 arriba quieto | Rayleigh: El músculo se cansa. La cabeza, si la entrenas, no.
gorila_ru 48 27 abajo quieto | (Un gorila enorme se golpea el pecho. Es su manera de dar los buenos días.)
leon_ru 30 51 der quieto | (El león gigante bosteza. Tiene más dientes que sueño.)
elefante_ru 19 46 abajo quieto | (El elefante te mira desde muy arriba. Parece que está pensando.)
jinbe 30 76 arriba quieto | Jinbe: El agua y tú tenéis que llevaros bien. Empieza por respetarla.
dadan_l 40 50 izq | Dadan: ¡Aquí se friega antes de comer! ¡Y también después!
shachi 35 86 der quieto | Shachi: El capitán ha bajado a por vendas. Nosotros, a por sol.
penguin 35 88 arriba | Penguin: Un submarino es cómodo. Hasta que alguien cena judías.
bepo 22 77 der quieto | Bepo: Perdón por ocupar tanta playa.
guardia_goa 93 50 der quieto | Guardia: Ciudad Alta. Límpiese los zapatos, por favor.
guardia_goa 100 50 izq quieto | Guardia: Mi casco pesa más que mi sueldo.
noble_goa 95 26 der | Noble: Esta fuente vale más que tu barco. Creo. No sé cuánto vale un barco.
aldeana_b 88 37 abajo | Vecina: Las flores de la selva huelen mejor. Pero no se lo digas a nadie.
aldeano_a 105 38 izq | Vecino: De noche se oyen rugidos desde el puente. Duermo con tapones.
refugiado 96 73 abajo | Chatarrero: Ayer encontré media brújula. Solo señala medio norte.
bandido_g 90 70 der quieto | Bandido: Esto que ves no es basura: es un negocio sin ordenar.
bluejam 103 77 abajo quieto | Bluejam: El desguace es mío. El humo también.
porchemy 99 67 izq quieto | Porchemy: ¿Buscas tornillos o buscas problemas?
dragon_d 69 55 abajo quieto | Dragon: El viento cambia de lado cuando menos lo esperan.
makino 86 46 der | Makino: He venido a ver la ciudad. La limonada de aquí es peor que la mía.
"""

INTERIORES = {
    "campamento": ("choza", """
aldeana_a cura | Curandera: Siéntate. Aquí curo arañazos de gato. De gato de tres metros.
"""),
    "sala": ("casa", """
noble_goa | Noble: No toques nada. Yo tampoco puedo.
stelly | Niño: Cuando sea mayor mandaré mucho. Aún no sé a quién.
"""),
    "taberna": ("taberna", """
tabernero_w | Tabernero: Sirvo a los de arriba y a los de abajo. El vaso es el mismo.
pirata_c | Pirata: Dicen que en la selva hay un viejo que oye latir una hormiga.
"""),
    "botica": ("botiquin", """
enfermera_nv cura | Boticaria: Mordisco, zarpazo o pisotón. Dime cuál y te doy la pomada.
"""),
    "desguace": ("almacen", """
refugiado | Chatarrero: Todo lo roto fue nuevo una vez. Dale otra oportunidad.
"""),
}

LUCHA = """
rayleigh_e | RAYLEIGH | 80 | fuerte 132 | haki acero | 31:rayleigh
bluejam | BLUEJAM | 84 | tanque 108 | fuego lucha
porchemy | PORCHEMY | 84 | fuerte 104 | acero lucha
dadan_l | DADAN | 80 | tanque 104 | lucha | dadan
gorila_ru | GORILA | 92 | fuerte 104 | lucha | rusukaina_gorilla
leon_ru | GRAN LEÓN | 84 | rapido 104 | normal | rusukaina_lion
elefante_ru | ELEFANTE | 94 | tanque 106 | tierra | rusukaina_elephant
guardia_goa | GUARDIA | 74 | normal 92 | acero | goa_guard
bandido_g | BANDIDO | 74 | fuerte 90 | normal | bluejam_pirate
"""

PELEAS = """
rayleigh_e | Rayleigh: Cierra los ojos. Ahora esquívame. | Rayleigh: Ya no miras: escuchas. No me queda nada que enseñarte aquí. | Rayleigh: Otra vez. Y respira. | Rayleigh: El mar de delante es más hondo. Tú también.
bluejam | Bluejam: ¿Vienes a robarme la chatarra? ¡Prueba! | Bluejam: ¡Mi hoguera! ¡La has apagado! | Bluejam: ¡Al montón contigo! | Bluejam: Llévate un tornillo y déjame en paz.
porchemy | Porchemy: Te cobro entrada. En puñetazos. | Porchemy: Vale, vale. Hoy es gratis. | Porchemy: Vuelve cuando tengas cambio. | Porchemy: Jefe, este pasa sin pagar.
dadan_l | Dadan: ¡Nadie come sin sudar antes! | Dadan: ¡Anda, sírvete doble! | Dadan: ¡A fregar! | Dadan: No estoy llorando. Es la cebolla.
gorila_ru | (El gorila arranca un tronco. Quiere jugar.) | (El gorila te ofrece un plátano.) | (El gorila hace un baile de victoria.) | (El gorila te saluda con dos dedos.)
leon_ru | (El león se levanta. Es mucho más grande de pie.) | (El león se tumba panza arriba.) | (El león te lame la cara.) | (El león ronronea. Tiemblan los árboles.)
elefante_ru | (El elefante levanta una pata con toda la calma del mundo.) | (El elefante te ducha con la trompa.) | (El elefante te aparta con cuidado.) | (El elefante se abanica con las orejas.)
"""
SALVAJES = ("gorila_ru", "leon_ru", "bandido_g", "elefante_ru")

RECUERDOS = [("prado", [("luffy_nino", 84, 178, 2, 0), ("ace_nino", 128, 178, 2, 0), ("sabo_nino", 172, 178, 2, 0)],
              "El castillo de ramas", [
    "De pequeños levantamos un castillo con ramas. Duró una tarde y un estornudo.",
    "Al día siguiente lo hicimos más alto. Nadie volvió a estornudar."])]
