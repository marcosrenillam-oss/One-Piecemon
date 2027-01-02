"""Lo que da vida a cada puerto: la tienda, los cofres, las misiones de la gente y la recompensa de Luffy.

- Tienda: provisiones (curas, bayas, repelentes) y mejoras (las que suben una característica). La oferta
  crece con las banderas ganadas. Se paga en berries: los que dan los combates, los cofres y las misiones.
- Cofres: dos por isla y uno azul, escondido (reparto.py les busca sitio). Los azules traen lo mejor: el
  objeto de cada tripulante, carne enorme y cosas que no se venden.
- Misiones: encargos cortos de la gente de las islas.
- Recompensa: sube con cada bandera, cada misión y cada cofre azul; se ve en el cartel de los muelles.

gente.py escribe los guiones con estas tablas; `instalar` cambia el código del juego."""
import json
import os
import re
import textwrap

import arcos
import banderas
import objetos
import reparto

PRIMERA_FLAG = 467                                     # FLAG_OP_467 en adelante: libres (ver gente.banderas_propias)
ULTIMA_FLAG = 687

# objeto: banderas que hacen falta para que lo vendan
PROVISIONES = [("POTION", 0), ("SUPER_POTION", 3), ("HYPER_POTION", 8), ("MAX_POTION", 18), ("FULL_RESTORE", 28),
               ("REVIVE", 4), ("MAX_REVIVE", 30), ("ORAN_BERRY", 0), ("LEMONADE", 5), ("MOOMOO_MILK", 7),
               ("ANTIDOTE", 0), ("PARLYZ_HEAL", 1), ("AWAKENING", 1), ("BURN_HEAL", 2), ("ICE_HEAL", 10),
               ("FULL_HEAL", 12), ("ETHER", 14), ("MAX_ETHER", 24), ("REPEL", 1), ("SUPER_REPEL", 8), ("MAX_REPEL", 18)]
MEJORAS = [("X_ATTACK", 0), ("X_DEFENSE", 0), ("X_SPEED", 1), ("X_SPECIAL", 1), ("X_SP__DEF", 2), ("X_ACCURACY", 2),
           ("DIRE_HIT", 3), ("GUARD_SPEC_", 3), ("HP_UP", 5), ("PROTEIN", 5), ("IRON", 5), ("CARBOS", 5), ("CALCIUM", 5),
           ("ZINC", 5), ("PP_UP", 12), ("RARE_CANDY", 30)]
PRECIOS = {"HP_UP": 4000, "PROTEIN": 4000, "IRON": 4000, "CARBOS": 4000, "CALCIUM": 4000, "ZINC": 4000, "PP_UP": 6000,
           "RARE_CANDY": 9000, "ORAN_BERRY": 60}

SALUDOS = ["¡Provisiones para la travesía!", "¿Qué se te ofrece, capitán?", "¡Pasa, pasa! Todo recién llegado.",
           "Ni un barco sale sin pasar por aquí.", "¡Buen género y mejor precio!", "¿Viaje largo? Llévate de sobra."]

# dos tripulantes que se unen en una isla encuentran lo suyo en la siguiente
DE_QUIEN = {"foosha": "luffy", "orange": "zoro", "cucharon": "usopp", "conomi": "sanji", "loguetown": "nami",
            "alabasta": "chopper", "jaya": "robin", "carambano": "franky", "coral": "brook"}
AZULES = ["RARE_CANDY", "PP_MAX", "NUGGET", "MAX_ELIXIR", "RARE_CANDY", "LIFE_ORB", "NUGGET", "FOCUS_SASH"]
# lo que se lleva puesto: uno de cada, repartidos por el camino
PUESTOS = ["SILK_SCARF", "BLACK_BELT", "MYSTIC_WATER", "METAL_COAT", "QUICK_CLAW", "SOFT_SAND", "AMULET_COIN", "HARD_STONE",
           "SHARP_BEAK", "WIDE_LENS", "POISON_BARB", "CHARCOAL", "LUCKY_EGG", "NEVERMELTICE", "MIRACLE_SEED", "MUSCLE_BAND",
           "MAGNET", "SCOPE_LENS", "TWISTEDSPOON", "SPELL_TAG", "WISE_GLASSES", "SHELL_BELL", "BLACKGLASSES", "FOCUS_BAND",
           "DRAGON_FANG", "EXPERT_BELT", "LEFTOVERS", "METRONOME", "CHOICE_SCARF", "CHOICE_BAND", "CHOICE_SPECS", "KINGS_ROCK"]
