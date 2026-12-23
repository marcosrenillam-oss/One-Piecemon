"""Maquetas de estilo (no van en la ROM). Pantallas de mapa de las dos propuestas: Villa Foosha delante del PARTYS BAR."""
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance
import base as B

OP = B.R + "/graphics/object_events/"
X0, Y0 = 184, 100


def base():
    import os, subprocess, tempfile
    prev = os.path.join(tempfile.gettempdir(), "foosha_prev.png")
    if not os.path.exists(prev):
        subprocess.run(["python3", B.R + "/op_tools/maps/build_foosha.py", "--preview", prev], check=True)
    im = Image.open(prev).convert("RGB").crop((X0, Y0, X0 + 240, Y0 + 160))
    return im


def suelo_mask(im):
    a = np.array(im)
    muestras = [(4, 40, 40, 64), (200, 40, 236, 64), (30, 118, 120, 138), (150, 118, 230, 138)]
    cols = set()
    for (x0, y0, x1, y1) in muestras:
        for c in a[y0:y1, x0:x1].reshape(-1, 3):
            cols.add(tuple(c))
    m = np.zeros(a.shape[:2], bool)
    for c in cols:
        m |= (a == c).all(axis=2)
    # solo lo que está unido a las muestras (las paredes del bar tienen colores parecidos)
    et, _ = B.L._componentes(m)
    semillas = set()
    for (x0, y0, x1, y1) in muestras:
        semillas |= set(np.unique(et[y0:y1, x0:x1])) - {0}
    return np.isin(et, list(semillas))


def munecos(im, sombras=True, contorno=False):
    luf = B.sprite(OP + "pics/onepiece/luffy_base.png", OP + "palettes/onepiece/luffy_base.pal", (0, 32, 32, 64))
    mak = B.sprite(OP + "pics/onepiece/makino.png", OP + "palettes/onepiece/makino.pal", (0, 0, 16, 32))
    pos = [(luf, 104, 82), (mak, 124, 62)]
    d = ImageDraw.Draw(im)
    for (s, x, y) in pos:
        if sombras:
            cx = x + s.width // 2
            m = Image.new("L", im.size, 0)
            ImageDraw.Draw(m).ellipse((cx - 6, y + s.height - 4, cx + 6, y + s.height), fill=110)
            im.paste(Image.new("RGB", im.size, (30, 40, 30)), (0, 0), m)
        if contorno:
            al = np.array(s)[..., 3] > 0
            ed = np.zeros_like(al)
            ed[1:] |= al[:-1]; ed[:-1] |= al[1:]; ed[:, 1:] |= al[:, :-1]; ed[:, :-1] |= al[:, 1:]
            ed &= ~al
            px = im.load()
            for (yy, xx) in zip(*np.nonzero(ed)):
                if 0 <= x + xx < 240 and 0 <= y + yy < 160:
                    px[x + xx, y + yy] = (24, 20, 28)
        B.pega(im, s, x, y)


def sombra_objetos(im, suelo, dx, dy, fuerza, tinte):
    obj = ~suelo
    sh = np.zeros_like(obj)
    for k in range(1, max(dx, dy) + 1):
        ox, oy = min(k, dx), min(k, dy)
        sh[oy:, ox:] |= obj[:obj.shape[0] - oy, :obj.shape[1] - ox]
    sh &= suelo
    a = np.array(im).astype(float)
    a[sh] = a[sh] * fuerza + np.array(tinte) * (1 - fuerza)
    return Image.fromarray(a.astype(np.uint8)), sh


def contorno_objetos(im, suelo):
    obj = ~suelo
    ed = np.zeros_like(obj)
    ed[1:] |= obj[:-1]; ed[:-1] |= obj[1:]; ed[:, 1:] |= obj[:, :-1]; ed[:, :-1] |= obj[:, 1:]
    ed &= suelo
    a = np.array(im)
    a[ed] = (a[ed] * 0.35 + np.array((20, 16, 24)) * 0.65).astype(np.uint8)
    return Image.fromarray(a)


def cartel_lugar(im, texto):
    d = ImageDraw.Draw(im)
    w = B.ancho(texto) + 20
    d.rectangle((0, 2, w, 20), fill=(120, 72, 40))
    d.rectangle((0, 4, w - 2, 18), fill=(236, 214, 164), outline=(60, 36, 20))
    d.polygon([(w - 2, 4), (w + 6, 11), (w - 2, 18)], fill=(236, 214, 164), outline=(60, 36, 20))
    B.texto(im, 8, 3, texto, color=(70, 40, 20), sombra=(204, 176, 120))


import random


