"""Textos de combate en español. En las plantillas, {a.b} es la variable de texto del juego
({STRVAR_1 a, b, 0}); el resto de códigos ({WAIT}, {PAUSE}, \\r, \\f, {YESNO 0}) se copian
del original."""
import json
import os
import re

SN = "{YESNO 0}"
FIN = "{WAIT 5}{WAIT 2}\r"
PUF = "1, {PAUSE 20}2 y{PAUSE 20}... {PAUSE 20}... {PAUSE 20}{WAIT 4}¡puf!\r"

# msg_0197: mensajes del combate
COMBATE = {
    1: "¡{1.0} gana\n{54.1} puntos de EXP!\r",
    2: "¡{1.0} gana nada menos que\n{54.1} puntos de EXP!\r",
    3: "¡{1.0} sube\nal nivel {52.1}!" + FIN,
    4: "¡{1.0} aprende\n{6.1}!" + FIN,
    5: "{1.0} quiere\naprender {6.1}.\r",
    6: "Pero {1.0} no puede saber\nmás de cuatro técnicas.\r",
    7: "¿Olvidar una técnica para\naprender {6.1}?\r",
    8: "{1.0} ha olvidado\n{6.2}.\r",
    9: "¿Dejar de aprender\n{6.1}?\r",
    10: "{1.0} no ha aprendido\n{6.1}.\r",
    11: "¿Sacar a otro compañero?" + SN,
    1215: "Relevar", 1216: "Seguir", 1217: "Sacar a otro", 1218: "Huir",
    12: "¡{1.0}\nha fallado!",
    13: "¡{1.0}\nha fallado!",
    14: "¡{1.0}\nha fallado!",
    15: "¡{1.0}\nse protege!",
    16: "¡{1.0}\nse protege!",
    27: "No afecta a\n{1.0}...",
    28: "No afecta a\n{1.0}...",
    29: "No afecta a\n{1.0}...",
    34: "¡Con las prisas, {3.0}\npierde {54.1} berries!\r",
    36: "¡{3.0} no tiene a\nnadie en pie!\r",
    37: "¡{3.0} cae derrotado!\r",
    30: "¡{1.0} ha caído!",
    31: "¡{1.0} ha caído!",
    42: "¡No se puede huir!",
    43: "¡{1.0} no puede huir!",
    44: "¡{1.0} no puede huir!",
    46: "¡Ha golpeado {50.0} veces!",
    142: "¡{13.1} de {1.0}\nya no puede subir más!",
    143: "¡{13.1} de {1.0}\nya no puede subir más!",
    145: "¡{13.1} de {1.0}\nya no puede bajar más!",
    146: "¡{13.1} de {1.0}\nya no puede bajar más!",
    150: "¡{1.0} está\nconfuso!",
    151: "¡{1.0} está\nconfuso!",
    153: "¡{1.0} ya no está\nconfuso!",
    154: "¡{1.0} ya no está\nconfuso!",
    156: "¡{1.0} se ha quedado\nconfuso!",
    157: "¡{1.0} se ha quedado\nconfuso!",
    159: "¡{1.0} ya estaba\nconfuso!",
    160: "¡{1.0} ya estaba\nconfuso!",
    181: "¡{1.0} retrocede!",
    750: "¡Sube {13.1}\nde {1.0}!",
    751: "¡Sube {13.1}\nde {1.0}!",
    753: "¡Sube mucho {13.1}\nde {1.0}!",
    754: "¡Sube mucho {13.1}\nde {1.0}!",
    762: "¡Baja {13.1}\nde {1.0}!",
    763: "¡Baja {13.1}\nde {1.0}!",
    765: "¡Baja mucho {13.1}\nde {1.0}!",
    766: "¡Baja mucho {13.1}\nde {1.0}!",
    774: "¡Golpe crítico!",
    776: "1, 2 y... ... ... ¡puf!",
    779: "No es muy eficaz...",
    780: "¡Es supereficaz!",
    781: "¡Has escapado!\r",
    784: "¡{1.0} ha huido!",
    794: "¡No se puede huir!",
    797: "¡Se ha herido a sí mismo\npor la confusión!",
    823: "¡No quedan PP de esa técnica!",
    824: "¡Pero no quedaban PP\npara la técnica!",
    836: "¡{1.0} aprende\n{6.1}!",
    837: "¡{1.0} aprende\n{6.1}!",
    915: "¿Eh?\n¡{1.0} está cambiando!",
    916: "¿Eh?\r",
    917: "¡{1.0} está cambiando!",
    918: "{WAIT 3}¡Enhorabuena! ¡{1.0}\nse ha hecho más fuerte!{WAIT 2}\r",
    919: "¿Eh? {1.0}\nha dejado de cambiar.\r",
    921: "¿Qué hará {1.0}?" + SN,
    924: "LUCHAR",
    925: "MOCHILA",
    926: "BANDA",
    927: "HUIR",
    928: "VOLVER",
    929: "VOLVER",
    930: "VOLVER",
    936: "HUIR",
    939: "¿Qué técnica quieres\nolvidar?",
    940: "Sí",
    941: "No",
    943: "¿Abandonar el combate?" + SN,
    965: "¡{1.0} te planta cara!\r",
    966: "¡{1.0} te planta cara!\r",
    972: "¡{14.0} {3.1} saca\na {1.2}!",
    973: "¡{14.0} {3.1} saca\na {1.2} y {1.3}!",
    974: "¡{3.0} saca\na {1.1}!",
    975: "¡{3.0} saca\na {1.1} y {1.2}!",
    977: "¡{3.0} saca\na {1.1}!\f¡Adelante, {1.2}!",
    978: "¡Adelante, {1.0}\ny {1.1}!",
    982: "¡Ya casi lo tienes!\n¡A por él, {1.0}!",
    983: "¡Solo un poco más!\n¡Aguanta, {1.0}!",
    989: "¡{14.0} {3.1} retira\na {1.2}!",
    990: "¡{3.0} retira\na {1.1}!",
    993: "¡{14.0} {3.1} saca\na {1.2}!\f¡Adelante, {1.3}!",
    979: "¡Adelante, {1.0}!",
    980: "¡Tu turno, {1.0}!",
    981: "¡A por ellos, {1.0}!",
    984: "{1.0}, ¡cambio!\n¡Vuelve!",
    985: "{1.0}, ¡vuelve!",
    986: "{1.0}, ¡vale!\n¡Vuelve!",
    987: "{1.0}, ¡basta!\n¡Vuelve!",
    988: "{1.0}, ¡bien!\n¡Vuelve!",
    1178: "{1.0} quiere aprender\n{6.1}.\r",
    1179: "Pero {1.0} no puede saber\nmás de cuatro técnicas.\r",
    1180: "¿Olvidar otra\ntécnica?" + SN,
    1181: "{ALN_CENTER}¡Olvidar una técnica!",
    1182: "{ALN_CENTER}¡Conservar las de antes!",
    1183: "¿Qué técnica quieres\nolvidar?" + SN,
    1184: "Bueno, entonces...\r",
    1185: "¿Dejar de aprender\nesta técnica nueva?" + SN,
    1186: "{ALN_CENTER}¡Renunciar a {6.0}!",
    1187: "{ALN_CENTER}¡No renunciar a {6.0}!",
    1188: "{1.0} no ha aprendido\n{6.1}.\r",
    1189: PUF,
    1190: "{1.0} ha olvidado\n{6.1}.\r",
    1191: "Y...\r",
    1192: "¡{1.0} aprende\n{6.1}!" + FIN,
    1193: "{1.0} quiere aprender\n{6.1}.\r",
    1194: "Pero {1.0} ya sabe\ncuatro técnicas.\r",
    1195: "¿Olvidar una técnica? " + SN,
    1196: "¿Qué técnica quieres olvidar?\r",
    1197: "¿Dejar de aprender\n{6.0}? " + SN,
    1198: "{1.0} no ha aprendido\n{6.1}.\r",
    1199: PUF,
    1200: "{1.0} ha olvidado\n{6.1}.\r",
    1201: "Y...\r",
    1202: "¡{1.0} aprende\n{6.1}!" + FIN,
    1203: "¡Sube {13.1}\nde {1.0}!",
    1212: "{1.0} ya no está\nconfuso.",
    1222: "¿Qué hará {3.0}?" + SN,
    1224: "HUIR",
    1225: "{1.0}, ¡vuelve!",
    1246: "¡{1.0} te planta cara!",
}

