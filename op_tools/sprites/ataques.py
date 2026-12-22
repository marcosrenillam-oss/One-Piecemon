#!/usr/bin/env python3
"""Piezas de las animaciones de ataque propias (One Piece).

Genera graphics/battle_anims/sprites/onepiece/<pieza>.png + .pal:
  puno (32x32)       puño de goma de Luffy
  goma (16x16)       tramo de brazo/pierna/cuello (banda que el juego gira y repite)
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
  botella (32x32)    botella de ron del pirata borracho (Botellazo, Trago de ron)
  periodico (32x32)  periódico doblado de la gaviota mensajera (Periodicazo)

Uso: python3 op_tools/sprites/ataques.py [--preview salida.png]
"""
import math, os, sys
import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DEST = os.path.join(RAIZ, "graphics/battle_anims/sprites/onepiece")

TRANSP = (115, 197, 164)
GOMA = [TRANSP, (112, 56, 40), (205, 131, 115), (240, 176, 144), (255, 222, 197), (255, 250, 240),
        (172, 120, 40), (230, 184, 74), (255, 230, 130), (200, 40, 40), (16, 16, 16),
        (120, 78, 44), (176, 126, 80), (238, 64, 56), (150, 30, 30), (60, 30, 24)]
# la del Señor de la Costa: 1 contorno, 2-5 cuerpo, 6-7 vientre, 8-10 aletas,
# 11 boca, 12 lengua, 13 dientes, 14 ojo, 15 agua
MAR = [TRANSP, (20, 40, 44), (156, 196, 172), (104, 150, 132), (70, 110, 102), (42, 72, 72),
       (236, 228, 196), (196, 184, 148), (128, 176, 176), (84, 132, 140), (52, 88, 100),
       (88, 16, 32), (224, 104, 112), (248, 248, 240), (248, 216, 56), (88, 160, 224)]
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


# ---------------------------------------------------------------- estilo de GBA
# Ronda 4: las piezas se dibujan como los sprites de ataque de Pokémon: formas
# redondeadas, luz desde arriba a la izquierda en 3 tonos, contorno oscuro de color
# (no negro) y líneas interiores del tono de sombra entre dedos, uñas, etc.

def forma(w, h, partes):
    """partes: lista de (máscara(x, y) -> bool, nivel_z). Devuelve índice de la parte
    visible por píxel (la de mayor z) o -1."""
    a = np.full((h, w), -1, np.int16)
    z = np.full((h, w), -9.0)
    for k, (m, zz) in enumerate(partes):
        for y in range(h):
            for x in range(w):
                if m(x + 0.5, y + 0.5) and zz >= z[y, x]:
                    a[y, x] = k; z[y, x] = zz
    return a


def ovalo(cx, cy, rx, ry, ang=0.0):
    c, s_ = math.cos(ang), math.sin(ang)
    def m(x, y):
        dx, dy = x - cx, y - cy
        u, v = (dx * c + dy * s_) / rx, (-dx * s_ + dy * c) / ry
        return u * u + v * v <= 1
    m.centro = (cx, cy, rx, ry, ang)
    return m


def sombrear(ids, partes_ov, tonos):
    """Sombreado esférico por parte (luz arriba-izquierda). tonos: (luz, medio, sombra)."""
    h, w = ids.shape
    a = np.zeros((h, w), np.uint8)
    for y in range(h):
        for x in range(w):
            k = ids[y, x]
            if k < 0:
                continue
            cx, cy, rx, ry, ang = partes_ov[k].centro
            c, s_ = math.cos(ang), math.sin(ang)
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            u, v = (dx * c + dy * s_) / rx, (-dx * s_ + dy * c) / ry
            gx, gy = u * c - v * s_, u * s_ + v * c          # vuelve a ejes de pantalla
            l = -gx * 0.62 - gy * 0.78
            a[y, x] = tonos[0] if l > 0.30 else tonos[2] if l < -0.38 else tonos[1]
    return a


def perfilar(a, ids, exterior, interior):
    """Contorno exterior y líneas entre partes distintas (la de detrás se marca)."""
    h, w = a.shape
    b = a.copy()
    for y in range(h):
        for x in range(w):
            if ids[y, x] < 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    X, Y = x + dx, y + dy
                    if 0 <= X < w and 0 <= Y < h and ids[Y, X] >= 0:
                        b[y, x] = exterior
                        break
            else:
                for dx, dy in ((1, 0), (0, 1)):
                    X, Y = x + dx, y + dy
                    if X < w and Y < h and ids[Y, X] >= 0 and ids[Y, X] != ids[y, x]:
                        b[y, x] = interior
                        break
    a[:] = b


PIEL = (4, 3, 2)          # luz, medio, sombra en GOMA


