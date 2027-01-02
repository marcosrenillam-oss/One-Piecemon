"""Los mensajes sueltos que quedaban en inglés: pantalla de la banda (0300), mochila y venta (0010),
bolsillos (0226), la ficha de PS en el combate (0191...) y los del combate que no usan el resto de la tabla.

    python3 restos.py RUTA_DE_POKEHEARTGOLD
"""
import glob
import os
import re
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
    80: "Berries", 81: "B {STRVAR_1 55, 0, 0}", 83: "+B {STRVAR_1 55, 0, 0}", 95: "Sellos: {STRVAR_1 53, 0, 0}", 96: "Adornos: {STRVAR_1 52, 0, 0}\nFondos: {STRVAR_1 51, 1, 0}",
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


LETRAS = {"C": ".##. #..# #... #... #..# .##.", "O": ".##. #..# #..# #..# #..# .##.", "N": "#..# ##.# #.## #..# #..# #..#",
          "D": "###. #..# #..# #..# #..# ###.", "R": "###. #..# #..# ###. #.#. #..#", "E": "#### #... ###. #... #... ####",
          "V": "#..# #..# #..# #..# .##. .##.", "Q": ".##. #..# #..# #..# #.#. .#.#", "U": "#..# #..# #..# #..# #..# .##.",
          "K": "#..# #.#. ##.. ##.. #.#. #..#"}
# el letrero de cada estado en la pantalla de la banda y la ficha, por orden en el dibujo (None: se queda)
ESTADOS = (None, None, "CON", "DOR", "ENV", "QUE", "KO")


