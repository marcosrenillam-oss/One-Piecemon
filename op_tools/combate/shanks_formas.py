#!/usr/bin/env python3
"""Las 4 formas de SHANKS como especies que evolucionan por nivel (lámina del usuario
op_tools/sprites/referencias/shanks_combate_formas.webp, "Evolución / formas de Shanks"):
  SHANKS (base) Nv. 1-49 -> HAKI 50 -> HAKI AVANZADO 70 -> EMPERADOR 85

Reutiliza los huecos de especie (include/constants/species.h):
  SPECIES_OP_SHANKS = SCYTHER, _HAKI = SCIZOR, _HAKI_AV = KLEAVOR, _EMPERADOR = PINSIR
Toma la entrada de LUFFY base de gen_1_families.h como molde (es un personaje, no un
Pokémon) y escribe las de Shanks encima de las de esos Pokémon; declara sus gráficos en
src/data/graphics/pokemon.h. Se puede volver a ejecutar: reescribe siempre lo mismo.

Estadísticas de la lámina: ATQ, DEF, VEL, ESP (ataque especial) y RES (defensa especial);
los PS no salen en la lámina y se ponen a juego.
"""
import os, re

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
ESPECIES = os.path.join(RAIZ, "src/data/pokemon/species_info/gen_1_families.h")
GRAFICOS = os.path.join(RAIZ, "src/data/graphics/pokemon.h")
CONSTANTES = os.path.join(RAIZ, "include/constants/species.h")

# hueco, constante, sufijo de los símbolos, carpeta, nivel, (PS, ATQ, DEF, VEL, ESP, RES), categoría, texto
FORMAS = [
    ("SCYTHER", "SPECIES_OP_SHANKS", "", "shanks", 1, (90, 110, 95, 105, 80, 90), "Pelirrojo",
     "Capitán de los Piratas del Pelirrojo.\n"
     "Se juega la vida por sus amigos y le\n"
     "basta una mirada para que un rey del\n"
     "mar huya con el rabo entre las aletas."),
    ("SCIZOR", "SPECIES_OP_SHANKS_HAKI", "Haki", "shanks_haki", 50, (100, 135, 105, 120, 95, 110), "Haki",
     "Envuelve el sable en Haki de\n"
     "Armadura y adivina cada golpe con el\n"
     "de Observación. Un aura roja le\n"
     "rodea cuando lucha en serio."),
    ("KLEAVOR", "SPECIES_OP_SHANKS_HAKI_AV", "HakiAv", "shanks_haki_av", 70, (110, 160, 120, 140, 115, 130), "Haki Av.",
     "Su Haki sale del cuerpo y rompe por\n"
     "dentro lo que toca sin rozarlo. Los\n"
     "rayos rojos que lo rodean parten el\n"
     "cielo en dos."),
    ("PINSIR", "SPECIES_OP_SHANKS_EMPERADOR", "Emperador", "shanks_emperador", 85, (125, 185, 135, 155, 140, 155), "Emperador",
     "Uno de los Cuatro Emperadores del\n"
     "mar. Su Haki del Conquistador derriba\n"
     "a flotas enteras y su espada, Gryphon,\n"
     "corta incluso el Haki de los demás."),
]
SPECIES = {f[0]: f[1] for f in FORMAS}
SIGUIENTE = {f[0]: (FORMAS[i + 1][1], FORMAS[i + 1][4]) for i, f in enumerate(FORMAS[:-1])}


def bloque(t, hueco):
    """(inicio, fin) de la entrada '    [SPECIES_X] =\\n    {...\\n    },\\n'."""
    i = t.index("    [SPECIES_%s] =\n    {\n" % hueco)
    j = t.index("\n    },\n", i) + len("\n    },\n")
    return i, j


def constantes():
    c = open(CONSTANTES).read()
    if "SPECIES_OP_SHANKS " in c:
        return
    ancla = "#define SPECIES_OP_LUFFY_G5     SPECIES_ANNIHILAPE  // Gear Fifth (Nv. 85)\n"
    assert ancla in c
    nuevo = ancla + (
        "#define SPECIES_OP_SHANKS            SPECIES_SCYTHER\n"
        "#define SPECIES_OP_SHANKS_HAKI       SPECIES_SCIZOR    // Haki (Nv. 50)\n"
        "#define SPECIES_OP_SHANKS_HAKI_AV    SPECIES_KLEAVOR   // Haki Avanzado (Nv. 70)\n"
        "#define SPECIES_OP_SHANKS_EMPERADOR  SPECIES_PINSIR    // Emperador (Nv. 85)\n")
    open(CONSTANTES, "w").write(c.replace(ancla, nuevo, 1))


