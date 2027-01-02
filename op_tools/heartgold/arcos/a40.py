"""Arco 40: Isla Probeta, de diseño propio. Una isla de inventores: la ciudad de cúpulas en la costa, el
laboratorio en lo alto de la meseta y, detrás, una selva con las ruinas de una máquina muy vieja."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "probeta", "Isla Probeta", (29, 55)
MUSICA, FONDO = "SEQ_GS_EYE_ROCKET", "BUILDING_2"
JEFES = "saturn | Saturn | Saturn"
MUSICAS = {"laboratorio": "SEQ_GS_D_AJITO"}
BARCOS = [("marina", 98, 88, ["Un buque de guerra enorme.", "Hay cien más en el horizonte. Mejor no contarlos."])]


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(64, 50, 57, 40, semilla=93, playa=2, onda=0.06)
    # ---- la meseta del laboratorio, con su rampa
    o.mancha(44, 28, 32, 17, "M", 7, 0.05)
    o.mancha(44, 27, 26, 12, "#", 7, 0.03)
    o.caja(41, 36, 48, 52, "#")
    o.grande(I.NAVE_AZUL, 44, 23, (39, 19, 50, 25), "laboratorio", (44, 25))
    o.grande(I.CASA_CUPULA, 28, 27, (25, 24, 31, 30), "refugio", (27, 30))
    o.grande(I.CASA_CUPULA, 62, 27, (59, 24, 65, 30), "archivo", (61, 30))
    o.pon(I.FAROL, (36, 27), (53, 27), (36, 34), (53, 34), (40, 42), (49, 42), (40, 50), (49, 50))
    o.pon(I.PEDESTAL, (33, 22), (55, 22), (33, 33), (56, 33))
    o.fuente(44, 32)
    # ---- la ciudad de la costa: calles rectas, cúpulas y casas blancas
    o.caja(18, 52, 74, 76, "#", solo=".a,fF")
    for x, z in ((24, 58), (38, 58), (52, 58), (66, 58)):
        o.grande(I.CASA_CUPULA, x, z, (x - 3, z - 3, x + 3, z + 3), {38: "cafeteria", 52: "taller"}.get(x), (x - 1, z + 3))
    for x, k, modelo, nombre in ((25, 69, I.CASA_BLANCA, None), (34, 69, I.CASA_PIZARRA, "posada"),
                                 (55, 69, I.CASA_BLANCA, None), (64, 69, I.CASA_PIZARRA, None)):
        p.casa(modelo, x, k, nombre)
    for x in (29, 59):
        o.caja(x, 65, x + 3, 69, "F")
    o.puestos(I.PUESTO_FRUTA, (41, 71))
    o.bancos((49, 66), (40, 66))
    o.faroles((31, 55), (45, 55), (59, 55), (31, 74), (45, 74), (59, 74))
    o.caja(42, 74, 47, 84, "#", solo=".a")
    o.muelle(42, 82, 47, 95)
    o.caja(64, 74, 67, 82, "#", solo=".a")
    o.muelle(64, 80, 67, 92)
    # ---- la selva de levante y la máquina dormida
    o.mancha(98, 36, 17, 13, "M", 11, 0.07)
    o.mancha(98, 36, 11, 8, ".", 11, 0.04)
    o.caja(95, 42, 101, 52, ":", solo="M.")
    o.pon(I.ROCA_GRIS, (91, 32), (105, 33), (93, 41), (106, 39), (98, 29))
    o.pon(I.TOCON, (102, 31), (89, 38))
    o.senda([(74, 62), (90, 60), (98, 52)], ":", 3, solo=".,fFa")
    o.bosques((78, 46, 92, 56), (102, 50, 114, 66), (80, 68, 98, 78), (76, 26, 82, 42))
    o.hierba((92, 64, 102, 68), (106, 68, 112, 74), (70, 42, 76, 48))
    o.palma((116, 60), (112, 76), (14, 62), (12, 50), (72, 82), (30, 82), (54, 84), (104, 78))
    o.carteles((40, 79), (39, 47), (34, 29), (76, 60), (94, 50))
    o.prado((6, 12, 122, 90), dens=.26)
    return o.fin()


CARTELES = (
    (40, 79, "Isla Probeta. Lo que pite, no se toca."),
    (39, 47, "Laboratorio. Use la rampa. La cinta transportadora opina por su cuenta."),
    (34, 29, "Archivo: derecha. Refugio: izquierda. Dudas: arriba."),
    (76, 60, "Camino de la selva. Sin cobertura."),
    (94, 50, "Ruina sin catalogar. A veces ronca."),
)

GENTE = """
stella 44 35 abajo quieto | Stella: Tuve tantas ideas que necesité más cabezas. Ahora discuten entre ellas.
shaka 36 30 der quieto | Shaka: Uno. Pienso. Dos. Vuelvo a pensar.
lilith 52 30 izq | Lilith: ¡El dinero o los planos! Es broma. ¡El dinero!
edison 54 63 abajo | Edison: ¡Doscientas ideas desde el desayuno! ¡Ya van doscientas una!
pitagoras 60 32 izq quieto | Pythagoras: La respuesta está en el estante siete. La pregunta, no.
atlas 36 63 der | Atlas: ¡Levanto una casa con una mano! ¿Quieres verlo? ¡Es la tuya!
york 46 62 abajo | York: Yo como y duermo por los seis. Alguien tiene que hacerlo.
sentomaru_40 44 47 abajo quieto | Sentomaru: No abro la boca. Ni para decir que no la abro.
stussy 30 71 der | Stussy: Me gusta el té, los relojes y que nadie sepa de qué lado estoy.
bonney_n 62 64 izq | Bonney: ¡Con pizza se piensa mejor! ¡Con dos pizzas, más!
kuma_40 98 40 abajo quieto | Kuma: ...
emet 98 34 abajo quieto | (Un robot antiquísimo. Le crece musgo en los hombros.)
dorry_40 84 62 abajo quieto | Dorry: ¡Gegyagyagya! ¡Qué islita más pequeña!
brogy_40 88 62 abajo quieto | Brogy: ¡Gababababa! ¡Cabe en mi casco!
"""

INTERIORES = {
    "laboratorio": ("laboratorio", """
