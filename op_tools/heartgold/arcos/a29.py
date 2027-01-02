"""Arco 29: Bastión Cerrojo, de diseño propio. Una fortaleza excavada en la roca de un islote: un pasillo
central de piedra con seis patios a los lados, cada uno con su clima, y el castillo del director al fondo."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "cerrojo", "Bastión Cerrojo", (16, 38)
MUSICA, FONDO = "SEQ_GS_D_AJITO", "CAVE_1"
JEFES = "magellan | Magellan | Magellan"


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(64, 48, 58, 40, semilla=29, playa=2, suelo="M", arena="a", onda=0.04)
    # ---- el muelle, el portón y el pasillo central
    o.caja(56, 76, 72, 88, "#")
    o.muelle(62, 86, 66, 95)
    o.caja(60, 30, 68, 78, "#")
    o.caja(50, 27, 78, 34, "#")
    # ---- seis patios con su puerta al pasillo
    patios = ((18, 60, 54, 76), (74, 60, 110, 76), (14, 42, 54, 56), (74, 42, 114, 56), (18, 22, 46, 38), (82, 22, 110, 38))
    for (x0, z0, x1, z1), suelo in zip(patios, "..a:n."):
        o.caja(x0, z0, x1, z1, suelo)
        for x, z in ((x0, z0), (x1 - 1, z0), (x0, z1 - 1), (x1 - 1, z1 - 1)):
            p.poner(x, z, "M")
    for z in (67, 48):
        o.caja(54, z, 60, z + 3, "#")
        o.caja(68, z, 74, z + 3, "#")
    o.caja(46, 29, 50, 32, "#")
    o.caja(78, 29, 82, 32, "#")
    # ---- patio del bosque
    for c in ((19, 61, 29, 67), (19, 71, 31, 75), (35, 61, 45, 65), (39, 71, 51, 75)):
        p.bosque(*c)
    o.hierba((30, 66, 38, 72), (45, 62, 52, 66))
    # ---- patio de las bestias: hierba pisada, rocas y un abrevadero
    o.mancha(99, 68, 6, 4, "A", 3, .05, solo=".")
    o.hierba((76, 61, 88, 66), (76, 71, 90, 75))
    p.bosque(104, 61, 109, 65)
    o.pon(I.ROCA_PARDA, (90, 62), (92, 73), (107, 72), (84, 69))
    o.pon(I.TRONCOS, (93, 63), huella=((0, 0), (1, 0)))
    # ---- patio de arena caliente
    for x, z in ((18, 45), (26, 44), (22, 53), (34, 52), (41, 45), (47, 53), (30, 47)):
        o.mata("op_cactus", x + .5, z + .9, 30, 34, 8, 16.0, (0, 0, 30, 34))
        p.bloqueos.add((x, z))
    o.pon(I.RUINA_1, (38, 50))
    o.pon(I.ROCA_PARDA, (16, 50), (44, 49), (50, 44), (28, 54))
    # ---- patio de los hornos: calderas encendidas a los dos lados
    o.pon(I.ANTORCHA, *[(x, z) for x in (80, 87, 94, 101, 108) for z in (44, 54)])
    o.grande(I.TORRE, 104.5, 48, (103, 46, 107, 51))
    o.pon(I.ROCA_GRIS, (77, 44), (91, 50), (112, 50))
    # ---- patio de hielo
    o.mancha(32, 30, 6, 3.4, "A", 7, .05, solo="n")
    o.pon(I.ROCA_GRIS, (20, 25), (44, 24), (22, 35), (40, 36))
    for c in ((24, 23, 36, 25), (19, 29, 23, 33)):
        p.bosque(*c)
    # ---- el patio secreto: la fiesta que nadie apunta en los planos
    o.caja(88, 30, 104, 36, "#")
    o.grande(I.CARPA_MORADA, 96, 27.5, (94, 25, 99, 29), "fiesta", (95, 29))
    o.bancos((90, 33), (102, 33))
    o.faroles((88, 30), (103, 30), (88, 35), (103, 35))
    o.prado((83, 23, 92, 30), (100, 23, 109, 30), dens=.5)
    o.palma((85, 34), (107, 34), (92, 25), (101, 25))
    # ---- el castillo del director y la enfermería del portón
    o.caja(56, 19, 73, 28, "#")
    o.grande(I.CASTILLO, 64, 23, (57, 15, 72, 27), "despacho", (63, 27))
    o.pon(I.ESTATUA, (54, 29), (73, 29))
    p.casa(I.CASA_PIZARRA, 58, 79, "enfermeria")
    o.pon(I.ANTORCHA, (60, 76), (67, 76), (60, 60), (67, 60), (60, 40), (67, 40), (60, 33), (67, 33))
    o.faroles((70, 84), (57, 86))
    o.carteles((68, 84), (59, 70), (68, 70), (59, 51), (68, 51), (51, 33), (77, 33))
    return o.fin()


CARTELES = (
    (68, 84, "Bastión Cerrojo. Entradas: por aquí. Salidas: pregunte al director."),
    (59, 70, "Patio 1: el bosque. No alimenten a los árboles."),
    (68, 70, "Patio 2: las bestias. Ellas tampoco han comido."),
    (59, 51, "Patio 3: la arena. Traiga su propia sombra."),
    (68, 51, "Patio 4: los hornos. Prohibido soplar."),
    (51, 33, "Patio 5: el hielo. Camine despacio."),
    (77, 33, "Patio 6: obras. Aquí no hay nada. De verdad."),
)

GENTE = """
guardia_id 65 82 abajo | Guardia: Nombre, motivo de la visita y... ¿eso es un sombrero de paja?
domino_id 71 79 izq quieto | Domino: Lo tengo todo apuntado. Tú no sales en la lista.
blugori 32 64 der | El vigilante gruñe y señala el cartel de no correr.
saldeath 48 69 der quieto | Saldeath: Toco la flauta y mis vigilantes desfilan. Precioso.
minotaurus 86 68 izq quieto | El guardián resopla y te empaña el sombrero.
mino_koala 102 73 arriba quieto | Parece dormido. Solo lo parece.
mino_rhino 79 74 der quieto | Afila el cuerno contra la roca con mucha calma.
mino_zebra 96 62 abajo quieto | Te cuenta las rayas de la camiseta. Le sales perdiendo.
sadi 50 48 izq quieto | Sadi: ¿Calor? Si esto es la antesala, encanto.
mr3 24 48 der | Mr. 3: Con este calor mi cera no dura ni un minuto.
hannyabal 78 49 der quieto | Hannyabal: Director Hannyabal. ¿A que suena bien? Practico.
mr1 98 51 izq | Mr. 1: El metal se templa aquí. Yo también.
shiryu 47 30 der quieto | Shiryu: Ssshh. Aquí se viene a guardar silencio.
jinbe 38 33 izq quieto | Jinbe: El frío no asusta a quien viene del fondo del mar.
bonclay 93 31 der | Bon Clay: ¡Un, dos, tres, giro! ¡La alegría no cabe en una celda!
buggy 64 56 abajo | Buggy: ¡Yo ya me iba! Solo que no encuentro por dónde.
"""

INTERIORES = {
    "despacho": ("santuario", """
