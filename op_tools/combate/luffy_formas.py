#!/usr/bin/env python3
"""Las 5 formas de LUFFY como especies que evolucionan por nivel (lámina del usuario):
  LUFFY (base) Nv. 1-44 -> GEAR SECOND 45 -> GEAR THIRD 65 -> GEAR FOURTH 75 -> GEAR FIFTH 85

Reutiliza los huecos de especie (include/constants/species.h):
  SPECIES_OP_LUFFY = MANKEY, _G2 = PRIMEAPE, _G3 = HITMONLEE, _G4 = HITMONCHAN, _G5 = ANNIHILAPE
Toma la entrada de LUFFY base de gen_1_families.h como plantilla y escribe las de las
Gears encima de las de esos Pokémon; declara sus gráficos en src/data/graphics/pokemon.h.
Se puede volver a ejecutar: reescribe siempre lo mismo.
"""
import os, re

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
ESPECIES = os.path.join(RAIZ, "src/data/pokemon/species_info/gen_1_families.h")
GRAFICOS = os.path.join(RAIZ, "src/data/graphics/pokemon.h")

# hueco, sufijo de los símbolos, carpeta, nivel al que se llega, (PS, ATQ, DEF, VEL, AT.ESP, DEF.ESP), categoría, texto
FORMAS = [
    ("MANKEY", "", "luffy", 1, (60, 80, 50, 75, 40, 45), "Goma", None),
    ("PRIMEAPE", "G2", "luffy_g2", 45, (70, 105, 60, 115, 50, 60), "Gear Second",
     "Bombea la sangre a toda velocidad con\n"
     "las piernas. Su cuerpo echa vapor y\n"
     "se mueve más rápido de lo que la\n"
     "vista puede seguir."),
    ("HITMONLEE", "G3", "luffy_g3", 65, (85, 130, 80, 80, 55, 70), "Gear Third",
     "Sopla aire dentro de sus huesos de\n"
     "goma y los hincha hasta hacerlos\n"
     "gigantes. Sus puños aplastan barcos\n"
     "y fortalezas enteras."),
    ("HITMONCHAN", "G4", "luffy_g4", 75, (95, 140, 110, 105, 60, 80), "Gear Fourth",
     "Infla sus músculos y los cubre de\n"
     "Haki. Rebota como una pelota y cada\n"
     "golpe suyo tiene la fuerza de un\n"
     "cañonazo."),
    ("ANNIHILAPE", "G5", "luffy_g5", 85, (110, 150, 110, 130, 90, 100), "Gear Fifth",
     "El despertar de su fruta: el guerrero\n"
     "de la liberación, Nika. Su cuerpo es\n"
     "libre como un dibujo animado y su\n"
     "risa contagia a todo el que lucha."),
]
SIGUIENTE = {f[0]: (FORMAS[i + 1][0], FORMAS[i + 1][3]) for i, f in enumerate(FORMAS[:-1])}
SPECIES = {"MANKEY": "SPECIES_OP_LUFFY", "PRIMEAPE": "SPECIES_OP_LUFFY_G2", "HITMONLEE": "SPECIES_OP_LUFFY_G3",
           "HITMONCHAN": "SPECIES_OP_LUFFY_G4", "ANNIHILAPE": "SPECIES_OP_LUFFY_G5"}


def bloque(t, hueco):
    """(inicio, fin) de la entrada '    [SPECIES_X] =\\n    {...\\n    },\\n'."""
    i = t.index("    [SPECIES_%s] =\n    {\n" % hueco)
    j = t.index("\n    },\n", i) + len("\n    },\n")
    return i, j


def evoluciones(hueco):
    if hueco not in SIGUIENTE:
        return ""
    sig, nivel = SIGUIENTE[hueco]
    return "        .evolutions = EVOLUTION({EVO_LEVEL, %d, %s}),\n" % (nivel, SPECIES[sig])


