"""Tres opciones de estilo hechas SOLO con gráficos oficiales de Pokémon + los sprites del usuario.

No va en la ROM: son maquetas para elegir.
- Escenarios, cajas de texto, marcadores de PS y letra: capturas oficiales de
  HeartGold/SoulSilver y Negro 2/Blanco 2 (serebii.net, en PNG sin pérdida)
  y la letra oficial de HGSS (pret/pokeheartgold, files/graphic/font).
- Personajes: recortados de las láminas del usuario (op_tools/sprites/referencias),
  a su tamaño de dibujo, sin redibujar nada.
Uso: python3 op_tools/estilo/oficial.py  (necesita las capturas en ACT; no se suben al
repositorio: son de serebii.net/pokearth, serebii.net/<juego>/pics.shtml y rpgfan.com)
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw

R = "/home/user/One-Piecemon"
sys.path.insert(0, R + "/op_tools/sprites")
import desde_lamina as L
import luffy_mapa_usuario as LM
import luffy_combate_usuario as LC

S = "/tmp/claude-0/s/001809319369/scratchpad/assets/"
sys.path.insert(0, S)
import dsfont

ACT = S
HG = ACT + "pics/heartgoldsoulsilver/"
B2 = ACT + "pics/black2white2/"
MAP = ACT + "serebii/"
REF = R + "/op_tools/sprites/referencias/"


def abre(ruta, w=256, h=192, marco=False):
    """Captura a 256x192 (algunas vienen con 1 px menos por lado; otras con un marco gris de 1 px)."""
    a = Image.open(ruta).convert("RGB")
    if a.size == (w, h):
        if marco:
            arr = np.array(a)
            arr[0] = arr[1]; arr[-1] = arr[-2]; arr[:, 0] = arr[:, 1]; arr[:, -1] = arr[:, -2]
            a = Image.fromarray(arr)
        return a
    lienzo = Image.new("RGB", (w, h))
    ox, oy = (w - a.width) // 2, (h - a.height) // 2
    lienzo.paste(a.resize((w, h), Image.NEAREST) if a.width < w - 4 else a, (ox, oy) if a.width >= w - 4 else (0, 0))
    arr = np.array(lienzo)
    if a.width >= w - 4:          # repite el borde que falta
        arr[:, :ox] = arr[:, ox:ox + 1]; arr[:, ox + a.width:] = arr[:, ox + a.width - 1:ox + a.width]
        arr[:oy] = arr[oy:oy + 1]; arr[oy + a.height:] = arr[oy + a.height - 1:oy + a.height]
    return Image.fromarray(arr)


def copia(img, caja, dx, dy):
    """Tapa una zona copiando el escenario de al lado (desplazado dx, dy)."""
    x0, y0, x1, y1 = caja
    trozo = img.crop((x0 + dx, y0 + dy, x1 + dx, y1 + dy))
    img.paste(trozo, (x0, y0))


def por_filas(img, caja, mascara=None, desde=None):
    """Tapa una zona de un fondo que va por bandas (cielo, mar, hierba de los combates):
    cada fila se rellena con la misma fila tomada 'desde' otra columna."""
    a = np.array(img)
    x0, y0, x1, y1 = caja
    sx0, sx1 = desde
    for y in range(y0, y1):
        fila = a[y, sx0:sx1]
        for x in range(x0, x1):
            if mascara is None or mascara(a[y, x]):
                a[y, x] = fila[(x - x0) % len(fila)]
    img.paste(Image.fromarray(a))


def pega(img, fig, x, y):
    img.paste(fig, (x, y), fig)


def sombra(img, cx, cy, rx=7, ry=3, fuerza=0.72):
    """Sombra ovalada bajo los pies, como la de los muñecos de HGSS y NB2."""
    a = np.array(img).astype(float)
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1 and 0 <= x < img.width and 0 <= y < img.height:
                a[y, x] *= fuerza
    img.paste(Image.fromarray(a.astype(np.uint8)))


def esc_alto(fig, alto):
    return L.escalar(fig, alto / fig.height)


# ---------------------------------------------------------------- personajes del usuario
_cache = {}


def muneco(quien, dirx="abajo"):
    """Muñeco de mapa del usuario, recortado de su lámina (sin escalar)."""
    k = (quien, dirx)
    if k in _cache:
        return _cache[k]
    if quien == "luffy":
        lam = Image.open(REF + "luffy_mapa_4_formas.webp").convert("RGB")
        filas = LM.filas_forma(lam, 110, 442, LM.FILAS4, 3)
        fig = filas[{"abajo": 0, "arriba": 1, "derecha": 2, "izquierda": 3}[dirx]][0]
    else:
        lam = Image.open(REF + quien + "_mapa.webp").convert("RGB")
        cajas = {"zoro": {"abajo": (245, 285, 370, 435), "arriba": (245, 440, 370, 588),
                          "izquierda": (245, 592, 370, 730), "derecha": (245, 736, 370, 880)},
                 "nami": {"abajo": (474, 304, 601, 433), "arriba": (474, 442, 601, 571),
                          "izquierda": (474, 582, 601, 711), "derecha": (474, 722, 601, 853)}}[quien]
        fig = L.recortar(lam, cajas[dirx], None, tolerancia=26, desde_borde=True, huecos=False)
    _cache[k] = fig
    return fig


# alto en pantalla de cada muñeco (su tamaño de dibujo: unos 32 px, como en HGSS y NB2)
ALTO = {"luffy": 31, "zoro": 30, "nami": 28}


def pon_muneco(img, quien, dirx, pie_x, pie_y, alto=None):
    fig = esc_alto(muneco(quien, dirx), alto or ALTO[quien])
    sombra(img, pie_x, pie_y - 1, max(6, fig.width // 3), 3)
    pega(img, fig, pie_x - fig.width // 2, pie_y - fig.height + 1)


def luffy_espalda():
    A = np.array(Image.open(REF + "luffy_formas_combate.webp").convert("RGB")).astype(int)
    return LC.corta(A, (15, 96, 205, 187))


def higuma():
    return L.recortar(Image.open(REF + "higuma_completo.webp"), (268, 156, 545, 446), None,
                      tolerancia=40, desde_borde=True, huecos=False)


def costa():
    fig = L.recortar(Image.open(REF + "senor_costa_completo.webp"), (272, 156, 600, 462), None,
                     tolerancia=40, desde_borde=True, huecos=False)
    a = np.array(fig).astype(int)
    m = (np.abs(a[..., :3] - np.array([253, 248, 236])).sum(2) < 30) & (a[..., 3] > 0)
    et, tam = L._componentes(m)
    for i in range(1, len(tam)):
        if tam[i] > 150:
            a[et == i, 3] = 0
    return Image.fromarray(a.astype(np.uint8), "RGBA")


# ---------------------------------------------------------------- cajas y textos oficiales
TINTA = (88, 88, 96)
SOMBRA = (200, 200, 208)


def caja_hgss(lineas, ancho=256):
    """Caja de diálogo de HGSS (sacada de la captura de Pueblo Primavera), con el texto borrado."""
    src = abre(HG + "newbark4.png")
    caja = src.crop((0, 143, 256, 192))
    d = ImageDraw.Draw(caja)
    blanco = caja.getpixel((200, 9))
    d.rectangle((9, 7, 232, 41), fill=blanco)
    if ancho != 256:                       # pantalla de GBA: se quita un trozo del centro
        a = np.array(caja)
        corte = 256 - ancho
        a = np.concatenate([a[:, :120], a[:, 120 + corte:]], axis=1)
        caja = Image.fromarray(a)
    for i, t in enumerate(lineas):
        dsfont.texto(caja, 12, 8 + i * 16, t, TINTA, SOMBRA)
    return caja


def borra_hud(img, caja, fondo_x):
    """Quita el nombre y nivel japoneses de un marcador, fila a fila con su propio color."""
    a = np.array(img)
    x0, y0, x1, y1 = caja
    for y in range(y0, y1):
        a[y, x0:x1] = a[y, fondo_x]
    img.paste(Image.fromarray(a))


def quita_brillos(img, caja, dentro=None, umbral=120, prohibido=None):
    """Quita los brillos de 'variocolor' del agua: cada píxel brillante se tapa con el agua
    más cercana de su misma fila."""
    a = np.array(img).astype(int)
    x0, y0, x1, y1 = caja
    m = np.zeros(a.shape[:2], bool)
    sub = a[y0:y1, x0:x1]
    m[y0:y1, x0:x1] = (sub[..., 0] > umbral) | ((sub[..., 1] > 200) & (sub[..., 2] > 230))
    if dentro is not None:
        m &= ~dentro
    m2 = m.copy()                               # un píxel de margen
    m2[1:] |= m[:-1]; m2[:-1] |= m[1:]; m2[:, 1:] |= m[:, :-1]; m2[:, :-1] |= m[:, 1:]
    m2 &= ~(dentro if dentro is not None else np.zeros_like(m))
    out = a.copy()
    malo = m2 if prohibido is None else (m2 | prohibido)
    for y, x in zip(*np.nonzero(m2)):
        for k in range(3, 40):
            for xx in (x - k, x + k):
                if 0 <= xx < a.shape[1] and not malo[y, xx]:
                    out[y, x] = a[y, xx]; break
            else:
                continue
            break
    img.paste(Image.fromarray(out.astype(np.uint8)))


def elipse(w, h, cx, cy, rx, ry):
    yy, xx = np.mgrid[0:h, 0:w]
    return ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2 <= 1


def mar_hgss():
    """Combate en el agua de HGSS (captura del Gyarados) sin el chico, sin el Gyarados y sin brillos."""
    im = abre(HG + "gyarados.png")
    por_filas(im, (150, 0, 256, 70), None, desde=(122, 140))      # Gyarados (cielo y horizonte)
    por_filas(im, (0, 100, 140, 144), None, desde=(128, 256))     # el chico (mar cercano)
    por_filas(im, (0, 80, 140, 100), None, desde=(100, 140))
    plataforma = elipse(256, 192, 198, 86, 57, 16)
    hud = np.zeros((192, 256), bool); hud[:52, :124] = True
    quita_brillos(im, (124, 0, 256, 82), plataforma, prohibido=hud)
    quita_brillos(im, (0, 52, 124, 82), plataforma, prohibido=hud)
    quita_brillos(im, (0, 82, 256, 144), plataforma, umbral=60)
    # lo que queda del Gyarados encima de la plataforma (rojo y blanco)
    a = np.array(im).astype(int)
    rojo = (a[..., 0] > 110) & (a[..., 0] - a[..., 2] > 20)
    blanco = (a.min(axis=2) > 200)
    m = (rojo | blanco) & elipse(256, 192, 198, 82, 60, 22)
    m[:60] = False
    for y, x in zip(*np.nonzero(m)):
        for k in range(1, 60):
            if x - k >= 0 and not m[y, x - k] and not (rojo | blanco)[y, x - k]:
                a[y, x] = a[y, x - k]; break
    im.paste(Image.fromarray(a.astype(np.uint8)))
    return im


def hierba_hgss():
    """Combate en la hierba de HGSS (captura de Entei) sin el chico y sin Entei."""
    im = abre(HG + "entei.png")
    por_filas(im, (140, 0, 256, 72), None, desde=(124, 140))
    por_filas(im, (0, 100, 140, 144), None, desde=(140, 256))
    por_filas(im, (0, 78, 140, 100), None, desde=(112, 132))
    limpia_plataforma(im, elipse(256, 192, 196, 84, 62, 18), 60)
    no_verde = lambda a: ~((a[..., 1] > a[..., 0] + 8) & (a[..., 1] >= a[..., 2] - 10))
    tapa_color(im, (0, 76, 140, 144), no_verde)
    return im


def limpia_plataforma(im, zona, desde_y):
    """Quita lo que no es hierba de la plataforma (patas y crin del Pokémon que estaba encima)."""
    a = np.array(im).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    hierba = (g > r + 8) & (g >= b - 10)
    m = ~hierba & zona
    m[:desde_y] = False
    for y, x in zip(*np.nonzero(m)):
        for k in range(1, 80):
            hecho = False
            for xx in (x - k, x + k):
                if 0 <= xx < a.shape[1] and hierba[y, xx]:
                    a[y, x] = a[y, xx]; hecho = True; break
            if hecho:
                break
    im.paste(Image.fromarray(a.astype(np.uint8)))


# ================================================================ OPCIÓN 1: GBA con gráficos de HGSS
def op1_mapa():
    im = abre(MAP + "johto-hgss_20.png")
    # fuera los tres personajes de HGSS (hierba: el dibujo se repite cada 16 px)
    copia(im, (112, 104, 142, 134), 0, 32)
    copia(im, (112, 134, 142, 142), 0, 24)
    copia(im, (112, 74, 156, 108), 0, 48)
    copia(im, (112, 58, 136, 74), 24, 0)
    pon_muneco(im, "luffy", "abajo", 127, 99)
    pon_muneco(im, "zoro", "abajo", 145, 95)
    pon_muneco(im, "nami", "arriba", 127, 136)
    out = Image.new("RGB", (240, 160))
    out.paste(im.crop((8, 24, 248, 136)), (0, 0))
    out.paste(caja_hgss(["Luffy: ¡Nami, Zoro! ¡Nos vamos", "a buscar el One Piece!"], 240).crop((0, 1, 240, 49)), (0, 112))
    return out


def op1_combate():
    im = mar_hgss()
    sc = esc_alto(costa(), 70)
    pega(im, sc, 200 - sc.width // 2, 96 - sc.height)
    lu = esc_alto(luffy_espalda(), 62)
    pega(im, lu, 24, 128 - lu.height)
    borra_hud(im, (0, 23, 100, 38), 104)
    dsfont.texto(im, 10, 22, "Señor Costa", TINTA, SOMBRA)
    dsfont.texto(im, 78, 22, "Nv.30", TINTA, SOMBRA)
    out = Image.new("RGB", (240, 160))
    out.paste(im.crop((8, 16, 248, 128)), (0, 0))
    out.paste(caja_hgss(["¡Un Señor de la Costa", "salvaje te ataca!"], 240).crop((0, 1, 240, 49)), (0, 112))
    return out


# ================================================================ OPCIÓN 2: hack de HeartGold/SoulSilver (DS)
def op2_mapa():
    im = abre(MAP + "johto-hgss_25.png")
    copia(im, (98, 70, 140, 104), 48, 0)        # chico y Chikorita
    copia(im, (112, 18, 142, 50), 32, 0)        # marinero
    pon_muneco(im, "luffy", "izquierda", 134, 100)
    pon_muneco(im, "zoro", "derecha", 104, 100)
    pon_muneco(im, "nami", "abajo", 127, 48)
    return im


def op2_combate():
    im = hierba_hgss()
    hig = esc_alto(higuma(), 80)
    pega(im, hig, 196 - hig.width // 2, 92 - hig.height)
    lu = esc_alto(luffy_espalda(), 76)
    pega(im, lu, 14, 144 - lu.height)
    borra_hud(im, (0, 23, 98, 38), 102)
    dsfont.texto(im, 4, 22, "Higuma", TINTA, SOMBRA)
    dsfont.texto(im, 70, 22, "Nv.40", TINTA, SOMBRA)
    im.paste(caja_hgss(["¡El bandido Higuma", "te desafía!"]), (0, 143))
    return im


def fila_media(img, caja, desde):
    """Rellena cada fila de la caja con el color mediano de esa fila en las columnas 'desde'
    (para botones con degradado vertical de una captura en JPG)."""
    a = np.array(img)
    x0, y0, x1, y1 = caja
    for y in range(y0, y1):
        a[y, x0:x1] = np.median(a[y, desde[0]:desde[1]], axis=0)
    img.paste(Image.fromarray(a))


def centrado(img, cx, y, t, color=(248, 248, 248), sombra=(40, 40, 48)):
    w = sum(dsfont.glifo(c)[1] for c in t)
    dsfont.texto(img, cx - w // 2, y, t, color, sombra)


def op2_tactil():
    """Pantalla de abajo del combate de HGSS (captura oficial), con los botones en español
    y sin la fila de Poké Balls."""
    a = Image.open(ACT + "rpghg/Pokemon-HeartGold-SoulSilver-Screenshot-004.jpg").convert("RGB")
    im = a.crop((8, 208, 264, 400)).resize((256, 192), Image.NEAREST)
    fila_media(im, (2, 2, 120, 22), (124, 176))
    fila_media(im, (178, 2, 254, 22), (124, 176))
    fila_media(im, (102, 62, 180, 94), (36, 60))
    fila_media(im, (16, 156, 66, 180), (8, 16))
    fila_media(im, (98, 164, 160, 188), (94, 100))
    fila_media(im, (186, 156, 248, 180), (182, 188))
    centrado(im, 128, 74, "LUCHAR")
    centrado(im, 43, 160, "MOCHILA")
    centrado(im, 128, 168, "HUIR")
    centrado(im, 216, 160, "PIRATAS")
    return im


# ================================================================ OPCIÓN 3: hack de Negro 2/Blanco 2 (DS)
def op3_mapa():
    im = abre(MAP + "unova_90.png")
    copia(im, (200, 0, 222, 20), -24, 0)
    copia(im, (210, 170, 240, 192), -40, 0)
    pon_muneco(im, "luffy", "abajo", 128, 99, 33)
    pon_muneco(im, "zoro", "arriba", 128, 128, 32)
    pon_muneco(im, "nami", "izquierda", 150, 92, 30)
    return im


def tapa_color(im, caja, es_figura):
    """Tapa los píxeles de una figura (según su color) con el fondo más cercano de su fila."""
    a = np.array(im).astype(int)
    x0, y0, x1, y1 = caja
    m = np.zeros(a.shape[:2], bool)
    m[y0:y1, x0:x1] = es_figura(a[y0:y1, x0:x1])
    out = a.copy()
    for y, x in zip(*np.nonzero(m)):
        for k in range(1, 120):
            hecho = False
            for xx in (x - k, x + k):
                if 0 <= xx < a.shape[1] and not m[y, xx]:
                    out[y, x] = a[y, xx]; hecho = True; break
            if hecho:
                break
    im.paste(Image.fromarray(out.astype(np.uint8)))


def texto_borde(img, x, y, t, color=(248, 248, 248), borde=(24, 24, 24)):
    """Letras blancas con borde negro, como los nombres de los marcadores de NB2."""
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, -1), (-1, 1), (1, 1)):
        dsfont.texto(img, x + dx, y + dy, t, borde, borde)
    return dsfont.texto(img, x, y, t, color, color)


def op3_combate():
    im = abre(B2 + "chikorita.png", marco=True)
    # fuera Chikorita (por su color: verde claro, amarillo y contorno negro) y Purrloin
    tapa_color(im, (28, 76, 142, 146),
               lambda a: (a[..., 0] > 95) | (a[..., 2] < 0.42 * a[..., 1]) | (a.max(axis=2) < 30))
    por_filas(im, (160, 22, 232, 58), None, desde=(232, 255))
    limpia_plataforma(im, elipse(256, 192, 192, 70, 62, 14), 56)
    # textos japoneses fuera
    por_filas(im, (14, 29, 103, 42), None, desde=(104, 130))
    por_filas(im, (146, 108, 240, 123), None, desde=(238, 255))
    por_filas(im, (0, 146, 200, 191), None, desde=(200, 250))
    hig = esc_alto(higuma(), 78)
    pega(im, hig, 194 - hig.width // 2, 80 - hig.height)
    lu = esc_alto(luffy_espalda(), 92)
    pega(im, lu, 6, 145 - lu.height)
    BL, SB = (248, 248, 248), (40, 44, 44)
    dsfont.texto(im, 18, 27, "Higuma", BL, SB)
    dsfont.texto(im, 76, 27, "Nv.9", BL, SB)
    dsfont.texto(im, 150, 107, "Luffy", BL, SB)
    dsfont.texto(im, 206, 107, "Nv.10", BL, SB)
    dsfont.texto(im, 10, 150, "¿Qué hará Luffy?", (248, 248, 248), (60, 70, 70))
    return im


if __name__ == "__main__":
    O = "/tmp/claude-0/s/001809319369/scratchpad/of/"
    for nombre, f in [("op1_mapa", op1_mapa), ("op1_combate", op1_combate), ("op2_mapa", op2_mapa),
                      ("op2_combate", op2_combate), ("op2_tactil", op2_tactil),
                      ("op3_mapa", op3_mapa), ("op3_combate", op3_combate)]:
        im = f()
        im.save(O + nombre + ".png")
        im.resize((im.width * 3, im.height * 3), Image.NEAREST).save(O + nombre + "_x3.png")
        print(nombre, im.size)
