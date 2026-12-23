"""Fondo de combate pintado: el puerto de VILLA FOOSHA (cielo, mar, colinas con molinos, muelle)."""
import random
from PIL import Image, ImageDraw

OSC = (40, 28, 24)


def nube(d, cx, cy, s, col=(250, 250, 255), som=(206, 222, 246)):
    bolas = [(-2.2, 0.3, 1.0), (-1.0, -0.4, 1.3), (0.4, -0.7, 1.5), (1.7, -0.2, 1.2), (2.8, 0.4, 0.9)]
    for (dx, dy, r) in bolas:
        R = r * s
        d.ellipse((cx + dx * s - R, cy + dy * s - R, cx + dx * s + R, cy + dy * s + R), fill=som)
    for (dx, dy, r) in bolas:
        R = r * s * 0.86
        d.ellipse((cx + dx * s - R, cy + dy * s - R - s * 0.25, cx + dx * s + R, cy + dy * s + R - s * 0.3), fill=col)
    d.rectangle((cx - 3.2 * s, cy + 0.55 * s, cx + 3.7 * s, cy + 1.3 * s), fill=None)


def molino(d, x, y, esc=1.0):
    w = int(6 * esc); h = int(14 * esc)
    d.polygon([(x - w, y), (x + w, y), (x + w - 2, y - h), (x - w + 2, y - h)], fill=(244, 236, 220), outline=OSC)
    d.line((x + w - 3, y - 1, x + w - 4, y - h + 1), fill=(204, 190, 170))
    d.polygon([(x - w + 1, y - h), (x + w - 1, y - h), (x, y - h - int(6 * esc))], fill=(200, 64, 48), outline=OSC)
    d.rectangle((x - 1, y - 5, x + 1, y - 1), fill=(120, 72, 40))
    cx, cy = x, y - h - 1
    L = int(11 * esc)
    for (dx, dy) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        d.line((cx, cy, cx + dx * L, cy + dy * L), fill=(110, 70, 40), width=2)
        d.line((cx + dx * 3, cy + dy * 3, cx + dx * L, cy + dy * L), fill=(236, 220, 196), width=1)
    d.rectangle((cx - 1, cy - 1, cx + 1, cy + 1), fill=OSC)


def casa(d, x, y, w, tejado):
    d.rectangle((x, y - 6, x + w, y), fill=(240, 232, 214), outline=OSC)
    d.polygon([(x - 1, y - 6), (x + w + 1, y - 6), (x + w - 2, y - 10), (x + 2, y - 10)], fill=tejado, outline=OSC)
    d.point((x + 2, y - 3), fill=(80, 120, 176)); d.point((x + w - 2, y - 3), fill=(80, 120, 176))


def barril(d, x, y, s=1.0):
    w, h = int(9 * s), int(12 * s)
    d.rounded_rectangle((x, y - h, x + w, y), radius=2, fill=(176, 108, 56), outline=OSC)
    d.line((x + 2, y - h + 1, x + 2, y - 1), fill=(214, 150, 92))
    d.line((x + 1, y - h + 3, x + w - 1, y - h + 3), fill=(90, 80, 84))
    d.line((x + 1, y - 3, x + w - 1, y - 3), fill=(90, 80, 84))
    d.ellipse((x + 1, y - h - 2, x + w - 1, y - h + 2), fill=(150, 92, 50), outline=OSC)


def caja(d, x, y, s=10):
    d.rectangle((x, y - s, x + s + 2, y), fill=(196, 140, 80), outline=OSC)
    d.line((x + 1, y - s + 1, x + s + 1, y - 1), fill=(150, 98, 52))
    d.line((x + 1, y - 1, x + s + 1, y - s + 1), fill=(150, 98, 52))