def main():
    t = open(ESPECIES).read()
    i, j = bloque(t, "MANKEY")
    base = t[i:j]
    base = re.sub(r"        \.evolutions = EVOLUTION\(.*?\),\n", "", base, flags=re.S)
    # la base: solo se le añade (o renueva) la evolución a Gear Second
    nueva = base.replace("        .eggMoveLearnset", evoluciones("MANKEY") + "        .eggMoveLearnset", 1)
    t = t[:i] + nueva + t[j:]
    for hueco, suf, carpeta, nivel, st, cat, texto in FORMAS[1:]:
        e = base.replace("[SPECIES_MANKEY]", "[SPECIES_%s]" % hueco)
        e = e.replace("// ONE PIECE: SPECIES_OP_LUFFY\n", "")
        e = e.replace("    [SPECIES_%s] =" % hueco, "    // ONE PIECE: %s (LUFFY %s, desde el Nv. %d)\n    [SPECIES_%s] =" % (SPECIES[hueco], cat.upper(), nivel, hueco))
        for campo, v in zip(("baseHP", "baseAttack", "baseDefense", "baseSpeed", "baseSpAttack", "baseSpDefense"), st):
            e = re.sub(r"(\.%s\s*= )\d+" % campo, r"\g<1>%d" % v, e)
        e = re.sub(r"\.expYield = [^\n]*", ".expYield = %d," % (100 + nivel * 2), e)
        e = re.sub(r'\.categoryName = _\("[^"]*"\)', '.categoryName = _("%s")' % cat, e)
        desc = "\n".join('            "%s"' % l for l in (texto.replace("\n", "\\n\n").split("\n")))
        e = re.sub(r"\.description = COMPOUND_STRING\(\n.*?\),\n", lambda m: ".description = COMPOUND_STRING(\n%s),\n" % desc, e, flags=re.S)
        for simb in ("gMonFrontPic", "gMonBackPic", "gMonPalette", "gMonShinyPalette", "gMonIcon"):
            e = e.replace("%s_OP_Luffy," % simb, "%s_OP_Luffy%s," % (simb, suf))
        e = re.sub(r"\s*\.eggMoveLearnset = [^\n]*\n", "\n", e)
        e = e.replace("    },\n", evoluciones(hueco) + "    },\n") if evoluciones(hueco) else e
        i, j = bloque(t, hueco)
        viejo = re.search(r"\.iconSprite = gMonIcon_OP_Luffy%s,\s*\.iconPalIndex = (\d+)" % suf, t[i:j])
        if viejo:                                    # la paleta de icono la elige luffy_combate_usuario.py
            e = re.sub(r"\.iconPalIndex = \d+", ".iconPalIndex = " + viejo.group(1), e)
        com = "    // ONE PIECE: %s" % SPECIES[hueco]
        k = t.rfind("\n", 0, i - 1) + 1          # el comentario de una pasada anterior
        if t[k:i].startswith(com):
            i = k
        t = t[:i] + e + t[j:]
    open(ESPECIES, "w").write(t)

    g = open(GRAFICOS).read()
    ancla = '    const u8 gMonIcon_OP_Luffy[] = INCGFX_U8("graphics/pokemon/onepiece/luffy/icon.png", ".4bpp.rlfast");\n'
    assert ancla in g
    g = re.sub(r"    // ONE PIECE: Gears de LUFFY\n(    const [^\n]*_OP_LuffyG\d[^\n]*\n)+", "", g)
    decl = "    // ONE PIECE: Gears de LUFFY\n"
    for hueco, suf, carpeta, *_ in FORMAS[1:]:
        d = "graphics/pokemon/onepiece/%s/" % carpeta
        decl += ('    const u32 gMonFrontPic_OP_Luffy%s[] = INCGFX_U32("%sanim_front.png", ".4bpp.smol");\n'
                 '    const u16 gMonPalette_OP_Luffy%s[] = INCGFX_U16("%snormal.pal", ".gbapal");\n'
                 '    const u32 gMonBackPic_OP_Luffy%s[] = INCGFX_U32("%sback.png", ".4bpp.smol");\n'
                 '    const u16 gMonShinyPalette_OP_Luffy%s[] = INCGFX_U16("%sshiny.pal", ".gbapal");\n'
                 '    const u8 gMonIcon_OP_Luffy%s[] = INCGFX_U8("%sicon.png", ".4bpp.rlfast");\n') % (
                     suf, d, suf, d, suf, d, suf, d, suf, d)
    g = g.replace(ancla, ancla + decl, 1)
    open(GRAFICOS, "w").write(g)
    print("LUFFY: 5 formas (45 / 65 / 75 / 85)")


if __name__ == "__main__":
    main()
