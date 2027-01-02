"""Arco 47: Isla Arcón, de diseño propio. Una selva llena de animales raros con su guardián dentro de un
cofre, una playa donde acampa una banda de circo y, a levante, el patio de instrucción de la Marina."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "arcon", "Isla Arcón", (53, 1)
MUSICA, FONDO = "SEQ_GS_C_HANADA", "FOREST"
NIVEL = 42
BARCOS = [("marina", 108, 84, ["Un buque de instrucción.", "Alguien friega la cubierta por quinta vez."])]


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(42, 46, 37, 38, semilla=171, playa=3, onda=0.06)
    o.isla(98, 50, 25, 30, semilla=173, playa=3, onda=0.04)
    # ---- la selva, con el peñasco del guardián
    o.mancha(42, 22, 18, 9, "M", 2, 0.06)
    o.mancha(42, 27, 7, 6, ":", 3, 0.03)
    o.pon(I.ROCA_PARDA, (36, 26), (48, 26))
    o.bosques((12, 34, 28, 52), (54, 30, 70, 48), (16, 56, 26, 66), (28, 38, 36, 46), (48, 38, 54, 48))
    o.senda([(42, 30), (42, 72)], ":", 3)
    o.mancha(42, 52, 9, 6, ":", 4, 0.04, solo=".,fF")
    o.pon(I.TOCON, (36, 50), (48, 50), (35, 55), (49, 55))
    # ---- la playa del circo
    o.mancha(50, 70, 20, 8, "a", 5, 0.05, solo=".,fF:")
    o.grande(I.CARPA_MORADA, 58, 66.5, (56, 64, 61, 68), "carpa", (57, 68))
    o.pon(I.ANTORCHA, (52, 67), (64, 67), (48, 73), (62, 73))
    o.pon(I.TRONCOS, (46, 69), huella=((0, 0), (1, 0)))
    # ---- la base: el patio, los barracones y el muro
    o.mancha(98, 48, 17, 18, "#", 6, 0.02)
    o.grande(I.NAVE_AZUL, 98, 36, (93, 32, 104, 38), "base", (98, 38))
    for x, k in ((86, 46), (110, 46)):
        p.casa(I.CASA_AZUL, x, k, "barracon" if x == 86 else None)
    o.caja(92, 46, 105, 58, "c", solo="#")
    o.pon(I.TOCON, (93, 48), (103, 48), (93, 55), (103, 55))
    o.faroles((90, 42), (106, 42), (90, 60), (106, 60))
    # ---- el puente entre las dos mitades y el puerto
    o.senda([(50, 52), (66, 56), (92, 60)], ":", 3)
    o.caja(64, 54, 92, 58, "=", solo="~")
    o.caja(40, 72, 45, 88, ":", solo=".a,fF")
    o.muelle(40, 80, 45, 95)
    o.caja(96, 62, 100, 80, ":", solo=".a,fF")
    o.hierba((28, 60, 36, 66), (18, 26, 24, 32), (56, 50, 62, 54), (84, 66, 94, 72))
    o.carteles((38, 78), (45, 46), (94, 62), (55, 72))
    o.prado((6, 6, 80, 86), (76, 20, 122, 80), dens=.3)
    return o.fin()


CARTELES = (
    (38, 78, "Isla Arcón. Los animales miran raro porque lo son."),
    (45, 46, "Peñasco del guardián. Si oye una voz, no es el cofre. Bueno, sí."),
    (94, 62, "Instrucción de la Marina. Se corre, se friega y se vuelve a correr."),
    (55, 72, "Gran Circo de Playa. Función cuando haya público."),
)

GENTE = """
alvida_47 62 70 izq quieto | Alvida: Mírame. Más. Suficiente.
mohji_47 53 71 der quieto | Mohji: Los animales me obedecen. Ese conejo con cuernos, no. Ese no.
cabaji_47 50 67 der quieto | Cabaji: Trago espadas, monto en monociclo y friego platos. En ese orden.
koby_47 97 50 der quieto | Koby: ¡Ciento uno! ¡Ciento dos! ¡Ah, hola! ¡Ciento... jo, he perdido la cuenta!
helmeppo_47 99 50 izq quieto | Helmeppo: Yo llevo doscientas. Mentales, pero doscientas.
garp_47 98 42 abajo quieto | Garp: ¡Bwajaja! ¡El que se siente, repite! ¡Yo me siento porque soy viejo!
morgan_47 88 52 der quieto | Morgan: Firme aquí, me dicen. ¿Yo? ¿Firmar?
"""

INTERIORES = {
    "carpa": ("teatro", """
cabaji_47 | Cabaji: Ensayamos el número final. Alguien se ha llevado las antorchas.
"""),
    "base": ("laboratorio", """
garp_47 | Garp: ¿Quieres galletas? Coge dos. Tres no, que las cuento.
"""),
    "barracon": ("literas", """
helmeppo_47 cura | Helmeppo: Échate en mi litera. La de arriba. No, la que no cruje.
"""),
}

LUCHA = """
gaimon | GAIMON | 72 | tanque 92 | planta tierra | 47:rare_animal
richie_47 | RICHIE | 84 | fuerte 100 | normal | 47:richie
"""
COMO = {"buggy_47": "CATERPIE", "bogard_47": "STANTLER"}
PELEAS = """
gaimon | Gaimon: ¡Alto ahí! ¡Este bosque tiene quien lo cuide! | Gaimon: ¡Me has volcado! ¡Ayuda, no llego al suelo! | Gaimon: ¡Y no vuelvas sin pedir permiso! | Gaimon: Eres buena gente. Cuida el sombrero.
richie_47 | (El león enseña los dientes y luego el hambre.) | (El león se esconde detrás de una palmera.) | (El león se lame una pata, muy digno.) | (Ronronea como un motor.)
buggy_47 | Buggy: ¡Señoras y señores, el espectáculo SOY YO! | Buggy: ¡Eh! ¡Me falta una mano! ¡Nadie se mueva! | Buggy: ¡Aplausos! ¡He dicho aplausos! | Buggy: La función se suspende por lluvia. ¡Sí, va a llover!
bogard_47 | Bogard: Una ronda. Sin público. | Bogard: Limpio. Mis respetos. | Bogard: La muñeca, más suelta. | Bogard: Sigo de guardia.
"""
GENTE += """
gaimon 42 28 abajo quieto | Gaimon: ¡Un humano! ¡Hace años que no hablo con alguien sin pezuñas!
richie_47 49 62 abajo quieto | (Un león enorme vigila una hoguera apagada.)
buggy_47 57 71 abajo quieto | Buggy: ¿Quién mira mi nariz? ¿Tú? ¿Tú miras mi nariz?
bogard_47 98 56 arriba quieto | Bogard: El patio cierra en diez minutos.
"""

RECUERDOS = [("huellas", [("luffy", 92, 178, 2, 12), ("gaimon", 172, 178, 2, 0)], "El mapa de arena", [
    "Dibujé un mapa del tesoro en la playa. La marea se lo llevó antes de cavar.",
    "Gaimon: El mar también busca tesoros."])]