# (hasta qué nivel de isla, [(objeto o berries, cuántos)])
SUELTOS = [(20, [("POTION", 3), (600, 1), ("X_ATTACK", 2), ("PEARL", 1), ("ORAN_BERRY", 4)]),
           (40, [("SUPER_POTION", 3), ("REVIVE", 1), ("BIG_PEARL", 1), (2000, 1), ("ETHER", 2), ("STARDUST", 2)]),
           (61, [("HYPER_POTION", 2), ("PROTEIN", 1), ("STAR_PIECE", 1), ("HP_UP", 1), ("ELIXIR", 1), ("CARBOS", 1)]),
           (73, [("REVIVE", 3), ("CALCIUM", 1), ("NUGGET", 1), ("IRON", 1), ("MAX_ETHER", 2), ("ZINC", 1), ("HYPER_POTION", 4)]),
           (200, [("MAX_POTION", 3), ("NUGGET", 2), ("FULL_RESTORE", 2), ("MAX_REVIVE", 2), ("MAX_ELIXIR", 1), ("HP_UP", 2),
                  ("RARE_CANDY", 1)])]

# quien cura en tierra donde no había nadie
CURAN = {"foosha": "vecina", "alvida": "koby", "shells": "rika", "orange": "boodle", "syrup": "mornin", "cucharon": "yosaku",
         "conomi": "nako", "loguetown": "dama", "cabos": "crocus", "whiskey": "nina_w", "cormoran": "enfermera_nv",
         "pompas": "falso_chopper", "nenufar": "sweet_pea", "medialuna": "izo", "merengue": "chiffon", "farolillo": "shinobu",
         "probeta": "atlas", "robledal": "gerd", "castanuela": "violet", "lomoverde": "tristan", "nacar": "sirena_c",
         "dosvientos": "shachi", "concordia": "pell_38", "escamas": "aldeana_a", "tresoficios": "aldeana_a",
         "cencerro": "zenny", "engranaje": "rapanui", "cascabullo": "vecina_46", "arcon": "helmeppo_47",
         "cerrojo": "mr1", "dosfilos": "centauro"}
DESCANSA = "Tenéis mala cara. Descansad un poco, anda."