# msg_0300: aprender una técnica desde la pantalla de la banda
APRENDER = {53: "{1.0} quiere aprender\n{6.1}.\rPero {1.0} ya sabe\ncuatro técnicas.\r¿Olvidamos una para\naprender {6.1}?",
            56: "¿Dejar de enseñar\n{6.1}?", 59: "{1.0} no ha aprendido\n{6.1}.\r",
            60: "¿Qué técnica\nhay que olvidar?\r",
            61: PUF + "{1.0} ha olvidado\n{6.1}.\rY...\r",
            62: "¡{1.0} aprende\n{6.1}!{WAIT 4}{WAIT 2}\r"}


# estados, clima y demás avisos. Aquí solo va el mensaje propio: las versiones que hablan del
# rival (las que siguen en el fichero) las rellena _del_rival() con el mismo texto.
COMBATE.update({
    24: "¡{1.0} esquiva\nel ataque!",
    47: "¡{1.0}\nse ha dormido!",
    57: "¡{1.0} ya está\ndormido!",
    63: "¡{1.0} se ha\nenvenenado!",
    73: "¡El veneno daña\na {1.0}!",
    76: "{1.0} ya estaba\nenvenenado.",
    79: "¡{1.0} está muy\nenvenenado!",
    82: "¡{1.0} pierde\nenergía!",
    85: "¡{1.0} se ha\nquemado!",
    95: "¡La quemadura daña\na {1.0}!",
    98: "{1.0} ya tiene\nuna quemadura.",
    101: "¡{1.0} se ha\ncongelado!",
    111: "¡{1.0} sigue\ncongelado!",
    114: "¡{1.0} se ha\ndescongelado!",
    120: "¡{1.0} está paralizado!\nQuizá no pueda moverse.",
    130: "¡{1.0} está paralizado!\n¡No puede moverse!",
    133: "¡{1.0} ya está\nparalizado!",
    136: "¡{1.0} ya no está\nparalizado!",
    162: "¡{1.0} se ha\nenamorado!",
    184: "¡{1.0} recupera\nfuerzas!",
    200: "¡{1.0} está\nprotegido!",
    203: "¡Tu banda ya no\nestá protegida!",
    208: "¡{1.0} ha dormido\ny se ha repuesto!",
    223: "¡{1.0} sube\npor los aires!",
    273: "¡La niebla protege\na {1.0}!",
    279: "¡{1.0} también se\nhace daño!",
    282: "¡{1.0} se\nprotege!",
    293: "¡{1.0} esquiva\nel ataque!",
    296: "¡Las semillas quitan\nfuerzas a {1.0}!",
    299: "{1.0} está\nprofundamente dormido.",
    302: "¡{1.0} se ha\ndespertado!",
    308: "¡{1.0} arma un\nalboroto!",
    338: "¡{1.0} está confuso\nde puro cansancio!",
    351: "¡{1.0} ya tiene\nun doble!",
    439: "¡A {1.0} le quedan\n{50.1} turnos!",
    469: "¡{1.0} huye del\ncombate!",
    487: "¡{1.0} acumula\nenergía!",
    500: "¡{1.0} cae en la\nprovocación!",
    791: "¡{3.0} ha huido!",
    792: "¡{3.0} y\n{3.1} han huido!",
    795: "¡Pero no ha pasado nada!",
    796: "¡Pero ha fallado!",
    799: "¡Se ha puesto a llover!",
    801: "Sigue lloviendo.",
    803: "Ha dejado de llover.",
    807: "¡El sol pega fuerte!",
    808: "Hace un sol de justicia.",
    809: "El sol se ha calmado.",
    825: "¡{1.0} está dormido\ny no hace caso!",
    828: "¡{1.0} está\ndistraído!",
    832: "¡{1.0} está\ndistraído!",
    872: "Está lloviendo.",
    60: "¡{1.0} no se ve\nafectado!",
    187: "{1.0} tiene la\nsalud al máximo.",
    768: "¡{1.0} ya no puede\nsubir más!",
})


