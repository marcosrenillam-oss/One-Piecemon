"""Compilador de tilesets secundarios a medida.

Permite montar un mapa con piezas de CUALQUIER tileset (Esmeralda o RF/VH) y
con metatiles dibujados a mano, y genera un tileset secundario nuevo para un
primario de Esmeralda (General o Building):

  - Los metatiles del propio primario se usan tal cual (conservan animación).
  - Cada tile 8x8 se compara píxel a píxel con los del primario (con volteos y
    sus 6 paletas); si coincide se reutiliza, si no se copia al secundario.
  - Los colores se reparten en las 7 paletas libres del secundario (6..12).

Uso típico (ver build_foosha.py):
    C = Compilador("gTileset_General")
    nuevo_id = C.mt("gTileset_General_Frlg", "gTileset_VermilionCity", 700)
    otro_id = C.custom(imagen_rgba_16x16, capa_superior_rgba, comportamiento, capa)
    C.escribir("data/tilesets/secondary/foosha")
"""
import os, struct
from PIL import Image
import tilesets as T

LAYER_NORMAL, LAYER_COVERED, LAYER_SPLIT = 0, 1, 2
NPAL_SEC = 7          # paletas 6..12


def _flip(t, hf, vf):
    rows = t[::-1] if vf else t
    return tuple(tuple(r[::-1]) if hf else tuple(r) for r in rows)


def _key(t):
    return tuple(c for r in t for c in r)


def q(c):
    """Color a la precisión real de la GBA (5 bits por canal)."""
    return None if c is None else (c[0] & 0xF8, c[1] & 0xF8, c[2] & 0xF8)


def _qt(t):
    return tuple(tuple(q(c) for c in r) for r in t)


