#!/usr/bin/env python3
"""Genera los sprites de mapa (16x32) de los personajes de One Piece y los registra en el juego.

Cada personaje parte de un sprite de Esmeralda/RojoFuego y se recolorea cambiando
colores de su paleta. Los PNG resultantes quedan en
graphics/object_events/pics/onepiece/<archivo>.png: se pueden editar a mano.
Si un PNG ya existe y está marcado como editado a mano (en EDITADOS), no se sobrescribe.

Uso: python3 op_tools/sprites/npcs.py [--preview salida.png]
"""
import os, re, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PEOPLE = os.path.join(ROOT, "graphics/object_events/pics/people")
OUT_PICS = os.path.join(ROOT, "graphics/object_events/pics/onepiece")
OUT_PALS = os.path.join(ROOT, "graphics/object_events/palettes/onepiece")

# PNG retocados a mano que el script no debe pisar
EDITADOS = set()

# Muñecos de 32x32 que dibuja otro script (con sus formas): aquí solo se registran
MUNECOS_32 = {"Shanks", "LuckyRoux", "Benn", "Yasopp"}   # shanks_, lucky_, benn_, yasopp_monigote.py

# (CONSTANTE, NombreC, archivo base, {índice: (r,g,b)} [, [(fila0, fila1, {índice: índice_nuevo})]])
NPCS = [
    # Shanks: pelo rojo, capa negra sobre camisa blanca (base: Magno)
    ("SHANKS", "Shanks", "team_magma/maxie",
     {8: (232, 72, 56), 9: (192, 40, 40), 10: (112, 16, 16),
      5: (96, 96, 112), 6: (60, 60, 76), 7: (30, 30, 38), 11: (240, 240, 232)},
     [(20, 31, {8: 5, 9: 6, 10: 7, 12: 11})]),
    # Makino: pelo verde, pañuelo y blusa naranja, delantal blanco
    ("MAKINO", "Makino", "link_receptionist",
     {8: (72, 144, 80), 9: (40, 104, 56), 10: (24, 64, 32),
      11: (240, 144, 56), 12: (200, 96, 32), 13: (120, 56, 16), 5: (248, 248, 248), 6: (200, 200, 216)}),
    # Higuma: barba negra, pañuelo granate y abrigo marrón (base: Aquiles)
    ("HIGUMA", "Higuma", "team_aqua/archie",
     {8: (184, 72, 56), 9: (136, 40, 32), 10: (72, 24, 16),
      11: (168, 120, 72), 12: (120, 80, 40), 13: (72, 48, 24)},
     [(0, 15, {14: 9})]),
    # Bandidos de la montaña: pañuelo marrón y ropa caqui (base: soldado Aqua)
    ("BANDIDO", "Bandido", "team_aqua/aqua_member_m",
     {5: (152, 104, 64), 6: (104, 64, 40), 7: (56, 32, 16),
      11: (200, 184, 136), 12: (152, 136, 88), 13: (96, 80, 48)},
     [(0, 15, {14: 6})]),
    # Benn Beckman: pelo plateado peinado hacia atrás, ropa oscura y cigarro
    ("BENN", "Benn", "man_4",
     {8: (224, 224, 232), 14: (168, 168, 184), 11: (112, 112, 128), 12: (80, 80, 96), 13: (52, 52, 68),
      9: (160, 56, 48), 10: (104, 32, 24)},
     [(0, 16, {5: 8, 6: 14})],
     [(0, 9, 19, 8), (0, 10, 19, 8), (0, 11, 19, 9)]),
    # Lucky Roux: grandote, camisa verde, siempre con carne
    ("LUCKY_ROUX", "LuckyRoux", "fat_man",
     {8: (128, 176, 88), 9: (88, 136, 56), 10: (48, 88, 32),
      11: (184, 136, 96), 12: (136, 88, 56), 13: (80, 48, 32), 6: (136, 96, 64), 7: (96, 64, 40)}),
    # Yasopp: pelo rubio rizado, ropa verde oliva (base: hombre rubio)
    ("YASOPP", "Yasopp", "man_5",
     {9: (128, 144, 72), 10: (72, 88, 40), 11: (176, 128, 80), 12: (120, 80, 48), 13: (64, 40, 24)}),
    # Woop Slap, alcalde de Foosha: pelo y bigote blancos, chaqueta marrón
    ("WOOP_SLAP", "WoopSlap", "old_man_2",
     {5: (176, 112, 72), 6: (128, 72, 40), 7: (72, 40, 24)}),
]

