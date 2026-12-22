#!/usr/bin/env python3
"""Convierte huecos de especie en los enemigos de la hierba de Foosha.

  SPECIES_OP_MARINE  = SPECIES_MACHOP    (marine raso con fusil)
  SPECIES_OP_BANDIDO = SPECIES_EKANS     (bandido de montaña con navaja)
  SPECIES_OP_PERRO   = SPECIES_GROWLITHE (perro callejero del puerto)
  SPECIES_OP_GAVIOTA = SPECIES_SPEAROW   (gaviota mensajera de las noticias)
  SPECIES_OP_PIRATA  = SPECIES_DROWZEE   (pirata borracho de paso)

Solo dan experiencia: no se pueden capturar (catchRate 0) y no evolucionan.
Idempotente: reescribe la entrada entera cada vez.
"""
import os
import re

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
FAM = os.path.join(RAIZ, "src/data/pokemon/species_info/gen_1_families.h")

PLANTILLA = """    [SPECIES_{hueco}] =
    {{
        .baseHP        = {hp},
        .baseAttack    = {at},
        .baseDefense   = {df},
        .baseSpeed     = {ve},
        .baseSpAttack  = {sa},
        .baseSpDefense = {sd},
        .types = MON_TYPES({tipos}),
        .catchRate = 0,
        .expYield = {exp},
        .evYield_Attack = 1,
        .genderRatio = MON_GENDERLESS,
        .eggCycles = 20,
        .friendship = 0,
        .growthRate = GROWTH_MEDIUM_FAST,
        .eggGroups = MON_EGG_GROUPS(EGG_GROUP_NO_EGGS_DISCOVERED),
        .abilities = {{ {hab}, ABILITY_NONE, ABILITY_NONE }},
        .bodyColor = {color},
        .speciesName = _("{nombre}"),
        .cryId = CRY_{hueco},
        .natDexNum = NATIONAL_DEX_{hueco},
        .categoryName = _("{cat}"),
        .height = 17,
        .weight = 650,
        .description = COMPOUND_STRING(
{desc}),
        .pokemonScale = 256,
        .pokemonOffset = 0,
        .trainerScale = 256,
        .trainerOffset = 0,
        .frontPic = gMonFrontPic_OP_{sim},
        .frontPicSize = MON_COORDS_SIZE(64, 64),
        .frontPicYOffset = 0,
        .frontAnimFrames = ANIM_FRAMES(
            ANIMCMD_FRAME(0, 20),
            ANIMCMD_FRAME(1, 10),
            ANIMCMD_FRAME(0, 10),
        ),
        .frontAnimId = ANIM_H_SHAKE,
        .frontAnimDelay = 0,
        .backPic = gMonBackPic_OP_{sim},
        .backPicSize = MON_COORDS_SIZE(64, 64),
        .backPicYOffset = 0,
        .backAnimId = BACK_ANIM_H_SHAKE,
        .palette = gMonPalette_OP_{sim},
        .shinyPalette = gMonShinyPalette_OP_{sim},
        .iconSprite = gMonIcon_OP_{sim},
        .iconPalIndex = 0,
        .pokemonJumpType = PKMN_JUMP_TYPE_NONE,
        SHADOW(0, 4, SHADOW_SIZE_M)
        FOOTPRINT({orig})
        OVERWORLD(
            sPicTable_{orig},
            SIZE_32x32,
            SHADOW_SIZE_M,
            TRACKS_FOOT,
            sAnimTable_Following,
            gOverworldPalette_{orig},
            gShinyOverworldPalette_{orig}
        )
        .levelUpLearnset = sOP_{sim}LevelUpLearnset,
        .teachableLearnset = s{orig}TeachableLearnset,
    }},
"""

ESPECIES = [
    dict(hueco="MACHOP", orig="Machop", sim="Marine", nombre="MARINE", cat="Soldado",
         hp=38, at=46, df=40, ve=36, sa=20, sd=32, tipos="TYPE_NORMAL", exp=48,
         hab="ABILITY_KEEN_EYE", color="BODY_COLOR_BLUE",
         desc=["Soldado raso de la Marina. Patrulla",
               "los pueblos del East Blue con su",
               "fusil y obedece a su capitán",
               "sin rechistar."]),
    dict(hueco="EKANS", orig="Ekans", sim="Bandido", nombre="BANDIDO", cat="Ladrón",
         hp=40, at=48, df=34, ve=44, sa=18, sd=28, tipos="TYPE_DARK", exp=50,
         hab="ABILITY_PICKPOCKET", color="BODY_COLOR_BROWN",
         desc=["Bandido de las montañas de la isla",
               "Dawn. Baja al pueblo a robar lo que",
               "puede con su navaja y su saco."]),
    dict(hueco="GROWLITHE", orig="Growlithe", sim="Perro", nombre="PERRO", cat="Callejero",
         hp=34, at=44, df=30, ve=52, sa=16, sd=26, tipos="TYPE_NORMAL", exp=44,
         hab="ABILITY_RUN_AWAY", color="BODY_COLOR_BROWN",
         desc=["Perro callejero del puerto de",
               "Foosha. Ladra a todo el que pasa y",
               "muerde si le pisas la cola."]),
    dict(hueco="SPEAROW", orig="Spearow", sim="Gaviota", nombre="GAVIOTA", cat="Mensajera",
         hp=32, at=40, df=30, ve=56, sa=30, sd=30, tipos="TYPE_FLYING", exp=46,
         hab="ABILITY_KEEN_EYE", color="BODY_COLOR_WHITE",
         desc=["Gaviota que reparte el periódico",
               "por todo el mar. Si no le pagas,",
               "te lo tira a la cara."]),
    dict(hueco="DROWZEE", orig="Drowzee", sim="Pirata", nombre="PIRATA", cat="Borracho",
         hp=46, at=50, df=36, ve=28, sa=18, sd=30, tipos="TYPE_FIGHTING", exp=56,
         hab="ABILITY_OWN_TEMPO", color="BODY_COLOR_RED",
         desc=["Pirata de poca monta que no sale",
               "de la taberna. Con dos tragos de",
               "ron se cree el Rey de los Piratas."]),
]


def main():
    s = open(FAM, encoding="utf-8").read()
    for e in ESPECIES:
        ini = s.index("    [SPECIES_%s] =\n" % e["hueco"])
        fin = s.index("\n    },\n", ini) + len("\n    },\n")
        lineas = e["desc"]
        desc = "\n".join('            "%s%s"' % (l, "\\n" if i < len(lineas) - 1 else "")
                         for i, l in enumerate(lineas))
        bloque = PLANTILLA.format(desc=desc, **{k: v for k, v in e.items() if k != "desc"})
        s = s[:ini] + bloque + s[fin:]
    open(FAM, "w", encoding="utf-8").write(s)
    print("Especies salvajes:", ", ".join("%s (%s)" % (e["nombre"], e["orig"]) for e in ESPECIES))


if __name__ == "__main__":
    main()
