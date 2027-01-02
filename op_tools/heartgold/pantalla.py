#!/usr/bin/env python3
"""Pantalla de abajo en modo pirata (dibujo propio): en el mapa, un timón sobre pergamino y
cubierta de tablas. Se ejecuta sobre la carpeta de pokeheartgold:

    python3 pantalla.py CARPETA            (o  python3 pantalla.py CARPETA vista.png)
"""
import json
import math
import os
import re
import struct
import sys

import numpy as np
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import ficha
import marcos_texto
import resumen
import nsbmd

ANCHO, ALTO = 256, 192

# los 16 colores de la fila de paleta que usa el fondo (el 0 es el de respaldo del juego)
COLORES = [
    None,                   # 0: se conserva
    (40, 24, 16),           # 1 contorno
    (88, 52, 28),           # 2 madera oscura
    (128, 80, 40),          # 3 madera
    (160, 108, 56),         # 4 madera clara
    (192, 140, 80),         # 5 brillo
    (232, 208, 152),        # 6 pergamino
    (216, 188, 128),        # 7 veta del pergamino
    (184, 148, 96),         # 8 sombra del pergamino
    (248, 232, 184),        # 9 luz del pergamino
    (152, 40, 40),          # 10 rojo
    (208, 168, 64),         # 11 latón
    (248, 216, 112),        # 12 latón claro
    (56, 88, 112),          # 13 azul tinta
    (104, 68, 36),          # 14 junta
    (248, 248, 232),        # 15 blanco
]


def lz10(d):
    """Compresión LZ77 de la BIOS (tipo 0x10)."""
    d = bytes(d)
    out = bytearray(struct.pack("<I", 0x10 | len(d) << 8))
    p = 0
    while p < len(d):
        marca, bloque, bits = len(out), bytearray(), 0
        out.append(0)
        for b in range(8):
            if p >= len(d):
                break
            # la coincidencia más larga (hasta 18) y, a igual largo, la más lejana; distancia mínima 2
            # (vale para VRAM). Una más larga no puede empezar antes que la primera más corta.
            largo, dist, q = 0, 0, max(0, p - 4096)
            for k in range(1, min(18, len(d) - p) + 1):
                q = d.find(d[p:p + k], q, p - 2 + k)
                if q < 0:
                    break
                largo, dist = k, p - q
            if largo >= 3:
                bits |= 0x80 >> b
                bloque += bytes([(largo - 3) << 4 | (dist - 1) >> 8, (dist - 1) & 255])
                p += largo
            else:
                bloque.append(d[p])
                p += 1
        out[marca] = bits
        out += bloque
    while len(out) % 4:
        out.append(0)
    return bytes(out)


def abre(m):
    """Descomprime LZ77 (tipo 0x10); si no lo está, lo devuelve tal cual."""
    if m[0] != 0x10:
        return bytearray(m)
    d = m[1] | m[2] << 8 | m[3] << 16
    out, p = bytearray(), 4
    while len(out) < d:
        f = m[p]
        p += 1
        for b in range(8):
            if len(out) >= d:
                break
            if f & (0x80 >> b):
                largo, dist = (m[p] >> 4) + 3, ((m[p] & 15) << 8 | m[p + 1]) + 1
                p += 2
                for _ in range(largo):
                    out.append(out[-dist])
            else:
                out.append(m[p])
                p += 1
    return out


