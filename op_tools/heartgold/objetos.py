"""Los objetos del juego en castellano y los de mejora de la banda.

Se traducen todos los que se pueden conseguir (tiendas, cofres, regalos y misiones). Además, cada tripulante
tiene uno propio: si lo lleva puesto, ataca y defiende mejor; en manos de otro no hace nada."""
import json
import os
import re

import combate

# número: (nombre, femenino, descripción)
OBJETOS = {
    17: ("Poción", 1, "Un espray para las heridas. Devuelve 20 PS a un compañero."),
    18: ("Antídoto", 0, "Un espray que limpia el veneno de un compañero."),
    19: ("Antiquemar", 0, "Una crema fresca que cura las quemaduras de un compañero."),
    20: ("Antihielo", 0, "Un espray tibio que descongela a un compañero."),
    21: ("Despertar", 0, "Un olor muy fuerte. Despierta a un compañero dormido."),
    22: ("Antiparaliz.", 0, "Un espray que quita la parálisis a un compañero."),
    23: ("Restau. Todo", 0, "Devuelve todos los PS de un compañero y le cura cualquier problema."),
    24: ("Poción Máxima", 1, "Devuelve todos los PS de un compañero."),
    25: ("Hiperpoción", 1, "Un espray para las heridas. Devuelve 200 PS a un compañero."),
    26: ("Superpoción", 1, "Un espray para las heridas. Devuelve 50 PS a un compañero."),
    27: ("Cura Total", 1, "Un espray que cura cualquier problema de estado."),
    28: ("Revivir", 0, "Pone en pie a un compañero caído, con la mitad de sus PS."),
    29: ("Revivir Máx.", 0, "Pone en pie a un compañero caído, con todos sus PS."),
    30: ("Agua Fresca", 1, "Agua de manantial. Devuelve 50 PS a un compañero."),
    31: ("Refresco", 0, "Un refresco con muchas burbujas. Devuelve 60 PS a un compañero."),
    32: ("Limonada", 1, "Muy dulce y muy fría. Devuelve 80 PS a un compañero."),
    33: ("Leche", 1, "Leche recién ordeñada. Devuelve 100 PS a un compañero."),
    34: ("Polvo Amargo", 0, "Un polvo muy amargo. Devuelve 50 PS a un compañero."),
    35: ("Raíz Amarga", 1, "Una raíz muy amarga. Devuelve 200 PS a un compañero."),
    36: ("Polvo Sano", 0, "Un polvo muy amargo que cura cualquier problema de estado."),
    37: ("Hierba Vital", 1, "Una hierba amarguísima. Pone en pie a un compañero caído."),
    38: ("Éter", 0, "Devuelve 10 PP a una técnica de un compañero."),
    39: ("Éter Máximo", 0, "Devuelve todos los PP a una técnica de un compañero."),
    40: ("Elixir", 0, "Devuelve 10 PP a todas las técnicas de un compañero."),
    41: ("Elixir Máximo", 0, "Devuelve todos los PP a todas las técnicas de un compañero."),
    42: ("Galleta Dura", 1, "Galleta de barco. Cura cualquier problema de estado."),
    43: ("Zumo", 0, "Zumo de bayas. Devuelve 20 PS a un compañero."),
    45: ("Más PS", 0, "Una bebida muy nutritiva. Sube los PS de un compañero para siempre."),
    46: ("Proteína", 1, "Una bebida muy nutritiva. Sube el Ataque para siempre."),
    47: ("Hierro", 0, "Una bebida muy nutritiva. Sube la Defensa para siempre."),
    48: ("Carburante", 0, "Una bebida muy nutritiva. Sube la Velocidad para siempre."),
    49: ("Calcio", 0, "Una bebida muy nutritiva. Sube el Ataque Especial para siempre."),
    50: ("Carne Enorme", 1, "Un trozo de carne enorme. Sube un nivel a un compañero."),
    51: ("Más PP", 0, "Sube un poco los PP máximos de una técnica."),
    52: ("Zinc", 0, "Una bebida muy nutritiva. Sube la Defensa Especial para siempre."),
    53: ("PP Máximos", 0, "Sube del todo los PP máximos de una técnica."),
    54: ("Pastel Viejo", 0, "Un pastel de receta secreta. Cura cualquier problema de estado."),
    55: ("Protección X", 1, "Durante cinco turnos no dejan bajar las características de la banda."),
    56: ("Crítico X", 0, "Sube la probabilidad de golpe crítico en el combate."),
    57: ("Ataque X", 0, "Sube el Ataque de quien está peleando."),
    58: ("Defensa X", 1, "Sube la Defensa de quien está peleando."),
    59: ("Velocidad X", 1, "Sube la Velocidad de quien está peleando."),
    60: ("Puntería X", 1, "Sube la Puntería de quien está peleando."),
    61: ("Especial X", 0, "Sube el Ataque Especial de quien está peleando."),
    62: ("Def. Esp. X", 1, "Sube la Defensa Especial de quien está peleando."),
    63: ("Muñeco", 0, "Un muñeco para distraer. Sirve para huir de un combate de la hierba."),
    76: ("Repelente Súper", 0, "Los enemigos flojos no se acercan durante 200 pasos."),
    77: ("Repelente Máx.", 0, "Los enemigos flojos no se acercan durante 250 pasos."),
    78: ("Cuerda Huida", 1, "Una cuerda larga y fuerte para salir de una cueva."),
    79: ("Repelente", 0, "Los enemigos flojos no se acercan durante 100 pasos."),
    86: ("Seta Pequeña", 1, "Una seta rara. Los tenderos la pagan bien."),
    87: ("Seta Grande", 1, "Una seta muy rara. Los tenderos la pagan muy bien."),
    88: ("Perla", 1, "Una perla bonita. Los tenderos la pagan bien."),
    89: ("Perla Grande", 1, "Una perla enorme. Los tenderos la pagan muy bien."),
    90: ("Polvo de Oro", 0, "Arena que brilla mucho. Los tenderos la pagan bien."),
    91: ("Gema Roja", 1, "Una piedra roja que centellea. Los tenderos la pagan muy bien."),
    92: ("Lingote", 0, "Un lingote de oro puro. Los tenderos lo pagan carísimo."),
    94: ("Miel", 1, "Miel muy dulce. En la hierba, atrae enemigos enseguida."),
    106: ("Hueso Raro", 0, "Un hueso muy antiguo. Los tenderos lo pagan muy bien."),
    149: ("Baya Roja", 1, "Si la lleva puesta, se cura solo de la parálisis."),
    150: ("Baya Azul", 1, "Si la lleva puesta, se despierta solo."),
    151: ("Baya Rosa", 1, "Si la lleva puesta, se cura solo del veneno."),
    152: ("Baya Verde", 1, "Si la lleva puesta, se cura solo de las quemaduras."),
    153: ("Baya Ámbar", 1, "Si la lleva puesta, se descongela solo."),
    154: ("Baya Morada", 1, "Si la lleva puesta, recupera 10 PP de una técnica gastada."),
    155: ("Mandarina", 1, "Si la lleva puesta, recupera 10 PS cuando anda justo."),
    156: ("Baya Gris", 1, "Si la lleva puesta, se cura solo de la confusión."),
    157: ("Baya Dorada", 1, "Si la lleva puesta, se cura solo de cualquier problema de estado."),
    158: ("Melocotón", 0, "Si lo lleva puesto, recupera PS cuando anda justo."),
    213: ("Polvo Brillo", 0, "Quien lo lleva puesto es más difícil de acertar."),
    214: ("Hierba Blanca", 1, "Si la lleva puesta, recupera una vez lo que le hayan bajado."),
    217: ("Garra Rápida", 1, "Quien la lleva puesta ataca a veces el primero."),
    218: ("Cascabel", 0, "Un cascabel que calma. Quien lo lleva coge más cariño a la banda."),
    220: ("Cinta Elegida", 1, "Sube mucho el Ataque, pero solo deja usar una técnica."),
    221: ("Roca del Rey", 1, "Quien la lleva puesta puede hacer retroceder al rival."),
    222: ("Polvo Plata", 0, "Mejora las técnicas de tipo Bicho."),
    223: ("Moneda Suerte", 1, "Si pelea quien la lleva puesta, se gana el doble de berries."),
    230: ("Cinta Aguante", 1, "Quien la lleva puesta aguanta a veces un golpe mortal con 1 PS."),
    231: ("Brújula Vieja", 1, "Quien la lleva puesta gana más experiencia en los combates."),
    232: ("Lupa", 1, "Quien la lleva puesta da más golpes críticos."),
    233: ("Placa de Acero", 1, "Mejora las técnicas de tipo Espada."),
    234: ("Restos", 0, "Quien los lleva puestos recupera unos pocos PS en cada turno."),
    237: ("Arena Fina", 1, "Mejora las técnicas de tipo Tierra."),
    238: ("Piedra Dura", 1, "Mejora las técnicas de tipo Roca."),
    239: ("Semilla Rara", 1, "Mejora las técnicas de tipo Planta."),
    240: ("Gafas de Sol", 1, "Mejoran las técnicas de tipo Sombra."),
    241: ("Cinturón Negro", 0, "Mejora las técnicas de tipo Lucha."),
    242: ("Imán", 0, "Mejora las técnicas de tipo Rayo."),
    243: ("Agua Salada", 1, "Mejora las técnicas de tipo Mar."),
    244: ("Pluma Afilada", 1, "Mejora las técnicas de tipo Cielo."),
    245: ("Púa Venenosa", 1, "Mejora las técnicas de tipo Veneno."),
    246: ("Hielo Eterno", 0, "Mejora las técnicas de tipo Hielo."),
    247: ("Hechizo", 0, "Mejora las técnicas de tipo Alma."),
    248: ("Cuchara Doblada", 1, "Mejora las técnicas de tipo Haki."),
    249: ("Carbón", 0, "Mejora las técnicas de tipo Fuego."),
    250: ("Colmillo Viejo", 0, "Mejora las técnicas de tipo Dragón."),
    251: ("Pañuelo Seda", 0, "Mejora las técnicas de tipo Normal."),
    253: ("Concha Viva", 1, "Quien la lleva puesta recupera PS al golpear."),
    265: ("Catalejo", 0, "Quien lo lleva puesto acierta más."),
    266: ("Cinta Fuerte", 1, "Mejora un poco las técnicas físicas."),
    267: ("Gafas Finas", 1, "Mejoran un poco las técnicas especiales."),
    268: ("Cinta Experta", 1, "Mejora los golpes muy eficaces."),
    270: ("Orbe de Vida", 0, "Las técnicas pegan más, pero cada golpe cuesta unos PS."),
    275: ("Banda Aguante", 1, "Con todos los PS, aguanta una vez un golpe mortal con 1 PS."),
    277: ("Diapasón", 0, "Mejora la técnica que se repite turno tras turno."),
    287: ("Pañuelo Veloz", 0, "Sube mucho la Velocidad, pero solo deja usar una técnica."),
    297: ("Gafas Elegidas", 1, "Suben mucho el Ataque Especial, pero solo dejan usar una técnica."),
}

