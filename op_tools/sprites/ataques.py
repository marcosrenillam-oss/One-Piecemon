#!/usr/bin/env python3
"""Piezas de las animaciones de ataque propias (One Piece).

Genera graphics/battle_anims/sprites/onepiece/<pieza>.png + .pal:
  puno (32x32)       puño de goma de Luffy
  goma (8x8)         tramo de brazo/pierna/cuello estirado (se repite en cadena)
  pie (32x32)        pie con sandalia (Látigo y Hacha Goma)
  cabeza (32x32)     cabeza de Luffy con el sombrero (Campana Goma)
  palma (32x32)      palma abierta (Bazooka Goma)
  anillo (64x32)     anillo del cuerpo del rey marino (Constricción)
  mandibula (64x64)  dos fotogramas 64x32: mandíbula de arriba y de abajo (Dentellada)
  bala (16x32)       dos fotogramas 16x16: bala y fogonazo (Disparo de los marines)
  fusil (32x32)      fusil de la Marina (Culatazo)
  navaja (32x32)     navaja del bandido (Navajazo)
  saco (32x32)       saco de botín (Robo)
  insignia (16x16)   insignia de la Marina (¡Firmes!)

Uso: python3 op_tools/sprites/ataques.py [--preview salida.png]
"""
import math, os, sys
import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DEST = os.path.join(RAIZ, "graphics/battle_anims/sprites/onepiece")

TRANSP = (115, 197, 164)
GOMA = [TRANSP, (90, 50, 40), (205, 131, 115), (232, 170, 140), (255, 222, 205), (255, 255, 255),
        (172, 120, 40), (230, 184, 74), (255, 230, 130), (200, 40, 40), (16, 16, 16),
        (120, 78, 44), (176, 126, 80), (238, 64, 56), (150, 30, 30), (60, 30, 24)]
MAR = [TRANSP, (16, 40, 32), (36, 84, 64), (60, 128, 92), (104, 176, 120), (164, 220, 156),
       (200, 176, 112), (236, 216, 156), (255, 255, 240), (120, 20, 30), (200, 60, 60),
       (240, 240, 230), (180, 180, 170), (250, 220, 60), (90, 160, 210), (20, 20, 20)]
ARMAS = [TRANSP, (24, 20, 20), (96, 60, 36), (140, 92, 52), (186, 132, 80), (90, 96, 110),
         (150, 156, 170), (210, 214, 224), (200, 120, 50), (250, 200, 60), (255, 250, 200),
         (30, 60, 140), (80, 130, 210), (255, 255, 255), (150, 110, 60), (200, 160, 100)]


def lienzo(w, h):
    return np.zeros((h, w), np.uint8)


def disco(a, cx, cy, r, c_med, c_luz, c_som, c_borde=None):
    h, w = a.shape
    for y in range(h):
        for x in range(w):
            d = math.hypot(x + 0.5 - cx, y + 0.5 - cy)
            if d <= r:
                if c_borde is not None and d > r - 1:
                    a[y, x] = c_borde
                else:
                    lx, ly = (x + 0.5 - cx) / r, (y + 0.5 - cy) / r
                    s = -lx * 0.6 - ly * 0.8
                    a[y, x] = c_luz if s > 0.35 else c_som if s < -0.45 else c_med


def elipse(a, cx, cy, rx, ry, c, solo=None):
    h, w = a.shape
    for y in range(h):
        for x in range(w):
            if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1 and (solo is None or solo(x, y)):
                a[y, x] = c


def rect(a, x0, y0, x1, y1, c):
    a[max(0, y0):y1, max(0, x0):x1] = c


def borde(a, c, interior=None):
    """Contorno de 1 px alrededor de lo pintado."""
    h, w = a.shape
    b = a.copy()
    for y in range(h):
        for x in range(w):
            if a[y, x] == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    X, Y = x + dx, y + dy
                    if 0 <= X < w and 0 <= Y < h and a[Y, X] != 0:
                        b[y, x] = c
                        break
    a[:] = b


# ---------------------------------------------------------------- Luffy
def puno():
    a = lienzo(32, 32)
    disco(a, 15, 16, 10, 3, 4, 2)
    for y in (9, 13, 17, 21):                  # nudillos y separación de dedos
        a[y, 18:25] = 2
        a[y - 1, 19:24] = 4
    elipse(a, 10, 22, 5, 3, 3)                 # pulgar recogido
    a[21, 7:13] = 4
    a[24, 7:14] = 2
    borde(a, 1)
    return a