def timon_de_combate(phg):
    """La pantalla de espera del combate: el timón en lugar de la Pokéball, con sus mismos
    colores (9 relleno, 14 borde, 11 fondo). Solo se tocan las casillas que ninguna otra
    pantalla usa."""
    ruta = os.path.join(phg, "files", "a", "0", "0", "7")
    narc, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    narc = list(narc)
    cg, sc = abre(narc[28]), abre(narc[43])
    mapa = list(struct.unpack_from("<1024H", sc, 36))
    otras = set()
    for i in (36, 41, 37, 38, 42, 39):
        otras |= {e & 0x3FF for e in struct.unpack_from("<1024H", abre(narc[i]), 36)}
    relleno = mapa[32 * 4]                      # la casilla lisa del fondo
    libres = sorted({e & 0x3FF for e in mapa[32 * 3:32 * 21]} - otras - {relleno & 0x3FF})

    a = np.full((ALTO, ANCHO), 11, np.uint8)
    cx, cy, radio = 128.0, 96.0, math.pi / 4
    for y in range(40, 152):
        for x in range(72, 184):
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            r, ang = math.hypot(dx, dy), math.atan2(dy, dx)
            lado = r * math.sin(abs((ang + radio / 2) % radio - radio / 2))
            c = None
            if 24 <= r <= 33:
                c = 14 if r < 26 or r > 31 else 9
            elif 8 < r < 24 and lado <= 3.5:
                c = 14 if lado > 2 else 9
            elif 33 < r <= 45:
                grueso = 2.5 if r < 36 else 4.0 if r < 42 else 4.0 - (r - 42) * 0.8
                if lado <= grueso:
                    c = 14 if lado > grueso - 1.5 or r > 43.5 else 9
            if r <= 9:
                c = 14 if r > 7 or 2 < r <= 4 else 9 if r > 4 else 11
            if c is not None:
                a[y, x] = c

    celdas = [(tx, ty) for ty in range(40 // 8, 152 // 8) for tx in range(72 // 8, 184 // 8)]
    vistos = {}
    for tx, ty in celdas:
        t = a[8 * ty:8 * ty + 8, 8 * tx:8 * tx + 8]
        if (t == 11).all():
            mapa[32 * ty + tx] = relleno
            continue
        if t.tobytes() not in vistos:
            assert libres, "no quedan casillas para el timón"
            n = libres.pop(0)
            f = t.reshape(64)
            cg[48 + 32 * n:80 + 32 * n] = bytes(int(f[k]) | int(f[k + 1]) << 4 for k in range(0, 64, 2))
            for h in (0, 1):
                for v in (0, 1):
                    vistos.setdefault(t[::-1 if v else 1, ::-1 if h else 1].tobytes(), n | h << 10 | v << 11)
        mapa[32 * ty + tx] = vistos[t.tobytes()]
    struct.pack_into("<1024H", sc, 36, *mapa)
    narc[28] = lz10(bytes(cg)) if narc[28][0] == 0x10 else bytes(cg)
    narc[43] = lz10(bytes(sc)) if narc[43][0] == 0x10 else bytes(sc)
    open(ruta, "wb").write(nsbmd.narc_escribir(narc, fnt))
    return a


def campo():
    """256x192 en índices de COLORES: cubierta de tablas, pergamino y timón."""
    a = np.zeros((ALTO, ANCHO), np.uint8)
    # tablas horizontales de 16 px
    for y in range(ALTO):
        for x in range(ANCHO):
            f = y % 16
            c = 3
            if f == 0:
                c = 4
            elif f == 15:
                c = 14
            elif f in (5, 11) and (x // 8) % 4 == 1:
                c = 2
            junta = 64 if (y // 16) % 2 else 192
            if x % 256 == junta:
                c = 14
            elif x % 256 in (junta - 4, junta + 4) and f == 7:
                c = 1
            a[y, x] = c

    # pergamino
    x0, y0, x1, y1 = 8, 8, 160, 184
    for y in range(y0, y1):
        for x in range(x0, x1):
            d = min(x - x0, x1 - 1 - x, y - y0, y1 - 1 - y)
            if (x - x0 < 8 or x1 - 1 - x < 8) and (y - y0 < 8 or y1 - 1 - y < 8):
                # esquinas redondeadas
                ex = x0 + 7.5 if x - x0 < 8 else x1 - 8.5
                ey = y0 + 7.5 if y - y0 < 8 else y1 - 8.5
                r = math.hypot(x - ex, y - ey)
                if r > 8:
                    continue
                d = min(d, int(8 - r))
            if d == 0:
                c = 1
            elif d <= 2:
                c = 8
            elif d == 3:
                c = 9
            elif d == 5:
                c = 10
            else:
                c = 7 if (x % 8, y % 8) in ((1, 2), (5, 6)) else 6
            a[y, x] = c

    # timón, centrado en un cruce de casillas para aprovechar los espejos
    cx, cy = 84.0 - 4, 96.0
    for y in range(y0 + 8, y1 - 8):
        for x in range(x0 + 8, x1 - 8):
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            r, ang = math.hypot(dx, dy), math.atan2(dy, dx)
            radio = math.pi / 4
            giro = abs((ang + radio / 2) % radio - radio / 2)     # separación al radio más cercano
            lado = r * math.sin(giro)
            c = None
            if 34 <= r <= 46:                                     # aro
                c = 1 if r < 35.5 or r > 44.5 else (5 if r > 42 else 3 if r > 37 else 2)
                if 39 <= r <= 40.5:
                    c = 11
            elif r < 34 and r > 12 and lado <= 4.5:               # radios
                c = 1 if lado > 3.2 else (5 if lado < 1 else 3)
            elif 46 < r <= 62:                                    # cabillas
                grueso = 3.0 if r < 50 else 4.8 if r < 58 else 4.8 - (r - 58) * 0.8
                if lado <= grueso:
                    c = 1 if lado > grueso - 1.3 or r > 60.8 else (5 if lado < 1.2 else 4)
            if r <= 13:                                           # buje de latón
                c = 1 if r > 11.5 else (11 if r > 6 else 12 if r > 3.5 else 1 if r > 2.2 else 10)
            if c is not None:
                a[y, x] = c

    # listón con remaches entre el pergamino y los botones
    for y in range(ALTO):
        for x in range(164, 172):
            c = 1 if x in (164, 171) else (4 if x == 165 else 2)
            if y % 32 in (15, 16) and x in (167, 168):
                c = 12 if y % 32 == 15 else 11
            a[y, x] = c
    return a


def casillas(a, maximo):
    """Parte la imagen en casillas de 8x8 sin repetidas (contando los espejos) y devuelve
    (casillas, mapa de 32 columnas)."""
    lista, vistos, mapa = [], {}, []
    for ty in range(a.shape[0] // 8):
        for tx in range(a.shape[1] // 8):
            t = a[8 * ty:8 * ty + 8, 8 * tx:8 * tx + 8]
            clave = t.tobytes()
            if clave not in vistos:
                n = len(lista)
                lista.append(t)
                for h in (0, 1):
                    for v in (0, 1):
                        g = t[::-1 if v else 1, ::-1 if h else 1]
                        vistos.setdefault(g.tobytes(), n | h << 10 | v << 11)
            mapa.append(vistos[clave])
    assert len(lista) <= maximo, "demasiadas casillas: %d de %d" % (len(lista), maximo)
    return lista, mapa


def _bgr(c):
    return (c[0] >> 3) | (c[1] >> 3) << 5 | (c[2] >> 3) << 10


def poner(phg, ruta_narc, paleta, dibujo, pantalla, imagen):
    """Cambia un fondo (NCLR + NCGR y NSCR comprimidos) por 'imagen', en la fila 0 de la paleta."""
    ruta = os.path.join(phg, ruta_narc)
    narc, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    narc = list(narc)
    pal = bytearray(narc[paleta])
    for i, c in enumerate(COLORES):
        if c:
            struct.pack_into("<H", pal, 40 + 2 * i, _bgr(c))
    narc[paleta] = bytes(pal)

    cg = abre(narc[dibujo])
    total = struct.unpack_from("<I", cg, 40)[0]
    sc = abre(narc[pantalla])
    entradas = struct.unpack_from("<I", sc, 32)[0] // 2
    del_fondo = {e & 0x3FF for e in struct.unpack_from("<%dH" % entradas, sc, 36)}
    # la casilla 0 es la transparente de todas las capas; las pintadas que este fondo no usa
    # son de los botones
    libres = [i for i in range(1, total // 32) if i in del_fondo or not any(cg[48 + 32 * i:80 + 32 * i])]

    lista, mapa = casillas(imagen, len(libres))
    for n, t in zip(libres, lista):
        f = t.reshape(64)
        cg[48 + 32 * n:80 + 32 * n] = bytes(int(f[k]) | int(f[k + 1]) << 4 for k in range(0, 64, 2))
    narc[dibujo] = lz10(bytes(cg))

    for i in range(entradas):
        e = mapa[i] if i < len(mapa) else mapa[0]
        struct.pack_into("<H", sc, 36 + 2 * i, libres[e & 0x3FF] | e & 0xC00)
    narc[pantalla] = lz10(bytes(sc))
    open(ruta, "wb").write(nsbmd.narc_escribir(narc, fnt))
    return len(lista)


# etiquetas cortas de los menús que más se ven: banco de textos -> {línea: texto}
ETIQUETAS = {
    "0183": {15: "Elige un tripulante.", 17: "FICHA"},
    "0300": {
        0: "ACEPTAR", 1: "VOLVER", 29: "Elige un tripulante.", 30: "Elige un tripulante.\r", 31: "¿A qué puesto?",
        32: "¿A quién se lo das?", 33: "¿Con quién lo usas?", 34: "¿Quién la aprende?", 37: "¿Con quién lo usas?",
        70: "PP recuperados.\r", 84: "La mochila está llena.\r", 101: "Aquí no puedes usarlo.\r",
        102: "No serviría de nada.\r", 127: "No quedan fuerzas...\r", 128: "CAMBIAR", 129: "FICHA", 130: "OBJETO",
        131: "CARTA", 132: "LEER", 133: "QUITAR", 134: "GUARDAR", 135: "SALIR", 143: "DAR", 144: "QUITAR",
        158: "¡PUEDE!", 159: "NO PUEDE", 160: "APRENDIDA", 161: "¡PUEDE!", 162: "NO PUEDE", 163: "¡PUEDE!",
        164: "NO PUEDE", 169: "PV MÁX", 170: "ATAQUE", 171: "DEFENSA", 172: "AT. ESP", 173: "DEF. ESP",
        174: "VELOC.", 186: "ACEPTAR",
        38: ["¿Qué hacemos con\n", "{STRVAR_1 1, 0, 0}?"], 39: ["¿Qué hacemos con\n", "el objeto?"],
        40: ["¿Qué hacemos con\n", "la carta?"],
    },
    "0443": {6: "precisión", 7: "evasión"},
    "0040": {
        13: "¿Guardamos la partida? {YESNO 0}",
        14: ["Ya hay una partida guardada.\n", "¿Escribimos encima? {YESNO 0}"],
        15: ["Guardando...\n", "No apagues la consola."], 16: "{STRVAR_1 3, 0, 0} ha guardado la partida.",
        18: "No se ha podido guardar.", 21: ["Guardando muchos datos...\n", "No apagues la consola."],
        81: "¿Guardamos la partida?", 82: ["Ya hay una partida guardada.\n", "¿Escribimos encima?"],
    },
    "0442": {0: "CONTINUAR", 1: "PARTIDA NUEVA", 13: "PIRATA", 14: "TIEMPO", 16: "BANDERAS"},
    "0423": {5: "PIRATA:", 6: "BANDERAS:", 8: "TIEMPO:"},
    "0013": {130: "SÍ"},
    "0045": dict(enumerate([
        "OPCIONES", "TEXTO", "ANIMACIONES", "ESTILO", "SONIDO", "BOTONES", "MARCO",
        "{ALN_CENTER}ACEPTAR", "{ALN_CENTER}SALIR", "LENTO", "MEDIO", "VIVO", "SÍ", "NO",
        "CAMBIO", "FIJO", "ESTÉREO", "MONO", "NORMAL", "L=A"]
        + ["TIPO %d" % n for n in range(1, 21)] + ["MARCO TIPO %d" % n for n in range(1, 21)])),
    "0010": {
        0: "USAR", 1: "TIRAR", 2: "ATAJO", 3: "DAR", 5: "ACEPTAR", 6: "BAJAR", 8: "VOLVER", 16: "MIRAR",
        18: "QUITAR", 43: "Has elegido: {STRVAR_1 8, 0, 0}.", 46: "Mueve: {STRVAR_1 8, 0, 0}.",
        47: "Eso no se puede llevar encima.", 75: "MOVER", 80: "Dinero", 86: "VENDER", 89: "PP",
        90: "POTENCIA", 91: "PRECISIÓN", 92: "CLASE", 101: "TIPO", 106: "Ahora no puedes usar eso.",
        119: "¡Ahora no puedes hacer eso!", 128: "PARAR",
    },
    "0727": {
        0: "N.º", 1: "NOMBRE", 2: "DINERO", 3: "REGISTRO", 4: "PUNTOS", 5: "TIEMPO", 6: "ZARPASTE",
        7: "GRAN GESTA", 8: "ENLACES", 9: "DUELOS", 10: "TRUEQUES", 14: "Volver",
        15: "Toca la ficha y gírala.", 16: "Firmar", 17: "¿Firmas tu ficha?",
        18: ["Se borrará la firma actual.\n", "¿Seguro?"],
    },
}


def etiquetas(phg):
    for numero, cambios in ETIQUETAS.items():
        ruta = os.path.join(phg, "files", "msgdata", "msg", "msg_%s.json" % numero)
        with open(ruta, encoding="utf-8") as f:
            d = json.load(f)
        for i, texto in cambios.items():
            assert "en_US" in d["messages"][i], (numero, i)
            d["messages"][i]["en_US"] = texto
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)


def guardar_sin_pose(phg):
    """Al guardar, el guion común cambia al protagonista por la pose del juego original: fuera."""
    ruta = os.path.join(phg, "files", "fielddata", "script", "scr_seq", "scr_seq_0003.s")
    with open(ruta, encoding="utf-8") as f:
        t = f.read()
    for orden in ("\tPlayerMovementSavingSet\n", "\tPlayerMovementSavingClear\n"):
        assert t.count(orden) == 1, orden
        t = t.replace(orden, "")
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(t)
    # y el guardado desde el menú, que lo pide desde su propia pantalla
    ruta = os.path.join(phg, "src", "touch_save_app.c")
    with open(ruta, encoding="utf-8") as f:
        t = f.read()
    for viejo, nuevo in (("data->savingMovementTask = Field_PlayerMovementSavingSet(data->fieldSystem);",
                          "data->savingMovementTask = 0;"),
                         ("    Field_PlayerMovementSavingClear(data->savingMovementTask);\n\n", "")):
        assert t.count(viejo) == 1, viejo
        t = t.replace(viejo, nuevo)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(t)


def boton_si(phg):
    """El botón de la pantalla táctil que dice «YES» es un dibujo: se rotula «SÍ» con el mismo
    trazo (relleno blanco de un píxel y contorno oscuro) sobre su mismo fondo."""
    ruta = os.path.join(phg, "files", "system", "touch_subwindow.narc")
    with open(ruta, "rb") as f:
        miembros, fnt = nsbmd.narc_leer(f.read())
    miembros = list(miembros)
    cg = abre(miembros[1])
    datos = cg.find(b"RAHC") + 0x20
    ese = [".XXXX", "X....", "X....", "X....", ".XXX.", "....X", "....X", "....X", "XXXX."]
    letra = {(11 + x, 4 + y) for y, fila in enumerate(ese) for x, c in enumerate(fila) if c == "X"}
    letra |= {(19, y) for y in range(6, 13)} | {(20, 4), (21, 3)}         # la Í y su tilde
    borde = {(x + i, y + j) for x, y in letra for i in (-1, 0, 1) for j in (-1, 0, 1)} - letra

    def pixel(tiles, x, y):
        t = tiles[y // 8] + x // 8
        return datos + t * 32 + (y % 8) * 4 + (x % 8) // 2, 4 * (x % 2)

    for tiles in ((37, 52), (41, 56)):                                   # suelto y pulsado
        for y in range(16):
            i, d = pixel(tiles, 0, y)
            fondo = cg[i] >> d & 15
            for x in range(32):
                color = 2 if (x, y) in letra else 14 if (x, y) in borde else fondo
                i, d = pixel(tiles, x, y)
                cg[i] = cg[i] & ~(15 << d) | color << d
    miembros[1] = lz10(bytes(cg))
    with open(ruta, "wb") as f:
        f.write(nsbmd.narc_escribir(miembros, fnt))


def _cofre():
    """Cofre pirata abierto (dibujo propio, 96x72): madera, herrajes y monedas."""
    im = Image.new("P", (96, 72), 0)
    d = ImageDraw.Draw(im)
    # 1 contorno, 2 madera oscura, 3 madera, 4 madera clara, 5 hierro, 6 hierro claro,
    # 7 oro oscuro, 8 oro, 9 brillo, 10 interior, 11 sombra
    d.ellipse((8, 62, 87, 71), fill=11)
    d.rounded_rectangle((14, 2, 81, 30), 12, fill=3, outline=1)          # tapa abierta, vista por dentro
    d.rounded_rectangle((19, 7, 76, 30), 8, fill=10, outline=2)
    d.rectangle((13, 28, 82, 36), fill=10, outline=1)                     # boca del cofre
    for x, y in ((20, 26), (31, 22), (43, 25), (55, 21), (66, 25), (25, 30), (37, 28), (49, 30),
                 (61, 29), (72, 29), (43, 18), (54, 29)):                 # el montón de monedas
        d.ellipse((x - 6, y - 3, x + 6, y + 5), fill=8, outline=7)
        d.point((x - 2, y - 1), fill=9)
        d.point((x - 1, y - 1), fill=9)
    d.rectangle((10, 34, 85, 66), fill=3, outline=1)                      # caja
    d.rectangle((11, 35, 84, 38), fill=4)
    for y in (46, 56):
        d.line((11, y, 84, y), fill=2)
    d.rectangle((11, 63, 84, 65), fill=2)
    for x in (10, 75):                                                    # cantoneras
        d.rectangle((x, 34, x + 10, 66), fill=5, outline=1)
        d.line((x + 2, 36, x + 2, 64), fill=6)
        for y in (38, 50, 62):
            d.point((x + 6, y), fill=9)
    d.rectangle((40, 36, 55, 52), fill=8, outline=1)                      # cerradura
    d.ellipse((45, 40, 50, 45), fill=1)
    d.rectangle((46, 44, 49, 48), fill=1)
    d.line((42, 38, 53, 38), fill=9)
    return im


COFRE_PALETA = [(0, 0, 0), (40, 24, 16), (104, 56, 24), (152, 88, 40), (192, 128, 64), (80, 88, 104),
                (152, 168, 184), (184, 120, 8), (240, 192, 40), (255, 248, 176), (72, 36, 24), (64, 112, 200)]


def mochila(phg):
    """La mochila abre con un cofre pirata arriba, en vez del muñeco del protagonista original."""
    ruta = os.path.join(phg, "src", "application", "bag", "bag_app_main.c")
    with open(ruta, encoding="utf-8") as f:
        t = f.read()
    orden = "    GF3dRender_DrawModel(&threeDimModelData->renderObj, &appData->threeDimState.translation, &rotation, &scale);\n"
    assert t.count(orden) == 1
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(t.replace(orden, "    (void)threeDimModelData;\n    (void)rotation;\n    (void)scale;\n"))

    carpeta = os.path.join(phg, "files", "graphic", "bag", "bag_graphics", "bag_graphics_%05d.%s")

    def lee(n, ext):
        with open(carpeta % (n, ext), "rb") as f:
            return bytearray(f.read())

    def guarda(n, ext, datos):
        with open(carpeta % (n, ext), "wb") as f:
            f.write(datos)

    pal = lee(8, "NCLR")
    p = pal.find(b"TTLP") + 0x18 + 3 * 16 * 2                             # la fila 3, que nadie usa
    for i, (r, g, b) in enumerate(COFRE_PALETA):
        struct.pack_into("<H", pal, p + 2 * i, r >> 3 | (g >> 3) << 5 | (b >> 3) << 10)
    guarda(8, "NCLR", pal)

    cg = lee(7, "NCGR")
    cofre = _cofre()
    # el cofre va en la capa de delante (la del cuadro de texto), que arriba es transparente
    nuevas, numero = [], {}
    primera = (len(cg) - cg.find(b"RAHC") - 0x20) // 32
    capas = {n: lee(n, "NSCR") for n in (54, 9)}                          # mochila normal y de máquinas
    for ty in range(9):
        for tx in range(12):
            trozo = cofre.crop((tx * 8, ty * 8, tx * 8 + 8, ty * 8 + 8))
            if not trozo.getbbox():
                continue
            px = list(trozo.getdata())
            tile = bytes(px[i] | px[i + 1] << 4 for i in range(0, 64, 2))
            if tile not in numero:
                numero[tile] = primera + len(nuevas)
                nuevas.append(tile)
            sitio = (5 + ty) * 32 + 10 + tx                               # centrado en el cielo de arriba
            for capa in capas.values():
                struct.pack_into("<H", capa, capa.find(b"NRCS") + 0x14 + 2 * sitio, numero[tile] | 3 << 12)
    total = primera + len(nuevas)
    o = cg.find(b"RAHC")
    cg[o + 0x20 + primera * 32:] = b"".join(nuevas)
    struct.pack_into("<I", cg, o + 4, 0x20 + total * 32)
    struct.pack_into("<I", cg, o + 0x18, total * 32)
    if struct.unpack_from("<h", cg, o + 8)[0] != -1:
        struct.pack_into("<HH", cg, o + 8, (total + 31) // 32, 32)
    struct.pack_into("<I", cg, 8, len(cg))
    guarda(7, "NCGR", cg)
    for n, capa in capas.items():
        guarda(n, "NSCR", capa)


# etiquetas de tipo de las técnicas (files/a/0/0/8): miembro -> texto; los mismos nombres de la
# versión anterior (ESPADA = acero, MAR = agua, HAKI = psíquico, SOMBRA = siniestro...)
TIPOS = {234: "NORMAL", 225: "LUCHA", 227: "CIELO", 235: "VENENO", 229: "TIERRA", 237: "ROCA", 231: "BICHO",
         228: "ALMA", 238: "ESPADA", 236: "???", 226: "FUEGO", 241: "MAR", 233: "PLANTA", 222: "RAYO", 223: "HAKI",
         230: "HIELO", 221: "DRAGON", 224: "SOMBRA", 240: "GENIAL", 219: "BELLO", 220: "MONO", 232: "LISTO",
         239: "DURO"}
LETRAS_TIPO = {
    "A": ".##. #..# #..# #### #..# #..# #..#", "B": "###. #..# #..# ###. #..# #..# ###.",
    "C": ".##. #..# #... #... #... #..# .##.", "D": "###. #..# #..# #..# #..# #..# ###.",
    "E": "#### #... #... ###. #... #... ####", "F": "#### #... #... ###. #... #... #...",
    "G": ".##. #..# #... #.## #..# #..# .##.", "H": "#..# #..# #..# #### #..# #..# #..#",
    "I": "### .#. .#. .#. .#. .#. ###", "K": "#..# #..# #.#. ##.. #.#. #..# #..#",
    "L": "#... #... #... #... #... #... ####", "M": "#..# #### #..# #..# #..# #..# #..#",
    "N": "#..# ##.# ##.# #.## #.## #..# #..#", "O": ".##. #..# #..# #..# #..# #..# .##.",
    "P": "###. #..# #..# ###. #... #... #...", "R": "###. #..# #..# ###. #..# #..# #..#",
    "S": ".##. #..# #... .##. ...# #..# .##.", "T": "### .#. .#. .#. .#. .#. .#.",
    "U": "#..# #..# #..# #..# #..# #..# .##.", "Y": "#.# #.# #.# .#. .#. .#. .#.",
    "V": "#..# #..# #..# #..# #..# .##. .##.", "?": "##. ..# ..# .#. .#. ... .#.",
}


def tipos(phg):
    """Borra el nombre en inglés de cada etiqueta de tipo (tinta 15, sombra 14) y escribe el nuestro."""
    ruta = os.path.join(phg, "files", "a", "0", "0", "8")
    with open(ruta, "rb") as f:
        miembros, fnt = nsbmd.narc_leer(f.read())
    miembros = list(miembros)
    for n, texto in TIPOS.items():
        d = abre(bytes(miembros[n]))
        ini = d.index(b"RAHC") + 32
        assert len(d) - ini >= 256, n
        px = [[0] * 32 for _ in range(16)]                 # 8 teselas de 4 bits, en cuatro columnas
        for t in range(8):
            for y in range(8):
                for x in range(8):
                    v = d[ini + t * 32 + y * 4 + x // 2]
                    px[t // 4 * 8 + y][t % 4 * 8 + x] = v >> 4 if x & 1 else v & 15
        fondo = px[3][0]
        for y in range(1, 15):
            for x in range(32):
                if px[y][x] in (14, 15):
                    px[y][x] = fondo
        letras = [LETRAS_TIPO[c].split() for c in texto]
        x = (32 - sum(len(l[0]) + 1 for l in letras) + 1) // 2
        puntos = set()
        for l in letras:
            puntos |= {(x + i, 4 + j) for j, fila in enumerate(l) for i, c in enumerate(fila) if c == "#"}
            x += len(l[0]) + 1
        for i, j in puntos:
            for a, b in ((i + 1, j), (i, j + 1), (i + 1, j + 1)):
                if (a, b) not in puntos and a < 32:
                    px[b][a] = 14
        for i, j in puntos:
            px[j][i] = 15
        for t in range(8):
            for y in range(8):
                for x in range(0, 8, 2):
                    fila, col = px[t // 4 * 8 + y], t % 4 * 8 + x
                    d[ini + t * 32 + y * 4 + x // 2] = fila[col] | fila[col + 1] << 4
        miembros[n] = lz10(bytes(d)) if miembros[n][0] == 0x10 else bytes(d)
    with open(ruta, "wb") as f:
        f.write(nsbmd.narc_escribir(miembros, fnt))


# opciones del menú de partida que piden aparatos o servicios de Pokémon: aquí no hacen nada
SOBRAN = ["MigrateFromAgb", "MysteryGift", "ConnectToRanger", "ConnectToWii", "NintendoWFCSetup",
          "ConnectToPokewalker", "WiiMessageSettings"]


def menu_de_partida(phg):
    """Deja solo CONTINUAR y PARTIDA NUEVA."""
    ruta = os.path.join(phg, "src", "application", "main_menu", "main_menu.c")
    with open(ruta) as f:
        s = f.read()
    for nombre in SOBRAN:
        cabeza = re.search(r"static BOOL MainMenu_Print%sButton\(MainMenuAppData \*data, u32 a1, "
                           r"UnkStruct_ov74_02235414 \*a2, u32 \w+\) \{\n" % nombre, s)
        assert cabeza, nombre
        s = s[:cabeza.end()] + "    return FALSE; // One-Piecemon\n" + s[cabeza.end():]
    with open(ruta, "w") as f:
        f.write(s)


def icono_banda(phg):
    """El botón BANDA del menú lleva una Poké Ball (a/0/1/4, dibujo 21): en su lugar, una calavera
    con dos huesos cruzados, con los mismos colores del botón (8 contorno, 15 blanco)."""
    ruta = os.path.join(phg, "files", "a", "0", "1", "4")
    narc, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    narc = list(narc)
    cg = abre(narc[21])
    a = np.zeros((32, 32), np.uint8)
    for t in range(16):
        d = cg[48 + 32 * t:80 + 32 * t]
        a[8 * (t // 4):8 * (t // 4) + 8, 8 * (t % 4):8 * (t % 4) + 8] = \
            np.array([v for b in d for v in (b & 15, b >> 4)], np.uint8).reshape(8, 8)
    # fuera la bola: debajo vuelve el fondo del botón (claro, raya y oscuro)
    for y in range(2, 25):
        a[y, 10:32] = 15 if y < 13 else 3 if y < 15 else 4
    blanco = Image.new("1", (32, 32), 0)
    d = ImageDraw.Draw(blanco)
    for x0, y0, x1, y1 in ((13, 15, 28, 21), (28, 15, 13, 21)):          # los huesos
        d.line((x0, y0, x1, y1), fill=1, width=2)
        for x, y in ((x0, y0), (x1, y1)):
            d.rectangle((x - 1, y - 1, x + 1, y + 1), fill=1)
    hueso = np.array(blanco)
    craneo = Image.new("1", (32, 32), 0)
    d = ImageDraw.Draw(craneo)
    d.ellipse((15, 4, 26, 15), fill=1)
    d.rectangle((17, 13, 24, 18), fill=1)
    craneo = np.array(craneo)
    for figura in (hueso, craneo):
        borde = np.zeros_like(figura)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            borde |= np.roll(figura, (dy, dx), (0, 1))
        a[borde & ~figura] = 8
        a[figura] = 15
    for x, y in ((17, 9), (22, 9)):                                      # cuencas, nariz y dientes
        a[y:y + 3, x:x + 3] = 8
    a[13, 20:22] = 8
    a[16:19, 19] = a[16:19, 22] = 8
    cg = bytearray(cg)
    for t in range(16):
        f = a[8 * (t // 4):8 * (t // 4) + 8, 8 * (t % 4):8 * (t % 4) + 8].reshape(64)
        cg[48 + 32 * t:80 + 32 * t] = bytes(int(f[k]) | int(f[k + 1]) << 4 for k in range(0, 64, 2))
    narc[21] = lz10(bytes(cg))
    open(ruta, "wb").write(nsbmd.narc_escribir(narc, fnt))


def _timon(lado, cx, cy, radio, giro=0.0):
    """Máscara de un timón de ocho radios (el mismo emblema del resto de menús)."""
    y, x = np.mgrid[0:lado, 0:lado] + 0.5
    r = np.hypot(x - cx, y - cy)
    paso = math.pi / 4
    fuera = np.abs((np.arctan2(y - cy, x - cx) - giro + paso / 2) % paso - paso / 2)
    lejos = r * np.sin(fuera)                                 # distancia al radio más próximo
    aro = (r >= radio * 0.55) & (r <= radio * 0.77)
    buje = r <= radio * 0.24
    radios = (r <= radio) & (lejos <= max(radio * 0.07, 0.9))
    return aro | buje | radios


def _borde(m):
    b = np.zeros_like(m)
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        b |= np.roll(m, (dy, dx), (0, 1))
    return b & ~m


def _pixeles(datos):
    return np.array([v for b in datos for v in (b & 15, b >> 4)], np.uint8).reshape(8, 8)


def _casilla(t):
    f = t.reshape(64)
    return bytes(int(f[k]) | int(f[k + 1]) << 4 for k in range(0, 64, 2))


def emblemas_de_banda(phg):
    """La pantalla de la banda lleva Poké Balls: la marca de agua del fondo de arriba (dibujo 12,
    mapa 14) y la bola de cada puesto (dibujo 2, dos posturas). En su lugar, el timón."""
    ruta = lambda n, e: os.path.join(phg, "files", "graphic", "plist_gra", "plist_gra_%08d.%s" % (n, e))
    lee = lambda n, e: open(ruta(n, e), "rb").read()

    cg, sc = bytearray(lee(12, "NCGR")), bytearray(lee(14, "NSCR"))
    mapa = list(struct.unpack_from("<1024H", sc, 36))
    a = np.zeros((256, 256), np.uint8)
    for i, e in enumerate(mapa):
        assert e >> 12 == 0
        t = _pixeles(cg[48 + 32 * (e & 0x3FF):80 + 32 * (e & 0x3FF)])
        t = t[::-1 if e & 0x800 else 1, ::-1 if e & 0x400 else 1]
        a[8 * (i // 32):8 * (i // 32) + 8, 8 * (i % 32):8 * (i % 32) + 8] = t
    bola = a[64:192, 128:240]                                  # el rincón de la Poké Ball
    bola[bola == 12] = 14
    liso = a[64:192, 16:240] == 14
    a[64:192, 16:240][_timon(256, 182, 152, 56)[64:192, 16:240] & liso] = 12
    vistos, nuevas = {}, []
    for i in range(1024):
        t = a[8 * (i // 32):8 * (i // 32) + 8, 8 * (i % 32):8 * (i % 32) + 8]
        if t.tobytes() not in vistos:
            for h in (0, 1):
                for v in (0, 1):
                    vistos.setdefault(t[::-1 if v else 1, ::-1 if h else 1].tobytes(),
                                      len(nuevas) | h << 10 | v << 11)
            nuevas.append(t.copy())
        mapa[i] = vistos[t.tobytes()]
    assert len(nuevas) <= (len(cg) - 48) // 32, len(nuevas)
    # la primera casilla de este dibujo es la que usa el mapa arriba a la izquierda: se respeta
    for n, t in enumerate(nuevas):
        cg[48 + 32 * n:80 + 32 * n] = _casilla(t)
    struct.pack_into("<1024H", sc, 36, *mapa)
    open(ruta(12, "NCGR"), "wb").write(bytes(cg))
    open(ruta(14, "NSCR"), "wb").write(bytes(sc))

    cg = bytearray(lee(2, "NCGR"))
    for postura, (relleno, contorno, giro) in enumerate(((13, 1, 0.0), (14, 10, math.pi / 8))):
        m = _timon(32, 16, 16, 12, giro)
        p = np.zeros((32, 32), np.uint8)
        p[_borde(m)] = contorno
        p[m] = relleno
        for t in range(16):
            o = 48 + 32 * (16 * postura + t)
            cg[o:o + 32] = _casilla(p[8 * (t // 4):8 * (t // 4) + 8, 8 * (t % 4):8 * (t % 4) + 8])
    open(ruta(2, "NCGR"), "wb").write(bytes(cg))


def _lamina(datos, ancho):
    """Las casillas de un dibujo (4 bpp) puestas en filas de 'ancho', como imagen de índices."""
    n = (len(datos) - 48) // 32
    a = np.zeros((8 * (n // ancho), 8 * ancho), np.uint8)
    for t in range(n):
        a[8 * (t // ancho):8 * (t // ancho) + 8, 8 * (t % ancho):8 * (t % ancho) + 8] = \
            _pixeles(datos[48 + 32 * t:80 + 32 * t])
    return a


def _guarda_lamina(datos, a, ancho):
    for t in range((len(datos) - 48) // 32):
        datos[48 + 32 * t:80 + 32 * t] = _casilla(a[8 * (t // ancho):8 * (t // ancho) + 8,
                                                  8 * (t % ancho):8 * (t % ancho) + 8])


def _boton_redondo(a, x, y, cy, radio):
    """Un botón redondo de 40x40 con una Poké Ball dentro: se borra con el fondo de cada fila y
    se pone el timón con la misma tinta."""
    celda = a[y:y + 40, x:x + 40]
    yy, xx = np.mgrid[0:40, 0:40] + 0.5
    dentro = np.hypot(xx - 20, yy - cy) <= radio
    fondo = np.repeat(celda[:, 7:8], 40, axis=1)
    bola = celda[dentro & (celda != fondo)]
    assert bola.size, (x, y)
    tinta = np.bincount(bola).argmax()
    celda[dentro] = fondo[dentro]
    celda[_timon(40, 20, cy, radio - 1)] = tinta


def _bolas_junto_al_nombre(narc, primero, cuantas):
    """Los iconos de bola de 16x16 (contorno 1, blanco 2 en sus paletas) pasan a ser una chapa
    blanca con el timón."""
    y, x = np.mgrid[0:16, 0:16] + 0.5
    disco = np.hypot(x - 8, y - 8) <= 7.3
    bola = np.zeros((16, 16), np.uint8)
    bola[_borde(disco)] = 1
    bola[disco] = 2
    bola[2:14, 2:14][_trazo(DIBUJO_TIMON) & disco[2:14, 2:14]] = 1
    for i in range(primero, primero + cuantas):
        cg = bytearray(narc[i])
        assert len(cg) == 48 + 4 * 32, (i, len(cg))
        _guarda_lamina(cg, bola, 2)
        narc[i] = bytes(cg)


DIBUJO_TIMON = [".....##.....", ".#...##...#.", "..########..", "..##.##.##..", "..#.####.#..", "############",
                "############", "..#.####.#..", "..##.##.##..", "..########..", ".#...##...#.", ".....##....."]
TIMON_CHICO = ["....##....", ".#.####.#.", "..#.##.#..", ".#..##..#.", "##########",
               "##########", ".#..##..#.", "..#.##.#..", ".#.####.#.", "....##...."]


def _trazo(dibujo):
    return np.array([[c == "#" for c in f] for f in dibujo])


def emblemas_de_ficha(phg):
    """La ficha de cada tripulante (a/1/6/2): la bola junto al nombre (miembros 25 a 48) y la
    pestaña del centro (dibujo 1), que era media Poké Ball. El otro juego de iconos (a/0/3/9, el de
    los botones redondos) lleva los mismos cambios."""
    ruta = os.path.join(phg, "files", "a", "1", "6", "2")
    narc, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    narc = list(narc)
    _bolas_junto_al_nombre(narc, 25, 24)
    cg = bytearray(narc[1])
    a = _lamina(cg, 32)
    for x, fondo in ((177, 172), (225, 220)):                  # pestaña elegida y sin elegir
        hueco = a[64:76, x:x + 14]
        hueco[:] = a[64:76, fondo:fondo + 1]
        hueco[:, 1:13][_trazo(DIBUJO_TIMON)] = 5
    _guarda_lamina(cg, a, 32)
    narc[1] = bytes(cg)
    open(ruta, "wb").write(nsbmd.narc_escribir(narc, fnt))

    ruta = os.path.join(phg, "files", "a", "0", "3", "9")
    narc, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    narc = list(narc)
    _bolas_junto_al_nombre(narc, 21, 16)
    cg = bytearray(narc[2])
    a = _lamina(cg, 30)
    for x in (120, 160, 200):
        _boton_redondo(a, x, 48, 22.5, 12.5)
    _guarda_lamina(cg, a, 30)
    narc[2] = bytes(cg)
    open(ruta, "wb").write(nsbmd.narc_escribir(narc, fnt))


def emblemas_de_mochila(phg):
    """El bolsillo de las bolas: su botón redondo (dibujo 14) y su icono pequeño (dibujo 16)."""
    ruta = lambda n: os.path.join(phg, "files", "graphic", "bag", "bag_graphics", "bag_graphics_%05d.NCGR" % n)
    cg = bytearray(open(ruta(14), "rb").read())
    a = _lamina(cg, 30)
    for x in (0, 40, 80):
        _boton_redondo(a, x, 48, 22.0, 11.0)
    _guarda_lamina(cg, a, 30)
    open(ruta(14), "wb").write(bytes(cg))

    cg = bytearray(open(ruta(16), "rb").read())
    a = _lamina(cg, 32)
    dibujo = _trazo(TIMON_CHICO)
    for x, tinta in ((64, 3), (80, 5)):
        icono = a[0:10, x:x + 10]
        icono[:] = 1
        icono[dibujo] = tinta
    _guarda_lamina(cg, a, 32)
    open(ruta(16), "wb").write(bytes(cg))

    cg = bytearray(open(ruta(51), "rb").read())                # las pestañas de arriba
    m = np.zeros((16, 16), bool)
    m[2:14, 2:14] = _trazo(DIBUJO_TIMON)
    p = np.zeros((16, 16), np.uint8)
    p[_borde(m)] = 0xB
    p[m] = 0xC
    for n in range(4):
        o = 48 + 32 * (24 + n)                                 # la del bolsillo de las bolas
        cg[o:o + 32] = _casilla(p[8 * (n // 2):8 * (n // 2) + 8, 8 * (n % 2):8 * (n % 2) + 8])
    open(ruta(51), "wb").write(bytes(cg))


def combate_sin_bolas(phg):
    """En el combate nadie sale de una Poké Ball: los dibujos de la bola lanzada (a/0/0/8, los de
    1712 bytes entre el 247 y el 339) quedan transparentes, y las bolitas que cuentan la banda en la
    pantalla de abajo (miembro 208) son chapas con el timón."""
    ruta = os.path.join(phg, "files", "a", "0", "0", "8")
    narc, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    narc = list(narc)
    quitadas = 0
    for i in range(247, 340):
        if narc[i][:1] != b"\x10":
            continue
        d = abre(narc[i])
        if d[:4] == b"RGCN" and len(d) == 1712:
            narc[i] = lz10(d[:48] + bytes(len(d) - 48))
            quitadas += 1
    assert quitadas >= 24, quitadas

    cg = bytearray(abre(narc[208]))
    y, x = np.mgrid[0:32, 0:32] + 0.5
    disco = np.hypot(x - 16, y - 16) <= 7.6
    rueda = np.zeros((32, 32), bool)
    rueda[10:22, 10:22] = _trazo(DIBUJO_TIMON)
    # postura: (contorno, fondo de la chapa, timón); la 0 es el hueco vacío y se queda como está
    for n, (contorno, fondo, tinta) in enumerate(((4, 6, 3), (4, 0xB, 0xA), (9, 2, 1)), 1):
        a = np.zeros((32, 32), np.uint8)
        a[_borde(disco)] = contorno
        a[disco] = fondo
        a[rueda & disco] = tinta
        for t in range(16):
            o = 48 + 32 * (16 * n + t)
            cg[o:o + 32] = _casilla(a[8 * (t // 4):8 * (t // 4) + 8, 8 * (t % 4):8 * (t % 4) + 8])
    narc[208] = lz10(bytes(cg))
    # las del rival, más pequeñas (miembro 205, 16x16): la misma chapa con los tonos de cada postura
    cg = bytearray(abre(narc[205]))
    a = _lamina(cg, 2)
    for n in range(1, 4):
        p = a[16 * n:16 * n + 16]
        filas = [f for f in range(16) if p[f].any()]
        medio = (filas[0] + filas[-1] + 1) // 2
        contorno = int(p[filas[0]].max())
        tono = lambda trozo: int(np.bincount(trozo[(trozo > 0) & (trozo != contorno)]).argmax())
        fondo, tinta = tono(p[:medio]), tono(p[medio:])
        y, x = np.mgrid[0:16, 0:16] + 0.5
        cy, cx = (filas[0] + filas[-1] + 1) / 2, 8
        r = np.hypot(x - cx, y - cy)
        p[:] = 0
        p[r <= 5.2] = contorno
        p[r <= 4.2] = fondo
        p[(r <= 4.2) & ((abs(x - cx) < 1) | (abs(y - cy) < 1))] = tinta
    _guarda_lamina(cg, a, 2)
    narc[205] = lz10(bytes(cg))
    open(ruta, "wb").write(nsbmd.narc_escribir(narc, fnt))


def timon_de_evolucion(phg):
    """Mientras un tripulante cambia de forma, la pantalla de abajo (a/2/3/7: dibujo 16, mapa 17)
    enseñaba una Poké Ball grande: en su lugar, el timón, con su mismo gris. Lo mismo en el fondo de
    los menús táctiles (dibujo 1, mapa 9), que además pasa del verde a la madera y el pergamino."""
    _timon_por_bola(phg, 16, 17, (), 0xB, 9, 64)
    _timon_por_bola(phg, 1, 9, (2, 3, 4, 5, 6, 7, 8, 10), 0xF, 0xE, 71)
    ruta = os.path.join(phg, "files", "a", "2", "3", "7")
    narc, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    narc = list(narc)
    pal = bytearray(narc[0])
    ini = pal.index(b"TTLP") + 24
    madera = ((104, 64, 32), (128, 80, 40), (160, 112, 64), (208, 176, 120), (232, 208, 152))
    for fila, aclara in ((2, 0.0), (3, 0.4)):
        for k, c in enumerate(madera):
            r, g, b = (int(v + (248 - v) * aclara) >> 3 for v in c)
            struct.pack_into("<H", pal, ini + 2 * (16 * fila + 11 + k), r | g << 5 | b << 10)
    narc[0] = bytes(pal)
    open(ruta, "wb").write(nsbmd.narc_escribir(narc, fnt))


def _timon_por_bola(phg, dibujo, pantalla_, otras, fondo, tinta, radio):
    ruta = os.path.join(phg, "files", "a", "2", "3", "7")
    narc, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    narc = list(narc)
    comprimido = [narc[i][:1] == b"\x10" for i in (dibujo, pantalla_)]
    cg = bytearray(abre(narc[dibujo]) if comprimido[0] else narc[dibujo])
    sc = bytearray(abre(narc[pantalla_]) if comprimido[1] else narc[pantalla_])
    mapa = list(struct.unpack_from("<1024H", sc, 36))
    a = np.zeros((256, 256), np.uint8)
    for i, e in enumerate(mapa):
        t = _pixeles(cg[48 + 32 * (e & 0x3FF):80 + 32 * (e & 0x3FF)])
        t = t[::-1 if e & 0x800 else 1, ::-1 if e & 0x400 else 1]
        a[8 * (i // 32):8 * (i // 32) + 8, 8 * (i % 32):8 * (i % 32) + 8] = t

    y, x = np.mgrid[0:256, 0:256] + 0.5
    r = np.hypot(x - 128, y - 96)
    ang = np.arctan2(y - 96, x - 128)
    paso = math.pi / 4
    lado = r * np.sin(np.abs((ang + paso / 2) % paso - paso / 2))
    grueso = np.where(r < 45, 4.0, np.where(r < 54, 6.0, 6.0 - (r - 54) * 0.9))
    rueda = ((r >= 31) & (r <= 43)) | (r <= 13) | ((r < 31) & (lado <= 4.5)) | ((r > 43) & (r <= 60) & (lado <= grueso))
    bola = r <= radio
    a[bola] = fondo
    a[rueda] = tinta

    celdas = [i for i in range(1024) if bola[8 * (i // 32):8 * (i // 32) + 8, 8 * (i % 32):8 * (i % 32) + 8].any()]
    ocupadas = {mapa[i] & 0x3FF for i in range(1024) if i not in set(celdas)}
    for otra in otras:
        ocupadas |= {e & 0x3FF for e in struct.unpack_from("<1024H", narc[otra], 36)}
    libres = [n for n in range((len(cg) - 48) // 32) if n not in ocupadas]
    vistos = {}
    for n in ocupadas:                                        # las que ya hay sirven también aquí
        t = _pixeles(cg[48 + 32 * n:80 + 32 * n])
        for h in (0, 1):
            for v in (0, 1):
                vistos.setdefault(t[::-1 if v else 1, ::-1 if h else 1].tobytes(), n | h << 10 | v << 11)
    for i in celdas:
        t = a[8 * (i // 32):8 * (i // 32) + 8, 8 * (i % 32):8 * (i % 32) + 8]
        if t.tobytes() not in vistos:
            assert libres, "no quedan casillas para el timón de la evolución"
            n = libres.pop(0)
            cg[48 + 32 * n:80 + 32 * n] = _casilla(t)
            for h in (0, 1):
                for v in (0, 1):
                    vistos.setdefault(t[::-1 if v else 1, ::-1 if h else 1].tobytes(), n | h << 10 | v << 11)
        mapa[i] = vistos[t.tobytes()] | (mapa[i] & 0xF000)
    struct.pack_into("<1024H", sc, 36, *mapa)
    narc[dibujo] = lz10(bytes(cg)) if comprimido[0] else bytes(cg)
    narc[pantalla_] = lz10(bytes(sc)) if comprimido[1] else bytes(sc)
    open(ruta, "wb").write(nsbmd.narc_escribir(narc, fnt))


def construir(phg):
    n = poner(phg, "files/a/0/1/4", 7, 8, 9, campo())
    timon_de_combate(phg)
    etiquetas(phg)
    guardar_sin_pose(phg)
    boton_si(phg)
    mochila(phg)
    ficha.construir(phg)
    marcos_texto.construir(phg)
    tipos(phg)
    resumen.construir(phg)
    menu_de_partida(phg)
    icono_banda(phg)
    emblemas_de_banda(phg)
    emblemas_de_ficha(phg)
    emblemas_de_mochila(phg)
    combate_sin_bolas(phg)
    timon_de_evolucion(phg)
    print("pantalla de abajo: timón en el mapa (%d casillas) y en el combate" % n)


if __name__ == "__main__":
    if len(sys.argv) > 2:           # solo la vista previa
        a = campo()
        rgb = np.array([(0, 0, 0)] + COLORES[1:], np.uint8)[a]
        Image.fromarray(rgb).resize((ANCHO * 3, ALTO * 3), Image.NEAREST).save(sys.argv[2])
        print(len(casillas(a, 4096)[0]), "casillas")
    else:
        construir(sys.argv[1])