# el objeto de cada uno: hueco (un objeto que aquí no existe), nombre, femenino, dibujo (de otro objeto del juego)
DE_LA_BANDA = {
    "luffy": ("LIGHT_BALL", "Muñequera", 1, "BLACK_BELT", "La muñequera de LUFFY."),
    "zoro": ("THICK_CLUB", "Afilador", 0, "HARD_STONE", "Una piedra de afilar para ZORO."),
    "nami": ("STICK", "Barómetro", 0, "WIDE_LENS", "Un barómetro muy fino para NAMI."),
    "usopp": ("LUCKY_PUNCH", "Mira Doble", 1, "SCOPE_LENS", "Una mira de dos lentes para USOPP."),
    "sanji": ("METAL_POWDER", "Suela Dura", 1, "MUSCLE_BAND", "Unas suelas reforzadas para SANJI."),
    "chopper": ("QUICK_POWDER", "Botiquín", 0, "BIG_ROOT", "Hierbas y vendas para CHOPPER."),
    "robin": ("DEEPSEATOOTH", "Libro Viejo", 0, "RULE_BOOK", "Un libro sin título para ROBIN."),
    "franky": ("DEEPSEASCALE", "Tuerca Maestra", 1, "METAL_COAT", "Una pieza única para FRANKY."),
    "brook": ("SOUL_DEW", "Cuerdas Nuevas", 1, "METRONOME", "Cuerdas de violín para BROOK."),
}
COMO_FUNCIONA = " Si lo lleva puesto, ataca y defiende mucho mejor."


