#!/usr/bin/env python3
"""Arte del BARATIE (Fase 5): el restaurante flotante con forma de pez.

Se dibuja por piezas de 16x16 que se repiten (cubierta, borda, casco) para que quepa en el
tileset, más la cabeza de pez de la proa y la cola de la popa como imágenes grandes.

  cubierta()       tablones de la cubierta (se pisa)
  borda_arriba()   barandilla del lado de arriba (sobre el agua)
  casco()          costado del barco visto desde arriba-sur (2 filas: borda + casco con ojos de buey)
  borda_izq/der()  barandillas de los lados
  escotilla()      trampilla de la bodega
  pasarela()       rampa para subir desde la barca
  cabeza_pez()     proa (64x128): cabeza de pez mirando al oeste
  cola_pez()       popa (64x128): cola de pez
"""
from PIL import Image, ImageDraw

OUT = (44, 28, 20)
MADERA = [(110, 66, 36), (150, 94, 52), (189, 128, 72), (218, 166, 104)]   # oscuro -> claro
CASCO = [(74, 44, 30), (104, 62, 40), (132, 84, 52)]
PEZ = [(24, 64, 80), (46, 112, 132), (78, 160, 176), (150, 208, 212)]      # contorno -> claro
ALETA = [(150, 58, 30), (214, 104, 50), (240, 160, 80)]
BLANCO = (248, 248, 240)
NEGRO = (16, 16, 24)
BOCA = (120, 30, 36)
DORADO = (232, 192, 72)


def _img(w=16, h=16):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def cubierta(variante=0):
    im = _img()
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 15, 15), fill=MADERA[2] + (255,))
    for y in (0, 4, 8, 12):                       # tablones a lo largo del barco
        d.line((0, y + 3, 15, y + 3), fill=MADERA[1] + (255,))
        d.line((0, y, 15, y), fill=MADERA[3] + (255,))
    jx = 5 if variante == 0 else 11               # juntas escalonadas
    for i, y in enumerate((0, 4, 8, 12)):
        x = (jx + 6 * i) % 16
        d.line((x, y + 1, x, y + 2), fill=MADERA[0] + (255,))
    return im


def borda_arriba():
    """Barandilla del lado norte: la cubierta se ve debajo, el agua por encima."""
    im = _img()
    d = ImageDraw.Draw(im)
    d.rectangle((0, 6, 15, 15), fill=MADERA[2] + (255,))
    d.line((0, 13, 15, 13), fill=MADERA[1] + (255,))
    d.rectangle((0, 4, 15, 8), fill=MADERA[1] + (255,))
    d.line((0, 4, 15, 4), fill=MADERA[3] + (255,))
    d.line((0, 3, 15, 3), fill=OUT + (255,))
    d.line((0, 9, 15, 9), fill=MADERA[0] + (255,))
    for x in (3, 11):                              # balaustres
        d.line((x, 5, x, 8), fill=MADERA[0] + (255,))
    return im


def casco(fila):
    """Costado sur. fila 0: barandilla sobre la cubierta; fila 1: casco con ojos de buey."""
    im = _img()
    d = ImageDraw.Draw(im)
    if fila == 0:
        d.rectangle((0, 0, 15, 5), fill=MADERA[2] + (255,))
        d.line((0, 3, 15, 3), fill=MADERA[1] + (255,))
        d.rectangle((0, 6, 15, 10), fill=MADERA[1] + (255,))
        d.line((0, 6, 15, 6), fill=MADERA[3] + (255,))
        for x in (3, 11):
            d.line((x, 7, x, 10), fill=MADERA[0] + (255,))
        d.rectangle((0, 11, 15, 15), fill=CASCO[2] + (255,))
        d.line((0, 11, 15, 11), fill=OUT + (255,))
    else:
        d.rectangle((0, 0, 15, 12), fill=CASCO[1] + (255,))
        d.line((0, 0, 15, 0), fill=CASCO[2] + (255,))
        d.line((0, 6, 15, 6), fill=CASCO[0] + (255,))
        d.ellipse((5, 2, 10, 7), fill=OUT + (255,))                 # ojo de buey
        d.ellipse((6, 3, 9, 6), fill=(150, 200, 230, 255))
        d.point((7, 4), fill=BLANCO + (255,))
        d.rectangle((0, 12, 15, 13), fill=CASCO[0] + (255,))
        d.line((0, 14, 15, 14), fill=OUT + (255,))
    return im