stella | Stella: No toques eso. Ni eso. Eso sí. ¡No, eso no!
edison | Edison: ¡Lo he enchufado! ¿Qué era?
"""),
    "refugio": ("casa", """
bonney_n | Bonney: Aquí guardo una foto. Nadie la mira sin permiso.
"""),
    "archivo": ("camarote", """
pitagoras | Pythagoras: Lo sé todo. Encontrarlo es otra cosa.
robin_32 | Robin: Una biblioteca sin polvo. Me da un poco de pena.
"""),
    "cafeteria": ("cafe", """
york | York: Una máquina hace la comida. Otra la come. Esa soy yo.
"""),
    "taller": ("casa", """
atlas | Atlas: ¡He arreglado la puerta de un puñetazo!
franky_32 | Franky: ¡Súper! ¡Aquí hasta las tuercas tienen estilo!
"""),
    "posada": ("posada", """
stussy cura | Stussy: Una cabezada de diez minutos. Te despierto yo. O no.
"""),
}

LUCHA = """
saturn | SATURN | 78 | magico 140 | veneno sombra | gorosei_saturn
saturn_a | SATURN | 92 | tanque 158 | veneno sombra | gorosei_saturn
mars_a | MARS | 90 | magico 150 | cielo fuego | gorosei_mars
warcury_a | WARCURY | 92 | tanque 152 | tierra haki | gorosei_warcury
nusjuro_a | NUSJURO | 92 | rapido 152 | hielo acero | gorosei_nusjuro
peter_a | JU PETER | 92 | tanque 150 | tierra cielo | gorosei_peter
s_snake | S-SNAKE | 76 | magico 138 | haki fuego
s_hawk | S-HAWK | 74 | fuerte 140 | acero fuego
s_bear | S-BEAR | 80 | tanque 138 | cielo fuego
s_shark | S-SHARK | 76 | fuerte 138 | mar fuego
kizaru_40 | KIZARU | 86 | rapido 152 | rayo | 40:kizaru
lucci_d | LUCCI | 88 | rapido 150 | normal haki | 40:lucci
bonney_40 | BONNEY | 76 | magico 128 | normal haki | 40:bonney
pacifista_3 | MARK III | 88 | tanque 110 | acero rayo | pacifista_mk3
"""
COMO = {"mars": "mars_a", "warcury": "warcury_a", "nusjuro": "nusjuro_a", "peter": "peter_a"}

PELEAS = """
saturn | Saturn: Un insecto en el laboratorio. Qué descuido. | Saturn: Hacía siglos que no me dolía la rodilla. | Saturn: Limpien la mesa. | Saturn: Hay preguntas que es mejor no hacer. Me voy.
mars | Mars: Desde arriba sois todos iguales. | Mars: Me habéis visto las plumas. | Mars: Abajo. | Mars: El viento ha cambiado.
warcury | Warcury: No hay arma que me haga un rasguño. | Warcury: ...Eso es un rasguño. | Warcury: A otra cosa. | Warcury: No lo comentes con los demás.
nusjuro | Nusjuro: Paso. Un solo paso. | Nusjuro: Se me ha mellado la hoja. | Nusjuro: Ya has sido cortado. | Nusjuro: Envaino.
peter | Ju Peter: Tengo hambre de siglos. | Ju Peter: No me has sentado bien. | Ju Peter: Hmm. Salado. | Ju Peter: Sigo bajo tus pies. Recuérdalo.
s_snake | S-Snake: Te miro por encima del hombro. Así de alto. | S-Snake: ¿He perdido? ¿Yo? ¿Con esta cara? | S-Snake: Natural. | S-Snake: Dame un helado.
s_hawk | S-Hawk: Orden recibida. | S-Hawk: Orden... cancelada. | S-Hawk: Orden cumplida. | S-Hawk: ¿Esa espada pesa mucho?
s_bear | S-Bear: ... | S-Bear: ...Bien. | S-Bear: ... | S-Bear: (Te ofrece la mano. Mejor no.)
s_shark | S-Shark: ¡Nado en el suelo! ¿A que mola? | S-Shark: ¡Ha sido divertido! | S-Shark: ¡Otra, otra! | S-Shark: Busco el mar más cercano.
kizaru_40 | Kizaru: Qué pereza, a estas horas. ¿Empezamos ya? | Kizaru: Uf. Estoy mayor para esto. | Kizaru: Ooh, qué miedo dabas. | Kizaru: Hoy no he visto nada. Nadita.
lucci_0b | . | . | . | .
bonney_40 | Bonney: ¿Quieres saber cómo serías de viejo? | Bonney: ¡Puaj! ¡Sigues igual de joven! | Bonney: ¡Te han salido canas! | Bonney: Te debo una pizza.
lucci_d | Lucci: Última vez que nos vemos. Siempre digo lo mismo. | Lucci: Entonces, hasta la próxima. | Lucci: Predecible. | Lucci: Mide tus pasos.
"""
PELEAS = "\n".join(l for l in PELEAS.splitlines() if not l.startswith("lucci_0b"))
GENTE += """
saturn 44 28 abajo quieto | Saturn: Esta isla ya no existe. Solo falta que lo sepa.
mars 30 34 der quieto | Mars: Registro cada estante.
warcury 58 34 izq quieto | Warcury: ¿Quién ha hecho esa huella?
nusjuro 72 55 izq quieto | Nusjuro: Silencio. Se oye el filo.
peter 92 37 der quieto | Ju Peter: La arena se mueve. ¿No la notas?
s_snake 44 57 abajo quieto | S-Snake: Apártate. Esta acera es mía.
s_hawk 69 75 izq quieto | S-Hawk: Patrulla en curso.
s_bear 21 63 der quieto | S-Bear: ...
s_shark 50 78 izq quieto | S-Shark: ¿Jugamos?
kizaru_40 66 84 arriba quieto | Kizaru: Cien barcos para una islita. Qué exagerados.
lucci_d 46 40 abajo quieto | Lucci: La rampa está cerrada.
bonney_40 31 31 abajo quieto | Bonney: No dejo pasar a nadie con bata.
"""
FASES = {"saturn": [("saturn_a", "Saturn: Bien. Entonces, a ocho patas.")]}
SALVAJES = ("pacifista_3",)

RECUERDOS = [("cuarto", [("luffy", 92, 178, 2, 12), ("usopp_32", 172, 178, 2, 0)], "El invento de Usopp", [
    "Usopp inventó una cama que te tiraba al suelo a la hora de levantarse.",
    "Usopp: ¡Funcionaba! Otra cosa es que nadie volviera a dormir en ella."])]