def numeros(phg):
    c = open(os.path.join(phg, "include", "constants", "items.h")).read()
    return {m[1]: int(m[2]) for m in re.finditer(r"#define ITEM_(\w+)\s+(\d+)\b", c)}


def _lineas(texto, ancho=37):
    """Hasta tres renglones del cuadro de la mochila."""
    out = [""]
    for p in texto.split():
        if len(out[-1]) + len(p) + 1 > ancho:
            out.append("")
        out[-1] = (out[-1] + " " + p).strip()
    assert len(out) <= 3, texto
    return [l + "\n" for l in out[:-1]] + [out[-1]]


def _plural(nombre):
    nombre, _, resto = nombre.partition(" de ") if " de " in nombre else nombre.partition(" del ")
    cola = {"Placa": " de Acero", "Polvo": " de Oro", "Gafas": " de Sol", "Roca": " del Rey", "Orbe": " de Vida"}[nombre] if resto else ""

    def uno(p):
        if p in ("Todo", "Súper", "Huida", "Brillo", "Plata", "Suerte", "Aguante", "Seda", "PS", "PP"):
            return p
        if p == "Gris":
            return "Grises"
        if p[-1] in "sxX." or p in ("de", "del") or not p[0].isalpha():
            return p
        if p[-1] == "z":
            return p[:-1] + "ces"
        if p[-1] in "aeiouáéó":
            return p + "s"
        for a, b in (("ón", "ones"), ("ín", "ines"), ("án", "anes")):
            if p.endswith(a):
                return p[:-2] + b
        return p + "es"
    return " ".join(uno(p) for p in nombre.split()) + cola


