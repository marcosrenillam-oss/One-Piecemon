#!/usr/bin/env python3
"""Cinemática de viaje entre islas: el barco navega, la isla de destino se acerca y, abajo, una
carta náutica marca la ruta. Se salta con A o B.

Aquí se dibujan las capas, se guardan al final de files/a/0/0/7 y se añade al juego la pantalla que
las mueve y el comando de guion "OpViaje origen, destino".

    python3 viaje.py CARPETA_DE_POKEHEARTGOLD     # la instala
    python3 viaje.py vista SALIDA.png CARPETA     # solo la vista previa
"""
import os
import random
import re
import struct
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fondos
import nsbmd
import texturas_op
import vista
from islas import ISLAS

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
HORIZONTE = 118
FUENTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
ROTULO = {
    "foosha": "Rumbo a Villa Foosha", "alvida": "Rumbo al barco de Alvida", "shells": "Rumbo a Shells Town",
    "orange": "Rumbo a Orange Town", "syrup": "Rumbo a Villa Syrup", "cucharon": "Rumbo al Cucharón Dorado",
    "conomi": "Rumbo a la isla Conomi", "loguetown": "Rumbo a Loguetown", "reverse": "Rumbo al Monte Remolino",
    "cabos": "Rumbo al Cabo del Farero", "whiskey": "Rumbo a Whiskey Peak", "little": "Rumbo a Little Garden",
    "drum": "Rumbo a la Isla de Drum", "alabasta": "Rumbo a Alabasta", "jaya": "Rumbo a Jaya",
    "skypiea": "Rumbo a Skypiea", "cormoran": "Rumbo al Bastión Cormorán",
    "anillo": "Rumbo a las Praderas",
    "duermevela": "Rumbo a Duermevela",
    "temporal": "Rumbo a la Cala",
    "azud": "Rumbo a Puerto Azud",
    "sentencia": "Rumbo a Cabo Sentencia",
    "carambano": "Rumbo a los hielos",
    "penumbra": "Rumbo a la niebla",
    "coral": "Rumbo al balneario",
    "manglares": "Rumbo a los manglares",
}
# sitio que ocupa cada isla en la carta
CARTA = {
    "foosha": (34, 160), "alvida": (70, 138), "shells": (64, 100), "orange": (108, 84), "syrup": (92, 50),
    "cucharon": (140, 62), "conomi": (146, 118), "loguetown": (190, 138), "reverse": (214, 98), "cabos": (206, 52),
    "whiskey": (236, 78), "little": (234, 122), "drum": (204, 154),
    "alabasta": (164, 168), "jaya": (120, 166), "skypiea": (84, 150),
    "cormoran": (140, 144),
    "anillo": (108, 132),
    "duermevela": (174, 108),
    "temporal": (210, 130),
    "azud": (188, 84),
    "sentencia": (170, 64),
    "carambano": (150, 40),
    "penumbra": (112, 36),
    "coral": (70, 34),
    "manglares": (40, 34),
}
CLAVES = [i["clave"] for i in ISLAS if i["clave"] in CARTA]       # los arcos nuevos se descubren navegando


