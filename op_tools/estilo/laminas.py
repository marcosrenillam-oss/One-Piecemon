"""Láminas de las dos propuestas de estilo (maquetas, no van en la ROM): python3 op_tools/estilo/laminas.py"""
from PIL import Image, ImageDraw, ImageFont
import mapa, combate
O = "/home/user/One-Piecemon/docs/onepiece/sprites/"
FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
FS = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 21)
FSB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 21)

ahora_mapa = mapa.ahora()
ahora_comb = Image.open(O + "lucky_juego_v4.png").convert("RGB").crop((0, 0, 480, 320)).resize((240, 160), Image.NEAREST)


def lamina(titulo, sub, color, m, c, puntos, ruta):
    W = 1440 + 60
    H = 90 + 480 + 40 + 350
    im = Image.new("RGB", (W, H), (246, 240, 226))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 80), fill=color)
    d.text((24, 10), titulo, font=FB, fill=(255, 255, 255))
    d.text((26, 50), sub, font=FS, fill=(230, 240, 236))
    for i, (pant, rot) in enumerate(((m, "Mapa: Villa Foosha"), (c, "Combate: Luffy contra Higuma"))):
        x = 20 + i * 740
        im.paste(pant.resize((720, 480), Image.NEAREST), (x, 96))
        d.rectangle((x - 2, 94, x + 721, 577), outline=(60, 40, 30), width=2)
        d.text((x, 582), rot, font=FSB, fill=(60, 40, 30))
    y = 625
    for p in puntos:
        palabras, linea, primera = p.split(), "", True
        for w in palabras:
            prueba = (linea + " " + w).strip()
            if d.textlength(prueba, font=FS) > 930:
                d.text((24 if primera else 50, y), ("•  " if primera else "") + linea, font=FS, fill=(40, 30, 24))
                y += 28; linea, primera = w, False
            else:
                linea = prueba
        d.text((24 if primera else 50, y), ("•  " if primera else "") + linea, font=FS, fill=(40, 30, 24)); y += 32
    # así está ahora
    d.text((1010, 618), "Así se ve ahora:", font=FSB, fill=(120, 90, 60))
    im.paste(ahora_mapa.resize((240, 160)), (1010, 650)); im.paste(ahora_comb, (1250, 650))
    d.rectangle((1008, 648, 1491, 811), outline=(150, 120, 90), width=2)
    im.save(ruta)


lamina("OPCIÓN A · Esmeralda pirata mejorado",
       "La misma vista y tamaño que ahora, pero mucho más trabajada",
       (120, 72, 40), mapa.opcion_a(), combate.opcion_a(),
       ["Personajes al tamaño de Esmeralda (64x64 en combate, muñecos de 32 en el mapa), como ahora.",
        "Combates con un fondo pintado de cada isla (aquí el muelle de Foosha) en vez del fondo blanco.",
        "Hierba y caminos redibujados, sombras bajo casas y personajes, cartel del lugar en pergamino.",
        "Marcos de madera piratas (los que ya tenemos), con barras de PS más claras.",
        "Trabajo: medio. Encaja tal cual en la GBA, sin tocar el motor del juego.",
        "Los ataques salen de tus láminas, como ahora (aquí: brazo de goma e impacto)."],
       O + "estilo_opcion_a.png")

lamina("OPCIÓN B · El estilo de tus láminas (tipo Pokémon Negro/Blanco)",
       "Combates como tus escenas de ejemplo: personajes grandes, escenario completo e interfaz verde azulada",
       (22, 74, 80), mapa.opcion_b(), combate.opcion_b(),
       ["Personajes grandes sacados de tus dibujos (unos 96 px), sin reducirlos a 64x64.",
        "Tu personaje de espaldas, grande, abajo a la izquierda; el rival de pie en el escenario, sin plataformas.",
        "Escenario pintado de cada isla, barras de PS verdes y caja de texto oscura, como en tus láminas.",
        "Mapa con contornos oscuros, sombras largas y luz cálida; diálogos con el nombre de quien habla.",
        "Trabajo: alto (cada personaje grande va en varias piezas y hay que cambiar el motor del combate).",
        "Se puede hacer en la GBA: sigue saliendo en emuladores y en la 3DS."],
       O + "estilo_opcion_b.png")