def borda_lado(der):
    im = _img()
    d = ImageDraw.Draw(im)
    x0 = 8 if der else 0
    d.rectangle((0, 0, 15, 15), fill=MADERA[2] + (255,))
    for y in (0, 4, 8, 12):
        d.line((0, y + 3, 15, y + 3), fill=MADERA[1] + (255,))
    if der:
        d.rectangle((10, 0, 13, 15), fill=MADERA[1] + (255,))
        d.line((10, 0, 10, 15), fill=MADERA[3] + (255,))
        d.line((14, 0, 14, 15), fill=OUT + (255,))
        d.rectangle((15, 0, 15, 15), fill=(0, 0, 0, 0))
    else:
        d.rectangle((2, 0, 5, 15), fill=MADERA[1] + (255,))
        d.line((5, 0, 5, 15), fill=MADERA[3] + (255,))
        d.line((1, 0, 1, 15), fill=OUT + (255,))
        d.rectangle((0, 0, 0, 15), fill=(0, 0, 0, 0))
    return im


def esquina(der, abajo):
    """Esquinas de la borda: recortes de borda_arriba / casco con el lado."""
    base = casco(0) if abajo else borda_arriba()
    lado = borda_lado(der)
    im = base.copy()
    m = Image.new("L", (16, 16), 0)
    dm = ImageDraw.Draw(m)
    if der:
        dm.rectangle((8, 0, 15, 15), fill=255)
    else:
        dm.rectangle((0, 0, 7, 15), fill=255)
    if abajo:
        dm.rectangle((0, 11, 15, 15), fill=0)
    else:
        dm.rectangle((0, 0, 15, 3), fill=0)
    im.paste(lado, (0, 0), m)
    if not abajo:
        d = ImageDraw.Draw(im)
        if der:
            d.rectangle((15, 0, 15, 15), fill=(0, 0, 0, 0))
        else:
            d.rectangle((0, 0, 0, 15), fill=(0, 0, 0, 0))
    return im


def escotilla():
    im = cubierta(1)
    d = ImageDraw.Draw(im)
    d.rectangle((2, 2, 13, 13), fill=OUT + (255,))
    d.rectangle((3, 3, 12, 12), fill=MADERA[1] + (255,))
    for x in (5, 8, 11):
        d.line((x, 3, x, 12), fill=MADERA[0] + (255,))
    d.rectangle((6, 6, 9, 9), fill=DORADO + (255,))
    d.point((7, 7), fill=OUT + (255,))
    return im


def pasarela(fila):
    """Rampa de la borda sur por la que se sube desde el agua (2 filas)."""
    im = _img()
    d = ImageDraw.Draw(im)
    d.rectangle((1, 0, 14, 15), fill=MADERA[2] + (255,))
    for y in range(1, 16, 4):
        d.line((1, y, 14, y), fill=MADERA[0] + (255,))
        d.line((1, y + 1, 14, y + 1), fill=MADERA[3] + (255,))
    d.line((0, 0, 0, 15), fill=OUT + (255,))
    d.line((15, 0, 15, 15), fill=OUT + (255,))
    if fila == 1:
        d.line((1, 15, 14, 15), fill=OUT + (255,))
    return im


