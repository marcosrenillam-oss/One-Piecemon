"""Arco 37: Isla Merengue, de diseño propio. Un puñado de islotes unidos por puentes alrededor de una isla
grande, con el castillo arriba del todo sobre un manto blanco como el azúcar."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "merengue", "Isla Merengue", (9, 46)
MUSICA, FONDO = "SEQ_GS_C_YAMABUKI", "GENERAL"
JEFES = "bigmom | Big Mom | Big Mom"
BARCOS = [("bezan", 30, 90, ["Un barco con forma de tarta.", "Alguien se ha comido el ancla."])]


def plano(I):
    o = Obra(I)
    p = o.p
    o.mancha(64, 46, 35, 33, "a", 31, 0.05)
    o.mancha(64, 46, 32, 30, ".", 31, 0.05)
    for cx, cz, rx, rz, s in ((17, 24, 13, 11, 3), (17, 66, 13, 14, 4), (110, 22, 14, 12, 5), (111, 68, 13, 13, 6)):
        o.mancha(cx, cz, rx, rz, "a", s, 0.05)
        o.mancha(cx, cz, rx - 2, rz - 2, ".", s, 0.05)
    # ---- el manto de azúcar y el castillo
    o.mancha(64, 27, 24, 12, "n", 8, 0.06)
    o.mancha(64, 27, 11, 9, "#", 9, 0.02)
    o.grande(I.CASTILLO, 64, 23, (57, 15, 72, 27), "castillo", (63, 27))
    o.pinar((42, 20, 52, 34), (76, 20, 88, 34), dens=.45)
    o.pon(I.ESTATUA_BLANCA, (56, 30), (71, 30))
    o.pon(I.ANTORCHA, (60, 30), (67, 30), (60, 36), (67, 36))
    o.caja(61, 34, 67, 46, "#")
    # ---- la villa de tejas rosas
    o.mancha(64, 54, 23, 13, "#", 10, 0.03)
    o.fuente(64, 54)
    for x, k, nombre in ((48, 49, "pasteleria"), (56, 46, None), (73, 46, None), (82, 49, "posada"),
                         (47, 59, None), (56, 65, "confiteria"), (74, 65, None), (83, 59, None)):
        p.casa(I.CASA_TEJA_ROSA, x, k, nombre)
    o.puestos(I.PUESTO_FLORES, (56, 54))
    o.puestos(I.PUESTO_FRUTA, (73, 54))
    o.bancos((59, 59), (69, 59))
    o.pon(I.MACETA, (52, 50), (77, 50), (52, 60), (78, 60), (60, 47), (68, 47))
    o.faroles((60, 50), (68, 50), (61, 64), (68, 64))
    # ---- puentes y caminos
    o.senda([(62, 40), (34, 26), (20, 26)], ":", 3, solo=".,fFan")
    o.caja(27, 25, 40, 28, "=", solo="~")
    o.senda([(44, 56), (20, 62)], ":", 3, solo=".,fFa")
    o.caja(27, 58, 36, 62, "=", solo="~")
    o.senda([(66, 40), (96, 26), (108, 24)], ":", 3, solo=".,fFan")
    o.caja(90, 25, 100, 28, "=", solo="~")
    o.senda([(84, 58), (108, 66)], ":", 3, solo=".,fFa")
    o.caja(92, 59, 102, 64, "=", solo="~")
    o.caja(62, 66, 67, 78, "#", solo=".,fFa")
    o.muelle(62, 76, 67, 95)
    # ---- los islotes: el bosque, el cerro del cacao, la base de acero y el jardín del té
    o.bosques((8, 17, 27, 24), (8, 29, 27, 34))
    o.hierba((9, 24, 16, 28))
    o.mancha(13, 73, 9, 6, "M", 5, 0.06, solo=".,fF")
    p.casa(I.CHOZA, 16, 60, "chocolateria")
    o.mancha(111, 22, 11, 8, "#", 4, 0.02)
    o.grande(I.NAVE_AZUL, 111, 20, (106, 16, 117, 22))
    o.pon(I.ANTORCHA, (104, 24), (118, 24))
    o.pon(I.TRONCOS, (106, 28), (115, 28), huella=((0, 0), (1, 0)))
    o.mancha(112, 70, 7, 5, "a", 4, 0.03, solo=".,fF")
    o.bancos((109, 69), (115, 69))
    p.casa(I.CASA_TEJA_ROSA, 112, 63)
    o.pon(I.MACETA, (106, 65), (117, 65), (106, 74), (118, 74))
    # ---- verde por lo demás
    o.bosques((36, 38, 46, 46), (84, 36, 94, 48), (38, 64, 48, 72), (78, 68, 90, 74))
    o.hierba((72, 70, 78, 75), (50, 70, 58, 75), (102, 72, 107, 78))
    o.palma((40, 74), (88, 72), (100, 78), (122, 62), (8, 60), (104, 34), (28, 72))
    o.carteles((60, 74), (59, 38), (42, 58), (102, 24), (30, 23))
    o.prado((6, 8, 124, 84), dens=.4)
    return o.fin()


CARTELES = (
    (60, 74, "Isla Merengue. No chupe las fachadas."),
    (59, 38, "Castillo. La merienda es a las cuatro. La puntualidad, sagrada."),
    (42, 58, "Al cerro del cacao. Baja solo cuando hace calor."),
    (102, 24, "Propiedad privada. Uniforme obligatorio."),
    (30, 23, "Bosque. Los árboles no hablan. Hable usted primero."),
)

GENTE = """
pudding 51 53 der | Pudding: ¿Chocolate? Lleva canela, paciencia y un secreto.
chiffon 76 56 izq quieto | Chiffon: He hecho de más. Siempre hago de más a propósito.
pound 72 61 izq | Pound: ¡Qué olor! Huele a cuando mis hijas eran así de pequeñas.
tarta_h 61 52 abajo | Tarta: No me mires con esa cara. ¡Con esa cara de hambre!
vela_h 69 51 abajo | Vela: Me apago a las diez. Me encienden a las ocho.
cocinero_h 56 51 der | Cocinero: ¡Más nata! ¡Siempre más nata!
zeus_h 68 42 abajo | Zeus: Soy una nube. Si te portas bien, no lluevo.
prometeo 59 42 abajo quieto | Prometeo: Yo tuesto el merengue. Un segundo de más y adiós.
opera 46 61 der | Opera: Me toca vigilar la despensa. Falta nata. No miréis mi bigote.
compote 79 62 izq quieto | Compote: La macedonia se corta en cubos. ¡En cubos, he dicho!
galette 112 72 abajo quieto | Galette: El té se toma sentada. Y en silencio. Gracias.
snack 104 64 der quieto | Snack: Perdí una vez. Ya está. Hablemos de galletas.
flampe 66 32 abajo | Flampe: ¡Mi hermano mayor es perfecto! ¡Perfecto!
amande 50 62 arriba quieto | Amande: Despacito se corta mejor.
jinbe 66 78 arriba quieto | Jinbe: El mar de aquí sabe dulce. No te fíes del mar dulce.
"""

INTERIORES = {
    "castillo": ("teatro", """
