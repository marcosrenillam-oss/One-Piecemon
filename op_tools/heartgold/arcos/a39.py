"""Arco 39: Isla Farolillo, de diseño propio. Cuatro tierras alrededor de una ciudad con pagoda: las
huertas, la nieve, la cantera y el puerto; y, al otro lado de un puente, un peñón rojo con un castillo."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "farolillo", "Isla Farolillo", (17, 55)
MUSICA, FONDO = "SEQ_GS_C_ENJU", "FOREST"
JEFES = "kaido | Kaido | Kaido"
FONDOS = {"fortaleza": "BATTLE_CASTLE"}


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(54, 48, 48, 42, semilla=82, playa=3, onda=0.06)
    # ---- el peñón rojo de levante
    o.mancha(108, 30, 14, 21, "o", 9, 0.07)
    o.mancha(108, 24, 11, 10, "#", 4, 0.03)
    o.grande(I.CASTILLO, 108, 23, (101, 15, 116, 27), "fortaleza", (107, 27))
    o.pon(I.ANTORCHA, (100, 29), (115, 29), (102, 36), (113, 36), (104, 43), (111, 43))
    o.pon(I.ROCA_PARDA, (97, 37), (117, 39), (108, 47), (117, 22))
    # ---- la ciudad de la pagoda
    o.mancha(56, 24, 15, 9, "M", 5, 0.06)
    o.mancha(56, 25, 9, 6, "#", 5, 0.03)
    o.mancha(56, 48, 24, 15, "#", 6, 0.03)
    o.caja(53, 28, 59, 40, "#")
    o.grande(I.PAGODA, 56, 24, (52, 19, 60, 25), "pagoda", (56, 25))
    o.pon(I.ESTATUA, (50, 27), (62, 27))
    o.pon(I.ANTORCHA, (52, 33), (60, 33), (52, 38), (60, 38))
    for x, k, modelo, nombre in ((40, 43, I.CASA_AZUL, "casa_te"), (48, 41, I.CASA_PIZARRA, None),
                                 (66, 41, I.CASA_PIZARRA, None), (73, 44, I.CASA_AZUL, "dojo"),
                                 (39, 54, I.CASA_PIZARRA, None), (47, 58, I.CASA_AZUL, "posada"),
                                 (66, 58, I.CASA_AZUL, None), (74, 54, I.CASA_PIZARRA, None)):
        p.casa(modelo, x, k, nombre)
    o.fuente(56, 48)
    o.puestos(I.PUESTO_FRUTA, (48, 49))
    o.puestos(I.PUESTO_FLORES, (65, 49))
    o.pon(I.MACETA, (44, 46), (69, 46), (52, 55), (61, 55), (44, 52), (69, 52))
    o.faroles((52, 43), (61, 43), (52, 60), (61, 60), (82, 42), (82, 48))
    # ---- las huertas de poniente, en cuadros con sus lindes
    o.caja(13, 36, 33, 56, ":", solo=".")
    for x in (14, 21, 28):
        for z in (37, 43, 49):
            o.caja(x, z, x + (6 if x < 28 else 5), z + 5, "h", solo=":")
    for x, k, nombre in ((16, 32, None), (24, 31, "choza"), (20, 62, None)):
        p.casa(I.CHOZA, x, k, nombre)
    o.senda([(23, 33), (34, 34), (34, 46), (40, 48)], ":", 2, solo=".,fFa")
    # ---- la tierra de la nieve, al noreste
    o.mancha(79, 24, 13, 13, "n", 7, 0.07)
    o.pinar((68, 14, 78, 24), (82, 26, 90, 34), dens=.6)
    o.pon(I.PEDESTAL, (76, 27), (79, 27), (82, 27), (76, 31), (79, 31), (82, 31))
    o.senda([(78, 42), (74, 34)], ":", 2, solo=".,fFan")
    # ---- la cantera vallada del suroeste
    o.mancha(28, 72, 15, 9, "M", 9, 0.06)
    o.mancha(29, 73, 10, 6, "#", 9, 0.03)
    o.caja(36, 70, 46, 74, "#")
    o.grande(I.ATALAYA, 24, 71, (22, 68, 26, 72))
    o.pon(I.ROCA_GRIS, (30, 69), (33, 77), (23, 76), (28, 78))
    o.pon(I.TRONCOS, (32, 73), huella=((0, 0), (1, 0)))
    # ---- el puerto y los caminos
    o.caja(54, 60, 59, 82, "#", solo=".a,fF")
    o.caja(48, 76, 70, 82, "#", solo=".a,fF")
    o.muelle(54, 82, 59, 95)
    o.muelle(66, 80, 69, 90)
    p.casa(I.CASA_AZUL, 65, 75, "almacen")
    o.senda([(76, 47), (96, 44), (106, 40)], "#", 3, solo=".a,fFo")
    o.caja(90, 42, 104, 47, "=", solo="~")
    o.caja(105, 30, 110, 44, "#", solo="o")
    # ---- arboledas
    o.bosques((34, 16, 42, 30), (74, 60, 90, 74), (38, 62, 52, 68), (78, 50, 88, 58), (8, 24, 14, 34), (14, 58, 17, 64))
    o.hierba((62, 62, 72, 70), (40, 30, 50, 36), (70, 76, 82, 81))
    o.carteles((52, 80), (51, 41), (35, 44), (76, 39), (47, 73), (88, 41))
    o.prado((6, 8, 98, 92), dens=.28)
    return o.fin()


CARTELES = (
    (52, 80, "Isla Farolillo. Se descalza uno al entrar. Y al salir se busca los zapatos."),
    (51, 41, "Pagoda. Se sube en silencio y se baja corriendo."),
    (35, 44, "Huertas. El arroz crece mejor si se le canta."),
    (76, 39, "Ladera blanca. Aquí descansan las espadas."),
    (47, 73, "Cantera. Prohibido salir con piedras en los bolsillos."),
    (88, 41, "Peñón del Cuerno. No cruce. En serio."),
)

GENTE = """
tama 24 35 der | Tama: ¡Si te comes mi bollo, serás mi amigo para siempre! Es la regla.
toko 51 52 der | Toko: ¡Ja, ja, ja! Perdona. ¡Ja, ja! Es que me río.
yasuie 49 51 izq quieto | Yasuie: Cuento chistes malos para que los demás parezcan buenos.
hiyori 62 46 abajo quieto | Hiyori: Toco una canción que aprendí de pequeña. Se me olvida el final a propósito.
shinobu 44 60 der quieto | Shinobu: Un ninja no envejece. Madura.
momo_a 56 30 abajo quieto | Momonosuke: He crecido de golpe. Me doy en todas las puertas.
kinemon 60 52 izq quieto | Kinemon: ¡Bienvenido a mi tierra! ¡Aquí hasta la sopa tiene honor!
kawamatsu 66 84 arriba quieto | Kawamatsu: ¡Kappappa! El agua de este puerto está deliciosa para pensar.
hyogoro 30 75 abajo quieto | Hyogoro: De joven partía piedras con la mirada. Ahora uso gafas.
inuarashi_s 72 30 der quieto | Inuarashi: La luna nos sienta bien a los dos. No se lo digas a él.
nekomamushi_s 84 29 izq quieto | Nekomamushi: ¡Luna llena, ronroneo! ¡Hoy no duerme nadie!
marco_h 40 70 izq quieto | Marco: Desde el aire se ven todas las huertas. Parecen una manta.
momo_dg 82 79 arriba quieto | (Un dragón rosa enorme. Tiene miedo a las alturas.)
speed 30 58 der | Speed: Galopo los lunes. Los martes, agujetas.
"""

INTERIORES = {
    "pagoda": ("santuario", """
