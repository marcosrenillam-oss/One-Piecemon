#!/usr/bin/env python3
"""Gente, carteles, puertas y textos de cada mapa de One-Piecemon.

Los diálogos son originales (charla de pueblo). Con cada mapa se escriben sus cuatro
ficheros del juego: eventos (json), guion (.s), constantes (.h) y textos (json).

    python3 gente.py CARPETA_DE_POKEHEARTGOLD
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import banderas
import arcos
import duelos
import puerto
import refugio
import munecos
import pulsera
import barcos
import fieras
import oceano
import paisaje
from islas import ISLAS, SUBIDA

ARRIBA, ABAJO, IZQUIERDA, DERECHA = 0, 1, 2, 3
QUIETO, MIRA = 0, 2

# jefe vencido -> (quién se une a la banda, su especie y su nivel, nombre)
UNE = {
    "morgan": ("zoro", "BEEDRILL", 16, "Zoro"), "klahadore": ("usopp", "PIDGEOTTO", 24, "Usopp"),
    "krieg": ("sanji", "PIDGEOT", 28, "Sanji"), "arlong": ("nami", "PIDGEY", 32, "Nami"),
    "wapol": ("chopper", "MEOWTH", 58, "Chopper"), "crocodile": ("robin_al", "DROWZEE", 68, "Robin"),
    "garp_v": ("franky", "LINOONE", 89, "Franky"), "moria": ("brook", "WURMPLE", 94, "Brook"),
}

# Los jefes que hacen de «líderes de gimnasio», en orden: (jefe, isla, nombre, tope de nivel en
# esa isla). Vencer al de posición k da la bandera pirata k (medalla k del juego) y sin ella no
# se puede zarpar hacia delante desde su isla.
JEFES = [("higuma", "foosha", "Higuma"), ("alvida", "alvida", "Alvida"), ("morgan", "shells", "Morgan"),
         ("buggy", "orange", "Buggy"), ("klahadore", "syrup", "Kuro"), ("krieg", "cucharon", "Don Krieg"),
         ("arlong", "conomi", "Arlong"), ("smoker", "loguetown", "Smoker"),
         ("mr5", "whiskey", "Mr. 5"), ("mr3", "little", "Mr. 3"), ("wapol", "drum", "Wapol"),
         ("crocodile", "alabasta", "Crocodile"), ("bellamy", "jaya", "Bellamy"), ("enel", "skypiea", "Enel"),
         ("jonathan", "cormoran", "Jonathan"), ("foxy", "anillo", "Foxy"),
         ("tatsu", "duermevela", "Tatsu"),
         ("kiba", "temporal", "Kibagaeru"), ("kuzan", "temporal", "Kuzan"),
         ("franky", "azud", "Franky"), ("lucci", "azud", "Lucci"),
         ("jabra", "sentencia", "Jabra"), ("lucci_el", "sentencia", "Lucci"),
         ("garp_v", "sentencia", "Garp"),
         ("puzzle", "carambano", "Puzzle"), ("accino", "carambano", "Accino"), ("perona", "penumbra", "Perona"),
         ("moria", "penumbra", "Moria"), ("doran", "coral", "Doran"),
         ("duval", "manglares", "Duval"), ("kizaru", "manglares", "Kizaru")]
JEFES += [(q, isla, nombre) for q, isla, nombre, _ in arcos.JEFES]        # paquetes 28 en adelante
NUMERO_DE_JEFE = {j: k for k, (j, _, _) in enumerate(JEFES)}
VUELVE = {("espejos_co", "foxy")}              # jefes que pelean otra vez en otro sitio: ahí no dan bandera
JEFE_DE_ISLA = {isla: k for k, (_, isla, _) in enumerate(JEFES)}
# Garp espera en Puerto Azud a la vuelta de Cabo Sentencia: su bandera no cambia el tope de la
# isla, pero sin ella no se sale de Sentencia hacia delante.
JEFE_DE_ISLA["sentencia"] = NUMERO_DE_JEFE["lucci_el"]

def _sin_bandera(k, etiqueta):
    """Salta a `etiqueta` si todavía no se tiene la bandera k (medalla o, de la 17 en adelante, flag)."""
    if k < banderas.MEDALLAS:
        return ("\tCheckBadge %d, VAR_SPECIAL_RESULT\n\tCompare VAR_SPECIAL_RESULT, 0\n\tGoToIfEq %s\n"
                % (k, etiqueta))
    return "\tGoToIfUnset %s, %s\n" % (banderas.flag_de(k), etiqueta)




def tope_de(isla):
    """El nivel máximo de la banda en una isla: el de su jefe o, si no tiene, el del último jefe
    que quedó atrás."""
    if isla in JEFE_DE_ISLA:
        return banderas.TOPES[JEFE_DE_ISLA[isla]]
    suelta = arcos.POR_CLAVE.get(isla)
    if suelta and suelta.nivel:                # las islas de paso, sin jefe, dicen su nivel
        return suelta.nivel
    return banderas.TOPES[sum(1 for _, i, _ in JEFES if ORDEN.index(i) < ORDEN.index(isla))]


# nombre -> muñeco del juego que ocupa (ver munecos.SUSTITUYE)
# los vecinos sin nombre usan personajes originales de HeartGold; el resto, tus láminas
MUNECO = {
    "higuma": "SPRITE_MOUNT_2",
    "shanks": "SPRITE_GANTETSU", "makino": "SPRITE_GSBABYGIRL1", "lucky": "SPRITE_GSBIGMAN",
    "benn": "SPRITE_GSMIDDLEMAN1", "alcalde": "SPRITE_GSOLDMAN1", "gyoru": "SPRITE_GSMAN1",
    "chicken": "SPRITE_GSWOMAN1", "minatomo": "SPRITE_GSFIGHTER", "pescador": "SPRITE_FISHING",
    "agricultor": "SPRITE_FARMER", "comerciante": "SPRITE_GSGENTLEMAN", "vecina": "SPRITE_GSOLDWOMAN1",
    "nino": "SPRITE_GSBOY1", "nina": "SPRITE_GSGIRL1",
    "alvida": "SPRITE_REPORTER", "koby": "SPRITE_WAITER", "heppoko": "SPRITE_BADMAN",
    "peppoko": "SPRITE_GANG", "poppoko": "SPRITE_WORKMAN", "pirata_a": "SPRITE_BOARDER",
    "pirata_b": "SPRITE_FIRE", "pirata_c": "SPRITE_CLOWN", "pirata_d": "SPRITE_MANIA",
    "zoro": "SPRITE_GSLEADER16", "helmeppo": "SPRITE_GORGGEOUSM", "morgan": "SPRITE_SAKAKI",
    "ripper": "SPRITE_POLICEMAN", "rokkaku": "SPRITE_CAPTAIN", "ukkari": "SPRITE_SUIT",
    "soldado_a": "SPRITE_ROCKETM", "soldado_b": "SPRITE_WIFISM", "soldado_c": "SPRITE_SPORTSMAN",
    "soldado_d": "SPRITE_CAMERAMAN", "rika": "SPRITE_GSGIRL3", "ririka": "SPRITE_WAITRESS",
    "soro": "SPRITE_JUGGRER", "marinero": "SPRITE_SEAMAN", "carpintero": "SPRITE_MOUNT",
    "vendedora": "SPRITE_GSWOMAN2", "costurera": "SPRITE_GSWOMAN3",
    "buggy": "SPRITE_WATARU", "cabaji": "SPRITE_GSLEADER1", "mohji": "SPRITE_GSBIGFOUR3",
    "boodle": "SPRITE_GSLEADER7", "chouchou": "SPRITE_GSLEADER2", "poro": "SPRITE_CHOUROU",
    "hocker": "SPRITE_EXPLORE", "pescador_o": "SPRITE_SEAMAN", "comerciante_o": "SPRITE_GSMAN3",
    "vendedora_o": "SPRITE_COWGIRL", "vecina_o": "SPRITE_GSMAMA", "nino_o": "SPRITE_GSBOY3",
    "nina_o": "SPRITE_GSGIRL2", "malabarista": "SPRITE_GSBIGFOUR1", "forzudo": "SPRITE_GSBIGFOUR2",
    "vigia": "SPRITE_GSLEADER4", "artillero": "SPRITE_SUNGLASSES",
    "usopp": "SPRITE_GSLEADER6", "klahadore": "SPRITE_GSLEADER8", "jango": "SPRITE_GSBIGFOUR4",
    "sham": "SPRITE_GSLEADER13", "buchi": "SPRITE_GSLEADER14", "kaya": "SPRITE_GSLEADER12",
    "merry": "SPRITE_OOKIDO", "mornin": "SPRITE_GSOLDMAN1", "granjero": "SPRITE_FARMER",
    "obrero": "SPRITE_MOUNT", "tendera": "SPRITE_GSWOMAN2", "senora": "SPRITE_GSOLDWOMAN1",
    "chaval": "SPRITE_GSBOY3", "chavala": "SPRITE_GSGIRL1",
    "carne": "SPRITE_GSLEADER5", "johnny": "SPRITE_GSLEADER9", "yosaku": "SPRITE_GSLEADER10",
    "sanji": "SPRITE_GSLEADER11", "mihawk": "SPRITE_GSLEADER15", "marino_a": "SPRITE_GSRIVEL",
    "marino_b": "SPRITE_DOCTOR", "marino_c": "SPRITE_MASAKI", "marino_d": "SPRITE_MINAKI",
    "marino_e": "SPRITE_DAIGO", "marino_f": "SPRITE_GSLEADER3", "valeria": "SPRITE_CHAMPION",
    "krieg": "SPRITE_TOWERBOSS", "zeff": "SPRITE_LEADER1", "gin": "SPRITE_LEADER8",
    "patty": "SPRITE_LEADER3", "pearl": "SPRITE_LEADER7", "cliente_a": "SPRITE_GSGENTLEMAN", "cliente_b": "SPRITE_LADY",
    "cliente_c": "SPRITE_GSMAN2", "cliente_d": "SPRITE_GORGGEOUSW",
    "arlong": "SPRITE_MAN5", "hachi": "SPRITE_SKIERW", "kuroobi": "SPRITE_CYCLEM", "chew": "SPRITE_CYCLEW",
    "momoo": "SPRITE_IDOL", "nami": "SPRITE_MAID", "nojiko": "SPRITE_ARTIST", "genzo": "SPRITE_SEVEN1",
    "nako": "SPRITE_SEVEN2", "chabo": "SPRITE_SEVEN3", "aldeano_a": "SPRITE_SEVEN4", "aldeano_b": "SPRITE_SEVEN5",
    "aldeana_a": "SPRITE_BRAINS2", "aldeana_b": "SPRITE_BRAINS4", "nezumi": "SPRITE_BRAINS1",
    "pudding": "SPRITE_BRAINS3", "gyojin_a": "SPRITE_LEADER2", "gyojin_b": "SPRITE_LEADER5",
    "gyojin_c": "SPRITE_LEADER6", "gyojin_d": "SPRITE_LEADER4", "gyojin_e": "SPRITE_THIEF",
    "smoker": "SPRITE_MAN3", "tashigi": "SPRITE_WOMAN3", "carmen": "SPRITE_WOMAN2", "jose": "SPRITE_CAMPBOY",
    "leo": "SPRITE_BIGMAN", "daddy": "SPRITE_GENTLEMAN", "carol": "SPRITE_BABYGIRL1", "dragon": "SPRITE_FIGHTER",
    "marinero": "SPRITE_BOY2", "oficial": "SPRITE_MAN1", "guardia": "SPRITE_MAN2", "estibador": "SPRITE_MIDDLEMAN1",
    "dama": "SPRITE_OLDWOMAN1", "mercader": "SPRITE_OLDMAN1", "ipponmatsu": "SPRITE_SHOPM1",
    "ipponume": "SPRITE_SHOPW1", "sapi": "SPRITE_ASSISTANTM", "hangar": "SPRITE_ASSISTANTW", "raoul": "SPRITE_BOY3",
    "yu": "SPRITE_GIRL1", "packi": "SPRITE_BOY1", "crocus": "SPRITE_MOUNT", "mr9": "SPRITE_FISHING", "vivi": "SPRITE_PICNICGIRL", "koze": "SPRITE_BABYBOY1",
    "garp": "SPRITE_RKANBUM", "dadan": "SPRITE_RKANBUW", "ace": "SPRITE_GIRL2", "sabo": "SPRITE_GIRL3",
    "dogra": "SPRITE_MIDDLEWOMAN1", "magra": "SPRITE_MYSTERY",
    # Whiskey Peak
    "igaram": "SPRITE_THLONOWNER", "missmonday": "SPRITE_WOMAN5", "mr5": "SPRITE_RKANBUM3",
    "valentine": "SPRITE_PRINCESS", "robin": "SPRITE_NANAMI", "russell": "SPRITE_RKANBUM2",
    "mira": "SPRITE_WOMAN1", "kato": "SPRITE_INSTRUCTOR", "vela": "SPRITE_ITAKO",
    "tabernero_w": "SPRITE_BOZU", "vecina_w": "SPRITE_KURUMI", "vecino_w": "SPRITE_GSASSISTANTM",
    "nina_w": "SPRITE_GSBABYBOY1", "karoo": "SPRITE_GSSWIMMERW", "mr13": "SPRITE_GSSWIMMERM",
    "friday": "SPRITE_GSBOY2",
    # Little Garden: los gigantes y la fauna usan los muñecos grandes (munecos.GRANDES)
    "mr3": "SPRITE_COUNTERM", "goldenweek": "SPRITE_DANCER",
    "dorry": "SPRITE_FOLLOWER_MON_STATIC_GROUDON", "brogy": "SPRITE_FOLLOWER_MON_STATIC_KYOGRE",
    "trex": "SPRITE_FOLLOWER_MON_STATIC_RAYQUAZA", "tricera": "SPRITE_FOLLOWER_MON_STATIC_ARTICUNO",
    "sauro": "SPRITE_FOLLOWER_MON_STATIC_ZAPDOS", "pez": "SPRITE_FOLLOWER_MON_STATIC_MOLTRES",
    "ptero": "SPRITE_FOLLOWER_MON_STATIC_LATIAS", "smilodon": "SPRITE_FOLLOWER_MON_STATIC_LATIOS",
    "mr5_lg": "SPRITE_RKANBUM3", "valentine_lg": "SPRITE_PRINCESS", "vivi_lg": "SPRITE_PICNICGIRL",
    # Isla de Drum
    "chopper": "SPRITE_CAMPBOY_2", "lapahn": "SPRITE_PIKACHU", "bear": "SPRITE_RED", "walkie": "SPRITE_REDMAMA",
    "reno": "SPRITE_ROCKETW", "cabra": "SPRITE_SEAMAN_2", "kureha": "SPRITE_PCWOMAN1", "hiriluk": "SPRITE_DELIVERY2",
    "maria": "SPRITE_PCWOMAN2", "isshi": "SPRITE_ITAKO_", "dalton": "SPRITE_FISHING_2",
    "wapol": "SPRITE_MIDDLEWOMAN1_2", "chess": "SPRITE_MYSTERY_2", "kuromarimo": "SPRITE_DELIVERY",
    "soldado_dr": "SPRITE_BFSW2", "soldado_dr2": "SPRITE_BFSW2", "aldeano_dr": "SPRITE_BFSW1",
    "aldeano_dr2": "SPRITE_GSDSBOY", "aldeana_dr": "SPRITE_AMBRELLA", "aldeana_dr2": "SPRITE_PICNICGIRL_2",
    "nino_dr": "SPRITE_SHOPM1_2", "nina_dr": "SPRITE_GSWOMAN6", "vivi_dr": "SPRITE_PICNICGIRL",
}
# Alabasta: muñecos nuevos (munecos.NUEVOS) y, para quien ya tenía el suyo, el mismo de siempre
MUNECO.update({n: "SPRITE_OP_" + n.upper() for n in munecos.NUEVOS})
MUNECO.update({"soldado_al2": "SPRITE_OP_SOLDADO_AL", "mercader_al2": "SPRITE_OP_MERCADER_AL", "bailarina_al2": "SPRITE_OP_BAILARINA_AL"})
MUNECO.update({"soldado_al3": "SPRITE_OP_SOLDADO_AL", "mercader_al3": "SPRITE_OP_MERCADER_AL",
               "bailarina_al3": "SPRITE_OP_BAILARINA_AL", "rebelde2": "SPRITE_OP_REBELDE"})
MUNECO.update({"robin_al": MUNECO["robin"], "igaram_al": MUNECO["igaram"], "karoo_al": MUNECO["karoo"],
               "smoker_al": MUNECO["smoker"], "tashigi_al": MUNECO["tashigi"], "mr3_al": MUNECO["mr3"],
               "goldenweek_al": MUNECO["goldenweek"]})

# Jaya: la banda va como siempre
MUNECO.update({n + "_jy": MUNECO[n] for n in ("zoro", "nami", "usopp", "sanji", "chopper", "robin")})
MUNECO["jy_grumete2"] = MUNECO["jy_grumete"]
MUNECO.update({n + "_sk": MUNECO[n] for n in ("nami", "usopp", "chopper", "vecina")})
MUNECO["vecino_sk"] = MUNECO["gyoru"]
# Praderas del Anillo: la banda como siempre; el presentador, el árbitro y la carpintera, de su hoja
MUNECO.update({n + "_an": MUNECO[n] for n in ("zoro", "nami", "usopp", "sanji", "chopper", "robin")})
MUNECO.update({"presentador": "SPRITE_OP_ITOMIMIZU", "banda_an": "SPRITE_OP_ROKUROSHI", "banda_an2": "SPRITE_OP_GINA"})
# Isla Duermevela: la banda como siempre; el caballito y los soñadores, de su hoja
MUNECO.update({n + "_du": MUNECO[n] for n in ("zoro", "nami", "usopp", "sanji", "chopper", "robin")})
MUNECO.update({n: "SPRITE_OP_" + n.upper() for n in ("tatsu", "drim", "lira", "maro", "tejedora", "selo")})
# Cala del Temporal: la banda como siempre; Foxy y los suyos vienen de las Praderas
MUNECO.update({n + "_te": MUNECO[n] for n in ("zoro", "nami", "usopp", "sanji", "chopper", "robin", "foxy",
               "porche", "hamburg")})
MUNECO.update({n: "SPRITE_OP_" + n.upper() for n in ("kiba", "pira", "pirb", "muja", "mujb", "cangrejo", "kuzan")})
MUNECO["pescadora_te"] = MUNECO["vecina"]
# Puerto Azud: la banda como siempre; los de la ciudad, de sus láminas
MUNECO.update({n + "_w7": MUNECO[n] for n in ("zoro", "nami", "usopp", "sanji", "chopper", "robin",
               "vecina", "nino", "nina", "marinero", "vendedora", "carpintero", "comerciante")})
MUNECO.update({n: "SPRITE_OP_" + n.upper() for n in ("franky", "paulie", "lucci", "kaku", "kalifa", "blueno",
               "wanze", "nero", "tbone", "jerry", "zambai", "kiwi", "mozu", "iceburg")})
# Cabo Sentencia: la banda como siempre (Usopp, con la máscara); los agentes, de sus láminas
MUNECO.update({n + "_el": MUNECO[n] for n in ("zoro", "nami", "usopp", "sanji", "chopper", "robin", "franky",
               "marine", "marinero", "kaku", "kalifa", "blueno", "funkfreed") if n in MUNECO})
MUNECO.update({n: "SPRITE_OP_" + n.upper() for n in ("jabra", "kumadori", "fukurou", "spandam")})
# Thriller Bark
MUNECO.update({n + "_pe": MUNECO[n] for n in ("zoro", "nami", "usopp", "sanji", "chopper", "robin")})
MUNECO.update({n: "SPRITE_OP_" + n.upper() for n in ("brook", "lola", "moria", "perona", "absalom", "hogback", "oars",
               "ryuma", "kuma", "cindry", "jigoro", "john_z", "general_z", "cerbero", "soldado_z", "risky_1",
               "risky_2")})
MUNECO["franky_pe"] = "SPRITE_OP_FRANKY"
MUNECO.update({n: "SPRITE_OP_" + n.upper() for n in ("doran", "sayo", "rina", "nukky", "emp_a", "emp_b")})
MUNECO.update({n + "_co": MUNECO[n] for n in ("zoro", "nami", "usopp", "sanji", "chopper", "robin", "porche",
               "hamburg")})
# Manglares Pompa: la banda como siempre; los demás son nuevos (munecos.NUEVOS)
MUNECO.update({n + "_sb": MUNECO[n] for n in ("zoro", "nami", "usopp", "sanji", "chopper", "robin")})
MUNECO.update({"franky_sb": "SPRITE_OP_FRANKY", "brook_sb": "SPRITE_OP_BROOK"})
MUNECO.update({"franky_co": "SPRITE_OP_FRANKY", "brook_co": "SPRITE_OP_BROOK", "emp_a_taller": "SPRITE_OP_EMP_A"})
MUNECO.update({"funkfreed_el": "SPRITE_OP_FUNKFREED", "lucci_el": "SPRITE_OP_LUCCI_NEG"})
MUNECO.update({"guardia%d_el" % k: MUNECO["marinero"] for k in (1, 2, 3)})
# Bastión Cormorán: los repetidos comparten figura
MUNECO.update({"%s%d" % (n, k): MUNECO[n] for n, k in (("centinela", 2), ("centinela", 3), ("marino_nv", 2),
               ("marino_nv", 3), ("marino_nv", 4), ("marino_nv", 5), ("oficial_nv", 2), ("oficial_nv", 3),
               ("mecanico", 2), ("mecanico", 3), ("enfermera_nv", 2))})

puertas = {i["clave"]: i["puertas"] for i in ISLAS}
# en coordenadas del dibujo original, como el resto de MAPAS: desplazar() les suma el margen después
# de coordenadas del mundo a las del plano de Foosha (sus puertas ya vienen con el marco de mar)
_MX, _MZ = next((i["desfase"] - 32 * i["cx"], i["desfase_z"] - 32 * i["cz"]) for i in ISLAS if i["clave"] == "foosha")
F = {n: (x - _MX, z - _MZ) for n, (x, z) in puertas["foosha"].items()}


def puertas_del_plano(clave):
    i = ISLAS[[j["clave"] for j in ISLAS].index(clave)]
    return {n: (x - i["desfase"] + 32 * i["cx"], z - i["desfase_z"] + 32 * i["cz"]) for n, (x, z) in puertas[clave].items()}


W = puertas_del_plano("whiskey")
D = puertas_del_plano("drum")
A = puertas_del_plano("alabasta")
J = puertas_del_plano("jaya")
S = puertas_del_plano("skypiea")
C = puertas_del_plano("cormoran")
AN = puertas_del_plano("anillo")
DU = puertas_del_plano("duermevela")
TE = puertas_del_plano("temporal")
W7 = puertas_del_plano("azud")
EL = puertas_del_plano("sentencia")
IH = puertas_del_plano("carambano")
PE = puertas_del_plano("penumbra")
CO = puertas_del_plano("coral")
MG = puertas_del_plano("manglares")
# para la cinemática de viaje (viaje.py): el número de cada isla
ORDEN = [i["clave"] for i in ISLAS]
ORDEN_DE_MAPA = {i["mapa_nombre"]: n for n, i in enumerate(ISLAS)}
DIR_NORTE, DIR_SUR, DIR_OESTE, DIR_ESTE = "DIR_NORTH", "DIR_SOUTH", "DIR_WEST", "DIR_EAST"

MAPAS = {
    # exterior de Villa Foosha (ocupa el mapa de Pueblo Primavera)
    "foosha": dict(
        eventos="057_T20", guion="scr_seq_0842_T20", textos="msg_0542_T20", constantes="event_T20",
        gente=[
            ("gyoru", 29, 25, ABAJO, MIRA, ["Gyoru: Hoy el mar está tranquilo.", "Buen día para echar las redes."]),
            ("chicken", 40, 24, ABAJO, QUIETO, ["Chicken: ¡Pescado fresco,", "recién sacado del agua!"]),
            ("minatomo", 46, 24, IZQUIERDA, QUIETO, ["Minatomo: Voy a arreglar el muelle.", "Mientras tanto, pisa con cuidado."]),
            ("pescador", 27, 29, ABAJO, QUIETO, ["Desde el final del muelle se ven", "otras islas en los días claros."]),
            ("agricultor", 14, 14, IZQUIERDA, MIRA, ["Las lechugas no se riegan solas.", "Bueno, cuando llueve sí."]),
            ("comerciante", 29, 11, ABAJO, MIRA, ["En la plaza del molino", "se entera una de todo."]),
            ("vecina", 35, 8, ABAJO, MIRA, ["Si vas al bosque del norte,", "no te salgas del camino."]),
            ("nino", 17, 18, DERECHA, MIRA, ["¿Jugamos a piratas?", "¡Yo me pido ser el vigía!"]),
            ("nina", 49, 15, DERECHA, MIRA, ["Las flores de este jardín", "huelen a miel."]),
            ("higuma", 33, 5, ABAJO, QUIETO, ["Higuma: ¿Paseas por mi monte, crío?", "Aquí se paga peaje. ¡Ven!"]),
            # el Monte Colubo, al norte del pueblo
            ("dadan", 56, -24, ABAJO, QUIETO, ["Dadan: ¿Tú otra vez por aquí?", "¡Esto no es una posada!"]),
            ("magra", 48, -23, DERECHA, MIRA, ["Magra: La jefa grita mucho,", "pero siempre guarda un plato de más."]),
            ("garp", 59, -23, IZQUIERDA, QUIETO, ["Garp: ¡Ja! A ver esos puños."]),
            ("ace", 11, -24, DERECHA, QUIETO, ["Ace: ¿Has subido tú solo hasta aquí?"]),
            ("sabo", 19, -24, IZQUIERDA, QUIETO, ["Sabo: Desde este claro se ve el mar."]),
        ],
        combates={"higuma": ("SQUIRTLE", 6, "FLAG_UNK_22E",
                             ["Higuma: ¿Paseas por mi monte, crío?", "Aquí se paga peaje. ¡Ven!"],
                             ["Higuma: Vaya golpes das...", "Quédate con el camino, me largo."],
                             ["Higuma: ¿Eso era todo?", "Vuelve cuando crezcas."],
                             ["Higuma: Ya pagué por hoy.", "No me mires así."]),
                  "dadan": ("PIKACHU", 12, "FLAG_UNK_23A",
                            ["Dadan: ¿Qué quieres entrenar?", "¡Pues luego no me vengas llorando!"],
                            ["Dadan: Vale, vale, ya está bien.", "Anda, entra a comer algo."],
                            ["Dadan: ¡Y ahora, a por leña!"],
                            ["Dadan: No rompas nada al salir."]),
                  "garp": ("RAICHU", 30, "FLAG_UNK_249",
                           ["Garp: ¿Qué quieres hacerte a la mar?", "¡Primero aguanta a tu abuelo!"],
                           ["Garp: ¡Ja, ja, ja! Pegas fuerte.", "Lástima que no quieras ser marine."],
                           ["Garp: Aún te falta mucho.", "Vuelve cuando hayas entrenado."],
                           ["Garp: Déjame dormir un rato."]),
                  "ace": ("SANDSHREW", 8, "FLAG_UNK_239",
                          ["Ace: Si quieres pasar el día aquí,", "tendrás que ganarme primero."],
                          ["Ace: Vale, no eres tan flojo.", "Mañana no te dejo ganar."],
                          ["Ace: ¿Ya está? ¡Otra vez!"],
                          ["Ace: Estoy pensando en el mar."]),
                  "sabo": ("SANDSLASH", 8, "FLAG_UNK_23B",
                           ["Sabo: Practico con la barra.", "¿Me haces de pareja?"],
                           ["Sabo: Buen combate.", "Apuntaré ese movimiento."],
                           ["Sabo: Tienes que cubrirte más."],
                           ["Sabo: Algún día dibujaré un mapa", "de todo lo que se ve desde aquí."])},
        carteles=[
            (29, 8, ["VILLA FOOSHA", "Pueblo marinero del East Blue."]),
            (24, 15, ["PARTYS BAR", "Comida, bebida y buena compañía."]),
            (35, -3, ["MONTE COLUBO", "Camino de montaña. Hay bandidos."]),
        ],
        puertas=[(F["bar"], "MAP_AZALEA_KURT_HOUSE", 0),
                 (F["alcalde"], "MAP_NEW_BARK_SOUTHWEST_HOUSE", 0),
                 (F["dadan"], "MAP_NEW_BARK_RIVAL_HOUSE_1F", 0)],
    ),
    # cubierta del barco de Alvida (ocupa el mapa de Ciudad Cerezo)
    "alvida": dict(
        eventos="064_T21", guion="scr_seq_0850_T21", textos="msg_0550_T21", constantes="event_T21",
        gente=[
            ("alvida", 21, 16, IZQUIERDA, QUIETO, ["Alvida: ¿Quién te ha dado permiso", "para subir a mi barco?"]),
            ("koby", 9, 14, ABAJO, QUIETO, ["Koby: ¡Ah! Me has asustado...", "Yo solo friego la cubierta."]),
            ("heppoko", 15, 16, IZQUIERDA, MIRA, ["Heppoko: La capitana no está de humor.", "Yo en tu lugar no haría ruido."]),
            ("peppoko", 16, 13, ABAJO, MIRA, ["Peppoko: Desde la proa lo veo todo.", "Incluso a los polizones."]),
            ("poppoko", 10, 16, DERECHA, MIRA, ["Poppoko: ¿Traes algo de comer?", "Llevo una hora sin picar nada."]),
            ("pirata_a", 8, 15, ARRIBA, MIRA, ["Estoy contando los barriles.", "Siempre me falta uno."]),
            ("pirata_b", 21, 17, IZQUIERDA, MIRA, ["Estos cañones pesan una barbaridad."]),
            ("pirata_c", 7, 14, DERECHA, MIRA, ["¿Te juegas unas monedas a las cartas?"]),
            ("pirata_d", 20, 13, ABAJO, MIRA, ["El viento está cambiando.", "Se acerca marejada."]),
        ],
        carteles=[],
        puertas=[],
        combates={"alvida": ("WARTORTLE", 11, "FLAG_UNK_230",
                             ["Alvida: ¡Este barco es mío!", "¡Fuera de aquí a mazazos!"],
                             ["Alvida: ¡Imposible...!", "Coge tu balsa y desaparece."],
                             ["Alvida: Y ahora, a fregar."],
                             ["Alvida: No quiero verte la cara."])},
    ),
    # Shells Town (ocupa el mapa de Ciudad Malva)
    "shells": dict(
        eventos="070_T22", guion="scr_seq_0857_T22", textos="msg_0556_T22", constantes="event_T22",
        gente=[
            ("morgan", 33, 14, ABAJO, QUIETO, ["Morgan: En este puerto mando yo.", "Baja la vista cuando me hables."]),
            ("ripper", 28, 14, ABAJO, MIRA, ["Ripper: Prohibido correr", "por delante de la base."]),
            ("rokkaku", 37, 14, ABAJO, MIRA, ["Rokkaku: Los informes, a su hora.", "Aquí no valen las excusas."]),
            ("ukkari", 29, 18, DERECHA, MIRA, ["Ukkari: Uf, cuántas escaleras...", "Yo vigilo desde aquí abajo."]),
            ("soldado_a", 30, 17, ABAJO, QUIETO, ["Alto ahí.", "La base no se puede visitar."]),
            ("soldado_b", 34, 17, ABAJO, QUIETO, ["He comido antes de la guardia.", "Creo que demasiado."]),
            ("soldado_c", 52, 19, DERECHA, MIRA, ["En ese patio se entrena", "de sol a sol."]),
            ("zoro", 54, 11, ABAJO, QUIETO, ["Zoro: El que no entrena se oxida.", "Yo entreno hasta dormido. Casi."]),
            ("helmeppo", 33, 27, ABAJO, MIRA, ["Helmeppo: Mi padre dirige la base.", "¿Es que no sabes quién soy?"]),
            ("soro", 34, 28, IZQUIERDA, QUIETO, ["Soro: ¡Grrr...! ¡Guau!"]),
            ("rika", 17, 31, ABAJO, MIRA, ["Rika: ¡Hola! ¿Vienes de muy lejos?", "Casi nunca llega gente nueva."]),
            ("soldado_d", 28, 51, ARRIBA, MIRA, ["Vigilo el puerto por si asoma", "una bandera pirata."]),
            ("marinero", 33, 54, IZQUIERDA, QUIETO, ["La marea sube deprisa.", "No dejes la balsa mal atada."]),
            ("carpintero", 21, 50, ABAJO, MIRA, ["Con estas tablas arreglo el muelle.", "Otra vez."]),
            ("vendedora", 9, 50, ABAJO, QUIETO, ["¡Naranjas, sal y cuerdas!", "¡Todo para zarpar!"]),
            ("costurera", 45, 34, IZQUIERDA, MIRA, ["Coso velas para medio puerto.", "Los uniformes, ni tocarlos."]),
        ],
        combates={"morgan": ("BLASTOISE", 16, "FLAG_UNK_231",
                             ["Morgan: ¡De rodillas!", "Mi hacha no perdona insolentes."],
                             ["Morgan: ¿Yo... en el suelo?", "Esta base... ya no me obedece."],
                             ["Morgan: Así acaban los rebeldes."],
                             ["Morgan: Déjame en paz."])},
        carteles=[
            (28, 23, ["SHELLS TOWN", "Puerto con base de la Marina."]),
            (36, 20, ["BASE DE LA MARINA", "Solo personal autorizado."]),
        ],
        puertas=[((15, 29), "MAP_OLIVINE_CAFE", 0)],
    ),
    # Orange Town (ocupa el mapa de Pueblo Azalea)
    "orange": dict(
        eventos="071_T23", guion="scr_seq_0866_T23", textos="msg_0564_T23", constantes="event_T23",
        gente=[
            ("boodle", 14, 17, ABAJO, MIRA, ["Boodle: Este pueblo lo levantamos", "piedra a piedra. Cuídalo."]),
            ("chouchou", 17, 39, DERECHA, QUIETO, ["Chouchou: ¡Guau! ¡Guau, guau!"]),
            ("hocker", 11, 41, ABAJO, MIRA, ["Hocker: Tengo el mejor pienso", "de toda la isla."]),
            ("pescador_o", 33, 53, IZQUIERDA, QUIETO, ["Hoy han picado tres sardinas.", "Y una bota."]),
            ("comerciante_o", 49, 36, ABAJO, MIRA, ["Barato, barato.", "Bueno, casi siempre."]),
            ("vendedora_o", 58, 36, ABAJO, QUIETO, ["¡Fruta fresca!", "Las naranjas son de aquí mismo."]),
            ("vecina_o", 26, 33, DERECHA, MIRA, ["Con tanto circo en la plaza", "ya no se puede ni tender."]),
            ("nino_o", 23, 36, DERECHA, MIRA, ["De mayor quiero un barco.", "Uno grande, con dos palos."]),
            ("nina_o", 39, 34, IZQUIERDA, MIRA, ["Desde el muelle cuento las velas.", "Hoy van cinco."]),
            ("buggy", 41, 24, ABAJO, QUIETO, ["Buggy: ¿Y tú qué miras?", "¡Aquí el espectáculo se paga!"]),
            ("cabaji", 45, 25, ABAJO, MIRA, ["Cabaji: El equilibrio lo es todo.", "También con la espada."]),
            ("mohji", 37, 25, DERECHA, MIRA, ["Mohji: Las fieras me obedecen.", "Casi siempre."]),
            ("malabarista", 39, 19, ABAJO, MIRA, ["Con tres bolas es fácil.", "Con siete, ya se verá."]),
            ("forzudo", 47, 24, IZQUIERDA, QUIETO, ["Levanto un cañón con un brazo.", "Con los dos, dos cañones."]),
            ("vigia", 36, 22, DERECHA, MIRA, ["Con este catalejo se ve todo.", "Menos lo que tengo detrás."]),
            ("artillero", 42, 20, IZQUIERDA, QUIETO, ["El cañón está cargado.", "Mejor no estornudes."]),
        ],
        fases={"buggy": [("RHYHORN", ["Buggy: ¡Bara Bara Festival!", "¡Cien trozos, cien cuchillos!"]),
                         ("RHYDON", ["Buggy: ¿Y mis piernas? ¡Eh!", "¡Aun pequeño os gano!"])]},
        combates={"buggy": ("CATERPIE", 20, "FLAG_UNK_30B",
                            ["Buggy: ¿Buscas pelea en mi función?", "¡Entrada gratis, salida no!"],
                            ["Buggy: ¡Se acabó el espectáculo...!", "Recoged la carpa, nos vamos."],
                            ["Buggy: ¡Aplausos, por favor!"],
                            ["Buggy: Hoy no hay función."])},
        carteles=[
            (28, 25, ["ORANGE TOWN", "Puerto mercante del East Blue."]),
        ],
        puertas=[((16, 25), "MAP_VIOLET_POKEMON_SCHOOL", 0)],
    ),
    # la librería de Poro (sobre la escuela de Ciudad Malva)
    "libreria": dict(
        eventos="154_T22R0301", guion="scr_seq_0862_T22R0301", textos="msg_0560_T22R0301", constantes="event_T22R0301",
        gente=[
            ("poro", 4, 4, ABAJO, MIRA, ["Poro: Bienvenido a mi librería.", "Lee, pero no dobles las páginas."]),
        ],
        carteles=[],
        puertas=[((6, 11), "MAP_AZALEA", 0)],
    ),
    # Villa Syrup (ocupa el mapa de Ciudad Iris)
    "syrup": dict(
        eventos="075_T27", guion="scr_seq_0920_T27", textos="msg_0612_T27", constantes="event_T27",
        gente=[
            ("mornin", 44, 30, ABAJO, MIRA, ["Mornin: Bienvenido a Villa Syrup.", "Aquí casi nunca pasa nada."]),
            ("usopp", 16, 30, DERECHA, MIRA, ["Usopp: ¡Alto ahí, forastero!", "Antes de pasar, oye mis hazañas."]),
            ("klahadore", 63, 27, ABAJO, QUIETO, ["Klahadore: Esta casa no admite", "visitas sin cita."]),
            ("granjero", 23, 44, IZQUIERDA, MIRA, ["Las coles de este año son enormes.", "Mira qué hojas."]),
            ("obrero", 30, 39, ABAJO, MIRA, ["Un tejado, una valla, una barca...", "Yo lo arreglo todo."]),
            ("tendera", 37, 39, ABAJO, QUIETO, ["Cuerda, velas, galletas de barco.", "De todo para navegar."]),
            ("senora", 48, 30, ABAJO, MIRA, ["Desde la cuesta se ve la mansión.", "Qué rosales tienen."]),
            ("chaval", 24, 39, DERECHA, MIRA, ["Juego a piratas.", "Hoy me toca ser el capitán."]),
            ("chavala", 45, 46, IZQUIERDA, MIRA, ["He visto un gato con pañuelo", "en el bosque. ¡De verdad!"]),
            ("jango", 39, 5, ABAJO, MIRA, ["Jango: Mira bien el aro...", "¿Nada? Otro día será."]),
            ("sham", 85, 30, IZQUIERDA, MIRA, ["Sham: Por aquí no hay nada que ver.", "Miau."]),
            ("buchi", 81, 16, ABAJO, QUIETO, ["Buchi: Estoy de guardia.", "O echando la siesta."]),
        ],
        combates={"klahadore": ("METAPOD", 24, "FLAG_UNK_232",
                                ["Klahadore: Esta visita no estaba", "en mi agenda. Habrá que borrarla."],
                                ["Klahadore: Tres años de planes...", "tirados por la borda."],
                                ["Klahadore: Todo según lo previsto."],
                                ["Klahadore: No tengo nada que decir."])},
        carteles=[
            (35, 49, ["VILLA SYRUP", "Una aldea tranquila junto al mar."]),
            (60, 35, ["Mansión de la familia de Kaya."]),
        ],
        puertas=[((63, 23), "MAP_VERMILION_POKEMON_FAN_CLUB", 0)],
    ),
    # el salón de la mansión (sobre el Club de Fans de Ciudad Carmín)
    "mansion": dict(
        eventos="319_T06R0301", guion="scr_seq_0782_T06R0301", textos="msg_0488_T06R0301",
        constantes="event_T06R0301",
        gente=[
            ("kaya", 5, 5, ABAJO, MIRA, ["Kaya: Desde la ventana se ve", "todo el puerto. Me gusta mirarlo."]),
            ("merry", 9, 10, IZQUIERDA, MIRA, ["Merry: La señorita necesita calma.", "Habla bajito, por favor."]),
        ],
        carteles=[],
        puertas=[((7, 12), "MAP_ECRUTEAK", 0)],
    ),
    # El Cucharón Dorado, el restaurante flotante (ocupa el mapa de Pueblo Caoba)
    "cucharon": dict(
        eventos="084_T28", guion="scr_seq_0930_T28", textos="msg_0620_T28", constantes="event_T28",
        gente=[
            ("sanji", 30, 17, ABAJO, MIRA, ["Sanji: Mesa para uno, ¿no?", "Hoy recomiendo el guiso de mar."]),
            ("carne", 35, 17, ABAJO, MIRA, ["Carne: ¡La cocina está a tope!", "Espera tu turno como todos."]),
            ("valeria", 24, 18, DERECHA, MIRA, ["Valeria: En este muelle mando yo.", "Nada de peleas en cubierta."]),
            ("mihawk", 49, 12, IZQUIERDA, QUIETO, ["Mihawk: ...", "He venido a descansar."]),
            ("johnny", 19, 24, DERECHA, MIRA, ["Johnny: Mi compañero y yo", "cuidamos las balsas. Casi gratis."]),
            ("yosaku", 19, 26, DERECHA, MIRA, ["Yosaku: Come fruta en los viajes.", "Hazme caso, sé de lo que hablo."]),
            ("krieg", 43, 24, ABAJO, QUIETO, ["Krieg: Bonito barco.", "Sería un buen buque insignia."]),
            ("zeff", 38, 17, ABAJO, MIRA, ["Zeff: Aquí se come o se paga.", "Las dos cosas, a ser posible."]),
            ("gin", 41, 23, ABAJO, MIRA, ["Gin: Solo vine a por comida.", "No busco problemas... hoy."]),
            ("pearl", 39, 20, ABAJO, MIRA, ["Pearl: ¡Que nadie me salpique!", "Esta armadura se oxida."]),
            ("marino_a", 44, 26, IZQUIERDA, MIRA, ["Llevamos tres días sin comer caliente."]),
            ("marino_b", 41, 27, DERECHA, MIRA, ["Si el jefe dice que aguantemos,", "aguantamos."]),
            ("marino_c", 47, 20, ABAJO, MIRA, ["Esta armadura pesa una barbaridad."]),
            ("marino_d", 16, 15, DERECHA, MIRA, ["He cruzado medio mar", "por un plato de arroz."]),
            ("marino_e", 45, 17, IZQUIERDA, MIRA, ["Desde el palo mayor", "se ven tres islas."]),
            ("marino_f", 20, 11, ABAJO, MIRA, ["¿Has visto mi pañuelo de repuesto?"]),
        ],
        combates={"krieg": ("BUTTERFREE", 28, "FLAG_UNK_233",
                            ["Krieg: Este barco me conviene.", "Quítate de en medio."],
                            ["Krieg: Mi armadura... hecha trizas.", "Levad anclas. Nos retiramos."],
                            ["Krieg: El mar es del más fuerte."],
                            ["Krieg: No me mires."])},
        carteles=[
            (27, 17, ["EL CUCHARÓN DORADO", "Cocina flotante. No damos fiado."]),
        ],
        puertas=[((37, 15), "MAP_CELADON_RESTAURANT", 0)],
    ),
    # el comedor (sobre el restaurante de Ciudad Azulona)
    "comedor": dict(
        eventos="340_T07R0701", guion="scr_seq_0805_T07R0701", textos="msg_0510_T07R0701",
        constantes="event_T07R0701",
        gente=[
            ("patty", 5, 4, IZQUIERDA, MIRA, ["Patty: ¡Bienvenido, cliente!", "Siéntate antes de que cambie de idea."]),
            ("cliente_a", 8, 4, ABAJO, MIRA, ["El cocinero rubio da patadas", "a quien deja comida en el plato."]),
            ("cliente_b", 2, 6, DERECHA, MIRA, ["He reservado hace un mes.", "Y ha merecido la pena."]),
            ("cliente_c", 7, 9, ARRIBA, QUIETO, ["No me hables, que se enfría."]),
            ("cliente_d", 10, 9, ARRIBA, QUIETO, ["Qué vistas desde un restaurante", "que se mueve."]),
        ],
        carteles=[],
        puertas=[((5, 11), "MAP_MAHOGANY", 0)],
    ),
    # la isla del naranjal (ocupa el mapa de Ciudad Orquídea)
    "conomi": dict(
        eventos="072_T24", guion="scr_seq_0875_T24", textos="msg_0572_T24", constantes="event_T24",
        gente=[
            ("genzo", 25, 28, IZQUIERDA, MIRA, ["Genzo: Aquí vigilo yo.", "No quiero líos en la aldea."]),
            ("nako", 6, 28, DERECHA, MIRA, ["Nako: Si te duele algo, pasa.", "Si no, no me hagas perder tiempo."]),
            ("chabo", 14, 35, ABAJO, MIRA, ["Chabo: Sé todos los atajos", "de la isla. ¡Todos!"]),
            ("aldeano_a", 20, 40, IZQUIERDA, MIRA, ["El arroz no se planta solo.", "Ojalá lo hiciera."]),
            ("aldeano_b", 36, 39, ABAJO, MIRA, ["El puente aguanta bien.", "Lo reforcé la semana pasada."]),
            ("aldeana_a", 19, 28, ABAJO, MIRA, ["Las naranjas de esta isla", "son las más dulces del mar."]),
            ("aldeana_b", 12, 35, DERECHA, MIRA, ["Desde la playa del oeste", "se ven los atardeceres."]),
            ("nojiko", 38, 23, ABAJO, MIRA, ["Nojiko: Puedes mirar los naranjos,", "pero las naranjas se pagan."]),
            ("hachi", 76, 36, ABAJO, MIRA, ["Hachi: ¿Has probado mis bolitas", "de pulpo? ¡No preguntes de qué son!"]),
            ("gyojin_a", 79, 29, ABAJO, QUIETO, ["Alto. Esta es la fortaleza", "del canal. Pórtate bien."]),
            ("gyojin_b", 84, 29, ABAJO, QUIETO, ["Sin invitación no se entra...", "Aunque hoy la puerta está abierta."]),
            ("gyojin_c", 74, 18, DERECHA, MIRA, ["Me he inflado de tanto comer.", "No es por ningún peligro."]),
            ("gyojin_d", 85, 18, IZQUIERDA, MIRA, ["El agua del estanque", "llega directa del mar."]),
            ("gyojin_e", 70, 26, ARRIBA, MIRA, ["Saco punta a la nariz", "todas las mañanas."]),
            ("momoo", 82, 23, IZQUIERDA, QUIETO, ["Momoo: ¡Muuu...!"]),
            ("nezumi", 66, 45, ABAJO, MIRA, ["Nezumi: Aquí todo lleva sello.", "Hasta los saludos."]),
            ("pudding", 86, 45, IZQUIERDA, MIRA, ["Pudding: La Marina llega", "cuando tiene que llegar."]),
        ],
        carteles=[
            (30, 36, ["ALDEA COCOYASI", "Casas, huertas y naranjas."]),
            (77, 36, ["FORTALEZA DEL CANAL", "Prohibido pescar en el estanque."]),
            (43, 48, ["GOSA", "Aquí hubo un pueblo. Se reconstruye."]),
        ],
        puertas=[((29, 19), "MAP_CIANWOOD_CENTRAL_HOUSE", 0), ((80, 17), "MAP_ECRUTEAK_DANCE_THEATER", 0)],
    ),
    # la casa del naranjal
    "casa_nami": dict(
        eventos="221_T24R0701", guion="scr_seq_0883_T24R0701", textos="msg_0579_T24R0701",
        constantes="event_T24R0701",
        gente=[
            ("nami", 3, 6, DERECHA, MIRA, ["Nami: Estoy dibujando un mapa.", "Ni se te ocurra mover la mesa."]),
        ],
        carteles=[],
        puertas=[((4, 8), "MAP_CIANWOOD", 0)],
    ),
    # el salón de la fortaleza del canal (sobre el teatro de Ciudad Iris)
    "salon": dict(
        eventos="083_T27R0501", guion="scr_seq_0928_T27R0501", textos="msg_0618_T27R0501",
        constantes="event_T27R0501",
        gente=[
            ("arlong", 7, 12, ABAJO, QUIETO, ["Arlong: Un humano en mi salón...", "Qué valor. O qué despiste."]),
            ("kuroobi", 4, 13, DERECHA, MIRA, ["Kuroobi: El karate del mar", "no se aprende en un día."]),
            ("chew", 11, 13, IZQUIERDA, MIRA, ["Chew: Tengo buena puntería.", "Incluso con agua."]),
        ],
        combates={"arlong": ("WEEDLE", 32, "FLAG_UNK_31C",
                             ["Arlong: ¿Vienes a echarme de mi casa?", "Inténtalo, humano."],
                             ["Arlong: Imposible... un humano...", "El canal es vuestro."],
                             ["Arlong: Ya sabes dónde está la puerta."],
                             ["Arlong: Lárgate."])},
        carteles=[],
        puertas=[((7, 17), "MAP_CIANWOOD", 1)],
    ),
    # el gran puerto antes de la Grand Line (ocupa el mapa de Ciudad Trigal)
    "loguetown": dict(
        eventos="073_T25", guion="scr_seq_0885_T25", textos="msg_0581_T25", constantes="event_T25",
        gente=[
            ("smoker", 46, 29, ABAJO, MIRA, ["Smoker: En mi puerto no quiero", "jaleo. Ni uno."]),
            ("tashigi", 40, 22, DERECHA, MIRA, ["Tashigi: ¿Has visto mis gafas?", "...Ah, las llevo puestas."]),
            ("marinero", 45, 13, ABAJO, QUIETO, ["Cuartel de la Marina.", "Las visitas, por la mañana."]),
            ("oficial", 50, 13, ABAJO, QUIETO, ["Todo barco que zarpa", "queda anotado en mi libro."]),
            ("guardia", 42, 13, DERECHA, MIRA, ["Llevo aquí desde el amanecer.", "El casco pesa lo suyo."]),
            ("estibador", 36, 52, DERECHA, MIRA, ["Estas cajas no se cargan solas.", "¡Arriba con ellas!"]),
            ("dama", 24, 31, IZQUIERDA, MIRA, ["La fuente del barrio oeste", "es la más fresca de la ciudad."]),
            ("mercader", 72, 31, ABAJO, MIRA, ["¡Provisiones para la travesía!", "Más vale que sobre."]),
            ("sapi", 76, 31, ABAJO, MIRA, ["Sapi: ¡Pescado fresco!", "Tan fresco que aún protesta."]),
            ("hangar", 25, 21, ABAJO, MIRA, ["Hangar: Con ese sombrero,", "te pega una capa nueva."]),
            ("daddy", 56, 50, IZQUIERDA, MIRA, ["Daddy: Cazo recompensas.", "Hoy es mi día libre."]),
            ("carol", 57, 50, IZQUIERDA, MIRA, ["Carol: Mi papá tiene muy buena", "puntería. ¡Y muy mal genio!"]),
            ("dragon", 10, 45, DERECHA, MIRA, ["...", "Se levanta viento."]),
        ],
        fases={"smoker": [("CHANSEY", ["Smoker: Las balas me atraviesan.", "¡Humo en las piernas!"]),
                          ("TANGELA", ["Smoker: ¡Cuerpo de humo!", "Intenta agarrar esto."])]},
        combates={"smoker": ("KAKUNA", 35, "FLAG_UNK_31D",
                             ["Smoker: ¿Piratas en mi puerto?", "De aquí no zarpa nadie."],
                             ["Smoker: Tsk. Esta vez te escapas.", "La próxima no tendrás tanta suerte."],
                             ["Smoker: Al calabozo."],
                             ["Smoker: Lárgate antes de que cambie", "de idea."])},
        carteles=[
            (44, 49, ["LOGUETOWN", "El gran puerto del East Blue."]),
            (43, 28, ["LA CAMPANA DEL PUERTO", "Suena cuando un barco zarpa lejos."]),
        ],
        puertas=[((15, 20), "MAP_GOLDENROD_NAME_RATER_HOUSE", 0), ((65, 20), "MAP_GOLDENROD_NORTHEAST_HOUSE", 0),
                 ((81, 20), "MAP_GOLDENROD_BILLS_HOUSE", 0)],
    ),
    "armeria": dict(
        eventos="199_T25R0901", guion="scr_seq_0898_T25R0901", textos="msg_0591_T25R0901",
        constantes="event_T25R0901",
        gente=[
            ("ipponmatsu", 3, 4, ABAJO, MIRA, ["Ipponmatsu: Aquí cada espada", "tiene su carácter. Y su precio."]),
            ("ipponume", 8, 5, IZQUIERDA, MIRA, ["Ipponume: Mi marido habla con", "las espadas. Déjalo estar."]),
        ],
        carteles=[],
        puertas=[((5, 8), "MAP_GOLDENROD", 0)],
    ),
    "bar_raoul": dict(
        eventos="198_T25R0801", guion="scr_seq_0897_T25R0801", textos="msg_0590_T25R0801",
        constantes="event_T25R0801",
        gente=[
            ("raoul", 3, 4, ABAJO, MIRA, ["Raoul: Siéntate, muchacho.", "Aquí la primera historia es gratis."]),
            ("yu", 8, 5, IZQUIERDA, MIRA, ["Yu: De mayor quiero un barco", "más grande que este bar."]),
            ("packi", 2, 6, DERECHA, MIRA, ["Packi: ¿Qué miras?", "Estoy a dieta. De mal humor."]),
            ("koze", 9, 6, IZQUIERDA, MIRA, ["Koze: Yo solo acompaño.", "No paga nadie, claro."]),
        ],
        carteles=[],
        puertas=[((4, 8), "MAP_GOLDENROD", 1)],
    ),
    "cocina": dict(
        eventos="196_T25R0401", guion="scr_seq_0892_T25R0401", textos="msg_0586_T25R0401",
        constantes="event_T25R0401",
        gente=[
            ("carmen", 3, 4, ABAJO, MIRA, ["Carmen: ¡En mi cocina se baila", "y se come! En ese orden."]),
            ("jose", 8, 4, ABAJO, MIRA, ["Jose: Yo cargo los sacos", "y pruebo la salsa."]),
            ("leo", 2, 6, DERECHA, MIRA, ["Leo: Dos pizcas de sal.", "Ni tres, ni una. Dos."]),
        ],
        carteles=[],
        puertas=[((4, 8), "MAP_GOLDENROD", 2)],
    ),
    # la montaña de las cuatro corrientes (ocupa el mapa de Ciudad Olivo)
    "reverse": dict(
        eventos="074_T26", guion="scr_seq_0911_T26", textos="msg_0604_T26", constantes="event_T26",
        gente=[],
        carteles=[(24, 54, ["MONTE REMOLINO", "Entra por el norte, sigue el canal", "y saldrás a la Grand Line."])],
        puertas=[],
    ),
    # los dos cabos de la entrada a la Grand Line (ocupa el mapa de Ciudad Endrino)
    "cabos": dict(
        eventos="086_T30", guion="scr_seq_0941_T30", textos="msg_0629_T30", constantes="event_T30",
        gente=[
            ("crocus", 13, 31, ABAJO, MIRA, ["Crocus: Cincuenta años cuidando", "este faro. Siéntate y respira."]),
            ("vivi", 7, 37, DERECHA, MIRA, ["Miss Wednesday: ¿Qué miras?", "Aquí no hemos venido a charlar."]),
            ("mr9", 7, 39, DERECHA, MIRA, ["Mr. 9: ¡Qué coincidencia!", "Nosotros solo... paseábamos."]),
        ],
        carteles=[
            (16, 29, ["CABO DEL FARERO", "Aquí empieza la Grand Line."]),
            (32, 22, ["¡BUOOOOOOOH!", "La ballena sacude el mar entero."]),
        ],
        puertas=[((12, 28), "MAP_BLACKTHORN_WEST_HOUSE", 0)],
        # el farero entrega la PULSERA de los estados (pulsera.py)
        regala={"crocus": (pulsera.OBJETO,
                           ["Crocus: Vas a entrar en la Grand Line.", "Toma, te va a hacer falta."],
                           ["En LUCHAR, pulsa SELECT: quien tenga", "otro estado lo usa antes de atacar.",
                            "Zoro, Sanji, Usopp y Nami lo tienen.", "Solo uno por combate. ¡Suerte!"])},
    ),
    "casa_crocus": dict(
        eventos="260_T30R0201", guion="scr_seq_0946_T30R0201", textos="msg_0633_T30R0201",
        constantes="event_T30R0201",
        gente=[],
        carteles=[(6, 6, ["Cuaderno del farero:", "Medicina de hoy: tres barriles."])],
        puertas=[((4, 8), "MAP_BLACKTHORN", 0)],
    ),
    # la taberna de Ririka (sobre el café de Ciudad Olivo)
    "taberna": dict(
        eventos="217_T26R0701", guion="scr_seq_0919_T26R0701", textos="msg_0611_T26R0701", constantes="event_T26R0701",
        gente=[
            ("ririka", 9, 5, IZQUIERDA, QUIETO, ["Ririka: En mi taberna hay sopa", "caliente para quien tenga modales."]),
        ],
        carteles=[],
        puertas=[((5, 10), "MAP_VIOLET", 0)],
    ),
    # la casa del alcalde, a la derecha de la plaza
    "casa_alcalde": dict(
        eventos="062_T20R0301", guion="scr_seq_0847_T20R0301", textos="msg_0547_T20R0301",
        constantes="event_T20R0301",
        gente=[
            ("alcalde", 5, 5, ABAJO, MIRA, ["Alcalde: Aquí se pesca, se siembra", "y se duerme la siesta. ¡En ese orden!",
                                           "Si piensas hacerte a la mar,", "al menos come algo antes."]),
        ],
        carteles=[],
        puertas=[((4, 8), "MAP_NEW_BARK", 1)],
    ),
    # la casa de Dadan, en lo alto del monte
    "casa_dadan": dict(
        eventos="063_T20R0401", guion="scr_seq_0848_T20R0401", textos="msg_0548_T20R0401",
        constantes="event_T20R0401",
        gente=[
            ("dogra", 6, 7, IZQUIERDA, MIRA, ["Dogra: La jefa dice que no hay sitio,", "y luego hace sitio para todos.",
                                             "No le digas que te lo he contado."]),
        ],
        carteles=[],
        puertas=[((3, 10), "MAP_NEW_BARK", 2)],
    ),
    # interior del Partys Bar (de momento, sobre la sala de madera de Kurt)
    "bar": dict(
        eventos="158_T23R0501", guion="scr_seq_0874_T23R0501", textos="msg_0571_T23R0501", constantes="event_T23R0501",
        gente=[
            ("shanks", 4, 5, ABAJO, QUIETO, ["Shanks: ¡Eh, chaval! El mar es enorme.", "Antes de zarpar, conoce bien tu pueblo."]),
            ("makino", 6, 3, ABAJO, QUIETO, ["Makino: ¡Bienvenido al Partys Bar!", "¿Te pongo un zumo fresquito?"]),
            ("lucky", 8, 5, IZQUIERDA, QUIETO, ["Lucky Roux: ¡La carne de este sitio", "es la mejor de toda la costa!"]),
            ("benn", 2, 5, DERECHA, QUIETO, ["Benn Beckman: Hoy toca descansar.", "Pregunta lo que quieras."]),
        ],
        carteles=[],
        puertas=[((4, 9), "MAP_NEW_BARK", 0)],
    ),
    # ---------------- Little Garden (ocupa Ciudad Verde) ----------------
    "little": dict(
        eventos="047_T02", guion="scr_seq_0741_T02", textos="msg_0452_T02", constantes="event_T02",
        gente=[
            ("vivi_lg", 40, 77, ABAJO, MIRA, ["Vivi: Aquí el tiempo se detuvo hace", "miles de años. Descansa un poco."]),
            ("mr3", 41, 21, ABAJO, QUIETO, ["Mr. 3: ¡Mi cera lo cubre todo!", "Serás mi próxima obra maestra."]),
            ("mr5_lg", 37, 23, DERECHA, QUIETO, ["Mr. 5: Otra vez tú."]),
            ("valentine_lg", 45, 23, IZQUIERDA, QUIETO, ["Miss Valentine: ¡Kyahaha!"]),
            ("goldenweek", 20, 66, ABAJO, QUIETO, ["Miss Goldenweek: ..."]),
            ("dorry", 18, 41, ABAJO, QUIETO, ["Dorry: ¡Gegyagyagya!"]),
            ("brogy", 74, 41, ABAJO, QUIETO, ["Brogy: ¡Gabababa!"]),
            ("sauro", 33, 12, DERECHA, QUIETO, ["(El saurópodo mastica una palmera", "entera. Te ignora con elegancia.)"]),
            ("tricera", 27, 20, IZQUIERDA, QUIETO, ["(El triceratops baja los cuernos.)"]),
            ("trex", 81, 72, IZQUIERDA, QUIETO, ["¡¡GROAAAR!!"]),
            ("smilodon", 64, 71, DERECHA, QUIETO, ["(Un felino enorme gruñe.)"]),
            ("ptero", 82, 12, ABAJO, QUIETO, ["(Un pterosaurio grazna.)"]),
            ("pez", 58, 26, ABAJO, QUIETO, ["(Algo enorme se mueve en el lago.)"]),
        ],
        cura=("vivi_lg",),
        fases={"mr3": ("GLOOM", ["Mr. 3: ¡Mi obra no ha terminado!", "¡Armadura de cera, a mí!"])},
        combates={"mr3": ("ODDISH", 52, "FLAG_UNK_413",
                          ["Mr. 3: ¡Mi cera lo cubre todo!", "Serás mi próxima obra maestra."],
                          ["Mr. 3: ¡Se derrite! ¡Se derrite", "todo mi arte!"],
                          ["Mr. 3: Quieto... así, perfecto.", "Una estatua preciosa."],
                          ["Mr. 3: No vuelvas a hablarme", "de calor."]),
                  "dorry": ("ZUBAT", 51, "FLAG_UNK_415",
                            ["Dorry: ¡Gegyagyagya! ¡Un enanito!", "¿Retas a un guerrero de Elbaf?"],
                            ["Dorry: ¡Buen golpe, pequeño!", "Tienes corazón de gigante."],
                            ["Dorry: ¡Gegyagyagya!", "Come, crece y vuelve."],
                            ["Dorry: La carne ya está en", "el fuego. ¡Siéntate!"]),
                  "brogy": ("GOLBAT", 51, "FLAG_UNK_416",
                            ["Brogy: ¡Gabababa! ¡Visita!", "Mi hacha se estaba aburriendo."],
                            ["Brogy: ¡Gabababa! ¡Qué pelea!", "Brindaré por tu bandera."],
                            ["Brogy: Buen intento,", "hormiguita."],
                            ["Brogy: Mañana le gano a Dorry.", "Seguro. ¡Gabababa!"]),
                  "goldenweek": ("VILEPLUME", 48, "FLAG_UNK_417",
                                 ["Miss Goldenweek: ...", "¿Te pinto? Elige un color."],
                                 ["Miss Goldenweek: Se me corrió la", "pintura. Me voy a tomar el té."],
                                 ["Miss Goldenweek: Qué bonito color", "el de la derrota."],
                                 ["Miss Goldenweek: Chsss.", "Es la hora del té."]),
                  "mr5_lg": ("NIDOQUEEN", 49, "FLAG_UNK_418",
                             ["Mr. 5: Otra vez tú. Hoy no", "traigo la pólvora mojada."],
                             ["Mr. 5: ¡Ni con pólvora seca!"],
                             ["Mr. 5: Cuenta saldada."],
                             ["Mr. 5: Me quedo a la sombra."]),
                  "valentine_lg": ("NIDORAN_M", 48, "FLAG_UNK_419",
                                   ["Miss Valentine: ¡Kyahaha! Hoy peso", "más ligero... y más fuerte."],
                                   ["Miss Valentine: ¡Mi sombrilla,", "otra vez!"],
                                   ["Miss Valentine: Peso mío,", "dolor tuyo."],
                                   ["Miss Valentine: Ni me mires."]),
                  "tricera": ("PARASECT", 49, "FLAG_UNK_41A",
                              ["(El triceratops baja los cuernos.)", "¡No le gusta que lo miren!"],
                              ["(Resopla, se da media vuelta", "y se pone a pastar.)"],
                              ["(Te aparta de un cabezazo.)"],
                              ["(Pasta tan tranquilo.)"]),
                  "trex": ("PARAS", 51, "FLAG_UNK_41B",
                           ["(El tiranosaurio olfatea tu", "comida.) ¡¡GROAAAR!!"],
                           ["(El tiranosaurio se retira con", "la cola entre las patas.)"],
                           ["(Te lanza un bufido y se va.)"],
                           ["(Ronca como un volcán.)"]),
                  "smilodon": ("DIGLETT", 48, "FLAG_UNK_41C",
                               ["(Un felino de colmillos largos", "te enseña los dientes.)"],
                               ["(Se lame una pata y hace como", "que aquí no ha pasado nada.)"],
                               ["(Te gruñe y vuelve a su sitio.)"],
                               ["(Ronronea como un trueno.)"]),
                  "ptero": ("VENOMOTH", 48, "FLAG_UNK_41D",
                            ["(Un pterosaurio grazna desde", "las ruinas. ¡Se lanza en picado!)"],
                            ["(Sale volando hacia los", "volcanes.)"],
                            ["(Vuelve a su percha, muy ufano.)"],
                            ["(Planea en círculos.)"]),
                  "pez": ("DUGTRIO", 52, "FLAG_UNK_41E",
                          ["(Algo enorme se mueve en el lago.)", "¡Un pez capaz de tragarse islas!"],
                          ["(El pez se hunde en el lago", "con un eructo tremendo.)"],
                          ["(La ola te devuelve a la orilla.)"],
                          ["(Solo quedan burbujas.)"])},
        carteles=[
            (41, 79, ["LITTLE GARDEN", "La isla donde nada ha cambiado."]),
            (40, 68, ["¡Cuidado! Fauna grande.", "MUY grande."]),
        ],
        puertas=[],
    ),
    # ---------------- Grand Line: Whiskey Peak (ocupa Pueblo Paleta y casas de Kanto) ----------------
    # ---------------- Isla de Drum (ocupa Ciudad Plateada) ----------------
    # ---------------- Alabasta ----------------
    "alabasta": dict(
        eventos="049_T04", guion="scr_seq_0758_T04", textos="msg_0467_T04", constantes="event_T04",
        gente=[
            # la banda, con ropa de desierto, en el puerto de Nanohana
            ("vivi_al", 60, 81, ABAJO, MIRA, ["Vivi: Esta es mi tierra. Si os", "cansáis, yo os curo."]),
            ("usopp_al", 54, 82, DERECHA, QUIETO, ["Usopp: Yo vigilo el barco."]),
            ("karoo_al", 62, 79, IZQUIERDA, QUIETO, ["Karoo: ¡Cuaaac!", "(Te enseña su cantimplora.)"]),
            ("zoro_al", 53, 77, ABAJO, MIRA, ["Zoro: ¿Norte, sur...? Aquí toda la", "arena parece la misma."]),
            ("nami_al", 54, 75, ABAJO, MIRA, ["Nami: El río Sandora se cruza por", "los dos puentes. No te pierdas."]),
            ("sanji_al", 63, 76, IZQUIERDA, MIRA, ["Sanji: ¡Qué especias! Luego os", "preparo algo que quite la sed."]),
            ("chopper_al", 53, 75, ABAJO, MIRA, ["Chopper: Bebed agua cada poco.", "¡Es una orden del médico!"]),
            # el puerto
            ("smoker_al", 58, 66, ABAJO, QUIETO, ["Smoker: Otra vez tú."]),
            ("tashigi_al", 61, 66, ABAJO, QUIETO, ["Tashigi: ¡Alto!"]),
            ("mercader_al", 51, 74, DERECHA, MIRA, ["Mercader: Agua, telas, perfumes...", "Todo menos un camello de repuesto."]),
            ("bailarina_al", 58, 71, ABAJO, MIRA, ["Bailarina: En la taberna hay un", "forastero con sombrero naranja."]),
            ("soldado_al", 56, 64, DERECHA, MIRA, ["Soldado: El rey está en Alubarna,", "al nordeste, pasado el río."]),
            ("mercader_al3", 48, 73, ABAJO, MIRA, ["Pastor: Al oeste del río hay ruinas,", "y más allá, un café muy raro."]),
            # el desierto
            ("camello", 48, 58, ABAJO, QUIETO, ["(Un camello te mira con sus", "larguísimas pestañas.)"]),
            ("soldado_al3", 60, 42, ABAJO, MIRA, ["Guarda: Esto fue Erumalu. Antes", "llovía; mira cómo está ahora."]),
            ("sandora", 36, 66, ABAJO, QUIETO, ["(La arena se mueve.)"]),
            ("warusagi", 60, 52, ABAJO, QUIETO, ["(Un warusagi extiende las alas.)"]),
            ("pato", 42, 46, ABAJO, QUIETO, ["(Un pato enorme te cierra el paso.)"]),
            ("dugong", 80, 72, DERECHA, QUIETO, ["(Un dugong te saluda al estilo", "de las artes marciales.)"]),
            # Katorea
            ("koza", 106, 68, ABAJO, QUIETO, ["Koza: Este fuerte es rebelde."]),
            ("rebelde", 101, 70, ABAJO, QUIETO, ["Rebelde: ¿Quién va?"]),
            ("rebelde2", 111, 70, ABAJO, MIRA, ["Exploradora: Sin lluvia no hay", "cosecha. Por eso estamos aquí."]),
            ("bailarina_al3", 95, 69, ABAJO, MIRA, ["En Katorea todavía tenemos agua.", "Cuidamos las acequias como oro."]),
            # Yuba y Rainbase
            ("toto", 14, 24, ABAJO, MIRA, ["Toto: Sigo cavando. El agua está", "ahí abajo, lo noto en los huesos."]),
            ("soldado_al2", 26, 53, IZQUIERDA, MIRA, ["Soldado: En el casino de la", "pirámide manda un tal Crocodile."]),
            ("mercader_al2", 10, 65, ABAJO, MIRA, ["Mercader: En Rainbase se juega", "hasta la última moneda."]),
            # Alubarna
            ("capitan_al", 100, 31, ABAJO, MIRA, ["Capitán: Alubarna resiste. El rey", "os recibirá en el palacio."]),
            ("mr4", 97, 26, DERECHA, QUIETO, ["Mr. 4: Fooo..."]),
            ("merry", 91, 26, DERECHA, QUIETO, ["Miss Merry: ¡Fuera!"]),
            ("lassoo", 98, 26, ABAJO, QUIETO, ["(Un perro salchicha estornuda.)"]),
            ("mr1", 112, 18, ABAJO, QUIETO, ["Mr. 1: ..."]),
            ("doublefinger", 114, 18, ABAJO, QUIETO, ["Miss Doublefinger: ¿Vienes solo?"]),
            ("bailarina_al2", 119, 28, IZQUIERDA, MIRA, ["Los del reloj dan las horas aunque", "no quede nadie para escucharlas."]),
        ],
        cura=("vivi_al",),
        relevo="usopp_al",
        huyen=("mr1", "doublefinger", "mr4", "merry"),
        fases={"mr1": [("BELLSPROUT", ["Mr. 1: Mi cuerpo es acero."])],
               "doublefinger": [("VICTREEBEL", ["Miss Doublefinger: ¡Toge toge!", "Ahora pincho de verdad."])],
               "merry": [("GOLEM", ["Miss Merry: ¡Mogu mogu!", "¡Ahora soy toda topo!"])],
               "lassoo": [("RAPIDASH", ["(Lassoo se convierte en cañón.)"])],
               "smoker_al": [("CHANSEY", ["Smoker: Las balas me atraviesan.", "¡Humo en las piernas!"]),
                          ("TANGELA", ["Smoker: ¡Cuerpo de humo!", "Intenta agarrar esto."])]},
        combates={"smoker_al": ("KAKUNA", 68, "FLAG_UNK_52A",
                  ["Smoker: ¿Otra vez tú? Esta vez no", "hay corriente que te salve."],
                  ["Smoker: Tsk. Hoy tengo otra presa."],
                  ["Smoker: Al calabozo."],
                  ["Smoker: Largo de mi vista."]),
                  "tashigi_al": ("DODRIO", 64, "FLAG_UNK_52B",
                  ["Tashigi: He entrenado desde la", "última vez. ¡En guardia!"],
                  ["Tashigi: Todavía no es bastante..."],
                  ["Tashigi: ¡Lo he logrado!"],
                  ["Tashigi: La próxima vez ganaré."]),
                  "sandora": ("GENGAR", 66, "FLAG_UNK_52C",
                  ["(La arena revienta: ¡es un lagarto", "gigante!)"],
                  ["(El lagarto se entierra otra vez.)"],
                  ["(Te sepulta en la duna.)"],
                  ["(Solo asoma la cresta.)"]),
                  "warusagi": ("ONIX", 62, "FLAG_UNK_52D",
                  ["(Un warusagi quiere tu comida.)", "¡Cuidado!"],
                  ["(Se va volando, muy digno.)"],
                  ["(Se lleva tu merienda.)"],
                  ["(Se limpia las plumas.)"]),
                  "pato": ("GASTLY", 62, "FLAG_UNK_52E",
                  ["(El pato infla el pecho y se pone", "las gafas.)"],
                  ["(El pato te hace un saludo.)"],
                  ["(Grazna victorioso.)"],
                  ["(Se echa a la sombra.)"]),
                  "dugong": ("SHELLDER", 63, "FLAG_UNK_52F",
                  ["(El dugong adopta una postura de", "combate.)"],
                  ["(Se inclina: quiere ser tu alumno.)"],
                  ["(Practica su victoria.)"],
                  ["(Hace flexiones.)"]),
                  "koza": ("SEEL", 66, "FLAG_UNK_531",
                  ["Koza: Si venís de parte del rey,", "demostrad que no mentís."],
                  ["Koza: Peleáis de frente. Os creo.", "Detendré a mis hombres."],
                  ["Koza: Volved por donde vinisteis."],
                  ["Koza: Ojalá llueva pronto."]),
                  "rebelde": ("MUK", 61, "FLAG_UNK_532",
                  ["Rebelde: ¿Espías del rey?", "¡A las armas!"],
                  ["Rebelde: Vale, vale. Pasad."],
                  ["Rebelde: ¡Fuera del fuerte!"],
                  ["Rebelde: No he visto nada."]),
                  "mr4": ("GEODUDE", 67, "FLAG_UNK_533",
                  ["Mr. 4: Cua...tro... cien... boooolas."],
                  ["Mr. 4: Aaay..."],
                  ["Mr. 4: Strii...ke."],
                  ["Mr. 4: ..."]),
                  "merry": ("GRAVELER", 66, "FLAG_UNK_534",
                  ["Miss Merry: ¡Deprisa, deprisa!", "¡No tengo todo el día!"],
                  ["Miss Merry: ¡Ay, mi espalda!"],
                  ["Miss Merry: ¡Lenta lo serás tú!"],
                  ["Miss Merry: ..."]),
                  "lassoo": ("PONYTA", 65, "FLAG_UNK_535",
                  ["(El perro salchicha estornuda una", "bola de béisbol.)"],
                  ["(Se hace un ovillo.)"],
                  ["(Ladra contento.)"],
                  ["(Duerme.)"]),
                  "mr1": ("MACHAMP", 69, "FLAG_UNK_536",
                  ["Mr. 1: El jefe no quiere visitas."],
                  ["Mr. 1: Has... cortado el acero."],
                  ["Mr. 1: Vete."],
                  ["Mr. 1: ..."]),
                  "doublefinger": ("WEEPINBELL", 68, "FLAG_UNK_537",
                  ["Miss Doublefinger: ¿Jugamos?", "Cuidado, que araño."],
                  ["Miss Doublefinger: Qué fastidio..."],
                  ["Miss Doublefinger: Pobrecito."],
                  ["Miss Doublefinger: Déjame en paz."])},
        carteles=[
            (54, 64, ["NANOHANA", "Puerto de Alabasta."]),
            (61, 56, ["ERUMALU", "La ciudad de las ruinas."]),
            (26, 54, ["RAINBASE", "Ciudad de los sueños."]),
            (20, 28, ["YUBA", "Aquí se sigue cavando."]),
            (108, 31, ["ALUBARNA", "Capital del reino."]),
        ],
        puertas=[(A["taberna"], "MAP_SAFFRON_FIGHTING_DOJO", 0),
                 (A["cafe"], "MAP_CERULEAN_EAST_HOUSE", 0),
                 (A["casino"], "MAP_CELADON_GAME_CORNER", 0),
                 (A["palacio"], "MAP_BATTLE_FRONTIER_BATTLE_CASTLE", 0)],
    ),
    "taberna_al": dict(                                 # sala de madera (era un dojo)
        eventos="355_T11R0101", guion="scr_seq_0832_T11R0101", textos="msg_0533_T11R0101",
        constantes="event_T11R0101",
        gente=[
            ("ace_al", 7, 4, ABAJO, QUIETO, ["Ace: (Cabecea sobre el plato.)"]),
            ("tabernero_w", 4, 4, DERECHA, MIRA, ["Tabernero: Zumo de cactus, lo más", "fresco que tengo."]),
            ("comerciante", 11, 8, IZQUIERDA, MIRA, ["Se ha dormido comiendo tres veces.", "Y aun así pide postre."]),
            ("nina", 3, 10, DERECHA, MIRA, ["Mi abuela dice que antes llovía", "aquí todos los inviernos."]),
        ],
        combates={"ace_al": ("FARFETCHD", 68, "FLAG_UNK_538",
                  ["Ace: ¿Eh? Me había dormido. Oye,", "¿echamos un pulso de fuego?"],
                  ["Ace: Sigues igual de cabezota.", "Cuídate en la Grand Line."],
                  ["Ace: Te falta comer más."],
                  ["Ace: Gracias por la compañía."])},
        carteles=[],
        puertas=[((7, 14), "MAP_CERULEAN", 0)],
    ),
    "cafe_al": dict(
        eventos="385_T04R0201", guion="scr_seq_0764_T04R0201", textos="msg_0472_T04R0201",
        constantes="event_T04R0201",
        gente=[
            ("bonclay", 5, 3, ABAJO, QUIETO, ["Mr. 2: ¡Un, dos, pirueta!"]),
            ("vecina_o", 8, 6, IZQUIERDA, MIRA, ["Camarera: Aquí nadie pregunta", "nombres. Solo números."]),
        ],
        fases={"bonclay": [("TENTACRUEL", ["Mr. 2: ¡Mira quién soy ahora!", "¡El arte de la imitación!"])]},
        combates={"bonclay": ("TENTACOOL", 68, "FLAG_UNK_539",
                  ["Mr. 2: ¡Un, dos! ¿Quién eres tú?", "¡Baila conmigo!"],
                  ["Mr. 2: Has bailado con el alma.", "¡Ya somos amigos!"],
                  ["Mr. 2: ¡Bravísimo yo!"],
                  ["Mr. 2: ¡Vuelve cuando quieras, amigo!"])},
        carteles=[],
        puertas=[((4, 8), "MAP_CERULEAN", 1)],
    ),
    "casino_al": dict(
        eventos="489_T07SP0101", guion="scr_seq_0806_T07SP0101", textos="msg_0511_T07SP0101",
        constantes="event_T07SP0101",
        gente=[
            ("crocodile", 7, 5, ABAJO, QUIETO, ["Crocodile: ..."]),
            ("robin_al", 9, 5, ABAJO, QUIETO, ["Miss All Sunday: El jefe te espera.", "Yo solo miro."]),
            ("mr3_al", 3, 9, DERECHA, MIRA, ["Mr. 3: ¿Otra vez tú? Yo aquí solo", "sirvo las bebidas..."]),
            ("goldenweek_al", 4, 9, ABAJO, MIRA, ["(Goldenweek pinta las fichas", "de colores.)"]),
            ("bananawani", 11, 4, ABAJO, QUIETO, ["(Un cocodrilo con plátanos", "abre la boca.)"]),
        ],
        fases={"crocodile": [("MACHOKE", ["Crocodile: Mi cuerpo es arena.", "¡No puedes tocarme!"])]},
        combates={"bananawani": ("HAUNTER", 66, "FLAG_UNK_530",
                  ["(Un cocodrilo con plátanos sale del", "canal. ¡Tiene hambre!)"],
                  ["(Vuelve al agua refunfuñando.)"],
                  ["(Se relame.)"],
                  ["(Toma el sol.)"]),
                  "crocodile": ("MACHOP", 70, "FLAG_UNK_53A",
                  ["Crocodile: ¿Un crío quiere salvar", "un reino? La arena te tragará."],
                  ["Crocodile: ¿Vencido... por un", "simple novato?"],
                  ["Crocodile: Vuelve al desierto."],
                  ["(Crocodile ya no está.)"])},
        huyen=("crocodile",),
        carteles=[],
        puertas=[((7, 12), "MAP_CERULEAN", 2)],
    ),
    "palacio_al": dict(                                 # el salón real (era el vestíbulo del castillo)
        eventos="248_D32R0501", guion="scr_seq_0086_D32R0501", textos="msg_0109_D32R0501",
        constantes="event_D32R0501",
        gente=[
            ("cobra", 5, 10, DERECHA, QUIETO, ["Cobra: Un rey sin pueblo no es", "nada. Gracias por venir."]),
            ("vivi_princesa", 5, 9, DERECHA, MIRA, ["Vivi: Padre, ellos son mis", "amigos. Confía en ellos."]),
            ("igaram_al", 8, 11, ARRIBA, MIRA, ["Igaram: ¡Ma, ma, maaa! La princesa", "ha vuelto a casa."]),
            ("pell", 12, 8, ABAJO, QUIETO, ["Pell: ¿Quieres probar mis alas?"]),
            ("chaka", 12, 11, ARRIBA, QUIETO, ["Chaka: ¿Un combate de guardia?"]),
            ("terracotta", 10, 8, ABAJO, MIRA, ["Terracotta: ¡A la mesa todos!", "Con hambre no se salva un reino."]),
        ],
        fases={"pell": [("SLOWBRO", ["Pell: Ahora, con mis alas."])], "chaka": [("MAGNETON", ["Chaka: ¡Forma de chacal!"])]},
        combates={"pell": ("SLOWPOKE", 67, "FLAG_UNK_414",
                  ["Pell: Enséñame de qué eres capaz."],
                  ["Pell: El reino está en buenas manos."],
                  ["Pell: Aún puedes volar más alto."],
                  ["Pell: Vigilo desde el cielo."]),
                  "chaka": ("MAGNEMITE", 67, "FLAG_UNK_41F",
                  ["Chaka: La guardia real no cede.", "¡Desenvaina!"],
                  ["Chaka: Bien peleado."],
                  ["Chaka: Más entrenamiento."],
                  ["Chaka: A tus órdenes."])},
        carteles=[],
        puertas=[((21, 9), "MAP_CERULEAN", 3), ((21, 8), "MAP_CERULEAN", 3), ((21, 10), "MAP_CERULEAN", 3)],
    ),
    "drum": dict(
        eventos="048_T03", guion="scr_seq_0750_T03", textos="msg_0460_T03", constantes="event_T03",
        gente=[
            ("vivi_dr", 50, 78, ABAJO, MIRA, ["Vivi: ¡Qué frío! Nami arde de", "fiebre... Por ahora, descansad."]),
            ("dalton", 25, 54, ABAJO, QUIETO, ["Dalton: En Bighorn no queremos", "piratas. Demuéstrame quién eres."]),
            ("wapol", 48, 13, ABAJO, QUIETO, ["Wapol: ¡El castillo es mío!"]),
            ("chess", 41, 17, DERECHA, QUIETO, ["Chess: Alto ahí."]),
            ("kuromarimo", 55, 17, IZQUIERDA, QUIETO, ["Kuromarimo: Alto ahí."]),
            ("chopper", 52, 11, ABAJO, QUIETO, ["Chopper: ¡N-no te acerques!", "(Se esconde detrás de sí mismo.)"]),
            ("soldado_dr", 45, 43, DERECHA, QUIETO, ["Soldado: ¡Por orden del rey!"]),
            ("soldado_dr2", 55, 30, IZQUIERDA, QUIETO, ["Soldado: ¡Nadie sube al castillo!"]),
            ("lapahn", 39, 35, ABAJO, QUIETO, ["(Un lapahn enorme te mira.)"]),
            ("bear", 42, 60, DERECHA, QUIETO, ["(Un oso con gorro te saluda.)"]),
            ("walkie", 72, 64, ABAJO, QUIETO, ["(Un walkie blanco bosteza.)"]),
            ("reno", 20, 70, IZQUIERDA, QUIETO, ["(Un reno escarba en la nieve.)"]),
            ("cabra", 15, 57, DERECHA, MIRA, ["(Una cabra mastica tu manga.)", "¡Beee!"]),
            ("aldeano_dr", 29, 56, ABAJO, MIRA, ["Aldeano: Bienvenido a Bighorn,", "el pueblo más grande de la isla."]),
            ("aldeana_dr", 17, 56, ABAJO, MIRA, ["Aldeana: El rey se llevó a todos", "los médicos. Solo queda la Doctora."]),
            ("aldeano_dr2", 75, 57, ABAJO, MIRA, ["Aldeano: En Cocoa Weed el río se", "hiela entero. Cruza por el puente."]),
            ("aldeana_dr2", 80, 57, ABAJO, MIRA, ["Aldeana: Cuidado en las matas.", "Los lapahn cazan en manada."]),
            ("nino_dr", 75, 74, ABAJO, MIRA, ["Niño: ¡Vi un reno andando a dos", "patas! ¡Palabra!"]),
            ("nina_dr", 68, 74, ABAJO, MIRA, ["Niña: La Doctora vive arriba, en el", "castillo. Y cobra muy caro."]),
            ("maria", 66, 56, ABAJO, MIRA, ["Maria: Bienvenido. Aquí la sopa", "se sirve ardiendo."]),
        ],
        cura=("vivi_dr",),
        huyen=("wapol",),
        fases={"chess": [("ARCANINE", ["Chess: ¡Kuromarimo, ahora!", "Los dos: ¡CHESSMARIMO!"])],
               "wapol": [("PSYDUCK", ["Wapol: ¡Me lo como todo!", "¡WAPOL HOUSE!"]),
                         ("GOLDUCK", ["Wapol: ¡Todavía no has visto nada!", "¡Mi cuerpo entero es un arma!"])]},
        combates={"wapol": ("PERSIAN", 60, "FLAG_UNK_51F",
                            ["Wapol: ¿Médicos? ¿Piratas?", "¡Os voy a comer a todos!"],
                            ["Wapol: ¡Mi castillo! ¡Mi coronaaa!", "(Sale volando por encima del muro.)"],
                            ["Wapol: ¡Ñam! Estaba riquísimo."],
                            ["(Wapol ya no está.)"]),
                  "chess": ("PRIMEAPE", 56, "FLAG_UNK_520",
                            ["Chess: Alto ahí. Mis flechas no", "fallan ni con ventisca."],
                            ["Chess: Nos habéis deshecho..."],
                            ["Chess: Blanco perfecto."],
                            ["Chess: Mi arco se ha congelado..."]),
                  "kuromarimo": ("GROWLITHE", 56, "FLAG_UNK_521",
                                 ["Kuromarimo: ¡Guantes calentitos y", "puños más calentitos todavía!"],
                                 ["Kuromarimo: ¡Chess, plan B!"],
                                 ["Kuromarimo: ¡Toma abrigo!"],
                                 ["Kuromarimo: Déjame peinarme."]),
                  "dalton": ("MANKEY", 57, "FLAG_UNK_522",
                             ["Dalton: En Bighorn no queremos", "piratas. Demuéstrame quién eres."],
                             ["Dalton: Peleas con honor. La aldea", "es tuya. Sube al castillo."],
                             ["Dalton: Vuelve a tu barco."],
                             ["Dalton: El camino sube por el", "centro de la isla. Abrígate."]),
                  "soldado_dr": ("ALAKAZAM", 54, "FLAG_UNK_523",
                                 ["Soldado: ¡Por orden del rey,", "no pasa nadie sin permiso!"],
                                 ["Soldado: ¡Retirada!"], ["Soldado: Circulando."],
                                 ["Soldado: No he visto nada."]),
                  "soldado_dr2": ("ALAKAZAM", 55, "FLAG_UNK_524",
                                  ["Soldado: ¡Nadie sube al castillo!"],
                                  ["Soldado: Sube, sube..."], ["Soldado: ¡Abajo otra vez!"],
                                  ["Soldado: Qué frío hace aquí."]),
                  "lapahn": ("POLIWAG", 55, "FLAG_UNK_525",
                             ["(Un lapahn enorme te mira.)", "¡Levanta las zarpas!"],
                             ["(El lapahn resopla y se va a su", "madriguera.)"],
                             ["(Te entierra en la nieve.)"],
                             ["(Se hace el dormido.)"]),
                  "bear": ("POLIWHIRL", 56, "FLAG_UNK_526",
                           ["(Un oso con gorro te saluda.", "Si no respondes, se ofende...)"],
                           ["(El oso se inclina y sigue su", "camino.)"],
                           ["(El oso se marcha, muy digno.)"],
                           ["(El oso levanta el gorro.)"]),
                  "walkie": ("POLIWRATH", 55, "FLAG_UNK_527",
                             ["(Un walkie blanco abre una boca", "en la que cabe un barril.)"],
                             ["(Se tumba sobre el hielo.)"],
                             ["(Te estornuda encima.)"],
                             ["(Ronca bajito.)"]),
                  "reno": ("ABRA", 53, "FLAG_UNK_528",
                           ["(Un reno baja la cornamenta.)"],
                           ["(El reno se calma y te olisquea.)"],
                           ["(Te aparta de un topetazo.)"],
                           ["(Escarba buscando hierba.)"]),
                  "cabra": ("KADABRA", 52, "FLAG_UNK_529",
                            ["(Una cabra mastica tu manga.)", "¡Beee!"],
                            ["(Suelta la manga, ofendida.)"],
                            ["(Se come el botón.) ¡Beee!"],
                            ["¡Beee!"])},
        carteles=[
            (43, 79, ["ISLA DE DRUM", "Abrigaos antes de seguir."]),
            (48, 46, ["SUBIDA AL CASTILLO", "Cuidado con las avalanchas."]),
        ],
        puertas=[(D["dalton"], "MAP_PEWTER_NORTHEAST_HOUSE", 0),
                 (D["hiriluk"], "MAP_PEWTER_SOUTHWEST_HOUSE", 0),
                 (D["clinica"], "MAP_SS_AQUA_1F_SOUTHEAST_ROOMS", 0)],
    ),
    "casa_dalton": dict(
        eventos="425_T03R0201", guion="scr_seq_0756_T03R0201", textos="msg_0465_T03R0201",
        constantes="event_T03R0201",
        gente=[("aldeana_dr", 4, 5, ABAJO, MIRA, ["Siéntate junto a la estufa.", "Dalton siempre deja sopa hecha."])],
        carteles=[],
        puertas=[((4, 8), "MAP_PEWTER", 0)],
    ),
    "cabana_hiriluk": dict(
        eventos="430_T03R0601", guion="scr_seq_0757_T03R0601", textos="msg_0466_T03R0601",
        constantes="event_T03R0601",
        gente=[("hiriluk", 8, 5, ABAJO, MIRA, ["Hiriluk: ¡Ja! Mi medicina cura el", "frío, la pena y los juanetes.",
                                               "Bueno... todavía la estoy probando."])],
        carteles=[],
        puertas=[((4, 8), "MAP_PEWTER", 1)],
    ),
    "clinica_drum": dict(                               # una sala con camas (era un camarote)
        eventos="280_P01R0303", guion="scr_seq_0158_P01R0303", textos="msg_0261_P01R0303",
        constantes="event_P01R0303",
        gente=[
            ("kureha", 9, 7, ABAJO, QUIETO, ["Kureha: ¿Fiebre? ¡Juventud es lo", "que os falta! ...Ya está curado."]),
            ("isshi", 5, 8, DERECHA, MIRA, ["Médico: Los veinte volvimos al", "hospital. Nada de reverencias."]),
        ],
        cura=("kureha",),
        carteles=[],
        puertas=[((9, 2), "MAP_PEWTER", 2)],
    ),
    "whiskey": dict(
        eventos="046_T01", guion="scr_seq_0735_T01", textos="msg_0446_T01", constantes="event_T01",
        gente=[
            ("nina_w", 45, 48, ABAJO, MIRA, ["¡Bienvenidos, piratas!", "¡Esta noche hay banquete en la plaza!"]),
            ("vecina", 20, 30, ABAJO, MIRA, ["Aquí a los forasteros los mimamos.", "Demasiado, diría yo."]),
            ("vecino_w", 48, 35, IZQUIERDA, MIRA, ["¿Has visto los cactus del monte?", "No te acerques: pinchan."]),
            ("vivi", 30, 48, DERECHA, MIRA, ["Vivi: En este pueblo nadie es", "lo que parece. Ándate con ojo."]),
            ("karoo", 31, 48, IZQUIERDA, QUIETO, ["Karoo: ¡Cuaaac!"]),
            ("valentine", 30, 30, ABAJO, QUIETO, ["Miss Valentine: ¡Kyahaha!", "¿Te peso un poquito encima?"]),
            ("mr5", 56, 30, IZQUIERDA, QUIETO, ["Mr. 5: Vengo a hacer limpieza.", "Y tú estás en medio."]),
            ("robin", 88, 9, IZQUIERDA, QUIETO, ["Desconocida: Desde aquí se ve todo.", "Incluido tú. ¿Jugamos?"]),
            ("mr13", 16, 15, ABAJO, QUIETO, ["Mr. 13: ...", "(La nutria te mira muy seria.)"]),
            ("friday", 21, 15, ABAJO, QUIETO, ["Miss Friday: ¡Kraaa!", "(La buitre abre las alas.)"]),
        ],
        combates={"mr5": ("NIDOQUEEN", 45, "FLAG_UNK_407",
                          ["Mr. 5: Vengo a hacer limpieza.", "Y tú estás en medio. ¡Bum!"],
                          ["Mr. 5: No puede ser...", "Mi pólvora, mojada..."],
                          ["Mr. 5: Demasiado fácil."],
                          ["Mr. 5: Déjame recoger el humo."]),
                  "valentine": ("NIDORAN_M", 42, "FLAG_UNK_408",
                                ["Miss Valentine: ¡Kyahaha!", "¿Te peso un poquito encima?"],
                                ["Miss Valentine: ¡Ay, mi sombrilla!", "Hoy no tengo el día ligero."],
                                ["Miss Valentine: ¡Chof! Aplastado."],
                                ["Miss Valentine: Estoy a dieta."]),
                  "robin": ("NIDORINO", 50, "FLAG_UNK_409",
                            ["Desconocida: Desde aquí se ve todo.", "Incluido tú. ¿Jugamos?"],
                            ["Desconocida: Interesante capitán.", "Nos volveremos a ver."],
                            ["Desconocida: Vuelve más tarde."],
                            ["Desconocida: Hermosa vista, ¿no?"]),
                  "mr13": ("JIGGLYPUFF", 38, "FLAG_UNK_40A",
                           ["Mr. 13: ...", "(La nutria saca algo redondo.)"],
                           ["Mr. 13: ...", "(Se sienta, muy ofendida.)"],
                           ["Mr. 13: ...", "(Apunta algo en un papel.)"],
                           ["Mr. 13: ..."]),
                  "friday": ("WIGGLYTUFF", 38, "FLAG_UNK_40B",
                             ["Miss Friday: ¡Kraaa!", "(La buitre se lanza en picado.)"],
                             ["Miss Friday: Kra...", "(Se arregla las plumas y te ignora.)"],
                             ["Miss Friday: ¡Kra, kra, kra!"],
                             ["Miss Friday: Kra."])},
        carteles=[
            (42, 47, ["WHISKEY PEAK", "El pueblo que siempre celebra."]),
            (16, 22, ["CEMENTERIO", "Silencio, por favor."]),
        ],
        puertas=[(W["taberna_wp"], "MAP_PALLET_TOWN_REDS_HOUSE_1F", 0),
                 (W["posada"], "MAP_PALLET_TOWN_BLUES_HOUSE_1F", 0),
                 (W["oficina"], "MAP_PALLET_TOWN_REDS_HOUSE_2F", 0),
                 (W["casa_wp"], "MAP_PALLET_TOWN_BLUES_HOUSE_2F", 0),
                 (W["sotano"], "MAP_VIRIDIAN_NORTHEAST_HOUSE", 0),
                 (W["almacen"], "MAP_VIRIDIAN_TRAINER_HOUSE_1F", 0)],
    ),
    "taberna_wp": dict(
        eventos="455_T01R0101", guion="scr_seq_0736_T01R0101", textos="msg_0447_T01R0101",
        constantes="event_T01R0101",
        gente=[
            ("tabernero_w", 5, 4, ABAJO, MIRA, ["¡Barra libre para los valientes!", "Bebe, bebe... y duerme tranquilo."]),
            ("missmonday", 8, 4, ABAJO, QUIETO, ["Miss Monday: ¿Un pulso, chaval?"]),
            ("mira", 2, 6, DERECHA, QUIETO, ["Mira: ¿Otro brindis?"]),
            ("comerciante", 10, 9, IZQUIERDA, MIRA, ["Qué banquete... Llevo tres días", "sin encontrar la puerta."]),
        ],
        combates={"missmonday": ("NIDORINA", 41, "FLAG_UNK_40C",
                                 ["Miss Monday: ¿Un pulso, chaval?", "¡El que pierda paga la ronda!"],
                                 ["Miss Monday: ¡Vaya brazo!", "Pago yo... por esta vez."],
                                 ["Miss Monday: ¡A la lona!"],
                                 ["Miss Monday: Me duele el codo."]),
                  "mira": ("CLEFABLE", 38, "FLAG_UNK_40D",
                           ["Mira: Lástima de banquete.", "Tu cabeza vale más que la cena."],
                           ["Mira: Vale, vale...", "Cobraré otra recompensa."],
                           ["Mira: ¡Cobrado!"],
                           ["Mira: Hoy no he visto nada."])},
        carteles=[],
        puertas=[((5, 11), "MAP_PALLET", 0)],
    ),
    "posada_wp": dict(
        eventos="456_T01R0201", guion="scr_seq_0738_T01R0201", textos="msg_0449_T01R0201",
        constantes="event_T01R0201",
        gente=[
            ("vecina_w", 5, 5, ABAJO, MIRA, ["Posadera: Tienes mala cara.", "Echa una cabezada, yo vigilo."]),
        ],
        cura=("vecina_w",),
        carteles=[],
        puertas=[((4, 8), "MAP_PALLET", 1)],
    ),
    "oficina": dict(
        eventos="458_T01R0102", guion="scr_seq_0737_T01R0102", textos="msg_0448_T01R0102",
        constantes="event_T01R0102",
        gente=[
            ("igaram", 5, 5, ABAJO, QUIETO, ["Igaram: ¡Ma, ma, maaa!"]),
        ],
        combates={"igaram": ("NIDORAN_F", 42, "FLAG_UNK_40E",
                             ["Igaram: ¡Ma, ma, maaa! Soy el alcalde.", "Antes de firmar nada, demuéstrame algo."],
                             ["Igaram: Bravo... Con capitanes así", "quizá haya esperanza."],
                             ["Igaram: Se me ha ido una nota.", "Vuelve a intentarlo."],
                             ["Igaram: Cuida de la señorita."])},
        carteles=[],
        puertas=[((7, 12), "MAP_PALLET", 2)],
    ),
    "casa_wp": dict(
        eventos="459_T01R0202", guion="scr_seq_0739_T01R0202", textos="msg_0450_T01R0202",
        constantes="event_T01R0202",
        gente=[
            ("mr9", 5, 5, ABAJO, QUIETO, ["Mr. 9: ¡Baby, qué sorpresa!"]),
        ],
        combates={"mr9": ("NIDOKING", 40, "FLAG_UNK_40F",
                          ["Mr. 9: ¡Baby, qué sorpresa!", "Un rey como yo no huye. ¡En guardia!"],
                          ["Mr. 9: Mi corona...", "Ni se te ocurra reírte."],
                          ["Mr. 9: ¡Real victoria, baby!"],
                          ["Mr. 9: Estoy practicando volteretas."])},
        carteles=[],
        puertas=[((4, 8), "MAP_PALLET", 3)],
    ),
    "sotano": dict(
        eventos="449_T02R0201", guion="scr_seq_0746_T02R0201", textos="msg_0456_T02R0201",
        constantes="event_T02R0201",
        gente=[
            ("russell", 7, 12, ABAJO, QUIETO, ["Russell: ¿Quién te ha dejado bajar?"]),
            ("vela", 11, 13, IZQUIERDA, QUIETO, ["Vela: ..."]),
        ],
        combates={"russell": ("CLEFAIRY", 38, "FLAG_UNK_410",
                              ["Russell: ¿Quién te ha dejado bajar?", "De esta guarida no sale nadie."],
                              ["Russell: Sal por donde has entrado", "y no digas nada."],
                              ["Russell: A la lista de capturas."],
                              ["Russell: No mires el tablón."]),
                  "vela": ("NINETALES", 39, "FLAG_UNK_411",
                           ["Vela: Las sombras cobran caro.", "Y tú traes precio."],
                           ["Vela: Apaga la luz al salir."],
                           ["Vela: Ni me has visto venir."],
                           ["Vela: ..."])},
        carteles=[],
        puertas=[((7, 17), "MAP_PALLET", 4)],
    ),
    "almacen": dict(
        eventos="450_T02R0301", guion="scr_seq_0747_T02R0301", textos="msg_0457_T02R0301",
        constantes="event_T02R0301",
        gente=[
            ("kato", 3, 4, ABAJO, QUIETO, ["Kato: Esto es un almacén honrado."]),
            ("granjero", 8, 5, IZQUIERDA, MIRA, ["Yo solo cargo barriles.", "Lo que llevan dentro, ni idea."]),
        ],
        combates={"kato": ("VULPIX", 39, "FLAG_UNK_412",
                           ["Kato: Esto es un almacén honrado...", "y yo tengo muy buena puntería."],
                           ["Kato: Se me han mojado las balas."],
                           ["Kato: Diana."],
                           ["Kato: Honradísimo, te lo juro."])},
        carteles=[],
        puertas=[((5, 8), "MAP_PALLET", 5)],
    ),
    "jaya": dict(
        eventos="051_T06", guion="scr_seq_0776_T06", textos="msg_0483_T06", constantes="event_T06",
        gente=[
            # la banda, junto a los muelles
            ("chopper_jy", 21, 47, DERECHA, MIRA, ["Chopper: Este pueblo huele a bronca.", "Ven, que te curo."]),
            ("usopp_jy", 16, 35, DERECHA, QUIETO, ["Usopp: Me quedo vigilando el barco.", "Por valentía, claro."]),
            ("zoro_jy", 17, 51, DERECHA, MIRA, ["Zoro: Si alguien busca pelea, avisa.", "O no avises. Me enteraré."]),
            ("nami_jy", 17, 55, DERECHA, MIRA, ["Nami: Nada de líos en este pueblo.", "Buscamos un rumbo, no un golpe."]),
            ("sanji_jy", 20, 60, ARRIBA, MIRA, ["Sanji: La fruta del puesto no está", "mal. El que la vende, peor."]),
            ("robin_jy", 20, 41, ABAJO, MIRA, ["Robin: Los mapas viejos de esta isla", "no encajan. Falta un trozo."]),
            # Mock Town
            ("roshio", 30, 38, ABAJO, MIRA, ["Roshio: En este pueblo se paga por", "adelantado. Y se huye después."]),
            ("vecina_jy", 36, 44, IZQUIERDA, MIRA, ["Aquí las ventanas se cambian cada", "semana. Ya ni las cerramos."]),
            ("jy_grumete", 11, 40, IZQUIERDA, QUIETO, ["(Un grumete ronca sobre un cabo", "enrollado.)"]),
            ("jy_bruto", 41, 50, IZQUIERDA, QUIETO, ["Pirata: ¿Qué miras?"]),
            ("jy_espada", 30, 53, ARRIBA, QUIETO, ["Espadachín: Mi hoja tiene sed."]),
            ("jy_artillero", 18, 66, ARRIBA, QUIETO, ["Artillero: ¡Aparta del cañón!"]),
            ("burgess", 22, 41, ABAJO, QUIETO, ["Burgess: ¡Wiiihahaha!"]),
            ("augur", 40, 30, ABAJO, QUIETO, ["Augur: El viento ha cambiado."]),
            ("docq", 35, 40, ABAJO, QUIETO, ["Doc Q: Cof, cof..."]),
            ("stronger", 36, 40, ABAJO, QUIETO, ["(El caballo tose más que su dueño.)"]),
            # el bosque
            ("escarabajo", 60, 46, ABAJO, QUIETO, ["(Un escarabajo enorme zumba.)"]),
            ("reptil", 74, 57, IZQUIERDA, QUIETO, ["(Un reptil te enseña los dientes.)"]),
            ("southbird", 71, 43, ABAJO, QUIETO, ["(Un pájaro mira siempre al sur.)"]),
            # la costa de Cricket
            ("masira", 103, 42, ABAJO, QUIETO, ["Masira: ¡Este mar es mi terreno!"]),
            ("shoujou", 112, 42, ABAJO, QUIETO, ["Shoujou: ¡Sondeando el fondo!"]),
            ("jy_grumete2", 99, 46, DERECHA, MIRA, ["Los jefes sacan barcos del fondo.", "Yo solo achico agua."]),
        ],
        cura=("chopper_jy",),
        relevo="usopp_jy",
        huyen=("southbird",),
        combates={
            "jy_bruto": ("PINSIR", 66, "FLAG_UNK_53B",
                         ["Pirata: ¿Qué miras? En este pueblo", "mirar se paga."],
                         ["Pirata: Vale, mira lo que quieras."], ["Pirata: Vuelve con suelto."],
                         ["Pirata: Yo no he visto nada."]),
            "jy_espada": ("TAUROS", 67, "FLAG_UNK_53C",
                          ["Espadachín: Mi hoja lleva todo el", "día sin trabajo."],
                          ["Espadachín: La guardo una temporada."], ["Espadachín: Siguiente."],
                          ["Espadachín: La estoy afilando."]),
            "jy_artillero": ("MAGIKARP", 66, "FLAG_UNK_53D",
                             ["Artillero: ¡Aparta del cañón o", "vas dentro!"],
                             ["Artillero: Se me mojó la mecha."], ["Artillero: ¡Fuego!"],
                             ["Artillero: Hoy no disparo más."]),
            "burgess": ("SCYTHER", 69, "FLAG_UNK_53E",
                        ["Burgess: ¡Wiiihahaha! ¿Luchamos?", "¡Yo nací campeón!"],
                        ["Burgess: ¡Qué pedazo de golpe!"], ["Burgess: ¡Campeóóón!"],
                        ["Burgess: La revancha, otro día."]),
            "augur": ("JYNX", 69, "FLAG_UNK_53F",
                      ["Augur: El destino te ha puesto", "delante de mi mira."],
                      ["Augur: He fallado... Curioso."], ["Augur: Estaba escrito."],
                      ["Augur: Nos volveremos a ver."]),
            "docq": ("ELECTABUZZ", 68, "FLAG_UNK_540",
                     ["Doc Q: ¿Una manzana? Una de ellas", "tiene sorpresa. Cof."],
                     ["Doc Q: Tienes suerte, chico."], ["Doc Q: Se te acabó la suerte."],
                     ["Doc Q: Cof... déjame descansar."]),
            "stronger": ("MAGMAR", 67, "FLAG_UNK_541",
                         ["(El caballo enfermizo se pone en", "pie, muy ofendido.)"],
                         ["(Vuelve a tumbarse.)"], ["(Relincha y tose.)"], ["(Estornuda.)"]),
            "escarabajo": ("LAPRAS", 65, "FLAG_UNK_542",
                           ["(El escarabajo baja en picado.)"],
                           ["(Se aleja zumbando.)"], ["(Zumba victorioso.)"], ["(Trepa a un árbol.)"]),
            "reptil": ("DITTO", 66, "FLAG_UNK_543",
                       ["(El reptil se lanza desde la", "hojarasca.)"],
                       ["(Se escabulle entre las raíces.)"], ["(Silba contento.)"], ["(Toma el sol.)"]),
            "southbird": ("EEVEE", 70, "FLAG_UNK_544",
                          ["(¡El pájaro del sur! Grazna y se", "lanza contra ti.)"],
                          ["(Se deja coger un momento, señala", "al sur y echa a volar.)"],
                          ["(Se burla desde una rama.)"], ["(Ha volado.)"]),
            "masira": ("STARYU", 70, "FLAG_UNK_545",
                       ["Masira: ¿Has venido a robarme el", "botín del fondo? ¡Ni hablar!"],
                       ["Masira: Pegas como un cañonazo.", "Me caes bien."],
                       ["Masira: ¡Al agua, patos!"], ["Masira: A bucear otra vez."]),
            "shoujou": ("STARMIE", 70, "FLAG_UNK_546",
                        ["Shoujou: Mi voz rompe tablas.", "¡Tápate los oídos!"],
                        ["Shoujou: Me has dejado afónico."], ["Shoujou: ¡Sonar perfecto!"],
                        ["Shoujou: Shhh... estoy escuchando."]),
        },
        carteles=[
            (16, 47, ["MOCK TOWN", "Se ruega romper poco."]),
            (46, 45, ["BOSQUE DE JAYA", "Al fondo vive un pájaro muy raro."]),
            (110, 39, ["Casa de Cricket.", "Los sueños se guardan dentro."]),
        ],
        puertas=[(J["pub"], "MAP_VERMILION_CENTRAL_HOUSE", 0),
                 (J["cherry"], "MAP_VERMILION_SOUTH_HOUSE", 0),
                 (J["hotel"], "MAP_VERMILION_FISHING_DUDE_HOUSE", 0),
                 (J["cricket"], "MAP_LAVENDER_SOUTHWEST_HOUSE", 0)],
    ),
    "pub_jy": dict(                                     # el pub de Mock Town
        eventos="320_T06R0401", guion="scr_seq_0783_T06R0401", textos="msg_0489_T06R0401",
        constantes="event_T06R0401",
        gente=[
            ("terry", 5, 7, ABAJO, MIRA, ["Terry: Aquí se sirve sin preguntas.", "Y se cobra sin respuestas."]),
            ("teach", 7, 9, ARRIBA, QUIETO, ["Teach: ¡Zehahaha!"]),
            ("comerciante", 10, 10, IZQUIERDA, MIRA, ["Ese grandullón lleva cinco tartas.", "Dice que así se sueña mejor."]),
        ],
        combates={"teach": ("MR_MIME", 71, "FLAG_UNK_547",
                  ["Teach: ¡Zehahaha! Un sueño grande", "se pelea. ¿Echamos uno?"],
                  ["Teach: ¡Zehahaha! Los sueños no", "se acaban, chico."],
                  ["Teach: ¡Zehahaha! Invita tú."],
                  ["Teach: Nos veremos en el mar."])},
        carteles=[],
        puertas=[((5, 11), "MAP_VERMILION", 0)],
    ),
    "cherry_jy": dict(                                  # el bar de moda, con su pista
        eventos="321_T06R0601", guion="scr_seq_0784_T06R0601", textos="msg_0490_T06R0601",
        constantes="event_T06R0601",
        gente=[
            ("bellamy", 7, 12, ABAJO, QUIETO, ["Bellamy: ¿Todavía aquí?"]),
            ("sarquiss", 11, 13, IZQUIERDA, QUIETO, ["Sarquiss: Este local tiene dueño."]),
        ],
        fases={"bellamy": [("SEADRA", ["Bellamy: ¡Muelles en las piernas!", "A ver si me sigues con la vista."])]},
        combates={"sarquiss": ("GOLDEEN", 70, "FLAG_UNK_548",
                  ["Sarquiss: ¿Venís a brindar por las", "islas del cielo? ¡Qué risa!"],
                  ["Sarquiss: Se me ha torcido la hoja."],
                  ["Sarquiss: Fuera, soñadores."],
                  ["Sarquiss: No digas que perdí."]),
                  "bellamy": ("HORSEA", 72, "FLAG_UNK_549",
                  ["Bellamy: Los sueños son para los", "que no saben robar. ¡Vamos!"],
                  ["Bellamy: ¿Cómo... puede pegar así", "alguien que cree en cuentos?"],
                  ["Bellamy: Sigue soñando, en el suelo."],
                  ["Bellamy: ..."])},
        carteles=[],
        puertas=[((7, 17), "MAP_VERMILION", 1)],
    ),
    "hotel_jy": dict(
        eventos="318_T06R0101", guion="scr_seq_0781_T06R0101", textos="msg_0487_T06R0101",
        constantes="event_T06R0101",
        gente=[
            ("spector", 5, 5, ABAJO, MIRA, ["Spector: El mejor hotel de Jaya.", "Descansa, que te cuido la bolsa."]),
        ],
        cura=("spector",),
        carteles=[],
        puertas=[((4, 8), "MAP_VERMILION", 2)],
    ),
    "casa_cricket": dict(
        eventos="391_T05R0301", guion="scr_seq_0772_T05R0301", textos="msg_0479_T05R0301",
        constantes="event_T05R0301",
        gente=[
            ("cricket", 5, 5, ABAJO, QUIETO, ["Cricket: El cielo está ahí arriba.", "Lo sé, aunque nadie me crea."]),
        ],
        combates={"cricket": ("SEAKING", 71, "FLAG_UNK_54A",
                  ["Cricket: Para subir allá arriba hay", "que tener cabeza dura. ¿La tienes?"],
                  ["Cricket: Dura de sobra. Busca el", "pájaro del sur en el bosque."],
                  ["Cricket: Todavía estás verde."],
                  ["Cricket: Cuando salte la corriente,", "no te lo pienses."])},
        carteles=[],
        puertas=[((4, 8), "MAP_VERMILION", 3)],
    ),
    "skypiea": dict(
        eventos="050_T05", guion="scr_seq_0767_T05", textos="msg_0475_T05", constantes="event_T05",
        gente=[
            # la banda, junto a los muelles de la ciudad blanca
            ("chopper_sk", 29, 63, DERECHA, MIRA, ["Chopper: ¡Camino sobre las nubes!", "Ven, que te curo."]),
            ("usopp_sk", 33, 63, IZQUIERDA, QUIETO, ["Usopp: Yo vigilo el barco.", "Aquí arriba no hay fondo."]),
            ("nami_sk", 23, 57, DERECHA, MIRA, ["Nami: Este mar es de nube.", "No hay carta que lo explique."]),
            # la Puerta del Cielo
            ("amazona", 37, 86, DERECHA, QUIETO, ["Amazona: Sellos, cámara y paciencia.", "Así se entra en la isla del cielo."]),
            ("ganfall", 48, 84, IZQUIERDA, QUIETO, ["Gan Fall: Los cielos no perdonan", "a quien viaja sin escudero."]),
            ("pierre", 51, 84, IZQUIERDA, QUIETO, ["(El ave moteada te mira y resopla.)"]),
            # Angel Island
            ("vecina_sk", 31, 45, DERECHA, MIRA, ["¡Hesó! Así se saluda aquí.", "Prueba: ¡Hesó!"]),
            ("vecino_sk", 17, 50, DERECHA, MIRA, ["Los dials guardan viento, luz y", "sonido. Sin ellos no sabríamos vivir."]),
            ("ejecutor", 44, 44, ABAJO, QUIETO, ["Ejecutor: El puente lleva al bosque", "de Dios. Piénsalo dos veces."]),
            ("ejecutora", 66, 46, IZQUIERDA, QUIETO, ["Ejecutora: Quien pisa el Upper Yard", "acepta las pruebas."]),
            # la aldea shandian
            ("wyper", 24, 18, DERECHA, QUIETO, ["Wyper: No me fío de la gente", "de abajo."]),
            ("genbo", 31, 17, IZQUIERDA, QUIETO, ["Genbo: Mi cañón está cargado.", "Que no se te olvide."]),
            ("raki", 18, 16, DERECHA, QUIETO, ["Raki: Desde lo alto se ve todo.", "Hasta tus dudas."]),
            ("shandia_a", 31, 21, IZQUIERDA, QUIETO, ["Guerrero: Las chozas se levantan", "donde la nube aguanta."]),
            ("shandia_b", 21, 21, DERECHA, QUIETO, ["Guerrera: Cuando suena la campana,", "nadie de aquí se queda quieto."]),
            # las pruebas del Upper Yard
            ("satori", 85, 39, ABAJO, QUIETO, ["Satori: ¡Ho ho hooo! ¿Has venido", "a jugar con las bolas?"]),
            ("hotori", 82, 37, ABAJO, QUIETO, ["Hotori: ¡Somos dos!"]),
            ("kotori", 88, 37, ABAJO, QUIETO, ["Kotori: ¡Y valemos por cuatro!"]),
            ("shura", 85, 51, IZQUIERDA, QUIETO, ["Shura: Mira dónde pisas.", "Aquí el aire está lleno de hilos."]),
            ("fuza", 88, 51, IZQUIERDA, QUIETO, ["(El ave de fuego eriza las plumas.)"]),
            ("gedatsu", 100, 50, DERECHA, QUIETO, ["Gedatsu: ...", "(Se le ha olvidado respirar.)"]),
            ("ohm", 116, 51, IZQUIERDA, QUIETO, ["Ohm: Todo camino acaba en una", "puerta de hierro."]),
            ("holy", 118, 53, IZQUIERDA, QUIETO, ["(El perro blanco se sienta a dos", "patas y te enseña los puños.)"]),
            ("yama", 81, 31, ABAJO, QUIETO, ["Yama: ¡Alto! La balanza decide", "quién sigue subiendo."]),
            ("nola", 99, 28, IZQUIERDA, QUIETO, ["(Una serpiente enorme duerme con", "un ojo abierto.)"]),
        ],
        cura=("chopper_sk",),
        relevo="usopp_sk",
        combates={"ganfall": ("ZAPDOS", 72, "FLAG_OP_000",
                  ["Gan Fall: Antes de seguir, deja que", "mida tu temple. ¡En guardia!"],
                  ["Gan Fall: Buen temple. Que el cielo", "te sea propicio."],
                  ["Gan Fall: Descansa y vuelve."],
                  ["Gan Fall: La lanza recuerda el golpe."]),
                  "pierre": ("MOLTRES", 71, "FLAG_OP_001",
                  ["(Pierre abre las alas. Quiere", "jugar fuerte.)"],
                  ["(Pierre agacha la cabeza, contento.)"],
                  ["(Pierre relincha, orgulloso.)"],
                  ["(Pierre picotea tu sombrero.)"]),
                  "ejecutor": ("SENTRET", 71, "FLAG_OP_002",
                  ["Ejecutor: Nadie cruza sin dar", "cuentas. ¡Defiéndete!"],
                  ["Ejecutor: Pasa. Yo no he visto nada."],
                  ["Ejecutor: Vuelve por donde viniste."],
                  ["Ejecutor: Informaré... algún día."]),
                  "ejecutora": ("FURRET", 71, "FLAG_OP_003",
                  ["Ejecutora: Las pruebas empiezan", "aquí mismo."],
                  ["Ejecutora: Esta la has superado."],
                  ["Ejecutora: Prueba no superada."],
                  ["Ejecutora: Sigue adelante."]),
                  "wyper": ("KABUTO", 73, "FLAG_OP_004",
                  ["Wyper: Si vas a pisar esta tierra,", "demuestra que puedes."],
                  ["Wyper: ...Pegas en serio. No estorbes", "y nos llevaremos bien."],
                  ["Wyper: Vuelve al mar."],
                  ["Wyper: La próxima no será un juego."]),
                  "genbo": ("SNORLAX", 72, "FLAG_OP_005",
                  ["Genbo: ¿Aguantas un cañonazo de nube?"],
                  ["Genbo: Aguantas. Me gusta."],
                  ["Genbo: Sales volando."],
                  ["Genbo: Recargo y repetimos."]),
                  "raki": ("ARTICUNO", 72, "FLAG_OP_006",
                  ["Raki: A ver si eres tan rápido como", "hablas."],
                  ["Raki: Buena puntería la tuya."],
                  ["Raki: Te faltó mirar arriba."],
                  ["Raki: Cuida la retaguardia."]),
                  "shandia_a": ("HOOTHOOT", 71, "FLAG_OP_007",
                  ["Guerrero: ¡Entrena conmigo!"],
                  ["Guerrero: Aprendo de esta derrota."],
                  ["Guerrero: Más piernas."],
                  ["Guerrero: Aquí estaré."]),
                  "shandia_b": ("NOCTOWL", 71, "FLAG_OP_008",
                  ["Guerrera: ¿Vienes a mirar o a pelear?"],
                  ["Guerrera: Vale, has venido a pelear."],
                  ["Guerrera: Venías a mirar."],
                  ["Guerrera: Buen combate."]),
                  "satori": ("FLAREON", 72, "FLAG_OP_009",
                  ["Satori: ¡Ordeal de las bolas!", "¡Ho ho hooo!"],
                  ["Satori: ¡Hooo... se me han pinchado", "todas!"],
                  ["Satori: ¡Ho ho! ¡Explotaste!"],
                  ["Satori: Ho... sin bolas no hay juego."]),
                  "hotori": ("MEWTWO", 71, "FLAG_OP_010",
                  ["Hotori: ¡Dial en mano! ¡Vamos!"],
                  ["Hotori: ¡Hermano, me han ganado!"],
                  ["Hotori: ¡Uno a cero!"],
                  ["Hotori: Sin revancha, sin merienda."]),
                  "kotori": ("MEW", 71, "FLAG_OP_011",
                  ["Kotori: ¡Yo vengo a mi hermano!"],
                  ["Kotori: ¡Ay, que a mí también!"],
                  ["Kotori: ¡Vengado!"],
                  ["Kotori: Volveremos con más dials."]),
                  "shura": ("PORYGON", 72, "FLAG_OP_012",
                  ["Shura: Ordeal de los hilos. De aquí", "no se sale andando."],
                  ["Shura: ¿Has cortado mis hilos?"],
                  ["Shura: Atrapado. Como todos."],
                  ["Shura: Los volveré a tender."]),
                  "fuza": ("QUILAVA", 71, "FLAG_OP_013",
                  ["(Fuza grazna y escupe chispas.)"],
                  ["(Fuza apaga sus plumas y se echa.)"],
                  ["(Fuza grazna victoriosa.)"],
                  ["(Fuza se sacude la ceniza.)"]),
                  "gedatsu": ("OMANYTE", 72, "FLAG_OP_014",
                  ["Gedatsu: Ordeal del pantano.", "Espera... ¿yo era de los buenos?"],
                  ["Gedatsu: Me he hundido en mi propio", "pantano."],
                  ["Gedatsu: ¿He ganado? Qué sorpresa."],
                  ["Gedatsu: Tenía los ojos en blanco."]),
                  "ohm": ("OMASTAR", 73, "FLAG_OP_015",
                  ["Ohm: Ordeal de hierro. No hay", "salida más que por mí."],
                  ["Ohm: La puerta... queda abierta."],
                  ["Ohm: Lo sabía desde el principio."],
                  ["Ohm: Sigue tu camino."]),
                  "holy": ("CYNDAQUIL", 71, "FLAG_OP_016",
                  ["(Holy levanta las patas como un", "boxeador.)"],
                  ["(Holy se tumba panza arriba.)"],
                  ["(Holy aúlla contento.)"],
                  ["(Holy mueve la cola.)"]),
                  "yama": ("DRAGONITE", 73, "FLAG_OP_017",
                  ["Yama: ¡Mi balanza dice que pesas", "demasiado poco! ¡A juicio!"],
                  ["Yama: La balanza... se ha roto."],
                  ["Yama: Culpable."],
                  ["Yama: Absuelto, por esta vez."]),
                  "nola": ("MEGANIUM", 73, "FLAG_OP_018",
                  ["(Nola abre el otro ojo. Y la boca.)"],
                  ["(Nola se enrosca y vuelve a dormir.)"],
                  ["(Nola bosteza, satisfecha.)"],
                  ["(Nola ronca.)"])},
        carteles=[
            (36, 84, ["PUERTA DEL CIELO", "Bienvenidos, viajeros del mar."]),
            (33, 64, ["ANGEL ISLAND", "La ciudad blanca sobre las nubes."]),
            (45, 43, ["Al este: el puente del Upper Yard.", "Cruzar es cosa de cada uno."]),
            (23, 23, ["ALDEA SHANDIAN"]),
            (70, 45, ["UPPER YARD", "Cuatro pruebas guardan el bosque."]),
            (95, 75, ["SHANDORA", "La ciudad de oro."]),
        ],
        puertas=[(S["conis"], "MAP_LAVENDER_HOUSE_OF_MEMORIES", 0),
                 (S["shandia"], "MAP_LAVENDER_VOLUNTEER_POKEMON_HOUSE", 0),
                 (S["santuario"], "MAP_LAVENDER_NAME_RATER", 0)],
    ),
    "casa_conis": dict(                                  # la casa de Conis y Pagaya
        eventos="393_T05R0601", guion="scr_seq_0774_T05R0601", textos="msg_0481_T05R0601",
        constantes="event_T05R0601",
        gente=[
            ("conis", 5, 5, ABAJO, QUIETO, ["Conis: ¡Hesó! Pasad y sentaos.", "Hoy hay fruta de la isla."]),
            ("pagaya", 7, 5, IZQUIERDA, MIRA, ["Pagaya: Perdón, perdón. Arreglo", "dials y se me va el santo."]),
            ("su", 3, 6, DERECHA, QUIETO, ["(El zorro de nube se hace el", "dormido.)"]),
        ],
        carteles=[],
        puertas=[((4, 8), "MAP_LAVENDER", 0)],
    ),
    "choza_shandia": dict(                               # la choza del jefe shandian
        eventos="390_T05R0201", guion="scr_seq_0771_T05R0201", textos="msg_0478_T05R0201",
        constantes="event_T05R0201",
        gente=[
            ("jefe_shandia", 5, 4, ABAJO, QUIETO, ["Jefe: Junto al fuego se entrena.", "Mis mejores guerreros te esperan."]),
            ("aisa", 7, 6, IZQUIERDA, MIRA, ["Aisa: Oigo las voces de todos.", "La tuya hace mucho ruido."]),
            ("kamakiri", 2, 5, DERECHA, QUIETO, ["Kamakiri: Afilo la hoja."]),
            ("braham", 8, 4, IZQUIERDA, QUIETO, ["Braham: Parpadea y habrás perdido."]),
            ("kalgara", 3, 3, ABAJO, QUIETO, ["Kalgara: Un guerrero nunca llega", "tarde a un buen combate."]),
            ("noland", 7, 3, ABAJO, QUIETO, ["Noland: He recorrido muchos mares.", "Siempre queda algo por ver."]),
        ],
        combates={"kamakiri": ("KABUTOPS", 72, "FLAG_OP_019",
                  ["Kamakiri: ¿Probamos el filo?"],
                  ["Kamakiri: Se me ha mellado la hoja."],
                  ["Kamakiri: Un corte limpio."],
                  ["Kamakiri: Vuelve cuando quieras."]),
                  "braham": ("AERODACTYL", 72, "FLAG_OP_020",
                  ["Braham: A ver quién dispara antes."],
                  ["Braham: Tú. Por poco."],
                  ["Braham: Yo. Como siempre."],
                  ["Braham: Buenos reflejos."]),
                  "kalgara": ("BAYLEEF", 74, "FLAG_OP_021",
                  ["Kalgara: ¡Muéstrame tu orgullo!"],
                  ["Kalgara: Eso es un corazón firme."],
                  ["Kalgara: Levántate y prueba otra vez."],
                  ["Kalgara: Me has recordado a alguien."]),
                  "noland": ("CHIKORITA", 74, "FLAG_OP_022",
                  ["Noland: Un explorador también sabe", "defenderse. ¿Listo?"],
                  ["Noland: Magnífico. Lo anotaré."],
                  ["Noland: Aún te queda camino."],
                  ["Noland: Buen viaje, compañero."])},
        carteles=[],
        puertas=[((4, 9), "MAP_LAVENDER", 1)],
    ),
    "santuario_sk": dict(                                   # el santuario de Dios, en lo alto
        eventos="392_T05R0401", guion="scr_seq_0773_T05R0401", textos="msg_0480_T05R0401",
        constantes="event_T05R0401",
        gente=[
            ("enel", 15, 16, ABAJO, QUIETO, ["Enel: Los rayos obedecen a un solo", "dueño. ¿Algo más?"]),
        ],
        fases={"enel": [("JOLTEON", ["Enel: Basta de juegos, mortal.", "Mira lo que es un dios: ¡AMARU!"])]},
        combates={"enel": ("VAPOREON", 74, "FLAG_OP_023",
                  ["Enel: ¿Una banda del mar azul en mi", "santuario? Arrodillaos."],
                  ["Enel: ¿Goma...? ¡Los dioses no", "caen ante una goma!"],
                  ["Enel: Así castiga el cielo."],
                  ["Enel: ..."])},
        carteles=[],
        puertas=[((15, 24), "MAP_LAVENDER", 2)],
    ),
    "cormoran": dict(                                    # Bastión Cormorán, la base de la Marina
        eventos="053_T08", guion="scr_seq_0807_T08", textos="msg_0512_T08", constantes="event_T08",
        gente=[
            ("marino_nv", 57, 66, DERECHA, MIRA, ["Marinero: Las amarras se revisan", "cada vez que cambia la marea."]),
            ("centinela", 29, 33, ABAJO, QUIETO, ["Centinela: Desde la torre norte", "se ve quién entra en el puerto."]),
            ("centinela2", 29, 65, ARRIBA, QUIETO, ["Centinela: Ningún barco pasa la", "bocana sin que yo lo anote."]),
            ("oficial_nv", 56, 27, ABAJO, QUIETO, ["Oficial: Arriba está el mando.", "Límpiate las botas antes de subir."]),
            ("mecanico", 92, 44, IZQUIERDA, MIRA, ["Mecánico: Un casco bien calafateado", "aguanta lo que le echen."]),
            ("marino_nv2", 56, 75, ARRIBA, MIRA, ["Marinero: Hoy en el comedor", "hay guiso. Corre, que se acaba."]),
            ("enfermera_nv", 47, 75, DERECHA, MIRA, ["Enfermera: Bebe agua. El sol", "pega fuerte en estas piedras."]),
            ("marley", 62, 68, DERECHA, QUIETO, ["Marley mayor: Las cuentas de este", "puerto no cuadran. Nunca cuadran."]),
            ("marley2", 64, 67, IZQUIERDA, QUIETO, ["Marley menor: Algún día tendré un", "despacho más grande que el suyo."]),
            ("mecanico2", 96, 56, ARRIBA, QUIETO, ["Mecánico: ¿Intrusos en el astillero?", "¡Con mi llave inglesa no puedes!"]),
            ("drake", 63, 32, ABAJO, QUIETO, ["Drake: Alto. Nadie sube al mando", "sin pasar antes por mí."]),
            ("shepherd", 47, 31, DERECHA, QUIETO, ["Shepherd: Inspección. Tú no estás", "en mi lista, y eso se corrige."]),
        ],
        combates={"mecanico2": ("LANTURN", 72, "FLAG_OP_027",
                  ["Mecánico: ¿Intrusos en el astillero?", "¡Con mi llave inglesa no puedes!"],
                  ["Mecánico: Vale, vale. Cuidado con", "la pintura fresca."],
                  ["Mecánico: Vuelve a tu barco."],
                  ["Mecánico: A trabajar."]),
                  "drake": ("LEDIAN", 75, "FLAG_OP_025",
                  ["Drake: Alto. Nadie sube al mando", "sin pasar antes por mí."],
                  ["Drake: Pasa. El comandante", "sabrá qué hacer contigo."],
                  ["Drake: Hasta aquí has llegado."],
                  ["Drake: Está en su despacho."]),
                  "shepherd": ("SPINARAK", 75, "FLAG_OP_026",
                  ["Shepherd: Inspección. Tú no estás", "en mi lista, y eso se corrige."],
                  ["Shepherd: ... Lo anotaré como", "incidencia menor."],
                  ["Shepherd: Expediente cerrado."],
                  ["Shepherd: No te he visto."])},
        carteles=[
            (56, 66, ["BASTIÓN CORMORÁN", "Base de la Marina."]),
            (66, 27, ["Al norte: el mando.", "A levante: el astillero."]),
        ],
        puertas=[(C["oficina"], "MAP_FUCHSIA_SAFARI_ZONE_WARDEN_HOUSE", 0),
                 (C["prision"], "MAP_SAFFRON_MR_PSYCHIC_HOUSE", 0),
                 (C["taller"], "MAP_FUCHSIA_SOUTHWEST_HOUSE", 0),
                 (C["almacen"], "MAP_FUCHSIA_POKEMART", 0),
                 (C["comedor"], "MAP_FUCHSIA_GYM", 0),
                 (C["enfermeria"], "MAP_FUCHSIA_PAL_PARK_ENTRANCE", 0),
                 (C["barracones"], "MAP_SAFFRON_COPYCAT_HOUSE_1F", 0)],
    ),
    "mando": dict(                                     # el despacho del comandante
        eventos="436_T08R0601", guion="scr_seq_0814_T08R0601", textos="msg_0518_T08R0601",
        constantes="event_T08R0601",
        gente=[
            ("jonathan", 6, 5, ABAJO, QUIETO, ["Jonathan: Pasa, pasa. Un invitado", "no llama a la puerta todos los días."]),
        ],
        combates={"jonathan": ("LEDYBA", 76, "FLAG_OP_024",
                  ["Jonathan: Antes de charlar, veamos", "de qué madera está hecha tu banda."],
                  ["Jonathan: ¡Ja! Hacía años que no", "disfrutaba tanto."],
                  ["Jonathan: Come algo y vuelve", "a intentarlo."],
                  ["Jonathan: Mi puerto está abierto.", "Por hoy."])},
        carteles=[],
        puertas=[((9, 11), "MAP_FUCHSIA", 0)],
    ),
    "calabozo": dict(                                  # la prisión
        eventos="356_T11R0501", guion="scr_seq_0833_T11R0501", textos="msg_0534_T11R0501",
        constantes="event_T11R0501",
        gente=[
            ("centinela3", 13, 25, ABAJO, QUIETO, ["Centinela: En las celdas no se", "admiten visitas. Ni meriendas."]),
            ("oficial_nv2", 20, 24, IZQUIERDA, MIRA, ["Oficial: Las llaves las tengo yo.", "No preguntes dónde."]),
        ],
        combates={"centinela3": ("ARIADOS", 72, "FLAG_OP_028",
                  ["Centinela: ¿Qué haces aquí abajo?"],
                  ["Centinela: No diré nada si tú", "tampoco lo haces."],
                  ["Centinela: A la celda del fondo."],
                  ["Centinela: Circula."])},
        carteles=[],
        puertas=[((10, 29), "MAP_FUCHSIA", 1)],
    ),
    "carpinteria": dict(                               # el taller de carpintería naval
        eventos="434_T08R0401", guion="scr_seq_0813_T08R0401", textos="msg_0517_T08R0401",
        constantes="event_T08R0401",
        gente=[
            ("mekao", 7, 5, ABAJO, MIRA, ["Mekao: La madera buena se nota", "al golpearla. ¿Oyes? Esta canta."]),
            ("mecanico3", 3, 5, DERECHA, QUIETO, ["Mecánico: El jefe lleva aquí más", "años que las vigas."]),
        ],
        carteles=[],
        puertas=[((4, 9), "MAP_FUCHSIA", 2)],
    ),
    "oro": dict(                                       # el almacén
        eventos="431_T08FS0101", guion="scr_seq_0808_T08FS0101", textos="msg_0513_T08FS0101",
        constantes="event_T08FS0101",
        gente=[
            ("marino_nv3", 25, 6, ABAJO, QUIETO, ["Marinero: Todo lo que hay aquí", "está contado. Dos veces."]),
        ],
        carteles=[],
        puertas=[((28, 4), "MAP_FUCHSIA", 3)],
    ),
    "rancho": dict(                                    # el comedor
        eventos="433_T08GYM0101", guion="scr_seq_0809_T08GYM0101", textos="msg_0514_T08GYM0101",
        constantes="event_T08GYM0101",
        gente=[
            ("jessica", 8, 4, IZQUIERDA, QUIETO, ["Jessica: En mi cocina se come", "a la hora. Siéntate."]),
            ("shinpachi", 2, 6, DERECHA, MIRA, ["Shinpachi: Estoy probando una", "salsa. No me distraigas."]),
            ("billy", 7, 7, IZQUIERDA, MIRA, ["Billy: ¿Picante? Yo a todo", "le pongo picante."]),
            ("cocina_nv", 9, 8, ARRIBA, QUIETO, ["Cocinero: Las patatas no se", "pelan solas, por desgracia."]),
        ],
        carteles=[],
        puertas=[((5, 10), "MAP_FUCHSIA", 4)],
    ),
    "botiquin": dict(                                  # la enfermería
        eventos="432_T08R0201", guion="scr_seq_0812_T08R0201", textos="msg_0516_T08R0201",
        constantes="event_T08R0201",
        gente=[
            ("kobato", 4, 5, DERECHA, MIRA, ["Kobato: A ver esa garganta.", "Di “aaa”. Estás como un roble."]),
            ("enfermera_nv2", 10, 5, ABAJO, QUIETO, ["Enfermera: Túmbate un momento.", "Saldréis como nuevos."]),
        ],
        cura=("enfermera_nv2",),
        carteles=[],
        puertas=[((9, 11), "MAP_FUCHSIA", 5)],
    ),
    "literas": dict(                                   # los barracones
        eventos="361_T11R0801", guion="scr_seq_0840_T11R0801", textos="msg_0540_T11R0801",
        constantes="event_T11R0801",
        gente=[
            ("marino_nv4", 6, 4, ABAJO, QUIETO, ["Recluta: ¡Firmes! ... Ah, no eres", "el oficial. ¡Pues a pelear!"]),
            ("marino_nv5", 3, 7, DERECHA, MIRA, ["Recluta: Ronco. Me lo dicen", "todas las noches."]),
            ("oficial_nv3", 11, 7, IZQUIERDA, QUIETO, ["Oficial: La diana es antes", "del amanecer. Sin excusas."]),
        ],
        combates={"marino_nv4": ("CROBAT", 71, "FLAG_OP_029",
                  ["Recluta: ¡Pues a pelear!"],
                  ["Recluta: Me vuelvo a la litera."],
                  ["Recluta: ¡He ganado a alguien!"],
                  ["Recluta: No me despiertes."]),
                  "oficial_nv3": ("CHINCHOU", 74, "FLAG_OP_030",
                  ["Oficial: ¿Visitas en los barracones?", "Explícamelo luchando."],
                  ["Oficial: Explicación aceptada."],
                  ["Oficial: Arresto preventivo."],
                  ["Oficial: Descansa."])},
        carteles=[],
        puertas=[((9, 11), "MAP_FUCHSIA", 6)],
    ),
    "anillo": dict(                                    # las Praderas del Anillo
        eventos="052_T07", guion="scr_seq_0785_T07", textos="msg_0491_T07", constantes="event_T07",
        gente=[
            # la banda, junto al muelle
            ("zoro_an", 17, 56, DERECHA, MIRA, ["Zoro: Hierba, arena y vacas largas.", "Aquí se duerme de maravilla."]),
            ("nami_an", 22, 46, DERECHA, MIRA, ["Nami: La marea baja deja pasos de", "arena. Que no se os olvide."]),
            ("usopp_an", 15, 46, DERECHA, QUIETO, ["Usopp: Yo gané un torneo de sacos.", "En mi pueblo. Con un saco solo."]),
            ("sanji_an", 24, 53, ARRIBA, MIRA, ["Sanji: Con esta leche haría un", "postre que os haría llorar."]),
            ("chopper_an", 18, 53, ARRIBA, MIRA, ["Chopper: Si te haces daño en los", "juegos, ven corriendo."]),
            ("robin_an", 28, 44, ABAJO, MIRA, ["Robin: Los pastores de aquí mueven", "el campamento con las mareas."]),
            # el prado del pastor
            ("tonjit", 56, 19, ABAJO, MIRA, ["Tonjit: Desde los zancos se ve", "todo el anillo de islas."]),
            ("shelly", 54, 19, DERECHA, QUIETO, ["(La yegua de patas largas te", "olisquea la gorra.)"]),
            ("perrolargo", 70, 12, ABAJO, MIRA, ["(Un perro larguísimo menea la cola", "allá arriba.)"]),
            ("gatolargo", 74, 11, IZQUIERDA, QUIETO, ["(El gato largo se estira. Y sigue", "estirándose.)"]),
            ("ciervolargo", 76, 15, IZQUIERDA, MIRA, ["(El ciervo mastica sin prisa, a", "tres metros del suelo.)"]),
            ("presentador", 94, 45, IZQUIERDA, QUIETO, ["Presentador: ¡Pasen y vean! La", "cancha está abierta a retadores."]),
            # la cancha de los juegos
            ("hamburg", 108, 39, IZQUIERDA, QUIETO, ["Hamburg: En el aro no se empuja.", "Bueno... solo un poco."]),
            ("pickles", 108, 43, IZQUIERDA, QUIETO, ["Pickles: Yo no corro. Los demás", "rebotan en mí."]),
            ("bigpan", 108, 47, IZQUIERDA, QUIETO, ["Big Pan: Desde aquí arriba la", "canasta queda facilísima."]),
            ("capote", 103, 43, IZQUIERDA, QUIETO, ["Capote: Balón prisionero. El balón", "lo pongo yo."]),
            # la pista
            ("porche", 60, 70, ABAJO, QUIETO, ["Porche: ¿Una carrera? Primero", "tendrás que seguirme el ritmo."]),
            ("chiqi", 78, 70, ABAJO, QUIETO, ["Chiqi: Con patines o a cuatro", "patas, a mí no me alcanzas."]),
            ("banda_an", 68, 63, ABAJO, MIRA, ["Árbitro: El jefe recibe en el", "barco. Sube por la pasarela."]),
        ],
        cura=("chopper_an",),
        combates={"porche": ("SMOOCHUM", 76, "FLAG_OP_031",
                  ["Porche: ¡A ver ese ritmo!"],
                  ["Porche: Vaya, me has sacado una", "vuelta entera."],
                  ["Porche: Sin fondo no hay carrera."],
                  ["Porche: Entrena las piernas."]),
                  "hamburg": ("CLEFFA", 76, "FLAG_OP_032",
                  ["Hamburg: ¡Al aro!"],
                  ["Hamburg: Me has sacado del aro..."],
                  ["Hamburg: Punto para la casa."],
                  ["Hamburg: Otra ronda cuando quieras."]),
                  "pickles": ("IGGLYBUFF", 76, "FLAG_OP_033",
                  ["Pickles: Empuja si puedes."],
                  ["Pickles: Pues sí que puedes."],
                  ["Pickles: Como contra un muro, ¿eh?"],
                  ["Pickles: Descansaré un rato."]),
                  "bigpan": ("TOGEPI", 77, "FLAG_OP_034",
                  ["Big Pan: ¡Te veo muy pequeño!"],
                  ["Big Pan: Pequeño, pero escurridizo."],
                  ["Big Pan: Mira por dónde pisas."],
                  ["Big Pan: Qué buen partido."]),
                  "capote": ("NATU", 76, "FLAG_OP_035",
                  ["Capote: ¡Balón va!"],
                  ["Capote: Eliminado yo... qué cosas."],
                  ["Capote: ¡Eliminado!"],
                  ["Capote: Recojo los balones."]),
                  "chiqi": ("MAREEP", 77, "FLAG_OP_036",
                  ["Chiqi: ¡Preparados... ya!"],
                  ["Chiqi: Nadie me había adelantado", "en mi propia pista."],
                  ["Chiqi: Ni me has visto pasar."],
                  ["Chiqi: Vuelvo a calentar."])},
        fases={"chiqi": [("FLAAFFY", ["Chiqi: ¡Ahora a cuatro patas!"])]},
        carteles=[
            (62, 23, ["PRADO DEL PASTOR", "No asustar a los animales."]),
            (95, 39, ["CANCHA DE LOS JUEGOS", "Reglas: las pone la casa."]),
            (66, 64, ["LA PISTA", "Al norte, la pasarela del barco."]),
        ],
        puertas=[(AN["choza"], "MAP_CELADON_CONDOMINIUMS_1F", 0),
                 (AN["caseta"], "MAP_CELADON_CONDOMINIUMS_2F", 0),
                 (AN["sexyfoxy"], "MAP_CELADON_CONDOMINIUMS_3F", 0)],
    ),
    "majada": dict(                                    # la cabaña del pastor
        eventos="333_T07R0201", guion="scr_seq_0796_T07R0201", textos="msg_0501_T07R0201",
        constantes="event_T07R0201",
        gente=[
            ("vecina", 7, 5, ABAJO, MIRA, ["Pastora: Queso, leche y una silla.", "A un viajero no le falta nada."]),
        ],
        carteles=[],
        puertas=[((4, 9), "MAP_CELADON", 0)],
    ),
    "cantina": dict(                                   # la caseta de la banda
        eventos="334_T07R0202", guion="scr_seq_0797_T07R0202", textos="msg_0502_T07R0202",
        constantes="event_T07R0202",
        gente=[
            ("banda_an2", 5, 7, ABAJO, MIRA, ["Gina: Soy carpintera, pero hoy hay", "caldo. Siéntate y descansa."]),
        ],
        cura=("banda_an2",),
        carteles=[],
        puertas=[((5, 11), "MAP_CELADON", 1)],
    ),
    "camarote": dict(                                  # el camarote del capitán, a bordo
        eventos="335_T07R0203", guion="scr_seq_0798_T07R0203", textos="msg_0503_T07R0203",
        constantes="event_T07R0203",
        gente=[
            ("foxy", 6, 5, ABAJO, QUIETO, ["Foxy: ¡Fuahaha! ¿Vienes a por la", "bandera? Antes, el duelo final."]),
        ],
        combates={"foxy": ("XATU", 78, "FLAG_OP_037",
                  ["Foxy: ¡Fuahaha! Aquí mando yo,", "y las reglas también."],
                  ["Foxy: Perder... ¿yo? Llévate la", "bandera antes de que llore."],
                  ["Foxy: ¡Demasiado lento!"],
                  ["Foxy: Vuelve cuando quieras."])},
        carteles=[],
        puertas=[((9, 11), "MAP_CELADON", 2)],
    ),
    "duermevela": dict(                                # la Isla Duermevela
        eventos="056_T11", guion="scr_seq_0827_T11", textos="msg_0529_T11", constantes="event_T11",
        gente=[
            # la banda, entre el muelle y la plaza
            ("zoro_du", 60, 72, DERECHA, QUIETO, ["Zoro: No me acuerdo de haber", "bajado del barco. Raro."]),
            ("nami_du", 67, 70, IZQUIERDA, MIRA, ["Nami: La niebla borra las rutas.", "Dibujo el mapa dos veces."]),
            ("usopp_du", 57, 66, DERECHA, MIRA, ["Usopp: He soñado que era valiente.", "O sea: lo de siempre."]),
            ("sanji_du", 55, 56, ABAJO, MIRA, ["Sanji: Soñé un plato perfecto y", "no recuerdo ni un ingrediente."]),
            ("chopper_du", 69, 66, IZQUIERDA, MIRA, ["Chopper: Si te mareas, siéntate.", "Yo te miro el pulso."]),
            ("robin_du", 72, 57, ABAJO, MIRA, ["Robin: Aquí apuntan los sueños", "al despertar para no perderlos."]),
            # los soñadores
            ("maro", 48, 61, ABAJO, MIRA, ["Maro: Anoche soñé que pescaba.", "Amanecí con la caña en la cama."]),
            ("selo", 72, 63, IZQUIERDA, MIRA, ["Selo: El caballito guarda lo que", "se te olvida. ¿No lo sabías?"]),
            ("drim", 58, 44, ABAJO, MIRA, ["Drim: Llevo tres días buscando", "la salida del bosque. Creo."]),
        ],
        cura=("chopper_du",),
        carteles=[
            (60, 76, ["ISLA DUERMEVELA", "Apunta tus sueños al despertar."]),
        ],
        puertas=[(DU["posada"], "MAP_SAFFRON_POKEMART", 0),
                 (DU["tejedora"], "MAP_SAFFRON_COPYCAT_HOUSE_2F", 0),
                 (DU["palacio"], "MAP_SAFFRON_SILPH_CO_HQ", 0)],
    ),
    "posada": dict(                                    # la posada de la plaza
        eventos="365_T11FS0101", guion="scr_seq_0828_T11FS0101", textos="msg_0530_T11FS0101",
        constantes="event_T11FS0101",
        gente=[
            ("lira", 5, 7, ABAJO, QUIETO, ["Lira: Sopa caliente y cama sin", "pesadillas. Descansad."]),
        ],
        cura=("lira",),
        carteles=[],
        puertas=[((5, 11), "MAP_SAFFRON", 0)],
    ),
    "telar": dict(                                     # la casa de la tejedora
        eventos="362_T11R0802", guion="scr_seq_0841_T11R0802", textos="msg_0541_T11R0802",
        constantes="event_T11R0802",
        gente=[
            ("tejedora", 7, 5, ABAJO, MIRA, ["Tejedora: Tejo lo que me cuentan", "para que no se vaya volando."]),
        ],
        carteles=[],
        puertas=[((4, 9), "MAP_SAFFRON", 1)],
    ),
    "santuario": dict(                                 # el santuario de los recuerdos
        eventos="359_T11R0701", guion="scr_seq_0837_T11R0701", textos="msg_0537_T11R0701",
        constantes="event_T11R0701",
        gente=[
            ("tatsu", 6, 9, ABAJO, QUIETO, ["(El caballito flota entre la", "niebla, medio dormido.)"]),
        ],
        combates={"tatsu": ("AZURILL", 80, "FLAG_OP_038",
                  ["(El caballito abre los ojos y la", "sala se llena de recuerdos.)"],
                  ["(El caballito suelta lo que", "guardaba y sonríe despacio.)"],
                  ["(Ya no sabes por qué habías", "subido hasta aquí...)"],
                  ["(El caballito duerme tranquilo.)"])},
        fases={"tatsu": [("BUDEW", ["(¡El caballito se hincha como un", "globo y se eleva!)"])]},
        carteles=[],
        puertas=[((6, 19), "MAP_SAFFRON", 2)],
    ),
    "temporal": dict(                                  # la Cala del Temporal
        eventos="055_T10", guion="scr_seq_0818_T10", textos="msg_0521_T10", constantes="event_T10",
        gente=[
            # la banda, junto al muelle
            ("zoro_te", 24, 56, DERECHA, QUIETO, ["Zoro: Una tormenta y el barco de", "Foxy acaba aquí. Qué puntería."]),
            ("nami_te", 26, 50, ABAJO, MIRA, ["Nami: El barómetro se desploma.", "No os alejéis mucho."]),
            ("usopp_te", 30, 57, ARRIBA, MIRA, ["Usopp: Desde aquí veo el barco.", "Os cubro... desde aquí."]),
            ("sanji_te", 32, 44, ABAJO, MIRA, ["Sanji: Porche necesita ayuda.", "¡Allá voy sin preguntar!"]),
            ("chopper_te", 30, 50, ABAJO, MIRA, ["Chopper: Estáis empapados.", "Secaos, que os curo."]),
            ("robin_te", 45, 38, ABAJO, MIRA, ["Robin: Esa bandera era de Foxy.", "Ahora la usa otro capitán."]),
            # los náufragos
            ("porche_te", 39, 53, IZQUIERDA, MIRA, ["Porche: ¡Nos han quitado el barco!", "Los nuestros se hartaron.",
                                                    "El jefe está en la gruta del", "oeste. ¡Ayudadnos!"]),
            ("hamburg_te", 52, 84, DERECHA, QUIETO, ["Hamburg: Ahora manda Kibagaeru.", "Está en la cabina del barco."]),
            ("pescadora_te", 31, 74, ABAJO, MIRA, ["Pescadora: Al cabo del noreste", "hoy no suben ni las gaviotas."]),
            # los amotinados
            ("pira", 57, 81, IZQUIERDA, QUIETO, ["Amotinado: Por aquí no se sube."]),
            ("pirb", 49, 38, ABAJO, MIRA, ["Amotinada: Este campamento es", "nuestro."]),
            # el final de la travesía
            ("kuzan", 105, 13, ABAJO, QUIETO, ["(Alguien duerme de pie en", "medio de la escarcha.)"]),
        ],
        cura=("chopper_te",),
        combates={"pira": ("MAGBY", 79, "FLAG_OP_039",
                  ["Amotinado: ¡Este barco ya no es", "de Foxy! ¡Fuera!"],
                  ["Amotinado: Vale, vale... sube."],
                  ["Amotinado: ¡Al agua contigo!"],
                  ["Amotinado: Kibagaeru paga poco,", "pero paga."]),
                  "pirb": ("WYNAUT", 80, "FLAG_OP_040",
                  ["Amotinada: ¡Nadie toca el botín!"],
                  ["Amotinada: Para lo que había..."],
                  ["Amotinada: ¡Te lo advertí!"],
                  ["Amotinada: Foxy nos debe tres", "pagas. Díselo."]),
                  "kuzan": ("HAPPINY", 84, "FLAG_OP_045",
                  ["Kuzan: Vaya... buscaba una siesta", "y encuentro una banda entera.",
                   "Si vais a seguir por este mar,", "a ver si aguantáis el frío."],
                  ["Kuzan: Bueno. No está mal.", "Marchaos antes de que me lo piense."],
                  ["Kuzan: Tranquilos. Solo estáis", "un poco congelados."],
                  ["Kuzan: ¿Todavía aquí?", "Qué pereza."])},
        carteles=[
            (24, 50, ["CALA DEL TEMPORAL", "Amarrad doble si sopla el oeste."]),
            (96, 30, ["CABO DE LA ESCARCHA", "Helado incluso en verano."]),
        ],
        puertas=[(TE["cabina"], "MAP_CERULEAN_NORTH_HOUSE", 0),
                 (TE["gruta"], "MAP_CERULEAN_WEST_HOUSE", 0)],
    ),
    "cabina": dict(                                    # la cabina del barco de Foxy, tomada
        eventos="384_T04R0101", guion="scr_seq_0763_T04R0101", textos="msg_0471_T04R0101",
        constantes="event_T04R0101",
        gente=[
            ("kiba", 6, 5, ABAJO, QUIETO, ["Kibagaeru: Este barco es mío."]),
            ("muja", 4, 7, DERECHA, QUIETO, ["Amotinada: El capitán manda."]),
            ("mujb", 11, 8, IZQUIERDA, QUIETO, ["Amotinada: No te acerques."]),
        ],
        huyen=("kiba",),
        combates={"muja": ("CHINGLING", 80, "FLAG_OP_041",
                  ["Amotinada: ¡Intrusos en cabina!"],
                  ["Amotinada: ¡Capitán, que pasan!"],
                  ["Amotinada: ¡Demasiado lentos!"],
                  ["Amotinada: Yo solo cumplo", "órdenes."]),
                  "mujb": ("BONSLY", 81, "FLAG_OP_042",
                  ["Amotinada: ¡Apunto y disparo!"],
                  ["Amotinada: Me he quedado sin", "pólvora..."],
                  ["Amotinada: En el blanco."],
                  ["Amotinada: Ya no disparo más."]),
                  "kiba": ("ELEKID", 82, "FLAG_OP_043",
                  ["Kibagaeru: ¿Un duelo? Yo no he", "aceptado ninguna regla.",
                   "En mi barco se pelea y ya está."],
                  ["Kibagaeru: ¡Maldita sea!", "Quedaos con este cascarón."],
                  ["Kibagaeru: Así se gana: sin", "árbitros."],
                  ["Kibagaeru: ..."])},
        carteles=[],
        puertas=[((9, 11), "MAP_INDIGO_PLATEAU", 0)],
    ),
    "gruta": dict(                                     # la gruta del farallón
        eventos="386_T04R0301", guion="scr_seq_0765_T04R0301", textos="msg_0473_T04R0301",
        constantes="event_T04R0301",
        gente=[
            ("foxy_te", 24, 85, ABAJO, MIRA, ["Foxy: ¡Fuahaha! ¿Rescatarme?", "Estaba descansando.",
                                              "Mi cangrejo te dará las gracias", "a mi manera."]),
            ("cangrejo", 26, 86, ABAJO, QUIETO, ["(El cangrejo de hierro echa", "vapor.)"]),
        ],
        combates={"cangrejo": ("MIME_JR", 82, "FLAG_OP_044",
                  ["Foxy: ¡Traición! ¡Mi especialidad!", "¡A por ellos, cangrejo!"],
                  ["Foxy: ¡Mi cangrejo! Me rindo,", "me rindo... por hoy."],
                  ["Foxy: ¡Fuahaha! ¡Pinzado!"],
                  ["(El cangrejo ya no echa vapor.)"])},
        carteles=[],
        puertas=[((27, 93), "MAP_INDIGO_PLATEAU", 1)],
    ),
    "azud": dict(                                      # Puerto Azud, la ciudad de los canales
        eventos="054_T09", guion="scr_seq_0815_T09", textos="msg_0519_T09", constantes="event_T09",
        gente=[
            # la banda, junto al muelle
            ("zoro_w7", 26, 50, DERECHA, QUIETO, ["Zoro: Tantos puentes iguales...", "¿El muelle no estaba ahí?"]),
            ("nami_w7", 27, 54, ARRIBA, MIRA, ["Nami: Los canales suben y bajan", "con la marea. Precioso."]),
            ("usopp_w7", 22, 50, ABAJO, MIRA, ["Usopp: El barco necesita arreglo.", "Aquí están los que saben."]),
            ("sanji_w7", 30, 50, ABAJO, MIRA, ["Sanji: Una ciudad con mercado", "flotante. Vuelvo en una hora."]),
            ("chopper_w7", 24, 54, ARRIBA, MIRA, ["Chopper: ¡Mira qué fuente! Se ve", "desde todas partes."]),
            ("robin_w7", 36, 50, IZQUIERDA, MIRA, ["Robin: Esos de traje negro no", "quitan ojo al astillero."]),
            # los vecinos
            ("vecina_w7", 51, 50, ABAJO, MIRA, ["Vecina: La marea alta llega una", "vez al año. Sube hasta las casas."]),
            ("nino_w7", 63, 57, IZQUIERDA, MIRA, ["Niño: El tren marino sale desde", "el andén de levante."]),
            ("nina_w7", 58, 46, ABAJO, MIRA, ["Niña: De mayor quiero ser", "carpintera de barcos."]),
            ("comerciante_w7", 35, 54, ARRIBA, MIRA, ["Frutero: ¡Naranjas recién bajadas", "del barco!"]),
            ("marinero_w7", 95, 50, DERECHA, MIRA, ["Marinero: Por la vía del mar", "andan cuatro de mal humor."]),
            # la familia del taller
            ("zambai", 36, 74, ABAJO, QUIETO, ["Zambai: El jefe está dentro.", "Trae ganas de pelea, avisado."]),
            ("kiwi", 29, 74, ABAJO, QUIETO, ["Kiwi: Aquí desguazamos barcos.", "Del tuyo ni hablar."]),
            ("mozu", 27, 76, ABAJO, QUIETO, ["Mozu: ¡Un refresco para el jefe!", "Sin él no rinde."]),
            # el astillero
            ("paulie", 84, 74, ABAJO, QUIETO, ["Paulie: Nadie toca un tablón de", "este astillero sin permiso."]),
            ("kaku", 92, 74, ABAJO, QUIETO, ["Kaku: Reviso cascos desde los", "tejados. Se ve todo."]),
            ("carpintero_w7", 80, 74, ABAJO, MIRA, ["Carpintero: Este casco sale al", "agua el mes que viene."]),
            # la casa del astillero
            ("kalifa", 62, 35, ABAJO, QUIETO, ["Kalifa: Sin cita no se puede ver", "al alcalde."]),
            # el andén del tren, sobre el mar
            ("wanze", 103, 52, IZQUIERDA, QUIETO, ["Wanze: Aquí se come de pie."]),
            ("nero", 110, 54, IZQUIERDA, QUIETO, ["Nero: El andén lo vigilo yo."]),
            ("tbone", 117, 52, IZQUIERDA, QUIETO, ["T Bone: Último control."]),
            ("jerry", 123, 54, IZQUIERDA, QUIETO, ["Jerry: Fin de trayecto."]),
            # la Marina de visita, después de Cabo Sentencia
            ("garp_v", 33, 47, ABAJO, QUIETO, ["Garp: Zzz..."]),
            ("koby_v", 35, 47, ABAJO, QUIETO, ["Koby: ¡Hola!"]),
            ("helmeppo_v", 39, 47, ABAJO, QUIETO, ["Helmeppo: ¡Eh!"]),
            ("bogard", 37, 48, ABAJO, QUIETO, ["Bogard: ..."]),
        ],
        cura=("chopper_w7",),
        requiere={q: (NUMERO_DE_JEFE["lucci_el"], lineas) for q, lineas in (
            ("garp_v", ["Garp: Zzz... ¿eh? Estoy de", "permiso. Resuelve lo tuyo antes."]),
            ("koby_v", ["Koby: Ahora no es buen momento.", "Vuelve cuando acabéis."]),
            ("helmeppo_v", ["Helmeppo: ¡Yo aquí no he visto", "a ningún pirata!"]),
            ("bogard", ["Bogard: El vicealmirante duerme."]))},
        combates={"paulie": ("RIOLU", 83, "FLAG_OP_046",
                  ["Paulie: ¿Piratas en el astillero?", "¡Primero pagáis peaje!"],
                  ["Paulie: Vale, sabéis pelear.", "Ojo con los de traje."],
                  ["Paulie: Bien amarrado."],
                  ["Paulie: No me debes nada... aún."]),
                  "kaku": ("SKIPLOOM", 84, "FLAG_OP_049",
                  ["Kaku: ¿Curioseando? Bajo en un", "salto."],
                  ["Kaku: Caramba. Buen golpe."],
                  ["Kaku: Has mirado poco arriba."],
                  ["Kaku: Sigo con mi ronda."]),
                  "kalifa": ("JUMPLUFF", 83, "FLAG_OP_047",
                  ["Kalifa: Las visitas sin cita se", "despiden así."],
                  ["Kalifa: Pasa. No me hago", "responsable."],
                  ["Kalifa: Cita cancelada."],
                  ["Kalifa: La puerta está ahí."]),
                  "wanze": ("SUNKERN", 82, "FLAG_OP_050",
                  ["Wanze: ¡La cocina está cerrada!", "¡Toma fideos!"],
                  ["Wanze: Se me ha pasado el", "caldo..."],
                  ["Wanze: ¡Plato servido!"],
                  ["Wanze: Hoy no hay más ramen."]),
                  "nero": ("YANMA", 83, "FLAG_OP_051",
                  ["Nero: Los cuatro estilos me", "bastan y me sobran."],
                  ["Nero: Me faltan dos estilos..."],
                  ["Nero: Ni me has tocado."],
                  ["Nero: Déjame pensar."]),
                  "tbone": ("WOOPER", 85, "FLAG_OP_052",
                  ["T Bone: No puedo dejaros pasar.", "Es mi deber."],
                  ["T Bone: He cumplido hasta donde", "he podido. Pasad."],
                  ["T Bone: Volved a tierra."],
                  ["T Bone: Cuidaos en esa vía."]),
                  "jerry": ("MURKROW", 84, "FLAG_OP_053",
                  ["Jerry: ¡Arriba la guardia!"],
                  ["Jerry: Me has contado diez."],
                  ["Jerry: ¡Al suelo!"],
                  ["Jerry: Buen asalto."]),
                  "garp_v": ("SKARMORY", 90, "FLAG_OP_064",
                  ["Garp: ¡Así que sigues entero!", "Antes de que zarpes otra vez,",
                   "enséñame esos puños, chaval."],
                  ["Garp: ¡Bua, ja, ja! Has crecido.", "Hoy no he visto ningún pirata.",
                   "Franky: ¡El Sunny está listo!", "Sal al agua y lo verás."],
                  ["Garp: ¿Eso es todo? ¡A entrenar!"],
                  ["Garp: Anda, zarpa antes de que", "me acuerde de mi trabajo."]),
                  "koby_v": ("HOUNDOUR", 86, "FLAG_OP_065",
                  ["Koby: ¡Luffy! Me han entrenado", "muy duro. Quiero que lo veas."],
                  ["Koby: Aún me falta mucho...", "Pero llegaré."],
                  ["Koby: ¡Lo he conseguido!"],
                  ["Koby: La próxima vez, en el mar."]),
                  "helmeppo_v": ("PHANPY", 86, "FLAG_OP_066",
                  ["Helmeppo: Ya no soy el de antes.", "¡Mira mis kukris!"],
                  ["Helmeppo: ¡Ay, ay! Vale, vale."],
                  ["Helmeppo: ¿Has visto, Koby?"],
                  ["Helmeppo: Me duele hasta el pelo."]),
                  "bogard": ("STANTLER", 88, "FLAG_OP_067",
                  ["Bogard: El vicealmirante mira.", "Yo desenvaino."],
                  ["Bogard: Correcto."],
                  ["Bogard: Insuficiente."],
                  ["Bogard: (Asiente sin hablar.)"])},
        carteles=[
            (24, 50, ["PUERTO AZUD", "La ciudad de los canales."]),
            (60, 35, ["CASA DEL ASTILLERO", "Encargos, con cita previa."]),
        ],
        puertas=[(W7["oficina"], "MAP_VERMILION_POKEMART", 0),
                 (W7["taller"], "MAP_CERULEAN_POKEMART", 0),
                 (W7["taberna"], "MAP_LAVENDER_POKEMART", 0)],
    ),
    "despacho_w7": dict(                               # el despacho de la casa del astillero
        eventos="317_T06FS0101", guion="scr_seq_0777_T06FS0101", textos="msg_0484_T06FS0101",
        constantes="event_T06FS0101",
        gente=[
            ("lucci", 6, 5, ABAJO, QUIETO, ["Lucci: Esta reunión es privada."]),
            ("iceburg", 11, 8, IZQUIERDA, MIRA, ["Iceburg: Llevan días aquí y no", "me dejan trabajar. Échalos."]),
        ],
        combates={"lucci": ("MANTYKE", 87, "FLAG_OP_055",
                  ["Lucci: Habéis subido muy alto", "para ser unos don nadie.",
                   "Seré breve."],
                  ["Lucci: ... Informaré de que la", "misión se complica."],
                  ["Lucci: Como esperaba."],
                  ["Lucci: (Se ajusta el sombrero y", "mira por la ventana.)"])},
        fases={"lucci": [("HOPPIP", ["(¡Lucci deja caer la chaqueta", "y despierta al leopardo!)"])]},
        carteles=[],
        puertas=[((9, 11), "MAP_CINNABAR_ISLAND", 0)],
    ),
    "taller_w7": dict(                                 # el taller de la familia
        eventos="381_T04FS0101", guion="scr_seq_0759_T04FS0101", textos="msg_0468_T04FS0101",
        constantes="event_T04FS0101",
        gente=[
            ("franky", 7, 5, ABAJO, QUIETO, ["Franky: ¡Suuuper! Esta semana", "tengo el acero afinado."]),
            ("carpintero_w7", 3, 5, DERECHA, MIRA, ["Desguazador: Aquí no se tira", "ni un clavo."]),
        ],
        combates={"franky": ("MUNCHLAX", 86, "FLAG_OP_054",
                  ["Franky: ¿Buscáis pelea en mi", "casa? ¡Suuuper!"],
                  ["Franky: Me habéis dejado sin", "fondo en el depósito. Bien jugado."],
                  ["Franky: ¡Arreglaos y volved!"],
                  ["Franky: Si el barco se rompe,", "ya sabéis dónde estoy."])},
        carteles=[],
        puertas=[((4, 9), "MAP_CINNABAR_ISLAND", 1)],
    ),
    "taberna_w7": dict(                                # la taberna del puente
        eventos="388_T05FS0101", guion="scr_seq_0768_T05FS0101", textos="msg_0476_T05FS0101",
        constantes="event_T05FS0101",
        gente=[
            ("blueno", 8, 4, IZQUIERDA, QUIETO, ["Blueno: ¿Qué va a ser?"]),
            ("vendedora_w7", 2, 6, DERECHA, MIRA, ["El tabernero nunca oye nada.", "O eso dice."]),
            ("marinero_w7", 10, 9, ARRIBA, QUIETO, ["Desde que abrió este bar, por", "aquí pasa toda la ciudad."]),
        ],
        combates={"blueno": ("AIPOM", 84, "FLAG_OP_048",
                  ["Blueno: Preguntas demasiado.", "Te abro la puerta de salida."],
                  ["Blueno: Invita la casa."],
                  ["Blueno: Se cierra el local."],
                  ["Blueno: Solo soy un tabernero."])},
        carteles=[],
        puertas=[((5, 10), "MAP_CINNABAR_ISLAND", 2)],
    ),
    "sentencia": dict(                                 # Cabo Sentencia, el patio del tribunal
        eventos="010_R05", guion="scr_seq_0179_R05", textos="msg_0329_R05", constantes="event_R05",
        gente=[
            # la banda, en el embarcadero
            ("zoro_el", 24, 50, DERECHA, QUIETO, ["Zoro: El que lleve espada,", "que se ponga en mi camino."]),
            ("nami_el", 27, 54, DERECHA, MIRA, ["Nami: El foso y las pasarelas", "solo dejan un camino."]),
            ("usopp_el", 25, 48, ABAJO, MIRA, ["Usopp: ¡Yo cubro desde aquí!", "Desde muy, muy atrás."]),
            ("sanji_el", 30, 49, DERECHA, MIRA, ["Sanji: Nadie toca a los míos", "con un traje tan mal planchado."]),
            ("chopper_el", 24, 56, DERECHA, MIRA, ["Chopper: Traigo vendas de sobra.", "¡Que no hagan falta!"]),
            ("robin_el", 30, 57, ARRIBA, MIRA, ["Robin: Esta vez no voy a", "quedarme mirando."]),
            ("franky_el", 32, 55, DERECHA, MIRA, ["Franky: ¡Suuuper patio! Cabe", "un astillero entero."]),
            # los guardias
            ("guardia1_el", 45, 51, IZQUIERDA, MIRA, ["Guardia: Hoy no se juzga a nadie.", "... ¿Me estáis oyendo?"]),
            ("guardia2_el", 70, 70, ARRIBA, MIRA, ["Guardia: Llevo tres turnos aquí.", "Haced como si no me veis."]),
            ("guardia3_el", 80, 44, IZQUIERDA, MIRA, ["Guardia: El tribunal está al", "otro lado del foso."]),
            # los agentes del patio
            ("blueno_el", 57, 43, ABAJO, QUIETO, ["Blueno: Las puertas se abren", "cuando yo quiero."]),
            ("fukurou", 93, 43, ABAJO, QUIETO, ["Fukurou: ¡Chapapá! Lo que me", "cuentes lo sabrá todo el cabo."]),
            ("kaku_el", 83, 76, ABAJO, QUIETO, ["Kaku: La torre es mía. Desde", "arriba se ve todo el patio."]),
            ("jabra", 75, 34, ABAJO, QUIETO, ["Jabra: Ante el tribunal mando", "yo, novatos."]),
            # el faro del islote
            ("lucci_el", 118, 52, IZQUIERDA, QUIETO, ["Lucci: La pasarela termina aquí.", "Para vosotros también."]),
        ],
        cura=("chopper_el",),
        combates={"blueno_el": ("AIPOM", 86, "FLAG_OP_058",
                  ["Blueno: Otra vez vosotros.", "Esta puerta no tiene barra."],
                  ["Blueno: Pasad. No he visto nada."],
                  ["Blueno: Puerta cerrada."],
                  ["Blueno: Hoy no sirvo copas."]),
                  "fukurou": ("REMORAID", 86, "FLAG_OP_059",
                  ["Fukurou: ¡Chapapá! Vamos a", "medir cuánto aguantas."],
                  ["Fukurou: Ese número no me salía", "en las cuentas..."],
                  ["Fukurou: ¡Lo sabrá todo el mundo!"],
                  ["Fukurou: Me callo. Un ratito."]),
                  "kaku_el": ("SKIPLOOM", 87, "FLAG_OP_060",
                  ["Kaku: Estreno fruta. Aún no le", "cojo el tranquillo."],
                  ["Kaku: El cuello me pesa. Tú", "ganas este asalto."],
                  ["Kaku: Buen estreno."],
                  ["Kaku: Volveré a las alturas."]),
                  "jabra": ("MISDREAVUS", 88, "FLAG_OP_056",
                  ["Jabra: ¿Quién manda aquí?", "¡El lobo del cabo!"],
                  ["Jabra: Me has pillado con la", "guardia baja... solo eso."],
                  ["Jabra: Vuelve cuando muerdas."],
                  ["Jabra: No lo cuentes por ahí."]),
                  "lucci_el": ("SLUGMA", 89, "FLAG_OP_057",
                  ["Lucci: Otra vez tú. Esta vez no", "hay ventana por la que mirar."],
                  ["Lucci: ... La justicia tendrá que", "esperar."],
                  ["Lucci: Era lo esperado."],
                  ["Lucci: (Mira el mar en silencio.)"])},
        fases={"jabra": [("TEDDIURSA", ["(¡Jabra enseña los colmillos", "y se vuelve lobo!)"])],
               "kaku_el": [("HERACROSS", ["(¡A Kaku le crece el cuello", "de golpe!)"])],
               "lucci_el": [("SWINUB", ["(¡La camisa de Lucci revienta:", "el leopardo sale entero!)"])]},
        carteles=[
            (21, 50, ["CABO SENTENCIA", "Quien entra, espera su fallo."]),
            (71, 30, ["TRIBUNAL DEL CABO", "Silencio, por favor."]),
            (96, 53, ["PASARELA DEL FARO", "Sin salida."]),
        ],
        puertas=[(EL["tribunal"], "MAP_VIRIDIAN_POKEMART", 0),
                 (EL["cuartel"], "MAP_PEWTER_POKEMART", 0),
                 (EL["torre"], "MAP_CERULEAN_BIKE_MANIAC_HOUSE", 0)],
    ),
    "tribunal_el": dict(                               # la sala de juicios
        eventos="452_T02FS0101", guion="scr_seq_0742_T02FS0101", textos="msg_0453_T02FS0101",
        constantes="event_T02FS0101",
        gente=[
            ("spandam", 7, 12, ABAJO, QUIETO, ["Spandam: ¡Fuera de mi sala!"]),
            ("funkfreed_el", 11, 13, IZQUIERDA, QUIETO, ["(El elefante resopla, muy", "contento de no ser un sable.)"]),
        ],
        combates={"spandam": ("DELIBIRD", 85, "FLAG_OP_063",
                  ["Spandam: ¡Yo soy el director!", "¡Guardias! ... ¿Guardias?"],
                  ["Spandam: ¡Ay! ¡Esto va a", "constar en mi informe!"],
                  ["Spandam: ¡Lo sabía! ¡Soy genial!"],
                  ["Spandam: ¡No me toques!"])},
        fases={"spandam": [("SHUCKLE", ["Spandam: ¡Sable, haz algo!", "¡Conviértete ya!"])]},
        carteles=[],
        puertas=[((7, 17), "MAP_ROUTE_5", 0)],
    ),
    "cuartel_el": dict(                                # el pasillo del cuartel
        eventos="427_T03FS0101", guion="scr_seq_0751_T03FS0101", textos="msg_0461_T03FS0101",
        constantes="event_T03FS0101",
        gente=[
            ("kumadori", 25, 6, ABAJO, QUIETO, ["Kumadori: ¡Yoyoi! ¿Quién osa", "pisar mi escenario?"]),
        ],
        combates={"kumadori": ("CORSOLA", 87, "FLAG_OP_061",
                  ["Kumadori: ¡Yooo-yoi! ¡Que suba", "el telón y empiece el duelo!"],
                  ["Kumadori: ¡Qué deshonra, madre!", "Cae el telón..."],
                  ["Kumadori: ¡Aplausos!"],
                  ["Kumadori: Déjame ensayar."])},
        carteles=[],
        puertas=[((28, 4), "MAP_ROUTE_5", 1)],
    ),
    "torre_el": dict(                                  # el archivo de la torre
        eventos="387_T04R0401", guion="scr_seq_0766_T04R0401", textos="msg_0474_T04R0401",
        constantes="event_T04R0401",
        gente=[
            ("kalifa_el", 6, 5, ABAJO, QUIETO, ["Kalifa: El archivo no se toca."]),
            ("marinero_el", 11, 8, IZQUIERDA, MIRA, ["Archivero: Sellos, actas y polvo.", "Mucho polvo."]),
        ],
        combates={"kalifa_el": ("JUMPLUFF", 86, "FLAG_OP_062",
                  ["Kalifa: Sin permiso no se lee", "ni una línea. Fuera."],
                  ["Kalifa: Consulta lo que quieras.", "Yo no he estado aquí."],
                  ["Kalifa: Expediente cerrado."],
                  ["Kalifa: No desordenes nada."])},
        carteles=[],
        puertas=[((9, 11), "MAP_ROUTE_5", 2)],
    ),
    "carambano": dict(                                 # Isla Carámbano, los hielos de los cazadores
        eventos="006_R01", guion="scr_seq_0168_R01", textos="msg_0319_R01", constantes="event_R01",
        gente=[
            # la banda, en el embarcadero
            ("zoro_el", 24, 50, DERECHA, QUIETO, ["Zoro: Con este frío la espada", "se pega a la vaina."]),
            ("nami_el", 27, 56, DERECHA, MIRA, ["Nami: El barco no pasa entre", "estos hielos. ¡A pie!"]),
            ("usopp_el", 25, 46, ABAJO, MIRA, ["Usopp: T-tengo una enfermedad:", "no puedo pisar hielo."]),
            ("sanji_el", 30, 46, ABAJO, MIRA, ["Sanji: Sopa caliente para todos", "en cuanto volváis."]),
            ("chopper_el", 24, 58, DERECHA, MIRA, ["Chopper: Os curo aquí. ¡Y nada", "de chupar carámbanos!"]),
            ("robin_el", 32, 64, DERECHA, MIRA, ["Robin: Hay marcas de patines", "por todo el canal."]),
            ("franky_el", 34, 56, IZQUIERDA, MIRA, ["Franky: ¡Suuuper frío! Hasta", "la cola se me ha helado."]),
            # la gente del Fénix, junto a su barco
            ("puzzle", 33, 68, ARRIBA, QUIETO, ["Puzzle: Antes de medirte con", "los cazadores, mídete conmigo."]),
            ("jiro", 22, 68, DERECHA, MIRA, ["Jiro: Yo limpio la cubierta.", "Algún día seré el timonel."]),
            ("fenix_a", 18, 80, DERECHA, MIRA, ["Marinero: El capitán entrena", "hasta con este frío."]),
            ("fenix_b", 26, 90, ARRIBA, MIRA, ["Vigía: Desde el barco se ven", "las luces del palacio."]),
            # los cazadores y la fauna
            ("campacino", 50, 30, ABAJO, QUIETO, ["Campacino: ¡Alto! Este canal", "es de la familia."]),
            ("brindo", 71, 60, IZQUIERDA, QUIETO, ["Brindo: Mi hermano va de verde,", "yo de rosa. No te líes."]),
            ("domo", 58, 53, ABAJO, MIRA, ["(El pingüino levanta las aletas:", "quiere pelea.)"]),
            ("cazador_a", 66, 24, IZQUIERDA, MIRA, ["Cazador: Las banderas acaban", "todas en el palacio."]),
            ("cazador_c", 92, 36, DERECHA, MIRA, ["Cazador: Don Accino no se", "abriga. No le hace falta."]),
            ("lil", 110, 34, IZQUIERDA, MIRA, ["Lil: Mi padre y mis hermanos", "son muy brutos. Perdónalos."]),
        ],
        cura=("chopper_el",),
        combates={"puzzle": ("SMEARGLE", 91, "FLAG_OP_068",
                  ["Puzzle: Mi cadena y yo, contra", "tu banda. Sin trampas."],
                  ["Puzzle: Buena pelea. El palacio", "es tuyo, si te atreves."],
                  ["Puzzle: Vuelve cuando entres", "en calor."],
                  ["Puzzle: Suerte ahí dentro."]),
                  "campacino": ("LARVITAR", 88, "FLAG_OP_069",
                  ["Campacino: ¡Por aquí no pasa", "nadie sin pagar en golpes!"],
                  ["Campacino: ¡Ay, mi camisa", "buena!"],
                  ["Campacino: ¡A casa!"],
                  ["Campacino: Pasa, pasa."]),
                  "brindo": ("TREECKO", 88, "FLAG_OP_070",
                  ["Brindo: Ahora me toca a mí.", "¡Sin mi hermano también pego!"],
                  ["Brindo: Esto no se lo cuentes", "a mi hermano."],
                  ["Brindo: ¡Gané yo solo!"],
                  ["Brindo: Déjame descansar."]),
                  "domo": ("POOCHYENA", 87, "FLAG_OP_071",
                  ["¡El pingüino Domo se lanza", "de tripa por el hielo!"],
                  ["(El pingüino se sacude la nieve", "y te deja pasar.)"],
                  ["(El pingüino grazna contento.)"],
                  ["(El pingüino dormita.)"])},
        carteles=[
            (22, 50, ["ISLA CARÁMBANO", "Cuidado con el hielo fino."]),
            (96, 46, ["PALACIO DE ESCARCHA", "Cazadores de la casa Accino."]),
        ],
        puertas=[(IH["cabina"], "MAP_PALLET_TOWN_OAKS_LAB", 0),
                 (IH["mansion"], "MAP_PEWTER_GYM", 0)],
    ),
    "pista_el": dict(                                  # la pista de hielo del palacio
        eventos="426_T03GYM0101", guion="scr_seq_0752_T03GYM0101", textos="msg_0462_T03GYM0101",
        constantes="event_T03GYM0101",
        gente=[
            ("arbell", 7, 11, ABAJO, QUIETO, ["Arbell: En mi pista se patina", "o se cae. Tú eliges."]),
            ("salchow", 8, 7, IZQUIERDA, QUIETO, ["Salchow: Tres giros y un salto.", "Cuéntalos si puedes."]),
            ("hockera", 9, 10, IZQUIERDA, QUIETO, ["Hockera: El disco va donde yo", "quiero. Tú también."]),
            ("cazador_b", 10, 13, IZQUIERDA, MIRA, ["Cazador: El hielo no perdona.", "Choca con algo para frenar."]),
        ],
        combates={"arbell": ("GROVYLE", 89, "FLAG_OP_072",
                  ["Arbell: ¡Sígueme el ritmo si", "no quieres acabar en el suelo!"],
                  ["Arbell: Vaya... me has cortado", "la figura."],
                  ["Arbell: ¡Diez puntos para mí!"],
                  ["Arbell: Estoy calentando."]),
                  "salchow": ("SCEPTILE", 89, "FLAG_OP_073",
                  ["Salchow: Mi hermana marca el", "paso y yo lo remato."],
                  ["Salchow: Me has sacado de la", "pista..."],
                  ["Salchow: Vuelve con patines."],
                  ["Salchow: Necesito afilar."]),
                  "hockera": ("TORCHIC", 89, "FLAG_OP_074",
                  ["Hockera: ¡Saque de centro!", "¡Para esto si puedes!"],
                  ["Hockera: Falta mía. Pasa."],
                  ["Hockera: ¡Gol!"],
                  ["Hockera: Descanso."])},
        carteles=[],
        puertas=[((6, 15), "MAP_ROUTE_1", 1), ((6, 2), "MAP_CERULEAN_GYM", 0)],
    ),
    "salon_el": dict(                                  # el salón de las banderas
        eventos="382_T04GYM0101", guion="scr_seq_0760_T04GYM0101", textos="msg_0469_T04GYM0101",
        constantes="event_T04GYM0101",
        gente=[
            ("accino", 7, 5, ABAJO, QUIETO, ["Don Accino: Cada bandera de esta", "sala tenía un capitán."]),
        ],
        combates={"accino": ("TYROGUE", 92, "FLAG_OP_075",
                  ["Don Accino: ¿Vienes a por las", "banderas? ¡Qué caluroso!"],
                  ["Don Accino: Me has enfriado...", "Llévate lo que es tuyo."],
                  ["Don Accino: ¡Otra para mi", "colección!"],
                  ["Don Accino: Las banderas quedan", "en buenas manos."])},
        fases={"accino": [("MILTANK", ["(¡Don Accino se pone al rojo", "y el hielo echa vapor!)"])]},
        requiere={"accino": (NUMERO_DE_JEFE["puzzle"], ["Don Accino: ¿Quién eres? El del", "Fénix te espera fuera primero."])},
        carteles=[],
        puertas=[((7, 17), "MAP_PEWTER_GYM", 1)],
    ),
    "fenix_el": dict(                                  # el camarote del barco del Fénix
        eventos="457_T01R0301", guion="scr_seq_0740_T01R0301", textos="msg_0451_T01R0301",
        constantes="event_T01R0301",
        gente=[
            ("fenix_c", 6, 5, ABAJO, MIRA, ["Navegante: Este mapa de hielos", "cambia cada noche."]),
            ("fenix_d", 8, 8, IZQUIERDA, MIRA, ["Intendente: Aquí se duerme con", "tres mantas y el gorro."]),
        ],
        carteles=[],
        puertas=[((9, 11), "MAP_ROUTE_1", 0)],
    ),
    "penumbra": dict(                                  # Isla Penumbra, el barco que carga con su noche
        eventos="007_R02", guion="scr_seq_0169_R02", textos="msg_0320_R02", constantes="event_R02",
        gente=[
            # la banda, junto al muelle de popa
            ("zoro_pe", 22, 48, DERECHA, QUIETO, ["Zoro: Niebla, bosque y un olor a", "sal que no me gusta."]),
            ("nami_pe", 26, 57, ARRIBA, MIRA, ["Nami: Esto no es una isla. ¡Se", "mueve! Es un barco."]),
            ("usopp_pe", 24, 59, ARRIBA, MIRA, ["Usopp: Si ves un fantasma, yo", "estaba aquí cuidando el ancla."]),
            ("sanji_pe", 29, 48, IZQUIERDA, MIRA, ["Sanji: He preparado sal gorda.", "Por si acaso, cocinero avisado."]),
            ("chopper_pe", 22, 58, DERECHA, MIRA, ["Chopper: Os curo aquí. ¡No os", "quedéis solos en la niebla!"]),
            ("robin_pe", 30, 59, IZQUIERDA, MIRA, ["Robin: Las lápidas tienen fechas", "de barcos que desaparecieron."]),
            ("franky_pe", 28, 57, ARRIBA, MIRA, ["Franky: ¡Suuuper casco! Quien", "armó esto sabía carpintería."]),
            # los que también han acabado aquí
            ("risky_1", 20, 49, DERECHA, MIRA, ["Náufrago: De noche alguien nos", "quitó la sombra. ¡Mira el suelo!"]),
            ("risky_2", 20, 57, DERECHA, MIRA, ["Náufrago: Sin sombra no podemos", "ponernos al sol."]),
            ("lola", 36, 69, ABAJO, MIRA, ["Lola: ¿Buscas tu sombra? La mía", "ronda por el cementerio."]),
            ("brook", 36, 33, ABAJO, MIRA, ["Brook: ¡Yohohoho! Soy músico.", "Llevo años sin público.",
                                             "Si recupero mi sombra, me", "gustaría tocar para vosotros."]),
            # los muertos que andan
            ("jigoro", 50, 31, IZQUIERDA, QUIETO, ["Zombi: Aquí se entrena aunque", "uno ya no respire."]),
            ("john_z", 68, 31, IZQUIERDA, QUIETO, ["Capitán: Mi barco es esta tumba.", "¡Nadie pisa mi cubierta!"]),
            ("general_z", 60, 65, ARRIBA, QUIETO, ["General: ¡Alto! El jardín es de", "la señora."]),
            ("cerbero", 96, 57, ABAJO, QUIETO, ["(Un perro de tres cabezas gruñe", "ante la puerta.)"]),
            ("soldado_z", 72, 54, IZQUIERDA, QUIETO, ["Zombi: Alto... ¿quién... va?"]),
            ("kuma", 30, 53, DERECHA, QUIETO, ["(Un hombre enorme lee un libro.", "No parece verte.)"]),
        ],
        cura=("chopper_pe",),
        combates={
            "jigoro": ("SEEDOT", 91, "FLAG_OP_083",
                ["Zombi: ¡Guardia! Que se me cae", "un brazo, pero tengo otro."],
                ["Zombi: Bien cortado... y bien", "cosido quedaré."],
                ["Zombi: Vuelve cuando practiques."],
                ["Zombi: Déjame descansar en paz."]),
            "john_z": ("SHIFTRY", 92, "FLAG_OP_085",
                ["Capitán: ¡Al abordaje! ¡Aunque", "sea desde mi propia fosa!"],
                ["Capitán: Me rindo. Toma nota:", "la sal nos devuelve al sueño."],
                ["Capitán: ¡Otro grumete para mí!"],
                ["Capitán: Que no te cuente nada", "la señora."]),
            "general_z": ("NUZLEAF", 92, "FLAG_OP_086",
                ["General: ¡Firmes! ¡Formación de", "un solo hombre!"],
                ["General: La tropa... se retira."],
                ["General: ¡Disciplina!"],
                ["General: Pasa, soy sordo."]),
            "cerbero": ("MIGHTYENA", 92, "FLAG_OP_084",
                ["¡Las tres cabezas ladran a la", "vez!"],
                ["(Cada cabeza busca un sitio", "distinto donde echarse.)"],
                ["(El perro mueve las tres colas.", "Tiene una sola.)"],
                ["(El perro duerme por turnos.)"]),
            "soldado_z": ("TAILLOW", 90, "FLAG_OP_087",
                ["Zombi: ¡Ronda... nocturna!"],
                ["Zombi: Fin... de turno."],
                ["Zombi: ...Arrestado."],
                ["Zombi: Zzz..."]),
            "kuma": ("LOMBRE", 94, "FLAG_OP_081",
                ["Kuma: Una pregunta. Si pudieras", "ir a cualquier parte, ¿dónde?",
                 "Antes, demuéstrame que llegarás."],
                ["Kuma: Llegarás. No hace falta", "que yo te envíe."],
                ["Kuma: Todavía no."],
                ["Kuma: Buen viaje."]),
        },
        requiere={"kuma": (NUMERO_DE_JEFE["moria"], ["(Un hombre enorme lee un libro.", "Aún no es el momento.)"])},
        carteles=[
            (27, 50, ["ISLA PENUMBRA", "Cuida tu sombra."]),
            (63, 33, ["CEMENTERIO", "Se ruega no despertar a nadie."]),
            (92, 56, ["LA MANSIÓN", "Las visitas entran. No salen."]),
        ],
        puertas=[(PE["clinica"], "MAP_SAFFRON_GYM", 0), (PE["mansion"], "MAP_VIRIDIAN_ROUTE_1_GATEHOUSE", 0),
                 (PE["dama"], "MAP_PEWTER_MUSEUM_OF_SCIENCE", 0), (PE["torre"], "MAP_CELADON_GYM", 0)],
    ),
    "clinica_pe": dict(                                # la enfermería del doctor
        eventos="366_T11GYM0101", guion="scr_seq_0829_T11GYM0101", textos="msg_0531_T11GYM0101",
        constantes="event_T11GYM0101",
        gente=[
            ("hogback", 5, 6, ABAJO, MIRA, ["Hogback: ¡Fos fos fos! Solo soy", "un médico con pacientes muy",
                                            "tranquilos. No toques la mesa."]),
            ("cindry", 9, 6, IZQUIERDA, QUIETO, ["Cindry: No se admiten platos en", "esta casa. Los rompo."]),
        ],
        combates={"cindry": ("LUDICOLO", 92, "FLAG_OP_082",
                  ["Cindry: ¿Traéis vajilla? ¡Pues", "va volando!"],
                  ["Cindry: Se me acabaron los", "platos..."],
                  ["Cindry: Recoged los trozos."],
                  ["Cindry: Voy a por más platos."])},
        carteles=[],
        puertas=[((4, 14), "MAP_ROUTE_2", 0)],
    ),
    "vestibulo_pe": dict(                              # el gran vestíbulo de la mansión
        eventos="479_T02R0401", guion="scr_seq_0749_T02R0401", textos="msg_0459_T02R0401",
        constantes="event_T02R0401",
        gente=[
            ("absalom", 9, 11, IZQUIERDA, QUIETO, ["Absalom: Nadie me ha visto aquí.", "Y así debe seguir."]),
            ("ryuma", 6, 6, ABAJO, QUIETO, ["Samurái: Esta hoja ya no tiene", "dueño. Ven a por ella."]),
        ],
        combates={"absalom": ("CASCOON", 92, "FLAG_OP_078",
                  ["Absalom: ¡Grrr! Ahora me ves...", "¡y ahora no me ves!"],
                  ["Absalom: Me habéis encontrado", "a golpes. Qué groseros."],
                  ["Absalom: Ni me has visto venir."],
                  ["Absalom: Voy a peinarme."]),
                  "ryuma": ("DUSTOX", 93, "FLAG_OP_079",
                  ["Samurái: (Silba una melodía.)", "Un duelo, hasta la última nota."],
                  ["Samurái: Hermoso... La sombra", "vuelve con su dueño."],
                  ["Samurái: Te faltó compás."],
                  ["(La armadura vacía descansa.)"])},
        carteles=[],
        puertas=[((7, 17), "MAP_ROUTE_2", 1)],
    ),
    "sala_pe": dict(                                   # el cuarto de la dama de los fantasmas
        eventos="424_T03R0101", guion="scr_seq_0755_T03R0101", textos="msg_0464_T03R0101", constantes="event_T03R0101",
        gente=[
            ("perona", 6, 11, ABAJO, QUIETO, ["Perona: ¡Qué poco monos sois!", "No pienso repetirlo."]),
        ],
        combates={"perona": ("SILCOON", 93, "FLAG_OP_076",
                  ["Perona: ¡Jorororo! Mis fantasmas", "os quitarán las ganas de todo."],
                  ["Perona: ¡Mis pobres fantasmas!", "Qué gente tan horrible."],
                  ["Perona: ¿Ves? Ya no tienes ganas", "ni de levantarte."],
                  ["Perona: Déjame elegir vestido."])},
        carteles=[],
        puertas=[((6, 19), "MAP_ROUTE_2", 2)],
    ),
    "azotea_pe": dict(                                 # lo alto de la torre, bajo la niebla
        eventos="352_T07GYM0101", guion="scr_seq_0786_T07GYM0101", textos="msg_0492_T07GYM0101",
        constantes="event_T07GYM0101",
        gente=[
            ("oars", 13, 16, DERECHA, QUIETO, ["(El gigante respira muy despacio.", "Toda la torre tiembla.)"]),
            ("moria", 15, 17, ABAJO, QUIETO, ["Moria: Kishishishi... ¿Trabajar?", "Que trabajen mis sombras."]),
        ],
        combates={"oars": ("LOTAD", 93, "FLAG_OP_080",
                  ["(El gigante se levanta y tapa", "la luna.)"],
                  ["(El gigante cae sentado. La", "sombra se le escapa.)"],
                  ["(El gigante ni se ha enterado.)"],
                  ["(El gigante ronca.)"]),
                  "moria": ("BEAUTIFLY", 94, "FLAG_OP_077",
                  ["Moria: Kishishishi... Tu sombra", "me vendrá muy bien."],
                  ["Moria: ¡Mis sombras! ¡Se van", "todas a la vez!"],
                  ["Moria: A dormir sin sombra."],
                  ["Moria: No me molestes."])},
        fases={"moria": [("BEAUTIFLY", ["(¡Moria se traga más sombras y", "vuelve a levantarse!)"])]},
        requiere={"oars": (NUMERO_DE_JEFE["perona"], ["(El gigante duerme. Los fantasmas", "de la dama vigilan su sueño.)"]),
                  "moria": (NUMERO_DE_JEFE["perona"], ["Moria: Kishishishi... Antes pasa", "por el cuarto de la dama."])},
        carteles=[],
        puertas=[((15, 24), "MAP_ROUTE_2", 3)],
    ),
    "coral": dict(                                     # Balneario Coral, el recinto flotante
        eventos="008_R03", guion="scr_seq_0175_R03", textos="msg_0326_R03", constantes="event_R03",
        gente=[
            # la banda, junto al muelle de poniente
            ("zoro_co", 22, 42, DERECHA, QUIETO, ["Zoro: ¿Un balneario? Avísame", "cuando haya algo que cortar."]),
            ("nami_co", 24, 52, ARRIBA, MIRA, ["Nami: Entrada gratis, salida sin", "precio. Eso huele a trampa."]),
            ("usopp_co", 21, 50, ARRIBA, MIRA, ["Usopp: He visto toboganes como", "montañas. Yo los vigilo."]),
            ("sanji_co", 27, 43, IZQUIERDA, MIRA, ["Sanji: Zumos helados, sombrillas", "y ni un solo cocinero bueno."]),
            ("chopper_co", 21, 43, DERECHA, MIRA, ["Chopper: Os curo aquí. ¡Y no os", "tiréis recién comidos!"]),
            ("robin_co", 27, 51, IZQUIERDA, MIRA, ["Robin: Todo el recinto flota", "sobre una sola maquinaria."]),
            ("franky_co", 30, 52, ARRIBA, MIRA, ["Franky: ¡Suuuper engranajes! Se", "oyen bajo las baldosas."]),
            ("brook_co", 30, 43, ABAJO, MIRA, ["Brook: ¡Yohohoho! Aguas termales.", "Se me reblandecen los huesos.",
                                             "¡Huesos es lo único que tengo!"]),
            # el personal y los huéspedes
            ("emp_a", 32, 34, ABAJO, MIRA, ["Empleado: ¡Bienvenidos! Recepción", "a la espalda, piscinas al sur."]),
            ("emp_b", 58, 34, ABAJO, MIRA, ["Empleada: El programa de hoy lo", "firma el señor Doran."]),
            ("rina", 46, 70, IZQUIERDA, MIRA, ["Rina: He contado tres piscinas.", "¡Y solo se ven dos!"]),
            ("nukky", 45, 50, ABAJO, MIRA, ["Nukky: ¡Nuk, nuk! (Imita a un", "marinero y luego a un flan.)"]),
            ("porche", 38, 70, ARRIBA, QUIETO, ["Porche: ¿Otra vez vosotros? Aquí", "soy monitora de piscina."]),
            ("hamburg", 66, 58, ABAJO, QUIETO, ["Hamburg: Uf, uf. El socorrista", "soy yo. Nadie se ahoga."]),
        ],
        cura=("chopper_co",),
        combates={
            "porche": ("SMOOCHUM", 93, "FLAG_OP_088",
                ["Porche: En esta piscina mando", "yo. ¡Clase de baile acuático!"],
                ["Porche: Se acabó la clase..."],
                ["Porche: ¡Repetimos desde el uno!"],
                ["Porche: La carpa está al este."]),
            "hamburg": ("CLEFFA", 93, "FLAG_OP_089",
                ["Hamburg: Prohibido correr por el", "borde. ¡Y prohibido ganarme!"],
                ["Hamburg: Me tiro yo solo al agua."],
                ["Hamburg: Toalla y a descansar."],
                ["Hamburg: El jefe está arriba."]),
        },
        carteles=[
            (26, 45, ["BALNEARIO CORAL", "Descanse. No pregunte la hora."]),
            (66, 51, ["CARPA DE LOS ESPEJOS", "Espectáculo sin descanso."]),
            (33, 54, ["PISCINAS", "Cerradas por ensayo."]),
        ],
        puertas=[(CO["recepcion"], "MAP_ROUTE_16_HOUSE", 0), (CO["taller"], "MAP_ROUTE_2_HOUSE", 0),
                 (CO["espejos"], "MAP_ROUTE_28_HOUSE", 0), (CO["actos"], "MAP_ROUTE_5_HOUSE", 0)],
    ),
    "recepcion_co": dict(                              # la recepción
        eventos="371_R16R0101", guion="scr_seq_0206_R16R0101", textos="msg_0355_R16R0101",
        constantes="event_R16R0101",
        gente=[
            ("emp_b", 6, 14, ABAJO, MIRA, ["Recepcionista: Zumo y toalla.", "Sus muchachos, como nuevos."]),
            ("emp_a", 13, 10, IZQUIERDA, MIRA, ["Botones: Las maletas entran solas.", "Salir es otra cosa."]),
        ],
        cura=("emp_b",),
        carteles=[],
        puertas=[((8, 19), "MAP_ROUTE_3", 0)],
    ),
    "taller_co": dict(                                 # el taller bajo la cúpula
        eventos="372_R02R0201", guion="scr_seq_0171_R02R0201", textos="msg_0322_R02R0201",
        constantes="event_R02R0201",
        gente=[
            ("sayo", 6, 6, ABAJO, MIRA, ["Sayo: Trabajo en las máquinas.", "Doran no deja que se apaguen.",
                                         "Si cae su programa, los botes", "podrán zarpar."]),
            ("emp_a_taller", 9, 6, ABAJO, MIRA, ["Técnico: La gema mueve el motor", "de toda la plataforma."]),
        ],
        carteles=[],
        puertas=[((4, 14), "MAP_ROUTE_3", 1)],
    ),
    "espejos_co": dict(                                # la carpa de los espejos
        eventos="462_R28R0101", guion="scr_seq_0224_R28R0101", textos="msg_0372_R28R0101",
        constantes="event_R28R0101",
        gente=[
            ("foxy", 7, 6, ABAJO, QUIETO, ["Foxy: ¡Fuahaha! Ahora dirijo el", "espectáculo de los espejos."]),
        ],
        combates={"foxy": ("XATU", 94, "FLAG_OP_090",
                  ["Foxy: ¡Fuahaha! Mi rayo rebota", "en cada espejo. ¡Mira y aprende!"],
                  ["Foxy: ¡Mis espejos! Que eran", "de alquiler..."],
                  ["Foxy: ¡Lento, lentísimo!"],
                  ["Foxy: La función sigue arriba."])},
        carteles=[],
        puertas=[((7, 17), "MAP_ROUTE_3", 2)],
    ),
    "actos_co": dict(                                  # la plataforma de actos, en lo alto
        eventos="469_R05R0401", guion="scr_seq_0183_R05R0401", textos="msg_0333_R05R0401",
        constantes="event_R05R0401",
        gente=[
            ("doran", 15, 17, ABAJO, QUIETO, ["Doran: Todo está en mi cuaderno.", "Hasta vuestra llegada."]),
        ],
        combates={"doran": ("URSARING", 95, "FLAG_OP_091",
                  ["Doran: Bienvenidos a la clausura.", "Aquí manda el programa, y el",
                   "programa dice: combate."],
                  ["Doran: Esto no estaba escrito...", "Tomad la gema. Parad la fiesta."],
                  ["Doran: Según lo previsto."],
                  ["Doran: Revisaré mi cuaderno."])},
        carteles=[],
        puertas=[((15, 24), "MAP_ROUTE_3", 3)],
    ),
    "manglares": dict(                                 # Manglares Pompa, los islotes de las pasarelas
        eventos="009_R04", guion="scr_seq_0178_R04", textos="msg_0328_R04", constantes="event_R04",
        gente=[
            # la banda, en el islote de entrada
            ("zoro_sb", 22, 46, DERECHA, QUIETO, ["Zoro: Todas las pasarelas son", "iguales. Ve tú delante."]),
            ("nami_sb", 24, 52, ARRIBA, MIRA, ["Nami: Seis islotes y una plaza.", "Lo apunto en el mapa."]),
            ("usopp_sb", 23, 56, ARRIBA, MIRA, ["Usopp: ¡Cuántas banderas! Me", "quedo cerca del barco."]),
            ("sanji_sb", 33, 49, IZQUIERDA, MIRA, ["Sanji: En el puesto de fruta", "hay género de primera."]),
            ("chopper_sb", 26, 56, ARRIBA, MIRA, ["Chopper: Si alguien se marea,", "el refugio está al sur."]),
            ("robin_sb", 33, 57, IZQUIERDA, MIRA, ["Robin: Las raíces aguantan la", "arboleda entera. Curioso."]),
            ("franky_sb", 36, 56, ARRIBA, MIRA, ["Franky: ¡Suuuper pasarelas! Yo", "les pondría un par de cañones."]),
            ("brook_sb", 36, 49, ABAJO, MIRA, ["Brook: ¡Yohoho! Hasta el aire", "huele a mar aquí. Y no tengo", "nariz."]),
            # vecinos
            ("pappag", 34, 58, IZQUIERDA, MIRA, ["Pappag: Soy diseñador. Sí, soy", "una estrella de mar. ¿Y qué?"]),
            ("camie", 36, 60, IZQUIERDA, MIRA, ["Camie: Con la burbuja llego a", "todas partes sin mojarme los", "planes."]),
            ("hatchan", 45, 50, ABAJO, MIRA, ["Hatchan: ¡Nyu! Seis brazos dan", "para muchos pulpitos fritos."]),
            ("disco", 52, 27, DERECHA, MIRA, ["Disco: ¡Hoy se puja por mapas", "y brújulas! Pase, pase."]),
            ("marinero_sb", 93, 24, IZQUIERDA, MIRA, ["Marinero: El puesto vigila las", "pasarelas. Sin peleas."]),
            ("cazador", 90, 76, DERECHA, MIRA, ["Cazador: Aquí cada cara tiene", "un precio. La tuya sube."]),
            ("motobaro", 100, 80, ABAJO, QUIETO, ["Motobaro: ¡Muuu! (Quiere una", "carrera por las pasarelas.)"]),
            # los que buscan pelea
            ("killer", 63, 56, ARRIBA, MIRA, ["Killer: Si buscas al capitán,", "antes pasas por mí."]),
            ("kid", 75, 54, ARRIBA, QUIETO, ["Kid: ¿Otro novato con ínfulas?", "Este islote es mío."]),
            ("urouge", 56, 48, DERECHA, QUIETO, ["Urouge: Ah... una buena pelea", "abre el apetito."]),
            ("apoo", 76, 52, IZQUIERDA, MIRA, ["Apoo: ¿Oyes eso? Es mi próximo", "número. Tú eres el tambor."]),
            ("hawkins", 38, 25, ABAJO, QUIETO, ["Hawkins: Las cartas dicen que", "hoy perderá alguien. Veamos."]),
            ("x_drake", 92, 25, ABAJO, QUIETO, ["Drake: No busco problemas. Pero", "tampoco voy a apartarme."]),
            ("duval", 98, 84, ARRIBA, QUIETO, ["Duval: ¡Mi máscara no se quita", "gratis! Gánatelo."]),
            ("sentomaru", 100, 46, ABAJO, QUIETO, ["Sentomaru: Yo guardo la plaza.", "De aquí no pasa nadie."]),
            ("pacifista", 100, 54, ARRIBA, QUIETO, ["(Una mole de acero te mira sin", "decir una palabra.)"]),
            ("kizaru", 110, 49, IZQUIERDA, QUIETO, ["Kizaru: Vaya... cuántos piratas", "para una sola tarde."]),
        ],
        cura=("chopper_sb",),
        combates={
            "killer": ("PELIPPER", 95, "FLAG_OP_095",
                ["Killer: Mis hojas giran más", "rápido de lo que piensas."],
                ["Killer: Las hojas... mellada."],
                ["Killer: Demasiado lento."],
                ["Killer: Pasa. No le enfades."]),
            "kid": ("WINGULL", 96, "FLAG_OP_094",
                ["Kid: ¡Todo lo que sea de metal", "viene conmigo!"],
                ["Kid: Tch. Otro día, novato."],
                ["Kid: Ni me has hecho sudar."],
                ["Kid: ¿Aún aquí? Largo."]),
            "urouge": ("SURSKIT", 96, "FLAG_OP_099",
                ["Urouge: Pégame fuerte. Cuanto", "más duela, mejor."],
                ["Urouge: Excelente. Me rindo."],
                ["Urouge: Hay que comer más."],
                ["Urouge: Buen apetito."]),
            "apoo": ("MASQUERAIN", 95, "FLAG_OP_100",
                ["Apoo: ¡Que suene la banda! Soy", "yo entero, claro."],
                ["Apoo: Desafiné..."],
                ["Apoo: ¡Otra, otra!"],
                ["Apoo: Hoy no hay bis."]),
            "hawkins": ("KIRLIA", 96, "FLAG_OP_097",
                ["Hawkins: Probabilidad de que", "me ganes: baja. Echemos cartas."],
                ["Hawkins: Las cartas cambian."],
                ["Hawkins: Estaba escrito."],
                ["Hawkins: No volveré a tirarlas", "hoy."]),
            "x_drake": ("GARDEVOIR", 96, "FLAG_OP_098",
                ["Drake: Si insistes, no me voy", "a contener."],
                ["Drake: Suficiente. Sigue."],
                ["Drake: Vuelve con más fuerza."],
                ["Drake: Cuidado con la plaza."]),
            "hatchan": ("NINJASK", 95, "FLAG_OP_105",
                ["Hatchan: ¡Nyu! ¿Un combate de", "amigos antes de merendar?"],
                ["Hatchan: Seis brazos y ni así."],
                ["Hatchan: Come algo y repite."],
                ["Hatchan: Los pulpitos, hechos."]),
            "motobaro": ("WHISMUR", 95, "FLAG_OP_106",
                ["Motobaro: ¡Muuu! (Baja la", "cabeza y rasca el suelo.)"],
                ["Motobaro: Muu... (Se tumba", "a descansar.)"],
                ["Motobaro: ¡Muuu! (Da saltos.)"],
                ["Motobaro: (Mastica tranquilo.)"]),
            "duval": ("NINCADA", 96, "FLAG_OP_092",
                ["Duval: ¡Soy el jinete más guapo", "de los manglares! ¡En guardia!"],
                ["Duval: Mi máscara... ganada.", "Toma la bandera y corre."],
                ["Duval: ¡Demasiado guapo para", "perder!"],
                ["Duval: La plaza está al este."]),
            "sentomaru": ("VIGOROTH", 96, "FLAG_OP_103",
                ["Sentomaru: Tengo el escudo más", "duro que verás hoy."],
                ["Sentomaru: Ni un paso atrás...", "bueno, uno."],
                ["Sentomaru: Te lo avisé."],
                ["Sentomaru: El de amarillo ya", "ha llegado."]),
            "pacifista": ("SLAKING", 96, "FLAG_OP_104",
                ["(La mole levanta la mano. La", "palma empieza a brillar.)"],
                ["(La máquina echa humo y se", "queda quieta.)"],
                ["(La máquina vuelve a su sitio.)"],
                ["(No responde.)"]),
            "kizaru": ("SLAKOTH", 97, "FLAG_OP_108",
                ["Kizaru: Te diré una cosa: la", "luz no se esquiva. Prueba."],
                ["Kizaru: Ay, ay... qué energía", "tienen los jóvenes."],
                ["Kizaru: Ha sido un parpadeo."],
                ["Kizaru: Yo me vuelvo a casa."]),
        },
        requiere={"kizaru": (NUMERO_DE_JEFE["duval"], ["(Un hombre de traje amarillo", "bosteza. Antes toca Duval.)"])},
        fases={"hawkins": [("EXPLOUD", ["Hawkins: Carta del día: la paja.", "Cubre mi cuerpo."])],
               "x_drake": [("MAKUHITA", ["Drake: Entonces con los colmillos."])],
               "urouge": [("HARIYAMA", ["Urouge: ¡Qué golpes! Ahora me", "toca crecer."])]},
        carteles=[
            (24, 49, ["MANGLARES POMPA", "Seis islotes y una plaza."]),
            (57, 45, ["CANTINA LA RAÍZ", "Agua, zumo y rumores."]),
            (48, 24, ["CASA DE PUJAS", "Mapas, brújulas y cacharros."]),
            (91, 26, ["PUESTO DE LA MARINA", "No alimenten a los novatos."]),
            (101, 50, ["PLAZA DE LEVANTE", "Cerrada por inspección."]),
        ],
        puertas=[(MG["cantina"], "MAP_ROUTE_25_SEA_COTTAGE", 0), (MG["pujas"], "MAP_CELADON_DEPARTMENT_STORE_1F", 0),
                 (MG["puesto"], "MAP_CELADON_DEPARTMENT_STORE_2F", 0),
                 (MG["refugio"], "MAP_ROUTE_12_FISHING_BROTHER_HOUSE", 0)],
    ),
    "cantina_mg": dict(                                # la cantina del islote del centro
        eventos="395_R25R0101", guion="scr_seq_0217_R25R0101", textos="msg_0364_R25R0101",
        constantes="event_R25R0101",
        gente=[
            ("shakky", 3, 4, ABAJO, MIRA, ["Shakky: Tómate algo. Los precios", "son de amiga... de las caras."]),
            ("rayleigh", 8, 8, IZQUIERDA, MIRA, ["Rayleigh: Yo solo recubro barcos.", "Y a veces juego a las cartas."]),
            ("bonney", 3, 9, DERECHA, MIRA, ["Bonney: ¡Más comida! ¿Qué miras?", "¿Quieres pelea o un plato?"]),
        ],
        combates={
            "rayleigh": ("BRELOOM", 97, "FLAG_OP_102",
                ["Rayleigh: ¿Quieres probarte con", "un viejo? Con calma, muchacho."],
                ["Rayleigh: Ja, ja. Buena madera."],
                ["Rayleigh: Aún te falta mar."],
                ["Rayleigh: Otra copa, Shakky."]),
            "bonney": ("RALTS", 95, "FLAG_OP_096",
                ["Bonney: ¡Me has interrumpido", "la merienda!"],
                ["Bonney: Vale, pagas tú."],
                ["Bonney: Ñam. Siguiente."],
                ["Bonney: Sin hambre no peleo."]),
        },
        carteles=[],
        puertas=[((5, 11), "MAP_ROUTE_4", 0)],
    ),
    "pujas_mg": dict(                                  # la casa de pujas, con su escenario
        eventos="327_T07R0101", guion="scr_seq_0789_T07R0101", textos="msg_0494_T07R0101",
        constantes="event_T07R0101",
        gente=[
            ("law", 7, 6, ABAJO, QUIETO, ["Law: He venido a mirar, pero", "tú pareces más entretenido."]),
            ("bepo", 9, 10, IZQUIERDA, MIRA, ["Bepo: Perdón... ¿eso era tu", "asiento? Lo siento mucho."]),
            ("bege", 4, 10, DERECHA, MIRA, ["Bege: En mi mesa se habla en", "voz baja. O no se habla."]),
        ],
        combates={
            "law": ("SWELLOW", 95, "FLAG_OP_093",
                ["Law: No des ni un paso. Todo", "esto ya está en mi sala."],
                ["Law: Interesante. Muy bien."],
                ["Law: Diagnóstico: dormir más."],
                ["Law: Nos veremos en el mar."]),
            "bege": ("SHROOMISH", 95, "FLAG_OP_101",
                ["Bege: Una fortaleza no discute.", "Dispara."],
                ["Bege: Me has tirado un muro."],
                ["Bege: A mi mesa no se vuelve."],
                ["Bege: Puros para todos."]),
            "bepo": ("LOUDRED", 95, "FLAG_OP_107",
                ["Bepo: ¿Pelear? Bueno, si te", "empeñas... ¡Aiyaa!"],
                ["Bepo: Perdón por perder."],
                ["Bepo: Perdón por ganar."],
                ["Bepo: Perdón por todo."]),
        },
        carteles=[],
        puertas=[((7, 17), "MAP_ROUTE_4", 1)],
    ),
    "puesto_mg": dict(                                 # el puesto de la Marina
        eventos="328_T07R0102", guion="scr_seq_0790_T07R0102", textos="msg_0495_T07R0102",
        constantes="event_T07R0102",
        gente=[
            ("marinero_sb", 6, 6, ABAJO, MIRA, ["Marinero: El almirante no está", "de servicio. Está en la plaza."]),
        ],
        carteles=[],
        puertas=[((4, 14), "MAP_ROUTE_4", 2)],
    ),
    "refugio_mg": dict(                                # el refugio: aquí se descansa
        eventos="485_R12R0101", guion="scr_seq_0200_R12R0101", textos="msg_0349_R12R0101",
        constantes="event_R12R0101",
        gente=[
            ("shakky", 6, 14, ABAJO, MIRA, ["Encargada: Cama y sopa. Tus", "muchachos, como nuevos."]),
            ("hatchan", 13, 10, IZQUIERDA, MIRA, ["Hatchan: ¡Nyu! Recupera fuerzas", "antes de ir a la plaza."]),
        ],
        cura=("shakky",),
        carteles=[],
        puertas=[((8, 19), "MAP_ROUTE_4", 3)],
    ),
}


# ---------------------------------------------------------------- los niveles y los arcos nuevos
# los de las 27 primeras islas se escribieron para acabar en 98: se aprietan como sus topes
for _m in MAPAS.values():
    for _q, _c in _m.get("combates", {}).items():
        _m["combates"][_q] = (_c[0], banderas.nivel(_c[1])) + tuple(_c[2:])
UNE = {j: (q, e, banderas.nivel(n), t) for j, (q, e, n, t) in UNE.items()}
_PLANO = {i["clave"]: {n: (x - i["marco"][0], z - i["marco"][1]) for n, (x, z) in i["puertas"].items()} for i in ISLAS}
MAPAS.update(arcos.mapas(_PLANO.__getitem__, tope_de))
# las coordenadas de arriba son las del plano; el mapa lleva un borde alrededor
DESFASE = {i["clave"]: (i["desfase"], i["desfase_z"]) for i in ISLAS}


def desplazar():
    for clave, m in MAPAS.items():
        dx0, dz0 = DESFASE.get(clave, (0, 0))
        m["gente"] = [(q, x + dx0, z + dz0, *r) for q, x, z, *r in m["gente"]]
        m["carteles"] = [(x + dx0, z + dz0, t) for x, z, t in m["carteles"]]
        m["puertas"] = [((x + dx0, z + dz0), h, a) for (x, z), h, a in m["puertas"]]


# los barcos amarrados (modelos 3D, barcos3d.py): se miran desde las casillas que dan a ellos
for _i in ISLAS:
    for _x, _z, _lineas in barcos.arrimos(_i) if _i.get("barcos") else ():
        MAPAS[_i["clave"]]["carteles"].append((_x, _z, _lineas))

# En el East Blue el mapa gasta mucha memoria de vídeo: con más muñecos distintos de la cuenta, tu barca
# sale en negro. Los de relleno de los puertos llenos comparten figura (marinos de uniforme, vecinos).
for _quien, _como in (("soldado_d", "soldado_a"), ("comerciante_o", "pescador_o"), ("marino_b", "marino_a"),
                      ("marino_e", "marino_a"), ("marino_d", "marino_c"), ("marino_f", "marino_c"),
                      ("comerciante", "agricultor"), ("pescador", "gyoru"), ("vecina_e", "vecina_d"), ("soldado_b", "soldado_a"),
                      ("soldado_c", "soldado_a"), ("vecina_o", "vendedora_o"), ("artillero", "hocker"),
                      ("aldeano_b", "aldeano_a"), ("gyojin_d", "gyojin_c"),
                      ("gyojin_e", "gyojin_a"), ("aldeana_b", "aldeana_a")):
    MUNECO[_quien] = MUNECO[_como]
# Los pueblos con vida: en la calle, los vecinos sin nombre pasean y los soldados patrullan (con las
# animaciones de andar del juego). Los personajes de la historia se quedan donde toca.
PASEA, PATRULLA = 3, 5                 # MOVEMENT de HeartGold: deambular y andar de lado a lado
_PASEAN = re.compile(r"(vecin|nin[ao]|agricultor|comerciante|vendedora|aldean|mercader|chaval|granjero|obrero|senora|dama|"
                     r"estibador|pirata_|carpintero|marinero|camello|karoo|bailarina|gyojin|pudding|rika|malabarista)")


def con_vida(clave, quien, mov, x, z):
    """(movement, xRange, yRange) del muñeco que está en la casilla (x, z) del mundo."""
    isla = next((i for i in ISLAS if i["clave"] == clave), None)
    if isla is None or mov != MIRA:
        return mov, 0, 0
    if quien.startswith("soldado"):
        anda, ancho, largo = PATRULLA, 2, 0
    elif _PASEAN.match(quien):
        anda, ancho, largo = PASEA, 1, 1
    else:
        return mov, 0, 0
    # el juego deja a los muñecos pisar el agua: solo andan los que tienen tierra firme alrededor,
    # y ninguno junto a una puerta, para no taparla
    col, fil = x - isla["desfase"] + isla["marco"][0], z - isla["desfase_z"] + isla["marco"][1]
    rejilla = isla["rejilla"]
    cerca = [rejilla[b][a] for b in range(fil - largo - 1, fil + largo + 2) for a in range(col - ancho - 1, col + ancho + 2)]
    puerta = any(abs(px - x) <= ancho + 1 and abs(pz - z) <= largo + 1
                 for (px, pz), *_resto in MAPAS[clave].get("puertas", ()))
    return (mov, 0, 0) if "~" in cerca or puerta else (anda, ancho, largo)


desplazar()

# la tienda del puerto y los cofres (puerto.py); el tendero, con figura ya vista donde la memoria va justa
puerto.repartir(tope_de)
MUNECO.update(puerto.MUNECOS)
MUNECO["tendero"] = MUNECO["marley"]
MUNECO["fichaje"] = MUNECO["marley"]                       # el sitio: refugio.py pone a quién
COMO_TENDERO = {"alvida": "pirata_c", "cucharon": "marino_c", "conomi": "aldeano_a"}
TIENDAS = {}
for _n, (_c, _s) in enumerate(sorted(puerto.SITIOS.items())):
    TIENDAS[_c] = puerto.reparto.CON_TENDERO.get(_c, "tendero")
    if TIENDAS[_c] == "tendero":
        _q = "tendero_" + _c if _c in COMO_TENDERO else "tendero"
        MUNECO[_q] = MUNECO[COMO_TENDERO.get(_c, "tendero")]
        TIENDAS[_c] = _q
        MAPAS[_c]["gente"].append((_q, *_s["tendero"], ABAJO, QUIETO, []))
    for _cofre, _x, _z, *_r in puerto.COFRES[_c]:          # en Merengue no cabe un muñeco más: todos azules
        MAPAS[_c]["gente"].append(("cofre_azul" if _cofre == "secreto" or _c == "merengue" else "cofre", _x, _z, ABAJO, QUIETO, []))
for _c, _q in puerto.CURAN.items():
    assert any(_g[0] == _q for _g in MAPAS[_c]["gente"]), (_c, _q)
    MAPAS[_c]["cura"] = tuple(MAPAS[_c].get("cura") or ()) + (_q,)
for _m in puerto.MISIONES:
    for _c, _q in [_m[:2]] + ([_m[3][:2]] if _m[2] == "lleva" else []):
        assert sum(_g[0] == _q for _g in MAPAS[_c]["gente"]) == 1, (_c, _q)
        assert _q not in MAPAS[_c].get("combates", {}), (_c, _q)

_EAST_BLUE = {_c for _c, (_x, _z) in oceano.CARTA.items() if _z < 13}
for _clave, _m in MAPAS.items():
    if _clave in _EAST_BLUE:           # bytes de textura: 6760 cada vecino
        _bytes = 6760 * len({MUNECO[_g[0]] for _g in _m["gente"]} - set(puerto.MUNECOS.values()))
        assert _bytes <= 90000, "%s: demasiados muñecos distintos (%d bytes)" % (_clave, _bytes)

# Los gigantes ocupan más de una casilla: las de los lados se cierran, para no meterse dentro de su dibujo.
for _i in ISLAS:
    _gente = MAPAS[_i["clave"]]["gente"]
    _ocupadas = {(_g[1], _g[2]) for _g in _gente} | {_p[0] for _p in MAPAS[_i["clave"]]["puertas"]}
    for _g in _gente:
        if _g[0] in munecos.GIGANTES and _g[4] == QUIETO:
            for _x in (_g[1] - 1, _g[1] + 1):
                if (_x, _g[2]) not in _ocupadas:
                    _i["bloqueos"].add((_x - 32 * _i["cx"], _g[2] - 32 * _i["cz"]))
paisaje.arreglar(ISLAS, MAPAS, {k: v[3] for k, v in fieras.ZONAS.items()})
for _i in ISLAS:
    for (_x, _z), _mapa, _a in MAPAS.get(_i["clave"], {}).get("puertas", ()):
        _casilla = (_x - 32 * _i["cx"], _z - 32 * _i["cz"])
        assert _casilla in _i["puertas"].values(), "la puerta a %s cae fuera: %s" % (_mapa, _casilla)


def paginas(lineas):
    """Parte las líneas en cuadros de dos."""
    largas = [linea for linea in lineas if len(linea) > 40]
    assert not largas, "no caben en el cuadro: %s" % largas
    out = []
    for i, linea in enumerate(lineas):
        ultimo = i == len(lineas) - 1
        out.append(linea + ("" if ultimo else ("\n" if i % 2 == 0 else "\r")))
    return out


def aguas(clave, plano):
    """Casilla del mundo a partir de una del plano de la isla; tiene que ser agua."""
    isla = ISLAS[ORDEN.index(clave)]
    x, z = plano[0] + isla["desfase"] - 32 * isla["cx"], plano[1] + isla["desfase_z"] - 32 * isla["cz"]
    assert isla["rejilla"][z][x] == "~", "en %s, %s no es agua" % (clave, plano)
    return x + 32 * isla["cx"], z + 32 * isla["cz"]


def bandera_de_paso(k):
    """La bandera que retira a la patrulla de los pasos del jefe k (se pone al ganar su bandera)."""
    return "FLAG_OP_%03d" % (200 + k)


_RUMBOS = (("DIR_NORTH", "South"), ("DIR_SOUTH", "North"), ("DIR_WEST", "East"), ("DIR_EAST", "West"))


def rebote(nombre):
    """Retrocede una casilla, al revés de como se venía, y acaba el guion."""
    return ("\tGetPlayerFacing VAR_SPECIAL_RESULT\n"
            + "".join("\tCompare VAR_SPECIAL_RESULT, %s\n\tGoToIfEq %s_%s\n" % (d, nombre, r) for d, r in _RUMBOS)
            + "\tReleaseAll\n\tEnd\n\n"
            + "".join("%s_%s:\n\tApplyMovement obj_player, %s_mov%s\n\tWaitMovement\n\tReleaseAll\n\tEnd\n\n"
                      % (nombre, r, nombre, r) for _, r in _RUMBOS)
            + "\t.balign 4, 0\n"
            + "".join("%s_mov%s:\n\tWalkNormal%s 1\n\tEndMovement\n\n" % (nombre, r, r) for _, r in _RUMBOS))


def mar_abierto(clave, objetos, fondos, defs, fuente, nuevo, mensaje, ident, di_y_cura):
    """Lo que hay en el agua de cada isla: patrullas que cierran los pasos entre arrecifes hasta tener la
    bandera que toca, barcos con los que hablar o pelear, y el remolino entre Jaya y Skypiea. Todo
    ocurre navegando, sin escenas."""
    if clave not in ORDEN:                     # los interiores no tienen mar
        return []
    isla = ISLAS[ORDEN.index(clave)]
    coords = []
    numero = lambda nombre: "_EV_scr_seq_%s_%03d + 1" % (ident, int(nombre.rsplit("_", 1)[1]))

    def raya(nombre, x, z, w, h):
        coords.append({"scriptId": numero(nombre), "x": x, "z": z, "w": w, "h": h, "y": 0, "val": 0, "var": "VAR_TEMP_x4000"})

    def barco(quien, muneco, nombre, x, z, mira, bandera="FLAG_NOTHING"):
        defs.append("#define obj_%s_%s %d" % (ident, quien, len(objetos)))
        objetos.append({"id": "obj_%s_%s" % (ident, quien), "spriteId": muneco, "movement": QUIETO, "type": 0,
                        "eventFlag": bandera, "scriptId": numero(nombre), "facingDirection": mira, "param0": 0, "param1": 0,
                        "param2": 0, "xRange": 0, "yRange": 0, "x": x, "z": z, "y": 0})

    if clave in SUBIDA:
        otra = ISLAS[ORDEN.index(SUBIDA[clave]["va"])]
        x, z = aguas(clave, SUBIDA[clave]["remolino"])
        llega = aguas(otra["clave"], SUBIDA[otra["clave"]]["sale"])
        sube = clave == "jaya"
        nombre = nuevo()
        fuente.append("%s:\n\tLockAll\n" % nombre
                      + (_sin_bandera(JEFE_DE_ISLA[clave], nombre + "_sin") if sube else "")
                      + "\tPlaySE SEQ_SE_DP_KAIDAN2\n\tFadeScreen 6, 1, 0, RGB_WHITE\n\tWaitFade\n\tWarp %s, 0, %d, %d, DIR_EAST\n"
                        "\tSetAvatarBits 4 // PLAYER_TRANSITION_SURFING: se sigue en el barco\n\tUpdateAvatarState\n"
                        "\tWait 20, VAR_SPECIAL_RESULT\n\tFadeScreen 6, 1, 1, RGB_WHITE\n\tWaitFade\n\tReleaseAll\n\tEnd\n\n"
                      % ((otra["mapa_nombre"],) + llega))
        if sube:
            fuente.append("%s_sin:\n\tNPCMsg %s\n\tWaitButton\n\tCloseMsg\n" % (nombre, mensaje(
                ["La corriente aún es floja.", "Te falta la bandera de %s." % JEFES[JEFE_DE_ISLA[clave]][2]])) + rebote(nombre))
        raya(nombre, x - 1, z - 1, 3, 3)
    if clave not in oceano.CARTA:
        return coords

    alta = oceano.preparar([i for i in ISLAS if i["clave"] in oceano.CARTA])
    mio = lambda x, z: alta["duenas"][x // 32, z // 32] is isla
    for n, (x, z, sentido, k) in enumerate(oceano.pasos()):
        if k is None or not mio(x, z):
            continue
        nombre = nuevo()
        fuente.append("%s:\n\tLockAll\n" % nombre + _sin_bandera(k, nombre + "_atras") + "\tReleaseAll\n\tEnd\n\n"
                      + "%s_atras:\n\tPlaySE SEQ_SE_DP_SELECT\n\tNPCMsg %s\n\tWaitButton\n\tCloseMsg\n"
                      % (nombre, mensaje(["Patrulla: ¡Alto! Paso cerrado.", "Te falta la bandera de %s." % JEFES[k][2]])) + rebote(nombre))
        barco("patrulla%d" % n, "SPRITE_OP_NAVE_MARINA", nombre, x, z, IZQUIERDA, bandera_de_paso(k))
        m = oceano.MEDIO_PASO + 1
        for d in (-2, 2):                      # una raya a cada lado del barco
            raya(nombre, *((x + d, z - m, 1, 2 * m + 1) if sentido == "v" else (x - m, z + d, 2 * m + 1, 1)))

    for quien, tipo, x, z in alta["vida"]:
        if quien != clave:
            continue
        if tipo == "naufrago":                 # con el muñeco de algún vecino de la isla, que ya está cargado
            vecinos = [g[0] for g in MAPAS[clave]["gente"] if _PASEAN.match(g[0])] or [g[0] for g in MAPAS[clave]["gente"]]
            if not vecinos:
                continue
            n = ORDEN.index(clave)
            bandera, cosa = "FLAG_OP_%03d" % (256 + n), ("ITEM_POTION", "ITEM_SUPER_POTION", "ITEM_HYPER_POTION")[min(n // 9, 2)]
            nombre = nuevo()
            fuente.append(
                "%s:\n\tPlaySE SEQ_SE_DP_SELECT\n\tLockAll\n\tFacePlayer\n\tGoToIfSet %s, %s_ya\n\tNPCMsg %s\n\tWaitButton\n\tCloseMsg\n"
                "\tGiveItem %s, 3, VAR_SPECIAL_RESULT\n\tSetFlag %s\n\tPlayFanfare SEQ_ME_ITEM\n\tNPCMsg %s\n\tWaitFanfare\n\tWaitButton\n"
                "\tCloseMsg\n\tReleaseAll\n\tEnd\n\n%s_ya:\n\tNPCMsg %s\n\tWaitButton\n\tCloseMsg\n\tReleaseAll\n\tEnd\n\n"
                % (nombre, bandera, nombre, mensaje(FRASES_DE_MAR["naufrago"][n % len(FRASES_DE_MAR["naufrago"])]), cosa, bandera,
                   mensaje(["¡Te da tres pociones!"]), nombre, mensaje(["Náufrago: Se está tan tranquilo", "que ya no quiero volver."])))
            barco("naufrago", MUNECO[vecinos[n % len(vecinos)]], nombre, x, z, ABAJO)
            continue
        if tipo != "pirata":
            lineas = FRASES_DE_MAR[tipo][ORDEN.index(clave) % len(FRASES_DE_MAR[tipo])]
            nombre = "x_%d" % di_y_cura(lineas, False, tipo == "suministros")
            barco(tipo, "SPRITE_OP_NAVE_PESCA", nombre, x, z, IZQUIERDA)
            casco = oceano.casco(x, z)
            for cx, cz in casco:
                fondos.append({"scriptId": numero(nombre), "type": 0, "x": cx, "z": cz, "y": 0, "dir": 4})
            continue
        bandera = "FLAG_OP_%03d" % (150 + ORDEN.index(clave))
        nombre = nuevo()
        di = "\tNPCMsg %s\n\tWaitButton\n\tCloseMsg\n"
        fuente.append(
            "%s:\n\tGoToIfSet %s, %s_nada\n\tLockAll\n\tPlaySE SEQ_SE_DP_SELECT\n\tNPCMsg %s\n\tYesNo VAR_SPECIAL_RESULT\n"
            "\tCloseMsg\n\tCompare VAR_SPECIAL_RESULT, 1\n\tGoToIfEq %s_atras\n"
            % (nombre, bandera, nombre, mensaje(["¡Un barco %s corta el paso!" % ("de la Marina" if clave in oceano.LLENAS else "pirata"), "¿Al abordaje?"]), nombre)
            + duelos.pelea("RATICATE" if clave in oceano.LLENAS else "FEAROW", max(tope_de(clave) - 2, 3),
                           quien="barco_marina" if clave in oceano.LLENAS else "barco_pirata")
            + "\tCheckBattleWon VAR_SPECIAL_RESULT\n\tCompare VAR_SPECIAL_RESULT, 0\n\tGoToIfEq %s_atras\n" % nombre
            + "\tGetStaticEncounterOutcome VAR_SPECIAL_RESULT\n\tCompare VAR_SPECIAL_RESULT, 5\n\tGoToIfEq %s_atras\n" % nombre
            + "\tSetFlag %s\n\tHidePerson obj_%s_pirata_mar\n" % (bandera, ident)
            + di % mensaje(["¡Barco hundido!", "Sus provisiones son vuestras."])
            + "\tAddMoney %d\n\tHealParty\n\tReleaseAll\n\tEnd\n\n%s_nada:\n\tEnd\n\n%s_atras:\n"
            % (200 * max(tope_de(clave), 5), nombre, nombre) + rebote(nombre))
        barco("pirata_mar", "SPRITE_OP_NAVE_MARINA" if clave in oceano.LLENAS else ("SPRITE_OP_NAVE_PIRATA", "SPRITE_OP_NAVE_NEGRA")[ORDEN.index(clave) % 2], nombre, x, z,
              DERECHA, bandera)
        raya(nombre, x - 4, z - 2, 9, 6)
    return coords


# lo que dicen los barcos de alta mar (uno por isla)
FRASES_DE_MAR = {
    "naufrago": [["Náufrago: ¡Un barco! ¡Por fin!", "Toma, lo guardaba por si acaso."],
                 ["Náufrago: Tres semanas comiendo", "cocos. Quédate esto, anda."],
                 ["Náufrago: Mi barca se fue sin mí.", "Esto flotaba por aquí. Es tuyo."]],
    "pesca": [["Pescador: ¡Buena mar, capitán!", "Hoy pican hasta los botines."],
              ["Pescador: Las patrullas cierran", "los pasos entre los arrecifes."],
              ["Pescador: Cada bandera que ganas", "abre un trozo más de mar."],
              ["Pescador: ¿Ves roca roja? Por ahí", "no pasa ni una sardina."],
              ["Pescador: Si buscas pelea, hay", "piratas rondando cada isla."]],
    "suministros": [["Mercante: ¡Agua dulce y naranjas!", "Tu banda queda como nueva."],
                    ["Mercante: Vendas, sopa y cama.", "¡A la mar otra vez!"]],
}


def flag_de_duelo(clave, quien):
    """La bandera que queda al vencer a alguien (de esta isla o, si no, de sus interiores)."""
    for m in [MAPAS[clave]] + list(MAPAS.values()):
        if quien in m.get("combates", {}):
            return m["combates"][quien][2]
    raise KeyError(quien)


def escribir(destino, clave, m):
    base = os.path.join(destino, "files", "fielddata")
    g, c, t = m["guion"], m["constantes"], m["textos"]
    ident = g.split("_", 3)[-1]
    mensajes, fuente, objetos, fondos, defs, nombres = [], [], [], [], [], []
    numero_de_jefe = {q: k for q, k in NUMERO_DE_JEFE.items() if (clave, q) not in VUELVE}

    def mensaje(lineas):
        mensajes.append({"id": "%s_%05d" % (t, len(mensajes)), "en_US": paginas(lineas)})
        return "%s_%05d" % (t, len(mensajes) - 1)

    def nuevo():
        nombres.append("scr_seq_%s_%03d" % (ident, len(nombres)))
        return nombres[-1]

    def guion(lineas, persona, cura=False, mas=""):
        nombre = nuevo()
        fuente.append("%s:\n\tPlaySE SEQ_SE_DP_SELECT\n\tLockAll\n%s\tNPCMsg %s\n\tWaitButton\n\tCloseMsg\n%s"
                      "%s" % (nombre, "\tFacePlayer\n" if persona else "", mensaje(lineas), mas,
                              "\tHealParty\n\tPlayFanfare SEQ_ME_ASA\n\tWaitFanfare\n" + turnos(nombre, "") if cura
                              else "\tReleaseAll\n\tEnd\n"))
        return len(nombres) - 1

    def turnos(nombre, voz, nadie=None):
        """Si alguien espera a bordo, ofrece cambiarlo por uno de la banda (relevo.py). Acaba el guion."""
        di = "\tNPCMsg %s\n\tWaitButton\n\tCloseMsg\n"
        fin = "\tReleaseAll\n\tEnd\n"
        pregunta = ("\tNPCMsg %s\n\tYesNo VAR_SPECIAL_RESULT\n\tCloseMsg\n\tCompare VAR_SPECIAL_RESULT, 1\n"
                    "\tGoToIfEq %s\n")
        return ("\tSetVar VAR_SPECIAL_x8004, 0\n\tOpRelevo 0, 0, VAR_SPECIAL_RESULT\n"
                "\tCompare VAR_SPECIAL_RESULT, 0\n\tGoToIfEq %s_nadie\n" % nombre
                + pregunta % (mensaje([voz + "Hay gente esperando a bordo.", "¿Hacemos un relevo en la banda?"]),
                              nombre + "_nada")
                + "%s_otro:\n\tOpRelevo 0, VAR_SPECIAL_x8004, VAR_SPECIAL_RESULT\n"
                  "\tCompare VAR_SPECIAL_RESULT, 0\n\tGoToIfEq %s_nada\n" % (nombre, nombre)
                + pregunta % (mensaje(["¿Entra {STRVAR_1 1, 0, 0}?"]), nombre + "_no")
                + di % mensaje([voz + "¿Quién se queda a bordo?"])
                + "\tFadeScreen 6, 1, 0, RGB_BLACK\n\tWaitFade\n\tPartySelectUI\n"
                  "\tGetPartySelection VAR_SPECIAL_x8001\n\tRestoreOverworld\n\tFadeScreen 6, 1, 1, RGB_BLACK\n\tWaitFade\n"
                  "\tCompare VAR_SPECIAL_x8001, 255\n\tGoToIfEq %s_nada\n\tOpRelevo 1, VAR_SPECIAL_x8001, VAR_SPECIAL_RESULT\n"
                  "\tCompare VAR_SPECIAL_RESULT, 2\n\tGoToIfEq %s_capitan\n" % (nombre, nombre)
                + di % mensaje([voz + "¡Hecho! Banda renovada."]) + fin
                + "\n%s_capitan:\n" % nombre + di % mensaje([voz + "¡El capitán no se queda!"]) + fin
                + "\n%s_no:\n\tAddVar VAR_SPECIAL_x8004, 1\n\tGoTo %s_otro\n" % (nombre, nombre)
                + "\n%s_nadie:\n" % nombre + (di % mensaje(nadie) if nadie else "")
                + "%s_nada:\n" % nombre + fin)

    def relevo(lineas):
        """El vigía del barco: con gente esperando, hace los relevos; si no, dice lo de siempre."""
        nombre = nuevo()
        fuente.append("%s:\n\tPlaySE SEQ_SE_DP_SELECT\n\tLockAll\n\tFacePlayer\n" % nombre
                      + turnos(nombre, "Usopp: ", lineas))
        return len(nombres) - 1

    def regalo(lineas, objeto, antes, despues):
        """La primera vez entrega un objeto; después dice lo de siempre."""
        nombre = nuevo()
        di = "\tNPCMsg %s\n\tWaitButton\n\tCloseMsg\n"
        fin = "\tReleaseAll\n\tEnd\n"
        fuente.append(
            "%s:\n\tPlaySE SEQ_SE_DP_SELECT\n\tLockAll\n\tFacePlayer\n\tHasItem %s, 1, VAR_SPECIAL_RESULT\n"
            "\tCompare VAR_SPECIAL_RESULT, 1\n\tGoToIfEq %s_ya\n" % (nombre, objeto, nombre)
            + di % mensaje(antes)
            + "\tGiveItem %s, 1, VAR_SPECIAL_RESULT\n\tPlayFanfare SEQ_ME_ITEM\n" % objeto
            + "\tNPCMsg %s\n\tWaitFanfare\n\tWaitButton\n\tCloseMsg\n" % mensaje(["¡Recibes la PULSERA!"])
            + di % mensaje(despues) + fin
            + "\n%s_ya:\n" % nombre + di % mensaje(lineas) + fin)
        return len(nombres) - 1

    def premio(jefe):
        """La bandera pirata del jefe: la medalla, con su fanfarria y su aviso."""
        if jefe not in numero_de_jefe:
            return ""
        k = numero_de_jefe[jefe]
        return ("\t%s\n\tPlayFanfare SEQ_ME_BADGE\n\tNPCMsg %s\n\tWaitFanfare\n\tWaitButton\n\tCloseMsg\n"
                % (("GiveBadge %d" % k if k < banderas.MEDALLAS else "SetFlag %s" % banderas.flag_de(k))
                   + "\n\tSetFlag %s" % bandera_de_paso(k),
                   mensaje(["¡Has ganado la bandera pirata", "%s! (%d de %d)" % (("del " + banderas.NOMBRES[k][3:]) if banderas.NOMBRES[k].startswith("el ")
                                                       else "de " + banderas.NOMBRES[k], k + 1, len(banderas.NOMBRES)),
                               "La banda ya puede llegar", "al nivel %d." % banderas.TOPES[k + 1]])))

    def recuerdo(jefe):
        """Con la bandera en la mano, un recuerdo en sepia (recuerdos.py)."""
        if jefe not in numero_de_jefe:
            return ""
        return ("\tFadeScreen 6, 1, 0, RGB_WHITE\n\tWaitFade\n\tOpRecuerdo %d\n\tRestoreOverworld\n"
                "\tResetBGM\n\tFadeScreen 6, 1, 1, RGB_WHITE\n\tWaitFade\n" % numero_de_jefe[jefe])

    def segunda(nombre, nivel, especie, lineas):
        """El jefe que se guarda una segunda forma: tras ganarle, otro combate (con la banda curada)."""
        return ("\tNPCMsg %s\n\tWaitButton\n\tCloseMsg\n\tHealParty\n" % mensaje(lineas)
                + duelos.pelea(especie, nivel - 3, jefe=True)                      # llega ya cansado
                + "\tCheckBattleWon VAR_SPECIAL_RESULT\n\tCompare VAR_SPECIAL_RESULT, 0\n\tGoToIfEq %s_pierde\n" % nombre
                + "\tGetStaticEncounterOutcome VAR_SPECIAL_RESULT\n\tCompare VAR_SPECIAL_RESULT, 5\n\tGoToIfEq %s_fin\n" % nombre)

    def combate(especie, nivel, bandera, antes, gana, pierde, vencido=None, une=None, jefe=None, fase=None,
                huye=None, requiere=None):
        """Hablar con un jefe abre el combate; al vencerlo ya solo tiene una frase."""
        nombre = nuevo()
        di = "\tNPCMsg %s\n\tWaitButton\n\tCloseMsg\n"
        fin = "\tReleaseAll\n\tEnd\n"
        fuente.append(
            "%s:\n\tPlaySE SEQ_SE_DP_SELECT\n\tLockAll\n\tFacePlayer\n\tGoToIfSet %s, %s_vencido\n" % (nombre, bandera, nombre)
            + (_sin_bandera(requiere[0], nombre + "_aun") if requiere else "")
            + ("\tPlayBGM SEQ_GS_EYE_ROCKET\n" if jefe in numero_de_jefe else "")       # el tema de la amenaza
            + di % mensaje(antes)
            + duelos.pelea(especie, nivel, jefe in numero_de_jefe, jefe)
            + "\tCheckBattleWon VAR_SPECIAL_RESULT\n\tCompare VAR_SPECIAL_RESULT, 0\n\tGoToIfEq %s_pierde\n" % nombre
            + "\tGetStaticEncounterOutcome VAR_SPECIAL_RESULT\n\tCompare VAR_SPECIAL_RESULT, 5\n\tGoToIfEq %s_fin\n" % nombre
            + "".join(segunda(nombre, nivel, *f) for f in ([fase] if isinstance(fase, tuple) else fase or []))
            + "\tSetFlag %s\n\tHealParty\n" % bandera + di % mensaje(gana) + premio(jefe)
            + ("\tHidePerson obj_%s_%s\n" % (ident, huye) if huye else "")
            + (se_une(*une, nombre) if une else "")
            + recuerdo(jefe)
            + "%s_fin:\n" % nombre + fin
            + "\n%s_pierde:\n\tHealParty\n" % nombre + di % mensaje(pierde) + fin
            + "\n%s_vencido:\n" % nombre + di % mensaje(vencido or gana)
            + (fin if huye or not jefe else refugio.Guiones(puertos).revancha(nombre, especie, nombre + "_pierde"))
            + ("\n%s_aun:\n" % nombre + di % mensaje(requiere[1]) + fin if requiere else ""))
        return len(nombres) - 1

    presentes = [g[0] for g in m["gente"]]
    # el juego carga a la vez todos los muñecos distintos del mapa: con 32 se cuelga, con 28 va bien
    assert len({MUNECO[q] for q in presentes}) <= 28, (clave, "demasiados muñecos distintos")
    se_van = {nuevo_: m_["combates"][jefe][2] for m_ in MAPAS.values() for jefe, (nuevo_, *_r) in UNE.items()
              if jefe in m_.get("combates", {})}

    def se_une(quien, especie, nivel, nombre_, etiqueta):
        """El nuevo tripulante entra en el equipo y su muñeco deja el mapa. Con la banda llena espera
        en el barco."""
        return ("\tGetPartyCount VAR_TEMP_x4001\n\tCompare VAR_TEMP_x4001, 6\n\tGoToIfLt %s_cabe\n"
                "\tNPCMsg %s\n\tWaitButton\n\tCloseMsg\n%s_cabe:\n"
                % (etiqueta, mensaje(["Vais seis: %s esperará en" % nombre_, "el barco. Usopp hace el relevo."]), etiqueta)
                + "\tGiveMon SPECIES_%s, %d, 0, 0, 0, VAR_SPECIAL_RESULT\n\tPlayFanfare SEQ_ME_POKEGET\n" % (especie, nivel)
                + "\tNPCMsg %s\n\tWaitFanfare\n\tWaitButton\n\tCloseMsg\n" % mensaje(["¡%s se une a la banda!" % nombre_])
                + ("\tHidePerson obj_%s_%s\n" % (ident, quien) if quien in presentes else ""))

    puertos = puerto.Guiones(nuevo, fuente, mensaje, ident, lambda q: flag_de_duelo(clave, q))
    cofres = {(x, z): (cual == "secreto", *r) for cual, x, z, *r in puerto.COFRES.get(clave, ())}
    misiones = {q[1]: q for q in puerto.MISIONES if q[0] == clave}

    paseantes = []

    def del_puerto(quien, x, z, lineas, ficha):
        """Tendero, cofre o misión: escribe su guion y da su número (None si no es nada de eso)."""
        cura = quien in m.get("cura", ())
        if (x, z) in cofres and quien in puerto.MUNECOS:
            azul, flag, objeto, cuantos = cofres[x, z]
            puertos.cofre(ficha, flag, objeto, cuantos, azul)
        elif TIENDAS.get(clave) == quien:
            puertos.tienda(sorted(TIENDAS).index(clave))
        elif quien == "fichaje":
            if not paseantes:
                paseantes.append(refugio.Guiones(puertos).paseante())
            return nombres.index(paseantes[0])
        elif (clave, quien) == (refugio.ISLA, refugio.JUEZ):
            refugio.Guiones(puertos).juez()
        elif quien in misiones:
            puertos.mision(misiones[quien], cura)
        elif (clave, quien) in puerto.DESTINOS:
            puertos.destino(puerto.DESTINOS[clave, quien], lineas, cura)
        else:
            return None
        return len(nombres) - 1

    for k, (quien, x, z, mira, mov, lineas) in enumerate(m["gente"]):
        otro = sum(q == quien for q in presentes[:k])           # dos iguales en el mapa: el segundo lleva número
        ficha = "obj_%s_%s" % (ident, quien) + ("_n%d" % (otro + 1) if otro else "")
        duelo = m.get("combates", {}).get(quien)
        if duelo and quien in numero_de_jefe:          # cada jefe, al nivel tope de su isla
            duelo = (duelo[0], banderas.TOPES[numero_de_jefe[quien]]) + tuple(duelo[2:])
        huye = quien if quien in m.get("huyen", ()) else None      # sale del mapa al perder
        suyo = del_puerto(quien, x, z, lineas, ficha) if not otro or quien in puerto.MUNECOS or quien == "fichaje" else None
        n = (suyo if suyo is not None
             else combate(*duelo, une=UNE.get(quien), jefe=quien, fase=m.get("fases", {}).get(quien), huye=huye,
                     requiere=m.get("requiere", {}).get(quien)) if duelo
             else regalo(lineas, *m["regala"][quien]) if quien in m.get("regala", ())
             else relevo(lineas) if quien.startswith("usopp_")          # desde Alabasta, en cada isla
             else guion(lineas, not quien.startswith("barco_"), quien in m.get("cura", ()),
                        puertos.di(puerto.DESCANSA) if quien == puerto.CURAN.get(clave) else ""))
        anda, ancho, largo = con_vida(clave, quien, mov, x, z)
        if TIENDAS.get(clave) == quien or quien in m.get("cura", ()):      # quien vende y quien cura no se pasean
            anda, ancho, largo = mov, 0, 0
        objetos.append({"id": ficha, "spriteId": MUNECO[quien], "movement": anda, "type": 0,
                        "eventFlag": cofres[x, z][1] if (x, z) in cofres and quien in puerto.MUNECOS else duelo[2] if huye else se_van.get(quien, "FLAG_NOTHING"), "scriptId": "_EV_scr_seq_%s_%03d + 1" % (ident, n),
                        "facingDirection": mira, "param0": 0, "param1": 0, "param2": refugio.MARCA if quien == "fichaje" else 0,
                        "xRange": ancho, "yRange": largo, "x": x, "z": z, "y": 0})
        defs.append("#define %s %d" % (ficha, k))
    for orden, (x, z, lineas) in enumerate(m["carteles"]):
        if orden == 0 and clave in JEFE_DE_ISLA:       # el cartel del puerto avisa del tope
            lineas = list(lineas) + ["Nivel máximo de la banda", "en esta isla: %d." % banderas.TOPES[JEFE_DE_ISLA[clave]]]
        n = guion(lineas, False, mas=puertos.recompensa() if orden == 0 and clave in puerto.SITIOS else "")
        fondos.append({"scriptId": "_EV_scr_seq_%s_%03d + 1" % (ident, n), "type": 0, "x": x, "z": z, "y": 0, "dir": 4})

    coords = mar_abierto(clave, objetos, fondos, defs, fuente, nuevo, mensaje, ident, di_y_cura=guion)

    total = len(nombres)
    with open(os.path.join(base, "script", "scr_seq", g + ".s"), "w") as f:
        f.write('#include "constants/scrcmd.h"\n#include "fielddata/script/scr_seq/%s.h"\n'
                '#include "msgdata/msg/%s.h"\n#include "macros/script.inc"\n\n' % (c, t))
        f.write("".join("\tScrDef %s\n" % n for n in nombres) + "\tScrDefEnd\n\n" + "\n".join(fuente))
    guarda = "SCR_SEQ_%s_H_" % ident
    with open(os.path.join(base, "script", "scr_seq", c + ".h"), "w") as f:
        f.write("#ifndef %s\n#define %s\n\n" % (guarda, guarda))
        f.write("".join("#define _EV_scr_seq_%s_%03d %d\n" % (ident, n, n) for n in range(total)))
        f.write("\n" + "\n".join(defs) + "\n\n#endif\n")

    ruta = os.path.join(destino, "files", "msgdata", "msg", t + ".json")
    with open(ruta) as f:
        d = json.load(f)
    d["messages"] = mensajes
    with open(ruta, "w") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)

    eventos = {"header": "fielddata/script/scr_seq/%s.h" % c, "bgs": fondos, "objects": objetos,
               "warps": [{"x": x, "z": z, "header": h, "anchor": a, "y": 0} for (x, z), h, a in m["puertas"]],
               "coords": coords}
    with open(os.path.join(base, "eventdata", "zone_event", m["eventos"] + ".json"), "w") as f:
        json.dump(eventos, f, indent=1)


def si_no(destino):
    """El «sí / no» de las preguntas, en español."""
    p = os.path.join(destino, "files", "msgdata", "msg", "msg_0191.json")
    with open(p) as f:
        d = json.load(f)
    for m in d["messages"]:
        if m["id"] in ("msg_0191_00042", "msg_0191_00043"):
            m["en_US"] = "SÍ" if m["id"].endswith("42") else "NO"
    with open(p, "w") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)


def objetos_en_espanol(destino):
    """Los nombres de lo que regalan los náufragos."""
    nombres = {"Potion": "Poción", "Super Potion": "Superpoción", "Hyper Potion": "Hiperpoción",
               "Potions": "Pociones", "Super Potions": "Superpociones", "Hyper Potions": "Hiperpociones"}
    d = os.path.join(destino, "files", "msgdata", "msg")
    for f in ("msg_0222.json", "msg_0223.json"):
        p = os.path.join(d, f)
        with open(p) as g:
            s = g.read()
        for a, b in nombres.items():
            s = s.replace('"%s"' % a, '"%s"' % b)
        with open(p, "w") as g:
            g.write(s)


def nombre_de_mapa(destino, viejo, nuevo):
    d = os.path.join(destino, "files", "msgdata", "msg")
    for f in os.listdir(d):
        if f.startswith("msg_0279") and f.endswith(".json"):
            p = os.path.join(d, f)
            s = open(p).read().replace('"%s"' % viejo, '"%s"' % nuevo)
            open(p, "w").write(s)


def cambiar_zona(destino, mapa, zona):
    """Le da al mapa otro nombre de zona (cuando el suyo ya se ha usado para otra isla)."""
    ruta = os.path.join(destino, "src", "data", "map_headers.h")
    s = open(ruta).read()
    i = s.index("[%s] = {" % mapa)
    j = s.index("}", i)
    bloque = s[i:j]
    a = bloque.index(".mapsec = ")
    b = bloque.index(",", a)
    open(ruta, "w").write(s[:i] + bloque[:a] + ".mapsec = " + zona + bloque[b:] + s[j:])


# mapas de Kanto que pasan a ser de la Grand Line -> (mapa que le sirve de molde, campos que se quedan)
PROPIOS = ("wildEncounterBank", "scriptsBank", "scriptHeaderBank", "msgBank", "eventsBank", "mapsec")
VESTIDOS = {
    "MAP_PALLET": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),       # el exterior, con su matriz
    "MAP_PALLET_TOWN_REDS_HOUSE_1F": ("MAP_CELADON_RESTAURANT", PROPIOS),
    "MAP_PALLET_TOWN_BLUES_HOUSE_1F": ("MAP_BLACKTHORN_WEST_HOUSE", PROPIOS),
    "MAP_PALLET_TOWN_REDS_HOUSE_2F": ("MAP_VERMILION_POKEMON_FAN_CLUB", PROPIOS),
    "MAP_PALLET_TOWN_BLUES_HOUSE_2F": ("MAP_NEW_BARK_SOUTHWEST_HOUSE", PROPIOS),
    "MAP_VIRIDIAN": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),     # Little Garden
    "MAP_PEWTER": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),       # Isla de Drum
    "MAP_CERULEAN": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),     # Alabasta
    "MAP_SS_AQUA_1F_SOUTHEAST_ROOMS": ("MAP_PEWTER_NORTHEAST_HOUSE",             # la clínica de Drum
                                       tuple(c for c in PROPIOS if c != "mapsec") + ("areaDataBank", "matrixId")),
    "MAP_VIRIDIAN_NORTHEAST_HOUSE": ("MAP_ECRUTEAK_DANCE_THEATER", PROPIOS),
    "MAP_VIRIDIAN_TRAINER_HOUSE_1F": ("MAP_GOLDENROD_NAME_RATER_HOUSE", PROPIOS),
    "MAP_VERMILION": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),    # Jaya
    "MAP_VERMILION_CENTRAL_HOUSE": ("MAP_CELADON_RESTAURANT", PROPIOS),
    "MAP_VERMILION_SOUTH_HOUSE": ("MAP_ECRUTEAK_DANCE_THEATER", PROPIOS),
    "MAP_VERMILION_FISHING_DUDE_HOUSE": ("MAP_BLACKTHORN_WEST_HOUSE", PROPIOS),
    "MAP_LAVENDER_SOUTHWEST_HOUSE": ("MAP_NEW_BARK_SOUTHWEST_HOUSE", PROPIOS),
    "MAP_LAVENDER": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),     # Skypiea
    "MAP_LAVENDER_HOUSE_OF_MEMORIES": ("MAP_NEW_BARK_SOUTHWEST_HOUSE", PROPIOS),
    "MAP_LAVENDER_VOLUNTEER_POKEMON_HOUSE": ("MAP_AZALEA_CHARCOAL_KILN",        # la choza: leña y tablas
                                             PROPIOS),
    "MAP_LAVENDER_NAME_RATER": ("MAP_BELL_TOWER_ROOF", PROPIOS),
    "MAP_FUCHSIA": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),      # Bastión Cormorán
    "MAP_FUCHSIA_SAFARI_ZONE_WARDEN_HOUSE": ("MAP_SS_AQUA_CAPTAIN_ROOM", PROPIOS),
    "MAP_SAFFRON_MR_PSYCHIC_HOUSE": ("MAP_TEAM_ROCKET_HEADQUARTERS_B2F", PROPIOS),
    "MAP_FUCHSIA_SOUTHWEST_HOUSE": ("MAP_AZALEA_CHARCOAL_KILN", PROPIOS),
    "MAP_FUCHSIA_POKEMART": ("MAP_GOLDENROD_TUNNEL_WAREHOUSE", PROPIOS),
    "MAP_FUCHSIA_GYM": ("MAP_OLIVINE_CAFE", PROPIOS),
    "MAP_FUCHSIA_PAL_PARK_ENTRANCE": ("MAP_SS_AQUA_1F_NORTHWEST_ROOMS", PROPIOS),
    "MAP_SAFFRON_COPYCAT_HOUSE_1F": ("MAP_SS_AQUA_1F_NORTHEAST_ROOMS", PROPIOS),
    "MAP_CELADON": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),      # Praderas del Anillo
    "MAP_CELADON_CONDOMINIUMS_1F": ("MAP_AZALEA_CHARCOAL_KILN", PROPIOS),
    "MAP_CELADON_CONDOMINIUMS_2F": ("MAP_CELADON_RESTAURANT", PROPIOS),
    "MAP_CELADON_CONDOMINIUMS_3F": ("MAP_SS_AQUA_CAPTAIN_ROOM", PROPIOS),
    "MAP_SAFFRON": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),      # Isla Duermevela
    "MAP_SAFFRON_POKEMART": ("MAP_CELADON_RESTAURANT", PROPIOS),
    "MAP_SAFFRON_COPYCAT_HOUSE_2F": ("MAP_AZALEA_CHARCOAL_KILN", PROPIOS),
    "MAP_SAFFRON_SILPH_CO_HQ": ("MAP_DRAGONS_DEN_SHRINE", PROPIOS),
    "MAP_INDIGO_PLATEAU": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),   # Cala del Temporal
    "MAP_CERULEAN_NORTH_HOUSE": ("MAP_SS_AQUA_CAPTAIN_ROOM", PROPIOS),
    "MAP_CERULEAN_WEST_HOUSE": ("MAP_UNION_CAVE_1F", PROPIOS),
    "MAP_CINNABAR_ISLAND": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),   # Puerto Azud
    "MAP_VERMILION_POKEMART": ("MAP_SS_AQUA_CAPTAIN_ROOM", PROPIOS),
    "MAP_CERULEAN_POKEMART": ("MAP_AZALEA_CHARCOAL_KILN", PROPIOS),
    "MAP_LAVENDER_POKEMART": ("MAP_OLIVINE_CAFE", PROPIOS),
    "MAP_ROUTE_5": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),     # Cabo Sentencia
    "MAP_VIRIDIAN_POKEMART": ("MAP_ECRUTEAK_DANCE_THEATER", PROPIOS),
    "MAP_PEWTER_POKEMART": ("MAP_GOLDENROD_TUNNEL_WAREHOUSE", PROPIOS),
    "MAP_CERULEAN_BIKE_MANIAC_HOUSE": ("MAP_SS_AQUA_CAPTAIN_ROOM", PROPIOS),
    "MAP_ROUTE_1": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),     # Isla Carámbano
    "MAP_PEWTER_GYM": ("MAP_MAHOGANY_GYM_ROOM_2", PROPIOS),
    "MAP_CERULEAN_GYM": ("MAP_ECRUTEAK_DANCE_THEATER", PROPIOS),
    "MAP_PALLET_TOWN_OAKS_LAB": ("MAP_SS_AQUA_CAPTAIN_ROOM", PROPIOS),
    "MAP_ROUTE_2": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),     # Isla Penumbra
    "MAP_SAFFRON_GYM": ("MAP_NEW_BARK_ELMS_LAB_1F", PROPIOS),
    "MAP_VIRIDIAN_ROUTE_1_GATEHOUSE": ("MAP_ECRUTEAK_DANCE_THEATER", PROPIOS),
    "MAP_PEWTER_MUSEUM_OF_SCIENCE": ("MAP_DRAGONS_DEN_SHRINE", PROPIOS),
    "MAP_CELADON_GYM": ("MAP_BELL_TOWER_ROOF", PROPIOS),
    "MAP_ROUTE_3": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),     # Balneario Coral
    "MAP_ROUTE_16_HOUSE": ("MAP_VIOLET_POKECENTER_1F", PROPIOS),
    "MAP_ROUTE_2_HOUSE": ("MAP_NEW_BARK_ELMS_LAB_1F", PROPIOS),
    "MAP_ROUTE_28_HOUSE": ("MAP_ECRUTEAK_DANCE_THEATER", PROPIOS),
    "MAP_ROUTE_5_HOUSE": ("MAP_BELL_TOWER_ROOF", PROPIOS),
    "MAP_ROUTE_4": ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId")),     # Manglares Pompa
    "MAP_ROUTE_25_SEA_COTTAGE": ("MAP_CELADON_RESTAURANT", PROPIOS),
    "MAP_CELADON_DEPARTMENT_STORE_1F": ("MAP_ECRUTEAK_DANCE_THEATER", PROPIOS),
    "MAP_CELADON_DEPARTMENT_STORE_2F": ("MAP_NEW_BARK_ELMS_LAB_1F", PROPIOS),
    "MAP_ROUTE_12_FISHING_BROTHER_HOUSE": ("MAP_VIOLET_POKECENTER_1F", PROPIOS),
}

for _a in arcos.LISTA:
    VESTIDOS[_a.hueco["mapa"]] = ("MAP_NEW_BARK", PROPIOS + ("areaDataBank", "matrixId"))
    VESTIDOS.update({d["hueco"]["mapa"]: (arcos.MOLDES[d["molde"]][0], PROPIOS) for d in _a.interiores.values()})

ROTULO_DE_CUEVA = {"MAP_CERULEAN_WEST_HOUSE": "MAPSEC_INDIGO_PLATEAU",
                   "MAP_SAFFRON_SILPH_CO_HQ": "MAPSEC_SAFFRON_CITY"}


def vestir_mapas(destino):
    """Copia la cabecera del molde (tipo de mapa, cámara, música...) a cada mapa reutilizado."""
    ruta = os.path.join(destino, "src", "data", "map_headers.h")
    s = open(ruta).read()

    def bloque(mapa):
        i = s.index("[%s] = {" % mapa)
        i = s.index("{", i) + 1
        return i, s.index("}", i)

    def campos(mapa):
        i, j = bloque(mapa)
        return dict(re.findall(r"\.(\w+) = ([^,\n]+),", s[i:j]))

    exteriores = [a.hueco["mapa"] for a in arcos.LISTA]
    for mapa, (molde, propios) in VESTIDOS.items():
        nuevo, viejo = campos(molde), campos(mapa)
        nuevo.update({k: viejo[k] for k in propios if k in viejo})
        if mapa not in ("MAP_PALLET", "MAP_VIRIDIAN", "MAP_PEWTER", "MAP_CERULEAN", "MAP_VERMILION",
                        "MAP_LAVENDER", "MAP_FUCHSIA", "MAP_CELADON", "MAP_SAFFRON",
                        "MAP_INDIGO_PLATEAU", "MAP_CINNABAR_ISLAND", "MAP_ROUTE_5", "MAP_ROUTE_1",
                        "MAP_ROUTE_2", "MAP_ROUTE_3", "MAP_ROUTE_4", *exteriores) and "mapsec" in propios:
            nuevo["mapsec"] = "MAPSEC_PALLET_TOWN"
        if mapa in ROTULO_DE_CUEVA:                  # las cuevas anuncian el sitio al entrar: el suyo
            nuevo["mapsec"] = ROTULO_DE_CUEVA[mapa]
        i, j = bloque(mapa)
        s = s[:i] + "".join("\n        .%s = %s," % kv for kv in nuevo.items()) + "\n    " + s[j:]
    open(ruta, "w").write(s)


def banderas_propias(destino):
    """Las banderas libres del juego se han acabado: FLAG_OP_nnn usa el tramo de entrenadores (que aquí
    no hay: todos los combates son de guion)."""
    ruta = os.path.join(destino, "include", "constants", "flags.h")
    s = open(ruta).read()
    if "FLAG_OP_000" not in s:
        bloque = "".join("#define FLAG_OP_%03d (TRAINER_FLAG_BASE + 0x1B0 + %d)\n" % (k, k) for k in range(256))
        bloque += "".join("#define FLAG_OP_%03d (TRAINER_FLAG_BASE + %d)\n" % (256 + k, k) for k in range(432))
        marca = "#define FLAG_TRAINER(tr)  (TRAINER_FLAG_BASE + (tr))\n"
        assert marca in s
        open(ruta, "w").write(s.replace(marca, marca + "\n// One-Piecemon\n" + bloque))


def main(destino):
    import recuerdos
    assert len(recuerdos.RECUERDOS) >= len(JEFES), "a algún jefe le falta su recuerdo"
    con_duelo = {q for m in MAPAS.values() for q in m.get("combates", {})}
    assert all(q in con_duelo for q, _, _ in JEFES), "jefes sin combate: %s" % [q for q, _, _ in JEFES if q not in con_duelo]
    banderas_propias(destino)
    puerto.preparar(destino)
    for clave, m in MAPAS.items():
        escribir(destino, clave, m)
        print("gente de %-8s %2d personas, %d carteles" % (clave, len(m["gente"]), len(m["carteles"])))
    duelos.escribir_lista(destino)
    puerto.instalar(destino)
    nombre_de_mapa(destino, "New Bark Town", "Villa Foosha")
    nombre_de_mapa(destino, "Cherrygrove City", "Barco de Alvida")
    nombre_de_mapa(destino, "Violet City", "Shells Town")
    nombre_de_mapa(destino, "Olivine City", "Shells Town")
    nombre_de_mapa(destino, "Azalea Town", "Orange Town")
    nombre_de_mapa(destino, "Ecruteak City", "Villa Syrup")
    nombre_de_mapa(destino, "Mahogany Town", "Cucharón Dorado")
    nombre_de_mapa(destino, "Cianwood City", "Isla Conomi")
    nombre_de_mapa(destino, "Goldenrod City", "Loguetown")
    cambiar_zona(destino, "MAP_OLIVINE", "MAPSEC_LAKE_OF_RAGE")
    vestir_mapas(destino)
    nombre_de_mapa(destino, "Pallet Town", "Whiskey Peak")
    nombre_de_mapa(destino, "Viridian City", "Little Garden")
    nombre_de_mapa(destino, "Pewter City", "Isla de Drum")
    nombre_de_mapa(destino, "Cerulean City", "Alabasta")
    for mapa in ("MAP_SAFFRON_FIGHTING_DOJO", "MAP_CERULEAN_EAST_HOUSE", "MAP_CELADON_GAME_CORNER",
                 "MAP_BATTLE_FRONTIER_BATTLE_CASTLE"):
        cambiar_zona(destino, mapa, "MAPSEC_CERULEAN_CITY")
    nombre_de_mapa(destino, "Vermilion City", "Jaya")
    for mapa in ("MAP_VERMILION_CENTRAL_HOUSE", "MAP_VERMILION_SOUTH_HOUSE", "MAP_VERMILION_FISHING_DUDE_HOUSE",
                 "MAP_LAVENDER_SOUTHWEST_HOUSE"):
        cambiar_zona(destino, mapa, "MAPSEC_VERMILION_CITY")
    nombre_de_mapa(destino, "Lavender Town", "Skypiea")
    for mapa in ("MAP_LAVENDER_HOUSE_OF_MEMORIES", "MAP_LAVENDER_VOLUNTEER_POKEMON_HOUSE", "MAP_LAVENDER_NAME_RATER"):
        cambiar_zona(destino, mapa, "MAPSEC_LAVENDER_TOWN")
    nombre_de_mapa(destino, "Fuchsia City", "Bastión Cormorán")
    for mapa in ("MAP_FUCHSIA_SAFARI_ZONE_WARDEN_HOUSE", "MAP_SAFFRON_MR_PSYCHIC_HOUSE", "MAP_FUCHSIA_SOUTHWEST_HOUSE",
                 "MAP_FUCHSIA_POKEMART", "MAP_FUCHSIA_GYM", "MAP_FUCHSIA_PAL_PARK_ENTRANCE",
                 "MAP_SAFFRON_COPYCAT_HOUSE_1F"):
        cambiar_zona(destino, mapa, "MAPSEC_FUCHSIA_CITY")
    nombre_de_mapa(destino, "Celadon City", "Praderas Anillo")
    for mapa in ("MAP_CELADON_CONDOMINIUMS_1F", "MAP_CELADON_CONDOMINIUMS_2F", "MAP_CELADON_CONDOMINIUMS_3F"):
        cambiar_zona(destino, mapa, "MAPSEC_CELADON_CITY")
    nombre_de_mapa(destino, "Saffron City", "Isla Duermevela")
    nombre_de_mapa(destino, "Indigo Plateau", "Cala del Temporal")
    for mapa in ("MAP_SAFFRON_POKEMART", "MAP_SAFFRON_COPYCAT_HOUSE_2F", "MAP_SAFFRON_SILPH_CO_HQ"):
        cambiar_zona(destino, mapa, "MAPSEC_SAFFRON_CITY")
    nombre_de_mapa(destino, "Cinnabar Island", "Puerto Azud")
    for mapa in ("MAP_VERMILION_POKEMART", "MAP_CERULEAN_POKEMART", "MAP_LAVENDER_POKEMART"):
        cambiar_zona(destino, mapa, "MAPSEC_CINNABAR_ISLAND")
    nombre_de_mapa(destino, "Route 5", "Cabo Sentencia")
    for mapa in ("MAP_VIRIDIAN_POKEMART", "MAP_PEWTER_POKEMART", "MAP_CERULEAN_BIKE_MANIAC_HOUSE"):
        cambiar_zona(destino, mapa, "MAPSEC_ROUTE_5")
    nombre_de_mapa(destino, "Route 1", "Isla Carámbano")
    for mapa in ("MAP_PEWTER_GYM", "MAP_CERULEAN_GYM", "MAP_PALLET_TOWN_OAKS_LAB"):
        cambiar_zona(destino, mapa, "MAPSEC_ROUTE_1")
    nombre_de_mapa(destino, "Route 2", "Isla Penumbra")
    for mapa in ("MAP_SAFFRON_GYM", "MAP_VIRIDIAN_ROUTE_1_GATEHOUSE", "MAP_PEWTER_MUSEUM_OF_SCIENCE",
                 "MAP_CELADON_GYM"):
        cambiar_zona(destino, mapa, "MAPSEC_ROUTE_2")
    nombre_de_mapa(destino, "Route 3", "Balneario Coral")
    for mapa in ("MAP_ROUTE_16_HOUSE", "MAP_ROUTE_2_HOUSE", "MAP_ROUTE_28_HOUSE", "MAP_ROUTE_5_HOUSE"):
        cambiar_zona(destino, mapa, "MAPSEC_ROUTE_3")
    nombre_de_mapa(destino, "Route 4", "Manglares Pompa")
    for mapa in ("MAP_ROUTE_25_SEA_COTTAGE", "MAP_CELADON_DEPARTMENT_STORE_1F", "MAP_CELADON_DEPARTMENT_STORE_2F",
                 "MAP_ROUTE_12_FISHING_BROTHER_HOUSE"):
        cambiar_zona(destino, mapa, "MAPSEC_ROUTE_4")
    for a in arcos.LISTA:
        nombre_de_mapa(destino, a.hueco["mapsec"][7:].replace("_", " ").title(), a.nombre)
        for d in a.interiores.values():
            cambiar_zona(destino, d["hueco"]["mapa"], a.hueco["mapsec"])
    nombre_de_mapa(destino, "Lake of Rage", "Monte Remolino")
    nombre_de_mapa(destino, "Blackthorn City", "Cabo del Farero")
    si_no(destino)
    objetos_en_espanol(destino)
    # sin guiones automáticos al entrar (eran los del juego original)
    for hdr, c in (("scr_seq_0615_T20_hdr", "event_T20"), ("scr_seq_0647_T23R0501_hdr", "event_T23R0501"),
                   ("scr_seq_0623_T21_hdr", "event_T21"), ("scr_seq_0630_T22_hdr", "event_T22"),
                   ("scr_seq_0692_T26R0701_hdr", "event_T26R0701"), ("scr_seq_0639_T23_hdr", "event_T23"),
                   ("scr_seq_0635_T22R0301_hdr", "event_T22R0301"), ("scr_seq_0693_T27_hdr", "event_T27"),
                   ("scr_seq_0555_T06R0301_hdr", "event_T06R0301"), ("scr_seq_0703_T28_hdr", "event_T28"),
                   ("scr_seq_0578_T07R0701_hdr", "event_T07R0701"), ("scr_seq_0648_T24_hdr", "event_T24"),
                   ("scr_seq_0656_T24R0701_hdr", "event_T24R0701"), ("scr_seq_0701_T27R0501_hdr", "event_T27R0501"), ("scr_seq_0658_T25_hdr", "event_T25"),
                   ("scr_seq_0671_T25R0901_hdr", "event_T25R0901"), ("scr_seq_0670_T25R0801_hdr", "event_T25R0801"),
                   ("scr_seq_0665_T25R0401_hdr", "event_T25R0401"),
                   ("scr_seq_0549_T06_hdr", "event_T06"), ("scr_seq_0591_T10_hdr", "event_T10"),
                   ("scr_seq_0536_T04R0101_hdr", "event_T04R0101"),
                   ("scr_seq_0588_T09_hdr", "event_T09"), ("scr_seq_0550_T06FS0101_hdr", "event_T06FS0101"),
                   ("scr_seq_0532_T04FS0101_hdr", "event_T04FS0101"), ("scr_seq_0541_T05FS0101_hdr", "event_T05FS0101"), ("scr_seq_0538_T04R0301_hdr", "event_T04R0301"), ("scr_seq_0554_T06R0101_hdr", "event_T06R0101"),
                   ("scr_seq_0556_T06R0401_hdr", "event_T06R0401"), ("scr_seq_0557_T06R0601_hdr", "event_T06R0601"),
                   ("scr_seq_0545_T05R0301_hdr", "event_T05R0301"), ("scr_seq_0684_T26_hdr", "event_T26"),
                   ("scr_seq_0714_T30_hdr", "event_T30"), ("scr_seq_0719_T30R0201_hdr", "event_T30R0201"),
                   ("scr_seq_0508_T01_hdr", "event_T01"), ("scr_seq_0509_T01R0101_hdr", "event_T01R0101"),
                   ("scr_seq_0511_T01R0201_hdr", "event_T01R0201"), ("scr_seq_0510_T01R0102_hdr", "event_T01R0102"),
                   ("scr_seq_0512_T01R0202_hdr", "event_T01R0202"), ("scr_seq_0519_T02R0201_hdr", "event_T02R0201"),
                   ("scr_seq_0520_T02R0301_hdr", "event_T02R0301"),
                   ("scr_seq_0514_T02_hdr", "event_T02"), ("scr_seq_0523_T03_hdr", "event_T03"),
                   ("scr_seq_0408_P01R0303_hdr", "event_P01R0303"), ("scr_seq_0529_T03R0201_hdr", "event_T03R0201"),
                   ("scr_seq_0530_T03R0601_hdr", "event_T03R0601"), ("scr_seq_0531_T04_hdr", "event_T04"),
                   ("scr_seq_0605_T11R0101_hdr", "event_T11R0101"), ("scr_seq_0537_T04R0201_hdr", "event_T04R0201"),
                   ("scr_seq_0579_T07SP0101_hdr", "event_T07SP0101"),
                   ("scr_seq_0347_D32R0501_hdr", "event_D32R0501"),
                   # Bastión Cormorán
                   ("scr_seq_0580_T08_hdr", "event_T08"), ("scr_seq_0581_T08FS0101_hdr", "event_T08FS0101"),
                   ("scr_seq_0582_T08GYM0101_hdr", "event_T08GYM0101"), ("scr_seq_0585_T08R0201_hdr", "event_T08R0201"),
                   ("scr_seq_0586_T08R0401_hdr", "event_T08R0401"), ("scr_seq_0587_T08R0601_hdr", "event_T08R0601"),
                   ("scr_seq_0606_T11R0501_hdr", "event_T11R0501"), ("scr_seq_0613_T11R0801_hdr", "event_T11R0801"),
                   # Cabo Sentencia
                   ("scr_seq_0424_R05_hdr", "event_R05"), ("scr_seq_0515_T02FS0101_hdr", "event_T02FS0101"),
                   ("scr_seq_0524_T03FS0101_hdr", "event_T03FS0101"), ("scr_seq_0539_T04R0401_hdr", "event_T04R0401"),
                   # Isla Carámbano
                   ("scr_seq_0413_R01_hdr", "event_R01"), ("scr_seq_0525_T03GYM0101_hdr", "event_T03GYM0101"),
                   ("scr_seq_0533_T04GYM0101_hdr", "event_T04GYM0101"), ("scr_seq_0513_T01R0301_hdr", "event_T01R0301"),
                   # Isla Penumbra
                   ("scr_seq_0414_R02_hdr", "event_R02"), ("scr_seq_0528_T03R0101_hdr", "event_T03R0101"),
                   ("scr_seq_0522_T02R0401_hdr", "event_T02R0401"), ("scr_seq_0559_T07GYM0101_hdr", "event_T07GYM0101"),
                   ("scr_seq_0602_T11GYM0101_hdr", "event_T11GYM0101"),
                   # Balneario Coral
                   ("scr_seq_0420_R03_hdr", "event_R03"), ("scr_seq_0451_R16R0101_hdr", "event_R16R0101"),
                   ("scr_seq_0416_R02R0201_hdr", "event_R02R0201"), ("scr_seq_0469_R28R0101_hdr", "event_R28R0101"),
                   ("scr_seq_0428_R05R0401_hdr", "event_R05R0401"),
                   # Manglares Pompa
                   ("scr_seq_0423_R04_hdr", "event_R04"), ("scr_seq_0462_R25R0101_hdr", "event_R25R0101"),
                   ("scr_seq_0562_T07R0101_hdr", "event_T07R0101"), ("scr_seq_0563_T07R0102_hdr", "event_T07R0102"),
                   ("scr_seq_0445_R12R0101_hdr", "event_R12R0101"),
                   # Praderas del Anillo
                   ("scr_seq_0558_T07_hdr", "event_T07"), ("scr_seq_0569_T07R0201_hdr", "event_T07R0201"),
                   ("scr_seq_0570_T07R0202_hdr", "event_T07R0202"), ("scr_seq_0571_T07R0203_hdr", "event_T07R0203"),
                   ("scr_seq_0600_T11_hdr", "event_T11"), ("scr_seq_0601_T11FS0101_hdr", "event_T11FS0101"),
                   ("scr_seq_0614_T11R0802_hdr", "event_T11R0802"), ("scr_seq_0610_T11R0701_hdr", "event_T11R0701")) + tuple(
                       (h["hdr"], "event_" + h["guion"].split("_", 3)[-1])
                       for a in arcos.LISTA for h in [a.hueco] + [d["hueco"] for d in a.interiores.values()]):
        with open(os.path.join(destino, "files", "fielddata", "script", "scr_seq", hdr + ".s"), "w") as f:
            f.write('#include "constants/scrcmd.h"\n#include "fielddata/script/scr_seq/%s.h"\n'
                    '#include "constants/init_script_types.h"\n#include "macros/script.inc"\n\n'
                    "\tInitScriptEntryEnd\n\n\tInitScriptEnd\n" % c)


if __name__ == "__main__":
    main(sys.argv[1])