# Habitantes, piratas y bandidos dibujados en aldeanos.py (los que ya estaban arriba, como
# Makino o Higuma, se dibujan allí pero conservan aquí su sitio y su etiqueta de paleta)
import aldeanos as AL
NUEVOS = [(c, n, None, {}) for c, n, _d in AL.ALDEANOS if n not in {e[1] for e in NPCS}]
TAG_NUEVOS = 0x1170

# Objetos grandes dibujados aparte (no se recolorean): (CONSTANTE, NombreC, archivo)
GRANDES = [("RED_FORCE", "RedForce", "red_force")]   # barco de Shanks, 128x64 (op_tools/sprites/red_force.py)


def jasc(path, cols):
    with open(path, "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n")
        for c in cols:
            f.write("%d %d %d\n" % c)

def build_pngs():
    os.makedirs(OUT_PICS, exist_ok=True)
    os.makedirs(OUT_PALS, exist_ok=True)
    for const, cname, base, repl, *rest in NPCS:
        fname = cname.lower()
        png = os.path.join(OUT_PICS, fname + ".png")
        if cname in MUNECOS_32 or cname in AL.NOMBRES:
            continue
        if fname in EDITADOS and os.path.exists(png):
            im = Image.open(png)
        else:
            im = Image.open(os.path.join(PEOPLE, base + ".png"))
            pal = im.getpalette()[:48]
            cols = [tuple(pal[i:i + 3]) for i in range(0, 48, 3)]
            for k, v in repl.items():
                cols[k] = v
            px = im.load()
            for y0, y1, m in (rest[0] if rest else []):
                for y in range(y0, y1 + 1):
                    for x in range(im.size[0]):
                        if px[x, y] in m:
                            px[x, y] = m[px[x, y]]
            for f, x, y, i in (rest[1] if len(rest) > 1 else []):
                px[f * 16 + x, y] = i
            im.putpalette([c for rgb in cols for c in rgb])
            im.save(png)
        pal = im.getpalette()[:48]
        jasc(os.path.join(OUT_PALS, fname + ".pal"), [tuple(pal[i:i + 3]) for i in range(0, 48, 3)])

# ---------- registro en el código (regiones marcadas, idempotente) ----------
def region(path, anchor_regex, body, before=True, nombre=""):
    """Inserta/actualiza una región marcada junto al ancla. Si un fichero
    tiene varias regiones, cada una lleva un `nombre` distinto."""
    sufijo = (" " + nombre) if nombre else ""
    B, E = "// ONE PIECE NPCS BEGIN" + sufijo, "// ONE PIECE NPCS END" + sufijo
    p = os.path.join(ROOT, path)
    s = open(p, encoding="utf-8").read()
    block = "%s\n%s%s\n" % (B, body, E)
    if B in s:
        s = re.sub(re.escape(B) + r".*?" + re.escape(E) + r"\n", lambda m: block, s, flags=re.S)
    else:
        m = re.search(anchor_regex, s, flags=re.M)
        if not m:
            raise SystemExit("ancla no encontrada en %s" % path)
        i = m.start() if before else m.end()
        s = s[:i] + block + s[i:]
    open(p, "w", encoding="utf-8").write(s)

