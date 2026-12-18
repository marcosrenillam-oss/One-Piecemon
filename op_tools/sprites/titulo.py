#!/usr/bin/env python3
"""Logo de la pantalla de título: "ONE-PIECEMON" en amarillo con borde azul
(al estilo del logo original) y el rótulo "EDICIÓN PIRATA" en lugar de
"EMERALD VERSION". Usa las paletas originales, así que solo cambia el dibujo.

Genera graphics/title_screen/pokemon_logo.png y emerald_version.png
(los originales se guardan en op_tools/sprites/originales/ la primera vez).
"""
import os, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter

RAIZ = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
TS = os.path.join(RAIZ, "graphics/title_screen")
ORIG = os.path.join(os.path.dirname(__file__), "originales")
FUENTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def original(nombre):
    os.makedirs(ORIG, exist_ok=True)
    dst = os.path.join(ORIG, "title_" + nombre)
    if not os.path.exists(dst):
        shutil.copy(os.path.join(TS, nombre), dst)
    return Image.open(dst)


def mascara_texto(texto, alto, ancho_max, tam_lienzo, y0):
    """Texto en negrita, estirado en vertical para que parezca un logo."""
    f = ImageFont.truetype(FUENTE, 64)
    caja = f.getbbox(texto)
    w, h = caja[2] - caja[0], caja[3] - caja[1]
    im = Image.new("L", (w + 8, h + 8), 0)
    ImageDraw.Draw(im).text((4 - caja[0], 4 - caja[1]), texto, font=f, fill=255)
    im = im.resize((ancho_max, alto), Image.LANCZOS).point(lambda v: 255 if v > 110 else 0)
    lienzo = Image.new("L", tam_lienzo, 0)
    lienzo.paste(im, ((tam_lienzo[0] - ancho_max) // 2, y0))
    return lienzo


def dilatar(m, n):
    for _ in range(n):
        m = m.filter(ImageFilter.MaxFilter(3))
    return m


def logo():
    base = original("pokemon_logo.png")
    pal = base.getpalette()
    W, H = base.size
    # índices de la paleta original
    NEGRO, AMARILLO, AMARILLO_CLARO, AZUL, AZUL_OSCURO = 0, 35, 36, 45, 79
    # El logo original ocupa x 3..169, y 3..59: el resto no se ve en pantalla.
    m1 = mascara_texto("ONE-PIECE", 30, 160, (172, H), 3)
    # "MON" a la izquierda: a la derecha va el rótulo "EDICIÓN PIRATA"
    m2 = mascara_texto("MON", 22, 64, (80, H), 36)
    m = Image.new("L", (W, H), 0)
    m.paste(m1, (0, 0))
    m.paste(m2, (4, 0), m2)
    borde = dilatar(m, 2)
    sombra = dilatar(m, 3)
    out = Image.new("P", (W, H), NEGRO)
    out.putpalette(pal)
    px = out.load()
    mm, bb, ss = m.load(), borde.load(), sombra.load()
    for y in range(H):
        for x in range(W):
            if mm[x, y]:
                # brillo en la mitad superior de las letras
                px[x, y] = AMARILLO_CLARO if (y < 17 or 36 <= y < 46) else AMARILLO
            elif bb[x, y]:
                px[x, y] = AZUL
            elif ss[x, y]:
                px[x, y] = AZUL_OSCURO
    # sombra desplazada abajo-derecha
    for y in range(H - 1, 1, -1):
        for x in range(W - 1, 1, -1):
            if px[x, y] == NEGRO and bb[x - 2, y - 2]:
                px[x, y] = AZUL_OSCURO
    out.save(os.path.join(TS, "pokemon_logo.png"))


def rotulo():
    base = original("emerald_version.png")
    pal = base.getpalette()
    W, H = base.size
    FONDO, BLANCO, GRIS, OSCURO = 0, 15, 8, 4
    out = Image.new("P", (W, H), FONDO)
    out.putpalette(pal)
    px = out.load()
    for texto, alto, ancho, y0 in (("EDICIÓN", 13, 76, 1), ("PIRATA", 13, 64, 17)):
        m = mascara_texto(texto, alto, ancho, (W, H), y0)
        b = dilatar(m, 1)
        mm, bb = m.load(), b.load()
        for y in range(H):
            for x in range(W):
                if mm[x, y]:
                    px[x, y] = BLANCO if y % 16 < 8 else GRIS
                elif bb[x, y]:
                    px[x, y] = OSCURO
    out.save(os.path.join(TS, "emerald_version.png"))


if __name__ == "__main__":
    logo()
    rotulo()
    print("Logo de título generado")
