"""Recetas de los muñecos de mapa (ver muneco_hgss.py): de qué muñeco del juego salen la cabeza y
el cuerpo de cada personaje, de qué color se pinta cada parte y qué señas lleva encima.
Los colores son los de las láminas del usuario."""

# rampas de color de cada muñeco del juego (hex de su paleta)
RAMPAS = {
    "beauty": dict(pelo="7b5a31,9c7329,523918,ce9431", ropa="423152,633973,7b4abd,d66384"),
    "black_belt": dict(pelo="5a636b,737b7b,313142", ropa="c6c6c6,efefef,efefff", piel="ffd6bd,de9c73"),
    "blue": dict(pelo="e7a539,ad6b00,6b2908", ropa="4a4a4a,313131"),
    "boarder": dict(gorro="efefff,d6cee7", cinta="218c4a,5abd84,314a21", ropa="efb54a,c67308"),
    "brock": dict(pelo="8c7339,5a4a21,393118,b59452", ropa="ce6300,e79429", piel="ffd6bd,de9c73"),
    "parasol_lady": dict(sombrilla="ef84a5,a55a7b", pelo="7b734a,4a4239", ropa="523139,ad9484"),
    "rancher": dict(sombrero="b57b52,735242,423129", camisa="527bce,4a528c", panuelo="c64a42", pelo="debd4a,947b52"),
    "bruno": dict(pelo="737384,4a4a63", ropa="d6d6d6,adadad,4a4a4a", piel="efbd9c,ffd6bd,ce9473"),
    "bug_catcher": dict(sombrero="dea57b,ffce9c,b58c7b<18", cinta="7ba55a,5a7b5a", piel="ce7339",
                        pelo="735a52,524242", camisa="a5adb5,dedee7", pantalon="296b73,424a52"),
    "bugsy": dict(pelo="9c73ce,7b63a5,63527b,bda5ef", ropa="639439,add68c,425a31"),
    "captain": dict(abrigo="efefff,dedede,c6c6ce,8c8c8c", traje="4a4a5a,292931,636363", oro="bd9c00,ffff5a"),
    "cashier_f": dict(pelo="7b5a52,42424a", ropa="c6525a,f77b5a", falda="638c7b,63bdb5,525a52"),
    "cheryl": dict(pelo="426b4a,314231,5a9c63,8cc673,5a8c73,315a63", lazo="846342"),
    "chuck": dict(pelo="7b7352,948c5a,5a4a42", pantalon="a55239", piel="efbd9c,de9c73,ffd6bd"),
    "clown": dict(gorro="bd9c52,ffde84,735a52", ropa="8c8cad,c6c6d6,423939", rojo="943939,d65242"),
    "cowgirl": dict(sombrero="b57b52,735242,423129", pelo="e7ad52", ropa="527bce,4a528c"),
    "dahlia": dict(pelo="292939,394252,523131,635208", adorno="d6bd00,f7d610,9c8418", ropa="4a5a9c,5a8cd6"),
    "dp_collector": dict(pelo="7b5a52,423942", ropa="4284c6,39ade7,424a84"),
    "dp_twin": dict(pelo="845a4a,5a4242,423131", ropa="e7634a,9c4a42", lazo="d6bd6b,94846b"),
    "dp_youngster": dict(gorra="42528c,5a7bc6", ropa="9c4239,d65a42"),
    "expert_m": dict(barba="efefff,c6c6d6,ada5ce", ropa="8cad5a,638442,313921"),
    "fisherman": dict(gorra="ef7363,b5524a", ropa="634a4a,423142", pelo="5a5263,313142"),
    "frontier_single_attendant": dict(gorro="427b63,52bd63,214a42,4a9c63", pelo="8c634a,524a42", piel="ffd6bd,de9c73"),
    "gardenia": dict(pelo="de8c31,9c6b31,5a4a31", ropa="529431,425a31"),
    "gentleman": dict(traje="9c7b4a,6b5242,423129", cinta="5a317b,392152", barba="c6c6ce,9494a5"),
    "giovanni": dict(traje="313131,525252", camisa="ce394a,9c2110"),
    "hiker": dict(sombrero="cead63,947329,524a10", ropa="944a39,ef5229,395239,633939,428442"),
    "jogger": dict(gorro="529c8c,396b63", cinta="efefff", ropa="4a84d6,394a8c,4a73c6,313152",
                   visera="4a84d6,394a8c,4a73c6,313152"),
    "koga": dict(pelo="637b7b,394a4a,4a6363", bufanda="d64a39,7b3952"),
    "kurt": dict(pelo="dedede,c6c6de,9494a5,636363", ropa="4a8c8c,316363,103131"),
    "lady": dict(blanco="efefff,b5b5ce", adorno="9c6394,5a5284", rosa="e784bd"),
    "lance": dict(pelo="de4a52,ad2129,6b0000", capa="292939,39425a", piel="ffd6bd,de9c73"),
    "maid": dict(pelo="6b9442,4a5a42,313939", cofia="efefff,bdb5de", ropa="bd6329,734229"),
    "mary": dict(pelo="f7849c,ce4a73,5a3152,ad295a,ffb5c6", ropa="6bbd52,9cde8c,394a39"),
    "misty": dict(pelo="ff9c29,ce6b08,633908,9c5208", ropa="d6d6e7,ada5ce,10bdc6,18949c,425a73"),
    "mom": dict(pelo="7b4242,5a3110,4a2910", cinta="bd3142,de5263", ropa="94634a,a59cad,c6c6d6"),
    "policeman": dict(uniforme="526bc6,39427b,31314a", pelo="6b524a,393131"),
    "primo": dict(pelo="52525a,423942,737384", ropa="efefff,adadc6", rojo="c64a63"),
    "professor_oak": dict(pelo="b5b5ad,73736b,949484", ropa="9c94b5,5a5a7b,d6cede", bata="efefff"),
    "pryce": dict(pelo="efefff,c6c6ce,636363,8c8c8c", ropa="5a7bad,314a73"),
    "roughneck": dict(ropa="4a5aa5,6b738c,8c8cad,39394a", piel="ffd6bd,de9c73"),
    "sailor": dict(blanco="efefff,adadb5,84849c", cuello="525a94,4a526b,7394ce", panuelo="c64a42"),
    "school_kid": dict(pelo="525263,393942,737384", ropa="426b7b,739c9c", piel="ffd6bd,dea57b"),
    "silver": dict(pelo="ce4a4a,a51839,631021,e77b7b", ropa="42426b,212942,523163,291852"),
    "suit": dict(pelo="8c7b6b,6b5a4a,423129", traje="5a6339,424221,313118"),
    "volkner": dict(pelo="e7d673,ad945a", ropa="31314a,4a5a9c,5a8cd6,39425a", piel="ffd6bd,de9c73"),
    "waiter": dict(pelo="8c5a39,523139,b5845a", piel="ffd6bd,de9c73", chaleco="313131,525263,7b7b94", camisa="efefff,adadde"),
    "youngster": dict(piel="ffd6bd,dea57b", gorra="42528c,5a7bc6", camisa="ffad21,bd7b10", pantalon="42528c,5a7bc6", pelo="524242,392929,5a3129"),
}