def _casillas(datos, ancho):
    import numpy as np
    d = np.frombuffer(bytes(datos[48:]), np.uint8)
    n = len(d) // 32
    a = np.zeros(((n + ancho - 1) // ancho * 8, ancho * 8), np.uint8)
    for t in range(n):
        v = d[32 * t:32 * t + 32]
        z, x = t // ancho * 8, t % ancho * 8
        a[z:z + 8, x:x + 8] = np.stack([v & 15, v >> 4], 1).reshape(8, 8)
    return a, n


def _vuelve(datos, a, n, ancho):
    out = bytearray(datos)
    for t in range(n):
        z, x = t // ancho * 8, t % ancho * 8
        p = a[z:z + 8, x:x + 8].reshape(32, 2)
        out[48 + 32 * t:80 + 32 * t] = bytes((p[:, 0] | p[:, 1] << 4).tolist())
    return bytes(out)


GORDAS = {"E": "##### #.... ####. #.... #.... #####", "N": "#...# ##..# #.#.# #..## #...# #...#",
          "V": "#...# #...# #...# #...# .#.#. ..#..", "Q": "##### #...# #...# #.#.# #..## #####",
          "U": "#...# #...# #...# #...# #...# #####", "C": "##### #.... #.... #.... #.... #####",
          "O": "##### #...# #...# #...# #...# #####", "D": "####. #...# #...# #...# #...# ####.",
          "R": "##### #...# ##### #.#.. #..#. #...#"}
ENE = "#..# ##.# #### #.## #..# #..#"


def barras_de_combate(phg):
    """Las casillas sueltas con que el combate repinta sus barras, que van escritas en el código: HP, los
    estados (FRZ, SLP, PSN, BRN) y el Lv pegado al símbolo de cada personaje."""
    import numpy as np
    ruta = os.path.join(phg, "src", "battle", "battle_hp_bar_data.h")
    with open(ruta) as f:
        t = f.read()
    ini = t.index("{", t.index("gBattleHpBar_RawGraphicComponents")) + 1
    filas = [l for l in re.sub(r"//.*", "", t[ini:t.index("}", ini)]).split("\n") if "0x" in l]
    v = np.array([int(x, 16) for x in re.findall(r"0x([0-9A-Fa-f]{2})\b", "".join(filas))], np.uint8)
    assert len(v) == 78 * 32, len(v)
    a = np.stack([v & 15, v >> 4], 1).reshape(78, 8, 8)
    glifo = lambda g: np.array([[c == "#" for c in f] for f in g.split()])

    for k, palabra in ((44, "CON"), (47, "DOR"), (50, "ENV"), (53, "QUE")):       # 41: PAR, que ya vale
        p = np.concatenate(a[k:k + 3], 1)
        fondo, sombra, tinta = p[0, 8], p[7, 8], 4
        p[1:7, 3:21] = fondo
        p[7, 2:22] = fondo
        dibujo = np.zeros((8, 24), bool)
        for i, letra in enumerate(palabra):
            dibujo[1:7, 3 + 6 * i:8 + 6 * i] = glifo(GORDAS[letra])
        cae = np.zeros_like(dibujo)
        cae[1:, 1:] = dibujo[:-1, :-1]
        cae[1:] |= dibujo[:-1]
        cae[:, 1:] |= dibujo[:, :-1]
        p[cae] = sombra
        p[dibujo] = tinta
        a[k:k + 3] = np.split(p, 3, 1)

    pe, ese = glifo("##### ##.## ##### ##... ##..."), glifo("##### ##... ##### ...## #####")
    for hache in (0, 66):
        a[hache, 1:6, 2:7] = np.where(pe, 8, 14)
        a[hache + 1, 1:6, 0:5] = np.where(ese, 8, 14)
    a[70, 1:6, 0:5] = np.where(ese, 8, 14)

    for sexo, v_ in ((60, 61), (62, 63), (64, 65)):            # la L empieza en la última columna del símbolo
        izq, der = np.concatenate([a[sexo], a[sexo + 12]]), np.concatenate([a[v_], a[v_ + 12]])
        assert izq[5, 7] == 14 and der[5, 0] == 14, sexo
        ene = np.where(glifo(ENE), 14, 15)
        izq[5:11, 6:8], der[5:11, 0:2] = ene[:, :2], ene[:, 2:]
        der[5:12, 2] = 2
        izq[11, 6:8], der[11, 0:2] = (15, 2), (15, 2)
        a[sexo], a[sexo + 12], a[v_], a[v_ + 12] = izq[:8], izq[8:], der[:8], der[8:]
    p = a.reshape(-1, 2)
    bytes_ = (p[:, 0] | p[:, 1] << 4).reshape(78, 32)
    cuerpo = "\n" + "".join("    // 0x%02X\n    %s,\n" % (n, ", ".join("0x%02X" % b for b in fila)) for n, fila in enumerate(bytes_))
    with open(ruta, "w") as f:
        f.write(t[:ini] + cuerpo + t[t.index("}", ini):])
    return a


def rotulos(phg):
    """Lo que va dibujado y no escrito: los estados (FNT, PSN…) y el HP de las barras del combate."""
    import numpy as np
    import nsbmd
    from pantalla import abre, lz10
    ruta = os.path.join(phg, "files", "a", "0", "3", "9")
    with open(ruta, "rb") as f:
        narc, fnt = nsbmd.narc_leer(f.read())
    narc = list(narc)
    a, n = _casillas(narc[64], 24)
    assert n == 21
    for k, palabra in enumerate(ESTADOS):
        if not palabra:
            continue
        p = a[:, 24 * k:24 * k + 20]
        tinta = 15
        fondo = int(np.bincount(p[2:6][p[2:6] != tinta]).argmax())
        p[p == tinta] = fondo
        x = (20 - 5 * len(palabra) + 1) // 2
        for letra in palabra:
            for z, fila in enumerate(LETRAS[letra].split()):
                for i, c in enumerate(fila):
                    if c == "#":
                        p[1 + z, x + i] = tinta
            x += 5
    narc[64] = _vuelve(narc[64], a, n, 24)
    with open(ruta, "wb") as f:
        f.write(nsbmd.narc_escribir(narc, fnt))

    glifo = lambda t: np.array([[c == "#" for c in f] for f in t.split()])
    H, P = glifo("##.## ##.## ##### ##.## ##.##"), glifo("##### ##.## ##### ##... ##...")
    S = glifo("##### ##... ##### ...## #####")
    ruta = os.path.join(phg, "files", "a", "0", "0", "8")
    with open(ruta, "rb") as f:
        narc, fnt = nsbmd.narc_leer(f.read())
    narc = list(narc)
    hechas = 0
    for m in (188, 191, 194, 197, 200, 203):
        d = abre(narc[m])
        a, n = _casillas(d, 16)
        sitios = []
        for z in range(a.shape[0] - 4):
            for x in range(a.shape[1] - 4):
                q = a[z:z + 5, x:x + 5]
                if set(np.unique(q)) == {8, 14}:
                    for viejo, nuevo in ((H, P), (P, S)):
                        if ((q == 8) == viejo).all():
                            sitios.append((z, x, nuevo))
        assert len(sitios) == 2, (m, sitios)
        for z, x, nuevo in sitios:
            a[z:z + 5, x:x + 5] = np.where(nuevo, 8, 14)
            hechas += 1
        narc[m] = lz10(_vuelve(d, a, n, 16))
    with open(ruta, "wb") as f:
        f.write(nsbmd.narc_escribir(narc, fnt))
    # el «Lv» pequeño de las barras, con la N que trae la propia hoja (de su «No»)
    # (font.narc viene ya montado: se cambia dentro, en el miembro 5)
    ruta = os.path.join(phg, "files", "graphic", "font.narc")
    with open(ruta, "rb") as f:
        letras, fnt = nsbmd.narc_leer(f.read())
    letras = list(letras)
    d = abre(letras[5])
    a, n = _casillas(d, 16)
    ele, ene = a[:8, 88:104].copy(), a[:8, 107:113].copy()
    assert n == 23 and ele[1, 5] == 1 and ele[6, 9] == 2
    ele[:, :9] = 0
    ele[6:, 9] = 0
    ele[:, 3:9] = ene
    a[:8, 88:104] = ele
    letras[5] = lz10(_vuelve(d, a, n, 16))
    with open(ruta, "wb") as f:
        f.write(nsbmd.narc_escribir(letras, fnt))
    # el «HP» pequeño de la pantalla de la banda
    ruta = os.path.join(phg, "files", "graphic", "plist_gra", "plist_gra_00000015.NCGR")
    with open(ruta, "rb") as f:
        d = f.read()
    a, n = _casillas(d, 32)
    q = a[18:22, 4:13]
    assert ((q == 15) == glifo("##.#.#### ##.#.##.# ####.#### ##.#.##..")).all()
    q[:] = np.where(glifo("####.#### ##.#.##.. ####...## ##...####"), 15, 13)
    with open(ruta, "wb") as f:
        f.write(_vuelve(d, a, n, 32))
    barras_de_combate(phg)
    cambios = 0
    for ruta in glob.glob(os.path.join(phg, "files", "msgdata", "msg", "msg_*.json")):
        with open(ruta, encoding="utf-8") as f:
            t = f.read()
        nuevo = re.sub(r"\bLv\b", "Nv", t)
        if nuevo != t:
            cambios += 1
            with open(ruta, "w", encoding="utf-8") as f:
                f.write(nuevo)
    print("Lv -> Nv en %d bancos de mensajes" % cambios)
    print("rótulos dibujados en español: %d estados, %d barras" % (sum(map(bool, ESTADOS)), hechas // 2))


if __name__ == "__main__":
    main(sys.argv[1])
    rotulos(sys.argv[1])
