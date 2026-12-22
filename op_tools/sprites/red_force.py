#!/usr/bin/env python3
"""Red Force, el barco de Shanks (objeto de 128x64, 16 colores).

Genera graphics/object_events/pics/onepiece/red_force.png y su paleta.
"""
import math, os, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

PAL = [
    (115, 197, 164),  # 0 transparente
    (41, 24, 24),     # 1 contorno
    (239, 82, 66),    # 2 rojo claro
    (189, 41, 41),    # 3 rojo
    (115, 24, 33),    # 4 rojo oscuro
    (247, 206, 82),   # 5 oro
    (189, 140, 41),   # 6 oro oscuro
    (206, 156, 98),   # 7 madera clara
    (123, 82, 49),    # 8 madera oscura
    (255, 255, 247),  # 9 vela
    (214, 214, 206),  # 10 vela sombra
    (148, 148, 156),  # 11 cuerda / borde de vela
    (24, 24, 32),     # 12 negro
    (99, 148, 206),   # 13 cristal
    (255, 255, 255),  # 14 blanco
    (74, 49, 33),     # 15 madera muy oscura
]
W, H = 128, 64
img = [[0] * W for _ in range(H)]


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        img[y][x] = c


def line(x0, y0, x1, y1, c):
    n = max(abs(x1 - x0), abs(y1 - y0))
    for i in range(n + 1):
        put(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), c)


def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            put(x, y, c)


# ---------------- casco
def top(x):
    if x < 30:
        return 27
    if x < 94:
        return 37
    return 33


def bot(x):
    if x < 24:
        return int(59 - (24 - x) * 1.5)
    if x > 98:
        return int(59 - (x - 98) * 1.6)
    return 59