def R(cabeza, cuerpo=None, pc={}, pb={}, senas=(), cae=(), corte=0):
    return dict(cabeza=cabeza, cuerpo=cuerpo or cabeza, pc=pc, pb=pb, senas=list(senas), cae=list(cae), corte=corte)


# ---- señas (dirección, x, y, color, ancla) ----
def cicatriz_ojo(color="#a03038"):
    return [("d", 17, 1, color, "o"), ("d", 18, 2, color, "o"), ("l", 13, 2, color, "o")]


def tres_cicatrices():
    c = "#8c2830"
    return [("d", 17, -2, c, "o"), ("d", 17, -1, c, "o"), ("d", 18, 1, c, "o"), ("d", 18, 2, c, "o"),
            ("l", 13, -2, c, "o"), ("l", 14, 1, c, "o")]


def gafas(montura="#404858", cristal="#c8e8f8"):
    out = []
    for x in (11, 12, 13, 14, 17, 18, 19, 20):
        out.append(("d", x, -1, montura, "o"))
    out += [("d", 15, 0, montura, "o"), ("d", 16, 0, montura, "o"), ("d", 11, 0, montura, "o"),
            ("d", 20, 0, montura, "o"), ("d", 11, 1, montura, "o"), ("d", 14, 1, cristal, "o"),
            ("d", 17, 1, cristal, "o"), ("d", 20, 1, montura, "o")]
    out += [("l", x, -1, montura, "o") for x in (11, 12, 13, 14, 15, 16)]
    out += [("l", 11, 0, montura, "o"), ("l", 11, 1, montura, "o"), ("l", 14, 0, montura, "o")]
    return out


def gafas_sol(c="#202030", brillo="#8090b8"):
    out = [("d", x, y, c, "o") for x in (12, 13, 14, 17, 18, 19) for y in (0, 1)]
    out += [("d", 15, 0, c, "o"), ("d", 16, 0, c, "o"), ("d", 12, 0, brillo, "o"), ("d", 17, 0, brillo, "o")]
    out += [("l", x, y, c, "o") for x in (11, 12, 13) for y in (0, 1)] + [("l", 14, 0, c, "o"), ("l", 15, 0, c, "o")]
    return out


def nariz_roja(c="#e02838", b="#ff9098"):
    return [("d", 15, 1, b, "o"), ("d", 16, 1, c, "o"), ("d", 15, 2, c, "o"), ("d", 16, 2, c, "o"),
            ("l", 8, 1, b, "o"), ("l", 9, 1, c, "o"), ("l", 8, 2, c, "o"), ("l", 9, 2, c, "o")]


def nariz_larga(piel="#de9c73", claro="#ffd6bd", borde="#7b4242", largo=5):
    out = [("d", 15, 1, claro, "o"), ("d", 16, 1, piel, "o"), ("d", 15, 2, piel, "o"), ("d", 16, 2, borde, "o"),
           ("d", 15, 3, borde, "o")]
    for k in range(largo):
        out += [("l", 10 - k, 1, claro, "o"), ("l", 10 - k, 2, piel, "o"), ("l", 10 - k, 0, borde, "o"),
                ("l", 10 - k, 3, borde, "o")]
    out += [("l", 10 - largo, 1, borde, "o"), ("l", 10 - largo, 2, borde, "o")]
    return out


def bigote(c="#3a2a28"):
    return [("d", x, 2, c, "o") for x in (13, 14, 17, 18)] + [("d", 15, 2, c, "o"), ("d", 16, 2, c, "o"),
                                                              ("l", 10, 2, c, "o"), ("l", 11, 2, c, "o")]


def pecas(c="#b86848"):
    return [("d", 12, 1, c, "o"), ("d", 19, 1, c, "o"), ("d", 13, 2, c, "o"), ("d", 18, 2, c, "o"),
            ("l", 12, 2, c, "o")]


def barba_corta(c="#4a3830"):
    return [("d", x, 3, c, "o") for x in (14, 15, 16, 17)] + [("d", x, 2, c, "o") for x in (12, 19)] + \
           [("l", x, 3, c, "o") for x in (11, 12, 13)]


def orejas(c="#383040", dentro="#e890a0"):
    out = []
    for x0, s in ((9, 1), (22, -1)):
        out += [("du", x0, -1, c, "t"), ("du", x0, 0, c, "t"), ("du", x0 + s, -1, dentro, "t"),
                ("du", x0 + s, 0, dentro, "t"), ("du", x0 + s, -2, c, "t"), ("du", x0 + 2 * s, -1, c, "t"),
                ("du", x0 + 2 * s, 0, c, "t"), ("du", x0 + 3 * s, 0, c, "t")]
    out += [("l", 17, -1, c, "t"), ("l", 17, -2, c, "t"), ("l", 18, -1, dentro, "t"), ("l", 19, 0, c, "t"),
            ("l", 18, 0, dentro, "t")]
    return out


def gorro_alto(c="#f8f8f8", sombra="#b8c0d8", borde="#585868", alto=4):
    """Gorro de cocinero encima de la cabeza."""
    out = []
    for dirs in ("du", "l"):
        x0, x1 = (12, 19) if dirs == "du" else (12, 19)
        for y in range(-alto, 2):
            for x in range(x0, x1 + 1):
                if y == -alto and x in (x0, x1):
                    continue
                col = borde if x in (x0, x1) or y == -alto else (sombra if x >= x1 - 2 or y == 1 else c)
                out.append((dirs, x, y, col, "t"))
    return out


def corona(c="#f8d848", sombra="#b88820"):
    out = []
    for dirs in ("du", "l"):
        for x in range(12, 20):
            out += [(dirs, x, 0, c, "t"), (dirs, x, 1, sombra, "t")]
        for x in (12, 15, 16, 19):
            out += [(dirs, x, -1, c, "t")]
        out += [(dirs, 12, -2, c, "t"), (dirs, 19, -2, c, "t")]
    return out


def pluma(c="#f8f8ff", sombra="#a8b0d0"):
    out = []
    for dirs, x0 in (("d", 20), ("u", 9), ("l", 19)):
        s = 1 if dirs != "u" else -1
        out += [(dirs, x0, 2, c, "t"), (dirs, x0 + s, 1, c, "t"), (dirs, x0 + 2 * s, 0, c, "t"),
                (dirs, x0 + 3 * s, 0, sombra, "t"), (dirs, x0 + 2 * s, 1, sombra, "t"),
                (dirs, x0 + 3 * s, -1, c, "t"), (dirs, x0 + s, 2, sombra, "t")]
    return out


