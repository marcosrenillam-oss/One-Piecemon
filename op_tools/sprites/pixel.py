#!/usr/bin/env python3
"""Utilidades de dibujo pixel art para pantallas completas (arranque, título...).

- Texto con la fuente del propio juego (graphics/fonts/latin_normal.png).
- Texto grande con contorno a partir de una TTF sin suavizado.
- Exportar una imagen RGB a PNG indexado de 8bpp (hasta 256 colores) + mapa
  de baldosas .bin para la GBA, o a 4bpp con baldosas deduplicadas.
"""
import os, re, struct
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def q(c):
    """Color cuantizado a 5 bits por canal, como lo ve la GBA."""
    return tuple((v >> 3) << 3 for v in c[:3])


# ------------------------------------------------------------------ fuente del juego
_charmap = None
_glyphs = None
_widths = None


def _cargar_fuente():
    global _charmap, _glyphs, _widths
    if _charmap is not None:
        return
    _charmap = {}
    for linea in open(os.path.join(ROOT, "charmap.txt"), encoding="utf-8"):
        m = re.match(r"^'(.)'\s*=\s*([0-9A-Fa-f]{2})\s*$", linea)
        if m and m.group(1) not in _charmap:
            _charmap[m.group(1)] = int(m.group(2), 16)
    _glyphs = Image.open(os.path.join(ROOT, "graphics/fonts/latin_normal.png"))
    src = open(os.path.join(ROOT, "src/fonts.c")).read()
    bloque = src.split("gFontNormalLatinGlyphWidths[] = {")[1].split("};")[0]
    _widths = [int(v) for v in re.findall(r"\d+", bloque)]


def ancho_texto(texto):
    _cargar_fuente()
    return sum(_widths[_charmap.get(ch, 0)] for ch in texto)