def textura(base, motas, semilla, n=14):
    """Baldosa de 16x16 que se repite (como un tile de la GBA)."""
    random.seed(semilla)
    t = np.zeros((16, 16, 3), np.uint8)
    t[:] = base
    for col, forma in motas:
        for _ in range(n):
            x, y = random.randrange(16), random.randrange(16)
            for (dx, dy) in forma:
                t[(y + dy) % 16, (x + dx) % 16] = col
    return t


MATA = [(0, 0), (-1, 1), (1, 1), (0, 1)]
PUNTO = [(0, 0)]
BRILLO = [(0, 0), (1, 0)]


def repinta_suelo(im, su, hierba, camino, borde):
    a = np.array(im)
    r, g = a[..., 0].astype(int), a[..., 1].astype(int)
    es_h = su & (g > r)
    es_c = su & ~es_h
    yy, xx = np.mgrid[0:160, 0:240]
    tx, ty = (xx + X0) % 16, (yy + Y0) % 16
    a[es_h] = hierba[ty[es_h], tx[es_h]]
    a[es_c] = camino[ty[es_c], tx[es_c]]
    # borde del camino: hierba más oscura que lo rodea
    ed = np.zeros_like(es_c)
    ed[1:] |= es_c[:-1]; ed[:-1] |= es_c[1:]; ed[:, 1:] |= es_c[:, :-1]; ed[:, :-1] |= es_c[:, 1:]
    ed &= es_h
    a[ed] = borde
    return Image.fromarray(a)


def opcion_a():
    im = base()
    su = suelo_mask(im)
    hierba = textura((104, 188, 80), [((80, 160, 64), MATA), ((144, 216, 104), BRILLO)], 1, 10)
    camino = textura((228, 200, 140), [((204, 172, 112), PUNTO), ((244, 224, 176), PUNTO)], 2, 12)
    im = repinta_suelo(im, su, hierba, camino, (72, 148, 64))
    im = ImageEnhance.Color(im).enhance(1.12)
    im, _ = sombra_objetos(im, su, 3, 3, 0.72, (40, 70, 60))
    munecos(im, sombras=True)
    cartel_lugar(im, "VILLA FOOSHA")
    return B.gba(im)


def opcion_b():
    im = base()
    su = suelo_mask(im)
    hierba = textura((88, 176, 80), [((60, 144, 64), MATA), ((60, 144, 64), MATA), ((128, 204, 100), BRILLO),
                                    ((248, 232, 120), PUNTO)], 3, 9)
    camino = textura((222, 186, 120), [((186, 146, 92), PUNTO), ((240, 214, 160), BRILLO), ((160, 120, 80), PUNTO)], 4, 10)
    im = repinta_suelo(im, su, hierba, camino, (40, 112, 52))
    im = ImageEnhance.Color(im).enhance(1.08)
    im = ImageEnhance.Contrast(im).enhance(1.08)
    # luz de tarde cálida desde arriba a la izquierda
    a = np.array(im).astype(float)
    yy, xx = np.mgrid[0:160, 0:240]
    luz = np.clip(1.0 - (xx + yy) / 600, 0, 1)[..., None]
    a = a * (0.92 + 0.12 * luz) + np.array((255, 200, 120)) * 0.06 * luz
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    im, _ = sombra_objetos(im, su, 6, 4, 0.62, (30, 40, 70))
    im = contorno_objetos(im, su)
    munecos(im, sombras=True, contorno=True)
    d = ImageDraw.Draw(im)
    # caja de diálogo como la de tus láminas
    d.rounded_rectangle((4, 122, 235, 158), radius=3, fill=(18, 44, 50), outline=(150, 190, 186))
    d.rounded_rectangle((6, 124, 233, 156), radius=2, outline=(52, 96, 100))
    d.rounded_rectangle((10, 112, 60, 125), radius=2, fill=(40, 112, 116), outline=(150, 190, 186))
    B.texto(im, 16, 111, "Makino", color=(255, 255, 255), sombra=(20, 60, 64))
    B.texto(im, 12, 126, "¡Bienvenido al PARTYS BAR, Luffy!", color=(255, 255, 255), sombra=(70, 90, 96))
    B.texto(im, 12, 140, "¿Te pongo un zumo de naranja?", color=(255, 255, 255), sombra=(70, 90, 96))
    d.polygon([(224, 150), (230, 150), (227, 154)], fill=(255, 255, 255))
    return B.gba(im)


def ahora():
    im = base()
    munecos(im, sombras=False)
    return im


if __name__ == "__main__":
    im = Image.new("RGB", (720, 160))
    for i, f in enumerate((ahora, opcion_a, opcion_b)):
        im.paste(f(), (240 * i, 0))
    im.resize((1440, 320), Image.NEAREST).save("/tmp/mapa_maqueta.png")
