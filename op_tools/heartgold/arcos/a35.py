"""Arco 35: Isla Castañuela, de diseño propio. Una ciudad de tejas rojas con su plaza redonda, un castillo
sobre la roca, un anfiteatro excavado en la montaña y, al otro lado del canal, el bosque de las chozas."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "castanuela", "Isla Castañuela", (32, 46)
MUSICA, FONDO = "SEQ_GS_C_KOGANE", "CITY"
JEFES = "doflamingo_35 | Doflamingo | Doflamingo"
BARCOS = [("sabagashira", 18, 82, ["Un barco de gladiadores.", "Huele a linimento."])]
FONDOS = {"vestuario": "BATTLE_CASTLE"}


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(64, 48, 57, 42, semilla=52, playa=3, onda=0.06)
    # ---- el castillo, sobre la roca del norte
    o.mancha(50, 19, 26, 12, "M", 5, 0.05)
    o.mancha(50, 22, 14, 9, "#", 6, 0.03)
    o.caja(45, 28, 52, 46, "#")
    o.grande(I.CASTILLO, 49, 20, (42, 12, 57, 24), "castillo", (48, 24))
    o.pon(I.ESTATUA_BLANCA, (43, 27), (54, 27), (44, 33), (52, 33))
    # ---- el anfiteatro: un hoyo redondo en la montaña
    o.mancha(93, 26, 17, 13, "M", 8, 0.04)
    o.mancha(93, 27, 12, 8.5, "#", 9, 0.01)
    o.mancha(93, 27, 9.5, 6.5, "a", 9, 0.01)
    o.caja(91, 34, 96, 46, "#")
    o.pon(I.ANTORCHA, (84, 23), (102, 23), (84, 31), (102, 31), (89, 41), (97, 41))
    o.pon(I.ESTATUA, (88, 20), (98, 20))
    # ---- el canal y el bosque del sureste
    o.senda([(78, 94), (84, 72), (102, 58), (126, 54)], "~", 6, solo=".a,fFM")
    # ---- la ciudad
    o.mancha(48, 60, 30, 17, "#", 7, 0.03)
    o.senda([(72, 50), (94, 46)], "#", 4, solo=".a,fF")
    o.senda([(94, 46), (94, 70)], "#", 4, solo=".a,fF")
    o.caja(92, 50, 97, 74, "=", solo="~")
    o.fuente(48, 60)
    for x, k, modelo, nombre in ((28, 53, I.CASA_TEJA_ROJA, "posada"), (36, 50, I.CASA_TEJA_ROSA, None),
                                 (62, 50, I.CASA_TEJA_ROSA, "cantina"), (70, 54, I.CASA_TEJA_ROJA, None),
                                 (26, 64, I.CASA_TEJA_ROSA, None), (34, 72, I.CASA_TEJA_ROJA, "jugueteria"),
                                 (60, 72, I.CASA_TEJA_ROJA, None), (70, 66, I.CASA_TEJA_ROSA, "vestuario")):
        p.casa(modelo, x, k, nombre)
    o.puestos(I.PUESTO_FRUTA, (40, 56))
    o.puestos(I.PUESTO_FLORES, (57, 56))
    o.bancos((42, 66), (54, 66))
    o.pon(I.MACETA, (44, 48), (53, 48), (44, 72), (53, 72), (31, 56), (66, 58))
    o.faroles((43, 52), (54, 52), (43, 70), (54, 70), (80, 50), (88, 50))
    o.caja(46, 74, 51, 84, "#")
    o.muelle(46, 84, 51, 95)
    # ---- el campo de flores, a poniente, y el almacén de levante
    o.prado((10, 34, 30, 48), dens=.85)
    o.senda([(24, 58), (18, 52), (18, 42)], ":", 2, solo=".,fFa")
    o.grande(I.NAVE_AZUL, 113, 40, (108, 36, 119, 42))
    o.caja(104, 42, 121, 49, "#", solo=".a,fF")
    o.senda([(97, 46), (106, 46)], "#", 3, solo=".a,fF")
    o.pon(I.TRONCOS, (107, 47), (117, 47), huella=((0, 0), (1, 0)))
    # ---- las chozas del bosque
    o.mancha(104, 72, 11, 6, ":", 4, 0.06, solo=".a,fF")
    o.senda([(94, 74), (94, 77), (104, 77)], ":", 4, solo=".a,fF~")
    for x, k, nombre in ((99, 68, None), (106, 67, "choza"), (112, 71, None)):
        p.casa(I.CHOZA, x, k, nombre)
    o.pon(I.TOCON, (109, 76), (115, 75))
    o.bosques((86, 74, 96, 86), (98, 78, 112, 86), (112, 60, 122, 70), (76, 76, 78, 90), (22, 76, 42, 84),
              (56, 78, 72, 86), (104, 50, 120, 54), (20, 26, 30, 34), (70, 36, 82, 46))
    o.hierba((88, 68, 92, 72), (100, 62, 110, 65), (62, 38, 70, 44), (30, 36, 42, 44))
    o.carteles((52, 82), (54, 44), (89, 44), (90, 56), (22, 50))
    o.prado((8, 8, 122, 92), dens=.12)
    return o.fin()


CARTELES = (
    (52, 82, "Isla Castañuela. Prohibido ir triste los domingos."),
    (54, 44, "Castillo. Llame tres veces y corra."),
    (89, 44, "Anfiteatro. Hoy: combates. Mañana: más combates."),
    (90, 56, "Puente al bosque. Mire dónde pisa: hay gente bajita."),
    (22, 50, "Campo de flores. Se mira, se huele y no se come."),
)

GENTE = """
vecina_d 46 64 der | Vecina: Aquí bailamos hasta con la escoba. Sobre todo con la escoba.
vecino_d 58 62 izq | Vecino: El pan sale a las seis y el panadero a las siete.
abuelo_d 41 68 der quieto | Abuelo: Yo fui gladiador. Gané una vez. El otro no vino.
nino_d 52 56 abajo | Niño: ¡He pintado de azul el caballo del castillo! Era de piedra.
vecina_e 30 60 der | Vecina: Riego las macetas de la vecina. Ella riega las mías.
mercader_d 42 58 der quieto | Vendedor: ¡Sandías! ¡Tan gordas que ruedan solas!
lucy 86 48 der quieto | Gladiador con casco: No soy nadie conocido. De verdad. ¿Tienes carne?
bartolomeo 86 51 arriba quieto | Bartolomeo: ¡¡Eres tú!! Espera, que me doy la vuelta. ¡No puedo mirarte!
rebecca 98 30 izq quieto | Rebecca: En la arena lo mejor es que no te toquen. Parece fácil dicho así.
soldadito 36 66 der | Soldadito: Un, dos. Un... Solo tengo una pierna. Un.
sugar 22 44 abajo quieto | Sugar: ¿Una uva? No son para ti.
violet 46 30 der quieto | Violet: Te he visto venir desde muy lejos. Literalmente.
riku 51 31 izq quieto | Riku: Una ciudad se gobierna escuchando. Y madrugando.
elizabello 84 47 abajo quieto | Elizabello: Necesito una hora para preparar el puñetazo. ¿Esperas?
trebol 39 30 der quieto | Trebol: ¿Me acerco mucho? ¿Así? ¿Y así?
"""

INTERIORES = {
    "castillo": ("santuario", """
