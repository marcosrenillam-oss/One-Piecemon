"""Los mensajes sueltos que quedaban en inglés: pantalla de la banda (0300), mochila y venta (0010),
bolsillos (0226), la ficha de PS en el combate (0191...) y los del combate que no usan el resto de la tabla.

    python3 restos.py RUTA_DE_POKEHEARTGOLD
"""
import sys

import objetos

A, B, T1, O1 = "{STRVAR_1 1, 0, 0}", "{STRVAR_1 1, 1, 0}", "{STRVAR_1 6, 1, 0}", "{STRVAR_1 8, 1, 0}"
BANDA = {
    41: "¿Qué técnica\nrecupera los PP?", 42: "¿A qué técnica\nle subes los PP?", 43: "¿Ponerle esto?",
    44: "¿Guardar la carta quitada\nen el buzón?", 47: "La carta está en el buzón.\r",
    48: "Si quitas la carta, se borrará\nlo que pone. ¿Seguro?", 51: "El buzón está lleno.\r",
    63: A + " no puede\naprender " + T1 + ".\r", 64: A + " ya sabe\n" + T1 + ".\r",
    65: A + " recupera\n{STRVAR_1 52, 1, 0} PS.\r", 66: "¡" + A + " ya no está\nenvenenado!\r",
    67: "¡" + A + " ya no está\nparalizado!\r", 68: "¡La quemadura de\n" + A + " se ha curado!\r",
    69: "¡" + A + " se ha\ndescongelado!\r", 71: "¡" + A + "\nvuelve en sí!\r",
    72: "¡" + A + "\nestá como nuevo!\r", 73: "¡Suben los PP de\n{STRVAR_1 6, 0, 0}!\r",
    74: "¡" + A + " ya no está\nconfuso!\r", 75: "¡A " + A + " se le pasa\nel enamoramiento!\r",
    76: "¡Sube {STRVAR_1 13, 1, 0}\nde " + A + "!\r", 77: "Hace falta otra bandera\npara usar eso.\r",
    79: A + " ya lleva puesto\n" + O1 + ".\r¿Cambiar un objeto\npor el otro?",
    82: A + " no lleva\nnada puesto.\r", 83: "Recoges " + O1 + "\nde " + A + ".\r",
    85: "Quitas " + O1 + "\ny pones {STRVAR_1 8, 2, 0}.\r", 92: "¡" + A + "\nse ha despertado!\r",
    100: "Ya estás navegando.\r", 104: "¡" + A + " te aprecia más!\rPero baja {STRVAR_1 13, 1, 0}...\r",
    105: "¡" + A + " te adora!\rPero baja {STRVAR_1 13, 1, 0}...\r",
    106: "¡" + A + " te aprecia más!\r{STRVAR_1 13, 1, 0} no puede bajar más.\r",
    107: "Ahora " + A + " lleva\n" + O1 + ".\r", 116: "Has sacado la carta\ndel buzón.\r",
    118: "Hecho.\r", 119: "No se pueden poner dos.\r", 137: "ENTRA", 138: "NO ENTRA", 149: "PONER",
    150: "NO ENTRA", 151: "VETADO", 152: "PRIMERO", 153: "SEGUNDO", 154: "TERCERO", 155: "CUARTO",
    156: "QUINTO", 157: "SEXTO", 167: "Entre todos pasáis del\nnivel {STRVAR_1 52, 0, 0}.\r",
    177: "¡" + A + " sube\nal nivel {STRVAR_1 52, 1, 0}!{WAIT 4}{WAIT 2}\r",
    178: "¡" + A + " aprende\n" + T1 + "!{WAIT 4}{WAIT 2}\r", 179: "¿Quitarlo?",
    180: "No puedes usar eso\nsi vas con alguien.\r", 181: "¡Este no es el sitio!\r",
    183: "¿Qué hacemos con esto?", 184: "Elige uno.", 188: "¡{STRVAR_1 0, 0, 0} cambia\nde forma!\r",
    189: "¡" + A + " no puede llevar\n" + O1 + "!\r", 190: "Aquí no se puede poner\n{STRVAR_1 8, 0, 0}.\r",
}
MOCHILA = {
    57: "Aquí no te puedes bajar.", 58: "Fichas: {STRVAR_1 54, 0, 0}", 59: "Manual abierto.{WAIT 3}{WAIT 4}\n",
    60: "Manual abierto.{WAIT 3}{WAIT 4}\n", 63: "Aún dura el repelente anterior.\nAhora no puedes usar otro.",
    76: "¿{STRVAR_1 8, 0, 0}? No, no.\nEso no lo puedo comprar.", 77: "¿{STRVAR_1 8, 0, 0}?\n¿Cuántas unidades vendes?",
    78: "Te doy {STRVAR_1 55, 0, 0} berries.\n¿Hace?", 79: "Entregas {STRVAR_1 8, 0, 0}\ny recibes {STRVAR_1 55, 1, 0} berries.",
    80: "Berries", 95: "Sellos: {STRVAR_1 53, 0, 0}", 96: "Adornos: {STRVAR_1 52, 0, 0}\nFondos: {STRVAR_1 51, 1, 0}",
    100: "Puntos de combate:\n{STRVAR_1 53, 0, 0}", 104: "¡Encendido!", 105: "¡Apagado!",
}
BOLSILLOS = {0: "{COLOR 2}♈{COLOR 0}OBJETOS", 1: "{COLOR 2}♌{COLOR 0}MEDICINAS", 3: "{COLOR 2}♊{COLOR 0}MANUALES",
             4: "{COLOR 2}♍{COLOR 0}FRUTOS", 5: "{COLOR 2}♋{COLOR 0}CARTAS", 6: "{COLOR 2}♏{COLOR 0}COMBATE",
             7: "{COLOR 2}♉{COLOR 0}TESOROS"}
COMBATE = {923: "Comunicando. Un momento...", 950: "BOLAS", 951: "Quedan: {STRVAR_1 51, 0, 0}",
           **{k: "A {STRVAR_1 1, 1, 0} no le gusta\ncómo sabe {STRVAR_1 8, 0, 0}." for k in (594, 595, 596)}, 955: "¿Abandonar el combate?{YESNO 0}", 956: "¡{STRVAR_1 3, 0, 0} abandona!"}


def _partes(texto):
    """Un renglón por elemento, como los demás mensajes de varias líneas."""
    filas = texto.replace("\n", "\n\0").replace("\r", "\r\0").split("\0")
    filas = [f for f in filas if f]
    return filas if len(filas) > 1 else texto


def main(phg):
    for banco, textos in (("0300", BANDA), ("0010", MOCHILA), ("0226", BOLSILLOS), ("0197", COMBATE)):
        objetos._mensajes(phg, banco, {k: _partes(v) for k, v in textos.items()})
    print("restos en inglés: %d mensajes" % sum(map(len, (BANDA, MOCHILA, BOLSILLOS, COMBATE))))


if __name__ == "__main__":
    main(sys.argv[1])