def _mensajes(phg, numero, cambios):
    ruta = os.path.join(phg, "files", "msgdata", "msg", "msg_%s.json" % numero)
    with open(ruta) as f:
        d = json.load(f)
    for n, texto in cambios.items():
        m = d["messages"][n]
        m.pop("garbage", None)
        m["en_US"] = texto
    with open(ruta, "w") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)


def especies_de(quien):
    """Todas las formas, trajes y estados de un tripulante."""
    return [e for e, d in combate.ESPECIES.items()
            if d.get("quien") == quien or (isinstance(d["sprite"], tuple) and d["sprite"][0].split("_")[0] == quien)]


def mejora(phg):
    """En el cálculo del daño: con su objeto puesto, +30 % de ataque y +15 % de defensa."""
    ruta = os.path.join(phg, "src", "battle", "overlay_12_0224E4FC.c")
    s = open(ruta).read()
    if "OpObjetoPropio" in s:
        return
    fila = "".join("    { ITEM_%s, SPECIES_%s },\n" % (d[0], e) for q, d in DE_LA_BANDA.items() for e in especies_de(q))
    funcion = ("// One-Piecemon: cada tripulante rinde más con su objeto puesto (objetos.py)\n"
               "static const u16 sOpObjetos[][2] = {\n" + fila + "};\n\n"
               "static BOOL OpObjetoPropio(u16 item, u16 species) {\n    u32 i;\n"
               "    for (i = 0; i < NELEMS(sOpObjetos); i++) {\n"
               "        if (sOpObjetos[i][0] == item && sOpObjetos[i][1] == species) {\n            return TRUE;\n        }\n"
               "    }\n    return FALSE;\n}\n\n")
    k = s.index("    monAtk = BattleMon_Get(ctx, battlerIdAttacker, BMON_DATA_ATK, NULL);")
    i = s.rindex("\n}\n", 0, k) + 3
    s = s[:i] + "\n" + funcion + s[i:].lstrip("\n")
    for antes, quien, cuanto, a, b in (("battlerIdAttacker", "calcAttacker", 130, "monAtk", "monSpAtk"),
                                       ("battlerIdTarget", "calcTarget", 115, "monDef", "monSpDef")):
        linea = "    %s.mod = GetItemVar(ctx, item, ITEM_VAR_MODIFIER);\n" % quien
        assert s.count(linea) == 1, s.count(linea)
        s = s.replace(linea, linea + "    if (OpObjetoPropio(item, %s.species)) {\n        %s = %s * %d / 100;\n"
                      "        %s = %s * %d / 100;\n    }\n" % (quien, a, a, cuanto, b, b, cuanto))
    if '"constants/items.h"' not in s:
        s = s.replace('#include "', '#include "constants/items.h"\n#include "', 1)
    open(ruta, "w").write(s)


