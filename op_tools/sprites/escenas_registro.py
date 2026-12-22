#!/usr/bin/env python3
"""Registra las ilustraciones de op_tools/sprites/escenas.py como huecos de especie
(solo para showmonpic): cambia frontPic, paletas y nombre en species_info y añade los
gráficos a src/data/graphics/pokemon.h. Idempotente.
"""
import os
import re

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
FAM = os.path.join(RAIZ, "src/data/pokemon/species_info/gen_1_families.h")
GFX = os.path.join(RAIZ, "src/data/graphics/pokemon.h")
CONST = os.path.join(RAIZ, "include/constants/species.h")

# hueco, simbolo, carpeta, nombre
ESCENAS = [
    ("MAGNEMITE", "NavajaEscena", "navaja_escena", "NAVAJA", "OP_NAVAJA_ESCENA"),
    ("MAGNETON", "Mordisco", "mordisco", "MORDISCO", "OP_MORDISCO"),
    ("KOFFING", "Sombrero", "sombrero", "SOMBRERO", "OP_SOMBRERO"),
]


def main():
    fam = open(FAM, encoding="utf-8").read()
    gfx = open(GFX, encoding="utf-8").read()
    cst = open(CONST, encoding="utf-8").read()
    for hueco, sim, carpeta, nombre, const in ESCENAS:
        ini = fam.index("    [SPECIES_%s] =\n" % hueco)
        fin = fam.index("\n    },\n", ini)
        b = fam[ini:fin]
        b = re.sub(r"\.speciesName = _\(\"[^\"]*\"\)", '.speciesName = _("%s")' % nombre, b, count=1)
        b = re.sub(r"\.frontPic = \w+,", ".frontPic = gMonFrontPic_OP_%s," % sim, b, count=1)
        b = re.sub(r"\.frontPicSize = [^\n]*,\n", ".frontPicSize = MON_COORDS_SIZE(64, 64),\n", b, count=1)
        b = re.sub(r"\.frontPicYOffset = [^\n]*,\n", ".frontPicYOffset = 0,\n", b, count=1)
        b = re.sub(r"\.palette = \w+,", ".palette = gMonPalette_OP_%s," % sim, b, count=1)
        b = re.sub(r"\.shinyPalette = \w+,", ".shinyPalette = gMonPalette_OP_%s," % sim, b, count=1)
        fam = fam[:ini] + b + fam[fin:]
        if "gMonFrontPic_OP_%s[]" % sim not in gfx:
            anc = "    const u32 gMonFrontPic_OP_FrutaGoma[]"
            gfx = gfx.replace(anc,
                              '    const u32 gMonFrontPic_OP_%s[] = INCGFX_U32("graphics/pokemon/onepiece/%s/front.png", ".4bpp.smol");\n'
                              '    const u16 gMonPalette_OP_%s[] = INCGFX_U16("graphics/pokemon/onepiece/%s/normal.pal", ".gbapal");\n'
                              % (sim, carpeta, sim, carpeta) + anc, 1)
        linea = "#define SPECIES_%s" % const
        if linea not in cst:
            anc = "#define SPECIES_OP_LUFFY_GOMA"
            i = cst.index(anc); j = cst.index("\n", i) + 1
            cst = cst[:j] + "%-32s SPECIES_%s // solo para showmonpic\n" % (linea, hueco) + cst[j:]
    open(FAM, "w", encoding="utf-8").write(fam)
    open(GFX, "w", encoding="utf-8").write(gfx)
    open(CONST, "w", encoding="utf-8").write(cst)
    print("Escenas registradas:", ", ".join(e[4] for e in ESCENAS))


if __name__ == "__main__":
    main()
