"""Arco 34: Isla Dosfilos, de diseño propio. Media isla es roca roja ardiente y la otra media, nieve. En
medio hay un lago y, en su orilla, el viejo laboratorio."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "dosfilos", "Isla Dosfilos", (43, 46)
MUSICA, FONDO = "SEQ_GS_D_KOORINONUKE", "MOUNTAIN"
JEFES = "caesar | Caesar | Caesar"
BARCOS = [("marina", 18, 86, ["Un buque de la Marina.", "Medio casco quemado, medio helado."])]
FONDOS = {"refugio": "SNOW"}


def plano(I):
    o = Obra(I)
    p = o.p
    # ---- poniente, roca roja; levante, nieve
    o.isla(64, 48, 58, 41, semilla=40, playa=2, suelo="o", arena="a", onda=0.06)
    for z in range(p.h):
        corte = 64 + (2 if z % 6 < 3 else 0)
        for x in range(corte, p.w):
            if p.g[z][x] == "o":
                p.g[z][x] = "n"
            elif p.g[z][x] == "a" and x > 70:
                p.g[z][x] = "n"
    # ---- el lago y el laboratorio
    o.mancha(64, 30, 17, 10, "~", 6, 0.04)
    o.caja(46, 44, 84, 64, "#")
    o.grande(I.NAVE_AZUL, 64, 48, (59, 44, 70, 50))
    o.grande(I.NAVE_AZUL, 52, 48, (47, 44, 58, 50))
    o.grande(I.NAVE_AZUL, 77, 48, (72, 44, 83, 50))
    o.puerta("laboratorio", 65, 50)
    o.pon(I.ANTORCHA, (48, 52), (48, 60))
    o.faroles((81, 52), (81, 60), (60, 65), (69, 65))
    o.pon(I.TRONCOS, (54, 56), (74, 57), huella=((0, 0), (1, 0)))
    o.caja(62, 64, 67, 84, "#", solo="on")
    o.muelle(62, 84, 67, 95)
    # ---- los riscos rojos: terrazas y el claro del dragón
    for c in ((12, 26, 30, 30), (34, 18, 46, 22), (14, 44, 26, 48), (30, 52, 40, 56), (16, 64, 32, 68), (40, 70, 54, 74)):
        o.caja(*c, "Q", solo="o")
    o.mancha(28, 37, 9, 5, "c", 5, 0.05)
    o.pon(I.ANTORCHA, (20, 34), (36, 34), (20, 41), (36, 41), (24, 58), (36, 62), (48, 78))
    o.pon(I.ROCA_PARDA, (24, 24), (40, 26), (18, 54), (44, 62), (30, 72), (22, 60), (50, 68), (42, 38), (12, 38))
    o.pon(I.RUINA_1, (42, 32))
    p.casa(I.CHOZA, 34, 47, "herreria")
    o.caja(40, 53, 46, 57, "c", solo="o")
    # ---- la nieve: bosque blanco, refugio y torre de vigía
    p.casa(I.CASA_NEVADA, 92, 40, "refugio")
    p.casa(I.CASA_NEVADA, 92, 56, "guarderia")
    p.casa(I.CASA_NEVADA, 104, 56)
    o.grande(I.ATALAYA, 112, 30, (110, 27, 114, 31))
    o.caja(84, 53, 108, 60, "p", solo="n")
    o.caja(88, 42, 92, 56, "p", solo="n")
    o.caja(88, 30, 108, 34, "p", solo="n")
    o.caja(88, 32, 91, 42, "p", solo="n")
    o.mancha(112, 52, 5, 4, "i", 8, 0.06)
    o.caja(94, 64, 104, 72, "z", solo="n")
    o.caja(72, 18, 82, 23, "z", solo="n")
    o.caja(76, 78, 90, 84, "z", solo="n")
    o.pon(I.ROCA_GRIS, (84, 36), (106, 38), (98, 48), (78, 70), (88, 80), (116, 58))
    o.pinar((86, 16, 104, 29), (100, 36, 116, 47), (72, 66, 86, 77), (96, 62, 114, 76), (66, 66, 74, 70))
    o.carteles((60, 68), (46, 66), (86, 51), (90, 36), (31, 43))
    return o.fin()


CARTELES = (
    (60, 68, "Isla Dosfilos. Traiga abrigo y bañador."),
    (46, 66, "Peligro: calor. No freír huevos en el suelo."),
    (86, 51, "Peligro: frío. Las estalactitas no son helados."),
    (90, 36, "Refugio. Se cede la manta, no el sitio junto a la estufa."),
    (31, 43, "Nido. El dragón muerde solo los lunes. Hoy puede ser lunes."),
)

GENTE = """
marino_g5 64 72 abajo | Marino: Nos pusieron aquí de castigo. Ya no nos queremos ir.
marino_g5 58 78 der | Marino: Un pie en la nieve y otro en la roca. Así voy siempre templado.
smoker_34 52 61 der quieto | Smoker: No me mires así. Yo tampoco entiendo esta isla.
tashigi_34 56 62 izq quieto | Tashigi: ¡Hace tanto frío que se me empañan las gafas! Y luego, al revés.
law_34 75 61 izq quieto | Law: No hago favores. Hago tratos.
kinemon 40 60 abajo quieto | Kinemon: Busco mi otra mitad. No es una forma de hablar.
momonosuke 43 59 izq | Momonosuke: ¡No tengo miedo! Estoy temblando de valentía.
momo_dragon 46 36 izq | (Un dragoncito rosa muerde una nube. Sabe a nada.)
dragon_rojo 28 38 abajo quieto | (El dragón rojo duerme. Sale humo cada vez que ronca.)
dragon_peq 24 40 der | (Una cría de dragón persigue su cola. Va perdiendo.)
centauro 62 58 der quieto | Centauro: ¿Zapatos? Uso cuatro y siempre pierdo uno.
brownbeard 90 76 arriba quieto | Brownbeard: Vigilo la nieve. Nadie la ha robado todavía.
rock 100 52 abajo quieto | Rock: Tengo calor. Aquí. Imagínate.
scotch 96 63 izq quieto | Scotch: Mi hermano es el azul. O soy yo. Siempre lo discutimos.
vergo 70 54 abajo quieto | Vergo: Llevo algo pegado a la cara, ¿verdad? Siempre llevo algo.
monet 110 33 abajo quieto | Monet: La nieve cae más despacio si la miras.
smiley 50 24 abajo quieto | (Una masa violeta se ríe sin boca.)
breed 104 47 izq quieto | (Una fiera blanca con collar. Te enseña los dientes y luego la barriga.)
dugong 80 82 arriba quieto | (Un dugón hace una reverencia y se pone en guardia.)
"""

INTERIORES = {
    "laboratorio": ("laboratorio", """
