"""Piezas comunes de las maquetas de estilo: letra del juego, sprites del juego y de las láminas."""
import os, re, sys
import numpy as np
from PIL import Image
R = "/home/user/One-Piecemon"
sys.path.insert(0, R + "/op_tools/sprites")
import desde_lamina as L

# ---------- letra del juego (latin_normal) ----------
_CM = {}
for ln in open(R + "/charmap.txt", encoding="utf-8"):
    m = re.match(r"^'(.)'\s*=\s*([0-9A-F]{2})\s*$", ln)
    if m and m.group(1) not in _CM:
        _CM[m.group(1)] = int(m.group(2), 16)
_src = open(R + "/src/fonts.c").read()
_w = _src.split("gFontNormalLatinGlyphWidths[] = {")[1].split("};")[0]
ANCHOS = [int(x) for x in re.findall(r"\d+", _w)]
_FONT = np.array(Image.open(R + "/graphics/fonts/latin_normal.png"))


def texto(img, x, y, s, color=(56, 56, 56), sombra=(216, 216, 216)):
    px = img.load()
    for ch in s:
        g = _CM.get(ch, 0)
        cx, cy = (g % 16) * 16, (g // 16) * 16
        cel = _FONT[cy:cy + 16, cx:cx + 16]
        for yy in range(16):
            for xx in range(16):
                v = cel[yy, xx]
                c = color if v == 1 else sombra if v == 2 else None
                if c and 0 <= x + xx < img.width and 0 <= y + yy < img.height:
                    px[x + xx, y + yy] = c
        x += ANCHOS[g]
    return x


def ancho(s):
    return sum(ANCHOS[_CM.get(ch, 0)] for ch in s)


# ---------- sprites del juego ----------
def pal(ruta):
    ls = open(ruta).read().split("\n")[3:19]
    return [tuple(int(v) for v in l.split()) for l in ls if l.strip()]


def sprite(png, palruta, caja=None):
    im = Image.open(png)
    if caja:
        im = im.crop(caja)
    p = pal(palruta)
    a = np.array(im)
    rgba = np.zeros(a.shape + (4,), np.uint8)
    for i, c in enumerate(p):
        if i == 0:
            continue
        rgba[a == i] = c + (255,)
    return Image.fromarray(rgba, "RGBA")


def poke(nombre, cual):
    d = f"{R}/graphics/pokemon/onepiece/{nombre}/"
    if cual == "frente":
        return sprite(d + "anim_front.png", d + "normal.pal", (0, 0, 64, 64))
    return sprite(d + "back.png", d + "normal.pal")


# ---------- figuras grandes de las láminas ----------
REF = R + "/op_tools/sprites/referencias/"


def lamina(nombre, caja, alto, tol=40):
    img = Image.open(REF + nombre + ".webp")
    fig = L.recortar(img, caja, None, tolerancia=tol)
    return L.escalar(fig, alto / fig.height)


def pega(fondo, fig, x, y):
    fondo.paste(fig, (x, y), fig)


def gba(img):
    """Colores de 15 bits, como en la GBA."""
    a = np.array(img.convert("RGB")) & 0xF8
    return Image.fromarray(a.astype(np.uint8))
