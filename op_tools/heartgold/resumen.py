"""La ficha de cada tripulante (datos, aptitudes, técnicas y méritos) en español: solo rótulos y
frases cortas de menú."""
import json
import os
import re

C = "{COLOR 2}%s{COLOR 0}"

ROTULOS = {
    4: "Objeto", 6: "Ninguno", 7: "DATOS", 8: "N.º", 10: "Nombre", 12: "Tipo", 13: "Capitán", 15: "N.º ID",
    17: "Puntos Exp.", 19: "Para subir", 23: "DIARIO", 109: "APTITUDES", 110: "PS", 111: "Ataque", 112: "Defensa",
    113: "At. Esp.", 114: "Def. Esp.", 115: "Velocidad", 116: "Habilidad", 128: "TÉCNICAS",
    146: "{ALN_CENTER}Volver", 147: "POTENCIA", 148: "PRECISIÓN", 149: "CLASE", 152: "CAMBIAR",
    156: "Esa técnica no se\npuede olvidar.", 157: "EN FORMA", 179: "MÉRITOS", 182: "Méritos:",
    187: "Velocidad", 188: "Fuerza", 189: "Maña", 190: "Aguante", 191: "Salto", 193: "{ALN_CENTER}¡Olvidar!",
    194: "{ALN_CENTER}Cambiar", 70: "Come de todo.",
}
# 24..48: el carácter, en el orden del juego
CARACTERES = ["fuerte", "huraño", "audaz", "firme", "pícaro", "osado", "dócil", "plácido", "agitado", "flojo",
              "miedoso", "activo", "serio", "alegre", "ingenuo", "modesto", "afable", "manso", "tímido",
              "alocado", "sereno", "amable", "grosero", "cauto", "raro"]
# 65..69: el sabor preferido
SABORES = ["picante", "seco", "dulce", "amargo", "ácido"]
# 71..100: un rasgo
RASGOS = [
    "Le encanta comer.", "Da muchas cabezadas.", "Lo deja todo tirado.", "Todo lo desordena.",
    "Le gusta descansar.", "Presume de fuerza.", "Le gusta revolverse.", "Tiene mal pronto.",
    "Le gusta pelear.", "Salta a la mínima.", "Es de cuerpo recio.", "Encaja bien los golpes.",
    "Es muy insistente.", "Tiene mucho aguante.", "No se rinde pronto.", "Le gusta correr.",
    "Siempre está alerta.", "Es impulsivo y bobo.", "Es un poco payaso.", "Huye enseguida.",
    "Es muy curioso.", "Es muy travieso.", "Es muy astuto.", "Anda en las nubes.", "Es muy tiquismiquis.",
    "Es muy tozudo.", "Es algo presumido.", "Es muy rebelde.", "No soporta perder.", "Es algo testarudo.",
]
# las frases del diario (49..64); lo que no está aquí (fechas, lugar y colores) se queda igual
FRASES = {
    "Egg obtained.\n": "Huevo conseguido.\n", "Egg received.\n": "Huevo recibido.\n",
    "Egg arrived.\n": "Huevo recibido.\n", "Egg hatched.": "Salió del huevo.", "Egg hatched.\n": "Salió del huevo.\n",
    "Egg apparently hatched.": "Parece que nació.", "Egg apparently hatched.\n": "Parece que nació.\n",
    "Fateful encounter.": "Cosas del destino.", "Apparently met at\n": "Parece que se unió\n",
    "Had a fateful encounter\n": "Encuentro del destino\n", "Apparently had a\n": "Parece que fue un\n",
    "fateful encounter at\n": "encuentro del destino\n",
}
PATRONES = [(r"Met at Lv\. (.*)\.$", r"Se unió con Nv. \1."), (r"Arrived at Lv\. (.*)\.$", r"Llegó con Nv. \1."),
            (r"at Lv\. (.*)\.$", r"con Nv. \1."), (r"Lv\. (.*)\.$", r"con Nv. \1.")]
MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]


def _frase(linea):
    if linea in FRASES:
        return FRASES[linea]
    for patron, nuevo in PATRONES:
        if re.match(patron, linea):
            return re.sub(patron, nuevo, linea)
    fecha = re.match(r"(\{STRVAR_34 [^}]*\}) (\{STRVAR_1 51[^}]*\}), (20\{STRVAR_1 51[^}]*\})\n$", linea)
    if fecha:
        return "%s %s %s\n" % (fecha[2], fecha[1], fecha[3])            # día, mes y año
    assert linea.startswith("{COLOR"), linea
    return linea


def _cambia(phg, numero, textos):
    ruta = os.path.join(phg, "files", "msgdata", "msg", "msg_%s.json" % numero)
    with open(ruta) as f:
        d = json.load(f)
    for i, texto in textos.items():
        assert "en_US" in d["messages"][i], (numero, i)
        d["messages"][i]["en_US"] = texto
    with open(ruta, "w") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)


def construir(phg):
    with open(os.path.join(phg, "files", "msgdata", "msg", "msg_0302.json")) as f:
        originales = json.load(f)["messages"]
    textos = dict(ROTULOS)
    textos.update({24 + i: "Carácter %s." % (C % c) for i, c in enumerate(CARACTERES)})
    textos.update({65 + i: "Le gusta lo %s." % (C % s) for i, s in enumerate(SABORES)})
    textos.update({71 + i: r for i, r in enumerate(RASGOS)})
    for i in range(49, 65):
        textos[i] = [_frase(linea) for linea in originales[i]["en_US"]]
    _cambia(phg, "0302", textos)
    _cambia(phg, "0239", dict(enumerate(MESES)))
    _cambia(phg, "0222", {0: "Ninguno"})