def cuernos(c="#d8b878", s="#8c6838"):
    out = []
    for x0, k in ((8, 1), (23, -1)):
        out += [("du", x0, 6, s, "t"), ("du", x0, 7, c, "t"), ("du", x0, 8, c, "t"), ("du", x0 + k, 9, s, "t"),
                ("du", x0 + k, 5, c, "t"), ("du", x0 + 2 * k, 5, s, "t"), ("du", x0 + k, 7, s, "t")]
    out += [("l", 19, 6, s, "t"), ("l", 20, 6, c, "t"), ("l", 21, 7, c, "t"), ("l", 21, 8, s, "t"),
            ("l", 20, 8, c, "t"), ("l", 19, 8, s, "t")]
    return out


def lunares(c="#f8f0f8"):
    return [(d, x, y, c, "t") for d, x, y in (("d", 12, 3), ("d", 17, 2), ("d", 14, 6), ("d", 20, 5), ("u", 13, 3),
                                              ("u", 19, 4), ("u", 15, 7), ("l", 13, 4), ("l", 18, 2), ("l", 16, 6))]


def rayas_gorro(c="#f8f8f8", xs=(12, 13, 18, 19), filas=(1, 2, 3, 4)):
    return [(d, x, y, c, "t") for d in "dul" for x in xs for y in filas]


def maza(c="#687080", claro="#a8b0c0", borde="#282830", palo="#8c6838"):
    """Maza de pinchos al hombro (se ve a un lado)."""
    out = []
    for dirs, x0, y0 in (("d", 23, 13), ("u", 4, 13), ("l", 22, 13)):
        for x in range(5):
            for y in range(5):
                if (x, y) in ((0, 0), (4, 4), (4, 0), (0, 4)):
                    continue
                col = borde if x in (0, 4) or y in (0, 4) else (claro if x + y < 4 else c)
                out.append((dirs, x0 + x, y0 + y, col, "t"))
        out += [(dirs, x0 + 2, y0 - 1, borde, "t"), (dirs, x0 + 5, y0 + 2, borde, "t"),
                (dirs, x0 - 1, y0 + 2, borde, "t")]
        out += [(dirs, x0 + 1, y0 + 5, palo, "t"), (dirs, x0 + 1, y0 + 6, palo, "t"), (dirs, x0, y0 + 7, palo, "t")]
    return out


def espadas(vaina="#e8e8f0", vaina2="#303040", mango="#8c2838", borde="#181820"):
    """Tres espadas a la cadera."""
    out = []
    for dirs, x0, s in (("d", 21, 1), ("u", 10, -1), ("l", 17, 1), ("r", 14, -1)):
        for k in range(5):
            out += [(dirs, x0 + s * k, 4 + k, vaina2, "o"), (dirs, x0 + s * k, 5 + k, vaina, "o")]
        out += [(dirs, x0 - s, 3, mango, "o"), (dirs, x0 - 2 * s, 2, mango, "o"), (dirs, x0, 3, borde, "o")]
    return out


def cinta_cintura(c="#3c9048", s="#285c34"):
    return [(d, x, 6, c if x < 17 else s, "o") for d in "du" for x in range(12, 20)] + \
           [("l", x, 6, c, "o") for x in range(13, 19)]


def cruz_espalda(c="#d83038"):
    return [("u", x, 5, c, "o") for x in (14, 15, 16, 17)] + [("u", x, y, c, "o") for x in (15, 16) for y in (4, 6)]


def emblema_espalda(c="#2850a0"):
    """La gaviota de la Marina, en pequeño."""
    return [("u", x, 5, c, "o") for x in (13, 14, 17, 18)] + [("u", x, 6, c, "o") for x in (15, 16)]


def rizos(c="#f0c838", claro="#f8e890", borde="#8c6820"):
    """La peluca de tirabuzones: tres rulos a cada lado de la cara."""
    bola = [".bb.", "bacb", "bccb", ".bb."]
    col = {"b": borde, "a": claro, "c": c}
    out = []
    for dirs, x0s in (("d", (7, 21)), ("u", (7, 21)), ("l", (18,))):
        for x0 in x0s:
            for alto in (-6, -2, 2):
                out += [(dirs, x0 + i, alto + j, col[ch], "o")
                        for j, f in enumerate(bola) for i, ch in enumerate(f) if ch != "."]
    return out


def camiseta(c="#f0e0b8", s="#c8b080"):
    """Camiseta de tirantes sobre un torso descubierto."""
    out = [(d, x, y, c if x < 17 else s, "o") for d in "du" for x in range(13, 19) for y in (4, 5, 6)]
    out += [(d, x, 3, c, "o") for d in "du" for x in (13, 18)]
    out += [("l", x, y, c, "o") for x in (13, 14, 15, 16) for y in (4, 5, 6)]
    return out


def cuello_piel(c="#f8f0e0", s="#c8b8a8"):
    """Cuello de piel de un abrigo."""
    out = [(d, x, 3, c if x % 2 else s, "o") for d in "du" for x in range(11, 21)]
    out += [("l", x, 3, c if x % 2 else s, "o") for x in range(12, 19)]
    return out


def pendientes(c="#f8d030"):
    return [("d", 9, 2, c, "o"), ("d", 22, 2, c, "o"), ("l", 17, 2, c, "o")]


def mechon(c="#283060"):
    """El flequillo que tapa un ojo."""
    out = [("d", x, y, c, "o") for x in (11, 12, 13, 14) for y in (-2, -1, 0)]
    return out + [("d", 12, 1, c, "o"), ("d", 13, 1, c, "o"), ("l", 11, -1, c, "o"), ("l", 11, 0, c, "o")]


PIEL_AZUL = "#90a8d8"
PIEL_GRIS = "#a8b8c8"
BLANCO = "#f0f0f8"
NEGRO = "#383848"


def escudo(x0, borde="#283870", aro="#5878c8", centro="#e8e8f0"):
    """Un escudo redondo en el brazo."""
    filas = ["..bb..", ".baab.", "baccab", "baccab", ".baab.", "..bb.."]
    col = {"b": borde, "a": aro, "c": centro}
    return [("d", x0 + i, 2 + j, col[ch], "o") for j, f in enumerate(filas) for i, ch in enumerate(f) if ch != "."]


def marine(cabeza="sailor", pc={}, pb={}, senas=()):
    return R(cabeza, "sailor", pc=pc, pb=pb, senas=list(senas) + emblema_espalda())


def oficial_marina(cabeza, pc, senas=()):
    return R(cabeza, "captain", pc=pc, senas=list(senas) + emblema_espalda())