# ---------------------------------------------------------------- arriba
def cielo():
    im = Image.new("RGB", (256, 192))
    d = ImageDraw.Draw(im)
    fondos.degradado(d, 0, HORIZONTE, (96, 160, 240), (208, 236, 255), 8)
    fondos.nube(d, 36, 22, 11)
    fondos.nube(d, 150, 40, 8)
    fondos.nube(d, 214, 16, 9)
    fondos.degradado(d, HORIZONTE, 192, (72, 144, 224), (32, 92, 176), 8)
    r = random.Random(8)
    for _ in range(170):
        x, y = r.randrange(256), r.randrange(HORIZONTE + 2, 190)
        d.line((x, y, x + 2 + (y - HORIZONTE) // 10, y), fill=(128, 188, 248))
    return im.convert("RGBA")


def olas():
    """Primer término: crestas que dan la vuelta cada 256 puntos."""
    im = Image.new("RGBA", (256, 256))
    d = ImageDraw.Draw(im)
    r = random.Random(5)
    for fila, y in enumerate((172, 184)):
        for k in range(5):
            x = (k * 256 // 5 + fila * 27 + r.randrange(14)) % 256
            for dx in (0, -256):                       # la que se sale por un lado entra por el otro
                d.arc((x + dx, y, x + dx + 24, y + 12), 190, 350, fill=(232, 248, 255, 255), width=2)
                d.arc((x + dx + 18, y + 3, x + dx + 36, y + 11), 190, 340, fill=(168, 212, 255, 255), width=1)
    return im


def barco():
    """El Going Merry de perfil (dos fotogramas), recortado a buen tamaño de la lámina del usuario
    (barco_recortar.py, merry_viaje)."""
    hoja = _sin_fondo(Image.open(os.path.join(RAIZ, "graphics", "field_effects", "pics", "onepiece", "merry_viaje.png")))
    im = Image.new("RGBA", (512, 256))
    for k in range(2):
        im.alpha_composite(hoja.crop((128 * k, 0, 128 * k + 128, 128)), (k * 256 + 4, 62))
    return im


def sunny():
    """El Thousand Sunny de perfil (barco_recortar.py, sunny)."""
    hoja = Image.open(os.path.join(RAIZ, "graphics", "field_effects", "pics", "onepiece", "sunny_viaje.png")).convert("RGBA")
    im = Image.new("RGBA", (512, 256))
    for k in range(2):
        im.alpha_composite(hoja.crop((192 * k, 0, 192 * k + 192, 128)), (k * 256 + 4, 62))
    return im


def balsa():
    """Antes de tener el Merry se viaja en la balsa (la misma del mar, al doble)."""
    hoja = _sin_fondo(Image.open(os.path.join(RAIZ, "graphics", "field_effects", "pics", "onepiece", "balsa.png")))
    im = Image.new("RGBA", (512, 256))
    for k, f in enumerate((9, 11)):
        cuadro = hoja.crop((0, f * 64, 64, f * 64 + 64))
        im.alpha_composite(cuadro.resize((128, 128), Image.NEAREST), (k * 256 + 4, 66))
    return im


def _sin_fondo(im):
    """Las hojas de muñecos usan el color de la esquina como transparente."""
    a = np.array(im.convert("RGBA"))
    a[(a[..., :3] == a[0, 0, :3]).all(-1), 3] = 0
    return Image.fromarray(a)


# ---------------------------------------------------------------- las islas, con piezas del juego
# Cada isla es una maqueta: el suelo con las texturas de los mapas y, encima, los mismos edificios,
# árboles y rocas que se pisan luego, vistos a lo lejos (a la mitad de tamaño).
_JUEGO = {}


def _juego(phg):
    base = os.path.join(phg, "files", "a", "0", "4")
    _JUEGO["modelos"] = nsbmd.narc_leer(open(os.path.join(base, "0"), "rb").read())[0]
    d = nsbmd.narc_leer(open(os.path.join(base, "4"), "rb").read())[0][2]
    _JUEGO["texturas"] = nsbmd.texturas(d, nsbmd.u32(d, 16))
    texturas_op.cargar_juego(phg)


def _textura(nombre):
    """Una textura de los mapas: las nuestras (op_*, a_*) o una del juego."""
    if nombre in texturas_op.DIBUJOS:
        im = texturas_op.DIBUJOS[nombre]().convert("RGBA")
        a = np.array(im)
        a[(a[..., :3] == texturas_op.NADA).all(-1), 3] = 0
        return Image.fromarray(a)
    tex, plt = _JUEGO["texturas"]
    paleta = next(p for p in (nombre + "_pl", nombre, nombre.replace("gs", "")) if p in plt)
    return Image.fromarray(vista.decodificar(tex, plt, nombre, paleta)).convert("RGBA")


def _edificio(n, k=0.5):
    """El modelo n del exterior, pintado con la cámara del juego."""
    x = _JUEGO["modelos"][n]
    tex, plt = nsbmd.texturas(x, nsbmd.u32(x, 20))
    cache, tris = {}, []
    for t, p, cara in vista.modelo_caras(x):
        tx = None
        if t in tex and p in plt:
            if (t, p) not in cache:
                cache[t, p] = vista.decodificar(tex, plt, t, p)
            tx = cache[t, p]
        v = [((a[0][0], a[0][1] + 16, a[0][2]), a[1]) for a in cara]
        tris += [(tx, (v[0], v[i], v[i + 1])) for i in range(1, len(v) - 1)]
    pts = np.array([[a[0][0], a[0][2] - (a[0][1] - 16)] for _, t in tris for a in t])
    (x0, z0), (x1, z1) = pts.min(0), pts.max(0)
    a = np.array(vista.pintar(tris, int(x1 - x0) + 2, int(z1 - z0) + 2, x0, z0).convert("RGBA"))
    a[(a[..., :3] == 0).all(-1), 3] = 0                  # el fondo de la maqueta
    im = Image.fromarray(a)
    return _reducir(im.crop(im.getbbox()), k)


def _reducir(im, k):
    return im if k == 1 else im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST)


def _pon(im, pieza, x, y):
    """Pega la pieza con el centro de su base en (x, y)."""
    im.alpha_composite(pieza, (int(x - pieza.width // 2), int(y - pieza.height)))


def _relleno(im, textura, forma, borde=None, tinte=None):
    """Rellena con la textura repetida el hueco que dibuje 'forma(draw, color, contorno)'."""
    mascara = Image.new("L", im.size)
    forma(ImageDraw.Draw(mascara), 255, None)
    t = _textura(textura)
    if tinte:
        a = np.array(t).astype(float)
        a[..., :3] *= tinte
        t = Image.fromarray(a.astype(np.uint8))
    fondo = Image.new("RGBA", im.size)
    for x in range(0, im.width, t.width):
        for y in range(0, im.height, t.height):
            fondo.paste(t, (x, y))
    im.paste(fondo, (0, 0), mascara)
    if borde:
        forma(ImageDraw.Draw(im), None, borde)


def _elipse(caja):
    return lambda d, c, b: d.ellipse(caja, fill=c, outline=b)


def _poli(puntos):
    return lambda d, c, b: d.polygon(puntos, fill=c, outline=b)


def _suelo(im, c, ancho, suelo="grass01gs", playa="beach01"):
    _relleno(im, playa, _elipse((c - ancho, 104, c + ancho, 136)), (150, 130, 96))
    if suelo:
        _relleno(im, suelo, _elipse((c - ancho + 12, 102, c + ancho - 12, 127)), (64, 120, 84))
    ImageDraw.Draw(im).line((c - ancho - 4, 137, c + ancho + 4, 137), fill=(200, 230, 255))


def _arboles(im, sitios, k=0.5):
    arbol = _reducir(_textura("tree01gs"), k)
    for x, y in sorted(sitios, key=lambda s: s[1]):
        _pon(im, arbol, x, y)


def _bosque(im, c, x0, x1, y, k=0.5, paso=14):
    _arboles(im, [(c + x, y + (i % 2) * 4) for i, x in enumerate(range(x0, x1, paso))], k)


def _monte(im, x, base, ancho, alto, textura, borde, cumbre=0.18):
    """Un pico (o volcán, con la cumbre ancha) cubierto con una textura de roca."""
    cima = base - alto
    puntos = (x - ancho, base, x - int(ancho * cumbre), cima, x + int(ancho * cumbre), cima, x + ancho, base)
    _relleno(im, textura, _poli(puntos), borde)


def _nave(im, x, y, palos=(), popa=True):
    """Un barco grande hecho con las piezas del de Alvida."""
    casco = _textura("a_casco")
    ancho = 116
    for i in palos:
        _pon(im, _reducir(_textura("a_palo%d" % (1 + (i > 0))), 0.75), x + i, y - 18)
    if popa:
        _pon(im, _reducir(_textura("a_castillo"), 0.5), x + 34, y - 18)
    forma = Image.new("L", im.size)
    puntos = (x - ancho // 2, y - 22, x + ancho // 2, y - 22, x + ancho // 2 - 14, y, x - ancho // 2 + 16, y)
    ImageDraw.Draw(forma).polygon(puntos, fill=255)
    fondo = Image.new("RGBA", im.size)
    for px in range(x - ancho // 2, x + ancho // 2, casco.width):
        fondo.paste(_reducir(casco, 1), (px, y - 22))
    im.paste(fondo, (0, 0), forma)
    d = ImageDraw.Draw(im)
    d.polygon(puntos, outline=(56, 30, 20))
    d.line((x - ancho // 2 - 6, y + 1, x + ancho // 2 + 6, y + 1), fill=(200, 230, 255))


def isla_foosha(im, c):
    _suelo(im, c, 100)
    _bosque(im, c, -80, 84, 108)
    for x, y, m in ((-46, 120, 41), (4, 116, 112), (52, 122, 41)):
        _pon(im, _edificio(m), c + x, y)
    for x, y in ((-72, 112), (30, 104), (78, 112)):
        _pon(im, _reducir(_textura("a_molino"), 0.75), c + x, y)


def isla_alvida(im, c):
    _nave(im, c, 126, palos=(-30, 4))


def isla_shells(im, c):
    _suelo(im, c, 100, "roadkk_01")
    _bosque(im, c, -82, -52, 114)
    _bosque(im, c, 58, 88, 114)
    for x in (-44, 44):
        _pon(im, _edificio(113), c + x, 116)
    _pon(im, _edificio(167, 0.6), c, 122)


def isla_orange(im, c):
    _suelo(im, c, 100, "roadkk_01")
    for x, y, m in ((-70, 114, 41), (-38, 120, 102), (44, 120, 41), (76, 114, 102)):
        _pon(im, _edificio(m), c + x, y)
    _pon(im, _edificio(87, 0.75), c + 2, 122)


def isla_syrup(im, c):
    _suelo(im, c, 100)
    _relleno(im, "grass02", lambda d, col, b: d.pieslice((c - 70, 70, c + 70, 170), 180, 360, fill=col, outline=b),
             (56, 112, 72))
    _bosque(im, c, -84, -34, 118)
    _bosque(im, c, 44, 90, 118)
    _pon(im, _edificio(317, 0.6), c, 100)
    for x in (-52, 52):
        _pon(im, _edificio(312, 0.4), c + x, 122)


def isla_cucharon(im, c):
    _nave(im, c, 128, popa=False)
    _pon(im, _edificio(181, 0.4), c, 108)


def isla_conomi(im, c):
    _suelo(im, c, 100)
    _bosque(im, c, -86, 30, 108)
    _bosque(im, c, -80, 12, 122)
    _pon(im, _edificio(10, 0.6), c + 46, 122)


def isla_loguetown(im, c):
    _suelo(im, c, 108, "roadkk_01")
    for x, y, m, k in ((-82, 114, 41, .5), (-54, 118, 102, .5), (54, 118, 41, .5), (82, 114, 102, .5),
                       (-24, 112, 167, .45), (26, 112, 113, .55)):
        _pon(im, _edificio(m, k), c + x, y)
    _pon(im, _edificio(97, 0.55), c, 126)


def isla_reverse(im, c):
    _monte(im, c - 46, 130, 70, 80, "cliffkn", (64, 52, 56))
    _monte(im, c + 50, 130, 66, 68, "cliffkn", (64, 52, 56))
    _monte(im, c, 132, 78, 112, "cliffkn", (64, 52, 56), cumbre=0.1)
    _relleno(im, "sea_un", _poli((c - 5, 20, c + 5, 20, c + 16, 132, c - 16, 132)), (216, 240, 255))
    roca = _reducir(_textura("sea_rock"), 1)
    for x in (-70, -34, 40, 74):
        _pon(im, roca, c + x, 140)


def isla_cabos(im, c):
    _suelo(im, c, 96, "grass02")
    _bosque(im, c, 40, 84, 112)
    _pon(im, _edificio(113, 0.75), c - 30, 118)
    _pon(im, _edificio(41, 0.6), c + 18, 122)
    for x in (-78, -60, 70):
        _pon(im, _textura("rock01"), c + x, 134)


def isla_little(im, c):
    _suelo(im, c, 104)
    for x, alto in ((c - 30, 80), (c + 34, 66)):                # los dos volcanes, humeando
        _monte(im, x, 112, 48, alto, "cliffkn", (64, 44, 36))
        d = ImageDraw.Draw(im)
        cima = 112 - alto
        d.polygon((x - 8, cima, x + 8, cima, x + 2, cima + 26, x - 3, cima + 16), fill=(240, 128, 40))
        for dx, dy, r in ((0, -8, 7), (8, -18, 9), (2, -28, 6)):
            d.ellipse((x + dx - r, cima + dy - r, x + dx + r, cima + dy + r), fill=(214, 212, 218), outline=(150, 146, 158))
    _bosque(im, c, -90, 96, 116, paso=12)
    _bosque(im, c, -76, 80, 128, paso=16)


def isla_whiskey(im, c):
    _suelo(im, c, 100, "road01")
    for x, ancho, alto in ((c - 46, 26, 62), (c + 6, 34, 80), (c + 52, 24, 54)):    # montes cactus
        def cactus(d, col, b, x=x, ancho=ancho, alto=alto):

            d.rounded_rectangle((x - ancho // 2, 108 - alto, x + ancho // 2, 112), ancho // 2, fill=col, outline=b)
            for lado, y in ((-1, 108 - alto // 2), (1, 108 - alto * 2 // 3)):
                bx = x + lado * (ancho // 2 + 7)
                if col is not None:                  # el codo, sin contorno
                    d.rectangle((min(x + lado * ancho // 3, bx), y, max(x + lado * ancho // 3, bx), y + 8), fill=col)
                d.rounded_rectangle((bx - 6, y - 16, bx + 6, y + 8), 6, fill=col, outline=b)
        _relleno(im, "grass02", cactus, (40, 88, 60), tinte=(0.6, 0.75, 0.6))
    for x, y in ((-70, 120), (-36, 124), (14, 122), (48, 126), (78, 118)):
        _pon(im, _edificio(312, 0.35), c + x, y)


def isla_drum(im, c):
    _suelo(im, c, 104, "op_nieve", "op_nievep")
    for x, ancho, alto in ((c - 52, 22, 52), (c + 2, 30, 52), (c + 54, 20, 44)):    # las montañas tambor
        def tambor(d, col, b, x=x, ancho=ancho, alto=alto):
            d.rounded_rectangle((x - ancho, 110 - alto, x + ancho, 114), 12, fill=col, outline=b)
        _relleno(im, "cliffkn", tambor, (80, 90, 140))
        a = np.array(im)                                        # la roca, helada
        azul = a[..., :3].astype(int)
        zona = Image.new("L", im.size)
        tambor(ImageDraw.Draw(zona), 255, None)
        sel = np.array(zona) > 0
        gris = azul[sel].mean(axis=1)
        a[..., :3][sel] = np.stack([gris * 0.85 + 20, gris * 0.9 + 28, gris + 60], 1).clip(0, 255).astype(np.uint8)
        im.paste(Image.fromarray(a))
        ImageDraw.Draw(im).chord((x - ancho, 110 - alto - 8, x + ancho, 110 - alto + 16), 180, 360, fill=(248, 251, 255))
    _pon(im, _edificio(263, 0.16), c + 2, 62)
    pino = _reducir(_textura("tree01gs"), 0.5)
    a = np.array(pino).astype(int)
    claro = (a[..., 1] > 120) & (a[..., 3] > 0)
    a[claro, :3] = (240, 248, 255)
    pino = Image.fromarray(a.astype(np.uint8))
    for i, x in enumerate(range(-84, 90, 18)):
        _pon(im, pino, c + x, 122 + (i % 2) * 5)


def isla_alabasta(im, c):
    _suelo(im, c, 112, None, "op_arena")
    for x, ancho, alto in ((c - 76, 34, 22), (c + 70, 40, 28)):                     # dunas
        _relleno(im, "op_arena", lambda d, col, b, x=x, ancho=ancho, alto=alto: d.pieslice(
            (x - ancho, 116 - alto, x + ancho, 116 + alto), 180, 360, fill=col, outline=b), (176, 132, 76))
    _monte(im, c + 66, 118, 32, 52, "op_arenap", (140, 104, 60), cumbre=0.0)        # la pirámide
    _pon(im, _edificio(146, 0.45), c - 8, 114)
    for x, y, m in ((-62, 120, 282), (-36, 128, 272), (22, 126, 272), (46, 122, 282)):
        _pon(im, _edificio(m, 0.45), c + x, y)


def isla_jaya(im, c):
    _suelo(im, c, 110)
    for x, ancho, alto in ((c - 78, 30, 46), (c + 68, 34, 38)):                     # los acantilados
        _monte(im, x, 116, ancho, alto, "cliffkn", (96, 76, 52), cumbre=0.6)
    _bosque(im, c, -54, 58, 104, paso=12)
    _bosque(im, c, -44, 48, 118, paso=14)
    for x, y, m, f in ((-70, 126, 41, 0.45), (-46, 130, 37, 0.45), (52, 128, 41, 0.45)):
        _pon(im, _edificio(m, f), c + x, y)
    _pon(im, _edificio(113, 0.5), c + 78, 122)                                      # la torre de Cricket
    d = ImageDraw.Draw(im)                                                          # la corriente al cielo
    d.rectangle((c + 100, 8, c + 114, 112), fill=(176, 214, 250))
    for x, col in ((c + 103, (244, 250, 255)), (c + 109, (214, 236, 255))):
        d.line((x, 8, x, 112), fill=col, width=3)
    for dx, dy, r in ((-6, 112, 8), (8, 110, 10), (20, 114, 7), (6, 12, 12), (20, 18, 8), (-6, 18, 8)):
        d.ellipse((c + 100 + dx - r, dy - r, c + 100 + dx + r, dy + r), fill=(246, 250, 255))


def isla_skypiea(im, c):
    d = ImageDraw.Draw(im)
    for x0, x1, y in ((-140, 150, 112), (-110, 120, 124), (-70, 90, 134)):        # el suelo de nubes
        for x in range(x0, x1, 14):
            d.ellipse((c + x - 14, y - 10, c + x + 14, y + 10), fill=(246, 250, 255))
    _bosque(im, c, 20, 96, 104, paso=12)
    _pon(im, _edificio(97, 0.5), c - 8, 126)                                       # la Puerta del Cielo
    for x, y, m in ((-96, 112, 282), (-62, 120, 272), (56, 122, 113)):
        _pon(im, _edificio(m, 0.45), c + x, y)


def isla_cormoran(im, c):
    _suelo(im, c, 112, "road01")
    for x, ancho, alto in ((c - 76, 30, 64), (c + 74, 34, 56)):                      # las dos puntas de roca
        _monte(im, x, 118, ancho, alto, "cliffkn", (84, 80, 92), cumbre=0.55)
    d = ImageDraw.Draw(im)
    for x0 in (-64, 40):                                                             # las torres de la bocana
        def torre(d, col, b, x0=c + x0):
            d.rectangle((x0, 62, x0 + 22, 116), fill=col, outline=b)
            for k in (0, 9, 18):
                d.rectangle((x0 + k, 54, x0 + k + 4, 62), fill=col, outline=b)
        _relleno(im, "cliffkn", torre, (96, 96, 112), tinte=(1.15, 1.2, 1.3))
        d.rectangle((c + x0 + 8, 76, c + x0 + 14, 86), fill=(40, 40, 60))

    def muralla(d, col, b):
        d.rectangle((c - 40, 84, c + 38, 112), fill=col, outline=b)
        for x in range(c - 40, c + 36, 12):
            d.rectangle((x, 78, x + 6, 84), fill=col, outline=b)
    _relleno(im, "cliffkn", muralla, (96, 96, 112), tinte=(1.1, 1.14, 1.22))
    d.chord((c - 12, 96, c + 10, 128), 180, 360, fill=(48, 52, 76))                  # la puerta del mar
    for x, y, m in ((-46, 128, 272), (30, 126, 282)):
        _pon(im, _edificio(m, 0.45), c + x, y)


def isla_anillo(im, c):
    _suelo(im, c, 118, "grass01gs")
    _bosque(im, c, -104, -40, 112, paso=16)
    _bosque(im, c, 48, 108, 110, paso=15)
    for x, y, m in ((-18, 118, 41), (26, 122, 37)):
        _pon(im, _edificio(m, 0.5), c + x, y)


def isla_duermevela(im, c):
    _monte(im, c, 116, 92, 66, "cliffkn", (96, 92, 120), cumbre=0.4)
    _suelo(im, c, 120, "grass01gs")
    _pon(im, _edificio(263, 0.32), c, 76)
    _bosque(im, c, -108, -40, 114, paso=13)
    _bosque(im, c, 46, 110, 112, paso=13)
    for x, m in ((-22, 22), (24, 41)):
        _pon(im, _edificio(m, 0.42), c + x, 126)
    velo = Image.new("RGBA", im.size)                                # la niebla a ras de suelo
    d = ImageDraw.Draw(velo)
    for x, y, a in ((-96, 116, 90), (-30, 122, 70), (44, 112, 80), (90, 124, 90), (0, 92, 60)):
        d.ellipse((c + x - 46, y - 7, c + x + 46, y + 7), fill=(232, 236, 250, a))
    im.alpha_composite(velo)


def isla_temporal(im, c):
    _monte(im, c - 74, 116, 46, 58, "cliffkn", (96, 92, 120), cumbre=0.55)      # el farallón de la gruta
    _monte(im, c + 76, 116, 44, 38, "op_nieve", (176, 196, 224), cumbre=0.4)     # el cabo helado
    _suelo(im, c, 116, "grass01gs")
    _bosque(im, c, -52, -14, 110, paso=13)
    _pon(im, _edificio(272, 0.42), c - 58, 124)
    _pon(im, _edificio(168, 0.3), c + 26, 150)                                  # el barco fondeado


def isla_azud(im, c):
    _suelo(im, c, 122, "grass01gs")
    for x, m, y in ((-72, 41, 120), (-44, 272, 112), (0, 146, 116), (46, 22, 112), (74, 41, 122)):
        _pon(im, _edificio(m, 0.42 if m != 146 else 0.3), c + x, y)
    d = ImageDraw.Draw(im)                                                     # el canal y su puente
    d.polygon((c - 8, 120, c + 8, 120, c + 20, 136, c - 20, 136), fill=(72, 144, 224))
    d.rectangle((c - 18, 126, c + 18, 129), fill=(196, 196, 204), outline=(96, 96, 112))
    _bosque(im, c, -108, -84, 118, paso=13)
    _bosque(im, c, 90, 112, 118, paso=13)

def isla_sentencia(im, c):
    _suelo(im, c, 122, "grass01gs")
    for x, m, y, e in ((-64, 249, 116, 0.34), (0, 146, 114, 0.34), (64, 249, 116, 0.34), (92, 113, 122, 0.36)):
        _pon(im, _edificio(m, e), c + x, y)
    d = ImageDraw.Draw(im)                                                     # el foso y su puente
    d.rectangle((c - 56, 124, c + 56, 129), fill=(72, 144, 224))
    d.rectangle((c - 7, 122, c + 7, 131), fill=(196, 196, 204), outline=(96, 96, 112))
    _bosque(im, c, -108, -84, 118, paso=13)


def isla_carambano(im, c):
    _suelo(im, c, 118, "op_nieve", "op_hielo")
    for x, ancho, alto in ((-96, 30, 46), (94, 34, 54), (-52, 22, 30)):
        _monte(im, c + x, 118, ancho, alto, "op_nieve", (150, 180, 220), 0.1)
    _pon(im, _edificio(146, 0.34), c + 8, 114)
    for x in (-40, 56):
        _pon(im, _edificio(249, 0.34), c + x, 116)


def isla_penumbra(im, c):
    _suelo(im, c, 118, "grass02", "bridge_c")
    _bosque(im, c, -104, -40, 116, paso=13)
    _bosque(im, c, 58, 104, 116, paso=13)
    _pon(im, _edificio(263, 0.34), c + 10, 114)
    _pon(im, _edificio(113, 0.34), c - 22, 116)


def isla_coral(im, c):
    _suelo(im, c, 118, "roadkk_01", "bridge_c")
    _pon(im, _edificio(282, 0.34), c - 34, 116)
    _pon(im, _edificio(87, 0.34), c + 34, 116)
    _pon(im, _edificio(78, 0.34), c, 116)


def isla_manglares(im, c):
    _suelo(im, c, 118, "grass01gs", "bridge_c")
    _bosque(im, c, -108, -46, 116, paso=13)
    _bosque(im, c, 50, 108, 116, paso=13)
    _pon(im, _edificio(146, 0.34), c + 4, 114)


def isla(clave):
    im = Image.new("RGBA", (512, 256))
    globals()["isla_" + clave](im, 384)                       # queda en x = 168 de la pantalla
    return im


# ---------------------------------------------------------------- abajo
def carta(destino):
    im = Image.new("RGB", (256, 192), (236, 214, 160))
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    r = random.Random(12)
    for _ in range(420):
        x, y = r.randrange(256), r.randrange(192)
        d.point((x, y), (222, 196, 140))
    for y in range(34, 184, 16):
        for x in range((y // 16 % 2) * 14 + 8, 248, 40):
            d.arc((x, y, x + 8, y + 6), 200, 340, fill=(190, 164, 116))
            d.arc((x + 8, y, x + 16, y + 6), 200, 340, fill=(190, 164, 116))
    d.rectangle((2, 2, 253, 189), outline=(120, 84, 48), width=3)
    d.rectangle((7, 7, 248, 184), outline=(176, 136, 88))
    for a, b in zip(CLAVES, CLAVES[1:]):                                 # la ruta, a trazos
        (x0, y0), (x1, y1) = CARTA[a], CARTA[b]
        pasos = max(abs(x1 - x0), abs(y1 - y0))
        for i in range(0, pasos, 7):
            d.line((x0 + (x1 - x0) * i // pasos, y0 + (y1 - y0) * i // pasos,
                    x0 + (x1 - x0) * min(i + 3, pasos) // pasos, y0 + (y1 - y0) * min(i + 3, pasos) // pasos),
                   fill=(200, 40, 40))
    for clave, (x, y) in CARTA.items():
        d.ellipse((x - 5, y - 4, x + 5, y + 4), fill=(112, 160, 88), outline=(84, 64, 40))
        if clave == destino:
            d.line((x - 7, y - 7, x + 7, y + 7), fill=(200, 40, 40), width=3)
            d.line((x - 7, y + 7, x + 7, y - 7), fill=(200, 40, 40), width=3)
    # rosa de los vientos
    cx, cy = 34, 62
    d.polygon((cx, cy - 16, cx + 4, cy, cx, cy + 16, cx - 4, cy), fill=(150, 104, 60))
    d.polygon((cx - 16, cy, cx, cy - 4, cx + 16, cy, cx, cy + 4), fill=(184, 136, 80))
    d.text((cx - 3, cy - 28), "N", font=ImageFont.truetype(FUENTE, 9), fill=(120, 84, 48))
    # cartela con el destino
    f = ImageFont.truetype(FUENTE, 12)
    texto = ROTULO[destino]
    ancho = int(d.textlength(texto, font=f))
    d.rectangle((128 - ancho // 2 - 10, 11, 128 + ancho // 2 + 10, 31), fill=(120, 76, 44), outline=(84, 64, 40), width=2)
    d.text((128 - ancho // 2, 14), texto, font=f, fill=(250, 232, 176))
    return im.convert("RGBA")


def marcador():
    im = Image.new("RGBA", (256, 256))
    d = ImageDraw.Draw(im)
    d.polygon((1, 9, 15, 9, 12, 14, 4, 14), fill=(150, 92, 52, 255), outline=(60, 36, 20, 255))
    d.line((8, 0, 8, 9), fill=(60, 36, 20, 255))
    d.polygon((9, 1, 15, 7, 9, 7), fill=(250, 248, 238, 255), outline=(60, 36, 20, 255))
    d.polygon((7, 2, 3, 7, 7, 7), fill=(250, 248, 238, 255), outline=(60, 36, 20, 255))
    return im


# ---------------------------------------------------------------- formato de la consola
def capa(im, paleta, ancho=256):
    """RGBA -> (casillas de 4 bits, mapa, 16 colores): como mucho 15 colores y 1024 casillas."""
    lienzo = Image.new("RGBA", (ancho, 256))
    lienzo.paste(im, (0, 0))
    if im.height < 256:                          # lo que queda bajo la pantalla repite la última fila
        lienzo.paste(im.crop((0, im.height - 8, im.width, im.height)).resize((im.width, 256 - im.height), Image.NEAREST), (0, im.height))
    a = np.array(lienzo)
    opaco = a[..., 3] >= 128
    exactos, cuales = np.unique(a[opaco][:, :3], axis=0, return_inverse=True)
    idx = np.zeros(a.shape[:2], np.uint8)
    if len(exactos) <= 15:                       # caben tal cual
        colores = [int(v) for v in exactos.reshape(-1)]
        idx[opaco] = cuales.reshape(-1) + 1
    else:
        px = Image.fromarray(a[opaco][:, :3].reshape(1, -1, 3))
        q = px.quantize(15, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        colores = q.getpalette()[:45]
        idx[opaco] = np.array(q)[0] + 1
    casillas, vistas, mapa = [bytes(32)], {bytes(32): 0}, []
    for parte in range(ancho // 256):            # un mapa de 512 va en dos bloques de 32x32
        for y in range(0, 256, 8):
            for x in range(parte * 256, parte * 256 + 256, 8):
                t = idx[y:y + 8, x:x + 8].reshape(32, 2)
                b = (t[:, 0] | t[:, 1] << 4).astype(np.uint8).tobytes()
                if b not in vistas:
                    vistas[b] = len(casillas)
                    casillas.append(b)
                mapa.append(vistas[b] | paleta << 12)
    assert len(casillas) <= 1024, "demasiadas casillas: %d" % len(casillas)
    pal = [0] + [(colores[i] >> 3) | (colores[i + 1] >> 3) << 5 | (colores[i + 2] >> 3) << 10
                 for i in range(0, len(colores), 3)]
    pal += [0] * (16 - len(pal))
    tiles = b"".join(casillas)
    mapa = struct.pack("<%dH" % len(mapa), *mapa)
    return struct.pack("<II16H", len(tiles), len(mapa), *pal) + tiles + mapa


def capas():
    """Los miembros nuevos, en el orden que espera el juego: cielo, Merry, olas, marcador, las
    islas, las cartas, la balsa y el Sunny."""
    m = [capa(cielo(), 0), capa(barco(), 2, 512), capa(olas(), 3), capa(marcador(), 1)]
    assert struct.unpack_from("<I", m[0])[0] <= 0x4000, "el cielo no cabe en su banco"
    m += [capa(isla(clave), 1, 512) for clave in CLAVES]
    m += [capa(carta(clave), 0) for clave in CLAVES]
    m.append(capa(balsa(), 2, 512))
    m.append(capa(sunny(), 2, 512))
    return m


# ---------------------------------------------------------------- el juego
CODIGO = r"""
// ---- One-Piecemon: cinemática de viaje (op_tools/heartgold/viaje.py) ----
#define OP_VIAJE_PRIMERO %(primero)d
#define OP_VIAJE_ISLAS %(islas)d
#define OP_VIAJE_LLEGA 128  // va a 30 cuadros por segundo: unos cuatro segundos de travesía
#define OP_VIAJE_DURA 150
#define OP_VIAJE_HEAP HEAP_ID_BAG

typedef struct OpViajeArgs {
    u16 origen;
    u16 destino;
    u16 barco; // 0 el Going Merry, 1 la balsa (antes de Villa Syrup), 2 el Thousand Sunny
} OpViajeArgs;

typedef struct OpViajeWork {
    BgConfig *bg;
    int t;
} OpViajeWork;

static const u8 sOpViajeCarta[OP_VIAJE_ISLAS][2] = { %(carta)s };

static const GraphicsBanks sOpViajeBanks = {
    .bg = GX_VRAM_BG_128_A,
    .bgextpltt = GX_VRAM_BGEXTPLTT_NONE,
    .subbg = GX_VRAM_SUB_BG_128_C,
    .subbgextpltt = GX_VRAM_SUB_BGEXTPLTT_NONE,
    .obj = GX_VRAM_OBJ_NONE,
    .objextpltt = GX_VRAM_OBJEXTPLTT_NONE,
    .subobj = GX_VRAM_SUB_OBJ_NONE,
    .subobjextpltt = GX_VRAM_SUB_OBJEXTPLTT_NONE,
    .tex = GX_VRAM_TEX_NONE,
    .texpltt = GX_VRAM_TEXPLTT_NONE,
};

static const struct GraphicsModes sOpViajeModes = {
    .dispMode = GX_DISPMODE_GRAPHICS,
    .bgMode = GX_BGMODE_0,
    .subMode = GX_BGMODE_0,
    ._2d3dMode = GX_BG0_AS_2D,
};

#define OP_CAPA(ancho, tam, pantalla, casillas, prio)                                                        \
    {                                                                                                        \
        .x = 0, .y = 0, .bufferSize = ancho, .baseTile = 0, .size = tam, .colorMode = GX_BG_COLORMODE_16,    \
        .screenBase = pantalla, .charBase = casillas, .bgExtPltt = GX_BG_EXTPLTT_01, .priority = prio,       \
        .areaOver = GX_BG_AREAOVER_XLU, .dummy = 0, .mosaic = FALSE,                                         \
    }

// delante las olas, luego la balsa, la isla y al fondo el cielo
static const BgTemplate sOpViajeCapas[4] = {
    OP_CAPA(0x800, GF_BG_SCR_SIZE_256x256, GX_BG_SCRBASE_0x0000, GX_BG_CHARBASE_0x04000, 0),
    OP_CAPA(0x1000, GF_BG_SCR_SIZE_512x256, GX_BG_SCRBASE_0x0800, GX_BG_CHARBASE_0x0c000, 1),
    OP_CAPA(0x1000, GF_BG_SCR_SIZE_512x256, GX_BG_SCRBASE_0x1800, GX_BG_CHARBASE_0x14000, 2),
    OP_CAPA(0x800, GF_BG_SCR_SIZE_256x256, GX_BG_SCRBASE_0x2800, GX_BG_CHARBASE_0x1c000, 3),
};

static const BgTemplate sOpViajeAbajo[2] = {
    OP_CAPA(0x800, GF_BG_SCR_SIZE_256x256, GX_BG_SCRBASE_0x0000, GX_BG_CHARBASE_0x04000, 0),
    OP_CAPA(0x800, GF_BG_SCR_SIZE_256x256, GX_BG_SCRBASE_0x0800, GX_BG_CHARBASE_0x0c000, 1),
};

static void OpViaje_VBlank(void *p) {
    DoScheduledBgGpuUpdates(((OpViajeWork *)p)->bg);
    OS_SetIrqCheckFlag(OS_IE_V_BLANK);
}

static void OpViaje_Cargar(BgConfig *bg, NARC *narc, int miembro, u8 capaBg, int paleta) {
    u32 tam = NARC_GetMemberSize(narc, miembro);
    u32 *d = NARC_AllocAndReadWholeMember(narc, miembro, OP_VIAJE_HEAP);
    u8 *casillas = (u8 *)&d[2] + 32;

    DC_FlushRange(d, tam);
    BG_LoadPlttData(capaBg < GF_BG_LYR_SUB_0 ? GF_PAL_LOCATION_MAIN_BG : GF_PAL_LOCATION_SUB_BG, &d[2], 32, paleta * 32);
    BG_LoadCharTilesData(bg, capaBg, casillas, d[0], 0);
    BG_LoadScreenTilemapData(bg, capaBg, casillas + d[0], d[1]);
    BgCommitTilemapBufferToVram(bg, capaBg);
    Heap_Free(d);
}

static void OpViaje_Mover(OpViajeWork *work, OpViajeArgs *args) {
    static const s8 vaiven[8] = { 0, 0, 1, 2, 2, 2, 1, 0 };
    BgConfig *bg = work->bg;
    int t = work->t;
    int avance = t < OP_VIAJE_LLEGA ? t : OP_VIAJE_LLEGA;
    int falta = OP_VIAJE_LLEGA - avance;
    int llegada = 216 - falta * falta * 216 / (OP_VIAJE_LLEGA * OP_VIAJE_LLEGA);
    const u8 *a = sOpViajeCarta[args->origen];
    const u8 *b = sOpViajeCarta[args->destino];

    ScheduleSetBgPosText(bg, GF_BG_LYR_MAIN_0, BG_POS_OP_SET_X, (t * 4) & 255);
    ScheduleSetBgPosText(bg, GF_BG_LYR_MAIN_1, BG_POS_OP_SET_X, ((t / 8) & 1) * 256 - t / 3);
    ScheduleSetBgPosText(bg, GF_BG_LYR_MAIN_1, BG_POS_OP_SET_Y, vaiven[(t / 4) & 7]);
    // la isla entra por la derecha y frena al llegar
    ScheduleSetBgPosText(bg, GF_BG_LYR_MAIN_2, BG_POS_OP_SET_X, llegada);
    ScheduleSetBgPosText(bg, GF_BG_LYR_SUB_0, BG_POS_OP_SET_X, -(a[0] + (b[0] - a[0]) * avance / OP_VIAJE_LLEGA - 8));
    ScheduleSetBgPosText(bg, GF_BG_LYR_SUB_0, BG_POS_OP_SET_Y, -(a[1] + (b[1] - a[1]) * avance / OP_VIAJE_LLEGA - 12));
}

static BOOL OpViaje_Init(OverlayManager *man, int *state) {
    OpViajeArgs *args = OverlayManager_GetArgs(man);
    OpViajeWork *work;
    NARC *narc;
    int i;

    Main_SetVBlankIntrCB(NULL, NULL);
    Main_SetHBlankIntrCB(NULL, NULL);
    GfGfx_DisableEngineAPlanes();
    GfGfx_DisableEngineBPlanes();
    GX_SetVisiblePlane(0);
    GXS_SetVisiblePlane(0);

    Heap_Create(HEAP_ID_3, OP_VIAJE_HEAP, 0x30000);
    work = OverlayManager_CreateAndGetData(man, sizeof(OpViajeWork), OP_VIAJE_HEAP);
    work->t = 0;

    gSystem.screensFlipped = FALSE;
    GfGfx_SwapDisplay();
    G2_BlendNone();
    G2S_BlendNone();
    GX_SetVisibleWnd(GX_WNDMASK_NONE);
    GXS_SetVisibleWnd(0);
    GfGfx_SetBanks(&sOpViajeBanks);
    work->bg = BgConfig_Alloc(OP_VIAJE_HEAP);
    SetBothScreensModesAndDisable(&sOpViajeModes);
    for (i = 0; i < 4; i++) {
        InitBgFromTemplate(work->bg, GF_BG_LYR_MAIN_0 + i, &sOpViajeCapas[i], GF_BG_TYPE_TEXT);
    }
    for (i = 0; i < 2; i++) {
        InitBgFromTemplate(work->bg, GF_BG_LYR_SUB_0 + i, &sOpViajeAbajo[i], GF_BG_TYPE_TEXT);
    }

    narc = NARC_New(NARC_a_0_0_7, OP_VIAJE_HEAP);
    OpViaje_Cargar(work->bg, narc, OP_VIAJE_PRIMERO, GF_BG_LYR_MAIN_3, 0);
    OpViaje_Cargar(work->bg, narc, OP_VIAJE_PRIMERO + 4 + args->destino, GF_BG_LYR_MAIN_2, 1);
    OpViaje_Cargar(work->bg, narc, OP_VIAJE_PRIMERO + (args->barco ? 3 + args->barco + 2 * OP_VIAJE_ISLAS : 1), GF_BG_LYR_MAIN_1, 2);
    OpViaje_Cargar(work->bg, narc, OP_VIAJE_PRIMERO + 2, GF_BG_LYR_MAIN_0, 3);
    OpViaje_Cargar(work->bg, narc, OP_VIAJE_PRIMERO + 4 + OP_VIAJE_ISLAS + args->destino, GF_BG_LYR_SUB_1, 0);
    OpViaje_Cargar(work->bg, narc, OP_VIAJE_PRIMERO + 3, GF_BG_LYR_SUB_0, 1);
    NARC_Delete(narc);

    OpViaje_Mover(work, args);
    DoScheduledBgGpuUpdates(work->bg);
    Main_SetVBlankIntrCB(OpViaje_VBlank, work);
    GfGfx_BothDispOn();
    PlayBGM(SEQ_GS_NAMINORI);
    BeginNormalPaletteFade(FADE_BOTH_SCREENS, FADE_TYPE_BRIGHTNESS_IN, FADE_TYPE_BRIGHTNESS_IN, RGB_BLACK, 12, 1, OP_VIAJE_HEAP);
    return TRUE;
}

static BOOL OpViaje_Main(OverlayManager *man, int *state) {
    OpViajeWork *work = OverlayManager_GetData(man);
    OpViajeArgs *args = OverlayManager_GetArgs(man);

    work->t++;
    OpViaje_Mover(work, args);
    switch (*state) {
    case 0:
        if (IsPaletteFadeFinished() && (work->t >= OP_VIAJE_DURA || (gSystem.newKeys & (PAD_BUTTON_A | PAD_BUTTON_B)))) {
            BeginNormalPaletteFade(FADE_BOTH_SCREENS, FADE_TYPE_BRIGHTNESS_OUT, FADE_TYPE_BRIGHTNESS_OUT, RGB_BLACK, 12, 1, OP_VIAJE_HEAP);
            *state = 1;
        }
        return FALSE;
    default:
        return IsPaletteFadeFinished();
    }
}

static BOOL OpViaje_Exit(OverlayManager *man, int *state) {
    OpViajeWork *work = OverlayManager_GetData(man);
    int i;

    Main_SetVBlankIntrCB(NULL, NULL);
    GfGfx_DisableEngineAPlanes();
    GfGfx_DisableEngineBPlanes();
    for (i = 0; i < 4; i++) {
        FreeBgTilemapBuffer(work->bg, GF_BG_LYR_MAIN_0 + i);
    }
    for (i = 0; i < 2; i++) {
        FreeBgTilemapBuffer(work->bg, GF_BG_LYR_SUB_0 + i);
    }
    Heap_Free(work->bg);
    OverlayManager_FreeData(man);
    Heap_Destroy(OP_VIAJE_HEAP);
    return TRUE;
}

static const OverlayManagerTemplate sOpViajeApp = { OpViaje_Init, OpViaje_Main, OpViaje_Exit, FS_OVERLAY_ID_NONE };

BOOL ScrCmd_OpViaje(ScriptContext *ctx) {
    u16 origen = ScriptGetVar(ctx);
    u16 destino = ScriptGetVar(ctx);
    OpViajeArgs **work = FieldSysGetAttrAddr(ctx->fieldSystem, SCRIPTENV_RUNNING_APP_DATA);

    *work = Heap_Alloc(HEAP_ID_FIELD2, sizeof(OpViajeArgs));
    (*work)->origen = origen;
    (*work)->destino = destino;
    (*work)->barco = Save_VarsFlags_CheckFlagInArray(Save_VarsFlags_Get(ctx->fieldSystem->saveData), 0x907) ? 2
        : !PlayerProfile_TestBadgeFlag(Save_PlayerData_GetProfile(ctx->fieldSystem->saveData), 4);
    FieldSystem_LaunchApplication(ctx->fieldSystem, &sOpViajeApp, *work);
    SetupNativeScript(ctx, ScrNative_WaitApplication_DestroyTaskData);
    return TRUE;
}
"""

INCLUDES = ["player_data.h", "bg_window.h", "field_system.h", "filesystem.h", "gf_gfx_planes.h", "main.h", "overlay_manager.h",
            "screen_fade.h", "sound.h", "system.h", "constants/sndseq.h",
            "save_vars_flags.h", "save.h"]


def instalar(phg):
    _juego(phg)
    ruta = os.path.join(phg, "files", "a", "0", "0", "7")
    miembros, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    miembros = [bytes(x) for x in miembros]
    primero = len(miembros)
    miembros += capas()
    open(ruta, "wb").write(nsbmd.narc_escribir(miembros, fnt))

    ruta = os.path.join(phg, "src", "data", "fieldmap", "script_cmd_table.h")
    with open(ruta) as f:
        t = f.read()
    ini = t.index("gScriptCmdTable[] = {")
    fin = t.index("\n};", ini)
    # el número del comando es su puesto en la tabla (no todas las entradas se llaman ScrCmd_algo)
    cuerpo = re.sub(r"//[^\n]*|/\*.*?\*/", "", t[t.index("{", ini) + 1:fin], flags=re.S)
    opcode = sum(1 for x in cuerpo.split(",") if x.strip())
    t = t[:fin] + "\n    ScrCmd_OpViaje," + t[fin:]
    ini = t.index("const ScrCmdFunc gScriptCmdTable[]")
    t = t[:ini] + "BOOL ScrCmd_OpViaje(ScriptContext *ctx);\n\n" + t[ini:]
    with open(ruta, "w") as f:
        f.write(t)

    ruta = os.path.join(phg, "asm", "macros", "script.inc")
    with open(ruta) as f:
        t = f.read()
    fin = t.rindex("\t.endif // ASM_SCRIPT_INC") if "\t.endif // ASM_SCRIPT_INC" in t else t.rindex(".endif")
    macro = "\t.macro OpViaje origen, destino\n\t.short %d\n\t.short \\origen\n\t.short \\destino\n\t.endm\n\n" % opcode
    with open(ruta, "w") as f:
        f.write(t[:fin] + macro + t[fin:])

    ruta = os.path.join(phg, "src", "scrcmd_c.c")
    with open(ruta) as f:
        t = f.read()
    faltan = "".join('#include "%s"\n' % h for h in INCLUDES if '#include "%s"' % h not in t)
    primera = t.index("#include ")
    t = t[:primera] + faltan + t[primera:]
    codigo = CODIGO % dict(primero=primero, islas=len(CLAVES),
                           carta=", ".join("{ %d, %d }" % CARTA[c] for c in CLAVES))
    with open(ruta, "w") as f:
        f.write(t + codigo)
    print("cinemática de viaje: %d islas, comando %d" % (len(CLAVES), opcode))


if __name__ == "__main__":
    if sys.argv[1] == "vista":                                   # vista SALIDA.png CARPETA_DEL_JUEGO
        _juego(sys.argv[3])
        hoja = Image.new("RGB", (5 * 258, 4 * 194), "black")
        base, b, o = cielo(), barco(), olas()
        for k, clave in enumerate(CLAVES):
            im = base.copy()
            im.alpha_composite(isla(clave).crop((216, 0, 472, 192)))
            im.alpha_composite(b.crop((0, 0, 256, 192)))
            im.alpha_composite(o.crop((0, 0, 256, 192)))
            hoja.paste(im, ((k % 5) * 258, (k // 5) * 194))
            c = carta(clave)
            c.alpha_composite(marcador().crop((0, 0, 16, 16)), (CARTA[clave][0] - 8, CARTA[clave][1] - 12))
            hoja.paste(c, ((k % 5) * 258, (2 + k // 5) * 194))
        hoja.save(sys.argv[2])
    else:
        instalar(sys.argv[1])
