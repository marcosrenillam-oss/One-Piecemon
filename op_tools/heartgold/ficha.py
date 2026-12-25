"""La ficha del capitán (la «ficha de entrenador» del juego) en modo pirata.

- tarjeta nueva de pergamino, dibujada aquí, con las barras donde el juego escribe los datos;
- el retrato es el dibujo de combate de Luffy;
- la pantalla de las insignias sin las caras de los líderes ni su rótulo: el panel liso.

    ficha.construir(phg)     (lo llama pantalla.construir)
"""

import os
import struct

from PIL import Image, ImageDraw

import combate_sprites as CS
import banderas
import nsbmd

# índices 16-27 de las paletas de la tarjeta (solo los usa ella)
COLORES = [(56, 32, 16), (232, 208, 152), (216, 184, 120), (248, 232, 192), (136, 40, 32), (104, 24, 24),
           (248, 248, 248), (248, 200, 56), (208, 172, 108), (255, 244, 216), (152, 112, 64), (248, 248, 240)]
BORDE, PERGAMINO, SOMBRA, BARRA, ROJO, ROJO_OSCURO, BLANCO, ORO, MARCA, LUZ, MARCO, FIRMA = range(16, 28)

LETRAS = {
    "F": ["XXXXX", "X....", "X....", "XXXX.", "X....", "X....", "X...."],
    "I": ["XXX", ".X.", ".X.", ".X.", ".X.", ".X.", "XXX"],
    "C": [".XXX.", "X...X", "X....", "X....", "X....", "X...X", ".XXX."],
    "H": ["X...X", "X...X", "X...X", "XXXXX", "X...X", "X...X", "X...X"],
    "A": [".XXX.", "X...X", "X...X", "XXXXX", "X...X", "X...X", "X...X"],
    "P": ["XXXX.", "X...X", "X...X", "XXXX.", "X....", "X....", "X...."],
    "R": ["XXXX.", "X...X", "X...X", "XXXX.", "X.X..", "X..X.", "X...X"],
    "T": ["XXXXX", "..X..", "..X..", "..X..", "..X..", "..X..", "..X.."],
    " ": ["..."] * 7,
}