RECETAS = {
    # ---- Villa Foosha y el monte ----
    "higuma": R("black_belt", "lance", pc={"pelo": "#3c2c28"}, pb={"capa": "#70202c", "pelo": "#4a3830"},
                senas=cicatriz_ojo() + barba_corta(), cae=["pelo"]),
    "shanks": R("silver", "lance", pc={"pelo": "#c82830"}, pb={"capa": "#2c2838", "pelo": "#e8e8f0"},
                senas=tres_cicatrices() + barba_corta("#8c3830"), cae=["pelo"]),
    "makino": R("maid", "cashier_f", pc={"pelo": "#2c6848", "cofia": "#f0c838"},
                pb={"ropa": "#d85860", "falda": "#e8e8f0"}),
    "lucky": R("boarder", "dp_collector", pc={"gorro": BLANCO, "cinta": "#3c9838"}, pb={"ropa": "#48a040"},
               senas=gafas_sol() + [(d, x, y, "#3c9838", "o") for d in "du" for x in (13, 17) for y in (4, 5, 6)]),
    "benn": R("primo", "giovanni", pc={"pelo": "#b8b8c0"}, pb={"traje": "#303450"}, cae=["pelo"]),
    "alcalde": R("fisherman", "expert_m", pc={"gorra": "#d84040"}, pb={"ropa": "#e8b830", "barba": "#d8d8e0"},
                 senas=rayas_gorro(filas=(1, 2, 3, 4, 5))),
    "gyoru": R("school_kid", "dp_collector", pc={"pelo": "#38384a", "ropa": "#38609c"}, pb={"ropa": "#3870b8"}),
    "chicken": R("maid", "cashier_f", pc={"pelo": "#383040", "cofia": "#f8f0f0"},
                 pb={"ropa": "#c84848", "falda": "#e8e0d8"}),
    "minatomo": R("brock", "dp_collector", pc={"pelo": "#403838"}, pb={"ropa": "#8c5838"}),
    "pescador": R("bug_catcher", "fisherman", pc={"sombrero": "#d8b878", "cinta": "#486890"}, pb={"ropa": "#3878a0"}),

    # ---- barco de Alvida ----
    "alvida": R("frontier_single_attendant", "lady", pc={"gorro": "#f078a8", "pelo": "#302830"},
                pb={"blanco": BLANCO, "adorno": "#d83870"}, senas=lunares() + maza(), cae=["pelo"]),
    "koby": R("bugsy", "youngster", pc={"pelo": "#f080a8"}, pb={"camisa": "#e8e8f0", "pantalon": "#3858a0"},
              senas=gafas()),
    "heppoko": R("brock", "waiter", pc={"pelo": "#383038"}, pb={"chaleco": "#3c7838", "camisa": "#689c48"}),
    "peppoko": R("jogger", "roughneck", pc={"gorro": "#804898", "visera": "#804898", "cinta": "#804898"}, pb={"ropa": "#38384a"}),
    "poppoko": R("brock", "chuck", pc={"pelo": "#303038"}, pb={"pantalon": "#3858a0"}),
    "pirata_a": R("jogger", "roughneck", pc={"gorro": "#f0c838", "visera": "#f0c838", "cinta": "#f0c838"}, pb={"ropa": "#604838"}),
    "pirata_b": R("jogger", "bruno", pc={"gorro": "#c84040", "visera": "#c84040", "cinta": "#c84040"},
                  pb={"ropa": "#d8d0c0"}, senas=lunares("#f8d8d8")),
    "pirata_c": R("jogger", "roughneck", pc={"gorro": "#3858a8", "visera": "#3858a8", "cinta": BLANCO}, pb={"ropa": "#38384a"},
                  senas=rayas_gorro(xs=(13, 18), filas=(1, 2, 3))),
    "pirata_d": R("jogger", "waiter", pc={"gorro": "#b0b0bc", "visera": "#b0b0bc", "cinta": "#b0b0bc"},
                  pb={"chaleco": "#303048", "camisa": "#484860"}),

    # ---- Shells Town ----
    "zoro": R("waiter", "waiter", pc={"pelo": "#58c048", "chaleco": "#34343c", "camisa": BLANCO}, pb={"chaleco": "#34343c", "camisa": BLANCO},
              senas=cinta_cintura() + espadas()),
    "helmeppo": R("gardenia", "suit", pc={"pelo": "#f0d860"}, pb={"traje": "#704890"}),
    "morgan": R("volkner", "captain", pc={"pelo": "#f0d060"}, senas=emblema_espalda() + [
        (d, x, y, "#a8b0c0", "o") for d in "d" for x in (13, 14, 15, 16, 17, 18) for y in (2, 3)]),
    "ripper": oficial_marina("captain", {"oro": "#e8c030"}),
    "rokkaku": oficial_marina("captain", {"oro": "#e8c030", "traje": "#387048"}, senas=bigote()),
    "ukkari": oficial_marina("sailor", {}),
    "soldado_a": marine(),
    "soldado_b": marine(senas=bigote()),
    "soldado_c": marine(pc={"cuello": "#3858a8"}),
    "soldado_d": marine(senas=barba_corta()),
    "rika": R("dp_twin", pc={"pelo": "#8c5030", "ropa": "#f0d0a0", "lazo": "#8c5030"},
              pb={"pelo": "#8c5030", "ropa": "#f0d0a0", "lazo": "#8c5030"}),
    "ririka": R("cashier_f", pc={"pelo": "#8c5838", "ropa": "#c87870", "falda": "#a86058"},
                pb={"pelo": "#8c5838", "ropa": "#c87870", "falda": "#a86058"}),

    # ---- Orange Town ----
    "buggy": R("frontier_single_attendant", "clown", pc={"gorro": "#f08028", "pelo": "#3868c8"},
               pb={"ropa": "#d83838", "gorro": "#e8b830"}, senas=nariz_roja()),
    "cabaji": R("cheryl", "koga", pc={"pelo": "#287850"}, pb={"bufanda": "#4060c0", "pelo": "#604080"}),
    "mohji": R("kurt", "waiter", pc={"pelo": "#f0f0f0"},
               pb={"chaleco": "#8c5838", "camisa": "#d8b890"}, senas=orejas("#e8e8f0", "#f0b0b8")),
    "boodle": R("kurt", "youngster", pc={"pelo": "#d8d8e0"}, pb={"camisa": "#e8c838", "pantalon": "#487848"},
                senas=gafas() + bigote("#e8e8f0")),
    "poro": R("expert_m", pc={"barba": "#e8e8f0", "ropa": "#e8e4d8"}, pb={"barba": "#e8e8f0", "ropa": "#e8e4d8"}),
    "hocker": R("bug_catcher", "cashier_f", pc={"sombrero": "#e0d0a8", "cinta": "#c0a880"},
                pb={"ropa": "#a85848", "falda": "#70483c"}),
    "pescador_o": R("fisherman", pc={"gorra": "#487898"}, pb={"gorra": "#487898", "ropa": "#5c5048"}),
    "comerciante_o": R("gentleman", pc={"traje": "#806040"}, pb={"traje": "#806040"}),
    "vendedora_o": R("cashier_f", pc={"pelo": "#a85830", "ropa": "#58a058"}, pb={"pelo": "#a85830", "ropa": "#58a058"}),
    "vecina_o": R("beauty", pc={"pelo": "#503830", "ropa": "#7090c8"}, pb={"pelo": "#503830", "ropa": "#7090c8"}),
    "nino_o": R("youngster", pc={"gorra": "#d85040"}, pb={"gorra": "#3858a0", "camisa": "#e8e8f0", "pantalon": "#3858a0"}),
    "nina_o": R("dp_twin", pc={"pelo": "#d89038", "ropa": "#f078a0"}, pb={"pelo": "#d89038", "ropa": "#f078a0"}),
    "malabarista": R("fisherman", "clown", pc={"gorra": "#d83848"}, pb={"ropa": "#c83858"},
                     senas=rayas_gorro(xs=(12, 13, 18, 19)) + nariz_roja()),
    "forzudo": R("chuck", "bruno", pc={"pelo": "#282838"}, pb={"ropa": "#d84030"}, senas=bigote("#282838")),
    "vigia": R("frontier_single_attendant", "dp_collector", pc={"gorro": "#704098", "pelo": "#c89850"},
               pb={"ropa": "#70488c"}, senas=gorro_alto("#8858b0", "#604080", "#382048", 3) +
               [("d", 15, 1, "#f8d848", "t"), ("d", 16, 3, "#f8d848", "t")]),
    "artillero": R("jogger", "sailor", pc={"gorro": "#c84038", "visera": "#c84038", "cinta": "#c84038"},
                   pb={"blanco": "#e8e8f0", "cuello": "#4858b0", "panuelo": "#4858b0"},
                   senas=[(d, x, y, "#4858b0", "o") for d in "du" for x in range(13, 19) for y in (5, 7)]),

    # ---- Villa Syrup ----
    "usopp": R("black_belt", "dp_collector", pc={"pelo": "#302830"}, pb={"ropa": "#8c6030"},
               senas=[(d, x, y, "#e8b830", "o") for d in "dul" for x in range(10, 22) for y in (-5, -4)
                      if d != "l" or x < 21] + nariz_larga(largo=3), cae=["pelo"]),
    "klahadore": R("school_kid", "giovanni", pc={"pelo": "#282830"}, pb={"traje": "#303038"}),
    "jango": R("cowgirl", "gentleman", pc={"sombrero": "#604880", "pelo": "#e8c050"}, pb={"traje": "#304070"},
               senas=gafas_sol("#d83878", "#f890c0"), cae=["pelo"]),
    "sham": R("cheryl", "koga", pc={"pelo": "#489850"}, pb={"bufanda": "#383848", "pelo": "#383848"},
              senas=orejas("#489850")),
    "buchi": R("black_belt", "chuck", pc={"pelo": "#302838"}, pb={"pantalon": "#503068"}, senas=orejas("#302838")),
    "kaya": R("beauty", "lady", pc={"pelo": "#f0d878"}, pb={"blanco": "#f8f0e8", "adorno": "#e8d8c0"}, cae=["pelo"]),
    "merry": R("professor_oak", "giovanni", pc={"pelo": "#f0f0f0"}, pb={"traje": "#383848"}, senas=cuernos()),
    "mornin": R("kurt", pc={"pelo": "#d8d8e0", "ropa": "#8c6848"}, pb={"pelo": "#d8d8e0", "ropa": "#8c6848"}),

    # ---- el Cucharón Dorado ----
    "carne": R("sailor", "sailor", pc={"blanco": BLANCO}, pb={"cuello": "#e8e8f0", "panuelo": "#d8d8e8"},
               senas=gorro_alto()),
    "johnny": R("brock", "youngster", pc={"pelo": "#483028"}, pb={"camisa": "#3858a8", "pantalon": "#283058"},
                senas=gafas_sol() + cruz_espalda()),
    "yosaku": R("jogger", "waiter", pc={"gorro": "#387838", "visera": "#387838", "cinta": "#e8e8f0"},
                pb={"chaleco": "#387838", "camisa": "#d8d8c8"}),
    "sanji": R("volkner", "giovanni", pc={"pelo": "#f0d048"}, pb={"traje": "#282830"},
               senas=[("d", x, y, "#f0d048", "o") for x in (16, 17, 18, 19) for y in (-1, 0)] +
               [("d", 17, 1, "#d8b030", "o"), ("d", 18, 1, "#d8b030", "o")]),
    "mihawk": R("frontier_single_attendant", "lance", pc={"gorro": "#302830", "pelo": "#282030"},
                pb={"capa": "#601828", "pelo": "#302830"}, senas=pluma() + barba_corta("#282030")),
    "marino_a": R("jogger", "bruno", pc={"gorro": "#c88830", "visera": "#c88830", "cinta": "#c88830"}, pb={"ropa": "#38384a"}),
    "marino_b": R("chuck", "bruno", pc={"pelo": "#282830"}, pb={"ropa": "#6c4c38"}, senas=barba_corta("#282830")),
    "marino_c": R("jogger", "roughneck", pc={"gorro": "#a0a0b0", "visera": "#a0a0b0", "cinta": "#e8e8f0"}, pb={"ropa": "#38384a"}),
    "marino_d": R("brock", "bruno", pc={"pelo": "#383040"}, pb={"ropa": "#604860"}),
    "marino_e": R("jogger", "waiter", pc={"gorro": "#806050", "visera": "#806050", "cinta": "#e8e8f0"},
                  pb={"chaleco": "#403838", "camisa": "#a89070"}),
    "marino_f": R("jogger", "roughneck", pc={"gorro": "#605080", "visera": "#605080", "cinta": "#a898c8"}, pb={"ropa": "#383860"}),
    "valeria": R("beauty", "lady", pc={"pelo": "#f080a8"}, pb={"blanco": BLANCO, "adorno": "#484870"}, cae=["pelo"]),
    "krieg": R("silver", "lance", pc={"pelo": "#70489c"}, pb={"capa": "#e0b830", "pelo": "#70489c"},
               senas=barba_corta("#503070"), cae=["pelo"]),
    "zeff": R("sailor", "sailor", pc={"blanco": BLANCO}, pb={"cuello": "#e8e8f0", "panuelo": "#d83838"},
              senas=gorro_alto(alto=7) + bigote("#e8c050")),
    "gin": R("jogger", "waiter", pc={"gorro": "#d8d8c8", "visera": "#d8d8c8", "cinta": "#486848"},
             pb={"chaleco": "#344830", "camisa": "#506848"}),
    "patty": R("jogger", "chuck", pc={"gorro": "#3870c0", "visera": "#3870c0", "cinta": "#3870c0"}, pb={"pantalon": "#e8e8f0"},
               senas=bigote("#282830")),
    "pearl": R("jogger", "chuck", pc={"gorro": BLANCO, "visera": BLANCO, "cinta": "#3858b0"}, pb={"pantalon": "#3858b0"},
               senas=escudo(5) + escudo(21)),

    # ---- isla Conomi ----
    "arlong": R("black_belt", "bruno", pc={"pelo": "#282838", "piel": "#8898b8"}, pb={"ropa": "#e8b030", "piel": "#8898b8"},
                senas=nariz_larga("#8898b8", "#a8b8d8", "#485878", 4), cae=["pelo"]),
    "hachi": R("pryce", "chuck", pc={"pelo": "#c8b8d8"}, pb={"pantalon": "#304868", "piel": "#f0a090"}),
    "kuroobi": R("black_belt", "roughneck", pc={"pelo": "#282838", "piel": PIEL_AZUL}, pb={"ropa": "#383048", "piel": PIEL_AZUL},
                 senas=gorro_alto("#282838", "#282838", "#181828", 2), cae=["pelo"]),
    "chew": R("volkner", "waiter", pc={"pelo": "#f0d860", "piel": PIEL_AZUL},
              pb={"chaleco": "#383840", "camisa": "#e8e0d0", "piel": PIEL_AZUL}),
    "nami": R("misty", pc={"pelo": "#f08828", "ropa": "#e8e8f0"}, pb={"pelo": "#f08828", "ropa": "#3870c0"}),
    "nojiko": R("mom", "beauty", pc={"pelo": "#3868b0", "cinta": "#d83848"}, pb={"ropa": "#485878", "pelo": "#3868b0"}),
    "genzo": R("policeman", pc={"uniforme": "#807038", "pelo": "#38302c"},
               pb={"uniforme": "#807038", "pelo": "#38302c"}, senas=bigote()),
    "nako": R("professor_oak", pc={"pelo": "#e8e8f0"}, pb={"pelo": "#e8e8f0", "ropa": "#c8c8b8"},
              senas=bigote("#e8e8f0")),
    "chabo": R("youngster", pc={"gorra": "#5c4030"}, pb={"camisa": "#d8d0c0", "pantalon": "#5c4838", "gorra": "#5c4838"}),
    "aldeano_a": R("bug_catcher", "youngster", pc={"sombrero": "#e8c060", "cinta": "#a86838"},
                   pb={"camisa": "#e8e0c8", "pantalon": "#8c6038"}),
    "aldeano_b": R("jogger", "bruno", pc={"gorro": "#483830", "visera": "#483830", "cinta": "#f0f0f8"}, pb={"ropa": "#686058"}),
    "aldeana_a": R("cashier_f", pc={"pelo": "#8c5030", "ropa": "#d88868", "falda": "#b86850"},
                   pb={"pelo": "#8c5030", "ropa": "#d88868", "falda": "#b86850"}),
    "aldeana_b": R("maid", pc={"pelo": "#484038", "cofia": "#f0e8c8", "ropa": "#789070"},
                   pb={"pelo": "#789070", "cofia": "#f0e8c8", "ropa": "#789070"}),
    "nezumi": marine("sailor", senas=orejas("#f0f0f8", "#f0b0b8") + bigote("#282830")),
    "pudding": oficial_marina("volkner", {"pelo": "#f0c838"}),
    "gyojin_a": R("school_kid", "youngster", pc={"pelo": "#283058", "piel": PIEL_AZUL},
                  pb={"camisa": "#e8b830", "pantalon": "#383060", "piel": PIEL_AZUL}),
    "gyojin_b": R("black_belt", "roughneck", pc={"pelo": "#403060", "piel": "#9c90c0"},
                  pb={"ropa": "#a83848", "piel": "#9c90c0"}, cae=["pelo"]),
    "gyojin_c": R("chuck", "bruno", pc={"pelo": "#e8e0d0"}, pb={"ropa": "#e88028", "piel": "#e8d8b8"}),
    "gyojin_d": R("frontier_single_attendant", "waiter", pc={"gorro": "#8090d8", "pelo": "#8090d8", "piel": PIEL_AZUL},
                  pb={"chaleco": "#58386c", "camisa": "#704888", "piel": PIEL_AZUL}),
    "gyojin_e": R("lance", "youngster", pc={"pelo": "#3858c0", "capa": "#3858c0", "piel": PIEL_AZUL},
                  pb={"camisa": "#e8b830", "pantalon": "#283058", "piel": PIEL_AZUL}),

    # ---- Loguetown ----
    "smoker": oficial_marina("suit", {"pelo": "#e8e8f0"}, senas=[("d", 13, 2, "#a86838", "o"),
              ("d", 12, 2, "#c88848", "o"), ("d", 11, 2, "#f8f8f8", "o"), ("l", 9, 2, "#a86838", "o"),
              ("l", 8, 2, "#c88848", "o"), ("l", 7, 2, "#f8f8f8", "o")]),
    "tashigi": R("mom", "youngster", pc={"pelo": "#283068", "cinta": "#283068"},
                 pb={"camisa": "#e8e8f0", "pantalon": "#3858a0"}, senas=gafas("#a83848")),
    "carmen": R("mary", "beauty", pc={"pelo": "#c83030", "ropa": "#f0c030"}, pb={"ropa": "#d83038", "pelo": "#c83030"},
                cae=["pelo"]),
    "jose": R("brock", "dp_collector", pc={"pelo": "#5c3828"}, pb={"ropa": "#e8e8f0"}, senas=bigote()),
    "leo": R("sailor", "youngster", pc={"blanco": BLANCO}, pb={"camisa": "#e8e8f0", "pantalon": "#3858a0"},
             senas=[("d", x, -2, "#e8b848", "o") for x in (11, 12, 19, 20)] + gafas("#806040")),
    "daddy": R("cowgirl", "gentleman", pc={"sombrero": "#384878", "pelo": "#e8b848"}, pb={"traje": "#304070"},
               senas=barba_corta("#e8b848"), cae=["pelo"]),
    "carol": R("dp_twin", pc={"pelo": "#f0d060", "ropa": "#f080a0"}, pb={"pelo": "#f0d060", "ropa": "#f080a0"}),
    "dragon": R("maid", "lance", pc={"pelo": "#486830", "cofia": "#486830"}, pb={"capa": "#486830", "pelo": "#304820"},
                senas=[("d", 17, 1, "#a02830", "o"), ("d", 18, 0, "#a02830", "o"), ("d", 18, 2, "#a02830", "o")],
                cae=["pelo"]),
    "marinero": R("sailor", pc={"cuello": "#3858b0"}, pb={"cuello": "#3858b0"}),
    "oficial": R("captain", pc={"oro": "#e8c030", "traje": "#283058"}, pb={"oro": "#e8c030", "traje": "#283058"}),
    "guardia": R("policeman", pc={"uniforme": "#384878"}, pb={"uniforme": "#384878"}),
    "estibador": R("jogger", "chuck", pc={"gorro": "#c83838", "visera": "#c83838", "cinta": "#c83838"}, pb={"pantalon": "#38486c"}),
    "dama": R("beauty", "lady", pc={"pelo": "#e8c060"}, pb={"blanco": "#9858b0", "adorno": "#603878"}),
    "mercader": R("bug_catcher", "gentleman", pc={"sombrero": "#789048", "cinta": "#586830"},
                  pb={"traje": "#806038"}, senas=bigote("#8c5830")),
    "ipponmatsu": R("brock", "dp_collector", pc={"pelo": "#303038"}, pb={"ropa": "#385888"}, senas=bigote("#282830")),
    "ipponume": R("cashier_f", pc={"pelo": "#8c5838", "ropa": "#c84858", "falda": "#e8e8f0"},
                  pb={"pelo": "#8c5838", "ropa": "#c84858", "falda": "#e8e8f0"}),
    "sapi": R("jogger", "dp_collector", pc={"gorro": "#283858", "visera": "#283858", "cinta": "#e8e8f0"}, pb={"ropa": "#38587c"}),
    "hangar": R("cowgirl", "gentleman", pc={"sombrero": "#70443c", "pelo": "#503028"}, pb={"traje": "#70303c"}),
    "raoul": R("professor_oak", "youngster", pc={"pelo": "#e8e8f0"}, pb={"camisa": "#e8e0c8", "pantalon": "#8c6038"},
               senas=bigote("#e8e8f0") + barba_corta("#e8e8f0")),
    "yu": R("dp_twin", pc={"pelo": "#5c3428", "lazo": "#e03040", "ropa": "#e8e8f0"},
            pb={"pelo": "#5c3428", "ropa": "#e8e8f0", "lazo": "#e03040"},
            senas=[("du", x, y, "#e03040", "t") for x, y in ((11, -1), (12, 0), (13, -1), (18, -1), (19, 0), (20, -1))]),
    "packi": R("jogger", "bruno", pc={"gorro": "#783868", "visera": "#783868", "cinta": "#783868"}, pb={"ropa": "#484850"},
               senas=bigote("#282830")),
    "koze": R("jogger", "youngster", pc={"gorro": "#687038", "visera": "#687038", "cinta": "#687038"},
              pb={"camisa": "#a85038", "pantalon": "#5c4830", "gorra": "#5c4830"}),

    # ---- Monte Colubo ----
    "garp": R("professor_oak", "captain", pc={"pelo": "#e8e8f0"}, senas=barba_corta("#e8e8f0") + emblema_espalda() +
              [("d", 18, 1, "#a05048", "o"), ("d", 18, 2, "#a05048", "o")]),
    "dadan": R("beauty", "chuck", pc={"pelo": "#e87828"}, pb={"pantalon": "#384870"}, cae=["pelo"],
               senas=[("d", x, y, "#e8e8f0", "o") for x in range(12, 20) for y in (4, 5)]),
    "ace": R("black_belt", "chuck", pc={"pelo": "#282830"}, pb={"pantalon": "#383848"}, senas=pecas()),
    "sabo": R("cowgirl", "gentleman", pc={"sombrero": "#282c48", "pelo": "#f0d060"}, pb={"traje": "#2850a0"},
              senas=gorro_alto("#343858", "#282c48", "#181830", 3) +
              [(d, x, y, "#70b8f0", "t") for d in "d" for x in (13, 14, 17, 18) for y in (2, 3)], cae=["pelo"]),
    "dogra": R("fisherman", "dp_collector", pc={"gorra": "#e0d0a0"}, pb={"ropa": "#80483c"}, senas=bigote("#282830")),
    "magra": R("black_belt", "chuck", pc={"pelo": "#282830"}, pb={"pantalon": "#484858"},
               senas=[("d", x, y, "#e8e8f0", "o") for x in range(12, 20) for y in (4, 5)] + bigote(), cae=["pelo"]),

    # ---- Cabos Gemelos ----
    "crocus": R("kurt", "youngster", pc={"pelo": "#f0f0f0"}, pb={"camisa": "#f0c830", "pantalon": "#383848"},
                senas=gafas() + bigote("#f0f0f0") + barba_corta("#f0f0f0")),
    "mr9": R("volkner", "lance", pc={"pelo": "#c86820"}, pb={"capa": "#287040", "pelo": "#287040"}, senas=corona()),
    "vivi": R("beauty", "lady", pc={"pelo": "#68b8e8"}, pb={"blanco": BLANCO, "adorno": "#385888"}, cae=["pelo"]),
}