# ---------------------------------------------------------------- Luffy
def puno():
    """Puño cerrado apuntando a la derecha (los nudillos delante), con muñeca a la izquierda."""
    p = [ovalo(6, 16, 5, 4.2), ovalo(14, 16, 8, 8)]
    for k, y in enumerate((9.5, 13.8, 18.1, 22.2)):            # cuatro dedos doblados
        p.append(ovalo(22, y, 5.2, 2.6 if k in (0, 3) else 2.8))
    p.append(ovalo(17, 22.5, 6.5, 2.6, ang=-0.15))              # pulgar cruzado delante
    zs = [0, 1, 2, 2.1, 2.2, 2.3, 3]
    ids = forma(32, 32, list(zip(p, zs)))
    a = sombrear(ids, p, PIEL)
    perfilar(a, ids, 1, 2)
    for y in (10, 14, 18, 22):                                   # brillo en los nudillos
        a[y - 1, 24:26] = 5
    return a


def goma():
    """Tramo de brazo estirado (16x16): banda horizontal de 8 px que el juego gira hacia
    donde apunta el brazo. Sin bordes en los extremos para que los tramos se fundan."""
    a = lienzo(16, 16)
    for x in range(16):
        a[4, x] = 1; a[5, x] = 4; a[6, x] = 4; a[7, x] = 3; a[8, x] = 3; a[9, x] = 3
        a[10, x] = 2; a[11, x] = 1
    a[5, ::5] = 5                                              # brillos sueltos
    return a


def pie():
    """Pie con sandalia de perfil, los dedos a la derecha."""
    p = [ovalo(7, 13, 5, 5), ovalo(16, 16, 11, 5.5)]
    for k, x in enumerate((24.5, 27, 29)):
        p.append(ovalo(x, 15 + k * 0.6, 2.2, 2.4))
    zs = [0, 1, 2, 2.1, 2.2]
    ids = forma(32, 32, list(zip(p, zs)))
    a = sombrear(ids, p, PIEL)
    perfilar(a, ids, 1, 2)
    rect(a, 3, 21, 30, 24, 11); a[23, 3:30] = 15; a[21, 3:30] = 12   # suela
    a[20, 4] = a[20, 29] = 1
    for x in (12, 19):                                          # tiras de la sandalia
        a[13:21, x] = 11; a[13:21, x + 1] = 12
    return a


def cabeza():
    """Cabeza de Luffy con el sombrero de paja (Campana Goma)."""
    p = [ovalo(16, 19, 9, 9.5)]
    ids = forma(32, 32, list(zip(p, [0])))
    a = sombrear(ids, p, PIEL)
    perfilar(a, ids, 1, 2)
    # pelo negro asomando y flequillo
    elipse(a, 16, 13, 10, 4.5, 10)
    for x in (9, 12, 15, 18, 21):
        a[16, x:x + 2] = 10; a[17, x] = 10
    # sombrero: ala, copa y cinta roja
    elipse(a, 16, 11, 15, 3.6, 7)
    elipse(a, 16, 10.4, 13, 2.2, 8)
    elipse(a, 16, 7, 7.5, 5, 7, solo=lambda x, y: y < 10)
    elipse(a, 14, 5.5, 4, 2, 8, solo=lambda x, y: y < 10)
    rect(a, 9, 8, 24, 10, 9)
    a[9, 20:24] = 14
    for x in range(1, 31):                                      # contorno del sombrero
        for y in range(1, 31):
            if a[y, x] in (7, 8, 9, 14, 10) and 0 in (a[y - 1, x], a[y + 1, x], a[y, x - 1], a[y, x + 1]):
                a[y, x] = 6
    # cara: ojos, cicatriz y sonrisa enorme
    rect(a, 12, 18, 14, 21, 10); rect(a, 19, 18, 21, 21, 10)
    a[18, 13] = 5; a[18, 20] = 5
    elipse(a, 16, 24, 5, 2.4, 1, solo=lambda x, y: y >= 23)
    a[24, 12:21] = 5
    a[22, 11] = a[22, 21] = 1
    a[21:23, 12] = 2
    return a


def palma():
    """Palma abierta empujando a la derecha (Bazooka Goma): dedos juntos y pulgar arriba."""
    p = [ovalo(6, 17, 5, 4.2), ovalo(14, 17, 7.5, 7.5)]
    for k, y in enumerate((12, 15.5, 19, 22.2)):
        p.append(ovalo(22 + (k in (1, 2)) * 1.5, y, 7 if k in (1, 2) else 5.8, 1.9))
    p.append(ovalo(15, 8.5, 2.2, 5, ang=0.5))                   # pulgar
    zs = [0, 1, 2, 2.1, 2.2, 2.3, 1.5]
    ids = forma(32, 32, list(zip(p, zs)))
    a = sombrear(ids, p, PIEL)
    perfilar(a, ids, 1, 2)
    for y, x in ((12, 27), (15, 29), (19, 29), (22, 26)):        # uñas
        a[y, x] = 5
    return a