def cabeza_pez():
    """Proa: cabeza de pez de perfil mirando al oeste (4x8 casillas)."""
    im = _img(64, 128)
    d = ImageDraw.Draw(im)
    # aleta de arriba
    d.polygon([(30, 14), (52, 6), (62, 30), (40, 34)], fill=ALETA[1] + (255,), outline=OUT + (255,))
    for x in (40, 47, 54):
        d.line((x, 12, x - 4, 30), fill=ALETA[0] + (255,))
    # cabeza
    d.ellipse((4, 24, 120, 112), fill=PEZ[2] + (255,), outline=PEZ[0] + (255,))
    d.ellipse((14, 74, 100, 110), fill=PEZ[3] + (255,))                     # vientre claro
    d.ellipse((10, 28, 110, 70), fill=None, outline=PEZ[1] + (255,))
    d.arc((40, 34, 90, 104), 120, 240, fill=PEZ[0] + (255,), width=2)        # agalla
    d.arc((46, 38, 96, 100), 120, 240, fill=PEZ[1] + (255,), width=1)
    # boca abierta
    d.polygon([(2, 62), (22, 70), (2, 82)], fill=BOCA + (255,), outline=OUT + (255,))
    d.line((6, 66, 6, 78), fill=BLANCO + (255,))
    # ojo
    d.ellipse((18, 40, 34, 56), fill=BLANCO + (255,), outline=OUT + (255,))
    d.ellipse((22, 44, 30, 53), fill=NEGRO + (255,))
    d.point((24, 45), fill=BLANCO + (255,))
    # aleta de abajo
    d.polygon([(34, 104), (56, 108), (46, 124), (28, 118)], fill=ALETA[1] + (255,), outline=OUT + (255,))
    im = im.crop((0, 0, 64, 128))
    # lo que queda a la derecha lo tapa el casco
    return im


def cola_pez():
    """Popa: cola de pez abierta (4x8 casillas)."""
    im = _img(64, 128)
    d = ImageDraw.Draw(im)
    d.polygon([(0, 44), (18, 50), (18, 78), (0, 84)], fill=PEZ[2] + (255,), outline=PEZ[0] + (255,))
    for (ys, ye) in (((6, 40), (52, 58)), ((122, 88), (76, 70))):
        pass
    d.polygon([(14, 52), (60, 4), (50, 50), (40, 64), (50, 78), (60, 124), (14, 76)],
              fill=PEZ[2] + (255,), outline=PEZ[0] + (255,))
    for k in range(5):                             # radios de la aleta
        d.line((18, 58 + k * 3, 54 - k * 2, 10 + k * 8), fill=PEZ[1] + (255,))
        d.line((18, 70 - k * 3, 54 - k * 2, 118 - k * 8), fill=PEZ[1] + (255,))
    d.line((16, 52, 16, 76), fill=PEZ[0] + (255,))
    d.polygon([(30, 60), (44, 64), (30, 68)], fill=PEZ[3] + (255,))
    return im


def aleta_lado(arriba):
    """Aletas del costado (las alas del Baratie), 2x1 casillas."""
    im = _img(32, 16)
    d = ImageDraw.Draw(im)
    if arriba:
        d.polygon([(2, 15), (16, 2), (30, 15)], fill=ALETA[1] + (255,), outline=OUT + (255,))
        d.line((16, 4, 16, 14), fill=ALETA[0] + (255,))
    else:
        d.polygon([(2, 0), (16, 13), (30, 0)], fill=ALETA[1] + (255,), outline=OUT + (255,))
        d.line((16, 1, 16, 11), fill=ALETA[0] + (255,))
    return im


if __name__ == "__main__":
    import sys
    hoja = Image.new("RGBA", (256, 160), (60, 110, 200, 255))
    piezas = [cubierta(0), cubierta(1), borda_arriba(), casco(0), casco(1), borda_lado(0), borda_lado(1),
              esquina(0, 0), esquina(1, 0), esquina(0, 1), esquina(1, 1), escotilla(), pasarela(0), pasarela(1)]
    for i, p in enumerate(piezas):
        hoja.alpha_composite(p, (i % 16 * 16, i // 16 * 16))
    hoja.alpha_composite(cabeza_pez(), (0, 32))
    hoja.alpha_composite(cola_pez(), (80, 32))
    hoja.alpha_composite(aleta_lado(1), (160, 32))
    hoja.alpha_composite(aleta_lado(0), (160, 56))
    hoja.resize((768, 480), Image.NEAREST).save(sys.argv[1])