def main():
    constantes()
    t = open(ESPECIES).read()
    i, j = bloque(t, "MANKEY")
    molde = t[i:j]
    molde = re.sub(r"        \.evolutions = EVOLUTION\(.*?\),\n", "", molde, flags=re.S)
    molde = re.sub(r"\s*\.eggMoveLearnset = [^\n]*\n", "\n", molde)
    molde = re.sub(r"        OVERWORLD\(.*?        \)\n", "", molde, flags=re.S)   # no hay acompañantes
    for hueco, const, suf, carpeta, nivel, st, cat, texto in FORMAS:
        e = molde.replace("[SPECIES_MANKEY]", "[SPECIES_%s]" % hueco)
        com = "    // ONE PIECE: %s (SHANKS %s, desde el Nv. %d)\n" % (const, cat.upper(), nivel)
        for campo, v in zip(("baseHP", "baseAttack", "baseDefense", "baseSpeed", "baseSpAttack", "baseSpDefense"), st):
            e = re.sub(r"(\.%s\s*= )\d+" % campo, r"\g<1>%d" % v, e)
        e = re.sub(r"\.types = MON_TYPES\([^)]*\),[^\n]*", ".types = MON_TYPES(TYPE_STEEL, TYPE_PSYCHIC), // Espada / Haki", e)
        e = re.sub(r"\.abilities = \{[^}]*\}", ".abilities = { ABILITY_SHARPNESS, ABILITY_NONE, ABILITY_INTIMIDATE }", e)
        e = re.sub(r"\.expYield = [^\n]*", ".expYield = %d," % (120 + nivel * 2), e)
        e = re.sub(r'\.speciesName = _\("[^"]*"\)', '.speciesName = _("SHANKS")', e)
        e = re.sub(r'\.categoryName = _\("[^"]*"\)', '.categoryName = _("%s")' % cat, e)
        e = re.sub(r"\.height = \d+", ".height = 19", e)
        e = re.sub(r"\.weight = \d+", ".weight = 820", e)
        e = re.sub(r"\.bodyColor = \w+", ".bodyColor = BODY_COLOR_RED", e)
        e = re.sub(r"\.cryId = \w+", ".cryId = CRY_%s" % hueco, e)
        e = re.sub(r"\.natDexNum = \w+", ".natDexNum = NATIONAL_DEX_%s" % hueco, e)
        desc = "\n".join('            "%s"' % l for l in (texto.replace("\n", "\\n\n").split("\n")))
        e = re.sub(r"\.description = COMPOUND_STRING\(\n.*?\),\n", lambda m: ".description = COMPOUND_STRING(\n%s),\n" % desc, e, flags=re.S)
        for simb in ("gMonFrontPic", "gMonBackPic", "gMonPalette", "gMonShinyPalette", "gMonIcon"):
            e = e.replace("%s_OP_Luffy," % simb, "%s_OP_Shanks%s," % (simb, suf))
        e = e.replace("sOP_LuffyLevelUpLearnset", "sOP_ShanksLevelUpLearnset")
        e = re.sub(r"\.frontAnimId = \w+", ".frontAnimId = ANIM_H_SLIDE", e)
        e = re.sub(r"\.backAnimId = \w+", ".backAnimId = BACK_ANIM_H_SLIDE", e)
        e = re.sub(r"\.backPicSize = MON_COORDS_SIZE\(\d+, \d+\)", ".backPicSize = MON_COORDS_SIZE(64, 64)", e)
        if hueco in SIGUIENTE:
            sig, nv = SIGUIENTE[hueco]
            e = e.replace("    },\n", "        .evolutions = EVOLUTION({EVO_LEVEL, %d, %s}),\n    },\n" % (nv, sig))
        i, j = bloque(t, hueco)
        viejo = re.search(r"\.iconSprite = gMonIcon_OP_Shanks%s,\s*\.iconPalIndex = (\d+)" % suf, t[i:j])
        if viejo:                                    # la paleta del icono la elige shanks_combate.py
            e = re.sub(r"\.iconPalIndex = \d+", ".iconPalIndex = " + viejo.group(1), e)
        k = t.rfind("\n", 0, i - 1) + 1              # el comentario de una pasada anterior
        if t[k:i].startswith("    // ONE PIECE: SPECIES_OP_SHANKS"):
            i = k
        t = t[:i] + com + e + t[j:]
    open(ESPECIES, "w").write(t)

    g = open(GRAFICOS).read()
    ancla = '    const u8 gMonIcon_OP_Luffy[] = INCGFX_U8("graphics/pokemon/onepiece/luffy/icon.png", ".4bpp.rlfast");\n'
    assert ancla in g
    g = re.sub(r"    // ONE PIECE: SHANKS\n(    const [^\n]*_OP_Shanks[^\n]*\n)+", "", g)
    decl = "    // ONE PIECE: SHANKS\n"
    for hueco, const, suf, carpeta, *_ in FORMAS:
        d = "graphics/pokemon/onepiece/%s/" % carpeta
        decl += ('    const u32 gMonFrontPic_OP_Shanks%s[] = INCGFX_U32("%sanim_front.png", ".4bpp.smol");\n'
                 '    const u16 gMonPalette_OP_Shanks%s[] = INCGFX_U16("%snormal.pal", ".gbapal");\n'
                 '    const u32 gMonBackPic_OP_Shanks%s[] = INCGFX_U32("%sback.png", ".4bpp.smol");\n'
                 '    const u16 gMonShinyPalette_OP_Shanks%s[] = INCGFX_U16("%sshiny.pal", ".gbapal");\n'
                 '    const u8 gMonIcon_OP_Shanks%s[] = INCGFX_U8("%sicon.png", ".4bpp.rlfast");\n') % (
                     suf, d, suf, d, suf, d, suf, d, suf, d)
    g = g.replace(ancla, ancla + decl, 1)
    open(GRAFICOS, "w").write(g)
    print("SHANKS: 4 formas (50 / 70 / 85)")


if __name__ == "__main__":
    main()