caesar | Caesar: ¡Shurororo! Bienvenido. No toques nada morado.
aldeano_b | Ayudante: Antes trabajaba en una panadería. También acababa lleno de polvo.
"""),
    "herreria": ("choza", """
aldeano_a | Herrero: No necesito horno. Abro la puerta y ya.
"""),
    "refugio": ("posada", """
chopper_32 | Chopper: ¡He traído mantas para todos! Y una para mi sombrero.
"""),
    "guarderia": ("casa", """
enfermera_nv cura | Maestra: Aquí todos meriendan. Los que curan heridas, primero.
mocha | Mocha: Construimos un muñeco de nieve. Le hemos puesto bufanda y nombre.
sind | Sind: Se llama Paco.
"""),
}

LUCHA = """
caesar | CAESAR | 84 | magico 132 | veneno cielo
vergo | VERGO | 80 | fuerte 118 | acero lucha
vergo_h | VERGO | 82 | tanque 128 | haki acero | vergo
monet | MONET | 78 | magico 116 | hielo cielo
smoker_34 | SMOKER | 80 | tanque 118 | veneno haki | 34:smoker
tashigi_34 | TASHIGI | 74 | rapido 108 | acero | 34:tashigi
law_34 | LAW | 80 | rapido 126 | haki acero | 34:law
kinemon | KINEMON | 82 | fuerte 114 | fuego acero
brownbeard | BROWNBEARD | 86 | tanque 106 | tierra mar
rock | ROCK | 86 | tanque 108 | hielo lucha
scotch | SCOTCH | 86 | fuerte 108 | hielo lucha
smiley | SMILEY | 76 | tanque 110 | veneno
dragon_rojo | DRAGÓN | 90 | fuerte 116 | fuego cielo | dragon_large
breed | BREED | 78 | rapido 100 | normal hielo
centauro | CENTAURO | 80 | normal 98 | tierra | centaur_guard
dragon_peq | DRAGONCITO | 62 | rapido 96 | fuego | dragon_small
"""

PELEAS = """
caesar | Caesar: ¡Llegas justo para el experimento! | Caesar: ¡Mi fórmula! ¡Mi bata! ¡Mi dignidad! | Caesar: ¡Shurororo! Apuntado en la libreta. | Caesar: Voy a dedicarme a los globos.
vergo | Vergo: No tengo nada contra ti. Ni a favor. | Vergo: Se me ha caído la cuchara de la cara. | Vergo: Limpio y rápido. | Vergo: ¿Has visto mis gafas? Ah. Las llevo puestas.
monet | Monet: Te va a entrar sueño. Es normal. | Monet: Qué calor da perder. | Monet: Duerme un poquito. | Monet: Abrígate el cuello.
smoker_34 | Smoker: Pirata es pirata. Aquí y en la nieve. | Smoker: Tch. Hoy no te he visto. | Smoker: Siéntate y calla. | Smoker: Lárgate antes de que me arrepienta.
tashigi_34 | Tashigi: ¡Tu espada! Digo... ¡en guardia! | Tashigi: ¡Otra vez no! | Tashigi: ¿He ganado? ¿De verdad? | Tashigi: Entrenaré más.
law_34 | Law: Dentro de mi sala mando yo. | Law: Bien. Trato hecho. | Law: Te he movido el corazón de sitio. Es broma. | Law: Nos vemos en el siguiente puerto.
kinemon | Kinemon: ¡Un samurái nunca rechaza un duelo! | Kinemon: ¡Mi moño! ¡Honorable victoria! | Kinemon: El fuego también se corta. | Kinemon: Gracias por cuidar del pequeño.
brownbeard | Brownbeard: Aquí no se pasa sin pisar fuerte. | Brownbeard: Me has hecho dar marcha atrás. | Brownbeard: ¡A galope! | Brownbeard: Pasa. Cuidado con el hielo.
rock | Rock: ¿Bola de nieve o puñetazo? | Rock: Era bola de nieve. Me he liado. | Rock: ¡Frío, frío! | Rock: Hazme un muñeco.
scotch | Scotch: Yo soy el fuerte. Díselo a mi hermano. | Scotch: No se lo digas a mi hermano. | Scotch: ¡Se lo voy a contar! | Scotch: Dile que gané yo.
smiley | (La masa violeta se hincha.) | (La masa se encoge hasta caber en un cubo.) | (La masa te deja perdido de gelatina.) | (La masa hace una burbuja.)
dragon_rojo | (El dragón abre un ojo del tamaño de un barril.) | (El dragón estornuda. Parece impresionado.) | (El dragón vuelve a dormirse encima de tu mochila.) | (El dragón te deja rascarle la barbilla.)
breed | (La fiera blanca salta a tu alrededor.) | (La fiera te trae un palo.) | (La fiera te sienta encima de la nieve.) | (La fiera mueve el rabo.)
"""
SALVAJES = ("centauro", "dragon_peq")

RECUERDOS = [("huellas", [("luffy", 92, 178, 2, 12), ("momonosuke", 172, 178, 2, 0)], "La guerra de bolas", [
    "Una vez nevó en mi pueblo. Un solo día. Hicimos la guerra de bolas más grande del mar.",
    "Momonosuke: En el mío también. Gané yo. Bueno, ganó mi chichonera."])]
