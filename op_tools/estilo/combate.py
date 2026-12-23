"""Pantallas de combate de las dos propuestas (240x160, como la GBA)."""
import sys
import numpy as np
from PIL import Image, ImageDraw
import base as B
import escena
sys.path.insert(0, B.R + "/op_tools/sprites")
import efectos_luffy as EF

OSC = (40, 28, 24)


def sombra(im, cx, cy, rx, ry, a=0.45):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=int(255 * a))
    im.paste(Image.new("RGB", im.size, (60, 36, 24)), (0, 0), m)


def efecto(nombre, alto):
    import numpy as np
    A = np.array(Image.open(EF.LAMINA).convert("RGB"))
    caja, _, _, fondo = EF.EFECTOS[nombre]
    fig = EF.recorta(A, caja, fondo)
    if fig.mode != "RGBA":
        fig = fig.convert("RGBA")
    return B.L.escalar(fig, alto / fig.height)


MINI = {"P": ["110", "101", "110", "100", "100"], "S": ["011", "100", "010", "001", "110"]}


def mini(im, x, y, txt, col=(255, 255, 255)):
    px = im.load()
    for ch in txt:
        for j, fila in enumerate(MINI[ch]):
            for i, v in enumerate(fila):
                if v == "1":
                    px[x + i, y + j] = col
        x += 4


def brazo(im, x0, y0, x1, y1):
    """Brazo de goma estirado (piel con contorno), de LUFFY al rival."""
    d = ImageDraw.Draw(im)
    d.line((x0, y0, x1, y1), fill=OSC, width=6)
    d.line((x0, y0, x1, y1), fill=(244, 188, 140), width=4)
    d.line((x0, y0 - 1, x1, y1 - 1), fill=(255, 220, 184), width=1)


def barra(d, x, y, w, frac, colb=(72, 200, 88), fondo=(56, 64, 64)):
    d.rectangle((x, y, x + w, y + 3), fill=fondo)
    d.rectangle((x + 1, y + 1, x + 1 + int((w - 2) * frac), y + 2), fill=colb)
    d.line((x + 1, y + 1, x + 1 + int((w - 2) * frac), y + 1), fill=(160, 240, 160))


# ---------------- OPCIÓN A: Esmeralda pirata mejorado ----------------
def panel_madera(d, x0, y0, x1, y1):
    d.rounded_rectangle((x0, y0, x1, y1), radius=3, fill=(120, 72, 40), outline=OSC)
    d.rounded_rectangle((x0 + 2, y0 + 2, x1 - 2, y1 - 2), radius=2, fill=(248, 236, 204), outline=(176, 120, 64))


def opcion_a():
    im = escena.puerto(H=112, horiz=46, suelo=66)
    full = Image.new("RGB", (240, 160)); full.paste(im, (0, 0)); im = full
    sombra(im, 178, 78, 30, 6)
    sombra(im, 72, 110, 40, 7)
    hig = B.poke("higuma", "frente"); B.pega(im, hig, 146, 14)
    luf = B.poke("luffy", "espalda"); B.pega(im, luf, 40, 48)
    d = ImageDraw.Draw(im)
    # rival
    panel_madera(d, 6, 8, 112, 36)
    B.texto(im, 12, 9, "HIGUMA"); B.texto(im, 84, 9, "Nv.9")
    d.rectangle((14, 25, 25, 31), fill=(200, 64, 48)); mini(im, 16, 26, "PS")
    barra(d, 28, 26, 76, 0.62)
    # jugador
    panel_madera(d, 126, 70, 234, 108)
    B.texto(im, 132, 71, "LUFFY"); B.texto(im, 204, 71, "Nv.7")
    d.rectangle((134, 87, 145, 93), fill=(200, 64, 48)); mini(im, 136, 88, "PS")
    barra(d, 148, 88, 78, 0.9)
    B.texto(im, 180, 92, "41/45")
    d.rectangle((134, 104, 226, 105), fill=(80, 160, 232))
    # caja de texto de madera (la de ahora, mejorada)
    d.rectangle((0, 112, 239, 159), fill=(92, 52, 28))
    d.rectangle((2, 114, 237, 157), fill=(152, 96, 52), outline=OSC)
    for x in range(6, 236, 12):
        d.line((x, 115, x + 4, 115), fill=(184, 124, 72))
    d.rounded_rectangle((7, 119, 232, 152), radius=3, fill=(248, 236, 204), outline=OSC)
    B.texto(im, 14, 120, "¡LUFFY usa GOMA GOMA")
    B.texto(im, 14, 135, "PISTOL!")
    # puño estirado (efecto de la lámina)
    brazo(im, 96, 90, 160, 44)
    f = efecto("estrella", 26)
    B.pega(im, f, 152, 30)
    return B.gba(im)