def main(phg):
    num = numeros(phg)
    todo = dict(OBJETOS)
    for hueco, nombre, fem, _, texto in DE_LA_BANDA.values():
        todo[num[hueco]] = (nombre, fem, texto + COMO_FUNCIONA)
    largos = [n for n, *_ in todo.values() if len(n) > 15]
    assert not largos, largos
    _mensajes(phg, "0221", {k: _lineas(d) for k, (_, _, d) in todo.items()})
    _mensajes(phg, "0222", {k: n for k, (n, _, _) in todo.items()})
    _mensajes(phg, "0223", {k: "%s {COLOR 255}%s{COLOR 0}" % ("una" if f else "un", n) for k, (n, f, _) in todo.items()})
    _mensajes(phg, "0224", {k: _plural(n) for k, (n, _, _) in todo.items()})
    # los huecos prestados: sin el efecto que tenían y con otro dibujo
    ruta = os.path.join(phg, "files", "itemtool", "itemdata", "item_data.csv")
    filas = open(ruta).read().split("\n")
    cab = filas[0].split(",")
    huecos = {"ITEM_" + d[0] for d in DE_LA_BANDA.values()}
    for i, f in enumerate(filas):
        c = f.split(",")
        if c[0] in huecos:
            c[cab.index("holdEffect")], c[cab.index("holdEffectParam")], c[cab.index("price")] = "HOLD_EFFECT_NONE", "0", "0"
            filas[i] = ",".join(c)
    open(ruta, "w").write("\n".join(filas))
    ruta = os.path.join(phg, "src", "item.c")
    s = open(ruta).read()
    icono = r"NARC_item_icon_item_icon_\d+_NCGR, NARC_item_icon_item_icon_\d+_NCLR"
    for hueco, _, _, dibujo, _ in DE_LA_BANDA.values():
        mio = re.search(r"\[ITEM_%s\]\s*= \{[^}]*\}" % hueco, s)
        suyo = re.search(r"\[ITEM_%s\]\s*= \{[^}]*\}" % dibujo, s)
        s = s.replace(mio[0], re.sub(icono, re.search(icono, suyo[0])[0], mio[0]))
    open(ruta, "w").write(s)
    mejora(phg)
    print("objetos: %d en castellano, %d de la banda" % (len(OBJETOS), len(DE_LA_BANDA)))


if __name__ == "__main__":
    import sys
    main(sys.argv[1])