def texto(img, x, y, cadena, color, sombra=None, centrado=False):
    """Escribe con la fuente normal del juego (glifos de 16x16, índice 1 = tinta,
    índice 2 = sombra en el PNG original)."""
    _cargar_fuente()
    if centrado:
        x = x - ancho_texto(cadena) // 2
    px = img.load()
    for ch in cadena:
        code = _charmap.get(ch, 0)
        gx, gy = (code % 16) * 16, (code // 16) * 16
        for yy in range(16):
            for xx in range(16):
                v = _glyphs.getpixel((gx + xx, gy + yy))
                tx, ty = x + xx, y + yy
                if not (0 <= tx < img.width and 0 <= ty < img.height):
                    continue
                if v == 1:
                    px[tx, ty] = color
                elif v == 2 and sombra is not None:
                    px[tx, ty] = sombra
        x += _widths[code]
    return x


def texto_grande(img, x, y, cadena, tamano, relleno, contorno, grosor=2, fuente="DejaVuSans-Bold.ttf",
                 sombra=None, degradado=None, centrado=True):
    """Letras grandes sin suavizado, con contorno de `grosor` píxeles.
    degradado: lista de colores de arriba a abajo para el relleno."""
    rutas = ["/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/truetype/crosextra/",
             "/usr/share/fonts/truetype/liberation/", "/usr/share/fonts/truetype/freefont/"]
    ruta = next(r + fuente for r in rutas if os.path.exists(r + fuente))
    f = ImageFont.truetype(ruta, tamano)
    caja = f.getbbox(cadena)
    w, h = caja[2] - caja[0], caja[3] - caja[1]
    m = Image.new("1", (w + 2 * grosor + 4, h + 2 * grosor + 4), 0)
    d = ImageDraw.Draw(m)
    d.fontmode = "1"
    d.text((grosor + 2 - caja[0], grosor + 2 - caja[1]), cadena, font=f, fill=1)
    if centrado:
        x = x - m.width // 2
    mp = m.load()
    px = img.load()
    W, H = m.size
    lleno = {(i, j) for i in range(W) for j in range(H) if mp[i, j]}
    borde = set()
    for (i, j) in lleno:
        for di in range(-grosor, grosor + 1):
            for dj in range(-grosor, grosor + 1):
                if abs(di) + abs(dj) <= grosor + (1 if grosor > 1 else 0):
                    borde.add((i + di, j + dj))
    borde -= lleno
    if sombra:
        for (i, j) in borde | lleno:
            tx, ty = x + i + 1, y + j + 2
            if 0 <= tx < img.width and 0 <= ty < img.height:
                px[tx, ty] = sombra
    for (i, j) in borde:
        tx, ty = x + i, y + j
        if 0 <= tx < img.width and 0 <= ty < img.height:
            px[tx, ty] = contorno
    ys = [j for (_, j) in lleno]
    y0, y1 = min(ys), max(ys)
    for (i, j) in lleno:
        tx, ty = x + i, y + j
        if 0 <= tx < img.width and 0 <= ty < img.height:
            if degradado:
                k = min(len(degradado) - 1, (j - y0) * len(degradado) // (y1 - y0 + 1))
                px[tx, ty] = degradado[k]
            else:
                px[tx, ty] = relleno
    return (x, y, x + W, y + H)


# ------------------------------------------------------------------ formas
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def degradado_v(img, x0, y0, x1, y1, colores):
    """Degradado vertical con tramado ordenado entre una lista de colores."""
    px = img.load()
    n = len(colores) - 1
    alto = max(1, y1 - y0)
    for y in range(y0, y1):
        t = (y - y0) / alto * n
        i = min(int(t), n - 1)
        f = t - i
        for x in range(x0, x1):
            px[x, y] = colores[i + 1] if f * 16 > BAYER[y % 4][x % 4] + 0.5 else colores[i]


def elipse(img, cx, cy, rx, ry, color):
    ImageDraw.Draw(img).ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=color)


def poligono(img, puntos, color, borde=None):
    ImageDraw.Draw(img).polygon(puntos, fill=color, outline=borde)


def linea(img, puntos, color, ancho=1):
    ImageDraw.Draw(img).line(puntos, fill=color, width=ancho)


# ------------------------------------------------------------------ exportar
def a_indices(img, paleta_fija=None, max_colores=256, fondo=None):
    """Convierte una imagen RGB en (lista de colores, matriz de índices).
    Si se da paleta_fija, esos colores ocupan los primeros índices en ese orden
    (útil para animar la paleta desde el código). `fondo` va al índice 0."""
    px = img.load()
    usados = []
    vistos = set()
    for y in range(img.height):
        for x in range(img.width):
            c = q(px[x, y])
            if c not in vistos:
                vistos.add(c)
                usados.append(c)
    pal = []
    if fondo is not None:
        pal.append(q(fondo))
    for c in (paleta_fija or []):
        if q(c) not in pal:
            pal.append(q(c))
    for c in usados:
        if c not in pal:
            pal.append(c)
    if len(pal) > max_colores:
        raise SystemExit("Demasiados colores: %d > %d" % (len(pal), max_colores))
    idx = {c: i for i, c in enumerate(pal)}
    datos = [[idx[q(px[x, y])] for x in range(img.width)] for y in range(img.height)]
    return pal, datos


def guardar_8bpp(img, ruta_png, ruta_bin, paleta_fija=None, fondo=None):
    """PNG indexado (gbagfx lo pasa a .8bpp) + mapa de 32 columnas (.bin).
    La imagen debe tener ancho y alto múltiplos de 8."""
    pal, datos = a_indices(img, paleta_fija, 256, fondo)
    out = Image.new("P", img.size)
    out.putdata([v for fila in datos for v in fila])
    flat = [v for c in pal for v in c]
    out.putpalette(flat + [0] * (768 - len(flat)))
    os.makedirs(os.path.dirname(ruta_png), exist_ok=True)
    out.save(ruta_png, bitmap_format="png", optimize=False)
    tw, th = img.width // 8, img.height // 8
    filas = max(32, th)
    mapa = [0] * (32 * filas)
    for ty in range(th):
        for tx in range(tw):
            mapa[ty * 32 + tx] = ty * tw + tx
    open(ruta_bin, "wb").write(struct.pack("<%dH" % len(mapa), *mapa))
    return pal


def guardar_4bpp_dedup(img, ruta_png, ruta_bin, fondo=(0, 0, 0), paleta=0):
    """Una sola paleta de 16 colores; baldosas deduplicadas (con volteos) en una
    tira PNG y su mapa de 32x32 (.bin), como la pantalla de copyright."""
    pal, datos = a_indices(img, None, 16, fondo)
    tw, th = img.width // 8, img.height // 8
    tiles, lookup = [], {}
    mapa = [0] * (32 * 32)

    def clave(t):
        return tuple(tuple(r) for r in t)

    vacia = [[0] * 8 for _ in range(8)]
    tiles.append(vacia)
    lookup[clave(vacia)] = (0, 0)
    for ty in range(th):
        for tx in range(tw):
            t = [datos[ty * 8 + j][tx * 8: tx * 8 + 8] for j in range(8)]
            ent = None
            for flip, var in ((0, t), (1, [r[::-1] for r in t]), (2, t[::-1]), (3, [r[::-1] for r in t[::-1]])):
                k = clave(var)
                if k in lookup:
                    ent = (lookup[k][0], flip)
                    break
            if ent is None:
                lookup[clave(t)] = (len(tiles), 0)
                ent = (len(tiles), 0)
                tiles.append(t)
            n, flip = ent
            mapa[ty * 32 + tx] = n | ((flip & 1) << 10) | ((flip >> 1) << 11) | (paleta << 12)
    out = Image.new("P", (8 * len(tiles), 8))
    for i, t in enumerate(tiles):
        for j in range(8):
            for k in range(8):
                out.putpixel((i * 8 + k, j), t[j][k])
    flat = [v for c in pal for v in c]
    out.putpalette(flat + [0] * (48 - len(flat)))   # exactamente 16 colores
    out.save(ruta_png, bits=4)
    open(ruta_bin, "wb").write(struct.pack("<1024H", *mapa))
    return len(tiles)


def guardar_8bpp_capas(capas, ruta_png, rutas_bin, paleta_fija=None, fondo=None, anchos=None):
    """Varias capas de fondo de 8bpp que comparten paleta y baldosas.

    capas: imágenes RGBA (alfa < 128 = transparente -> índice 0).
    Las baldosas iguales se guardan una vez (la 0 es la vacía) en una tira PNG;
    cada capa recibe su mapa. anchos[i] = 64 da un mapa de 512x256 (dos bloques
    de 32x32: la imagen en el izquierdo y el derecho vacío)."""
    TRANS = (255, 0, 255)
    rgbs = []
    for c in capas:
        c = c.convert("RGBA")
        rgb = Image.new("RGB", c.size, TRANS)
        rgb.paste(c, mask=c.split()[3].point(lambda a: 255 if a >= 128 else 0))
        rgbs.append(rgb)
    alto = sum(r.height for r in rgbs)
    junta = Image.new("RGB", (rgbs[0].width, alto), TRANS)
    y = 0
    for r in rgbs:
        junta.paste(r, (0, y)); y += r.height
    pal, datos = a_indices(junta, paleta_fija, 257, TRANS)
    # el índice 0 (transparente) se pinta del color de fondo pedido
    pal[0] = q(fondo) if fondo is not None else (0, 0, 0)
    if len(pal) > 256:
        raise SystemExit("Demasiados colores: %d > 256" % len(pal))
    tiles, lookup = [[0] * 64], {tuple([0] * 64): 0}
    y0 = 0
    for i, r in enumerate(rgbs):
        tw, th = r.width // 8, r.height // 8
        ancho = (anchos or [32] * len(capas))[i]
        mapa = [0] * (ancho * 32)
        for ty in range(th):
            for tx in range(tw):
                t = tuple(datos[y0 + ty * 8 + j][tx * 8 + k] for j in range(8) for k in range(8))
                if t not in lookup:
                    lookup[t] = len(tiles)
                    tiles.append(list(t))
                mapa[ty * 32 + tx] = lookup[t]      # siempre en el bloque izquierdo
        y0 += r.height
        open(rutas_bin[i], "wb").write(struct.pack("<%dH" % len(mapa), *mapa))
    n = len(tiles)
    filas = (n + 15) // 16
    out = Image.new("P", (128, filas * 8))
    px = out.load()
    for i, t in enumerate(tiles):
        ox, oy = (i % 16) * 8, (i // 16) * 8
        for j in range(8):
            for k in range(8):
                px[ox + k, oy + j] = t[j * 8 + k]
    flat = [v for c in pal for v in c]
    out.putpalette(flat + [0] * (768 - len(flat)))
    out.save(ruta_png, bitmap_format="png", optimize=False)
    return n