def puerto(W=240, H=160, horiz=50, suelo=70, luz="dia", semilla=3):
    random.seed(semilla)
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    if luz == "dia":
        cielo = [(76, 140, 228), (100, 164, 240), (128, 188, 250), (164, 212, 255)]
    else:
        cielo = [(92, 112, 196), (156, 132, 196), (236, 156, 140), (252, 196, 140)]
    bandas = [0, horiz * 0.30, horiz * 0.55, horiz * 0.78]
    for i, c in enumerate(cielo):
        d.rectangle((0, int(bandas[i]), W, horiz), fill=c)
    # tramado entre bandas (aspecto pixel art)
    for i in range(1, 4):
        y = int(bandas[i])
        for x in range(0, W, 2):
            d.point((x + (y % 2), y - 1), fill=cielo[i])
    nc = (250, 250, 255) if luz == "dia" else (255, 226, 206)
    ns = (206, 222, 246) if luz == "dia" else (232, 168, 176)
    nube(d, 40, 14, 5, nc, ns); nube(d, 150, 9, 4, nc, ns); nube(d, 212, 22, 3.4, nc, ns)
    # colinas de Foosha al fondo, con molinos y casas
    col = (104, 176, 88) if luz == "dia" else (120, 150, 96)
    cold = (72, 136, 72) if luz == "dia" else (88, 112, 80)
    d.polygon([(0, horiz), (0, horiz - 12), (20, horiz - 17), (48, horiz - 19), (78, horiz - 13), (100, horiz - 6), (120, horiz)], fill=cold)
    d.polygon([(0, horiz), (0, horiz - 9), (24, horiz - 14), (50, horiz - 16), (76, horiz - 10), (96, horiz - 3), (110, horiz)], fill=col)
    for x in range(2, 104, 3):
        d.point((x, horiz - 2), fill=cold)
    molino(d, 30, horiz - 13, 0.9); molino(d, 64, horiz - 13, 0.75)
    casa(d, 80, horiz - 3, 9, (200, 72, 56)); casa(d, 44, horiz - 2, 8, (72, 112, 192)); casa(d, 92, horiz - 1, 8, (200, 72, 56))
    # isla lejana a la derecha
    d.polygon([(170, horiz), (182, horiz - 5), (196, horiz - 7), (214, horiz - 3), (222, horiz)], fill=(120, 160, 168))
    # mar
    mar = [(56, 128, 212), (48, 112, 200), (40, 98, 186)] if luz == "dia" else [(96, 112, 176), (80, 96, 164), (68, 84, 150)]
    hm = suelo - horiz
    for i, c in enumerate(mar):
        d.rectangle((0, horiz + i * hm // 3, W, suelo), fill=c)
    for _ in range(40):
        x, y = random.randrange(W), random.randrange(horiz + 1, suelo - 2)
        L = random.choice((3, 4, 6))
        d.line((x, y, x + L, y), fill=(196, 228, 255) if luz == "dia" else (250, 200, 170))
    d.line((0, horiz, W, horiz), fill=(220, 240, 255) if luz == "dia" else (255, 220, 190))
    # muelle en perspectiva
    tabla = [(204, 148, 92), (190, 134, 80)]
    junta = (120, 76, 44)
    d.rectangle((0, suelo, W, H), fill=tabla[0])
    y, paso, k = suelo, 3.0, 0
    while y < H:
        y2 = y + paso
        d.rectangle((0, int(y), W, int(y2)), fill=tabla[k % 2])
        d.line((0, int(y2), W, int(y2)), fill=junta)
        # juntas verticales al tresbolillo
        for i in range(-6, 30):
            xv = W / 2 + (i * 26 + (13 if k % 2 else 0) - W / 2) * (1 + (y - suelo) / 40)
            if 0 <= xv < W:
                d.line((int(xv), int(y) + 1, int(xv), int(y2) - 1), fill=junta)
        y, paso, k = y2, paso * 1.18, k + 1
    # borde del muelle y barandilla
    d.rectangle((0, suelo - 2, W, suelo), fill=(150, 98, 56))
    d.line((0, suelo - 2, W, suelo - 2), fill=OSC)
    for x in range(4, W, 22):
        d.rectangle((x, suelo - 12, x + 2, suelo - 2), fill=(150, 96, 52), outline=OSC)
    d.line((0, suelo - 10, W, suelo - 10), fill=(214, 190, 150))
    d.line((0, suelo - 9, W, suelo - 9), fill=(160, 130, 96))
    barril(d, 6, suelo + 6); barril(d, 16, suelo + 4, 0.9); caja(d, 222, suelo + 6, 10)
    barril(d, 206, suelo + 4, 0.85)
    return im