class Compilador:
    def __init__(self, primary):
        self.prim = primary
        P = T.load_tileset(primary)
        self.P = P
        self.ppals = [[q(c) for c in p] for p in P["pals"][:6]]
        # Índice de tiles del primario: píxeles RGB (None = transparente) -> (id, hf, vf, pal)
        self.pindex = {}
        for tid, tl in enumerate(P["tiles"][:512]):
            for pal in range(6):
                rgb = tuple(tuple(None if c == 0 else self.ppals[pal][c] for c in r) for r in tl)
                for hf in (0, 1):
                    for vf in (0, 1):
                        k = _key(_flip(rgb, hf, vf))
                        self.pindex.setdefault(k, (tid, hf, vf, pal))
        self.metas = []        # cada uno: (entradas [8 x ('p', id,hf,vf,pal) | ('n', rgbtile)], atributo)
        self.cache = {}

    # ---------------------------------------------------------------- entrada
    def mt(self, prim, sec, mid, attr=None):
        """Metatile de otro tileset -> id en el tileset compilado."""
        if prim == self.prim and mid < 512 and attr is None:
            return mid
        key = (prim, sec, mid, attr)
        if key in self.cache:
            return self.cache[key]
        ent = T.metatile_entries(prim, sec, mid)
        pal = T.palettes(prim, sec)
        entries = []
        for e in ent:
            tid, hf, vf, pl = e & 0x3FF, (e >> 10) & 1, (e >> 11) & 1, e >> 12
            tl = T.get_tile(prim, sec, tid) or [[0] * 8 for _ in range(8)]
            rgb = tuple(tuple(None if c == 0 else pal[pl][c] for c in r) for r in tl)
            entries.append(_flip(rgb, hf, vf))
        if attr is None:
            attr = self.src_attr(prim, sec, mid)
        nid = self._add(entries, attr)
        self.cache[key] = nid
        return nid

    def src_attr(self, prim, sec, mid):
        nt, nm, npal = T.split(prim)
        TS = T.load_tileset(prim if mid < nm else sec)
        i = mid if mid < nm else mid - nm
        a = TS["attrs"]
        if "Frlg" in prim:              # RF/VH: u32 (comportamiento bits 0-8, capa bits 29-30)
            v = struct.unpack_from("<I", a, 4 * i)[0] if 4 * i + 4 <= len(a) else 0
            return (v & 0xFF) | (((v >> 29) & 3) << 12)
        return struct.unpack_from("<H", a, 2 * i)[0] if 2 * i + 2 <= len(a) else 0

    def custom(self, bottom, top=None, behavior=0, layer=LAYER_NORMAL):
        """Metatile dibujado a mano: imágenes RGBA de 16x16 (alfa 0 = transparente)."""
        def tiles(img):
            img = img.convert("RGBA")
            px = img.load()
            out = []
            for ty in (0, 8):
                for tx in (0, 8):
                    out.append(tuple(tuple(None if px[tx + x, ty + y][3] < 128 else px[tx + x, ty + y][:3]
                                           for x in range(8)) for y in range(8)))
            return out
        empty = tuple(tuple(None for _ in range(8)) for _ in range(8))
        entries = tiles(bottom) + (tiles(top) if top is not None else [empty] * 4)
        return self._add(entries, behavior | (layer << 12))

    def _add(self, entries, attr):
        entries = [_qt(t) for t in entries]
        self.metas.append((entries, attr))
        return 512 + len(self.metas) - 1

    # ---------------------------------------------------------------- salida
    def escribir(self, outdir, nombre_preview=None):
        # 1) Tiles: primero los que ya existen en el primario
        pending = {}                      # clave -> rgbtile
        for entries, _ in self.metas:
            for t in entries:
                k = _key(t)
                if k in self.pindex or all(c is None for c in k):
                    continue
                pending[k] = t
        # 2) Paletas: ¿cabe el tile en una paleta del primario?
        assign = {}
        rest = {}
        for k, t in pending.items():
            cs = {c for c in k if c is not None}
            for p in range(6):
                if cs <= set(self.ppals[p][1:]):
                    assign[k] = ("P", p)
                    break
            else:
                rest[k] = cs
        merge = {}
        while True:
            try:
                slots = self._empaquetar(list(rest.values()))
                break
            except ValueError:
                m = self._fusionar(rest)
                if not m:
                    raise SystemExit("No caben los colores en 7 paletas")
                merge.update(m)
                rest = {k: {m.get(c, c) for c in cs} for k, cs in rest.items()}
        if merge:
            def fix(c):
                while c in merge:
                    c = merge[c]
                return c
            # solo los tiles de paletas nuevas: los del primario conservan sus colores
            pending = {k: (tuple(tuple(None if c is None else fix(c) for c in r) for r in t) if k in rest else t)
                       for k, t in pending.items()}
        for k, cs in rest.items():
            for i, s in enumerate(slots):
                if cs <= s:
                    assign[k] = ("S", i)
                    break
        pals = [sorted(s) for s in slots]
        # 3) Codificar tiles nuevos (deduplicando con volteos)
        tile_data = []                    # listas 8x8 de índices
        tindex = {}                       # (pixels índice) -> (id, hf, vf)
        enc = {}                          # clave rgb -> (tid, hf, vf, pal)

        def encode(k, t):
            kind, p = assign[k]
            if kind == "P":
                cmap = {c: i for i, c in enumerate(self.ppals[p]) if i}
                palnum = p
            else:
                cmap = {c: i + 1 for i, c in enumerate(pals[p])}
                palnum = 6 + p
            idx = tuple(tuple(0 if c is None else cmap[c] for c in r) for r in t)
            for hf in (0, 1):
                for vf in (0, 1):
                    f = _key(_flip(idx, hf, vf))
                    if f in tindex:
                        tid = tindex[f]
                        return (512 + tid, hf, vf, palnum)
            tindex[_key(idx)] = len(tile_data)
            tile_data.append(idx)
            return (512 + len(tile_data) - 1, 0, 0, palnum)

        for k, t in pending.items():
            enc[k] = encode(k, t)
        if len(tile_data) > 512:
            raise SystemExit("Demasiados tiles: %d > 512" % len(tile_data))
        # 4) Metatiles
        mbin = bytearray()
        abin = bytearray()
        for entries, attr in self.metas:
            for t in entries:
                k = _key(t)
                if all(c is None for c in k):
                    tid, hf, vf, pal = 0, 0, 0, 0
                elif k in self.pindex:
                    tid, hf, vf, pal = self.pindex[k]
                else:
                    tid, hf, vf, pal = enc[k]
                mbin += struct.pack("<H", tid | (hf << 10) | (vf << 11) | (pal << 12))
            abin += struct.pack("<H", attr)
        # 5) Ficheros
        os.makedirs(os.path.join(outdir, "palettes"), exist_ok=True)
        full = [list(p) for p in self.P["pals"]]
        for i in range(NPAL_SEC):
            cols = pals[i] if i < len(pals) else []
            full[6 + i] = [(0, 0, 0)] + cols + [(0, 0, 0)] * (15 - len(cols))
        for i, p in enumerate(full):
            with open(os.path.join(outdir, "palettes", "%02d.pal" % i), "w", newline="\r\n") as f:
                f.write("JASC-PAL\n0100\n16\n" + "".join("%d %d %d\n" % tuple(c) for c in p))
        n = max(1, len(tile_data))
        rows = (n + 15) // 16
        img = Image.new("P", (128, rows * 8), 0)
        gray = []
        for i in range(16):
            gray += [i * 17, i * 17, i * 17]
        img.putpalette(gray + [0] * (768 - 48))
        px = img.load()
        for i, t in enumerate(tile_data):
            ox, oy = (i % 16) * 8, (i // 16) * 8
            for y in range(8):
                for x in range(8):
                    px[ox + x, oy + y] = t[y][x]
        img.save(os.path.join(outdir, "tiles.png"))
        open(os.path.join(outdir, "metatiles.bin"), "wb").write(bytes(mbin))
        open(os.path.join(outdir, "metatile_attributes.bin"), "wb").write(bytes(abin))
        self.ntiles = len(tile_data)
        print("%s: %d metatiles, %d tiles nuevos, %d paletas" % (os.path.basename(outdir), len(self.metas), len(tile_data), len(pals)))
        return len(tile_data)

    def _empaquetar(self, sets):
        """Reparte conjuntos de colores (<=15) en el menor número de paletas."""
        sets = sorted({frozenset(s) for s in sets}, key=len, reverse=True)
        # quitar los que están contenidos en otro
        uniq = []
        for s in sets:
            if not any(s <= u for u in uniq):
                uniq.append(s)
        slots = []
        for s in uniq:
            best, bi = None, -1
            for i, sl in enumerate(slots):
                u = sl | s
                if len(u) <= 15:
                    score = len(sl & s) * 100 - len(u)
                    if best is None or score > best:
                        best, bi = score, i
            if bi >= 0:
                slots[bi] |= s
            else:
                slots.append(set(s))
        if len(slots) > NPAL_SEC:
            import random
            rnd = random.Random(1)
            best = slots
            for _ in range(300):
                order = uniq[:]
                rnd.shuffle(order)
                sl = []
                for s in order:
                    cand = [i for i, x in enumerate(sl) if len(x | s) <= 15]
                    if cand:
                        i = max(cand, key=lambda i: len(sl[i] & s))
                        sl[i] |= s
                    else:
                        sl.append(set(s))
                if len(sl) < len(best):
                    best = sl
                if len(best) <= NPAL_SEC:
                    break
            slots = best
        if len(slots) > NPAL_SEC:
            raise ValueError(len(slots))
        return slots

    def _fusionar(self, rest):
        """Une el par de colores más parecido (para ahorrar sitio en las paletas)."""
        cols = set()
        for cs in rest.values():
            cols |= cs
        cols = sorted(cols)
        best = None
        for i, a in enumerate(cols):
            for b in cols[i + 1:]:
                d = sum((x - y) ** 2 for x, y in zip(a, b))
                if best is None or d < best[0]:
                    best = (d, a, b)
        if best is None:
            return {}
        print("  fusiono colores", best[1], best[2])
        return {best[2]: best[1]}


def capas(prim, sec, mid):
    """Devuelve (inferior, superior) como imágenes RGBA 16x16 de un metatile."""
    ent = T.metatile_entries(prim, sec, mid)
    pal = T.palettes(prim, sec)
    out = []
    for layer in range(2):
        img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
        px = img.load()
        for i in range(4):
            e = ent[layer * 4 + i]
            tid, hf, vf, pl = e & 0x3FF, (e >> 10) & 1, (e >> 11) & 1, e >> 12
            tl = T.get_tile(prim, sec, tid)
            if tl is None:
                continue
            ox, oy = (i % 2) * 8, (i // 2) * 8
            for y in range(8):
                for x in range(8):
                    c = tl[7 - y if vf else y][7 - x if hf else x]
                    if c:
                        px[ox + x, oy + y] = pal[pl][c] + (255,)
        out.append(img)
    return out


def bloque(prim, sec, ids, w, h):
    """Une varios metatiles (lista fila a fila) en dos imágenes RGBA grandes (inferior, superior)."""
    b = Image.new("RGBA", (w * 16, h * 16), (0, 0, 0, 0))
    t = Image.new("RGBA", (w * 16, h * 16), (0, 0, 0, 0))
    for i, m in enumerate(ids):
        lo, hi = capas(prim, sec, m)
        b.alpha_composite(lo, ((i % w) * 16, (i // w) * 16))
        t.alpha_composite(hi, ((i % w) * 16, (i // w) * 16))
    return b, t


def trocear(img, w, h):
    """Imagen grande -> lista de imágenes 16x16 (fila a fila)."""
    return [img.crop((x * 16, y * 16, x * 16 + 16, y * 16 + 16)) for y in range(h) for x in range(w)]


def registrar(nombre, carpeta, ntiles):
    """Da de alta (o actualiza) el tileset secundario gTileset_<nombre> en el código."""
    import re
    R = T.ROOT
    d = "data/tilesets/secondary/%s" % carpeta
    marca = "// ONE PIECE tileset %s" % nombre
    # graphics.h
    p = os.path.join(R, "src/data/tilesets/graphics.h")
    s = open(p).read()
    pals = "".join('    INCGFX_U16("%s/palettes/%02d.pal", ".gbapal"),\n' % (d, i) for i in range(16))
    bloque = ('%s\nconst u32 gTilesetTiles_%s[] = INCGFX_U32("%s/tiles.png", ".4bpp.fastSmol", "-num_tiles %d -Wnum_tiles");\n\n'
              'const u16 gTilesetPalettes_%s[][16] =\n{\n%s};\n%s END\n' % (marca, nombre, d, max(1, ntiles), nombre, pals, marca))
    if marca in s:
        s = re.sub(re.escape(marca) + r"\n.*?" + re.escape(marca) + r" END\n", lambda m: bloque, s, flags=re.S)
    else:
        s = s.replace("#if !IS_FRLG\n", "#if !IS_FRLG\n\n" + bloque, 1)
    open(p, "w").write(s)
    # metatiles.h
    p = os.path.join(R, "src/data/tilesets/metatiles.h")
    s = open(p).read()
    if marca not in s:
        s = s.replace("#if !IS_FRLG\n", "#if !IS_FRLG\n\n%s\nconst u16 gMetatiles_%s[] = INCBIN_U16(\"%s/metatiles.bin\");\n"
                      "const u16 gMetatileAttributes_%s[] = INCBIN_U16(\"%s/metatile_attributes.bin\");\n" % (marca, nombre, d, nombre, d), 1)
        open(p, "w").write(s)
    # headers.h
    p = os.path.join(R, "src/data/tilesets/headers.h")
    s = open(p).read()
    if marca not in s:
        s = s.replace("#if !IS_FRLG\n", "#if !IS_FRLG\n\n%s\nconst struct Tileset gTileset_%s =\n{\n    .isCompressed = TRUE,\n"
                      "    .isSecondary = TRUE,\n    .tiles = gTilesetTiles_%s,\n    .palettes = gTilesetPalettes_%s,\n"
                      "    .metatiles = gMetatiles_%s,\n    .metatileAttributes = gMetatileAttributes_%s,\n    .callback = NULL,\n};\n"
                      % (marca, nombre, nombre, nombre, nombre, nombre), 1)
        open(p, "w").write(s)
    # tilesets.h
    p = os.path.join(R, "include/tilesets.h")
    s = open(p).read()
    if "gTileset_%s;" % nombre not in s:
        s = s.replace("extern const struct Tileset gTileset_Building;\n",
                      "extern const struct Tileset gTileset_Building;\nextern const struct Tileset gTileset_%s; %s\n" % (nombre, marca), 1)
        open(p, "w").write(s)
