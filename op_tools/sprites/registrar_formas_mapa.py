#!/usr/bin/env python3
"""Da de alta en el juego los muñecos del mapa (32x32, 9 fotogramas) de las formas de la
tripulación que no son NPC de Villa Foosha: añade cada uno, si falta, antes de las marcas
"ONE PIECE FORMAS END" de:
  include/constants/event_objects.h                       OBJ_EVENT_GFX_OP_* y su etiqueta de paleta
  src/data/object_events/object_event_graphics.h          gráficos y paleta
  src/data/object_events/object_event_pic_tables.h        sPicTable_OP_*
  src/data/object_events/object_event_graphics_info.h     gObjectEventGraphicsInfo_OP_*
  src/data/object_events/object_event_graphics_info_pointers.h
  src/event_object_movement.c                              tabla de paletas
Se puede volver a ejecutar.
"""
import os
import re

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))

# (NombreC, CONSTANTE, archivo en graphics/object_events/pics/onepiece/)
FORMAS = [
    ("YasoppCombate", "YASOPP_COMBATE", "yasopp_combate"),
    ("YasoppHaki", "YASOPP_HAKI", "yasopp_haki"),
    ("YasoppMaximo", "YASOPP_MAXIMO", "yasopp_maximo"),
    ("Bonk", "BONK", "bonk"),
    ("BonkCombate", "BONK_COMBATE", "bonk_combate"),
    ("BonkMaximo", "BONK_MAXIMO", "bonk_maximo"),
    ("Monster", "MONSTER", "monster"),
    ("MonsterCombate", "MONSTER_COMBATE", "monster_combate"),
    ("MonsterMaximo", "MONSTER_MAXIMO", "monster_maximo"),
    # Fase 2: Isla de Alvida y Shells Town (fase2_monigotes.py)
    ("Koby", "KOBY", "koby"),
    ("KobyRecluta", "KOBY_RECLUTA", "koby_recluta"),
    ("KobyCapitan", "KOBY_CAPITAN", "koby_capitan"),
    ("Helmeppo", "HELMEPPO", "helmeppo"),
    ("HelmeppoRecluta", "HELMEPPO_RECLUTA", "helmeppo_recluta"),
    ("HelmeppoOficial", "HELMEPPO_OFICIAL", "helmeppo_oficial"),
    ("Morgan", "MORGAN", "morgan"),
    ("Alvida", "ALVIDA", "alvida"),
    ("AlvidaSube", "ALVIDA_SUBE", "alvida_sube"),
    ("Zoro", "ZORO", "zoro"),
    ("ZoroAsura", "ZORO_ASURA", "zoro_asura"),
    ("ZoroInfierno", "ZORO_INFIERNO", "zoro_infierno"),
    ("Nami", "NAMI", "nami"),
    ("NamiPosterior", "NAMI_POSTERIOR", "nami_posterior"),
    ("Heppoko", "HEPPOKO", "heppoko"),
    ("Peppoko", "PEPPOKO", "peppoko"),
    ("Poppoko", "POPPOKO", "poppoko"),
    ("PirataA", "PIRATA_A", "pirata_a"),
    ("PirataB", "PIRATA_B", "pirata_b"),
    ("PirataC", "PIRATA_C", "pirata_c"),
    ("PirataD", "PIRATA_D", "pirata_d"),
    ("MarineA", "MARINE_A", "marine_a"),
    ("MarineB", "MARINE_B", "marine_b"),
    ("MarineC", "MARINE_C", "marine_c"),
    ("MarineD", "MARINE_D", "marine_d"),
    ("Ripper", "RIPPER", "ripper"),
    ("Rokkaku", "ROKKAKU", "rokkaku"),
    ("Ukkari", "UKKARI", "ukkari"),
    ("Rika", "RIKA", "rika"),
    ("Ririka", "RIRIKA", "ririka"),
    ("Pescador", "PESCADOR", "pescador"),
    ("Carpintero", "CARPINTERO", "carpintero"),
    ("Vendedora", "VENDEDORA", "vendedora"),
    ("Costurera", "COSTURERA", "costurera"),
    ("Soro", "SORO", "soro"),
]


def meter(ruta, fin, texto, ya):
    p = os.path.join(RAIZ, ruta)
    t = open(p).read()
    if ya in t:
        return
    assert fin in t, (ruta, fin)
    t = t.replace(fin, texto + fin, 1)
    open(p, "w").write(t)


def main():
    p = os.path.join(RAIZ, "include/constants/event_objects.h")
    usadas = [int(x, 16) for x in re.findall(r"#define OBJ_EVENT_PAL_TAG_OP_\w+ (0x11[0-9A-F]{2})", open(p).read())]
    sig = max(usadas) + 1
    for n, c, f in FORMAS:
        meter("include/constants/event_objects.h", "// ONE PIECE FORMAS END GFX\n",
              "    OBJ_EVENT_GFX_OP_%s,\n" % c, "    OBJ_EVENT_GFX_OP_%s,\n" % c)
        if "OBJ_EVENT_PAL_TAG_OP_%s " % c not in open(p).read():
            assert sig < 0x11FF
            meter("include/constants/event_objects.h", "// ONE PIECE FORMAS END PAL_TAGS\n",
                  "#define OBJ_EVENT_PAL_TAG_OP_%s 0x%X\n" % (c, sig), "OBJ_EVENT_PAL_TAG_OP_%s " % c)
            sig += 1
        meter("src/data/object_events/object_event_graphics.h", "// ONE PIECE FORMAS END\n",
              'const u16 gObjectEventPic_OP_%s[] = INCGFX_U16("graphics/object_events/pics/onepiece/%s.png", ".4bpp", "-mwidth 4 -mheight 4");\n'
              'const u16 gObjectEventPal_OP_%s[] = INCGFX_U16("graphics/object_events/palettes/onepiece/%s.pal", ".gbapal");\n'
              % (n, f, n, f), "gObjectEventPic_OP_%s[]" % n)
        meter("src/data/object_events/object_event_pic_tables.h", "// ONE PIECE FORMAS END\n",
              "static const struct SpriteFrameImage sPicTable_OP_%s[] = {\n"
              "    overworld_ascending_frames(gObjectEventPic_OP_%s, 4, 4),\n};\n\n" % (n, n), "sPicTable_OP_%s[]" % n)
        meter("src/data/object_events/object_event_graphics_info.h", "// ONE PIECE FORMAS END\n",
              """const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_OP_%s = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_OP_%s,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 512,
    .width = 32,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_1,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_32x32,
    .subspriteTables = sOamTables_32x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_OP_%s,
};

""" % (n, c, n), "gObjectEventGraphicsInfo_OP_%s =" % n)
        meter("src/data/object_events/object_event_graphics_info_pointers.h", "// ONE PIECE FORMAS END EXTERN\n",
              "extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_OP_%s;\n" % n,
              "gObjectEventGraphicsInfo_OP_%s;" % n)
        meter("src/data/object_events/object_event_graphics_info_pointers.h", "// ONE PIECE FORMAS END TABLA\n",
              "    [OBJ_EVENT_GFX_OP_%s] = &gObjectEventGraphicsInfo_OP_%s,\n" % (c, n),
              "[OBJ_EVENT_GFX_OP_%s]" % c)
        meter("src/event_object_movement.c", "// ONE PIECE FORMAS END\n",
              "    {gObjectEventPal_OP_%s, OBJ_EVENT_PAL_TAG_OP_%s},\n" % (n, c), "{gObjectEventPal_OP_%s," % n)
    print("formas del mapa registradas:", len(FORMAS))


if __name__ == "__main__":
    main()
