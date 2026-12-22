"""Piezas dibujadas a mano para Shells Town y la Isla de Alvida (estilo Esmeralda).

- cartel(texto, fondo, letras): letrero de 48x16 (MARINE, FOOD FOOD...).
- emblema_marine(): gaviota azul de la Marina (16x16) para la fachada de la base.
- muro(): bloque de muro de piedra del recinto de la base.
- poste(): el poste de madera del patio donde atan a ZORO (16x32).
- cornisa(img_pared): fila superior de un edificio a partir de una fila de pared.
"""
from PIL import Image
import arte_foosha as A

OUT = A.OUT
AZUL_L, AZUL_M, AZUL_D = (99, 148, 222), (49, 90, 180), (33, 57, 123)
PIEDRA_L, PIEDRA_M, PIEDRA_D = (206, 206, 197), (164, 164, 156), (106, 106, 106)

FONT = dict(A.FONT)
FONT.update({
    "M": ["101", "111", "111", "101", "101"], "I": ["111", "010", "010", "010", "111"],
    "N": ["101", "111", "111", "111", "101"], "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"], "O": ["010", "101", "101", "101", "010"],
    "D": ["110", "101", "101", "101", "110"], "H": ["101", "101", "111", "101", "101"],
    "L": ["100", "100", "100", "100", "111"], "C": ["011", "100", "100", "100", "011"],
    "W": ["101", "101", "111", "111", "101"], "U": ["101", "101", "101", "101", "111"],
    "G": ["011", "100", "101", "101", "011"], "V": ["101", "101", "101", "101", "010"],
    "1": ["010", "110", "010", "010", "111"], "5": ["111", "100", "110", "001", "110"],
    "3": ["110", "001", "010", "001", "110"],
})


def _img(w=16, h=16):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


def texto(img, x, y, s, col):
    px = img.load()
    for ch in s:
        for j, row in enumerate(FONT[ch]):
            for i, b in enumerate(row):
                if b == "1":
                    px[x + i, y + j] = col + (255,)
        x += 4 if ch != " " else 3


def ancho(s):
    return sum(4 if c != " " else 3 for c in s) - 1


def cartel(s, fondo=(150, 92, 52), luz=(189, 123, 74), letras=(255, 239, 173), w=48):
    img = _img(w, 16)
    px = img.load()
    for y in range(2, 14):
        for x in range(1, w - 1):
            edge = y in (2, 13) or x in (1, w - 2)
            px[x, y] = (OUT if edge else (fondo if y != 3 else luz)) + (255,)
    for x in (1, w - 2):
        for y in (2, 13):
            px[x, y] = (0, 0, 0, 0)
    texto(img, (w - ancho(s)) // 2, 5, s, letras)
    return img


def cartel_marine():
    return cartel("MARINE", fondo=AZUL_M, luz=AZUL_L, letras=(255, 255, 255))


def emblema_marine():
    """Gaviota de la Marina sobre un escudo blanco."""
    img = _img()
    px = img.load()
    for y in range(1, 15):
        for x in range(2, 14):
            d = abs(x - 7.5)
            if y < 11 or d < 6 - (y - 10) * 1.4:
                edge = x in (2, 13) or y == 1 or (y >= 11 and d >= 6 - (y - 10) * 1.4 - 1.2)
                px[x, y] = (AZUL_D if edge else (255, 255, 255)) + (255,)
    # gaviota (alas en "M" abierta)
    for (x, y) in ((4, 6), (5, 5), (6, 5), (7, 6), (8, 6), (9, 5), (10, 5), (11, 6),
                   (5, 6), (10, 6), (7, 7), (8, 7), (7, 8), (8, 8)):
        px[x, y] = AZUL_M + (255,)
    for x in range(5, 11):
        px[x, 10] = AZUL_L + (255,)
    return img


def muro():
    """Muro de piedra (vista cenital, bloque macizo)."""
    img = _img()
    px = img.load()
    for y in range(16):
        for x in range(16):
            c = PIEDRA_M
            if y in (0, 1):
                c = PIEDRA_L
            elif y in (7, 15) or (y < 7 and x in (4, 12)) or (y > 7 and x in (0, 8)):
                c = PIEDRA_D
            px[x, y] = c + (255,)
    return img


def poste():
    """Poste de madera en cruz clavado en el patio (16x32)."""
    img = _img(16, 32)
    px = img.load()
    for y in range(4, 30):
        for x in range(6, 10):
            c = OUT if x in (6, 9) or y in (4, 29) else (A.WOOD_L if x == 7 else A.WOOD_M)
            px[x, y] = c + (255,)
    for y in range(9, 13):
        for x in range(1, 15):
            if 6 <= x <= 9 and 9 < y < 12:
                continue
            c = OUT if x in (1, 14) or y in (9, 12) else (A.WOOD_L if y == 10 else A.WOOD_M)
            px[x, y] = c + (255,)
    for x in range(5, 11):                     # base clavada en la tierra
        px[x, 30] = A.WOOD_D + (255,)
    return img


def cornisa(fila):
    """Remate del tejado: oscurece la mitad de arriba de una fila de pared y dibuja el borde."""
    img = fila.copy()
    px = img.load()
    for y in range(0, 7):
        for x in range(img.size[0]):
            px[x, y] = ((82, 99, 140) if y not in (0, 6) else OUT) + (255,)
    for x in range(img.size[0]):
        px[x, 1] = (148, 164, 206, 255)
    return img