montdor | Mont-d'Or: Un libro tragó una vez a su lector. Cierra siempre la tapa.
brulee | Brûlée: Espejito, espejito... ¡no me contestes tú!
"""),
    "pasteleria": ("cafe", """
cocinero_h | Pastelero: El hojaldre tiene setecientas capas. Las conté ayer.
sanji_32 | Sanji: Una cocina sin fuego lento no es una cocina.
"""),
    "posada": ("posada", """
chiffon cura | Chiffon: Duerme. Mañana hay bizcocho, y el bizcocho lo cura todo.
"""),
    "confiteria": ("casa", """
tarta_h | Tarta: Aquí vivo yo. En la nevera, hace fresquito.
"""),
    "chocolateria": ("choza", """
pudding | Pudding: Este es mi rincón. El chocolate se templa cantando bajito.
"""),
}

LUCHA = """
bigmom | BIG MOM | 94 | tanque 152 | haki fuego
katakuri | KATAKURI | 84 | fuerte 138 | haki lucha
katakuri_m | KATAKURI | 88 | fuerte 146 | haki normal | katakuri
cracker | CRACKER | 80 | tanque 124 | tierra haki
galleta | GALLETA | 84 | tanque 104 | tierra acero | biscuit_soldier
smoothie | SMOOTHIE | 82 | fuerte 122 | mar acero
smoothie_g | SMOOTHIE | 94 | fuerte 130 | mar acero | smoothie
perospero | PEROSPERO | 88 | magico 122 | normal veneno
oven | OVEN | 86 | fuerte 122 | fuego
daifuku | DAIFUKU | 84 | fuerte 120 | tierra sombra
tamago | TAMAGO | 84 | rapido 104 | acero normal
tamago_g | TAMAGO | 90 | rapido 116 | cielo normal | tamago
judge | JUDGE | 88 | fuerte 126 | rayo acero
reiju | REIJU | 76 | magico 120 | veneno
ichiji | ICHIJI | 78 | rapido 120 | rayo fuego
niji | NIJI | 78 | rapido 120 | rayo
yonji | YONJI | 80 | fuerte 118 | acero
bege_37 | BEGE | 78 | tanque 116 | acero tierra | bege
bege_f | BEGE | 92 | tanque 128 | acero tierra | bege
"""

PELEAS = """
bigmom | Big Mom: ¡Mamamama! ¿Traes postre o eres el postre? | Big Mom: ¡Aún tengo hambre! ¡Hambre, he dicho! | Big Mom: Delicioso. | Big Mom: Chist. Estoy soñando con buñuelos.
katakuri | Katakuri: He visto lo que vas a hacer. Hazlo igualmente. | Katakuri: Eso... no lo vi venir. | Katakuri: Todavía no. Pero vas a volver más fuerte. | Katakuri: Nadie me mira cuando meriendo. Nadie.
cracker | Cracker: ¡Mil galletas! ¿Tienes sitio? | Cracker: ¡Te las has comido todas! | Cracker: Hasta la última miga. | Cracker: Vuelvo a amasar.
smoothie | Smoothie: Se puede exprimir todo. Todo. | Smoothie: Vaya. Salió la pepita. | Smoothie: Con hielo, por favor. | Smoothie: Hoy toca de limón.
perospero | Perospero: Perorin. Esta escalera se lame. Digo, se sube. | Perospero: ¡Me has dejado el palo! | Perospero: Pegajoso, ¿verdad? | Perospero: Un caramelo para el camino.
oven | Oven: ¡Doscientos grados arriba y abajo! | Oven: ¡Me he enfriado! | Oven: Bien tostado. | Oven: No abras la puerta, que se baja el bizcocho.
daifuku | Daifuku: Froto la tetera y sale mi amigo. | Daifuku: Mi amigo dice que se va. | Daifuku: Deseo concedido. El mío. | Daifuku: Era la tetera de las visitas.
tamago | Tamago: Bon soir. El té está a su temperatura, le. | Tamago: Crac, le. | Tamago: Modales, modales, le. | Tamago: Primero el té, luego la leche, le.
judge | Judge: Un ejército no discute. Obedece. | Judge: ...Interesante. | Judge: Previsible. | Judge: Vete. Estoy ocupado.
reiju | Reiju: No te muevas mucho. El rosa pica. | Reiju: Bonita manera de ganar. | Reiju: Te avisé. | Reiju: Cuida de mi hermano el cocinero.
ichiji | Ichiji: Rojo. Siempre voy primero. | Ichiji: Segundo. Qué raro. | Ichiji: Primero. | Ichiji: No tengo nada que añadir.
niji | Niji: Ni pestañees. | Niji: ¿Has pestañeado tú? ¡Yo sí! | Niji: Azul relámpago. | Niji: La sopa estaba fría.
yonji | Yonji: Cuatro. Me llaman el cuarto, pero pego como cinco. | Yonji: Pego como tres. | Yonji: ¡Cinco! | Yonji: Se me ha atascado el guante.
bege_37 | Bege: Mi familia vive dentro de mí. Límpiate los pies. | Bege: ¡Han roto una ventana! | Bege: Puertas cerradas. | Bege: Mi hijo ha dicho papá.
"""
GENTE += """
bigmom 63 29 abajo quieto | Big Mom: ¡Huelo a invitado!
katakuri 63 38 abajo quieto | Katakuri: Por esta escalera se pasa de uno en uno.
cracker 20 32 arriba quieto | Cracker: Este bosque cruje. Son mis galletas.
smoothie 74 60 abajo quieto | Smoothie: ¿Zumo? Hay de lo que quieras.
perospero 42 40 abajo quieto | Perospero: Perorin. He hecho la barandilla de caramelo.
oven 86 62 abajo quieto | Oven: Se admite pan, pizza y piratas.
daifuku 54 60 abajo quieto | Daifuku: Mira qué tetera. No la toques.
tamago 62 68 abajo quieto | Tamago: Las visitas, por la izquierda, le.
judge 110 25 abajo quieto | Judge: Terreno militar.
reiju 116 26 izq quieto | Reiju: ¿Te has perdido o te has escapado?
ichiji 105 26 der quieto | Ichiji: Firmes.
bege_37 114 74 arriba quieto | Bege: Negocios. Sin micrófonos, sin tartas.
"""
PELEAS = "\n".join(l for l in PELEAS.splitlines()
                   if l.split(" |")[0].strip() in {g.split()[0] for g in GENTE.splitlines() if g.strip()})
_usados = {"bigmom", "katakuri_m", "galleta", "smoothie_g", "tamago_g", "bege_f"} | {
    l.split(" |")[0].strip() for l in PELEAS.splitlines()}
LUCHA = "\n".join(l for l in LUCHA.splitlines() if l.split(" |")[0].strip() in _usados)

FASES = {"katakuri": [("katakuri_m", "Katakuri: Entonces, en serio. Sin bufanda que valga.")],
         "smoothie": [("smoothie_g", "Smoothie: Me lo he bebido todo. He crecido un poco.")],
         "tamago": [("tamago_g", "Tamago: ¡Crac! ¡Quiquiriquí, le!")],
         "bege_37": [("bege_f", "Bege: ¡Todos dentro! ¡Arriba el puente levadizo!")]}
SALVAJES = ("galleta",)

RECUERDOS = [("cocina", [("luffy", 92, 178, 2, 12), ("sanji_32", 172, 178, 2, 0)], "La primera tarta", [
    "Una vez intenté hacer una tarta yo solo. Salió plana, negra y crujía.",
    "Sanji: Me la comí entera. La comida no se tira. Aún me duele una muela."])]
