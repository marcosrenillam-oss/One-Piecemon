"""Utilidades para leer tilesets y renderizar mapas de pokeemerald(-expansion)."""
import json, os, re, struct
from functools import lru_cache
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

@lru_cache(None)
def tileset_dir(symbol):
    """gTileset_Dewford -> data/tilesets/secondary/dewford"""
    hdr = open(os.path.join(ROOT, "src/data/tilesets/headers.h")).read()
    m = re.search(r"%s =\s*\{[^}]*?\.tiles = gTilesetTiles_(\w+)" % re.escape(symbol), hdr)
    name = m.group(1) if m else symbol.replace("gTileset_", "")
    src = open(os.path.join(ROOT, "src/data/tilesets/graphics.h")).read() + open(os.path.join(ROOT, "src/graphics.c")).read()
    m = re.search(r"gTilesetTiles_%s\[\]\s*=\s*INC\w+\(\"(data/tilesets/[^\"]+)/tiles" % name, src)
    if not m:
        raise KeyError(symbol)
    return os.path.join(ROOT, m.group(1))

def read_pal(path):
    lines = open(path).read().split()
    n = int(lines[2])
    vals = list(map(int, lines[3:3 + 3 * n]))
    return [tuple(vals[i:i + 3]) for i in range(0, 3 * n, 3)]

def paletas_dir(symbol):
    """Copias recoloreadas (p. ej. gTileset_GeneralFoosha): sus paletas están en otra carpeta."""
    hdr = open(os.path.join(ROOT, "src/data/tilesets/headers.h")).read()
    m = re.search(r"%s =\s*\{[^}]*?\.palettes = gTilesetPalettes_(\w+)" % re.escape(symbol), hdr)
    if not m:
        return None
    src = open(os.path.join(ROOT, "src/data/tilesets/graphics.h")).read() + open(os.path.join(ROOT, "src/graphics.c")).read()
    m = re.search(r"gTilesetPalettes_%s\[\]\[16\]\s*=\s*\{\s*INC\w+\(\"(data/tilesets/[^\"]+)/palettes" % m.group(1), src)
    return os.path.join(ROOT, m.group(1)) if m else None


@lru_cache(None)
def load_tileset(symbol):
    d = tileset_dir(symbol)
    tiles = Image.open(os.path.join(d, "tiles.png"))
    tw = tiles.size[0] // 8
    idx = tiles.load()
    ntiles = tw * (tiles.size[1] // 8)
    tdata = []
    for t in range(ntiles):
        tx, ty = (t % tw) * 8, (t // tw) * 8
        tdata.append([[idx[tx + x, ty + y] & 0xF for x in range(8)] for y in range(8)])
    raw = open(os.path.join(d, "metatiles.bin"), "rb").read()
    mts = [struct.unpack_from("<8H", raw, i) for i in range(0, len(raw) - 15, 16)]
    pals = [read_pal(os.path.join(paletas_dir(symbol) or d, "palettes", "%02d.pal" % i)) for i in range(16)]
    attrs = open(os.path.join(d, "metatile_attributes.bin"), "rb").read()
    return {"tiles": tdata, "metatiles": mts, "pals": pals, "attrs": attrs}

def split(prim):
    """(tiles, metatiles, paletas) del primario: FRLG usa 640/640/7, Esmeralda 512/512/6."""
    return (640, 640, 7) if "Frlg" in prim else (512, 512, 6)

def metatile_entries(prim, sec, mid):
    P, S = load_tileset(prim), load_tileset(sec)
    nt, nm, npal = split(prim)
    if mid < nm:
        return P["metatiles"][mid] if mid < len(P["metatiles"]) else (0,) * 8
    m = mid - nm
    return S["metatiles"][m] if m < len(S["metatiles"]) else (0,) * 8


def get_tile(prim, sec, tid):
    P, S = load_tileset(prim), load_tileset(sec)
    nt, nm, npal = split(prim)
    if tid < nt:
        return P["tiles"][tid] if tid < len(P["tiles"]) else None
    return S["tiles"][tid - nt] if tid - nt < len(S["tiles"]) else None

def palettes(prim, sec):
    P, S = load_tileset(prim), load_tileset(sec)
    nt, nm, npal = split(prim)
    return P["pals"][:npal] + S["pals"][npal:13] + P["pals"][13:]

def render_metatile(prim, sec, mid, cache={}):
    key = (prim, sec, mid)
    if key in cache:
        return cache[key]
    mt = metatile_entries(prim, sec, mid)
    pal = palettes(prim, sec)
    img = Image.new("RGB", (16, 16), (0, 0, 0))
    px = img.load()
    for layer in range(2):
        for i in range(4):
            e = mt[layer * 4 + i]
            tid, hf, vf, pl = e & 0x3FF, (e >> 10) & 1, (e >> 11) & 1, e >> 12
            tl = get_tile(prim, sec, tid)
            if tl is None:
                continue
            ox, oy = (i % 2) * 8, (i // 2) * 8
            for y in range(8):
                for x in range(8):
                    c = tl[7 - y if vf else y][7 - x if hf else x]
                    if c == 0 and layer == 1:
                        continue
                    px[ox + x, oy + y] = pal[pl][c]
    cache[key] = img
    return img

@lru_cache(None)
def layouts():
    return {l["id"]: l for l in json.load(open(os.path.join(ROOT, "data/layouts/layouts.json")))["layouts"] if "id" in l}

def read_blocks(layout):
    raw = open(os.path.join(ROOT, layout["blockdata_filepath"]), "rb").read()
    return list(struct.unpack("<%dH" % (len(raw) // 2), raw))

def render_layout(layout, blocks=None, grid=False):
    w, h = layout["width"], layout["height"]
    blocks = blocks or read_blocks(layout)
    img = Image.new("RGB", (w * 16, h * 16))
    for y in range(h):
        for x in range(w):
            b = blocks[y * w + x]
            img.paste(render_metatile(layout["primary_tileset"], layout["secondary_tileset"], b & 0x3FF), (x * 16, y * 16))
    if grid:
        from PIL import ImageDraw
        d = ImageDraw.Draw(img)
        for x in range(w):
            d.text((x * 16 + 2, 0), str(x % 10), fill=(255, 255, 0))
        for y in range(h):
            d.text((0, y * 16 + 2), str(y % 10), fill=(255, 255, 0))
    return img

def render_tileset_sheet(prim, sec, secondary=True, cols=8):
    """Hoja con todos los metatiles numerados (para diseñar)."""
    from PIL import ImageDraw
    T = load_tileset(sec if secondary else prim)
    n = len(T["metatiles"])
    base = split(prim)[1] if secondary else 0
    rows = (n + cols - 1) // cols
    img = Image.new("RGB", (cols * 40, rows * 24), (30, 30, 30))
    d = ImageDraw.Draw(img)
    for i in range(n):
        x, y = (i % cols) * 40, (i // cols) * 24
        img.paste(render_metatile(prim, sec, base + i), (x, y + 4))
        d.text((x + 17, y + 6), "%d" % (base + i), fill=(255, 255, 255))
    return img
