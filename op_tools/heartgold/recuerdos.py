#!/usr/bin/env python3
"""Recuerdos: tras ganar cada bandera, una estampa en sepia con sus dos páginas de texto.

Son escenas nuevas, escritas para este juego. Arriba, la estampa: un decorado dibujado aquí con los
muñecos de mapa del propio juego; abajo, un pergamino con lo que se recuerda. Se pasa con A o B.

Las capas van al final de files/a/0/0/7 y se añade al juego el comando de guion "OpRecuerdo n".
Se instala después de viaje.py, cuyas funciones de carga aprovecha.

    python3 recuerdos.py CARPETA_DE_POKEHEARTGOLD              # los instala
    python3 recuerdos.py vista CARPETA_DE_POKEHEARTGOLD SALIDA.png
"""
import os
import random
import re
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import arcos
import fondos
import nsbmd
import viaje

NEGRITA = viaje.FUENTE
# tinta del recuerdo: del marrón casi negro al papel
RAMPA = [(40, 26, 18), (58, 39, 26), (76, 52, 34), (94, 66, 43), (112, 81, 53), (130, 96, 64), (148, 112, 76),
         (166, 129, 89), (183, 146, 103), (199, 164, 119), (214, 182, 138), (227, 200, 158), (239, 218, 180),
         (249, 234, 204)]


# ---------------------------------------------------------------- los decorados (256x192)
def _cielo(d, arriba, abajo, hasta=104):
    fondos.degradado(d, 0, hasta, arriba, abajo, 8)