# ---------------- OPCIÓN B: el estilo de tus láminas ----------------
TEAL = (22, 74, 80)
TEAL_C = (40, 112, 116)
CREMA = (246, 242, 226)


def panel_teal(d, x0, y0, x1, y1):
    d.rounded_rectangle((x0, y0, x1, y1), radius=3, fill=TEAL, outline=(12, 40, 44))
    d.rounded_rectangle((x0 + 2, y0 + 2, x1 - 2, y1 - 2), radius=2, fill=CREMA)


def etiqueta_ps(d, x, y):
    d.rounded_rectangle((x, y, x + 12, y + 6), radius=1, fill=(40, 150, 72))
    mini(d._image, x + 3, y + 1, "PS")


def opcion_b():
    im = escena.puerto(H=160, horiz=40, suelo=62, luz="dia", semilla=5)
    sombra(im, 186, 105, 28, 5)
    hig = B.lamina("higuma_completo", (268, 156, 545, 446), 78)
    B.pega(im, hig, 186 - hig.width // 2, 105 - hig.height + 2)
    # Luffy de espaldas, grande y cortado por abajo, como en tus escenas de combate
    import luffy_combate_usuario as LC
    A = np.array(Image.open(B.REF + "luffy_formas_combate.webp").convert("RGB")).astype(int)
    luf = LC.corta(A, (15, 96, 205, 187))
    luf = B.L.escalar(luf, 96 / luf.height)
    brazo(im, 80, 104, 150, 70)
    f = efecto("fuego", 22)
    B.pega(im, f, 120, 58)
    s = efecto("estrella", 30)
    B.pega(im, s, 160, 52)
    B.pega(im, luf, -8, 52)
    d = ImageDraw.Draw(im)
    # rival
    panel_teal(d, 4, 4, 108, 28)
    B.texto(im, 9, 4, "Higuma"); B.texto(im, 82, 4, "Nv.9")
    etiqueta_ps(d, 9, 19); barra(d, 23, 20, 80, 0.62)
    # jugador
    panel_teal(d, 130, 98, 236, 130)
    B.texto(im, 135, 98, "Luffy"); B.texto(im, 208, 98, "Nv.7")
    etiqueta_ps(d, 135, 113); barra(d, 149, 114, 82, 0.9)
    B.texto(im, 192, 115, "41/45")
    # caja de texto oscura
    d.rounded_rectangle((2, 132, 237, 158), radius=3, fill=(18, 44, 50), outline=(150, 190, 186))
    d.rounded_rectangle((4, 134, 235, 156), radius=2, outline=(52, 96, 100))
    B.texto(im, 10, 137, "¡Luffy usa Goma Goma Pistol!", color=(255, 255, 255), sombra=(70, 90, 96))
    return B.gba(im)


if __name__ == "__main__":
    a, b = opcion_a(), opcion_b()
    im = Image.new("RGB", (480, 160)); im.paste(a, (0, 0)); im.paste(b, (240, 0))
    im.resize((1440, 480), Image.NEAREST).save("/tmp/combate_maqueta.png")