def _del_rival(phg):
    """Casi cada aviso viene por parejas o tríos: el propio, «The wild...» y «The foe's...»."""
    with open(os.path.join(phg, "files", "msgdata", "msg", "msg_0197.json")) as f:
        originales = json.load(f)["messages"]

    def ingles(i):
        x = originales[i].get("en_US", "") if i < len(originales) else ""
        return "".join(x) if isinstance(x, list) else x

    todos = dict(COMBATE)
    for i, texto in COMBATE.items():
        if ingles(i).startswith(("The wild", "The foe")):
            continue
        for j, prefijo in ((i + 1, "The wild"), (i + 2, "The foe")):
            if ingles(j).startswith(prefijo) and j not in todos:
                todos[j] = texto
    # el resto, por su frase original (sin «The wild» ni «The foe's»)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "heartgold", "datos",
                           "combate_es.json"), encoding="utf-8") as f:
        frases = json.load(f)
    for i in range(len(originales)):
        if i not in todos and ingles(i):
            texto = frases.get(_frase(ingles(i)))
            if texto:
                todos[i] = _en_lineas(texto) + ("\r" if ingles(i).endswith("\r") else "")
    return todos


def _frase(s):
    """La frase en inglés sin saltos ni «The wild»/«The foe's», que es como está en combate_es.json."""
    s = re.sub(r"\{STRVAR_1 (\d+), (\d+), 0\}", r"{\1.\2}", s)
    s = re.sub(r"[\n\x0c]", " ", s).strip("\r ")
    s = re.sub(r"\b([Tt]he wild|[Tt]he foe’s) (?=\{)", "", s)
    return re.sub(r"\b(the wild|the foe’s|The wild|The foe’s) ", "", s).replace("\r", "/r")