# Luffy: su sombrero de paja, chaleco rojo y pantalón azul; debajo asoma el pelo revuelto
def pelo_de_luffy(c="#282430", luz="#504860", salvaje=False):
    out = [("d", x, -1, c, "o") for x in (11, 12, 14, 18, 19, 20)] + [("d", x, -2, c, "o") for x in range(11, 21)]
    out += [("d", x, y, c, "o") for x in (10, 11, 20, 21) for y in (-1, 0)] + [("d", 13, -2, luz, "o"),
                                                                             ("d", 17, -2, luz, "o")]
    out += [("u", x, y, c, "o") for x in range(11, 21) for y in (-2, -1, 0)]
    out += [("u", x, 1, c, "o") for x in (11, 12, 14, 15, 16, 18, 20)] + [("u", x, -1, luz, "o") for x in (13, 17)]
    out += [("l", x, y, c, "o") for x in (17, 18, 19, 20) for y in (-2, -1, 0, 1)]
    out += [("l", x, -2, c, "o") for x in range(11, 17)] + [("l", 12, -1, c, "o"), ("l", 15, -1, c, "o"),
                                                           ("l", 21, -1, c, "o"), ("l", 18, -1, luz, "o")]
    if salvaje:                                        # el pelo blanco asoma por encima del ala
        for x, y in ((6, -6), (7, -5), (8, -5), (7, -4), (24, -5), (25, -6), (23, -4), (24, -4), (9, -3), (22, -3),
                     (8, -2), (23, -2), (9, -1), (22, -1), (9, 0), (22, 0), (10, 1), (21, 1)):
            out.append(("dul", x, y, c, "o"))
    return out