# Misiones: (isla, quién, qué, con qué, lo que pide, lo que recuerda, lo que agradece, lo que dice después, premio)
#   "trae": objeto y cuántos · "vence": a quién · "azul": el cofre azul de qué isla · "lleva": a qué isla y a quién
MISIONES = [
    ("foosha", "gyoru", "trae", ("ANTIDOTE", 1), "Gyoru: ¡Ay! Me ha picado una medusa. ¿Me traes un antídoto de la tienda?",
     "Gyoru: ¡Cómo escuece! Un antídoto, por favor...", "Gyoru: ¡Uf, qué alivio! Toma, para el camino.",
     "Gyoru: Ya no meto la mano en la red sin mirar.", ("SUPER_POTION", 2)),
    ("foosha", "agricultor", "vence", "higuma", "Me roban las lechugas por la noche. Seguro que es ese bandido del monte.",
     "Sigue ahí arriba, comiéndose mis lechugas.", "¿Lo has echado tú solo? ¡Ten, te lo has ganado!",
     "Hoy no falta ni una lechuga.", 900),
    ("shells", "marinero", "azul", "shells", "Mi abuelo enterró un cofre azul en esta isla y perdió el mapa. ¿Lo buscas?",
     "El cofre azul del abuelo. En algún rincón estará.", "¿Estaba ahí? ¡Con lo que cavé yo! Quédate con todo.",
     "El abuelo escondía muy bien. Hasta las gafas.", ("REVIVE", 2)),
    ("shells", "costurera", "lleva", ("orange", "vecina_o", "¿Un vestido de mi hermana? ¡Ya puedo ir a la fiesta!"),
     "He cosido un vestido para mi hermana, la de Orange Town. ¿Se lo llevas?",
     "Mi hermana vive en Orange Town, cerca del muelle.", "", "Me ha escrito mi hermana. ¡Le queda perfecto!", ("PEARL", 1)),
    ("orange", "hocker", "vence", "buggy", "Hocker: Con esos del circo no hay quien abra la tienda. ¿Les dices algo?",
     "Hocker: Siguen montando jaleo en la plaza.", "Hocker: ¡Silencio, por fin! Esto es para ti.",
     "Hocker: Hoy he vendido tres sacos de pienso.", 1800),
    ("syrup", "chavala", "azul", "syrup", "¡He visto al gato del pañuelo enterrar un cofre azul! ¿Lo encuentras?",
     "El gato miraba mucho a los lados. Busca en un rincón.", "¡Lo sabía! Toma, mi amuleto de la suerte.",
     "El gato me mira mal desde ayer.", ("ETHER", 2)),
    ("cucharon", "carne", "trae", ("LEMONADE", 2), "Carne: ¡Dos mesas piden limonada y no queda! ¿Me traes dos?",
     "Carne: ¡Dos limonadas! ¡Y deprisa, que preguntan!", "Carne: ¡Salvado! Esto no está en la carta.",
     "Carne: La limonada ya la pido por barriles.", ("RARE_CANDY", 1)),
    ("conomi", "nojiko", "lleva", ("loguetown", "hangar", "Hangar: ¡Mandarinas de Conomi! Las mejores del mar."),
     "Nojiko: Tengo un encargo para el sastre de Loguetown: una caja de mandarinas.",
     "Nojiko: La caja es para el sastre de Loguetown.", "", "Nojiko: El sastre quiere otra caja. Que espere.", ("SITRUS_BERRY", 5)),
    ("loguetown", "daddy", "vence", "smoker", "Daddy: Dicen que nadie tose al capitán del puerto. ¿Y tú?",
     "Daddy: El del humo sigue en la plaza.", "Daddy: Buena puntería. Te regalo una mía.",
     "Daddy: Me retiro un día más.", ("SCOPE_LENS", 1)),
    ("cabos", "crocus", "lleva", ("drum", "maria", "María: ¡Semillas del farero! Hacía años que no escribía."),
     "Crocus: Guardo semillas de hierba vital para una amiga de la isla de la nieve. ¿Las llevas?",
     "Crocus: Mi amiga sirve sopa en la isla de la nieve.", "", "Crocus: Ya ha contestado. Dice que nieva. Qué sorpresa.",
     ("REVIVAL_HERB", 3)),
    ("whiskey", "vecino_w", "azul", "whiskey", "En estos montes hay un cofre azul. Yo lo sé porque lo perdí yo.",
     "Era azul. Y estaba lejos de los cactus. Creo.", "¡Ese es! Ya ni me acordaba de lo que había dentro.",
     "Ahora he perdido las llaves.", 3500),
    ("little", "vivi_lg", "vence", "trex", "Vivi: Ese lagarto enorme no nos deja llegar al barco. ¿Puedes con él?",
     "Vivi: Todavía se le oye rugir.", "Vivi: ¡Increíble! Lleva esto, te hará falta.",
     "Vivi: Ahora solo rugen nuestras tripas.", ("HYPER_POTION", 3)),
    ("drum", "aldeana_dr2", "trae", ("FULL_HEAL", 1), "Mi hijo no para de estornudar. Con una Cura Total se le pasaría...",
     "Una Cura Total. Dicen que la venden más adelante.", "¡Ya corre por la nieve! No sé cómo pagarte. Bueno, sí.",
     "Ahora estornudo yo.", ("PROTEIN", 2)),
    ("alabasta", "bailarina_al2", "vence", "mr1", "Hay un hombre de acero en la calle mayor y nadie se atreve a bailar.",
     "El de acero sigue plantado en la calle.", "¡Música! Esto es de parte de toda la taberna.",
     "Ven cuando quieras. Te guardo mesa.", ("MAX_ETHER", 2)),
    ("jaya", "roshio", "azul", "jaya", "Roshio: Me juego lo que quieras a que no encuentras el cofre azul de esta isla.",
     "Roshio: ¿Aún nada? Voy ganando.", "Roshio: Vaya. Una apuesta es una apuesta.",
     "Roshio: No vuelvo a apostar. ¿Te apuestas algo?", 6000),
    ("cormoran", "marley", "vence", "jonathan", "Marley: El comandante revisa mis cuentas mañana. ¿Lo entretienes?",
     "Marley: ¡Mañana ya casi es hoy!", "Marley: ¿Entretenerlo? ¡Lo has tumbado! Me vale.",
     "Marley: Las cuentas siguen sin cuadrar.", 7000),
    ("anillo", "tonjit", "trae", ("MOOMOO_MILK", 3), "Tonjit: Tres botellas de leche y hago queso para un mes. ¿Las traes?",
     "Tonjit: Tres de leche. Las vacas de aquí son altísimas y no llego.", "Tonjit: ¡Este año hay queso! Prueba.",
     "Tonjit: El queso se cura diez años. Vuelve entonces.", ("CALCIUM", 2)),
    ("azud", "nino_w7", "azul", "azud", "Dicen que la marea dejó un cofre azul en lo alto. ¿A que sí?",
     "Si la marea llegó tan arriba... mira arriba.", "¡Lo sabía! Toma, mi dibujo del tren. Y esto.",
     "De mayor buscaré cofres. Con barco propio.", ("ELIXIR", 2)),
    ("penumbra", "risky_2", "vence", "moria", "Sin sombra no puedo salir al sol. La tiene el dueño de la mansión.",
     "El dueño de la mansión sigue riéndose. Se le oye.", "¡El sol! ¡Me da el sol! ¡Y quema! ¡Qué bien!",
     "Me he puesto morena por un lado.", ("HYPER_POTION", 5)),
    ("coral", "rina", "lleva", ("manglares", "disco", "Disco: ¿Una toalla firmada? ¡Empezamos la puja!"),
     "Rina: Un cliente de los manglares se dejó la toalla. Presenta subastas. ¿Se la llevas?",
     "Rina: El de las subastas, en los manglares.", "", "Rina: Quedan cuarenta toallas sin dueño.", 9000),
    ("nenufar", "gloriosa", "trae", ("FULL_HEAL", 2), "Gloriosa: A mi edad una se levanta torcida. Dos Curas Totales y como nueva.",
     "Gloriosa: Dos Curas Totales, criatura. ¡Mi espalda!", "Gloriosa: ¡Mira, hago el pino! Toma, y no lo cuentes.",
     "Gloriosa: Tres vueltas al mundo y voy a por la cuarta.", ("MAX_REVIVE", 2)),
    ("medialuna", "squard", "azul", "medialuna", "Squard: En la bahía hay un cofre azul y nadie duerme buscándolo.",
     "Squard: He contado barcos, olas y piedras. El cofre, no.", "Squard: Por fin. Me voy a dormir.",
     "Squard: Zzz... cuarenta y dos barcos... zzz.", 15000),
    ("nacar", "aldeano_h", "lleva", ("dosfilos", "dugong", "(El dugón se pone la caracola de sombrero. Está encantado.)"),
     "Vendo caracolas que cantan. Una es para un dugón que vive entre hielo y fuego.",
     "El dugón de la isla mitad hielo, mitad fuego.", "", "¿Le ha gustado? ¡Si canta fatal!", ("MAX_ELIXIR", 1)),
    ("castanuela", "abuelo_d", "vence", "diamante", "Abuelo: Hay un presumido en la arena. En mis tiempos ya estaría por el suelo.",
     "Abuelo: Aún presume. Lo oigo desde aquí.", "Abuelo: ¡Así se hace! Mi cinta de gladiador, para ti.",
     "Abuelo: La próxima vez peleo yo. Agárrame el bastón.", ("FOCUS_SASH", 1)),
    ("merengue", "pound", "azul", "merengue", "Pound: Escondí los regalos de mis hijas en un cofre azul. ¿Lo encuentras?",
     "Pound: Un cofre azul, lejos del castillo. Muy lejos.", "Pound: ¡Estaban bien! Gracias. De corazón.",
     "Pound: Les han encantado. Creo. Me lo han contado.", ("RARE_CANDY", 3)),
    ("farolillo", "toko", "trae", ("RARE_CANDY", 1), "Toko: ¡Ja, ja! Mi papá nunca ha comido carne de la grande. ¿Le traes un trozo?",
     "Toko: ¡Ja, ja! Un trozo enorme. ¡Enorme!", "Toko: ¡Ja, ja! ¡Se lo ha comido de un bocado! Ten.",
     "Toko: ¡Ja, ja! Ahora hace chistes de carne.", ("NUGGET", 4)),
    ("robledal", "colon", "vence", "ragnir", "Colon: ¡Hay una ardilla gigante en el árbol! ¡Es la jefa del bosque!",
     "Colon: ¡La ardilla sigue mandando!", "Colon: ¡Entonces ahora el jefe del bosque eres tú!",
     "Colon: Te dejo entrar en la pandilla. De mascota.", ("MAX_POTION", 5)),
]


