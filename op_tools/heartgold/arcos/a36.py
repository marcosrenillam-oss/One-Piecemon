"""Arco 36: Isla Lomoverde, de diseño propio. Una isla alta y boscosa, partida por un río, con la
fortaleza a un lado, el poblado al otro y un barrio en ruinas que se está levantando de nuevo."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "lomoverde", "Isla Lomoverde", (21, 46)
MUSICA, FONDO = "SEQ_GS_C_FUSUBE", "FOREST"
JEFES = "jack | Jack | Jack"


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(64, 47, 55, 41, semilla=61, playa=3, onda=0.07)
    # ---- el lomo: la sierra del norte y los cerros de los lados
    o.mancha(66, 15, 34, 9, "M", 4, 0.07)
    o.mancha(112, 46, 9, 14, "M", 6, 0.08)
    o.mancha(16, 52, 7, 13, "M", 7, 0.08)
    # ---- el río, con una laguna en medio
    o.senda([(70, 20), (70, 40), (62, 54), (72, 70), (72, 94)], "~", 5, solo=".aM,")
    o.mancha(66, 48, 9, 6, "~", 5, 0.06)
    # ---- la fortaleza de los duques, a poniente
    o.mancha(36, 30, 17, 14, "#", 8, 0.04)
    o.grande(I.CASTILLO, 36, 24, (29, 16, 44, 28), "fortaleza", (35, 28))
    o.pon(I.ESTATUA, (27, 32), (44, 32))
    o.pon(I.ANTORCHA, (31, 31), (40, 31), (30, 38), (41, 38))
    # ---- el poblado, a levante
    o.mancha(94, 40, 16, 13, ":", 9, 0.05)
    o.fuente(93, 42)
    for x, k, modelo, nombre in ((86, 35, I.CHOZA, None), (94, 32, I.CASA_VERDE, "posada"), (102, 35, I.CHOZA, "choza"),
                                 (85, 49, I.CASA_VERDE, "clinica"), (102, 48, I.CHOZA, None)):
        p.casa(modelo, x, k, nombre)
    o.puestos(I.PUESTO_FRUTA, (94, 50))
    o.faroles((88, 40), (99, 40), (88, 46), (99, 46))
    o.pon(I.TOTEM, (90, 29), (98, 29))
    # ---- el barrio en obras, al suroeste
    o.mancha(38, 66, 17, 10, "#", 3, 0.05)
    o.pon(I.RUINA_1, (28, 62))
    o.pon(I.RUINA_2, (47, 62))
    o.pon(I.ROCA_GRIS, (34, 60), (24, 68), (52, 68), (42, 74))
    o.pon(I.TRONCOS, (34, 70), (41, 66), (30, 72), huella=((0, 0), (1, 0)))
    p.casa(I.CASA_AZUL, 38, 62, "taller")
    # ---- caminos y puentes
    o.senda([(36, 42), (36, 58)], ":", 4, solo=".,a")
    o.senda([(36, 50), (62, 50), (80, 44)], ":", 3, solo=".,a")
    o.caja(56, 48, 78, 52, "=", solo="~")
    o.senda([(52, 72), (92, 78), (94, 54)], ":", 3, solo=".,a")
    o.caja(66, 72, 80, 77, "=", solo="~")
    o.senda([(58, 74), (58, 88)], ":", 4, solo=".,a")
    o.muelle(56, 84, 61, 95)
    # ---- el gran claro del bosque, al sureste
    o.mancha(92, 71, 9, 6, "a", 5, 0.06, solo=".,:")
    o.pon(I.TOCON, (85, 67), (98, 67), (85, 75), (98, 74))
    o.bosques((50, 20, 66, 46), (76, 22, 84, 38), (18, 42, 32, 56), (42, 42, 56, 48), (42, 53, 58, 60),
              (76, 54, 90, 70), (100, 58, 116, 66), (80, 80, 104, 88), (26, 76, 52, 84), (108, 26, 116, 34))
    o.hierba((78, 40, 82, 43), (62, 60, 66, 70), (74, 62, 78, 70), (98, 78, 110, 82), (54, 78, 57, 84), (18, 32, 20, 40))
    o.carteles((62, 84), (40, 44), (82, 46), (54, 70), (82, 71))
    o.prado((8, 8, 120, 90), dens=.2)
    return o.fin()


CARTELES = (
    (62, 84, "Isla Lomoverde. Si el suelo se mueve, es normal."),
    (40, 44, "Fortaleza. De día manda uno; de noche, otro. No los despierte."),
    (82, 46, "Poblado. Se saluda frotando la mejilla. Aféitese."),
    (54, 70, "Barrio en obras. Traiga un tablón."),
    (82, 71, "Claro grande. Aquí se entrena y se duerme la siesta."),
)

GENTE = """
carrot 89 43 der | Carrot: ¡Garchu! Ah, tú saludas con la mano. Qué raro. ¡Garchu igual!
wanda 97 43 izq quieto | Wanda: Estás en tu casa. Cuidado con los colmillos de los pequeños.
tristan 87 53 izq quieto | Tristan: ¿Te duele algo? ¿Y ahora que te lo pregunto?
bepo_36 96 52 izq quieto | Bepo: Perdón. No sé por qué, pero perdón.
miyagi 83 52 der quieto | Miyagi: Una cabra médico come las recetas. Por eso hago copias.
inuarashi 33 31 abajo quieto | Inuarashi: De seis a seis mando yo. Luego duermo como un tronco.
nekomamushi 92 73 abajo quieto | Nekomamushi: ¡De noche se vive mejor, ronroneo! ¿Hay lasaña?
raizo 50 74 arriba quieto | Raizo: Soy un ninja. No me has visto. Gracias.
kanjuro 44 70 izq quieto | Kanjuro: He dibujado un andamio. Se sostiene... más o menos.
gigante_gris 24 80 der quieto | (El gigante gris respira despacio. Lleva un bosquecillo en la cabeza.)
momonosuke 46 68 abajo | Momonosuke: Oigo una voz muy grave. Dice que le pica el lomo.
bandido_g 30 66 der | Albañil: Levantar una pared es fácil. Lo difícil es que se quede.
pekoms 104 44 izq quieto | Pekoms: Soy un pirata peligroso. Gao. Y vengo a ver a mi madre.
"""

INTERIORES = {
    "fortaleza": ("santuario", """