def _luffy(piel="#e8a878", camisa="#d83030", pantalon="#3868b8", pelo="#282430", luz="#504860", salvaje=False):
    return R("bug_catcher", "youngster",
             pc={"sombrero": "#f0c048", "cinta": "#d02830", "piel": piel, "pelo": pelo},
             pb={"camisa": camisa, "pantalon": pantalon, "gorra": pantalon},
             senas=pelo_de_luffy(pelo, luz, salvaje) +
             [("d", 17, 2, "#a03038", "o"), ("d", 18, 2, "#a03038", "o"), ("l", 13, 2, "#a03038", "o")])


# las cinco formas, como en sus láminas: (receta, efectos)
RECETAS.update({
    # ---- Whiskey Peak ----
    "igaram": R("professor_oak", "lance", pc={"pelo": "#f0c838"}, pb={"capa": "#781c30", "pelo": "#e8e8f0"},
                senas=rizos() + bigote("#302018"), cae=["pelo"]),
    "missmonday": R("brock", "youngster", pc={"pelo": "#f070a0", "piel": "#b87848"},
                    pb={"camisa": "#f0e0b8", "pantalon": "#b89060", "piel": "#b87848"}, senas=pendientes()),
    "mr5": R("frontier_single_attendant", "captain", pc={"gorro": "#282028", "pelo": "#302830", "piel": "#8c5838"},
             pb={"abrigo": "#782838", "traje": "#383040", "oro": "#c8a040"}, senas=gafas_sol()),
    "valentine": R("parasol_lady", pc={"sombrilla": "#f8d030", "pelo": "#f0d868", "ropa": "#f8f0a0"},
                   pb={"sombrilla": "#f8d030", "pelo": "#f0d868", "ropa": "#f8f0a0"}),
    "robin": R("cowgirl", "lance", pc={"sombrero": "#f0f0f8", "pelo": "#201c30"},
               pb={"capa": "#583088", "pelo": "#38305c"}, cae=["pelo"]),
    "russell": R("koga", "lance", pc={"pelo": "#4c2c6c"}, pb={"capa": "#382458", "pelo": "#58407c"},
                 senas=cuello_piel() + espadas()),
    "mira": R("mary", "youngster", pc={"pelo": "#e85878", "ropa": "#f0a0b0"},
              pb={"camisa": "#304060", "pantalon": "#e8dcc0"}, senas=pendientes()),
    "kato": R("rancher", "rancher", pc={"sombrero": "#704828", "pelo": "#c89048", "panuelo": "#b06838", "camisa": "#885838"},
              pb={"sombrero": "#704828", "camisa": "#885838", "panuelo": "#b06838"}, senas=barba_corta()),
    "vela": R("beauty", "captain", pc={"pelo": "#283068"}, pb={"abrigo": "#283458", "traje": "#202838"},
              senas=cuello_piel() + mechon(), cae=["pelo"]),
    "tabernero_w": R("fisherman", "waiter", pc={"gorra": "#c87838"}, pb={"chaleco": "#8c5030", "camisa": "#f0e0c0"},
                     senas=bigote()),
    "vecina_w": R("cowgirl", "cashier_f", pc={"sombrero": "#c8a060", "pelo": "#5c3828"},
                  pb={"ropa": "#c85040", "falda": "#e8d8b0"}),
    "vecino_w": R("rancher", pc={"sombrero": "#a87848", "camisa": "#589048", "panuelo": "#d8c048", "pelo": "#503828"},
                  pb={"sombrero": "#a87848", "camisa": "#589048", "panuelo": "#d8c048", "pelo": "#503828"}),
    "nina_w": R("dp_twin", pc={"pelo": "#704028", "ropa": "#68a8d8"}, pb={"pelo": "#704028", "ropa": "#68a8d8"}),
})