def _flag(n):
    assert PRIMERA_FLAG + n <= ULTIMA_FLAG, "no quedan banderas libres"
    return "FLAG_OP_%d" % (PRIMERA_FLAG + n)


with open(reparto.RUTA) as _f:
    SITIOS = json.load(_f)


def orden_de_islas(tope):
    """Las islas con cofres, de menos a más nivel (el reparto de tesoros va por ese orden)."""
    return sorted(SITIOS, key=lambda k: (tope(k), k))


COFRES = {}                                            # isla -> [(nombre, x, z, flag, objeto o berries, cuántos)]


def repartir(tope):
    """Qué hay en cada cofre. Las banderas van por el orden alfabético de islas: no cambian al retocar premios."""
    puestos, azules, veces = list(PUESTOS), 0, {}
    fijo = {k: n for n, k in enumerate(sorted(SITIOS))}
    for k in orden_de_islas(tope):
        fila = []
        for hueco, nombre in enumerate(("cofre1", "cofre2", "secreto")):
            if nombre not in SITIOS[k]:
                continue
            x, z = SITIOS[k][nombre]
            if nombre == "secreto":
                if k in DE_QUIEN:
                    cosa = (objetos.DE_LA_BANDA[DE_QUIEN[k]][0], 1)
                else:
                    cosa = (AZULES[azules % len(AZULES)], 1 + (tope(k) > 80))
                    azules += 1
            elif nombre == "cofre2" and puestos:
                cosa = (puestos.pop(0), 1)
            else:
                lista = next(l for hasta, l in SUELTOS if tope(k) < hasta)
                n = veces[id(lista)] = veces.get(id(lista), -1) + 1
                cosa = lista[n % len(lista)]
            fila.append((nombre, x, z, _flag(3 * fijo[k] + hueco), *cosa))
        COFRES[k] = fila
    assert len(SITIOS) * 3 <= 141