magellan | Magellan: Trabajo cuatro horas. Las otras veinte, mejor no preguntes.
guardia_id | Guardia: El director no da la mano. Es por tu bien.
domino_id | Domino: Cita a las tres. Son las tres y un minuto.
"""),
    "fiesta": ("teatro", """
ivankov | Ivankov: ¡Bienvenido a la fiesta que no existe! Pasa, criatura.
inazuma | Inazuma: Corto el suelo y pongo mesas. Así de sencillo.
bailarina_al | Bailarina: El ensayo no para nunca. Los pies, tampoco.
"""),
    "enfermeria": ("botiquin", """
enfermera_nv cura | Enfermera: Mareo, quemadura y resfriado. ¿Has visto los patios, no?
guardia_id | Guardia: Me he torcido el tobillo persiguiendo a un payaso.
"""),
}

LUCHA = """
magellan | MAGELLAN | 92 | magico 120 | veneno sombra
magellan_v | MAGELLAN | 92 | tanque 124 | veneno | magellan
magellan_d | MAGELLAN | 94 | fuerte 130 | veneno fuego | magellan
hannyabal | HANNYABAL | 90 | tanque 102 | lucha fuego
shiryu | SHIRYU | 88 | rapido 112 | acero sombra
sadi | SADI | 78 | rapido 98 | haki veneno
saldeath | SALDEATH | 74 | normal 94 | sombra
ivankov | IVANKOV | 92 | magico 110 | haki lucha
inazuma | INAZUMA | 88 | rapido 102 | acero
jinbe | JINBE | 92 | tanque 116 | mar lucha
minotaurus | MINOTAURUS | 92 | fuerte 104 | normal lucha
blugori | BLUGORI | 84 | fuerte 90 | lucha
guardia_id | GUARDIA | 74 | normal 84 | acero | 29:guardia
"""

PELEAS = """
magellan | Magellan: Nadie entra sin permiso. Y nadie lo tiene. | Magellan: Me arden hasta las alas... Pasa. No diré que te vi. | Magellan: Al patio cinco. Que se refresque. | Magellan: Cuatro horas de trabajo y tres te las has llevado tú.
saldeath | Saldeath: ¡Vigilantes, en formación! Yo dirijo. | Saldeath: Desafinaste toda mi marcha... | Saldeath: Otra función impecable. | Saldeath: Ensayaremos más.
minotaurus | El guardián baja la cabeza y escarba el suelo... | Se sienta de golpe y te ofrece su cencerro. | Resopla satisfecho. | Te saluda con un mugido bajito.
sadi | Sadi: Enséñame qué cara pones cuando pierdes. | Sadi: Mmm. La cara la he puesto yo. | Sadi: Preciosa. Justo esa cara. | Sadi: Vuelve cuando quieras sudar.
hannyabal | Hannyabal: Si te venzo, me ascienden. ¡Nada personal! | Hannyabal: Adiós, despacho. Adiós, sillón... | Hannyabal: ¡Un paso más cerca del sillón! | Hannyabal: Sigo siendo el segundo. Todavía.
shiryu | Shiryu: Haces demasiado ruido al respirar. | Shiryu: Interesante. Me quedo con tu cara. | Shiryu: Silencio. Por fin. | Shiryu: Pronto cambiaré de aires.
jinbe | Jinbe: Quien quiera cruzar este mar, que me aguante un asalto. | Jinbe: ¡Bien! Con ese puño se puede navegar. | Jinbe: El agua enseña paciencia. Repite. | Jinbe: Si me necesitas, silba hacia el mar.
ivankov | Ivankov: ¿Bailas o peleas? Aquí es lo mismo. | Ivankov: ¡Qué energía! ¡Otra ronda para todos! | Ivankov: Te faltan brillantina y dos pasos. | Ivankov: La fiesta siempre te guarda sitio.
inazuma | Inazuma: Un corte aquí, un doblez allá. En guardia. | Inazuma: Me has dejado sin filo. | Inazuma: Corte limpio. | Inazuma: Afilo y seguimos.
"""

FASES = {"magellan": [("magellan_v", "Magellan: Atrás. Esto mancha."),
                      ("magellan_d", "Magellan: Tú lo has querido. ¡Todo el patio es mío!")]}
SALVAJES = ("blugori", "guardia_id")

RECUERDOS = [("noche", [("luffy", 92, 178, 2, 12), ("jinbe", 172, 178, 2, 0)], "Una llave en la arena", [
    "De niño encontré una llave oxidada en la playa. Probé todas las puertas del pueblo.",
    "No abría ninguna. Me la quedé: algún día encontraría una puerta que mereciera la pena."])]