def register():
    tag0 = 0x11A0
    region("include/constants/event_objects.h", r"^\s*NUM_OBJ_EVENT_GFX,",
           "".join("    OBJ_EVENT_GFX_OP_%s,\n" % c for c, *_ in NPCS + NUEVOS + GRANDES), nombre="GFX")
    region("include/constants/event_objects.h", r"^#define OBJ_EVENT_PAL_TAG_NONE",
           "".join("#define OBJ_EVENT_PAL_TAG_OP_%s 0x%04X\n" % (c, tag0 + i) for i, (c, *_r) in enumerate(NPCS + GRANDES))
           + "".join("#define OBJ_EVENT_PAL_TAG_OP_%s 0x%04X\n" % (c, TAG_NUEVOS + i) for i, (c, *_r) in enumerate(NUEVOS)), nombre="PAL_TAGS")
    region("src/data/object_events/object_event_graphics.h", r"\Z",
           "".join('const u16 gObjectEventPic_OP_%s[] = INCGFX_U16("graphics/object_events/pics/onepiece/%s.png", ".4bpp", "%s");\n'
                   'const u16 gObjectEventPal_OP_%s[] = INCGFX_U16("graphics/object_events/palettes/onepiece/%s.pal", ".gbapal");\n'
                   % (n, n.lower(), "-mwidth 4 -mheight 4" if n in MUNECOS_32 else "-mwidth 2 -mheight 4", n, n.lower()) for _, n, *_r in NPCS + NUEVOS)
           + "".join('const u16 gObjectEventPic_OP_%s[] = INCGFX_U16("graphics/object_events/pics/onepiece/%s.png", ".4bpp", "-mwidth 8 -mheight 4");\n'
                     'const u16 gObjectEventPal_OP_%s[] = INCGFX_U16("graphics/object_events/palettes/onepiece/%s.pal", ".gbapal");\n'
                     % (n, f, n, f) for _, n, f in GRANDES), before=False)
    region("src/event_object_movement.c", r"^\s*\{gObjectEventPal_BrendanReflection,",
           "".join("    {gObjectEventPal_OP_%s, OBJ_EVENT_PAL_TAG_OP_%s},\n" % (n, c) for c, n, *_ in NPCS + NUEVOS + GRANDES))
    region("src/data/object_events/object_event_pic_tables.h", r"^static const struct SpriteFrameImage sPicTable_Hiker\[\]",
           "".join("static const struct SpriteFrameImage sPicTable_OP_%s[] = {\n    overworld_ascending_frames(gObjectEventPic_OP_%s, %s),\n};\n\n" % (n, n, "4, 4" if n in MUNECOS_32 else "2, 4") for _, n, *_r in NPCS + NUEVOS)
           + "".join("static const struct SpriteFrameImage sPicTable_OP_%s[] = {\n"
                     "    // 0 de frente, 1 de popa, 2 de lado (izquierda; la derecha es su espejo), 3-8 pasos\n%s};\n\n"
                     % (n, "".join("    overworld_frame(gObjectEventPic_OP_%s, 8, 16, %d),\n" % (n, i) for i in range(9))) for _, n, _f in GRANDES))
    infos = ""
    for c, n, *_ in NPCS + NUEVOS:
        g = n in MUNECOS_32
        infos += """const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_OP_%s = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_OP_%s,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = %d,
    .width = %d,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_1,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_%s,
    .subspriteTables = sOamTables_%s,
    .anims = sAnimTable_Standard,
    .images = sPicTable_OP_%s,
};

""" % (n, c, 512 if g else 256, 32 if g else 16, "32x32" if g else "16x32", "32x32" if g else "16x32", n)
    for c, n, _f in GRANDES:
        infos += """const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_OP_%s = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_OP_%s,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 4096,
    .width = 128,
    .height = 64,
    .paletteSlot = PALSLOT_NPC_SPECIAL,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_NONE,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_8x8,
    .subspriteTables = gObjectEventSpriteOamTables_128x64,
    .anims = sAnimTable_Standard,
    .images = sPicTable_OP_%s,
};

""" % (n, c, n)
    region("src/data/object_events/object_event_graphics_info.h", r"^const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Hiker = ", infos)
    region("src/data/object_events/object_event_graphics_info_pointers.h", r"^extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Hiker;",
           "".join("extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_OP_%s;\n" % n for _, n, *_r in NPCS + NUEVOS + GRANDES), nombre="EXTERN")
    region("src/data/object_events/object_event_graphics_info_pointers.h", r"^\s*\[OBJ_EVENT_GFX_HIKER\]",
           "".join("    [OBJ_EVENT_GFX_OP_%s] = &gObjectEventGraphicsInfo_OP_%s,\n" % (c, n) for c, n, *_ in NPCS + NUEVOS + GRANDES), nombre="TABLA")

def preview(path, S=4):
    from PIL import ImageDraw
    img = Image.new("RGB", (len(NPCS) * (48 * S + 10), 32 * S + 16), (40, 40, 48))
    d = ImageDraw.Draw(img)
    for i, (c, n, *_r) in enumerate(NPCS):
        im = Image.open(os.path.join(OUT_PICS, n.lower() + ".png")).convert("RGB")
        strip = Image.new("RGB", (48, 32))
        for j, fr in enumerate((0, 1, 2)):
            strip.paste(im.crop((fr * 16, 0, fr * 16 + 16, 32)), (j * 16, 0))
        img.paste(strip.resize((48 * S, 32 * S), 0), (i * (48 * S + 10), 0))
        d.text((i * (48 * S + 10) + 4, 32 * S + 2), n, fill=(255, 255, 255))
    img.save(path)

if __name__ == "__main__":
    build_pngs()
    register()
    if "--preview" in sys.argv:
        preview(sys.argv[sys.argv.index("--preview") + 1])
    print("NPCs generados:", ", ".join(n for _, n, *_r in NPCS + NUEVOS))