doflamingo_35 | Doflamingo: Fufufu. Cuidado con los hilos sueltos.
"""),
    "posada": ("posada", """
vecina_e cura | Posadera: Cama blanda, sopa caliente y nada de preguntas.
"""),
    "cantina": ("taberna", """
mercader_d | Tabernero: La casa invita a la primera aceituna.
gladiador_b | Gladiador: Hoy libro. Mañana me pegan.
"""),
    "jugueteria": ("casa", """
abuelo_d | Juguetero: Cada juguete lleva un nombre debajo del pie. Por si se pierde.
nino_d | Niño: El mío se llama Ramón y es un dragón.
"""),
    "vestuario": ("literas", """
gladiador_a | Gladiador: El casco pesa más que yo.
gladiador_c | Gladiador: No encuentro mi sandalia izquierda. Y sin ella no salgo.
"""),
    "choza": ("choza", """
robin_32 | Robin: Aquí todo es pequeño y está en su sitio. Qué envidia.
"""),
}

LUCHA = """
doflamingo_35 | DOFLAMINGO | 88 | magico 142 | sombra haki | doflamingo
trebol | TREBOL | 86 | tanque 124 | veneno sombra
diamante | DIAMANTE | 88 | rapido 124 | acero cielo
pica | PICA | 88 | tanque 126 | tierra acero
pica_p | PICA | 92 | tanque 134 | tierra | pica
laog | LAO G | 78 | rapido 112 | lucha
laog_f | LAO G | 90 | fuerte 124 | lucha | laog
gladius | GLADIUS | 82 | magico 116 | fuego sombra
senor_pink | SR. PINK | 82 | fuerte 118 | mar lucha
machvise | MACHVISE | 84 | tanque 112 | tierra
dellinger | DELLINGER | 76 | rapido 112 | mar lucha
baby5 | BABY 5 | 76 | magico 112 | acero fuego
buffalo | BUFFALO | 88 | fuerte 108 | cielo
fujitora | FUJITORA | 84 | tanque 138 | tierra haki
sabo_f | SABO | 80 | fuerte 138 | fuego haki | sabo
cavendish | CAVENDISH | 78 | rapido 120 | acero
bartolomeo | BARTOLOMEO | 78 | tanque 118 | haki
chinjao | CHINJAO | 82 | fuerte 122 | lucha haki
sai | SAI | 76 | rapido 112 | lucha
hajrudin | HAJRUDIN | 92 | fuerte 120 | tierra
kyros | KYROS | 82 | fuerte 124 | acero lucha
gladiador_a | GLADIADOR | 78 | normal 100 | acero | gladiator_npc
gladiador_b | GLADIADOR | 78 | normal 100 | lucha | gladiator_npc
"""

PELEAS = """
doflamingo_35 | Doflamingo: ¿Ves los hilos? Claro que no. De eso se trata. | Doflamingo: Se me ha enredado... todo. | Doflamingo: Fufufu. Baila, marioneta. | Doflamingo: Hoy no quiero hablar con nadie.
diamante | Diamante: ¿El mejor de la arena, yo? Bueno, si insistes. | Diamante: No insistas más, por favor. | Diamante: Aplausos. Gracias. | Diamante: Dicen que soy modesto.
pica | Pica: (Voz agudísima) ¡No te rías de mi voz! | Pica: ¡Te has reído! | Pica: ¡Aplastado! | Pica: Estoy tomando miel y limón.
laog | Lao G: La G es de ganar. | Lao G: La G es de gripe. Me voy a casa. | Lao G: La G es de gimnasia. | Lao G: La G es de gracias.
gladius | Gladius: Llegas tarde. Odio que lleguen tarde. | Gladius: Eso... no estaba en el horario. | Gladius: Puntual. | Gladius: Cinco minutos de descanso.
senor_pink | Señor Pink: Un hombre duro no necesita explicar su ropa. | Señor Pink: Duro golpe. Con clase. | Señor Pink: Elegancia, chaval. | Señor Pink: ¿Un helado?
machvise | Machvise: ¡Peso diez mil kilos! ¿Lo notas? | Machvise: Me ha fallado la báscula. | Machvise: Ligero como un piano. | Machvise: Empiezo la dieta el lunes.
dellinger | Dellinger: ¡Kya! ¡Qué zapatos más feos llevas! | Dellinger: ¡Mi tacón! | Dellinger: ¡Kya, kya! | Dellinger: Dime dónde compras.
baby5 | Baby 5: ¿Necesitas a alguien con quien pelear? ¿Me necesitas a mí? | Baby 5: ¿He sido útil? | Baby 5: Perdona, ¿te ha dolido? | Baby 5: ¡Llámame cuando quieras!
buffalo | Buffalo: ¡Despegue inmediato! | Buffalo: ¡Aterrizaje de emergencia! | Buffalo: ¡Desde arriba todos parecéis croquetas! | Buffalo: Estoy engrasando la hélice.
fujitora | Fujitora: No veo tu cara. Veo cómo pisas. | Fujitora: Pisas firme. Está bien. | Fujitora: El suelo también pesa. | Fujitora: Echemos una partida de dados.
sabo_f | Sabo: Vamos, como en casa. ¡Sin enfadarse! | Sabo: Ja, ja. Has crecido un montón. | Sabo: Aún me debes una cena. | Sabo: Cuídate, ¿vale?
cavendish | Cavendish: Mírame bien. No todos los días se pelea con alguien tan guapo. | Cavendish: ¡En la cara no! | Cavendish: Mis admiradoras lo celebrarán. | Cavendish: ¿Un autógrafo?
bartolomeo | Bartolomeo: ¡Pelear contigo! ¡Me voy a desmayar! | Bartolomeo: ¡El mejor día de mi vida! | Bartolomeo: ¡Perdón, perdón, perdón! | Bartolomeo: No me lavaré esta camisa nunca.
chinjao | Chinjao: Esta cabeza partió una montaña, chaval. | Chinjao: Ay. La cabeza. | Chinjao: ¡Dura como el primer día! | Chinjao: ¿Ves la punta? Es auténtica.
sai | Sai: Ocho patadas. Cuéntalas. | Sai: Me has parado la novena. | Sai: Ocho. | Sai: Saluda a mi abuelo.
hajrudin | Hajrudin: ¡Aparta, hormiga! ¿O eres valiente? | Hajrudin: Hormiga no. Toro. | Hajrudin: No te había visto. | Hajrudin: Agáchate, que estornudo.
kyros | Kyros: Hace años que nadie me gana en esa arena. | Kyros: Por fin. Gracias. | Kyros: Otra vez. Más bajo el escudo. | Kyros: Cuida de los tuyos.
gladiador_a | Gladiador: ¡Por la gloria! ¡Y por la merienda! | Gladiador: La merienda, al menos. | Gladiador: ¡Gloria! | Gladiador: Me queda un bocadillo.
"""
GENTE += """
doflamingo_35 48 29 abajo quieto | Doflamingo: Fufufu. Mirad quién ha subido solo la escalera.
diamante 93 25 abajo quieto | Diamante: Busco rival. Alto, a ser posible.
pica 74 46 abajo quieto | Pica: (Voz agudísima) No digas nada.
laog 64 62 izq quieto | Lao G: La G es de guardia.
senor_pink 50 78 izq quieto | Señor Pink: El mar se nada de espaldas y con gafas.
machvise 112 46 abajo quieto | Machvise: Este almacén es mío. Yo sujeto el suelo.
dellinger 66 47 abajo quieto | Dellinger: Tus zapatos... no. No puedo.
fujitora 36 58 abajo quieto | Fujitora: El ramen de esa esquina huele a victoria.
sabo_f 92 76 arriba quieto | Sabo: Shh. Estoy de incógnito. ¿Se nota el fuego?
cavendish 94 36 izq quieto | Cavendish: ¿Me has visto? Por si acaso me quedo aquí.
chinjao 88 31 der quieto | Chinjao: En mis tiempos la arena tenía más arena.
hajrudin 116 69 izq quieto | Hajrudin: Este bosque me llega por la rodilla.
"""
PELEAS = "\n".join(l for l in PELEAS.splitlines()
                   if l.split(" |")[0].strip() in {g.split()[0] for g in GENTE.splitlines() if g.strip()})

FASES = {"pica": [("pica_p", "Pica: ¡Ahora me vas a oír de verdad!")],
         "laog": [("laog_f", "Lao G: ¡La G es de gigantesco!")]}
SALVAJES = ("gladiador_a", "gladiador_b")

RECUERDOS = [("feria", [("luffy", 92, 178, 2, 12), ("sabo_nino", 172, 178, 2, 0)], "El casco de cartón", [
    "Una vez jugamos a los gladiadores con cascos de cartón y espadas de caña.",
    "Sabo: Ganó la lluvia. En diez minutos llevábamos sopa de cartón en la cabeza."])]
