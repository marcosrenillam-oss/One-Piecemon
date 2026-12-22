#!/usr/bin/env python3
"""Retratos de los personajes para los diálogos (64x64, marco de madera incluido).

Cuando un texto empieza por "NOMBRE:" el juego enseña el retrato encima del cuadro
de diálogo (src/op_retratos.c). Cada retrato se dibuja con formas sencillas a 4x
y se reduce; luego se añaden contorno, ojos y detalles.

Genera graphics/onepiece/retratos/<nombre>.png y .pal
Uso: python3 op_tools/sprites/retratos.py [--preview salida.png]
"""
import math
import os
import sys
import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DEST = os.path.join(RAIZ, "graphics/onepiece/retratos")

# Índices fijos de la paleta de cada retrato
T, CONT, MARCO, MARCO2, FONDO, FONDO2, PIEL, PIEL2, PIEL3, PELO, PELO2, ROPA, ROPA2, EXTRA, EXTRA2, BLANCO = range(16)
BASE = {
    T: (115, 197, 164), CONT: (24, 16, 16), MARCO: (96, 56, 24), MARCO2: (168, 112, 56),
    FONDO: (240, 224, 184), FONDO2: (216, 192, 144),
    PIEL: (255, 220, 184), PIEL2: (232, 176, 136), PIEL3: (184, 120, 96), BLANCO: (255, 255, 255),
}

PERSONAJES = {
    "luffy":   dict(pelo=((40, 40, 48), (16, 16, 24)), ropa=((216, 48, 40), (152, 24, 24)),
                    extra=((240, 200, 80), (200, 40, 40)), sombrero="paja", peinado="corto",
                    cicatriz="ojo", boca="sonrisa"),
    "shanks":  dict(pelo=((200, 48, 40), (136, 24, 24)), ropa=((248, 248, 240), (40, 40, 48)),
                    extra=((216, 200, 176), (0, 0, 0)), peinado="melena", cicatriz="tres",
                    boca="media", capa=True, barba="sombra"),
    "makino":  dict(pelo=((72, 160, 96), (40, 104, 64)), ropa=((248, 200, 96), (208, 152, 56)),
                    extra=((232, 104, 56), (176, 64, 32)), peinado="melena", panuelo=True,
                    boca="media", mujer=True),
    "higuma":  dict(pelo=((48, 40, 40), (24, 16, 16)), ropa=((136, 96, 56), (96, 64, 32)),
                    extra=((176, 160, 144), (0, 0, 0)), peinado="corto", barba="larga",
                    boca="malvada", cicatriz="mejilla"),
    "benn":    dict(pelo=((168, 168, 176), (112, 112, 120)), ropa=((48, 48, 64), (24, 24, 40)),
                    extra=((248, 248, 240), (232, 120, 40)), peinado="atras", cigarro=True,
                    boca="seria", barba="sombra"),
    "roux":    dict(pelo=((72, 56, 40), (40, 32, 24)), ropa=((80, 136, 80), (48, 96, 56)),
                    extra=((176, 96, 56), (248, 240, 224)), peinado="corto", gordo=True,
                    carne=True, boca="sonrisa"),
    "yasopp":  dict(pelo=((232, 192, 96), (176, 136, 56)), ropa=((120, 88, 56), (80, 56, 32)),
                    extra=((64, 128, 72), (40, 88, 48)), peinado="rastas", panuelo=True,
                    barba="perilla", boca="sonrisa"),
    "alcalde": dict(pelo=((232, 232, 232), (176, 176, 184)), ropa=((104, 88, 144), (72, 56, 104)),
                    extra=((40, 40, 48), (0, 0, 0)), peinado="calvo", gafas=True,
                    barba="perilla", boca="seria", viejo=True),
}

# Nombre en el texto -> archivo
NOMBRES = {"LUFFY": "luffy", "SHANKS": "shanks", "MAKINO": "makino", "HIGUMA": "higuma",
           "BENN BECKMAN": "benn", "LUCKY ROUX": "roux", "YASOPP": "yasopp", "ALCALDE": "alcalde"}