def timon(d, cx, cy, r, color, grosor=2):
    """Timón de barco: aro, ocho radios que sobresalen y el cubo."""
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=color, width=grosor)
    k = int(round((r + r // 3) * 0.707))
    largo = r + r // 3
    for dx, dy in ((largo, 0), (-largo, 0), (0, largo), (0, -largo), (k, k), (-k, -k), (k, -k), (-k, k)):
        d.line((cx, cy, cx + dx, cy + dy), fill=color, width=grosor)
    c = max(2, r // 4)
    d.ellipse((cx - c, cy - c, cx + c, cy + c), fill=color)


def rotulo(d, x, y, texto):
    puntos = []
    for i, letra in enumerate(texto):
        dibujo = LETRAS[letra]
        for f, fila in enumerate(dibujo):
            for c, v in enumerate(fila):
                if v == "X":
                    puntos.append((x + c, y + 2 * f, i))
                    puntos.append((x + c, y + 2 * f + 1, i))
        x += len(dibujo[0]) + 2
    for px, py, _ in puntos:
        d.rectangle((px - 1, py - 1, px + 1, py + 2), fill=BORDE)
    for px, py, i in puntos:
        d.point((px, py), fill=ORO if i == 0 else BLANCO)
    return x


def tarjeta(dorso):
    im = Image.new("P", (256, 256), 0)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((2, 1, 253, 167), 8, fill=PERGAMINO, outline=BORDE, width=2)
    d.rounded_rectangle((5, 4, 250, 164), 6, outline=MARCO)
    if not dorso:
        d.rectangle((6, 5, 249, 21), fill=ROJO)
        d.line((6, 22, 249, 22), fill=ROJO_OSCURO, width=2)
        timon(d, 168, 100, 46, MARCA, 5)
        barras = [(10, 25, 118, 39), (130, 25, 245, 39), (10, 49, 158, 63), (10, 73, 158, 87),
                  (10, 105, 158, 119), (10, 129, 245, 142), (10, 145, 245, 159)]
    else:
        barras = [(10, 7, 245, 21), (10, 25, 245, 39), (10, 49, 245, 62), (10, 65, 245, 78), (10, 81, 245, 94)]
    for x0, y0, x1, y1 in barras:
        d.rounded_rectangle((x0, y0, x1, y1), 4, fill=BARRA)
        d.line((x0 + 4, y1, x1 - 4, y1), fill=SOMBRA)
    if dorso:
        d.rectangle((31, 95, 224, 160), fill=FIRMA, outline=MARCO)
    else:
        d.rectangle((167, 47, 240, 120), fill=LUZ, outline=MARCO)
        timon(d, 17, 13, 6, ORO, 1)
        fin = rotulo(d, 30, 7, "FICHA PIRATA")
        timon(d, fin + 10, 13, 6, ORO, 1)
    return im


def teselas(im, numero, lista):
    """La imagen (256x256, índices) como mapa de teselas de 8 bits, sin repetir."""
    mapa = []
    for ty in range(32):
        for tx in range(32):
            t = bytes(im.crop((tx * 8, ty * 8, tx * 8 + 8, ty * 8 + 8)).getdata())
            if t not in numero:
                numero[t] = len(lista)
                lista.append(t)
            mapa.append(numero[t])
    return mapa


def bits(c):
    return c[0] >> 3 | (c[1] >> 3) << 5 | (c[2] >> 3) << 10


def retrato():
    """Luffy de cuerpo entero en 72x72, con 14 colores como mucho."""
    frente, _, pal = CS.dibujar("luffy", "base", 70)
    idx = Image.fromarray(CS.L.indexar(frente, pal))                      # 0 transparente, 1.. la paleta
    idx = idx.crop(idx.getbbox())
    im = Image.new("L", (72, 72), 0)
    im.paste(idx, ((72 - idx.width) // 2, 72 - idx.height))
    px = [tuple(pal[v - 1]) if v else None for v in im.getdata()]
    colores = sorted({p for p in px if p})
    cambia = {}
    while len(colores) > 14:
        a, b = min(((a, b) for i, a in enumerate(colores) for b in colores[i + 1:]),
                   key=lambda p: sum((x - y) ** 2 for x, y in zip(*p)))
        colores.remove(b)
        cambia = {k: (a if v == b else v) for k, v in cambia.items()}
        cambia[b] = a
    return [cambia.get(p, p) if p else None for p in px], colores


def construir(phg):
    ruta = os.path.join(phg, "files", "a", "0", "4", "9")
    with open(ruta, "rb") as f:
        m, fnt = nsbmd.narc_leer(f.read())
    m = [bytearray(x) for x in m]

    def datos(i, marca, salto):
        return m[i].find(marca) + salto

    # --- la tarjeta: pantallas 47 (cara) y 48 (dorso) con las teselas del miembro 41
    numero, lista = {}, []
    numero[bytes(64)] = 0
    lista.append(bytes(64))
    mapas = {47: teselas(tarjeta(False), numero, lista), 48: teselas(tarjeta(True), numero, lista)}
    o = datos(41, b"RAHC", 0x20)
    hueco = len(m[41]) - o
    pix = b"".join(lista)
    assert len(pix) <= hueco, (len(lista), hueco // 64)
    m[41][o:] = pix + bytes(hueco - len(pix))
    for i, mapa in mapas.items():
        o = datos(i, b"NRCS", 0x14)
        struct.pack_into("<1024H", m[i], o, *mapa)

    # --- el retrato: teselas del miembro 44, colocadas por las pantallas 54 (chico) y 55 (chica)
    px, colores = retrato()
    huecos = [81, 82] + list(range(84, 96))
    indice = {c: huecos[k] for k, c in enumerate(colores)}
    numero, lista, mapa = {bytes(64): 0}, [bytes(64)], [0] * 1024
    for ty in range(9):
        for tx in range(9):
            t = bytes(indice.get(px[(ty * 8 + y) * 72 + tx * 8 + x], 0) for y in range(8) for x in range(8))
            if t not in numero:
                numero[t] = len(lista)
                lista.append(t)
            mapa[(6 + ty) * 32 + 21 + tx] = numero[t]
    o = datos(44, b"RAHC", 0x20)
    hueco = len(m[44]) - o
    pix = b"".join(lista)
    assert len(pix) <= hueco, (len(lista), hueco // 64)
    m[44][o:] = pix + bytes(hueco - len(pix))
    for i in (54, 55):
        struct.pack_into("<1024H", m[i], datos(i, b"NRCS", 0x14), *mapa)

    # --- los colores, en todas las paletas de la tarjeta (una por cada categoría)
    o0 = datos(0, b"TTLP", 0x18)
    igual = bytes(m[0][o0 + 2 * 84:o0 + 2 * 96])
    for i in range(41):
        o = datos(i, b"TTLP", 0x18)
        if bytes(m[i][o + 2 * 84:o + 2 * 96]) != igual:
            continue
        for k, c in enumerate(COLORES):
            struct.pack_into("<H", m[i], o + 2 * (16 + k), bits(c))
        for c, h in indice.items():
            struct.pack_into("<H", m[i], o + 2 * h, bits(c))

    insignias(m, datos)
    fondo_sin_bolas(m, datos)
    emblema_timon(m, datos)
    banderas.poner(m, datos)
    dos_filas(phg)
    with open(ruta, "wb") as f:
        f.write(nsbmd.narc_escribir([bytes(x) for x in m], fnt))


def dos_filas(phg):
    """La ficha solo dibuja la segunda fila de medallas con una marca que aquí no se usa: que salga
    en cuanto se gane la novena bandera (las de la Grand Line)."""
    ruta = os.path.join(phg, "asm", "overlay_trainer_card_main.s")
    with open(ruta) as f:
        c = f.read()
    viejo = "\tadd r0, #0x33\n\tldrb r0, [r0]\n\tcmp r0, #0\n"
    assert c.count(viejo) == 1
    # args+6: un bit por medalla; del 8 en adelante son las de la segunda fila
    c = c.replace(viejo, "\tldrh r0, [r0, #6]\n\tlsr r0, r0, #8\n\tcmp r0, #0\n")
    with open(ruta, "w") as f:
        f.write(c)


def insignias(m, datos):
    """Fuera las caras de los líderes y su rótulo: queda el panel liso con el disco."""
    for pantalla in (51, 52):
        o = datos(pantalla, b"NRCS", 0x14)
        n = (len(m[pantalla]) - o) // 2
        e = list(struct.unpack_from("<%dH" % n, m[pantalla], o))
        # las filas de cada panel: desde su borde de arriba hasta el de abajo. La columna 31 es panel
        # liso (o su borde), así que sirve de relleno para todo lo que ocupan las caras
        caras, rotulo_filas = {51: (range(6, 17), (1, 2)), 52: (range(2, 24), (0, 1))}[pantalla]
        for f in caras:
            for c in range(6, 31):                                        # a la izquierda queda el disco
                e[f * 32 + c] = e[f * 32 + 31]
        for f in rotulo_filas:
            for c in range(17):
                e[f * 32 + c] = e[f * 32 + 31]
        struct.pack_into("<%dH" % n, m[pantalla], o, *e)


def _casillas_en(m, datos, pantalla, dibujo):
    """(posición en el mapa, casilla) de una pantalla de 32x32 y el sitio de sus dibujos."""
    o = datos(pantalla, b"NRCS", 0x14)
    mapa = struct.unpack_from("<%dH" % ((len(m[pantalla]) - o) // 2), m[pantalla], o)
    return mapa, datos(dibujo, b"RAHC", 0x20)


def _pon_pixel(m, dibujo, base, e, x, y, v):
    """Cambia el punto (x, y) de la casilla que señala la entrada e del mapa (4 bits)."""
    if e & 0x400:
        x = 7 - x
    if e & 0x800:
        y = 7 - y
    o = base + 32 * (e & 0x3FF) + 4 * y + x // 2
    m[dibujo][o] = (m[dibujo][o] & 0xF0) | v if x % 2 == 0 else (m[dibujo][o] & 0x0F) | v << 4


def fondo_sin_bolas(m, datos):
    """El papel de la pared llevaba Poké Balls: queda un enrejado de rombos."""
    for pantalla, dibujo in ((49, 42), (50, 43)):
        mapa, base = _casillas_en(m, datos, pantalla, dibujo)
        for i in range(len(mapa)):
            for y in range(8):
                for x in range(8):
                    gx, gy = (8 * (i % 32) + x) % 32, (8 * (i // 32) + y) % 32
                    d = abs(gx - 15.5) + abs(gy - 15.5)
                    v = 2 if 14 <= d < 17 else 4 if d < 3 else 1
                    _pon_pixel(m, dibujo, base, mapa[i], x, y, v)


def emblema_timon(m, datos):
    """En el disco de la liga, un timón."""
    mapa, base = _casillas_en(m, datos, 52, 43)
    disco = Image.new("L", (64, 96), 0)
    d = ImageDraw.Draw(disco)
    cx, cy = 27, 58
    d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=12)
    timon(d, cx, cy, 14, 10, 3)
    for y in range(cy - 23, cy + 24):
        for x in range(cx - 23, cx + 24):
            v = disco.getpixel((x, y))
            if v:
                _pon_pixel(m, 43, base, mapa[32 * (y // 8) + x // 8], x % 8, y % 8, v)