def flag_de_cofre(isla):
    return next(c[3] for c in COFRES[isla] if c[0] == "secreto")


FLAGS_DE_MISION = {m[:2]: (_flag(141 + 2 * n), _flag(142 + 2 * n)) for n, m in enumerate(MISIONES)}
DESTINOS = {m[3][:2]: m for m in MISIONES if m[2] == "lleva"}
assert len(FLAGS_DE_MISION) == len(MISIONES)


def renglones(texto, ancho=38):
    return textwrap.wrap(texto, ancho)


def nombre_de(objeto, cuantos, num=None):
    """«3 Pociones», «una Perla»."""
    numero = NUMEROS[objeto]
    n, fem = {**objetos.OBJETOS, **{NUMEROS[d[0]]: d[1:3] for d in objetos.DE_LA_BANDA.values()}}[numero][:2]
    return "%d %s" % (cuantos, objetos._plural(n)) if cuantos > 1 else "%s %s" % ("una" if fem else "un", n)


NUMEROS = {}


class Guiones:
    """Escribe los guiones de una isla con las funciones de gente.escribir."""

    def __init__(self, nuevo, fuente, mensaje, ident, flag_de_duelo):
        self.nuevo, self.fuente, self.mensaje, self.ident, self.flag_de_duelo = nuevo, fuente, mensaje, ident, flag_de_duelo

    def di(self, texto):
        lineas = renglones(texto) if isinstance(texto, str) else texto
        return "\tNPCMsg %s\n\tWaitButton\n\tCloseMsg\n" % self.mensaje(lineas)

    FIN = "\tReleaseAll\n\tEnd\n"

    def fin(self, cura):
        return (self.di(DESCANSA) + "\tHealParty\n\tPlayFanfare SEQ_ME_ASA\n\tWaitFanfare\n" if cura else "") + self.FIN

    def da(self, objeto, cuantos=1):
        """Entrega berries (si es un número) u objetos, con su fanfarria."""
        if isinstance(objeto, int):
            return ("\tAddMoney %d\n\tPlayFanfare SEQ_ME_ITEM\n\tNPCMsg %s\n\tWaitFanfare\n\tWaitButton\n\tCloseMsg\n"
                    % (objeto * cuantos, self.mensaje(["¡Recibes %d berries!" % (objeto * cuantos)])))
        return ("\tGiveItem ITEM_%s, %d, VAR_SPECIAL_RESULT\n\tPlayFanfare SEQ_ME_ITEM\n\tNPCMsg %s\n\tWaitFanfare\n"
                "\tWaitButton\n\tCloseMsg\n" % (objeto, cuantos, self.mensaje(renglones("¡Recibes %s!" % nombre_de(objeto, cuantos)))))

    def tienda(self, n):
        nombre = self.nuevo()
        saludo = [SALUDOS[n % len(SALUDOS)]]
        menu = ("%s_menu:\n\tTouchscreenMenuHide\n\tMenuInit 1, 1, 0, 1, VAR_SPECIAL_RESULT\n" % nombre
                + "".join("\tMenuItemAdd %s, 255, %d\n" % (self.mensaje([t]), k)
                          for k, t in enumerate(("PROVISIONES", "MEJORAS", "VENDER", "ADIÓS")))
                + "\tMenuExec\n\tCompare VAR_SPECIAL_RESULT, 0\n\tGoToIfEq %s_a\n\tCompare VAR_SPECIAL_RESULT, 1\n"
                  "\tGoToIfEq %s_b\n\tCompare VAR_SPECIAL_RESULT, 2\n\tGoToIfEq %s_c\n" % ((nombre,) * 3)
                + "\tTouchscreenMenuShow\n\tCloseMsg\n" + self.di("¡Buen viento, capitán!") + self.FIN)
        otra = self.mensaje(["¿Algo más?"])
        self.fuente.append(
            "%s:\n\tPlaySE SEQ_SE_DP_SELECT\n\tLockAll\n\tFacePlayer\n\tNPCMsg %s\n" % (nombre, self.mensaje(saludo)) + menu
            + "\n%s_a:\n\tCloseMsg\n\tSetVar VAR_SPECIAL_x8004, 0\n\tMartBuy VAR_SPECIAL_x8004\n\tGoTo %s_mas\n" % (nombre, nombre)
            + "\n%s_b:\n\tCloseMsg\n\tSetVar VAR_SPECIAL_x8004, 1\n\tMartBuy VAR_SPECIAL_x8004\n\tGoTo %s_mas\n" % (nombre, nombre)
            + "\n%s_c:\n\tCloseMsg\n\tMartSell\n\tGoTo %s_mas\n" % (nombre, nombre)
            + "\n%s_mas:\n\tNPCMsg %s\n\tGoTo %s_menu\n" % (nombre, otra, nombre))

    def cofre(self, ficha, flag, objeto, cuantos, azul):
        nombre = self.nuevo()
        self.fuente.append(
            "%s:\n\tLockAll\n\tPlaySE SEQ_SE_DP_DOOR\n" % nombre
            + (self.di("¡Un cofre azul! Solo hay uno en cada isla.") if azul else "") + "\tSetFlag %s\n" % flag
            + self.da(objeto, cuantos) + "\tHidePerson %s\n" % ficha + self.FIN)

    def recompensa(self):
        """El renglón del cartel del muelle: cuánto ofrecen por Luffy."""
        return ("\tOpRecompensa VAR_SPECIAL_RESULT\n\tBufferInt 0, VAR_SPECIAL_RESULT\n"
                + self.di(["SE BUSCA. Por el del sombrero de paja:", "{STRVAR_1 52, 0, 0} millones de berries."]))

    def mision(self, m, cura=False):
        """Quien hace el encargo (y cura, si es de los que curan)."""
        _, _, tipo, con, pide, recuerda, gracias, despues, premio = m
        acepta, hecha = FLAGS_DE_MISION[m[:2]]
        nombre = self.nuevo()
        s = ("%s:\n\tPlaySE SEQ_SE_DP_SELECT\n\tLockAll\n\tFacePlayer\n\tGoToIfSet %s, %s_hecha\n" % (nombre, hecha, nombre)
             + "\tGoToIfSet %s, %s_mira\n" % (acepta, nombre) + self.di(pide) + "\tSetFlag %s\n" % acepta)
        fin_mision = self.fin(cura)
        if tipo == "lleva":
            s += self.di("(Te llevas el encargo.)") + fin_mision + "\n%s_mira:\n" % nombre + self.di(recuerda) + fin_mision
        else:
            entrega = self.di(gracias) + "\tSetFlag %s\n" % hecha + self.da(*(premio if isinstance(premio, tuple) else (premio,)))
            if tipo == "trae":
                objeto, cuantos = con
                prueba = "\tHasItem ITEM_%s, %d, VAR_SPECIAL_RESULT\n\tCompare VAR_SPECIAL_RESULT, 1\n\tGoToIfEq %s_da\n" % (objeto, cuantos, nombre)
                entrega = "\tTakeItem ITEM_%s, %d, VAR_SPECIAL_RESULT\n" % (objeto, cuantos) + entrega
            else:
                flag = flag_de_cofre(con) if tipo == "azul" else self.flag_de_duelo(con)
                prueba = "\tGoToIfSet %s, %s_da\n" % (flag, nombre)
            # si ya lo tiene al aceptar, se cierra en la misma conversación
            s += prueba + fin_mision + "\n%s_mira:\n" % nombre + prueba + self.di(recuerda) + fin_mision
            s += "\n%s_da:\n" % nombre + entrega + fin_mision
        self.fuente.append(s + "\n%s_hecha:\n" % nombre + self.di(despues) + fin_mision)

    def destino(self, m, lineas, cura=False):
        """Quien recibe el encargo de otra isla; si no lo llevas, dice lo de siempre."""
        acepta, hecha = FLAGS_DE_MISION[m[:2]]
        premio = m[8]
        nombre = self.nuevo()
        self.fuente.append(
            "%s:\n\tPlaySE SEQ_SE_DP_SELECT\n\tLockAll\n\tFacePlayer\n\tGoToIfSet %s, %s_normal\n\tGoToIfSet %s, %s_recibe\n"
            % (nombre, hecha, nombre, acepta, nombre)
            + "%s_normal:\n" % nombre + self.di(lineas) + self.fin(cura)
            + "\n%s_recibe:\n" % nombre + self.di(m[3][2]) + "\tSetFlag %s\n" % hecha
            + self.da(*(premio if isinstance(premio, tuple) else (premio,))) + self.fin(cura))