E = 4
N = 64 * E
g = (np.arange(N) + 0.5) / E
X, Y = np.meshgrid(g, g)


def elipse(cx, cy, rx, ry):
    return ((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2 <= 1


def rect(x0, y0, x1, y1):
    return (X >= x0) & (X < x1) & (Y >= y0) & (Y < y1)


def poligono(pts):
    pts = np.array(pts, float)
    dentro = np.zeros(X.shape, bool)
    j = len(pts) - 1
    for i in range(len(pts)):
        xi, yi = pts[i]; xj, yj = pts[j]
        cruza = ((yi > Y) != (yj > Y)) & (X < (xj - xi) * (Y - yi) / (yj - yi + 1e-9) + xi)
        dentro ^= cruza
        j = i
    return dentro


def dibujar(p):
    a = np.full((N, N), FONDO, np.uint8)
    # fondo con rayas suaves
    a[((Y * 0.5 + X * 0.2) % 6) < 1.2] = FONDO2
    gordo = p.get("gordo", False)
    fx, fy = 32, 30
    rx, ry = (15, 15) if gordo else (12.5, 15)
    # cuerpo / ropa (hombros)
    hombros = elipse(32, 66, 27, 16)
    a[hombros] = ROPA
    a[hombros & (X > 40)] = ROPA2
    if p.get("capa"):
        capa = elipse(32, 68, 31, 18) & ~elipse(32, 64, 16, 14)
        a[capa] = ROPA2
        a[elipse(32, 60, 8, 10) & (Y > 50)] = PIEL2          # pecho abierto
    else:
        a[poligono([(26, 50), (38, 50), (32, 58)])] = PIEL2    # cuello
    # cuello
    a[rect(27, 40, 37, 52)] = PIEL2
    # melena por detrás de la cara
    pein = p["peinado"]
    if pein == "melena":
        a[elipse(32, 33, 17, 19) & (Y < 50)] = PELO2
    if pein == "rastas":
        for k in range(-3, 4):
            a[elipse(32 + k * 4.6, 40, 2.4, 10)] = PELO if k % 2 else PELO2
    # cara
    cara = elipse(fx, fy, rx, ry)
    a[cara] = PIEL
    a[cara & (X > fx + rx * 0.45)] = PIEL2
    # orejas
    a[elipse(fx - rx, fy + 1, 2.4, 3.5)] = PIEL2
    a[elipse(fx + rx, fy + 1, 2.4, 3.5)] = PIEL2
    # pelo
    if pein == "corto":
        a[elipse(fx, fy - 9, rx + 1.5, 9) & (Y < fy - 4)] = PELO
        for k in range(5):
            a[poligono([(fx - 12 + k * 5, fy - 6), (fx - 9 + k * 5, fy - 6), (fx - 10 + k * 5, fy - 1)])] = PELO
    elif pein == "melena":
        a[elipse(fx, fy - 8, rx + 3, 10) & (Y < fy - 3)] = PELO
        a[poligono([(fx - 12, fy - 9), (fx + 2, fy - 12), (fx - 3, fy - 4), (fx - 9, fy - 2)])] = PELO   # flequillo
        a[(elipse(fx - rx, fy + 4, 3, 10) | elipse(fx + rx, fy + 4, 3, 10))] = PELO
    elif pein == "atras":
        a[elipse(fx, fy - 9, rx + 1.5, 9) & (Y < fy - 5)] = PELO
        a[rect(fx - 6, fy - 16, fx + 8, fy - 13)] = PELO2      # peinado hacia atrás
    elif pein == "rastas":
        a[elipse(fx, fy - 9, rx + 3, 9) & (Y < fy - 4)] = PELO
    elif pein == "calvo":
        a[elipse(fx - rx + 1, fy - 1, 3, 6)] = PELO
        a[elipse(fx + rx - 1, fy - 1, 3, 6)] = PELO
    # pañuelo
    if p.get("panuelo"):
        a[elipse(fx, fy - 9, rx + 2.5, 9) & (Y < fy - 6)] = EXTRA
        a[rect(fx - rx - 1, fy - 8, fx + rx + 1, fy - 5)] = EXTRA2
        a[poligono([(fx + rx - 2, fy - 7), (fx + rx + 7, fy - 2), (fx + rx + 3, fy + 1)])] = EXTRA2
    # sombrero de paja
    if p.get("sombrero") == "paja":
        a[elipse(fx, fy - 9, 25, 5.5)] = EXTRA
        a[elipse(fx, fy - 13, 13, 9) & (Y < fy - 9)] = EXTRA
        a[rect(fx - 13, fy - 13, fx + 13, fy - 10) & elipse(fx, fy - 13, 13.5, 9.5)] = EXTRA2
        a[elipse(fx, fy - 4, rx + 1, 4) & (Y < fy - 3) & ~elipse(fx, fy - 9, 25, 5.5)] = PELO   # pelo bajo el ala
        for k in range(4):
            a[poligono([(fx - 10 + k * 6, fy - 4), (fx - 6 + k * 6, fy - 4), (fx - 8 + k * 6, fy)])] = PELO
    # barba
    b = p.get("barba")
    if b == "larga":
        a[elipse(fx, fy + 10, rx + 1, 9) & (Y > fy + 4)] = PELO
        a[elipse(fx, fy + 8, 5, 2.4)] = PIEL3
    elif b == "perilla":
        a[elipse(fx, fy + 14, 4, 4) & (Y > fy + 11)] = PELO
    elif b == "sombra":
        a[elipse(fx, fy + 10, rx - 2, 6) & (Y > fy + 8) & cara] = PIEL2
    return a


def contorno(a):
    m = a.copy()
    obj = (a != FONDO) & (a != FONDO2)
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        vecino = np.roll(np.roll(obj, dy, 0), dx, 1)
        m[(~obj) & vecino] = CONT
    return m


def detalles(a, p):
    fx, fy = 32, 30
    # ojos
    oy = fy - 1
    for ox in (fx - 5, fx + 5):
        if p.get("gafas"):
            for dx in range(-3, 4):
                a[oy - 2, ox + dx] = CONT; a[oy + 2, ox + dx] = CONT
            a[oy - 1:oy + 2, ox - 3] = CONT; a[oy - 1:oy + 2, ox + 3] = CONT
            a[oy - 1:oy + 2, ox - 2:ox + 3] = BLANCO
            a[oy, ox] = CONT
        else:
            a[oy - 2:oy + 2, ox - 1:ox + 2] = CONT
            a[oy - 1, ox] = BLANCO
            if p.get("mujer"):
                a[oy - 3, ox - 2:ox + 3] = CONT                # pestañas
    if p.get("gafas"):
        a[oy, fx - 2:fx + 3] = CONT
    # cejas
    if p.get("boca") in ("malvada", "seria"):
        a[oy - 3, fx - 7:fx - 3] = CONT; a[oy - 3, fx + 3:fx + 7] = CONT
        if p["boca"] == "malvada":
            a[oy - 4, fx - 7] = CONT; a[oy - 4, fx + 6] = CONT
    # nariz
    a[fy + 3, fx] = PIEL3; a[fy + 4, fx + 1] = PIEL3
    # boca
    by = fy + 8
    bo = p.get("boca")
    if bo == "sonrisa":
        a[by, fx - 5:fx + 6] = CONT
        a[by + 1, fx - 4:fx + 5] = BLANCO
        a[by + 2, fx - 3:fx + 4] = CONT
        a[by - 1, fx - 6] = CONT; a[by - 1, fx + 6] = CONT
    elif bo == "media":
        a[by, fx - 3:fx + 4] = CONT
        a[by - 1, fx - 4] = CONT; a[by - 1, fx + 4] = CONT
    elif bo == "malvada":
        a[by, fx - 4:fx + 5] = CONT
        a[by + 1, fx - 3:fx + 4] = BLANCO
        a[by - 1, fx + 4] = CONT
    else:
        a[by, fx - 3:fx + 3] = CONT
    # cicatrices
    c = p.get("cicatriz")
    if c == "ojo":                       # Luffy: bajo el ojo izquierdo
        a[fy + 2, fx - 6:fx - 3] = PIEL3
        a[fy + 1, fx - 5] = PIEL3
    elif c == "tres":                    # Shanks: tres arañazos sobre el ojo
        for k in range(3):
            for t in range(7):
                a[oy - 4 + t, fx - 7 + k + t // 3] = PELO2
    elif c == "mejilla":
        for t in range(4):
            a[fy + 2 + t, fx + 6 + t // 2] = PIEL3
    # cigarro
    if p.get("cigarro"):
        a[by, fx + 4:fx + 10] = BLANCO
        a[by, fx + 10] = EXTRA2
        a[by - 2, fx + 11] = FONDO2; a[by - 4, fx + 12] = FONDO2
    # trozo de carne
    if p.get("carne"):
        for y in range(46, 58):
            for x in range(4, 18):
                d = ((x - 11) / 7) ** 2 + ((y - 51) / 5) ** 2
                if d <= 1:
                    a[y, x] = EXTRA if d < 0.75 else CONT
        a[53:56, 15:21] = EXTRA2
        a[52, 20:22] = EXTRA2; a[56, 20:22] = EXTRA2
    if p.get("viejo"):
        a[fy + 5, fx - 8:fx - 5] = PIEL3; a[fy + 5, fx + 6:fx + 9] = PIEL3
    return a


def marco(a):
    a[:2, :] = MARCO; a[-2:, :] = MARCO; a[:, :2] = MARCO; a[:, -2:] = MARCO
    a[2, 2:-2] = MARCO2; a[-3, 2:-2] = MARCO2; a[2:-2, 2] = MARCO2; a[2:-2, -3] = MARCO2
    a[0, 0] = a[0, -1] = a[-1, 0] = a[-1, -1] = T
    for (x, y) in ((4, 4), (59, 4), (4, 59), (59, 59)):     # remaches dorados
        a[y, x] = EXTRA if False else MARCO2
    return a


def paleta(p):
    pal = dict(BASE)
    pal[PELO], pal[PELO2] = p["pelo"]
    pal[ROPA], pal[ROPA2] = p["ropa"]
    pal[EXTRA], pal[EXTRA2] = p["extra"]
    return [pal[i] for i in range(16)]


def generar(nombre):
    p = PERSONAJES[nombre]
    hi = dibujar(p)
    a = hi[E // 2::E, E // 2::E].copy()
    a = contorno(a)
    a = detalles(a, p)
    a = marco(a)
    return a, paleta(p)


def main():
    os.makedirs(DEST, exist_ok=True)
    hechos = []
    for nombre in PERSONAJES:
        a, pal = generar(nombre)
        im = Image.fromarray(a, "P")
        im.putpalette([v for c in pal for v in c] + [0] * (768 - 48))
        im.save(os.path.join(DEST, nombre + ".png"))
        with open(os.path.join(DEST, nombre + ".pal"), "w", newline="\r\n") as f:
            f.write("JASC-PAL\n0100\n16\n")
            for c in pal:
                f.write("%d %d %d\n" % c)
        hechos.append(im)
    print("Retratos:", ", ".join(PERSONAJES))
    if "--preview" in sys.argv:
        img = Image.new("RGB", (len(hechos) * 196, 192), (40, 40, 48))
        for k, im in enumerate(hechos):
            img.paste(im.convert("RGB").resize((192, 192), 0), (k * 196, 0))
        img.save(sys.argv[-1])


if __name__ == "__main__":
    main()
