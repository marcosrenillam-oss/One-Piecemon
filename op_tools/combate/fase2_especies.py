#!/usr/bin/env python3
"""Personajes de la Fase 2 (Isla de Alvida y Shells Town) como especies del juego, con los sprites
de combate de op_tools/sprites/tripulacion_combate.py (láminas del usuario):
  ZORO      Base Nv. 1-49 -> Asura 50 -> Rey del Infierno 70
  NAMI      East Blue Nv. 1-49 -> Posterior (Clima-Tact) 50
  KOBY      Civil Nv. 1-24 -> Recluta 25 -> Capitán (marine oficial) 60
  HELMEPPO  Civil Nv. 1-24 -> Recluta 25 -> Oficial (doble kukri) 60
  MORGAN    forma única           ALVIDA  Original Nv. 1-39 -> Sube Sube 40
  SORO, la tripulación de Alvida (Heppoko, Peppoko, Poppoko y piratas A-D) y los marines de
  Shells Town (Ripper, Rokkaku, Ukkari y soldados A-D): forma única.
Los huecos son especies vanilla de la 1.ª generación. Molde: MANKEY, como tripulacion_formas.py.
Se puede volver a ejecutar.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shanks_formas as SF

ESPADA, HAKI, NORMAL, LUCHA = "TYPE_STEEL", "TYPE_PSYCHIC", "TYPE_NORMAL", "TYPE_FIGHTING"
RAYO, CIELO, SOMBRA = "TYPE_ELECTRIC", "TYPE_FLYING", "TYPE_DARK"


def T(a, b, com):
    return "MON_TYPES(%s, %s), // %s" % (a, b, com)


def uno(nombre, simbolo, learnset, hueco, const, st, cat, texto, tipos, hab, alto, peso, color):
    return dict(nombre=nombre, simbolo=simbolo, learnset=learnset, tipos=tipos, habilidades=hab,
                alto=alto, peso=peso, color=color, formas=[(hueco, const, "", None, 1, st, cat, texto)])


PIRATA = ("sOP_PirataLevelUpLearnset", T(NORMAL, SOMBRA, "Normal / Sombra"),
          "{ ABILITY_INTIMIDATE, ABILITY_GUTS, ABILITY_PICKPOCKET }")
MARINE = ("sOP_MarineLevelUpLearnset", T(NORMAL, LUCHA, "Normal / Lucha"),
          "{ ABILITY_INNER_FOCUS, ABILITY_KEEN_EYE, ABILITY_STEADFAST }")


def pirata(nombre, simbolo, hueco, const, st, texto, alto=17, peso=700, color="BODY_COLOR_BROWN"):
    return uno(nombre, simbolo, PIRATA[0], hueco, const, st, "Pirata", texto, PIRATA[1], PIRATA[2], alto, peso, color)


def marine(nombre, simbolo, hueco, const, st, cat, texto, alto=18, peso=750):
    return uno(nombre, simbolo, MARINE[0], hueco, const, st, cat, texto, MARINE[1], MARINE[2], alto, peso, "BODY_COLOR_WHITE")


PERSONAJES = [
    dict(nombre="ZORO", simbolo="Zoro", learnset="sOP_ZoroLevelUpLearnset", tipos=T(ESPADA, HAKI, "Espada / Haki"),
         habilidades="{ ABILITY_SHARPNESS, ABILITY_GUTS, ABILITY_PRESSURE }", alto=18, peso=850, color="BODY_COLOR_GREEN",
         formas=[
             ("ODDISH", "SPECIES_OP_ZORO", "", None, 1, (90, 110, 90, 80, 60, 75), "Cazapiratas",
              "Roronoa Zoro, el cazador de\n"
              "piratas. Lucha con tres espadas,\n"
              "una en la boca, y quiere ser el\n"
              "mejor espadachín del mundo."),
             ("GLOOM", "SPECIES_OP_ZORO_ASURA", "Asura", None, 50, (100, 135, 100, 95, 75, 85), "Asura",
              "Su espíritu toma forma: tres\n"
              "cabezas y seis brazos. Ataca con\n"
              "nueve espadas a la vez y el rival\n"
              "no sabe ni de dónde le llueven."),
             ("VILEPLUME", "SPECIES_OP_ZORO_INFIERNO", "Infierno", None, 70, (110, 160, 110, 105, 90, 95), "Rey Infierno",
              "Con Enma y el Haki del\n"
              "Conquistador, sus cortes arden\n"
              "en llamas verdes. Es el estilo del\n"
              "Rey del Infierno."),
         ]),
    dict(nombre="NAMI", simbolo="Nami", learnset="sOP_NamiLevelUpLearnset", tipos=T(RAYO, CIELO, "Rayo / Cielo"),
         habilidades="{ ABILITY_PICKPOCKET, ABILITY_FOREWARN, ABILITY_STATIC }", alto=16, peso=500, color="BODY_COLOR_YELLOW",
         formas=[
             ("PSYDUCK", "SPECIES_OP_NAMI", "", None, 1, (70, 55, 60, 95, 90, 75), "Ladrona",
              "Ladrona y navegante. Sueña con\n"
              "trazar un mapa del mundo entero y\n"
              "pelea con un bastón de tres\n"
              "piezas."),
             ("GOLDUCK", "SPECIES_OP_NAMI_POSTERIOR", "Posterior", None, 50, (85, 65, 70, 110, 130, 95), "Navegante",
              "Con el Clima-Tact domina el\n"
              "tiempo: nubes, lluvia y rayos\n"
              "obedecen a la navegante de los\n"
              "Sombrero de Paja."),
         ]),
    dict(nombre="KOBY", simbolo="Koby", learnset="sOP_KobyLevelUpLearnset", tipos=T(LUCHA, HAKI, "Lucha / Haki"),
         habilidades="{ ABILITY_JUSTIFIED, ABILITY_INNER_FOCUS, ABILITY_STEADFAST }", alto=16, peso=550,
         color="BODY_COLOR_PINK",
         formas=[
             ("POLIWAG", "SPECIES_OP_KOBY", "", None, 1, (60, 50, 50, 60, 40, 50), "Grumete",
              "Un chico tímido que fregaba el\n"
              "barco de Alvida. Sueña con ser\n"
              "marine y, gracias a Luffy, se\n"
              "atreve a intentarlo."),
             ("POLIWHIRL", "SPECIES_OP_KOBY_RECLUTA", "Recluta", None, 25, (75, 75, 65, 75, 50, 65), "Recluta",
              "Recluta de la Marine en Shells\n"
              "Town. Entrena sin parar para\n"
              "cumplir su sueño de llegar a\n"
              "almirante."),
             ("POLIWRATH", "SPECIES_OP_KOBY_CAPITAN", "Capitan", None, 60, (95, 115, 90, 110, 75, 95), "Capitán",
              "Marine curtido, con capa y Haki.\n"
              "Su Soru es tan rápido que parece\n"
              "que desaparece y su puño hace\n"
              "temblar el suelo."),
         ]),
    dict(nombre="HELMEPPO", simbolo="Helmeppo", learnset="sOP_HelmeppoLevelUpLearnset", tipos=T(ESPADA, NORMAL, "Espada / Normal"),
         habilidades="{ ABILITY_INTIMIDATE, ABILITY_TECHNICIAN, ABILITY_SHARPNESS }", alto=17, peso=600,
         color="BODY_COLOR_YELLOW",
         formas=[
             ("BELLSPROUT", "SPECIES_OP_HELMEPPO", "", None, 1, (55, 55, 45, 55, 35, 40), "Niño mimado",
              "El hijo del capitán Morgan.\n"
              "Presumido y cobarde, siempre se\n"
              "escuda en su padre. Pelea a su\n"
              "manera, que no es mucho."),
             ("WEEPINBELL", "SPECIES_OP_HELMEPPO_RECLUTA", "Recluta", None, 25, (70, 75, 60, 70, 45, 55), "Recluta",
              "Recluta junto a Koby. Ya no es el\n"
              "niño mimado de antes: friega,\n"
              "entrena y aprende a ser un marine\n"
              "de verdad."),
             ("VICTREEBEL", "SPECIES_OP_HELMEPPO_OFICIAL", "Oficial", None, 60, (90, 115, 85, 105, 65, 85), "Oficial",
              "Oficial de la Marine con capa y\n"
              "gafas de sol. Sus dos kukris\n"
              "giran tan rápido que nadie le ve\n"
              "venir."),
         ]),
    uno("MORGAN", "Morgan", "sOP_MorganLevelUpLearnset", "TENTACRUEL", "SPECIES_OP_MORGAN", (110, 120, 110, 55, 50, 85),
        "Mano Hacha", "El capitán Morgan, Mano de Hacha.\n"
        "Gobierna Shells Town con puño de\n"
        "hierro y cree que su rango lo\n"
        "justifica todo.", T(ESPADA, LUCHA, "Espada / Lucha"),
        "{ ABILITY_INTIMIDATE, ABILITY_IRON_FIST, ABILITY_SHARPNESS }", 30, 2000, "BODY_COLOR_BLUE"),
    dict(nombre="ALVIDA", simbolo="Alvida", learnset="sOP_AlvidaLevelUpLearnset", tipos=T(NORMAL, LUCHA, "Normal / Lucha"),
         habilidades="{ ABILITY_THICK_FAT, ABILITY_INTIMIDATE, ABILITY_SLUSH_RUSH }", alto=22, peso=1800,
         color="BODY_COLOR_PINK",
         formas=[
             ("DODUO", "SPECIES_OP_ALVIDA", "", None, 1, (100, 95, 90, 45, 50, 70), "Maza Hierro",
              "Alvida, la de la maza de hierro.\n"
              "Capitana pirata que pregunta a\n"
              "todos quién es la más bella de los\n"
              "mares."),
             ("DODRIO", "SPECIES_OP_ALVIDA_SUBE", "Sube", None, 40, (95, 110, 95, 90, 60, 80), "Sube Sube",
              "Comió la Fruta Sube Sube y ahora\n"
              "todo le resbala: los golpes, las\n"
              "balas... y hasta sus antiguas\n"
              "pecas."),
         ]),
    uno("SORO", "Soro", "sOP_PerroLevelUpLearnset", "VENONAT", "SPECIES_OP_SORO", (60, 70, 50, 80, 30, 45), "Lobo",
        "El lobo de Helmeppo. Gruñe a todo\n"
        "el que se acerca y muerde sin\n"
        "pensarlo dos veces si su dueño se\n"
        "lo manda.", T(NORMAL, SOMBRA, "Normal / Sombra"),
        "{ ABILITY_INTIMIDATE, ABILITY_STRONG_JAW, ABILITY_RUN_AWAY }", 9, 400, "BODY_COLOR_GRAY"),
    pirata("HEPPOKO", "Heppoko", "VENOMOTH", "SPECIES_OP_HEPPOKO", (65, 65, 60, 45, 35, 45),
           "El primer oficial de Alvida. Más\n"
           "bigote que valor: si la capitana\n"
           "se enfada, es el primero en\n"
           "esconderse."),
    pirata("PEPPOKO", "Peppoko", "PARAS", "SPECIES_OP_PEPPOKO", (55, 60, 50, 60, 35, 40),
           "Pirata de Alvida con pañuelo\n"
           "morado. Se ríe de todo y presume\n"
           "de su sable, aunque casi nunca\n"
           "lo usa."),
    pirata("POPPOKO", "Poppoko", "PARASECT", "SPECIES_OP_POPPOKO", (80, 60, 70, 35, 35, 45),
           "El pirata gordo de Alvida. Come\n"
           "por tres y pega por dos. Le\n"
           "encanta la hora del rancho.", alto=16, peso=1200),
    pirata("PIRATA A", "PirataA", "SHELLDER", "SPECIES_OP_PIRATA_A", (55, 55, 50, 55, 30, 40),
           "Pirata de Alvida con pañuelo\n"
           "amarillo. Va armado con un sable\n"
           "corto."),
    pirata("PIRATA B", "PirataB", "CLOYSTER", "SPECIES_OP_PIRATA_B", (70, 65, 65, 35, 30, 45),
           "Pirata fortachón de pañuelo rojo\n"
           "a lunares. Pega fuerte, pero es\n"
           "lento."),
    pirata("PIRATA C", "PirataC", "GASTLY", "SPECIES_OP_PIRATA_C", (50, 55, 45, 65, 35, 40),
           "Pirata de pañuelo de rayas.\n"
           "Siempre sonríe enseñando los\n"
           "dientes."),
    pirata("PIRATA D", "PirataD", "HAUNTER", "SPECIES_OP_PIRATA_D", (60, 60, 55, 45, 35, 45),
           "El veterano de la tripulación de\n"
           "Alvida. Ha visto mil batallas y\n"
           "no ha ganado casi ninguna."),
    marine("RIPPER", "Ripper", "ONIX", "SPECIES_OP_RIPPER", (75, 70, 70, 50, 45, 60), "Teniente",
           "Teniente de la base de Shells\n"
           "Town. Bigote enorme y brazos\n"
           "cruzados; obedece a Morgan,\n"
           "aunque no le guste."),
    marine("ROKKAKU", "Rokkaku", "HYPNO", "SPECIES_OP_ROKKAKU", (65, 70, 65, 55, 45, 55), "Oficial",
           "Oficial de la base de Shells\n"
           "Town, con corbata verde. Hace\n"
           "lo que le mandan sin rechistar."),
    marine("UKKARI", "Ukkari", "KRABBY", "SPECIES_OP_UKKARI", (70, 65, 70, 40, 45, 55), "Oficial",
           "Oficial despistado de la base.\n"
           "Siempre llega tarde, pero\n"
           "aguanta los golpes como nadie."),
    marine("SOLDADO A", "MarineA", "KINGLER", "SPECIES_OP_MARINE_A", (55, 55, 50, 50, 30, 40), "Soldado",
           "Soldado raso de la base 153 de\n"
           "Shells Town."),
    marine("SOLDADO B", "MarineB", "HORSEA", "SPECIES_OP_MARINE_B", (70, 60, 65, 35, 30, 45), "Soldado",
           "Soldado fortachón de la base\n"
           "153. Siempre con los brazos\n"
           "cruzados."),
    marine("SOLDADO C", "MarineC", "SEADRA", "SPECIES_OP_MARINE_C", (50, 55, 45, 60, 30, 40), "Soldado",
           "Soldado joven y nervioso de la\n"
           "base 153."),
    marine("SOLDADO D", "MarineD", "TENTACOOL", "SPECIES_OP_MARINE_D", (60, 65, 55, 45, 30, 45), "Soldado",
           "Soldado musculoso de la base\n"
           "153. Entrena más que nadie."),
]
ANCLA = "#define SPECIES_OP_HIGUMA       SPECIES_JYNX\n"


def constantes():
    c = open(SF.CONSTANTES).read()
    c = re.sub(r"// ONE PIECE FASE 2 BEGIN\n.*?// ONE PIECE FASE 2 END\n", "", c, flags=re.S)
    nuevo = "// ONE PIECE FASE 2 BEGIN\n"
    for P in PERSONAJES:
        for hueco, const, suf, _, nivel, *_ in P["formas"]:
            nuevo += "#define %-32s SPECIES_%s%s\n" % (const, hueco, "" if nivel == 1 else "  // Nv. %d" % nivel)
    nuevo += "// ONE PIECE FASE 2 END\n"
    assert ANCLA in c
    c = c.replace(ANCLA, ANCLA + nuevo, 1)
    open(SF.CONSTANTES, "w").write(c)


def main():
    constantes()
    t = open(SF.ESPECIES).read()
    i, j = SF.bloque(t, "MANKEY")
    molde = t[i:j]
    molde = re.sub(r"        \.evolutions = EVOLUTION\(.*?\),\n", "", molde, flags=re.S)
    molde = re.sub(r"\s*\.eggMoveLearnset = [^\n]*\n", "\n", molde)
    molde = re.sub(r"        OVERWORLD\(.*?        \)\n", "", molde, flags=re.S)
    for P in PERSONAJES:
        formas = P["formas"]
        for n, (hueco, const, suf, _, nivel, st, cat, texto) in enumerate(formas):
            assert len(cat) <= 12, cat
            e = molde.replace("[SPECIES_MANKEY]", "[SPECIES_%s]" % hueco)
            com = "    // ONE PIECE: %s (%s %s, desde el Nv. %d)\n" % (const, P["nombre"], cat.upper(), nivel)
            for campo, v in zip(("baseHP", "baseAttack", "baseDefense", "baseSpeed", "baseSpAttack", "baseSpDefense"), st):
                e = re.sub(r"(\.%s\s*= )\d+" % campo, r"\g<1>%d" % v, e)
            e = re.sub(r"\.types = MON_TYPES\([^)]*\),[^\n]*", ".types = " + P["tipos"], e)
            e = re.sub(r"\.abilities = \{[^}]*\}", ".abilities = " + P["habilidades"], e)
            e = re.sub(r"\.expYield = [^\n]*", ".expYield = %d," % (60 + sum(st) // 6), e)
            e = re.sub(r'\.speciesName = _\("[^"]*"\)', '.speciesName = _("%s")' % P["nombre"], e)
            e = re.sub(r'\.categoryName = _\("[^"]*"\)', '.categoryName = _("%s")' % cat, e)
            e = re.sub(r"\.height = \d+", ".height = %d" % P["alto"], e)
            e = re.sub(r"\.weight = \d+", ".weight = %d" % P["peso"], e)
            e = re.sub(r"\.bodyColor = \w+", ".bodyColor = " + P["color"], e)
            e = re.sub(r"\.cryId = \w+", ".cryId = CRY_%s" % hueco, e)
            e = re.sub(r"\.natDexNum = \w+", ".natDexNum = NATIONAL_DEX_%s" % hueco, e)
            desc = "\n".join('            "%s"' % l for l in (texto.replace("\n", "\\n\n").split("\n")))
            e = re.sub(r"\.description = COMPOUND_STRING\(\n.*?\),\n", lambda m: ".description = COMPOUND_STRING(\n%s),\n" % desc, e, flags=re.S)
            for simb in ("gMonFrontPic", "gMonBackPic", "gMonPalette", "gMonShinyPalette", "gMonIcon"):
                e = e.replace("%s_OP_Luffy," % simb, "%s_OP_%s%s," % (simb, P["simbolo"], suf))
            e = e.replace("sOP_LuffyLevelUpLearnset", P["learnset"])
            e = re.sub(r"\.frontAnimId = \w+", ".frontAnimId = ANIM_V_SQUISH_AND_BOUNCE", e)
            e = re.sub(r"\.backAnimId = \w+", ".backAnimId = BACK_ANIM_V_SHAKE", e)
            e = re.sub(r"\.backPicSize = MON_COORDS_SIZE\(\d+, \d+\)", ".backPicSize = MON_COORDS_SIZE(64, 64)", e)
            if n + 1 < len(formas):
                sig = formas[n + 1]
                e = e.replace("    },\n", "        .evolutions = EVOLUTION({EVO_LEVEL, %d, %s}),\n    },\n" % (sig[4], sig[1]))
            i, j = SF.bloque(t, hueco)
            viejo = re.search(r"\.iconSprite = gMonIcon_OP_%s%s,\s*\.iconPalIndex = (\d+)" % (P["simbolo"], suf), t[i:j])
            if viejo:
                e = re.sub(r"\.iconPalIndex = \d+", ".iconPalIndex = " + viejo.group(1), e)
            k = t.rfind("\n", 0, i - 1) + 1
            if t[k:i].startswith("    // ONE PIECE: SPECIES_OP_"):
                i = k
            t = t[:i] + com + e + t[j:]
    open(SF.ESPECIES, "w").write(t)

    g = open(SF.GRAFICOS).read()
    g = re.sub(r"    // ONE PIECE FASE 2 BEGIN\n.*?    // ONE PIECE FASE 2 END\n", "", g, flags=re.S)
    ancla = '    const u8 gMonIcon_OP_Luffy[] = INCGFX_U8("graphics/pokemon/onepiece/luffy/icon.png", ".4bpp.rlfast");\n'
    assert ancla in g
    decl = "    // ONE PIECE FASE 2 BEGIN\n"
    for P in PERSONAJES:
        base = re.sub(r"(?<!^)([A-Z])", r"_\1", P["simbolo"]).lower()
        for hueco, const, suf, *_ in P["formas"]:
            d = "graphics/pokemon/onepiece/%s/" % (base + ("_" + suf.lower() if suf else ""))
            assert os.path.exists(os.path.join(SF.RAIZ, d, "anim_front.png")), d
            s = P["simbolo"] + suf
            decl += ('    const u32 gMonFrontPic_OP_%s[] = INCGFX_U32("%sanim_front.png", ".4bpp.smol");\n'
                     '    const u16 gMonPalette_OP_%s[] = INCGFX_U16("%snormal.pal", ".gbapal");\n'
                     '    const u32 gMonBackPic_OP_%s[] = INCGFX_U32("%sback.png", ".4bpp.smol");\n'
                     '    const u16 gMonShinyPalette_OP_%s[] = INCGFX_U16("%sshiny.pal", ".gbapal");\n'
                     '    const u8 gMonIcon_OP_%s[] = INCGFX_U8("%sicon.png", ".4bpp.rlfast");\n') % (
                         s, d, s, d, s, d, s, d, s, d)
    decl += "    // ONE PIECE FASE 2 END\n"
    g = g.replace(ancla, ancla + decl, 1)
    open(SF.GRAFICOS, "w").write(g)
    print("especies de la fase 2:", sum(len(P["formas"]) for P in PERSONAJES))


if __name__ == "__main__":
    main()