X0, X1 = 7, 117
for x in range(X0, X1 + 1):
    t, b = top(x), bot(x)
    if b <= t:
        continue
    for y in range(t, b + 1):
        d = y - t
        c = 2 if d < 5 else (3 if d < 14 else 4)
        if d >= 5 and (d - 5) % 3 == 2:     # tablones del casco
            c = 4 if c == 3 else 15
        if d >= 5 and (x * 5 + (d // 3) * 11) % 23 == 0 and (d - 5) % 3 != 2:
            c = 4 if c == 3 else 15         # juntas de los tablones
        if d == 1 and x % 2 == 0:
            c = 14 if x % 6 == 0 else 2     # brillo del barniz
        put(x, y, c)
    put(x, t, 1); put(x, b, 1)
    put(x, t + 2, 5 if x % 4 else 6)       # friso dorado con remaches
    if t + 13 < b:
        put(x, t + 13, 6)
for y in range(27, bot(X0) + 1):
    put(X0, y, 1)
# escalones de castillo de popa y proa
for y in range(27, 38):
    put(30, y, 1)
for y in range(33, 38):
    put(94, y, 1)
# ventanas de popa y cañoneras
for wx in (11, 17, 23):
    rect(wx, 31, wx + 3, 34, 6); rect(wx + 1, 32, wx + 2, 33, 13)
for gx in range(36, 92, 9):
    rect(gx, 44, gx + 3, 46, 1); put(gx + 1, 45, 12)
# barandilla
for x in range(8, 30, 3):
    line(x, 24, x, 27, 8)
line(8, 24, 29, 24, 7)
for x in range(95, 113, 3):
    line(x, 30, x, 33, 8)
line(95, 30, 112, 30, 7)

# ---------------- mascarón (dragón) y bauprés
line(112, 33, 126, 22, 15)
pts = [(113, 34), (116, 31), (118, 28), (119, 25), (118, 22), (116, 20), (118, 19), (121, 19), (123, 21)]
for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
    line(x0, y0, x1, y1, 1)
    line(x0 - 1, y0 + 1, x1 - 1, y1 + 1, 3)
rect(117, 20, 120, 22, 3)
put(119, 20, 5)                            # ojo
line(121, 20, 124, 21, 2)                  # morro
put(116, 18, 6); put(115, 19, 6)           # cuernos

# ---------------- mástiles
MASTS = [(40, 9, 37), (64, 2, 37), (88, 6, 37)]
for mx, my, mb in MASTS:
    for y in range(my, mb):
        put(mx, y, 8); put(mx + 1, y, 15)


def sail(cx, y0, y1, half, emblem=False):
    """Vela cuadrada hinchada por el viento."""
    for y in range(y0, y1 + 1):
        f = (y - y0) / max(1, y1 - y0)
        bulge = int(round(2 * math.sin(math.pi * f)))
        x0, x1 = cx - half - bulge, cx + half + bulge
        for x in range(x0, x1 + 1):
            edge = x in (x0, x1) or y == y1
            u = (x - x0) / max(1, x1 - x0)
            shade = u > 0.72 or (u < 0.1 and f > 0.2) or (f > 0.85 and 0.2 < u < 0.8)
            costura = (x - cx) % 6 == 3 and 0.15 < f < 0.95
            put(x, y, 11 if edge else (10 if shade or costura else 9))
    line(cx - half - 1, y0 - 1, cx + half + 1, y0 - 1, 8)   # verga
    if emblem:
        ex, ey = cx, (y0 + y1) // 2
        # espadas cruzadas
        line(ex - 7, ey - 5, ex + 7, ey + 5, 12)
        line(ex + 7, ey - 5, ex - 7, ey + 5, 12)
        put(ex - 7, ey - 6, 12); put(ex + 7, ey - 6, 12)
        # calavera
        for y in range(-4, 3):
            for x in range(-4, 5):
                if (x * x) / 20 + ((y + 1) ** 2) / 12 <= 1:
                    put(ex + x, ey + y, 12)
        rect(ex - 2, ey + 2, ex + 2, ey + 4, 12)
        put(ex - 2, ey - 1, 14); put(ex - 1, ey - 1, 14)
        put(ex + 1, ey - 1, 14); put(ex + 2, ey - 1, 14)
        put(ex, ey + 1, 14)
        for k in range(3):                                   # las tres cicatrices del Pelirrojo
            line(ex - 5 + 2 * k, ey - 5, ex - 4 + 2 * k, ey, 3)


# jarcias (obenques con flechastes hasta la borda)
for mx, my, mb in MASTS:
    for k in (-1, 1):
        x_b = mx + k * 9
        line(mx, my + 3, x_b, 37 if 30 < mx < 94 else 30, 11)
line(64, 2, 112, 30, 11)
line(88, 6, 124, 23, 11)
line(40, 9, 9, 24, 11)
sail(40, 11, 18, 8)
sail(40, 21, 33, 11)
sail(64, 5, 14, 10)
sail(64, 17, 34, 14, emblem=True)
sail(88, 9, 17, 9)
sail(88, 20, 33, 12)
# bandera en lo alto del palo mayor
rect(66, 0, 76, 6, 12)
for (x, y) in ((70, 2), (71, 2), (72, 2), (70, 3), (72, 3), (71, 4)):
    put(x, y, 14)
line(68, 1, 74, 5, 11); line(74, 1, 68, 5, 11)
for (x, y) in ((70, 2), (71, 2), (72, 2), (71, 4)):
    put(x, y, 14)
put(70, 1, 3); put(70, 3, 12)
for x in range(77, 80):                    # gallardete ondeando
    put(x, 1 + (x % 2), 3)

if __name__ == "__main__":
    out = Image.new("P", (W, H))
    flat = []
    for c in PAL:
        flat += list(c)
    out.putpalette(flat + [0] * (768 - len(flat)))
    out.putdata([c for row in img for c in row])
    d = os.path.join(ROOT, "graphics/object_events/pics/onepiece")
    out.save(os.path.join(d, "red_force.png"))
    with open(os.path.join(ROOT, "graphics/object_events/palettes/onepiece/red_force.pal"), "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n" + "".join("%d %d %d\n" % c for c in PAL))
    if len(sys.argv) > 1:
        out.convert("RGB").resize((W * 4, H * 4), 0).save(sys.argv[1])
    print("red_force.png")