def goma():
    a = lienzo(8, 8)
    disco(a, 4, 4, 4.2, 3, 4, 2)
    return a


def pie():
    a = lienzo(32, 32)
    elipse(a, 16, 14, 11, 7, 3)
    elipse(a, 13, 12, 6, 3, 4)
    for x in range(20, 27, 3):                 # dedos
        elipse(a, x, 9, 1.6, 2, 3)
    rect(a, 4, 20, 29, 24, 11)                  # suela de la sandalia
    a[23, 4:29] = 12
    a[14:20, 11] = 11; a[14:20, 20] = 11        # tiras
    borde(a, 1)
    return a


def cabeza():
    a = lienzo(32, 32)
    disco(a, 16, 19, 9, 3, 4, 2)               # cara
    elipse(a, 16, 12, 10, 4, 10)               # pelo
    elipse(a, 16, 10, 14, 4, 7)                # ala del sombrero
    elipse(a, 16, 9, 14, 3, 8, solo=lambda x, y: y < 9)
    elipse(a, 16, 7, 7, 5, 7, solo=lambda x, y: y < 9)   # copa
    rect(a, 9, 7, 24, 9, 9)                    # cinta roja
    rect(a, 12, 17, 14, 20, 10); rect(a, 19, 17, 21, 20, 10)   # ojos
    rect(a, 11, 22, 22, 25, 5); a[22, 11:22] = 1               # sonrisa
    a[24, 12:21] = 1
    a[20:22, 12] = 14                          # cicatriz
    borde(a, 1)
    return a


def palma():
    a = lienzo(32, 32)
    disco(a, 13, 16, 8, 3, 4, 2)
    for k, y in enumerate((9, 13, 17, 21)):     # dedos hacia la derecha
        largo = 9 if k in (1, 2) else 7
        rect(a, 18, y, 18 + largo, y + 3, 3)
        a[y, 18:18 + largo] = 4
    rect(a, 8, 6, 12, 10, 3)                    # pulgar
    borde(a, 1)
    return a