def _mar(d, desde=104, color=(88, 132, 176), brillo=(190, 214, 236)):
    d.rectangle((0, desde, 255, 191), fill=color)
    r = random.Random(4)
    for _ in range(110):
        x, y = r.randrange(256), r.randrange(desde + 3, 190)
        d.line((x, y, x + 3 + (y - desde) // 12, y), fill=brillo)


def _muelle(d, y=140):
    d.rectangle((0, y, 255, 191), fill=(150, 112, 76))
    for x in range(0, 256, 22):
        d.line((x, y, x - (128 - x) // 4, 191), fill=(96, 68, 46))
    d.line((0, y, 255, y), fill=(84, 58, 38), width=3)
    for x in (10, 236):
        d.rectangle((x, y - 16, x + 9, y + 6), fill=(116, 82, 54), outline=(70, 48, 32))


def puerto(d):
    _cielo(d, (150, 180, 220), (232, 238, 244))
    fondos.nube(d, 52, 26, 11)
    _mar(d)
    d.pieslice((120, 66, 300, 142), 180, 360, fill=(112, 160, 100), outline=(70, 110, 70))
    fondos.molino(d, 196, 66, 26, 0.5)
    fondos.casa(d, 148, 104, 26, 18, (240, 226, 196), (200, 84, 56), (160, 64, 40))
    _muelle(d)


def noche(d):
    _cielo(d, (20, 26, 60), (60, 76, 124))
    r = random.Random(9)
    for _ in range(90):
        x, y = r.randrange(256), r.randrange(96)
        d.point((x, y), fill=(250, 250, 230))
        if r.random() < 0.12:
            d.line((x - 2, y, x + 2, y), fill=(250, 250, 230))
            d.line((x, y - 2, x, y + 2), fill=(250, 250, 230))
    d.ellipse((188, 18, 220, 50), fill=(250, 244, 204))
    d.ellipse((197, 12, 229, 44), fill=(34, 44, 84))
    _mar(d, color=(34, 52, 92), brillo=(120, 148, 200))
    d.polygon((52, 150, 204, 150, 190, 170, 66, 170), fill=(150, 104, 66), outline=(70, 46, 30))   # la balsa
    for x in range(70, 190, 20):
        d.line((x, 151, x + 3, 169), fill=(96, 66, 42))
    d.line((178, 150, 178, 92), fill=(96, 66, 42), width=3)
    d.polygon((180, 96, 216, 112, 180, 130), fill=(232, 226, 210), outline=(150, 140, 120))


def atardecer(d):
    _cielo(d, (216, 130, 96), (248, 208, 140))
    d.ellipse((176, 62, 220, 106), fill=(252, 232, 168))
    d.rectangle((0, 100, 255, 191), fill=(120, 140, 80))
    d.polygon((96, 191, 120, 100, 132, 100, 196, 191), fill=(206, 182, 132))     # el camino
    d.rectangle((34, 70, 46, 132), fill=(108, 76, 50))
    for cx, cy, rad in ((40, 56, 34), (16, 74, 22), (66, 74, 22)):
        d.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), fill=(72, 104, 62), outline=(48, 72, 44))
    d.rectangle((206, 108, 212, 162), fill=(116, 84, 54))                        # el poste de entrenar
    d.rectangle((198, 116, 220, 140), fill=(214, 184, 112), outline=(140, 112, 60))
    for y in (121, 128, 135):
        d.line((198, y, 220, y), fill=(140, 112, 60))


def feria(d):
    _cielo(d, (156, 190, 228), (236, 240, 244), 112)
    d.rectangle((0, 112, 255, 191), fill=(196, 172, 128))
    d.polygon((18, 56, 70, 14, 122, 56), fill=(184, 72, 64), outline=(110, 40, 36))
    d.rectangle((24, 56, 116, 134), fill=(240, 232, 212), outline=(120, 96, 76))
    for x in range(30, 116, 22):
        d.rectangle((x, 56, x + 10, 134), fill=(184, 72, 64))
    d.polygon((56, 134, 70, 82, 84, 134), fill=(72, 48, 40))
    d.line((70, 14, 70, 4), fill=(90, 60, 40))
    d.polygon((70, 4, 86, 9, 70, 13), fill=(240, 200, 80))
    for x, y, c in ((204, 46, (200, 72, 72)), (228, 62, (72, 120, 184)), (186, 68, (232, 184, 72))):
        d.line((x, y + 14, 206, 140), fill=(90, 70, 60))
        d.ellipse((x - 11, y - 14, x + 11, y + 14), fill=c, outline=(70, 44, 36))
        d.line((x - 5, y - 7, x - 2, y - 10), fill=(250, 244, 236), width=2)


def prado(d):
    _cielo(d, (150, 186, 228), (228, 238, 244))
    fondos.nube(d, 60, 30, 10)
    fondos.nube(d, 200, 20, 8)
    d.pieslice((-60, 62, 160, 190), 180, 360, fill=(140, 180, 104))
    d.pieslice((100, 74, 320, 180), 180, 360, fill=(120, 164, 92))
    d.rectangle((0, 120, 255, 191), fill=(132, 172, 96))
    for cx, cy, s in ((30, 142, 1), (66, 166, -1), (202, 140, -1), (228, 168, 1), (176, 176, 1)):   # las ovejas
        for dx, dy in ((-10, 0), (0, -5), (10, 0), (0, 4)):
            d.ellipse((cx + dx - 9, cy + dy - 8, cx + dx + 9, cy + dy + 8), fill=(244, 240, 228), outline=(168, 160, 144))
        d.ellipse((cx + s * 14 - 6, cy - 9, cx + s * 14 + 6, cy + 3), fill=(92, 76, 68))
        for dx in (-8, 6):
            d.line((cx + dx, cy + 11, cx + dx, cy + 17), fill=(92, 76, 68), width=2)


def cocina(d):
    d.rectangle((0, 0, 255, 120), fill=(214, 196, 164))
    for x in range(0, 256, 24):
        d.line((x, 0, x, 120), fill=(188, 168, 136))
    for y in range(24, 120, 24):
        d.line((0, y, 255, y), fill=(188, 168, 136))
    d.rectangle((0, 120, 255, 191), fill=(140, 104, 72))
    for x in range(0, 256, 32):
        d.line((x, 120, x - (128 - x) // 3, 191), fill=(98, 72, 50))
    d.rectangle((14, 20, 110, 26), fill=(120, 84, 56))                           # la balda
    for x, r in ((34, 12), (64, 9), (92, 11)):
        d.ellipse((x - r, 26, x + r, 26 + 2 * r), fill=(108, 108, 118), outline=(56, 56, 66))
    d.rectangle((160, 94, 244, 158), fill=(84, 80, 88), outline=(40, 38, 44))    # el fogón
    d.rectangle((172, 114, 232, 146), fill=(48, 44, 52))
    for x in (184, 200, 216):
        d.polygon((x - 6, 144, x, 122, x + 6, 144), fill=(240, 150, 60))
    d.rectangle((176, 66, 228, 94), fill=(148, 148, 160), outline=(72, 72, 84))
    d.line((172, 66, 232, 66), fill=(72, 72, 84), width=3)
    for x, y in ((190, 52), (204, 40), (214, 54)):
        d.arc((x - 6, y - 8, x + 6, y + 8), 90, 270, fill=(250, 248, 240), width=2)


def cuarto(d):
    d.rectangle((0, 0, 255, 116), fill=(190, 160, 128))
    for x in range(0, 256, 20):
        d.line((x, 0, x, 116), fill=(166, 136, 106))
    d.rectangle((0, 116, 255, 191), fill=(120, 86, 60))
    for y in range(130, 191, 14):
        d.line((0, y, 255, y), fill=(92, 64, 44))
    d.rectangle((28, 18, 92, 68), fill=(70, 88, 140), outline=(84, 56, 36), width=4)   # la ventana
    d.line((60, 18, 60, 68), fill=(84, 56, 36), width=3)
    d.ellipse((66, 26, 80, 40), fill=(248, 240, 200))
    d.rectangle((148, 118, 250, 130), fill=(150, 108, 70), outline=(84, 56, 36))       # la mesa
    for x in (154, 238):
        d.rectangle((x, 130, x + 6, 176), fill=(150, 108, 70), outline=(84, 56, 36))
    d.polygon((160, 116, 200, 112, 206, 122, 166, 126), fill=(248, 238, 208), outline=(140, 112, 72))
    d.line((172, 120, 182, 116, 192, 120), fill=(150, 80, 60))
    d.line((188, 115, 196, 121), fill=(170, 40, 40), width=2)
    d.line((196, 115, 188, 121), fill=(170, 40, 40), width=2)
    d.rectangle((222, 92, 232, 118), fill=(120, 96, 72))
    d.ellipse((216, 72, 238, 96), fill=(252, 224, 140), outline=(150, 110, 50))


def despedida(d):
    _cielo(d, (140, 176, 224), (240, 236, 224))
    fondos.nube(d, 70, 24, 12)
    fondos.nube(d, 206, 44, 8)
    d.pieslice((-70, 72, 130, 136), 180, 360, fill=(112, 160, 100), outline=(70, 110, 70))
    fondos.molino(d, 34, 72, 28, 0.3)
    fondos.molino(d, 76, 80, 18, 0.9)
    fondos.casa(d, 52, 104, 22, 14, (240, 226, 196), (200, 84, 56), (160, 64, 40))
    _mar(d)
    d.rectangle((0, 122, 96, 132), fill=(150, 112, 76), outline=(84, 58, 38))
    for x in (12, 48, 84):
        d.rectangle((x, 132, x + 5, 150), fill=(100, 72, 48))
    d.polygon((140, 158, 244, 158, 232, 176, 152, 176), fill=(150, 104, 66), outline=(70, 46, 30))
    d.line((224, 158, 224, 100), fill=(96, 66, 42), width=3)
    d.polygon((222, 104, 190, 120, 222, 138), fill=(244, 238, 224), outline=(150, 140, 120))


def vela(d):
    cuarto(d)
    d.rectangle((96, 140, 164, 150), fill=(150, 108, 70), outline=(84, 56, 36))      # la mesita del pastel
    d.rectangle((108, 150, 114, 180), fill=(150, 108, 70), outline=(84, 56, 36))
    d.rectangle((146, 150, 152, 180), fill=(150, 108, 70), outline=(84, 56, 36))
    d.rectangle((110, 126, 150, 140), fill=(236, 214, 180), outline=(120, 84, 56))  # el pastel
    d.line((110, 131, 150, 131), fill=(170, 80, 70), width=3)
    d.rectangle((127, 112, 133, 126), fill=(248, 244, 236), outline=(150, 140, 120))
    d.ellipse((125, 100, 135, 113), fill=(252, 196, 80), outline=(200, 110, 40))
    d.ellipse((128, 104, 132, 110), fill=(255, 244, 190))


def huellas(d):
    """Una ladera nevada de noche, con pinos y un rastro de huellas."""
    d.rectangle((0, 0, 255, 100), fill=(70, 84, 120))
    d.ellipse((188, 14, 214, 40), fill=(238, 240, 250))
    d.polygon((0, 100, 70, 46, 150, 100), fill=(150, 164, 200))
    d.polygon((90, 100, 176, 30, 255, 100), fill=(126, 140, 180))
    d.rectangle((0, 96, 255, 191), fill=(226, 234, 248))
    for x, y in ((18, 108), (44, 98), (226, 112), (248, 96)):
        for k in range(3):
            w = 20 - 5 * k
            d.polygon((x - w, y - 16 * k, x, y - 16 * k - 30, x + w, y - 16 * k), fill=(56, 92, 100))
    for i in range(9):
        x, y = 30 + i * 17, 176 - i * 3 + (i % 2) * 8
        d.ellipse((x, y, x + 8, y + 4), fill=(164, 178, 212))
    r = random.Random(31)
    for _ in range(150):
        x, y = r.randrange(256), r.randrange(192)
        d.rectangle((x, y, x + 1, y + 1), fill=(252, 254, 255))


# ---------------------------------------------------------------- un recuerdo por bandera
LUFFY, MAKINO = "player/player_m.png", "npc/twin.png"
# decorado, [(muñeco, x, pies, aumento, fotograma)], título, [página, página]
# fotogramas: 4 de frente, 8 mirando a la izquierda, 12 a la derecha
RECUERDOS = [
    (puerto, [(LUFFY, 92, 178, 2, 12), (MAKINO, 170, 178, 3, 8)], "El primer nudo", [
        ["Foosha, hace muchos veranos.", "", "Makino: ¿Otra vez peleando", "con esa cuerda?",
         "Luffy: ¡Es un nudo de capitán!"],
        ["Makino: Es un lío, Luffy.", "Luffy: Pues un lío de capitán.", "", "Makino: Anda, trae. Un capitán",
         "también pide ayuda."]]),
    (noche, [(LUFFY, 112, 162, 3, 4)], "La primera noche", [
        ["La primera noche en el mar.", "Ni una isla a la vista.", "", "Me puse a contar estrellas..."],
        ["...y me perdí en la siete.", "", "Aquella noche lo decidí:", "mi banda necesita a alguien",
         "que sepa contar."]]),
    (atardecer, [("npc/blue.png", 144, 180, 3, 4)], "El camino a casa", [
        ["Zoro: De crío entrenaba", "hasta que se hacía de noche.", "", "Cien golpes. Y otros cien."],
        ["Zoro: Lo difícil no era eso.", "Lo difícil era volver:", "el camino a casa cambiaba",
         "de sitio cada tarde."]]),
    (feria, [(LUFFY, 156, 178, 2, 12)], "El globo", [
        ["La feria llegó a Foosha.", "", "Un payaso me quiso cambiar", "un globo por mi sombrero."],
        ["Le di un mordisco al globo.", "El payaso se fue llorando.", "", "Desde entonces, los payasos",
         "y yo no nos entendemos."]]),
    (prado, [("npc/jasmine.png", 120, 172, 3, 4)], "El público difícil", [
        ["Usopp: De pequeño ensayaba", "mis hazañas delante de", "las ovejas del monte."],
        ["Usopp: No se creyeron ni una.", "", "Hoy he vivido una de verdad...", "y no tengo ovejas a mano."]]),
    (cocina, [("npc/misty.png", 108, 180, 3, 4)], "Doble de sal", [
        ["Sanji: La primera vez que", "cociné para alguien le puse", "la sal dos veces."],
        ["Sanji: Se lo comió entero", "y pidió más.", "", "Desde ese día, en mi mesa",
         "nadie se queda con hambre."]]),
    (cuarto, [("npc/maid.png", 120, 180, 2, 12)], "El primer mapa", [
        ["Nami: Mi primer mapa fue el", "de mi cuarto: la cama, la mesa", "y una caja de galletas",
         "marcada con una equis."],
        ["Nami: Algún día dibujaré", "el mundo entero.", "", "Y vosotros, por raro que suene,",
         "saldréis en una esquina."]]),
    (despedida, [(MAKINO, 46, 124, 2, 12), (LUFFY, 176, 164, 2, 8)], "Antes de zarpar", [
        ["Al dejar Foosha miré atrás", "una sola vez: el molino,", "la taberna, el muelle..."],
        ["Dije que volvería con una", "historia que contar.", "", "Ya tengo ocho banderas.",
         "Y esto acaba de empezar."]]),
    # ---- Grand Line
    (cocina, [(LUFFY, 108, 180, 2, 4)], "La mesa larga", [
        ["En Foosha, los días de fiesta,", "juntaban todas las mesas", "en una sola, larguísima."],
        ["Yo me metía por debajo y salía", "donde estuviera la carne.", "", "Algún día tendré una mesa así",
         "en mi propio barco."]]),
    (vela, [(LUFFY, 76, 182, 2, 12), (MAKINO, 196, 182, 3, 8)], "Una sola vela", [
        ["Makino: Solo me queda una vela.", "Vas a tener que pedir", "un deseo muy bien pensado.",
         "", "Luffy: ¿Cabe un barco?"],
        ["Makino: Cabe lo que quieras,", "pero sopla sin escupir.", "", "Luffy: Entonces, un barco",
         "lleno de gente y de carne."]]),
    (huellas, [("npc/camper.png", 150, 172, 3, 4)], "Catorce caídas", [
        ["Chopper: La primera vez que", "anduve a dos patas me caí", "catorce veces en la nieve."],
        ["Chopper: A la quince llegué", "hasta el pino.", "", "No había nadie mirando...",
         "Ahora sí. ¡Y no miréis tanto!"]]),
    (atardecer, [(LUFFY, 92, 178, 2, 12), (MAKINO, 172, 178, 3, 8)], "La cantimplora", [
        ["Un verano, Foosha se quedó", "sin lluvia dos semanas.", "", "Makino: La cantimplora se pasa",
         "antes de beber, Luffy."],
        ["Luffy: ¿Y si no queda para mí?", "Makino: Quedará, porque otro", "te la pasará a ti.", "",
         "En el desierto me acordé."]]),
    (prado, [(LUFFY, 96, 176, 2, 4), (MAKINO, 180, 172, 3, 8)], "La nube con forma de isla", [
        ["Una tarde vi una nube", "igualita que una isla,", "con su playa y todo.", "",
         "Luffy: ¡Makino, hay tierra arriba!"],
        ["Makino: Pues algún día subes", "y me cuentas cómo es.", "", "No se rió. Por eso me",
         "acuerdo tan bien."]]),
    (cuarto, [(LUFFY, 100, 180, 2, 4), (MAKINO, 180, 180, 3, 8)], "Contar los truenos", [
        ["Una noche de tormenta", "no había quien durmiera.", "", "Makino: Cuenta despacio entre",
         "el relámpago y el trueno."],
        ["Luffy: ¡Uno, dos... tres!", "Makino: Si el número crece,", "es que ya se va.", "",
         "Desde entonces, cuento."]]),
    (noche, [(LUFFY, 96, 162, 2, 4), (MAKINO, 172, 166, 3, 8)], "La luz de la ventana", [
        ["Makino dejaba un farol", "encendido en la ventana", "hasta que volvía el último bote.", "",
         "Luffy: ¿Y si no vuelve nadie?"],
        ["Makino: Entonces se apaga", "cuando sale el sol.", "Y esa noche se enciende otra vez.", "",
         "Todo puerto necesita una luz."]]),
    (prado, [(LUFFY, 96, 176, 2, 12), (MAKINO, 172, 176, 3, 8)], "A tres piernas", [
        ["En las fiestas de Foosha había", "carreras a tres piernas.", "", "Makino me ató el tobillo",
         "al suyo."],
        ["Luffy: ¡Corre más!", "Makino: Si corres solo,", "nos caemos los dos.", "",
         "Quedamos terceros. De tres."]]),
    (noche, [(LUFFY, 112, 162, 3, 4)], "El final del mar", [
        ["Una noche soñé que llegaba", "al final del mar.", "", "Y justo antes de ver qué había,",
         "me desperté."],
        ["Makino: Mejor así.", "Lo que se ve dormido", "no cuenta.", "",
         "Así que habrá que ir despierto."]]),
    (puerto, [(LUFFY, 92, 178, 2, 12), (MAKINO, 172, 176, 3, 8)], "Las reglas de las chapas", [
        ["En el muelle jugábamos a las", "chapas. El mayor cambiaba las", "reglas cuando perdía.", "",
         "Luffy: ¡Así no vale!"],
        ["Makino: Pues juega a ganar", "sin hacer lo mismo que él.", "", "Perdí tres chapas. Pero no",
         "cambié ni una regla."]]),
    (cocina, [(LUFFY, 108, 180, 2, 4), (MAKINO, 186, 180, 3, 8)], "Un trozo de hielo", [
        ["Un agosto, un barco del norte", "trajo hielo a la taberna.", "", "Makino me dio un trozo",
         "envuelto en un paño."],
        ["Quise guardarlo para enseñarlo", "al volver del monte.", "", "Makino: Lo frío no se guarda,",
         "Luffy. Se comparte."]]),
    (puerto, [(LUFFY, 98, 178, 2, 12), (MAKINO, 170, 178, 3, 8)], "El barquito de corcho", [
        ["Hice un barco con un corcho y", "lo eché al agua del muelle.", "Volcó a la primera.", "",
         "Luffy: Está mal hecho el mar."],
        ["Makino: Prueba con una piedrita", "atada debajo.", "", "A la sexta flotó. Se fue tan",
         "lejos que lo perdí de vista."]]),
    (noche, [(LUFFY, 108, 162, 3, 4), (MAKINO, 160, 166, 3, 8)], "La puerta que chirría", [
        ["La puerta de la taberna", "chirriaba. Makino nunca quiso", "engrasarla.", "",
         "Luffy: ¡Suena a gato!"],
        ["Makino: Así sé que alguien ha", "vuelto a casa sin tener que", "levantar la vista.", "",
         "Desde entonces la abro fuerte."]]),
    (prado, [(LUFFY, 120, 172, 3, 4)], "La cometa", [
        ["Una tarde de mucho viento.", "", "Luffy: ¡Si la suelto se va", "a otra isla!"],
        ["Makino: Pues no la sueltes.", "Luffy: Es que quiere ir.", "",
         "Me quedé sin cometa.", "Ella sí que llegó lejos."]]),
    (cocina, [(MAKINO, 110, 170, 3, 4), (LUFFY, 168, 176, 2, 8)], "La sopa fría", [
        ["Volví tardísimo y la sopa", "ya estaba fría.", "", "Makino: Te la caliento."],
        ["Luffy: Fría también está rica.", "Makino: Mentiroso.", "",
         "Me la calentó igual y se sentó", "conmigo sin decir nada."]]),
    (prado, [(LUFFY, 120, 172, 3, 4)], "Las visitas del abuelo", [
        ["En Foosha había un día raro:", "cuando venía el abuelo.", "",
         "Garp: ¡Firme! Que voy a ver", "cuánto has crecido."],
        ["Luffy: ¿Y mis regalos?", "Garp: Un saco de piedras.", "",
         "Luffy: ...", "Garp: Para los brazos."]]),
    (noche, [(LUFFY, 108, 162, 3, 4), (MAKINO, 160, 166, 3, 8)], "La primera helada", [
        ["Una mañana la fuente del", "pueblo amaneció con hielo.", "",
         "Luffy: ¡Está dura!"],
        ["Makino: No la chupes.", "", "Demasiado tarde.",
         "Me quedé pegado un buen rato."]]),
    (cocina, [(MAKINO, 110, 170, 3, 4), (LUFFY, 168, 176, 2, 8)], "El trapo bordado", [
        ["Makino bordó mi nombre en un", "trapo viejo de la taberna.", "",
         "Luffy: ¿Es una bandera?"],
        ["Makino: Si tú quieres, sí.", "",
         "La até a un palo y conquisté", "todo el patio de atrás."]]),
    (noche, [(LUFFY, 112, 164, 3, 4), (MAKINO, 158, 166, 3, 8)], "La linterna de casa", [
        ["Una noche me perdí detrás del", "molino. No se veía nada.", "",
         "Luffy: ¡No tengo miedo!"],
        ["Makino encendió una linterna.", "", "Makino: Yo sí tenía.",
         "Volvimos cantando bajito."]]),
    (cuarto, [(LUFFY, 120, 170, 3, 4), (MAKINO, 172, 170, 3, 8)], "El monstruo del arcón", [
        ["Algo golpeaba dentro del arcón", "de la taberna.", "",
         "Luffy: ¡Sal y pelea!"],
        ["Era el gato de la vecina.", "", "Makino: Buen combate, capitán.",
         "Has ganado por aburrimiento."]]),
    (prado, [(MAKINO, 110, 170, 3, 4), (LUFFY, 168, 176, 2, 8)], "El flotador de corcho", [
        ["Un verano Makino me ató un", "corcho enorme a la cintura.", "",
         "Luffy: ¡Mira, floto!"],
        ["Makino: Flotas. Nadar ya es", "otra cosa.", "", "Luffy: Pues tú no sueltes la",
         "cuerda.", "No la soltó en toda la tarde."]]),
    (prado, [(LUFFY, 120, 172, 2, 12), (MAKINO, 176, 172, 3, 8)], "Pompas en el patio", [
        ["Makino hacía pompas con el agua", "de fregar y yo las perseguía.", "", "Luffy: ¡Esa es mía!"],
        ["Makino: Se rompen si las agarras.", "", "Luffy: Entonces la sigo hasta",
         "donde llegue.", "Llegó hasta el tejado."]]),
    (noche, [(LUFFY, 96, 162, 3, 4), (MAKINO, 160, 168, 2, 8)], "El farol encendido", [
        ["Una noche no volví a la hora.", "Me había perdido a dos calles.", "",
         "Vi un farol en la puerta."],
        ["Makino: No estaba preocupada.", "Solo me apetecía aire.", "", "Luffy: Llevas dos horas fuera.",
         "Makino: Pues mucho aire."]]),
]


def _muneco(phg, ruta, fotograma):
    im = Image.open(os.path.join(phg, "files", "fielddata", "field_sprites", ruta))
    assert im.mode == "P", ruta
    idx = np.array(im.crop((0, fotograma * 32, 32, fotograma * 32 + 32)))
    rgba = np.array(im.crop((0, fotograma * 32, 32, fotograma * 32 + 32)).convert("RGBA"))
    rgba[..., 3] = np.where(idx == 0, 0, 255)
    return Image.fromarray(rgba)


# los arcos de los paquetes 28 en adelante traen el suyo por jefe: (decorado, gente, título, páginas)
for _a in arcos.LISTA:
    for _decorado, _gente, _titulo, _paginas in getattr(_a.mod, "RECUERDOS", ()):
        RECUERDOS.append((globals()[_decorado], [(LUFFY if q == "luffy" else "npc/op_%s.png" % q, *r) for q, *r in _gente],
                          _titulo, [arcos.linea(p, 29) for p in _paginas]))


def _sepia(im):
    """A la tinta del recuerdo, con las esquinas quemadas como una foto vieja."""
    a = np.array(im.convert("RGB")).astype(float)
    luz = a @ np.array((0.3, 0.55, 0.15))
    y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    lejos = np.sqrt(((x - 127.5) / 150) ** 2 + ((y - 95.5) / 118) ** 2)
    luz = luz * (1.0 - np.clip(lejos - 0.72, 0, 1) * 0.9)
    trama = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0   # sin anillos
    nivel = (luz / 255 * 1.08) * (len(RAMPA) - 1) + np.where(lejos > 0.72, trama[y % 4, x % 4], 0.5)
    nivel = np.clip(nivel, 0, len(RAMPA) - 1).astype(int)
    return np.array(RAMPA, np.uint8)[nivel]


def estampa(phg, k):
    decorado, gente, _, _ = RECUERDOS[k]
    im = Image.new("RGB", (256, 192))
    decorado(ImageDraw.Draw(im))
    im = im.convert("RGBA")
    for ruta, x, pies, aumento, fotograma in gente:
        m = _muneco(phg, ruta, fotograma).resize((32 * aumento, 32 * aumento), Image.NEAREST)
        caja = m.getbbox()
        d = ImageDraw.Draw(im)
        ancho = (caja[2] - caja[0]) // 2
        d.ellipse((x - ancho, pies - 3 * aumento, x + ancho, pies + 2 * aumento), fill=(52, 40, 32, 255))
        im.alpha_composite(m, (x - (caja[0] + caja[2]) // 2, pies - caja[3]))
    a = _sepia(im)
    out = Image.fromarray(a).convert("RGBA")
    d = ImageDraw.Draw(out)                                    # el borde de la estampa
    d.rectangle((0, 0, 255, 191), outline=RAMPA[13] + (255,), width=5)
    d.rectangle((5, 5, 250, 186), outline=RAMPA[2] + (255,), width=1)
    return out


def pagina(k, n):
    """El pergamino de abajo con la página n del recuerdo k."""
    titulo, paginas = RECUERDOS[k][2], RECUERDOS[k][3]
    im = Image.new("RGB", (256, 192), RAMPA[12])
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    r = random.Random(7)
    for _ in range(500):
        d.point((r.randrange(256), r.randrange(192)), RAMPA[11])
    d.rectangle((2, 2, 253, 189), outline=RAMPA[3], width=3)
    d.rectangle((7, 7, 248, 184), outline=RAMPA[7])
    grande = ImageFont.truetype(NEGRITA, 13)
    f = ImageFont.truetype(NEGRITA, 12)
    ancho = int(d.textlength(titulo, font=grande))
    d.text((128 - ancho // 2, 16), titulo, font=grande, fill=RAMPA[1])
    d.line((128 - ancho // 2 - 14, 36, 128 + ancho // 2 + 14, 36), fill=RAMPA[6])
    lineas = paginas[n]
    y = 104 - len(lineas) * 10
    for linea in lineas:
        assert d.textlength(linea, font=f) <= 232, linea
        d.text((16, y), linea, font=f, fill=RAMPA[1])
        y += 21
    d.polygon((232, 170, 242, 170, 237, 176), fill=RAMPA[2])
    d.text((16, 166), "%d / %d" % (n + 1, len(paginas)), font=ImageFont.truetype(NEGRITA, 10), fill=RAMPA[5])
    return im.convert("RGBA")


def capas(phg):
    """Por cada recuerdo: la estampa y sus dos páginas."""
    m = []
    for k, r in enumerate(RECUERDOS):
        assert len(r[3]) == 2
        m.append(viaje.capa(estampa(phg, k), 0))
        m += [viaje.capa(pagina(k, n), 0) for n in range(2)]
    return m


# ---------------------------------------------------------------- el juego
CODIGO = r"""
// ---- One-Piecemon: recuerdos (op_tools/heartgold/recuerdos.py) ----
#define OP_RECUERDO_PRIMERO %(primero)d
#define OP_RECUERDO_PAGINAS 2
#define OP_RECUERDO_ESPERA 20

typedef struct OpRecuerdoWork {
    BgConfig *bg; // primero, como en OpViajeWork: lo usa OpViaje_VBlank
    int t;
    int pagina;
} OpRecuerdoWork;

static void OpRecuerdo_Pagina(OpRecuerdoWork *work, u16 cual, int capaBg, int miembro) {
    NARC *narc = NARC_New(NARC_a_0_0_7, OP_VIAJE_HEAP);
    OpViaje_Cargar(work->bg, narc, OP_RECUERDO_PRIMERO + cual * (1 + OP_RECUERDO_PAGINAS) + miembro, capaBg, 0);
    NARC_Delete(narc);
}

static BOOL OpRecuerdo_Init(OverlayManager *man, int *state) {
    OpViajeArgs *args = OverlayManager_GetArgs(man);
    OpRecuerdoWork *work;

    Main_SetVBlankIntrCB(NULL, NULL);
    Main_SetHBlankIntrCB(NULL, NULL);
    GfGfx_DisableEngineAPlanes();
    GfGfx_DisableEngineBPlanes();
    GX_SetVisiblePlane(0);
    GXS_SetVisiblePlane(0);

    Heap_Create(HEAP_ID_3, OP_VIAJE_HEAP, 0x30000);
    work = OverlayManager_CreateAndGetData(man, sizeof(OpRecuerdoWork), OP_VIAJE_HEAP);
    work->t = 0;
    work->pagina = 0;

    gSystem.screensFlipped = FALSE;
    GfGfx_SwapDisplay();
    G2_BlendNone();
    G2S_BlendNone();
    GX_SetVisibleWnd(GX_WNDMASK_NONE);
    GXS_SetVisibleWnd(0);
    GfGfx_SetBanks(&sOpViajeBanks);
    work->bg = BgConfig_Alloc(OP_VIAJE_HEAP);
    SetBothScreensModesAndDisable(&sOpViajeModes);
    InitBgFromTemplate(work->bg, GF_BG_LYR_MAIN_0, &sOpViajeCapas[0], GF_BG_TYPE_TEXT);
    InitBgFromTemplate(work->bg, GF_BG_LYR_SUB_0, &sOpViajeAbajo[0], GF_BG_TYPE_TEXT);
    OpRecuerdo_Pagina(work, args->origen, GF_BG_LYR_MAIN_0, 0);
    OpRecuerdo_Pagina(work, args->origen, GF_BG_LYR_SUB_0, 1);

    DoScheduledBgGpuUpdates(work->bg);
    Main_SetVBlankIntrCB(OpViaje_VBlank, work);
    GfGfx_BothDispOn();
    PlayBGM(SEQ_GS_E_MINAKI);
    BeginNormalPaletteFade(FADE_BOTH_SCREENS, FADE_TYPE_BRIGHTNESS_IN, FADE_TYPE_BRIGHTNESS_IN, RGB_WHITE, 24, 1, OP_VIAJE_HEAP);
    return TRUE;
}

static BOOL OpRecuerdo_Main(OverlayManager *man, int *state) {
    OpRecuerdoWork *work = OverlayManager_GetData(man);
    OpViajeArgs *args = OverlayManager_GetArgs(man);

    switch (*state) {
    case 0:
        if (!IsPaletteFadeFinished()) {
            return FALSE;
        }
        if (++work->t < OP_RECUERDO_ESPERA || !(gSystem.newKeys & (PAD_BUTTON_A | PAD_BUTTON_B))) {
            return FALSE;
        }
        PlaySE(SEQ_SE_DP_SELECT);
        work->t = 0;
        if (++work->pagina < OP_RECUERDO_PAGINAS) {
            OpRecuerdo_Pagina(work, args->origen, GF_BG_LYR_SUB_0, 1 + work->pagina);
            return FALSE;
        }
        BeginNormalPaletteFade(FADE_BOTH_SCREENS, FADE_TYPE_BRIGHTNESS_OUT, FADE_TYPE_BRIGHTNESS_OUT, RGB_WHITE, 24, 1, OP_VIAJE_HEAP);
        *state = 1;
        return FALSE;
    default:
        return IsPaletteFadeFinished();
    }
}

static BOOL OpRecuerdo_Exit(OverlayManager *man, int *state) {
    OpRecuerdoWork *work = OverlayManager_GetData(man);

    Main_SetVBlankIntrCB(NULL, NULL);
    GfGfx_DisableEngineAPlanes();
    GfGfx_DisableEngineBPlanes();
    FreeBgTilemapBuffer(work->bg, GF_BG_LYR_MAIN_0);
    FreeBgTilemapBuffer(work->bg, GF_BG_LYR_SUB_0);
    Heap_Free(work->bg);
    OverlayManager_FreeData(man);
    Heap_Destroy(OP_VIAJE_HEAP);
    return TRUE;
}

static const OverlayManagerTemplate sOpRecuerdoApp = { OpRecuerdo_Init, OpRecuerdo_Main, OpRecuerdo_Exit, FS_OVERLAY_ID_NONE };

BOOL ScrCmd_OpRecuerdo(ScriptContext *ctx) {
    u16 cual = ScriptGetVar(ctx);
    OpViajeArgs **work = FieldSysGetAttrAddr(ctx->fieldSystem, SCRIPTENV_RUNNING_APP_DATA);

    *work = Heap_Alloc(HEAP_ID_FIELD2, sizeof(OpViajeArgs));
    (*work)->origen = cual;
    (*work)->destino = 0;
    FieldSystem_LaunchApplication(ctx->fieldSystem, &sOpRecuerdoApp, *work);
    SetupNativeScript(ctx, ScrNative_WaitApplication_DestroyTaskData);
    return TRUE;
}
"""


def instalar(phg):
    ruta = os.path.join(phg, "files", "a", "0", "0", "7")
    miembros, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    miembros = [bytes(x) for x in miembros]
    primero = len(miembros)
    miembros += capas(phg)
    open(ruta, "wb").write(nsbmd.narc_escribir(miembros, fnt))

    ruta = os.path.join(phg, "src", "data", "fieldmap", "script_cmd_table.h")
    with open(ruta) as f:
        t = f.read()
    ini = t.index("gScriptCmdTable[] = {")
    fin = t.index("\n};", ini)
    cuerpo = re.sub(r"//[^\n]*|/\*.*?\*/", "", t[t.index("{", ini) + 1:fin], flags=re.S)
    opcode = sum(1 for x in cuerpo.split(",") if x.strip())
    t = t[:fin] + "\n    ScrCmd_OpRecuerdo," + t[fin:]
    ini = t.index("const ScrCmdFunc gScriptCmdTable[]")
    t = t[:ini] + "BOOL ScrCmd_OpRecuerdo(ScriptContext *ctx);\n\n" + t[ini:]
    with open(ruta, "w") as f:
        f.write(t)

    ruta = os.path.join(phg, "asm", "macros", "script.inc")
    with open(ruta) as f:
        t = f.read()
    fin = t.rindex("\t.endif // ASM_SCRIPT_INC") if "\t.endif // ASM_SCRIPT_INC" in t else t.rindex(".endif")
    macro = "\t.macro OpRecuerdo cual\n\t.short %d\n\t.short \\cual\n\t.endm\n\n" % opcode
    with open(ruta, "w") as f:
        f.write(t[:fin] + macro + t[fin:])

    ruta = os.path.join(phg, "src", "scrcmd_c.c")
    with open(ruta) as f:
        t = f.read()
    assert "ScrCmd_OpViaje" in t, "recuerdos.py va después de viaje.py"
    if '#include "unk_02005D10.h"' not in t:          # PlaySE
        primera = t.index("#include ")
        t = t[:primera] + '#include "unk_02005D10.h"\n' + t[primera:]
    with open(ruta, "w") as f:
        f.write(t + CODIGO % dict(primero=primero))
    print("recuerdos: %d escenas, comando %d" % (len(RECUERDOS), opcode))


if __name__ == "__main__":
    if sys.argv[1] == "vista":
        hoja = Image.new("RGB", (4 * 258, ((len(RECUERDOS) + 3) // 4) * 3 * 194), "black")
        for k in range(len(RECUERDOS)):
            x, y = (k % 4) * 258, (k // 4) * 3 * 194
            for j, im in enumerate((estampa(sys.argv[2], k), pagina(k, 0), pagina(k, 1))):
                hoja.paste(im.convert("RGB"), (x, y + j * 194))
        hoja.save(sys.argv[3])
    else:
        instalar(sys.argv[1])