orochi | Orochi: ¡Ocho cabezas piensan mejor que una! Y comen más.
hiyori | Hiyori: Esta casa esperó veinte años a que alguien abriera las ventanas.
"""),
    "casa_te": ("cafe", """
toko | Toko: ¡El té quema! ¡Ja, ja, ja!
aldeano_b | Cliente: Llevo tres horas de rodillas. No me siento las piernas.
"""),
    "dojo": ("teatro", """
zoro_32 | Zoro: Una buena espada te elige a ti. Las malas también. Ese es el problema.
"""),
    "posada": ("posada", """
shinobu cura | Posadera: El futón está caliente y la sopa también. No los confundas.
"""),
    "choza": ("choza", """
tama | Tama: Mi maestro dice que el hambre se engaña con agua. Yo prefiero engañarla con arroz.
"""),
    "almacen": ("almacen", """
usopp_32 | Usopp: ¡Ocho mil barriles he contado! Bueno, ocho.
"""),
    "fortaleza": ("teatro", """
numero_a | (Un gigante rosa aplaude sin ritmo.)
"""),
}

LUCHA = """
kaido | KAIDO | 94 | tanque 156 | haki tierra
kaido_d | KAIDO | 92 | fuerte 162 | cielo fuego | kaido
king | KING | 90 | rapido 140 | fuego cielo
king_p | KING | 88 | rapido 146 | fuego cielo | king
queen | QUEEN | 88 | tanque 132 | veneno rayo
queen_b | QUEEN | 94 | tanque 140 | veneno tierra | queen
whoswho | WHOS WHO | 80 | rapido 120 | normal fuego
whoswho_t | WHOS WHO | 86 | fuerte 128 | normal | whoswho
maria | B. MARIA | 84 | magico 120 | veneno fuego | black_maria
maria_a | B. MARIA | 86 | magico 126 | veneno | black_maria
ulti | ULTI | 74 | fuerte 122 | lucha
ulti_d | ULTI | 86 | fuerte 128 | tierra lucha | ulti
pageone_e | PAGE ONE | 88 | fuerte 124 | mar tierra | pageone
sasaki_t | SASAKI | 88 | tanque 126 | tierra planta | sasaki
orochi_h | OROCHI | 90 | tanque 122 | veneno sombra | orochi
yamato | YAMATO | 76 | rapido 138 | hielo haki
marco_39 | MARCO | 78 | tanque 134 | fuego cielo | marco
kid_39 | KID | 82 | fuerte 134 | acero rayo | kid
denjiro | DENJIRO | 78 | rapido 124 | acero sombra
numero_b | NÚMERO | 92 | tanque 104 | tierra | number_npc
"""
COMO = {"pageone": "pageone_e", "sasaki": "sasaki_t", "orochi_h": "orochi_h"}

PELEAS = """
kaido | Kaido: ¿Otro que viene a despertarme? Ponte cómodo. | Kaido: Ja... ja, ja. Hacía años que no me caía de culo. | Kaido: Wororo. Vuelve con más gente. | Kaido: Déjame dormir la siesta.
king | King: No hace falta que sepas nada de mí. | King: Hacía mucho que no me quitaban la máscara. | King: Ceniza. | King: Cierra la puerta. Hay corriente.
queen | Queen: ¡Música! ¡Luces! ¡Funk! | Queen: ¡Me habéis desafinado! | Queen: ¡Ese es mi público! | Queen: No estoy gordo. Es músculo que descansa.
whoswho | Who's-Who: Un tigre no avisa. Yo sí, por educación. | Who's-Who: Miau. Digo, grr. | Who's-Who: Siete vidas me sobran. | Who's-Who: Busco un sitio al sol.
maria | Black Maria: Ven, ven. Mi tela es de la mejor seda. | Black Maria: Qué modales. Me has hecho un siete. | Black Maria: Atrapado. | Black Maria: Otra noche será, guapo.
ulti | Ulti: ¡A que te doy un cabezazo! ¡A que sí! | Ulti: ¡Ay! ¡Pe-tan, me han pegado! | Ulti: ¡Cabezazo! | Ulti: Tengo un chichón del tamaño de Pe-tan.
pageone | Page One: Mi hermana no está mirando, ¿verdad? | Page One: No se lo cuentes a mi hermana. | Page One: ¡Díselo a mi hermana! | Page One: No me llaméis Pe-tan.
sasaki | Sasaki: Tres cuernos y ninguna paciencia. | Sasaki: Se me ha partido el del medio. | Sasaki: ¡Embestida! | Sasaki: Me quedan dos cuernos.
yamato | Yamato: ¡Soy Oden! Bueno, soy Yamato. ¡Da igual, peleemos! | Yamato: ¡Así pelean los que van a ver el mundo! | Yamato: ¡Otra, otra! | Yamato: Lo apunto en mi diario.
marco_39 | Marco: Te arde la mirada. A mí me arde el resto. | Marco: Me curo enseguida. Lo del orgullo tarda más. | Marco: Buen vuelo. | Marco: Cuida de tus amigos, ¿eh?
kid_39 | Kid: ¡Yo iba primero! ¡Siempre voy primero! | Kid: ¡Esta no cuenta! | Kid: ¡Chatarra! | Kid: ¡La próxima vez, en el mar!
denjiro | Denjiro: Sonrío mucho. No significa nada. | Denjiro: Esta sonrisa sí es de verdad. | Denjiro: Dormirás bien. | Denjiro: Guarda mi secreto.
"""
GENTE += """
kaido 108 31 abajo quieto | Kaido: Este peñón es mío. El mar también. Y el cielo lo estoy pagando a plazos.
king 105 37 der quieto | King: Un paso más y hace calor.
queen 111 39 izq quieto | Queen: ¿Entradas? ¿Tienes entrada?
whoswho 95 45 der quieto | Who's-Who: Yo cobro el puente.
maria 99 32 der quieto | Black Maria: Siéntate conmigo. Hay ocho patas para abrazarte.
ulti 86 45 izq quieto | Ulti: ¿Qué miras? ¿Qué miras? ¿QUÉ MIRAS?
pageone 88 48 izq quieto | Page One: No le hagas caso. Yo llevo años intentándolo.
sasaki 44 71 der quieto | Sasaki: De la cantera solo sale grava.
yamato 76 23 abajo quieto | Yamato: ¡La nieve! ¡He salido a ver la nieve!
marco_39 36 36 izq quieto | Marco: Aquí plantan, allí riegan y yo vigilo el cielo.
kid_39 50 79 der quieto | Kid: ¡Ese barco aparca fatal!
denjiro 65 53 izq quieto | Denjiro: Buenas noches. ¿Que es de día? Para mí, no.
"""
FASES = {"kaido": [("kaido_d", "Kaido: Arriba hay más sitio. ¡Sube, si te atreves!")],
         "king": [("king_p", "King: Alas fuera.")],
         "queen": [("queen_b", "Queen: ¡Y ahora, el cuello más largo del espectáculo!")],
         "whoswho": [("whoswho_t", "Who's-Who: Mira qué colmillos.")],
         "maria": [("maria_a", "Black Maria: Ocho patas, ni una más.")],
         "ulti": [("ulti_d", "Ulti: ¡CABEZA DURA!")]}
SALVAJES = ("numero_b",)

RECUERDOS = [("noche", [("luffy", 92, 178, 2, 12), ("momonosuke", 172, 178, 2, 0)], "Farolillos en el agua", [
    "Cada año, en mi pueblo, echábamos un farolillo al mar por cada barco que había salido.",
    "Momonosuke: Aquí los soltamos al cielo. Así los ve también el que se ha perdido."])]