# ---------------------------------------------------------------- rey marino
def anillo():
    a = lienzo(64, 32)
    cx, cy = 32, 12
    for y in range(32):
        for x in range(64):
            ex = ((x + 0.5 - cx) / 31) ** 2 + ((y + 0.5 - cy) / 14) ** 2
            ei = ((x + 0.5 - cx) / 22) ** 2 + ((y + 0.5 - cy) / 7) ** 2
            if ex <= 1 and ei > 1 and y >= cy - 2:
                t = (y - cy) / 16
                a[y, x] = 5 if t < 0.15 else 4 if t < 0.45 else 3 if t < 0.75 else 2
                if (x // 4 + y // 3) % 2 == 0 and a[y, x] in (3, 4):
                    a[y, x] -= 1                      # escamas
    # placas del vientre (borde inferior claro)
    for y in range(32):
        for x in range(64):
            if a[y, x] and (y + 1 >= 32 or a[y + 1, x] == 0):
                a[y, x] = 7
    borde(a, 1)
    return a


def mandibula():
    a = lienzo(64, 64)
    # arriba (fotograma 0): encía con dientes hacia abajo
    elipse(a, 32, 6, 30, 9, 2, solo=lambda x, y: y < 12)
    elipse(a, 32, 5, 28, 6, 9, solo=lambda x, y: y < 12)
    for k in range(9):
        x0 = 6 + k * 6
        for j in range(8 if k % 2 == 0 else 6):
            w = max(0, 2 - j // 3)
            a[11 + j, x0 + 2 - w:x0 + 3 + w] = 11 if j < 3 else 12 if j > 5 else 11
    # abajo (fotograma 1)
    elipse(a, 32, 58, 30, 9, 2, solo=lambda x, y: y > 52)
    elipse(a, 32, 59, 28, 6, 9, solo=lambda x, y: y > 52)
    for k in range(8):
        x0 = 9 + k * 6
        for j in range(7 if k % 2 == 0 else 5):
            w = max(0, 2 - j // 3)
            a[52 - j, x0 + 2 - w:x0 + 3 + w] = 11
    borde(a, 1)
    return a


# ---------------------------------------------------------------- marines y bandidos
def bala():
    a = lienzo(16, 32)
    elipse(a, 8, 8, 4, 2, 8); a[7, 6:10] = 9; a[8, 11] = 2
    for i in range(12):                         # fogonazo (fotograma 1)
        ang = i * math.pi / 6
        r = 7 if i % 2 == 0 else 4
        for t in np.linspace(0, r, 12):
            x, y = int(8 + math.cos(ang) * t), int(24 + math.sin(ang) * t)
            if 0 <= x < 16 and 16 <= y < 32:
                a[y, x] = 9
    disco(a, 8, 24, 3, 10, 13, 9)
    return a


def fusil():
    a = lienzo(32, 32)
    for i in range(26):                         # cañón en diagonal
        x, y = 4 + i, 24 - int(i * 0.62)
        a[y, x] = 6; a[y + 1, x] = 5
    for i in range(10):                          # culata de madera
        x, y = 2 + i, 25 - int(i * 0.62)
        a[y:y + 4, x] = 3; a[y + 3, x] = 2; a[y, x] = 4
    a[20:23, 15:17] = 5                          # gatillo
    borde(a, 1)
    return a


def navaja():
    a = lienzo(32, 32)
    for i in range(16):                          # hoja
        x, y = 12 + i, 19 - i
        a[y, x] = 7; a[y + 1, x] = 6
        if i < 14:
            a[y + 2, x] = 5
    for i in range(8):                           # mango
        x, y = 5 + i, 26 - i
        a[y:y + 3, x] = 3; a[y + 2, x] = 2
    a[18:21, 12:14] = 9                           # guarda dorada
    borde(a, 1)
    return a


def saco():
    a = lienzo(32, 32)
    disco(a, 16, 19, 10, 3, 4, 2)
    elipse(a, 16, 9, 4, 3, 3)
    a[11, 12:21] = 14                            # cuerda
    for x, y in ((12, 16), (19, 20), (14, 24)):  # remiendos
        a[y:y + 2, x:x + 3] = 15
    rect(a, 15, 20, 18, 23, 9)                    # moneda asomando
    borde(a, 1)
    return a


def insignia():
    a = lienzo(16, 16)
    disco(a, 8, 8, 7, 12, 13, 11, 1)
    # gaviota blanca
    for x in range(3, 13):
        y = 8 - int(2.2 * math.sin((x - 3) / 10 * math.pi * 2) ** 2) if x != 8 else 8
        a[y, x] = 13
    a[9, 7:10] = 13
    return a


PIEZAS = {
    "puno": (puno, GOMA), "goma": (goma, GOMA), "pie": (pie, GOMA), "cabeza": (cabeza, GOMA),
    "palma": (palma, GOMA), "anillo": (anillo, MAR), "mandibula": (mandibula, MAR),
    "bala": (bala, ARMAS), "fusil": (fusil, ARMAS), "navaja": (navaja, ARMAS),
    "saco": (saco, ARMAS), "insignia": (insignia, ARMAS),
}


def guardar(a, pal, nombre):
    im = Image.fromarray(a, "P")
    im.putpalette([v for c in pal for v in c] + [0] * (768 - 48))
    im.save(os.path.join(DEST, nombre + ".png"))
    with open(os.path.join(DEST, nombre + ".pal"), "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n")
        for c in pal:
            f.write("%d %d %d\n" % c)


def main():
    os.makedirs(DEST, exist_ok=True)
    hechos = {}
    for nombre, (fn, pal) in PIEZAS.items():
        a = fn()
        guardar(a, pal, nombre)
        hechos[nombre] = (a, pal)
    print("Piezas de ataques:", ", ".join(hechos))
    if "--preview" in sys.argv:
        x, img = 4, Image.new("RGB", (900, 280), (40, 40, 48))
        for nombre, (a, pal) in hechos.items():
            im = Image.fromarray(a, "P"); im.putpalette([v for c in pal for v in c] + [0] * 720)
            im = im.convert("RGB").resize((a.shape[1] * 4, a.shape[0] * 4), 0)
            if x + im.width > 900:
                break
            img.paste(im, (x, 4)); x += im.width + 6
        img.save(sys.argv[-1])


if __name__ == "__main__":
    main()