sicilian | Sicilian: El trono está vacío porque hoy toca lavarlo.
"""),
    "posada": ("posada", """
wanda | Wanda: La cama es un nido. Date dos vueltas antes de tumbarte.
"""),
    "clinica": ("botiquin", """
tristan cura | Tristan: Abre la boca. Di garchu.
"""),
    "choza": ("choza", """
miyagi | Abuelo: Mi nieta corre con la luna llena. Yo, con la sopa llena.
"""),
    "taller": ("almacen", """
franky_32 | Franky: ¡Suuuper! Con cuatro tablones te hago un palacio.
"""),
}

LUCHA = """
jack | JACK | 90 | tanque 138 | tierra haki
jack_m | JACK | 94 | fuerte 146 | tierra | jack
inuarashi | INUARASHI | 88 | rapido 130 | rayo acero
nekomamushi | NEKO | 88 | fuerte 130 | rayo lucha
carrot | CARROT | 74 | rapido 116 | rayo
wanda | WANDA | 76 | rapido 114 | rayo acero
pedro | PEDRO | 80 | rapido 120 | rayo acero
raizo | RAIZO | 76 | magico 114 | sombra fuego
sheepshead | SHEEPSHEAD | 80 | fuerte 108 | acero
sheepshead_s | SHEEPSHEAD | 84 | fuerte 116 | acero normal | sheepshead
ginrummy | GINRUMMY | 76 | rapido 106 | acero
shishilian | SHISHILIAN | 84 | fuerte 108 | rayo | mink_guard
blackback | BLACKBACK | 84 | tanque 106 | rayo lucha | mink_guard
roddy | RODDY | 82 | fuerte 104 | rayo | mink_guard
"""

PELEAS = """
jack | Jack: Lo que se pone delante, se cae. | Jack: No... me caigo nunca... | Jack: Aplastado. | Jack: Me he sentado un momento. Solo un momento.
inuarashi | Inuarashi: Todavía es de día. Mala hora para retarme. | Inuarashi: Bostezo... buen combate. | Inuarashi: A las seis en punto, a dormir. | Inuarashi: Ronroneos ni uno, que no soy gato.
nekomamushi | Nekomamushi: ¡Ya era hora de divertirse, ronroneo! | Nekomamushi: ¡Ja! ¡Eso ha dolido bonito! | Nekomamushi: ¡La noche es mía! | Nekomamushi: ¿Y esa lasaña?
carrot | Carrot: ¡A ver quién salta más alto! | Carrot: ¡Otra vez! ¡Otra vez! | Carrot: ¡Garchu de victoria! | Carrot: ¡Llévame en tu barco!
pedro | Pedro: Mide bien tu fuerza antes de seguir navegando. | Pedro: Te queda viento de sobra. | Pedro: No tengas prisa. | Pedro: Los mares no se acaban.
raizo | Raizo: ¡Técnica ninja! ¿Quieres verla despacio o deprisa? | Raizo: ¡Deprisa era mejor! | Raizo: ¡Nin, nin! | Raizo: Me escondo otra vez. Cuenta hasta diez.
sheepshead | Sheepshead: ¡Beee! ¡Digo, en guardia! | Sheepshead: ¡Me han esquilado! | Sheepshead: ¡Beee! | Sheepshead: Cuento ovejas. Me salgo siempre.
ginrummy | Ginrummy: Mis cartas dicen que pierdes. | Ginrummy: Era la otra carta. | Ginrummy: Gin. | Ginrummy: Baraja tú.
shishilian | Shishilian: ¡Di mi nombre tres veces seguidas! | Shishilian: No has podido, pero has ganado. | Shishilian: ¡Shi-shi-lian! | Shishilian: Practica el nombre.
"""
GENTE += """
jack 35 38 abajo quieto | Jack: Busco a alguien. Si no aparece, rompo otra torre.
pedro 76 74 der quieto | Pedro: El puente aguanta a uno. Bueno, a uno y medio.
sheepshead 38 54 abajo quieto | Sheepshead: Vigilo el camino. Beee.
ginrummy 54 64 izq quieto | Ginrummy: Este barrio tenía mejores vistas antes de que lo pisara mi jefe.
shishilian 103 52 arriba quieto | Shishilian: Un mosquetero nunca se sienta. Por eso me duelen los pies.
"""
PELEAS = "\n".join(l for l in PELEAS.splitlines() if l.strip())

FASES = {"jack": [("jack_m", "Jack: Basta. Voy a pisar de verdad.")],
         "sheepshead": [("sheepshead_s", "Sheepshead: ¡Mi brazo también sabe balar!")]}
SALVAJES = ("blackback", "roddy")

RECUERDOS = [("noche", [("luffy", 92, 178, 2, 12), ("carrot", 172, 178, 2, 0)], "La luna en el cubo", [
    "De pequeño quise llevarme la luna a casa. La pesqué con un cubo, en la orilla.",
    "Carrot: ¿Y qué pasó? ... Que al llegar se me había derramado por el camino."])]
