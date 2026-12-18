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

# (CONSTANTE, NombreC, archivo base, {índice: (r,g,b)} [, [(fila0, fila1, {índice: índice_nuevo})]])
NPCS = [
    ("SHANKS", "Shanks", "giovanni", {5: (216, 48, 40), 6: (150, 24, 24), 12: (64, 64, 72), 13: (32, 32, 40)},
     [(0, 17, {12: 5, 13: 6})]),  # pelo rojo (filas 0-17), capa negra
    ("MAKINO", "Makino", "link_receptionist", {8: (56, 120, 64), 9: (40, 88, 48), 10: (24, 56, 32),
                                               12: (232, 128, 48), 13: (176, 80, 24)}),
    ("HIGUMA", "Higuma", "hiker", {5: (96, 88, 80), 6: (64, 56, 48), 7: (40, 32, 32),
                                   8: (192, 128, 80), 9: (144, 88, 48), 10: (96, 56, 32)}),
    ("BANDIDO", "Bandido", "rocker", {5: (120, 80, 48), 6: (88, 56, 32), 7: (56, 32, 16),
                                      8: (136, 152, 80), 9: (96, 112, 56), 10: (64, 72, 32)}),
    ("BENN", "Benn", "man_4", {5: (112, 112, 120), 6: (72, 72, 80), 7: (32, 32, 40),
                               8: (64, 64, 72), 9: (40, 40, 48), 10: (24, 24, 32)}),
    ("LUCKY_ROUX", "LuckyRoux", "fat_man", {8: (112, 160, 72), 9: (80, 120, 48), 10: (48, 80, 32),
                                            12: (64, 48, 40), 13: (40, 32, 24)}),
    ("YASOPP", "Yasopp", "camper", {8: (168, 120, 72), 9: (128, 88, 48), 10: (88, 56, 32)}),
]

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
           "".join("    OBJ_EVENT_GFX_OP_%s,\n" % c for c, *_ in NPCS), nombre="GFX")
    region("include/constants/event_objects.h", r"^#define OBJ_EVENT_PAL_TAG_NONE",
           "".join("#define OBJ_EVENT_PAL_TAG_OP_%s 0x%04X\n" % (c, tag0 + i) for i, (c, *_r) in enumerate(NPCS)), nombre="PAL_TAGS")
    region("src/data/object_events/object_event_graphics.h", r"\Z",
           "".join('const u16 gObjectEventPic_OP_%s[] = INCGFX_U16("graphics/object_events/pics/onepiece/%s.png", ".4bpp", "-mwidth 2 -mheight 4");\n'
                   'const u16 gObjectEventPal_OP_%s[] = INCGFX_U16("graphics/object_events/palettes/onepiece/%s.pal", ".gbapal");\n'
                   % (n, n.lower(), n, n.lower()) for _, n, *_r in NPCS), before=False)
    region("src/event_object_movement.c", r"^\s*\{gObjectEventPal_BrendanReflection,",
           "".join("    {gObjectEventPal_OP_%s, OBJ_EVENT_PAL_TAG_OP_%s},\n" % (n, c) for c, n, *_ in NPCS))
    region("src/data/object_events/object_event_pic_tables.h", r"^static const struct SpriteFrameImage sPicTable_Hiker\[\]",
           "".join("static const struct SpriteFrameImage sPicTable_OP_%s[] = {\n    overworld_ascending_frames(gObjectEventPic_OP_%s, 2, 4),\n};\n\n" % (n, n) for _, n, *_r in NPCS))
    infos = ""
    for c, n, *_ in NPCS:
        infos += """const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_OP_%s = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_OP_%s,
    .reflectionPaletteTag = OBJ_EVENT_PAL_TAG_NONE,
    .size = 256,
    .width = 16,
    .height = 32,
    .paletteSlot = PALSLOT_NPC_1,
    .shadowSize = SHADOW_SIZE_M,
    .inanimate = FALSE,
    .tracks = TRACKS_FOOT,
    .compressionMode = OBJECT_EVENT_COMPRESSION_NONE,
    .oam = &gObjectEventBaseOam_16x32,
    .subspriteTables = sOamTables_16x32,
    .anims = sAnimTable_Standard,
    .images = sPicTable_OP_%s,
};

""" % (n, c, n)
    region("src/data/object_events/object_event_graphics_info.h", r"^const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Hiker = ", infos)
    region("src/data/object_events/object_event_graphics_info_pointers.h", r"^extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Hiker;",
           "".join("extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_OP_%s;\n" % n for _, n, *_r in NPCS), nombre="EXTERN")
    region("src/data/object_events/object_event_graphics_info_pointers.h", r"^\s*\[OBJ_EVENT_GFX_HIKER\]",
           "".join("    [OBJ_EVENT_GFX_OP_%s] = &gObjectEventGraphicsInfo_OP_%s,\n" % (c, n) for c, n, *_ in NPCS), nombre="TABLA")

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
    print("NPCs generados:", ", ".join(n for _, n, *_r in NPCS))