LUFFY = {
    "base": (_luffy(), {}),
    "g2": (_luffy(piel="#f08878"), dict(vapor=("#ffd8e0", "#e87890"))),
    "g3": (_luffy(), dict(punos=("#ffd6bd", "#de9c73", "#7b4242"))),
    "g4": (_luffy(camisa="#b82838"), dict(vapor=("#e8d0ff", "#9868c8"), haki=("#702838", "#382030", "#181018"))),
    "g5": (_luffy(camisa="#e8e4f8", pantalon="#b8b0e0", pelo="#f8f8ff", luz="#c8c8e8", salvaje=True),
           dict(vapor=("#f8f0ff", "#b090e0"), mas_vapor=True)),
}

# ---- Isla de Drum: la gente, con la ropa de abrigo de sus láminas ----
def gorro_piel(c="#f4f4fc", sombra="#b0b8d0", borde="#484858", alto=2):
    """Gorro de pelo blanco."""
    return gorro_alto(c, sombra, borde, alto)


def afro(c="#262228", luz="#484050"):
    out = []
    for dirs in "du":
        for x in range(8, 24):
            for y in range(-5, 1):
                if (x in (8, 23) and y in (-5, 0)) or (x in (9, 22) and y == -5):
                    continue
                out.append((dirs, x, y, luz if (x + y) % 5 == 0 else c, "o"))
    out += [("l", x, y, luz if (x + y) % 5 == 0 else c, "o") for x in range(9, 23) for y in range(-5, 0)]
    return out