# ---- los cofres: de la lámina de recursos del paquete 17, en dos huecos de objetos quietos del mapa ----
LAMINA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "heartgold", "laminas", "cofres.webp")
DIBUJOS = {"cofre": ("cut_tree", 0), "cofre_azul": ("item_ball", 1)}
MUNECOS = {"cofre": "SPRITE_TREE", "cofre_azul": "SPRITE_MONSTARBALL"}


def dibujar(phg):
    import numpy as np
    from PIL import Image
    lamina = Image.open(LAMINA).convert("RGBA")
    ancho = lamina.width // 2
    for archivo, n in DIBUJOS.values():
        im = lamina.crop((n * ancho, 0, (n + 1) * ancho, lamina.height))
        im = im.crop(im.getbbox())
        alto = 18
        im = im.resize((round(im.width * alto / im.height), alto), Image.BOX)
        a = np.array(im)
        dentro = a[..., 3] > 110
        rgb = Image.fromarray(a[..., :3]).quantize(15, dither=Image.NONE)
        idx = np.where(dentro, np.array(rgb) + 1, 0).astype(np.uint8)
        pal = np.array(rgb.getpalette()[:45] + [0] * 45)[:45].reshape(15, 3)
        hoja = np.zeros((32, 32), np.uint8)
        y, x = 32 - 3 - alto, (32 - idx.shape[1]) // 2
        hoja[y:y + alto, x:x + idx.shape[1]] = idx
        out = Image.fromarray(hoja, "P")
        out.putpalette([248, 0, 248] + pal.ravel().tolist())
        out.save(os.path.join(phg, "files", "fielddata", "field_sprites", "objects", archivo + ".png"), bits=4)
    ruta = os.path.join(phg, "asm", "overlay_01_sprite_data.s")
    s = open(ruta).read()
    linea = "\t.short SPRITE_MONSTARBALL, MMODEL_MONSTARBALL, 0x020 | (1 << 10)"
    assert s.count(linea) == 1
    open(ruta, "w").write(s.replace(linea, linea.replace("1 <<", "0 <<")))