LARGO = {"0": 9, "1": 9, "3": 11, "5": 12, "6": 16, "8": 12, "13": 9, "14": 10, "15": 6, "17": 9, "50": 2,
         "51": 3, "52": 3, "54": 6}


def _en_lineas(texto, ancho=36):
    """Reparte el texto en líneas de la caja; a partir de la tercera, la caja sube sola."""
    trozos = []
    for parte in texto.split("/r"):
        lineas, largo = [""], 0
        for palabra in parte.split(" "):
            n = len(re.sub(r"\{(\d+)\.\d+\}", lambda m: "x" * LARGO[m.group(1)], palabra))
            if lineas[-1] and largo + 1 + n > ancho:
                lineas.append("")
                largo = 0
            lineas[-1] += (" " if lineas[-1] else "") + palabra
            largo += n + 1
        trozos.append("\n".join(lineas[:2]) + "".join("\x0c" + x for x in lineas[2:]))
    return "\r".join(trozos)


# msg_0443: cuadro de subida de nivel
NIVEL = {1: "Ataque", 2: "Defensa", 3: "Velocidad", 4: "At. Esp.", 5: "Def. Esp.", 8: "PS máx."}


def _variables(texto):
    return re.sub(r"\{(\d+)\.(\d+)\}", r"{STRVAR_1 \1, \2, 0}", texto)


def _cambia(phg, fichero, cambios):
    p = os.path.join(phg, "files", "msgdata", "msg", fichero + ".json")
    d = json.load(open(p))
    for i, texto in cambios.items():
        d["messages"][i]["en_US"] = _variables(texto)
    json.dump(d, open(p, "w"), ensure_ascii=False, indent=2)


# botones de la pantalla de abajo en el mapa
MENU = {0: "DIARIO", 1: "BANDA", 2: "MOCHILA", 4: "GUARDAR", 5: "OPCIONES", 6: "SALIR", 8: "RETIRAR",
        12: "MENÚ", 14: "BRÚJULA", 17: "HABLAR", 18: "MIRAR", 19: "VALE", 21: "SALIR", 22: "PESCAR",
        23: "SIGUE", 24: "ATRÁS", 25: "VALE", 26: "SALIR", 29: "SALIR", 34: "CHARLA"}


# msg_0006: la pantalla de la banda dentro del combate
BANDA = {6: "Elige a un compañero.", 7: "¿Con quién usarlo?", 15: "SACAR", 18: "FICHA", 19: "TÉCNICAS",
         20: "Sin objeto", 23: "Nv.", 25: "SIG. NV", 28: "PS", 32: "ATAQUE", 34: "DEFENSA", 36: "AT. ESP.",
         38: "DEF. ESP.", 40: "VELOCIDAD", 48: "POTENCIA", 51: "PRECISIÓN", 53: "CLASE", 54: "FÍSICO",
         55: "ESTADO", 56: "ESPECIAL", 58: "OLVIDAR", 59: "ATRÁS",
         76: "¡{1.0} ya está\nluchando!", 77: "¡A {1.0} no le\nquedan fuerzas!",
         78: "¡No se puede relevar\na {1.0}!", 81: "No tendría ningún efecto."}