RECETAS.update({
    "kureha": R("beauty", "lady", pc={"pelo": "#e8d888"}, pb={"blanco": "#8868a8", "adorno": "#503878"},
                senas=gafas_sol("#305078", "#90c0e8"), cae=["pelo"]),
    "hiriluk": R("kurt", "gentleman", pc={"pelo": "#e8e8f0"}, pb={"traje": "#303058"},
                 senas=gorro_alto("#282850", "#181830", "#101018", 5) + barba_corta("#d8d8e8")),
    "maria": R("maid", "lady", pc={"pelo": "#885030", "cofia": "#a86840"},
               pb={"blanco": "#c85868", "adorno": "#f0e8e0"}),
    "isshi": R("professor_oak", pc={"pelo": "#303038", "ropa": "#e0e4f0"}, pb={"ropa": "#e0e4f0"},
               senas=gafas() + gorro_piel()),
    "dalton": R("black_belt", "captain", pc={"pelo": "#285838"},
                pb={"abrigo": "#2c5838", "traje": "#303858", "oro": "#905830"}, senas=cuernos("#f0e8d0", "#a89878")),
    "wapol": R("roughneck", "bruno", pc={"ropa": "#903858", "piel": "#c8c0cc"}, pb={"ropa": "#903858"},
               senas=gorro_piel() + corona() + bigote("#402858")),
    "chess": R("clown", "captain", pc={"gorro": "#e8e8f0", "ropa": "#383068", "rojo": "#383068"},
               pb={"abrigo": "#383068", "traje": "#e8e8f0", "oro": "#e8e8f0"}),
    "kuromarimo": R("brock", "expert_m", pc={"pelo": "#262228"}, pb={"ropa": "#687048", "barba": "#e8dcc0"},
                    senas=afro()),
    "soldado_dr": R("policeman", pc={"uniforme": "#2868c0"}, pb={"uniforme": "#2868c0"}, senas=gorro_piel()),
    "aldeano_dr": R("fisherman", "dp_collector", pc={"gorra": "#486898", "pelo": "#503828"},
                    pb={"ropa": "#486898"}, senas=barba_corta()),
    "aldeano_dr2": R("jogger", "youngster", pc={"gorro": "#f0e8d8", "cinta": "#a85040", "visera": "#f0e8d8"},
                     pb={"camisa": "#805838", "pantalon": "#484048"}),
    "aldeana_dr": R("maid", pc={"pelo": "#704830", "cofia": "#f0f0f8", "ropa": "#9878b8"},
                    pb={"cofia": "#f0f0f8", "ropa": "#9878b8"}),
    "aldeana_dr2": R("cashier_f", pc={"pelo": "#784828", "ropa": "#388058", "falda": "#e8e0d0"},
                     pb={"ropa": "#388058", "falda": "#e8e0d0"}, senas=cuello_piel()),
    "nino_dr": R("dp_youngster", pc={"gorra": "#5890d0", "ropa": "#6888b8"}, pb={"gorra": "#5890d0", "ropa": "#6888b8"}),
    "nina_dr": R("dp_twin", pc={"pelo": "#885030", "ropa": "#e88098", "lazo": "#f8f8ff"},
                 pb={"pelo": "#885030", "ropa": "#e88098", "lazo": "#f8f8ff"}),
})
