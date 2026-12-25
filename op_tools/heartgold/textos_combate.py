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
    918: "{WAIT 3}¡Enhorabuena! ¡{1.0}\nya es {1.1}!{WAIT 2}\r",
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


def traducir(phg):
    _cambia(phg, "msg_0196", MENU)
    _cambia(phg, "msg_0006", BANDA)
    _cambia(phg, "msg_0197", COMBATE)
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