# ---------------------------------------------------------------- rey marino
# Usa la misma paleta que el Señor de la Costa (op_tools/sprites/rey_marino.py) para
# que el anillo y las mandíbulas sean de verdad trozos de su cuerpo.
def anillo():
    """Media vuelta del cuerpo del rey marino por delante del objetivo (64x32): tubo con
    vientre claro abajo y púas en el lomo."""
    a = lienzo(64, 32)
    cx, cy, R, r = 32, -5, 31, 10.5
    for y in range(32):
        for x in range(64):
            dx, dy = (x + 0.5 - cx) / 1.0, (y + 0.5 - cy) * 1.9
            d = math.hypot(dx, dy)
            t = (d - (R - r)) / (2 * r)          # 0 dentro .. 1 fuera
            if 0 <= t <= 1 and y + 0.5 > cy:
                s_ = 2 * t - 1
                l = -s_ * 0.8 + 0.2
                c = 2 if l > 0.75 else 3 if l > 0.3 else 4 if l > -0.3 else 5
                if t > 0.72:                     # vientre
                    c = 6 if (int(math.atan2(dy, dx) * 40) % 3) else 7
                a[y, x] = c
    for k in range(5):                           # púas del lomo (por dentro del arco)
        ang = math.pi * (0.2 + 0.15 * k)
        bx, by = cx + (R - r) * math.cos(ang), cy + (R - r) * math.sin(ang) / 1.9
        for j in range(4):
            px_, py_ = int(bx - math.cos(ang) * j), int(by - math.sin(ang) * j / 1.9 - j * 0.3)
            if 0 <= py_ < 32 and 0 <= px_ < 64 and a[py_, px_] == 0:
                a[py_, px_] = 9 if j < 3 else 10
    borde(a, 1)
    return a


def mandibula():
    """Dos fotogramas 64x32: mandíbula de arriba (dientes hacia abajo) y de abajo."""
    a = lienzo(64, 64)
    for y in range(32):
        for x in range(64):
            u, v = (x + 0.5 - 32) / 31, (y + 0.5 - 4) / 12
            if u * u + v * v <= 1 and y < 13:
                l = -u * 0.4 - v * 0.9
                a[y, x] = 2 if l > 0.55 else 3 if l > 0.1 else 4 if l > -0.4 else 5
    a[11:14, 3:61] = 11                          # encía
    for k in range(10):                          # colmillos hacia abajo
        x0, n = 6 + k * 5.5, (7 if k % 2 == 0 else 5)
        for j in range(n):
            w = max(0, 2 - (j * 3) // n)
            xs = int(x0)
            a[13 + j, xs - w + 1:xs + w + 2] = 13
            a[13 + j, xs + w + 1] = 13 if w == 0 else 7
    for y in range(32, 64):
        for x in range(64):
            u, v = (x + 0.5 - 32) / 29, (y + 0.5 - 59) / 11
            if u * u + v * v <= 1 and y > 51:
                a[y, x] = 6 if v > 0.3 else 3 if v > -0.2 else 4
    a[50:53, 5:59] = 11; a[51, 14:50] = 12       # encía y lengua
    for k in range(9):
        x0, n = 9 + k * 5.5, (6 if k % 2 == 0 else 4)
        for j in range(n):
            w = max(0, 2 - (j * 3) // n)
            xs = int(x0)
            a[50 - j, xs - w + 1:xs + w + 2] = 13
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


def botella():
    a = lienzo(32, 32)
    # cuerpo de cristal oscuro, cuello y corcho, inclinada
    for y in range(12, 28):
        for x in range(10, 22):
            if ((x - 16) / 6) ** 2 + ((y - 20) / 9) ** 2 <= 1:
                a[y, x] = 3 if x > 13 else 4
    rect(a, 14, 6, 18, 13, 3)
    rect(a, 14, 3, 18, 6, 15)
    a[3:6, 14] = 4
    rect(a, 12, 18, 20, 23, 10)                  # etiqueta
    a[20, 13:19] = 2
    a[13:26, 12] = 10                            # brillo del cristal
    a[7:12, 14] = 10
    borde(a, 1)
    return a


def periodico():
    a = lienzo(32, 32)
    rect(a, 6, 9, 26, 24, 7)                     # hoja doblada
    rect(a, 6, 9, 26, 11, 13)
    for y in range(13, 23, 2):                   # columnas de texto
        a[y, 8:15] = 5
        a[y, 17:24] = 5
    rect(a, 8, 12, 15, 16, 6)                    # foto
    a[13:15, 10:13] = 1
    a[9:24, 16] = 6                              # pliegue
    borde(a, 1)
    return a


PIEZAS = {
    "puno": (puno, GOMA), "goma": (goma, GOMA), "pie": (pie, GOMA), "cabeza": (cabeza, GOMA),
    "palma": (palma, GOMA), "anillo": (anillo, MAR), "mandibula": (mandibula, MAR),
    "bala": (bala, ARMAS), "fusil": (fusil, ARMAS), "navaja": (navaja, ARMAS),
    "saco": (saco, ARMAS), "insignia": (insignia, ARMAS),
    "botella": (botella, ARMAS), "periodico": (periodico, ARMAS),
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
