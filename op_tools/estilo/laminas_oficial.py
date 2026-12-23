"""Láminas de las 3 opciones de estilo con gráficos oficiales (maquetas, no van en la ROM).
Uso: python3 op_tools/estilo/laminas_oficial.py"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oficial as OF

O = "/home/user/One-Piecemon/docs/onepiece/sprites/"
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
FM = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
FS = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 22)
FSB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
FONDO = (246, 240, 226)
TINTA = (40, 30, 24)


def x3(im):
    return im.resize((im.width * 3, im.height * 3), Image.NEAREST)


def parrafos(d, x, y, puntos, ancho):
    for p in puntos:
        negrita = p.startswith("*")
        p = p.lstrip("*")
        fuente = FSB if negrita else FS
        linea, primera = "", True
        for w in p.split():
            prueba = (linea + " " + w).strip()
            if d.textlength(prueba, font=fuente) > ancho - 30:
                d.text((x if primera else x + 26, y), ("•  " if primera else "") + linea, font=fuente, fill=TINTA)
                y += 29; linea, primera = w, False
            else:
                linea = prueba
        d.text((x if primera else x + 26, y), ("•  " if primera else "") + linea, font=fuente, fill=TINTA)
        y += 36
    return y


def marco(d, x, y, w, h):
    d.rectangle((x - 3, y - 3, x + w + 2, y + h + 2), outline=(60, 40, 30), width=3)


def lamina(titulo, sub, color, pantallas, puntos, ruta):
    """pantallas: [(imagen, rótulo, columna)] — columna 0 izquierda, 1 derecha (se apilan)."""
    M = 30
    cols = [[], []]
    for im, rot, c in pantallas:
        cols[c].append((x3(im), rot))
    ancho_col = [max(i.width for i, _ in col) for col in cols]
    W = M + ancho_col[0] + M + ancho_col[1] + M
    alto_col = [sum(i.height + 50 for i, _ in col) for col in cols]
    texto_x = M
    H0 = 110
    # el texto va debajo de la columna más corta
    corta = 0 if alto_col[0] <= alto_col[1] else 1
    alto_texto = 60 + 36 * len(puntos) + 29 * sum(len(p) // 52 for p in puntos)
    H = H0 + max(alto_col[corta] + alto_texto, alto_col[1 - corta]) + M
    im = Image.new("RGB", (W, H), FONDO)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 96), fill=color)
    d.text((M, 12), titulo, font=FB, fill=(255, 255, 255))
    d.text((M + 2, 58), sub, font=FS, fill=(235, 240, 236))
    x = M
    fondo_max = 0
    for c, col in enumerate(cols):
        y = H0
        for pant, rot in col:
            im.paste(pant, (x, y))
            marco(d, x, y, pant.width, pant.height)
            d.text((x, y + pant.height + 8), rot, font=FSB, fill=(60, 40, 30))
            y += pant.height + 50
        if c == corta:
            y = parrafos(d, x, y + 6, puntos, ancho_col[c])
        fondo_max = max(fondo_max, y)
        x += ancho_col[c] + M
    im = im.crop((0, 0, W, min(H, fondo_max + M)))
    im.save(ruta)
    return im


op1 = (OF.op1_mapa(), OF.op1_combate())
op2 = (OF.op2_mapa(), OF.op2_combate(), OF.op2_tactil())
op3 = (OF.op3_mapa(), OF.op3_combate())

lamina("OPCIÓN 1 · Esmeralda con gráficos de HeartGold/SoulSilver",
       "Seguimos en Esmeralda (GBA) y con todo lo hecho, pero con los gráficos de HGSS",
       (150, 92, 32),
       [(op1[0], "Mapa (pantalla de GBA, 240x160)", 0), (op1[1], "Combate en el mar", 1)],
       ["*Juego base: el de ahora (Esmeralda). Se aprovecha todo lo hecho: los mapas del East Blue, la historia, las técnicas y los personajes.",
        "Se cambian los gráficos por los de HeartGold/SoulSilver: suelos, casas, hierba, agua, cajas de texto y marcadores de combate.",
        "Tus muñecos de mapa a su tamaño real (unos 32 px de alto), no reducidos a 21 como ahora.",
        "El compañero va detrás de ti por el mapa, como en HGSS (aquí Zoro sigue a Luffy).",
        "Límite: la pantalla de la GBA es pequeña; en combate los personajes quedan en unos 64-72 px, algo menos que en tus láminas.",
        "*Trabajo: medio. Funciona en emuladores de GBA y en la 3DS."],
       O + "estilo_oficial_1.png")

lamina("OPCIÓN 2 · Hack de HeartGold/SoulSilver (DS)",
       "Cambiamos de juego base a HeartGold/SoulSilver: dos pantallas y gráficos de HGSS sin adaptar",
       (176, 140, 30),
       [(op2[0], "Mapa (pantalla de arriba, 256x192)", 0), (op2[1], "Combate: pantalla de arriba", 1),
        (op2[2], "Combate: pantalla táctil de abajo", 1)],
       ["*Juego base: Pokémon HeartGold/SoulSilver de DS. Arriba se juega; abajo van los botones táctiles (LUCHAR, MOCHILA, PIRATAS, HUIR).",
        "Todo el escenario es el original de HGSS, sin recortar: pueblos, puertos, barcos y combates en agua y en hierba.",
        "Tus muñecos a 32 px y, en combate, hasta 80 px: cabe más detalle de tus láminas que en la GBA.",
        "La tripulación te sigue por el mapa, como los Pokémon en HGSS.",
        "Hay que rehacer en HGSS lo que ya tenemos (mapas del East Blue, historia, personajes) con sus herramientas (la decompilación pokeheartgold o DSPRE).",
        "*Trabajo: alto. Funciona en emuladores de DS, en la 3DS y en una DS de verdad."],
       O + "estilo_oficial_2.png")

lamina("OPCIÓN 3 · Hack de Negro 2/Blanco 2 (DS)",
       "El juego que más se parece a tus láminas de combate: personajes grandes, marcadores oscuros y escenario pintado",
       (24, 84, 76),
       [(op3[0], "Mapa: muelles sobre el mar (Ciudad Marga)", 0), (op3[1], "Combate (pantalla de arriba)", 1)],
       ["*Juego base: Pokémon Negro 2/Blanco 2 de DS. Es el más parecido a tus láminas: personajes grandes (hasta 96 px), barras de PS verdes sobre marcadores oscuros y caja de texto oscura.",
        "Mapas con perspectiva y mucho detalle; las casas sobre muelles en el mar son perfectas para las islas de One Piece.",
        "En combate los personajes se mueven todo el rato y la cámara se acerca y se aleja.",
        "Tus muñecos de mapa a 32 px, como en tus láminas.",
        "Las herramientas para editar NB2 están menos avanzadas que las de HGSS, y hay que rehacer los mapas y la historia.",
        "*Trabajo: el más alto. Funciona en emuladores de DS y en la 3DS."],
       O + "estilo_oficial_3.png")

# ---------------------------------------------------------------- resumen: las tres juntas
def resumen():
    S = 2
    cols = [("1 · Esmeralda + gráficos de HGSS", "GBA · trabajo medio", (150, 92, 32), op1[0], op1[1]),
            ("2 · Hack de HeartGold/SoulSilver", "DS · trabajo alto", (176, 140, 30), op2[0], op2[1]),
            ("3 · Hack de Negro 2/Blanco 2", "DS · trabajo muy alto", (24, 84, 76), op3[0], op3[1])]
    M = 24
    cw = 256 * S
    W = M + 3 * (cw + M)
    H = 90 + 60 + 192 * S * 2 + 30 + M + 40
    im = Image.new("RGB", (W, H), FONDO)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 76), fill=(60, 40, 30))
    d.text((M, 16), "One-Piecemon · 3 opciones con gráficos oficiales de Pokémon", font=FB, fill=(255, 255, 255))
    for i, (tit, sub, color, m, c) in enumerate(cols):
        x = M + i * (cw + M)
        d.rectangle((x, 90, x + cw, 146), fill=color)
        d.text((x + 10, 94), tit, font=FM, fill=(255, 255, 255))
        d.text((x + 10, 122), sub, font=FS, fill=(240, 240, 230))
        y = 156
        for pant in (m, c):
            p = pant.resize((pant.width * S, pant.height * S), Image.NEAREST)
            im.paste(p, (x + (cw - p.width) // 2, y))
            marco(d, x + (cw - p.width) // 2, y, p.width, p.height)
            y += 192 * S + 14
    d.text((M, H - 44), "Todo lo que no son tus personajes es gráfico oficial (capturas de los juegos). Tus personajes salen de tus láminas, sin redibujar.",
           font=FS, fill=TINTA)
    im.save(O + "estilo_oficial_resumen.png")


resumen()
print("hecho")