def preparar(phg):
    """Los números de los objetos, para poder nombrarlos."""
    with open(os.path.join(phg, "include", "constants", "items.h")) as f:
        NUMEROS.update((n, int(v)) for n, v in re.findall(r"#define ITEM_(\w+)\s+(\d+)\b", f.read()))


# ---- el código del juego ----
# lo que ofrecen por Luffy, en millones, según las banderas que lleve
RECOMPENSA = [0, 3, 5, 8, 12, 18, 25, 30, 35, 45, 60, 80, 100, 120, 140, 160, 175, 190, 205, 220, 240, 260, 285, 300, 320,
              340, 360, 380, 400, 450, 500, 560, 620, 700, 800, 900, 1000, 1200, 1400, 1600, 1800, 2000, 2300, 2600, 3000, 3200]


def instalar(phg):
    dibujar(phg)
    cuantas = len(banderas.NOMBRES)
    ruta = os.path.join(phg, "src", "scrcmd_mart.c")
    s = open(ruta).read()
    i, j = s.index("struct BadgeMartItems {"), s.index("BOOL ScrCmd_MartSell(")
    tabla = lambda nombre, l: "static const u16 %s[][2] = {\n%s};\n\n" % (nombre, "".join("    { ITEM_%s, %d },\n" % x for x in l))
    assert cuantas < len(RECOMPENSA)
    s = (s[:i] + "// One-Piecemon: tienda de los puertos y recompensa (op_tools/heartgold/puerto.py)\n"
         + tabla("sOpProvisiones", PROVISIONES) + tabla("sOpMejoras", MEJORAS)
         + "static const u16 sOpRecompensa[] = { %s };\n" % ", ".join(map(str, RECOMPENSA))
         + "static const u16 sOpMerito[][2] = {\n%s};\n\n" % "".join(
             "    { %s, %d },\n" % x for x in [(h, 1) for _, h in FLAGS_DE_MISION.values()]
             + [(c[3], 2) for l in COFRES.values() for c in l if c[0] == "secreto"])
         + """u32 OpBanderas(SaveData *saveData);
u32 OpRecompensa(SaveData *saveData);
BOOL ScrCmd_OpRecompensa(ScriptContext *ctx);

u32 OpBanderas(SaveData *saveData) {
    u32 i, n = 0;

    for (i = 0; i < %d; i++) {
        if (i < 16 ? PlayerProfile_TestBadgeFlag(Save_PlayerData_GetProfile(saveData), i)
                   : Save_VarsFlags_CheckFlagInArray(Save_VarsFlags_Get(saveData), %d + i - 16)) {
            n++;
        }
    }
    return n;
}

u32 OpRecompensa(SaveData *saveData) {
    u32 i, n = sOpRecompensa[OpBanderas(saveData)];

    for (i = 0; i < NELEMS(sOpMerito); i++) {
        if (Save_VarsFlags_CheckFlagInArray(Save_VarsFlags_Get(saveData), sOpMerito[i][0])) {
            n += sOpMerito[i][1];
        }
    }
    return n;
}

BOOL ScrCmd_OpRecompensa(ScriptContext *ctx) {
    *ScriptGetVarPointer(ctx) = OpRecompensa(ctx->fieldSystem->saveData);
    return FALSE;
}

BOOL ScrCmd_MartBuy(ScriptContext *ctx) {
    u16 cual = ScriptGetVar(ctx);
    const u16(*lista)[2] = cual ? sOpMejoras : sOpProvisiones;
    u32 i, n = 0, cuantos = cual ? NELEMS(sOpMejoras) : NELEMS(sOpProvisiones);
    u32 llevas = OpBanderas(ctx->fieldSystem->saveData);
    u16 items[64];

    for (i = 0; i < cuantos; i++) {
        if (llevas >= lista[i][1]) {
            items[n++] = lista[i][0];
        }
    }
    items[n] = 0xFFFF;
    Mart_Init(ctx->taskman, ctx->fieldSystem, items, MART_TYPE_NORMAL, MART_BUY, 0, 0);
    return TRUE;
}

""" % (cuantas, banderas.PRIMER_FLAG) + s[j:])
    for h in ("constants/flags.h", "player_data.h", "save.h"):
        if '#include "%s"' % h not in s and os.path.exists(os.path.join(phg, "include", h)):
            s = s.replace('#include "constants/items.h"', '#include "constants/items.h"\n#include "%s"' % h, 1)
    open(ruta, "w").write(s)

    # el comando OpRecompensa (como OpRelevo, en relevo.py)
    ruta = os.path.join(phg, "src", "data", "fieldmap", "script_cmd_table.h")
    t = open(ruta).read()
    ini = t.index("gScriptCmdTable[] = {")
    fin = t.index("\n};", ini)
    cuerpo = re.sub(r"//[^\n]*|/\*.*?\*/", "", t[t.index("{", ini) + 1:fin], flags=re.S)
    opcode = sum(1 for x in cuerpo.split(",") if x.strip())
    t = t[:fin] + "\n    ScrCmd_OpRecompensa," + t[fin:]
    ini = t.index("const ScrCmdFunc gScriptCmdTable[]")
    open(ruta, "w").write(t[:ini] + "BOOL ScrCmd_OpRecompensa(ScriptContext *ctx);\n\n" + t[ini:])
    ruta = os.path.join(phg, "asm", "macros", "script.inc")
    t = open(ruta).read()
    marca = "\t.endif // ASM_SCRIPT_INC" if "\t.endif // ASM_SCRIPT_INC" in t else ".endif"
    fin = t.rindex(marca)
    open(ruta, "w").write(t[:fin] + "\t.macro OpRecompensa resultado\n\t.short %d\n\t.short \\resultado\n\t.endm\n\n" % opcode + t[fin:])

    ruta = os.path.join(phg, "files", "itemtool", "itemdata", "item_data.csv")
    filas = open(ruta).read().split("\n")
    precio = filas[0].split(",").index("price")
    for i, f in enumerate(filas):
        c = f.split(",")
        if c[0][5:] in PRECIOS:
            c[precio] = str(PRECIOS[c[0][5:]])
            filas[i] = ",".join(c)
    open(ruta, "w").write("\n".join(filas))
    objetos._mensajes(phg, "0435", MOSTRADOR)
    print("puertos: %d tiendas, %d cofres, %d misiones" % (len(SITIOS), sum(map(len, COFRES.values())), len(MISIONES)))