# msg_0005: la mochila dentro del combate
MOCHILA_COMBATE = {0: "PS Y PP", 1: "CURAR", 2: "ESTADOS", 3: "CURAR", 6: "COMBATE", 7: "OTROS",
                   8: "Último objeto", 22: "PS Y PP", 23: "CURAR", 24: "ESTADOS", 25: "CURAR", 26: "OTROS",
                   27: "COMBATE", 31: "USAR", 34: "¡Ahora no serviría de nada!",
                   36: "¡{1.0} se prepara para\nluchar en serio!", 37: "¡Sube el Ataque de\n{1.0}!",
                   38: "¡Sube el At. Esp. de\n{1.0}!", 39: "¡Sube la Velocidad de\n{1.0}!",
                   40: "¡Sube la Def. Esp. de\n{1.0}!", 41: "¡Sube la Defensa de\n{1.0}!",
                   42: "¡Sube la Precisión de\n{1.0}!", 43: "¡Has usado {8.0}!",
                   46: "¡{6.1} impide usar\nobjetos con {1.0}!"}

# msg_0010: avisos de la mochila en el mapa
MOCHILA = {53: "¿Cuántos quieres tirar?\n{8.0}", 54: "Has tirado {51.1}:\n{8.0}.",
           55: "¿Seguro que quieres tirar {52.1}?\n{8.0}", 62: "{3.0} usa\n{8.1}.",
           102: "Un objeto clave se puede asignar a\neste botón para usarlo al momento.",
           103: "¡Solo puedes asignar dos objetos\na los botones!",
           118: "¡No se puede usar yendo\nacompañado!",
           120: "Objetos\nCosas útiles para la travesía.", 121: "Medicinas\nPara recuperar los PS y los PP.",
           122: "Otros\nCosas sueltas.", 123: "Manuales\nPara aprender técnicas.",
           124: "Frutos\nPara guardar la fruta.", 125: "Cartas\nPara guardar el papel de carta.",
           126: "Combate\nObjetos útiles durante los duelos.",
           127: "Objetos clave\nImprescindibles para la travesía."}

# msg_0221: descripción de los objetos que se reparten
OBJETOS = {17: "Un espray para las heridas.\nDevuelve 20 PS a un compañero.",
           26: "Un espray para las heridas.\nDevuelve 50 PS a un compañero.",
           25: "Un espray para las heridas.\nDevuelve 200 PS a un compañero."}


# los rivales que sacan a los suyos (duelos.py): sin «entrenador» de por medio
BANDAS = {835: "¡{1.2} va a salir a pelear!\x0c¿Quieres cambiar de luchador?{YESNO 0}",
          858: "¡El rival usa {8.2}!", 972: "¡{1.2} sale a pelear!", 973: "¡{1.2} y {1.3}\nsalen a pelear!",
          989: "¡{1.2} se retira!", 967: "¡{1.0} y {1.1}\nte plantan cara!\r"}


def traducir(phg):
    _cambia(phg, "msg_0005", MOCHILA_COMBATE)
    _cambia(phg, "msg_0010", MOCHILA)
    _cambia(phg, "msg_0221", OBJETOS)
    _cambia(phg, "msg_0196", MENU)
    _cambia(phg, "msg_0006", BANDA)
    _cambia(phg, "msg_0197", {**_del_rival(phg), **BANDAS})
    _cambia(phg, "msg_0443", NIVEL)
    _cambia(phg, "msg_0300", APRENDER)
    # «X usa Tal»: tres mensajes por técnica (propio, salvaje y rival)
    nombres = json.load(open(os.path.join(phg, "files", "msgdata", "msg", "msg_0750.json")))["messages"]
    usa = {}
    for m in range(1, len(nombres)):
        nombre = nombres[m]["en_US"]
        nombre = "".join(nombre) if isinstance(nombre, list) else nombre
        for k in range(3):
            usa[3 * m + k] = "¡{1.0} usa\n%s!" % nombre
    _cambia(phg, "msg_0003_EVERYWHERE", usa)
