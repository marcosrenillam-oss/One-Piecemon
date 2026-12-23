#!/usr/bin/env python3
"""Arte de la Fase 7: Loguetown y la entrada a la Grand Line.

  cadalso()        el patíbulo de la plaza donde ejecutaron a GOLD ROGER (64x80)
  faro()           faro de rayas blancas y rojas con la luz encendida (32x64)
  roca_roja(...)   la RED LINE: roca roja (interior, borde oeste, bordes del canal)
"""
from PIL import Image, ImageDraw

OUT = (40, 24, 16)
MAD = [(92, 56, 30), (132, 84, 46), (176, 120, 70), (210, 160, 104)]
ROJA = [(92, 22, 22), (140, 38, 32), (184, 64, 48), (222, 110, 80)]
ESPUMA = (220, 236, 255)
BLANCO, ROJO, AMARILLO = (244, 244, 236), (200, 40, 40), (255, 232, 96)


def _img(w=16, h=16):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def cadalso():
    im = _img(64, 80)
    d = ImageDraw.Draw(im)
    # patas bajo la tarima
    for x in (6, 28, 52):
        d.rectangle((x, 56, x + 5, 78), fill=MAD[0] + (255,), outline=OUT + (255,))
    for (x0, x1) in ((8, 30), (30, 54)):                     # cruces de refuerzo
        d.line((x0, 58, x1, 76), fill=MAD[1] + (255,), width=2)
        d.line((x0, 76, x1, 58), fill=MAD[1] + (255,), width=2)
    # tarima
    d.rectangle((2, 40, 61, 50), fill=MAD[2] + (255,), outline=OUT + (255,))
    for y in (43, 47):
        d.line((3, y, 60, y), fill=MAD[1] + (255,))
    d.rectangle((2, 50, 61, 57), fill=MAD[1] + (255,), outline=OUT + (255,))
    # escalera al frente
    d.rectangle((24, 57, 39, 79), fill=MAD[2] + (255,), outline=OUT + (255,))
    for y in range(60, 79, 4):
        d.line((25, y, 38, y), fill=MAD[0] + (255,))
        d.line((25, y + 1, 38, y + 1), fill=MAD[3] + (255,))
    # postes y travesaño
    for x in (8, 50):
        d.rectangle((x, 4, x + 5, 42), fill=MAD[1] + (255,), outline=OUT + (255,))
        d.line((x + 1, 5, x + 1, 41), fill=MAD[3] + (255,))
    d.rectangle((4, 2, 59, 8), fill=MAD[1] + (255,), outline=OUT + (255,))
    d.line((5, 3, 58, 3), fill=MAD[3] + (255,))
    for x in (14, 44):                                       # escuadras
        d.line((x, 9, x + (6 if x < 30 else -6), 15), fill=MAD[0] + (255,), width=2)
    return im


def faro():
    im = _img(32, 64)
    d = ImageDraw.Draw(im)
    d.ellipse((4, 0, 27, 22), fill=AMARILLO + (110,))        # resplandor
    d.polygon([(10, 6), (21, 6), (19, 2), (12, 2)], fill=ROJO + (255,), outline=OUT + (255,))
    d.rectangle((10, 7, 21, 14), fill=AMARILLO + (255,), outline=OUT + (255,))
    d.line((15, 8, 15, 13), fill=(255, 255, 200, 255))
    d.rectangle((8, 14, 23, 16), fill=(60, 60, 70, 255))
    for i, y in enumerate(range(17, 60, 7)):
        w = 6 + i // 2
        d.rectangle((16 - w, y, 15 + w, y + 6), fill=(BLANCO if i % 2 == 0 else ROJO) + (255,))
    d.line((16 - 6, 17, 16 - 9, 62), fill=OUT + (255,))
    d.line((15 + 6, 17, 15 + 9, 62), fill=OUT + (255,))
    d.rectangle((13, 52, 18, 61), fill=(70, 50, 40, 255), outline=OUT + (255,))
    d.rectangle((5, 61, 26, 63), fill=(110, 110, 120, 255))
    return im


def roca_roja(tipo="dentro", x=0, y=0):
    """tipo: dentro | oeste (cara al mar del East Blue) | norte / sur (paredes del canal)."""
    im = _img()
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 15, 15), fill=ROJA[2] + (255,))
    # vetas horizontales (estratos) desplazadas según la casilla
    k = (x * 5 + y * 3) % 16
    for yy in (3, 9, 14):
        d.line((0, yy, 15, yy), fill=ROJA[1] + (255,))
        d.line((k % 16, yy - 1, (k + 5) % 16, yy - 1), fill=ROJA[3] + (255,))
    d.line(((k + 8) % 16, 4, (k + 9) % 16, 8), fill=ROJA[0] + (255,))
    if tipo == "oeste":
        d.rectangle((0, 0, 3, 15), fill=ROJA[0] + (255,))
        d.line((4, 0, 4, 15), fill=ROJA[1] + (255,))
        d.rectangle((0, 0, 1, 15), fill=(0, 0, 0, 0))
        for yy in range(0, 16, 4):
            d.point((1, yy + 1), fill=ESPUMA + (255,))
            d.point((0, yy + 2), fill=ESPUMA + (255,))
    elif tipo == "norte":                                   # pared de encima del canal
        d.rectangle((0, 11, 15, 15), fill=ROJA[0] + (255,))
        d.line((0, 10, 15, 10), fill=ROJA[3] + (255,))
        d.rectangle((0, 15, 15, 15), fill=(0, 0, 0, 0))
    elif tipo == "sur":                                     # pared de debajo del canal
        d.rectangle((0, 0, 15, 2), fill=ROJA[3] + (255,))
        d.line((0, 0, 15, 0), fill=ESPUMA + (255,))
    return im