MOSTRADOR = {
    1: "¡Vuelve cuando quieras!", 2: ["¿Seguro?\n", "Bueno, aquí estaremos."], 3: "¡Hasta la próxima!",
    6: ["¿Quieres algo más? {YESNO 0}"], 7: "¿Quieres algo más? {YESNO 0}", 8: "¿Quieres algo más? {YESNO 0}",
    10: "¿Quieres algo más? {YESNO 0}", 11: "No te llegan los berries.",
    12: ["¿{STRVAR_1 8, 0, 0}? Muy bien.\n", "¿Cuántas unidades?"],
    14: ["Por {STRVAR_1 51, 0, 0}, son\n", "{STRVAR_1 55, 1, 0} berries. ¿Hace?"],
    15: ["¡Aquí tienes! ¡Gracias!{WAIT 1}\r", "Guardas {STRVAR_1 8, 0, 0}\n", "en {STRVAR_1 27, 1, 0}."],
    16: "No te cabe nada más.", 17: "SALIR", 18: "B {STRVAR_1 53, 0, 0}",
    25: "¡Por hoy no queda más!", 26: "¡Eso ya lo tienes!", 30: "Berries", 31: "B {STRVAR_1 55, 0, 0}",
    35: "Llevas:", 38: "B {STRVAR_1 55, 0, 0}", 42: "COMPRAR", 46: ["¿Te llevas\n", "{STRVAR_1 8, 0, 0}?"],
    49: ["¡Aquí tienes!\n", "¡Vuelve cuando quieras! {WAIT 1}"],
}
