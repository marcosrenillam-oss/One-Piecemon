#!/usr/bin/env python3
"""Música propia de One-Piecemon: una pieza para cada momento, compuestas aquí y tocadas con los instrumentos que
ya trae el juego. Se escriben como secuencias SSEQ dentro de gs_sound_data.sdat y cada una ocupa el
número de secuencia de una canción del juego, así que suena sola en su mapa o en su combate.

    python3 musica.py CARPETA_DE_POKEHEARTGOLD                  # las instala
    python3 musica.py escucha CARPETA_DE_POKEHEARTGOLD SALIDA   # WAV de cada una en la carpeta SALIDA

La notación: melodía en corcheas ("A4:2" es La de la 4ª octava durante dos corcheas, "r" silencio),
un acorde por compás (o dos separados por coma) y estilos de acompañamiento, bajo y batería.
"""
import os
import re
import struct
import sys

import arcos
import combate

TICKS = 24          # una corchea

# ---------------------------------------------------------------- instrumentos del banco común
PIANO, MARIMBA, CAMPANA, PIZZ, GUITARRA = 0, 3, 5, 10, 14
BAJO_PUA, TUBA, BAJO, CUERDAS, TROMPETA, METALES = 19, 20, 22, 23, 29, 30
ACORDEON, CLARINETE, OBOE, FLAUTA, BATERIA = 32, 33, 34, 35, 39

NOTAS = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7,
         "G#": 8, "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11}
ACORDES = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "dim": (0, 3, 6, 9)}
GOLPES = {"bombo": 36, "caja": 38, "aro": 37, "charles": 42, "abierto": 46, "plato": 49, "pandereta": 54}


def altura(nombre):
    return NOTAS[nombre[:-1]] + 12 * (int(nombre[-1]) + 1)


def acorde(nombre):
    """-> (raíz 0..11, intervalos)"""
    raiz = nombre[:2] if len(nombre) > 1 and nombre[1] in "#b" else nombre[:1]
    return NOTAS[raiz], ACORDES[nombre[len(raiz):]]


def voces(nombre, suelo=55):
    """Las notas del acorde apretadas a partir de `suelo`, para que no salte de octava."""
    r, iv = acorde(nombre)
    return sorted(suelo + (r + i - suelo) % 12 for i in iv)


def grave(nombre, suelo=36):
    r, _ = acorde(nombre)
    return suelo + (r - suelo) % 12


# ---------------------------------------------------------------- las partes
# cada una devuelve [(inicio en ticks, duración sonando, nota, fuerza)]

def melodia(compases, por_compas, swing=False, ligado=0.92):
    notas, t = [], 0
    for n, compas in enumerate(compases):
        usado = 0
        for ficha in compas.split():
            nota, largo = ficha.split(":")
            largo = int(largo)
            if nota != "r":
                ini, fin = _swing(usado, swing), _swing(usado + largo, swing)
                fuerza = 112 if usado % por_compas == 0 else 100
                notas.append((t + ini, max(6, int((fin - ini) * ligado)), altura(nota), fuerza))
            usado += largo
        assert usado == por_compas, "compás %d: %d corcheas (%s)" % (n + 1, usado, compas)
        t += por_compas * TICKS
    return notas


def _swing(corchea, swing):
    t = corchea * TICKS
    return t + TICKS // 3 if swing and corchea % 2 else t


def _trozos(compas, por_compas):
    """Acordes de un compás: [(corchea inicial, corcheas, nombre)]."""
    nombres = compas.split(",")
    largo = por_compas // len(nombres)
    return [(i * largo, largo, a) for i, a in enumerate(nombres)]


def acompana(estilo, acordes, por_compas, swing=False):
    notas = []
    for n, compas in enumerate(acordes):
        base = n * por_compas * TICKS
        for ini, largo, a in _trozos(compas, por_compas):
            v = voces(a)

            def toca(corchea, dura, cuales, fuerza):
                for nota in cuales:
                    notas.append((base + _swing(ini + corchea, swing), int(dura * TICKS), nota, fuerza))

            if estilo == "arpegio":
                subida = v + [v[0] + 12] + v[::-1]
                for i in range(largo):
                    toca(i, 1.6, [subida[i % len(subida)]], 92 if i == 0 else 76)
            elif estilo == "contratiempo":
                for i in range(1, largo, 2):
                    toca(i, 0.7, v, 82)
            elif estilo == "vals":
                for i in range(2, largo, 2):
                    toca(i, 1.2, v, 78)
            elif estilo == "seis":              # chun-ta-ta en 6/8
                for i in range(largo):
                    if i % 3:
                        toca(i, 0.8, v, 74 if i % 3 == 1 else 68)
            elif estilo == "comping":
                for i, d in ((0, 1.5), (3, 0.8), (6, 1.0)):
                    if i < largo:
                        toca(i, d, v, 80)
            elif estilo == "ataques":
                for i in (0, 3, 6):
                    if i < largo:
                        toca(i, 0.9, v, 96)
            else:                               # colchón
                toca(0, largo * 0.98, v, 70)
    return notas


def bajo(estilo, acordes, por_compas, swing=False):
    notas = []
    for n, compas in enumerate(acordes):
        base = n * por_compas * TICKS
        trozos = _trozos(compas, por_compas)
        for ini, largo, a in trozos:
            r, iv = acorde(a)
            f = grave(a)
            quinta = f + iv[2] if f + iv[2] < 50 else f + iv[2] - 12

            def toca(corchea, dura, nota, fuerza=104):
                notas.append((base + _swing(ini + corchea, swing), int(dura * TICKS), nota, fuerza))

            if estilo == "pasos":               # fundamental y quinta
                for i in range(0, largo, 4):
                    toca(i, 1.8, f)
                    if i + 2 < largo:
                        toca(i + 2, 1.6, quinta, 92)
            elif estilo == "vals":
                toca(0, 1.7, f if n % 2 == 0 else quinta)
            elif estilo == "seis":
                toca(0, 2.4, f)
                toca(3, 2.2, quinta, 90)
            elif estilo == "caminando":
                paso = [f, f + iv[1], f + iv[2], f + iv[1] + 12 if len(iv) < 4 else f + iv[3]]
                for i in range(0, largo, 2):
                    toca(i, 1.7, paso[i // 2 % 4], 100)
            elif estilo == "corcheas":
                for i in range(largo):
                    toca(i, 0.8, f + 12 if i % 4 == 3 else f, 108 if i % 2 == 0 else 90)
            elif estilo == "isla":
                for i, d, nota in ((0, 2.5, f), (3, 0.9, quinta), (4, 1.8, f + 12), (6, 1.6, quinta)):
                    if i < largo:
                        toca(i, d, nota)
            elif estilo == "acecho":
                for i, nota in ((0, f), (1, f), (3, f + 1), (4, f), (6, quinta)):
                    if i < largo:
                        toca(i, 0.8, nota)
            else:                               # largo
                toca(0, largo * 0.95, f, 90)
    return notas


def bateria(patron, compases, por_compas, swing=False):
    notas = []
    for n in range(compases):
        for golpe, dibujo in patron.items():
            assert len(dibujo) == por_compas, (golpe, dibujo)
            for i, c in enumerate(dibujo):
                if c != ".":
                    notas.append((n * por_compas * TICKS + _swing(i, swing), 20, GOLPES[golpe], 108 if c == "X" else 76))
        if n % 8 == 0 and "plato" not in patron and patron:
            notas.append((n * por_compas * TICKS, 40, GOLPES["plato"], 80))
    return notas


# ---------------------------------------------------------------- las canciones
def cancion(bpm, por_compas, acordes, mel, instrumentos, estilo, linea, golpes, seq, volumen=100,
            swing=False, ligado=0.92, doblar=None, bucle=True):
    return dict(bucle=bucle, bpm=bpm, por=por_compas, acordes=acordes.split(), melodia=[c.strip() for c in mel.split("|")],
                ins=instrumentos, estilo=estilo, bajo=linea, golpes=golpes, seq=seq, volumen=volumen,
                swing=swing, ligado=ligado, doblar=doblar)


CANCIONES = {
    "principal": cancion(
        118, 8, "C G Am F C G F G F G Em Am Dm G C G",
        "G4:1 C5:1 E5:2 G5:3 E5:1 | D5:2 G5:2 B5:4 | C6:2 B5:1 A5:1 E5:2 A5:2 | A5:2 G5:1 F5:1 C5:4 |"
        "E5:2 G5:2 C6:3 D6:1 | D6:2 B5:2 G5:4 | A5:1 B5:1 C6:2 A5:2 F5:2 | G5:6 r:2 |"
        "A5:3 F5:1 C6:4 | B5:3 G5:1 D6:4 | E6:2 D6:1 C6:1 B5:2 G5:2 | C6:4 A5:4 |"
        "D5:2 F5:2 A5:2 D6:2 | B5:2 G5:2 D5:2 G5:2 | C6:6 G5:2 | B5:2 A5:2 G5:2 D5:2",
        (TROMPETA, CUERDAS, BAJO), "ataques", "corcheas",
        {"bombo": "X...X...", "caja": "..x...x.", "charles": "xxxxxxxx"}, ["POKEMON_THEME", "TITLE"], doblar=METALES),
    "aldea": cancion(
        104, 8, "F C Dm Bb F C Bb C Bb C Am Dm Gm C F C",
        "A4:2 C5:2 F5:3 E5:1 | G5:2 E5:2 C5:4 | F5:2 A5:2 G5:1 F5:1 E5:1 D5:1 | D5:2 F5:2 A#4:4 |"
        "C5:2 F5:2 A5:3 G5:1 | E5:2 G5:2 C6:4 | Bb5:2 A5:1 G5:1 F5:2 D5:2 | G5:4 r:2 C5:2 |"
        "D5:3 E5:1 F5:2 Bb5:2 | G5:2 E5:2 C5:2 E5:2 | A5:3 G5:1 E5:2 C5:2 | F5:2 D5:2 A4:4 |"
        "Bb4:2 D5:2 G5:2 Bb5:2 | A5:2 G5:2 E5:2 G5:2 | F5:4 A5:2 C6:2 | G5:2 E5:2 D5:2 C5:2",
        (FLAUTA, GUITARRA, BAJO_PUA), "arpegio", "pasos",
        {"pandereta": "..x...x."}, ["T_WAKABA"]),
    "rumbo": cancion(
        150, 6, "D A Bm G D A G A G D Em A Bm G A D",
        "A4:2 D5:1 F#5:3 | E5:2 C#5:1 A4:3 | B4:2 D5:1 F#5:2 G5:1 | G5:3 D5:3 |"
        "F#5:2 A5:1 D6:3 | C#6:2 B5:1 A5:3 | B5:2 G5:1 E5:2 D5:1 | E5:6 |"
        "G5:2 B5:1 D6:3 | A5:2 F#5:1 D5:3 | E5:2 G5:1 B5:2 A5:1 | A5:3 E5:3 |"
        "F#5:2 B5:1 D6:2 C#6:1 | B5:2 G5:1 D5:3 | E5:2 A5:1 C#6:2 E6:1 | D6:6",
        (TROMPETA, CUERDAS, BAJO), "seis", "seis",
        {"bombo": "X..x..", "caja": "...x..", "charles": "xxxxxx"}, ["NAMINORI"], doblar=FLAUTA),
    "cubierta": cancion(
        126, 8, "Am Am Dm E Am F E E F G C Am Dm Am E Am",
        "A4:1 C5:1 E5:1 C5:1 A4:2 E5:2 | D#5:1 E5:1 D#5:1 E5:1 C5:2 A4:2 | D5:1 F5:1 A5:1 F5:1 D5:2 A5:2 |"
        "G#5:2 F5:1 E5:1 B4:4 | E5:1 E5:1 A5:2 G5:1 E5:1 C5:2 | F5:1 F5:1 A5:2 G5:1 F5:1 C5:2 |"
        "B4:1 D5:1 F5:1 G#5:1 B5:2 G#5:2 | E5:4 r:4 |"
        "A5:2 F5:2 C5:2 F5:2 | B5:2 G5:2 D5:2 G5:2 | C6:3 B5:1 G5:2 E5:2 | A5:4 E5:4 |"
        "F5:1 E5:1 D5:1 E5:1 F5:2 A5:2 | E5:1 D5:1 C5:1 D5:1 E5:2 A5:2 | G#5:1 A5:1 B5:1 G#5:1 E5:2 D5:2 |"
        "A4:4 r:2 E4:2",
        (CLARINETE, PIANO, TUBA), "contratiempo", "pasos",
        {"bombo": "X...X...", "aro": "..x...x.", "charles": "x.x.x.xx"}, ["C_YOSHINO"], ligado=0.7),
    "cuartel": cancion(
        112, 8, "Bb F Gm Eb Bb F Eb F Gm D Gm Cm Eb Bb F Bb",
        "Bb4:2 Bb4:1 C5:1 D5:2 F5:2 | F5:3 Eb5:1 C5:2 A4:2 | Bb4:2 D5:2 G5:3 F5:1 | Eb5:2 G5:2 Bb5:4 |"
        "D5:2 D5:1 Eb5:1 F5:2 Bb5:2 | A5:3 G5:1 F5:2 C5:2 | Eb5:1 F5:1 G5:2 Bb5:2 G5:2 | F5:4 r:4 |"
        "G5:2 Bb5:2 A5:1 G5:1 D5:2 | F#5:2 A5:2 D5:4 | Bb5:3 A5:1 G5:2 D5:2 | Eb5:2 G5:2 C6:4 |"
        "Bb5:2 G5:1 G5:1 Eb5:2 G5:2 | F5:2 D5:1 D5:1 Bb4:2 D5:2 | C5:2 F5:2 A5:2 C6:2 | Bb5:4 F5:2 Bb4:2",
        (TROMPETA, METALES, TUBA), "contratiempo", "pasos",
        {"bombo": "X...X...", "caja": "x.xxx.xx"}, ["C_KIKYOU"], ligado=0.8),
    "circo": cancion(
        168, 6, "C C G7 G7 Dm G7 C G F F C C D7 D7 G7 C",
        "E5:2 G5:2 C6:2 | B5:1 C6:1 B5:1 A5:1 G5:2 | F5:2 G5:2 B5:2 | D6:4 r:2 |"
        "F5:2 A5:2 D6:2 | C6:1 B5:1 A5:1 G5:1 F5:2 | E5:1 F5:1 G5:1 F#5:1 G5:2 | D5:4 r:2 |"
        "A5:2 C6:2 F6:2 | E6:1 D6:1 C6:1 Bb5:1 A5:2 | G5:2 C6:2 E6:2 | D6:1 C6:1 B5:1 C6:1 G5:2 |"
        "F#5:2 A5:2 D6:2 | C6:2 B5:2 A5:2 | B5:1 C6:1 D6:1 C6:1 B5:2 | C6:4 r:2",
        (ACORDEON, PIZZ, TUBA), "vals", "vals",
        {"bombo": "X.....", "aro": "..x.x.", "pandereta": "..x.x."}, ["T_HIWADA"], ligado=0.85),
    "jardin": cancion(
        90, 8, "G Em C D G Bm C D Em C G D Am Bm C D",
        "B4:2 D5:2 G5:4 | F#5:1 G5:1 F#5:1 E5:1 B4:4 | C5:2 E5:2 G5:3 E5:1 | F#5:4 A4:4 |"
        "B4:2 D5:2 B5:4 | A5:1 B5:1 A5:1 F#5:1 D5:4 | E5:2 G5:2 C6:2 B5:2 | A5:6 r:2 |"
        "G5:3 F#5:1 E5:2 B4:2 | C5:2 G5:2 E5:4 | D5:2 G5:2 B5:3 A5:1 | F#5:4 D5:4 |"
        "E5:2 A5:2 C6:3 B5:1 | B5:2 F#5:2 D5:4 | E5:1 F#5:1 G5:2 E5:2 C5:2 | D5:6 r:2",
        (OBOE, PIZZ, BAJO_PUA), "arpegio", "largo", {}, ["C_ENJU"], ligado=0.96, doblar=None),
    "cocina": cancion(
        128, 8, "F D7 Gm C7 F D7 Gm,C7 F Bb Bdim F D7 G7 C7 F C7",
        "C5:2 F5:1 A5:1 r:1 G5:1 F5:2 | F#5:2 A5:2 C6:2 A5:2 | Bb5:1 A5:1 G5:2 r:1 D5:1 G5:2 |"
        "E5:2 G5:2 Bb5:3 G5:1 | A5:3 F5:1 C5:2 F5:2 | D5:1 F#5:1 A5:1 C6:1 B5:2 A5:2 | Bb5:2 G5:2 E5:2 C5:2 |"
        "F5:4 r:4 |"
        "D6:2 Bb5:1 F5:1 r:1 D5:1 F5:2 | D6:2 B5:1 F5:1 r:1 D5:1 G#5:2 | C6:3 A5:1 F5:2 C5:2 |"
        "D5:2 F#5:2 A5:4 | B5:1 A5:1 G5:2 F5:2 D5:2 | E5:1 F5:1 G5:1 Bb5:1 C6:4 | A5:2 G5:1 F5:3 r:2 |"
        "r:2 C5:2 E5:2 G5:2",
        (CLARINETE, PIANO, BAJO_PUA), "comping", "caminando",
        {"charles": "x.xxx.xx", "aro": "..x...x."}, ["T_CHOUJI"], swing=True),
    # Whiskey Peak: un baile de pueblo del oeste, alegre por fuera y con trampa en los bemoles
    "whiskey": cancion(
        116, 8, "Dm Dm Gm A7 Dm Bb A7 Dm F C Bb F Gm Dm A7 Dm",
        "D5:1 r:1 F5:1 A5:1 D6:2 A5:2 | F5:1 E5:1 D5:2 A4:2 D5:2 | G5:1 r:1 Bb5:1 D6:1 C6:2 Bb5:2 | A5:3 G5:1 E5:2 C#5:2 |"
        "D5:1 r:1 F5:1 A5:1 D6:3 E6:1 | F6:2 D6:2 Bb5:2 F5:2 | E5:1 G5:1 A5:2 C#6:2 E6:2 | D6:4 r:2 A4:2 |"
        "C5:2 F5:1 A5:1 C6:2 A5:2 | G5:2 E5:1 C5:1 G5:4 | F5:1 G5:1 Bb5:2 D6:2 Bb5:2 | A5:3 F5:1 C5:4 |"
        "Bb5:2 A5:1 G5:1 D5:2 G5:2 | F5:2 D5:2 A5:2 F5:2 | E5:1 F5:1 G5:1 E5:1 C#5:2 A4:2 | D5:4 r:4",
        (CLARINETE, GUITARRA, BAJO_PUA), "contratiempo", "pasos",
        {"bombo": "X...x...", "aro": "..x...x.", "pandereta": "x.x.x.xx"}, ["T_MASARA"], swing=True),
    # Little Garden: selva de otra era, tambores y una marimba que anda con cuidado
    "selva": cancion(
        104, 8, "Am Am G G Am Am F E C C G Am F G Am E",
        "A4:2 E5:1 D5:1 C5:2 A4:2 | C5:1 D5:1 E5:4 r:2 | G4:2 D5:1 C5:1 B4:2 G4:2 | B4:1 C5:1 D5:4 r:2 |"
        "A4:2 E5:1 G5:1 A5:2 E5:2 | G5:1 E5:1 D5:2 C5:2 E5:2 | F5:3 E5:1 C5:2 A4:2 | E5:4 G#4:2 B4:2 |"
        "E5:2 G5:2 C6:3 G5:1 | E5:1 G5:1 E5:1 D5:1 C5:4 | D5:2 G5:2 B5:3 G5:1 | A5:4 E5:4 |"
        "F5:2 A5:1 F5:1 C5:2 A4:2 | G5:2 B5:1 G5:1 D5:2 B4:2 | C5:1 D5:1 E5:1 G5:1 A5:4 | G#5:2 E5:2 B4:4",
        (MARIMBA, CUERDAS, BAJO_PUA), "contratiempo", "acecho",
        {"bombo": "X..xX..x", "aro": "..x...x.", "pandereta": "x.xxx.xx"}, ["D_KOUEN"], ligado=0.85),
    # Alabasta: el desierto, con la escala frigia del oasis y un paso de caravana
    "desierto": cancion(
        100, 8, "A A Bb A Dm Gm A A Dm C Bb A Gm Bb A A",
        "A4:2 Bb4:1 C#5:1 E5:3 r:1 | F5:1 E5:1 C#5:1 Bb4:1 A4:4 | Bb4:2 D5:2 F5:2 E5:1 D5:1 | C#5:6 r:2 |"
        "D5:2 E5:1 F5:1 A5:3 G5:1 | G5:2 F5:1 E5:1 D5:2 Bb4:2 | C#5:1 D5:1 E5:2 G5:1 F5:1 E5:2 | E5:4 r:4 |"
        "A5:3 Bb5:1 A5:2 F5:2 | G5:3 A5:1 G5:2 E5:2 | F5:3 G5:1 F5:2 D5:2 | E5:2 C#5:2 A4:4 |"
        "Bb4:1 D5:1 G5:2 Bb5:2 A5:1 G5:1 | F5:1 D5:1 F5:2 Bb5:4 |"
        "A5:1 G5:1 F5:1 E5:1 F5:1 E5:1 D5:1 C#5:1 | A4:4 r:4",
        (OBOE, GUITARRA, BAJO_PUA), "contratiempo", "acecho",
        {"bombo": "X..x..x.", "aro": "..x...x.", "pandereta": "x.xxx.xx"}, ["C_HANADA"], ligado=0.9),
    # el casino de la pirámide: un swing en menor, de los que huelen a trampa
    "casino": cancion(
        112, 8, "Cm Cm Fm G7 Cm Ab G7 G7 Fm Fm Cm Cm Ab Ddim G7 Cm",
        "G4:1 C5:1 Eb5:2 r:1 D5:1 C5:2 | Eb5:1 F5:1 G5:2 r:2 C5:2 | Ab5:2 F5:1 C5:1 r:1 Ab5:1 G5:2 |"
        "G5:1 F5:1 D5:1 B4:1 G4:4 | C5:2 Eb5:2 G5:2 C6:2 | C6:1 Bb5:1 Ab5:2 Eb5:4 |"
        "D5:1 F5:1 Ab5:1 G5:1 F5:2 D5:2 | B4:2 D5:2 G5:2 r:2 | F5:3 Ab5:1 C6:2 Ab5:2 | F5:1 G5:1 Ab5:2 F5:4 |"
        "Eb5:3 G5:1 C6:2 G5:2 | Eb5:1 D5:1 C5:2 G4:4 | Ab4:2 C5:2 Eb5:2 Ab5:2 | D5:2 F5:2 Ab5:2 F5:2 |"
        "G5:2 F5:1 Eb5:1 D5:2 B4:2 | C5:4 r:4",
        (CLARINETE, GUITARRA, BAJO_PUA), "contratiempo", "pasos",
        {"bombo": "X...x...", "charles": "..x...x.", "aro": "......x."}, ["C_TOKIWA"], swing=True),
    # el palacio de Alubarna: solemne y sin prisa
    "palacio": cancion(
        84, 8, "D A Bm F#m G D Em A D F#m G D Em A D D",
        "D5:4 F#5:2 A5:2 | E5:4 C#5:2 E5:2 | D5:2 F#5:2 B5:4 | A5:2 F#5:2 C#5:4 |"
        "B4:2 D5:2 G5:3 A5:1 | F#5:4 D5:4 | E5:2 G5:2 B5:2 G5:2 | A5:6 r:2 |"
        "A5:4 D6:2 A5:2 | A5:4 F#5:4 | G5:3 A5:1 B5:4 | A5:4 F#5:4 |"
        "G5:2 F#5:2 E5:2 G5:2 | C#5:2 E5:2 A5:4 | D6:6 A5:2 | D5:6 r:2",
        (METALES, CUERDAS, BAJO), "colchon", "pasos", {"bombo": "X...x...", "plato": "X......."},
        ["C_KUCHIBA"], ligado=0.97),
    # Isla de Drum: nieve que cae despacio, campanillas y una flauta que se toma su tiempo
    "nieve": cancion(
        88, 6, "Am F C G Am Dm E Am F G Em Am Dm G C E",
        "E5:4 A5:2 | C6:4 A5:2 | G5:4 E5:2 | D5:6 | E5:2 A5:2 C6:2 | F6:4 D6:2 | B5:2 G#5:2 E5:2 | A5:6 |"
        "A5:4 C6:2 | B5:4 D6:2 | G5:2 B5:2 E6:2 | C6:4 A5:2 | F5:2 A5:2 D6:2 | B5:4 G5:2 | E6:4 C6:2 | B5:6",
        (FLAUTA, CAMPANA, BAJO_PUA), "colchon", "vals", {"charles": "..x.x."}, ["C_NIBI"], ligado=0.97),
    "conomi": cancion(
        108, 8, "A D E A A F#m D E D E C#m F#m Bm E A E",
        "C#5:1 E5:1 A5:2 r:1 E5:1 C#5:2 | D5:1 F#5:1 A5:2 r:1 F#5:1 D5:2 | E5:1 G#5:1 B5:2 r:1 G#5:1 E5:2 |"
        "A5:3 E5:1 C#5:4 | E5:2 A5:1 C#6:1 r:1 B5:1 A5:2 | F#5:2 A5:1 C#6:1 r:1 B5:1 A5:2 |"
        "F#5:1 A5:1 D6:2 C#6:2 A5:2 | B5:4 r:4 |"
        "A5:3 F#5:1 D5:2 F#5:2 | G#5:3 E5:1 B4:2 E5:2 | E5:1 G#5:1 C#6:2 B5:2 G#5:2 | A5:4 F#5:4 |"
        "D5:1 F#5:1 B5:2 r:1 A5:1 F#5:2 | G#5:1 B5:1 E6:2 r:1 D6:1 B5:2 | C#6:3 B5:1 A5:2 E5:2 |"
        "E5:2 F#5:2 G#5:2 B5:2",
        (MARIMBA, GUITARRA, BAJO), "contratiempo", "isla",
        {"bombo": "x..x..x.", "aro": "..x...x.", "pandereta": "xxxxxxxx"}, ["C_TANBA"]),
    "canal": cancion(
        92, 8, "Dm Dm Bb A Dm Gm A A Bb C Dm Dm Gm Dm A Dm",
        "D4:4 F4:2 E4:2 | D4:2 A4:6 | Bb4:3 A4:1 F4:4 | E4:4 C#4:4 |"
        "D4:2 F4:2 A4:2 D5:2 | Bb4:4 G4:2 Bb4:2 | A4:2 C#5:2 E5:4 | E5:2 C#5:2 A4:4 |"
        "F5:4 D5:2 Bb4:2 | E5:4 C5:2 G4:2 | F5:3 E5:1 D5:4 | A4:4 D5:4 |"
        "G5:3 F5:1 D5:2 Bb4:2 | F5:2 D5:2 A4:4 | C#5:2 E5:2 G5:2 E5:2 | D5:6 r:2",
        (METALES, CUERDAS, BAJO), "colchon", "acecho",
        {"bombo": "X..x....", "aro": "......x.", "charles": "..x...x."}, ["KABURENJOU"], ligado=0.97),
    "puerto": cancion(
        120, 8, "Eb Bb Cm Ab Eb Bb Ab Bb Cm G Cm F Ab Eb Bb Eb",
        "G5:2 Bb5:1 G5:1 Eb5:2 Bb4:2 | D5:2 F5:2 Bb5:3 Ab5:1 | G5:2 Eb5:1 G5:1 C6:4 | C6:2 Bb5:1 Ab5:1 Eb5:4 |"
        "G5:1 Ab5:1 Bb5:2 Eb6:2 Bb5:2 | Ab5:1 Bb5:1 Ab5:1 G5:1 F5:4 | Eb5:2 Ab5:2 C6:2 Ab5:2 | Bb5:4 D5:2 F5:2 |"
        "C6:3 Bb5:1 G5:4 | B5:3 Ab5:1 G5:4 | Eb5:2 G5:2 C6:2 Eb6:2 | C6:2 A5:2 F5:4 |"
        "Ab5:2 C6:2 Eb6:3 C6:1 | Bb5:2 G5:2 Eb5:4 | F5:2 Bb5:2 D6:2 F6:2 | Eb6:4 r:4",
        (OBOE, PIANO, BAJO), "contratiempo", "pasos",
        {"bombo": "X...X...", "caja": "..x...x.", "charles": "x.x.x.x."}, ["C_KOGANE"], doblar=TROMPETA),
    "faro": cancion(
        84, 6, "C Am F G C Em F G Am Em F C Dm G C C",
        "G5:4 E5:2 | C5:4 E5:2 | A5:4 F5:2 | D5:6 | E5:2 G5:2 C6:2 | B5:4 G5:2 | A5:2 C6:2 A5:2 | G5:6 |"
        "C6:4 B5:2 | G5:4 E5:2 | F5:2 A5:2 C6:2 | E5:6 | F5:4 A5:2 | D5:2 G5:2 B5:2 | C6:6 | E5:2 D5:2 C5:2",
        (FLAUTA, CUERDAS, BAJO_PUA), "colchon", "vals", {}, ["C_FUSUBE", "C_ASAGI"], ligado=0.98),
    "taberna": cancion(
        156, 6, "G G C G G Em D D C C G Em C D G G",
        "D5:2 G5:1 B5:2 G5:1 | D5:2 B4:1 D5:3 | E5:2 G5:1 C6:2 G5:1 | B5:3 D5:3 |"
        "G5:2 B5:1 D6:2 B5:1 | E6:2 D6:1 B5:3 | A5:2 F#5:1 D5:2 F#5:1 | A5:3 r:2 D5:1 |"
        "E5:2 E5:1 G5:2 E5:1 | C6:2 B5:1 A5:3 | B5:2 B5:1 D6:2 B5:1 | G5:2 F#5:1 E5:3 |"
        "E5:2 G5:1 C6:2 E6:1 | D6:2 C6:1 A5:2 F#5:1 | G5:2 B5:1 D6:2 B5:1 | G5:3 r:3",
        (ACORDEON, GUITARRA, TUBA), "seis", "seis",
        {"bombo": "X..X..", "aro": "...x..", "pandereta": "x.xx.x"}, ["C_TAMAMUSHI"], ligado=0.82),
    "duelo": cancion(
        172, 8, "Em Em C D Em Em C B G D Am Em C D B B",
        "E5:1 E5:1 B5:2 A5:1 G5:1 F#5:1 G5:1 | E5:3 F#5:1 G5:2 B4:2 | C6:2 B5:1 A5:1 G5:2 E5:2 |"
        "F#5:1 G5:1 A5:2 D6:4 | B5:1 B5:1 E6:2 D6:1 C6:1 B5:2 | G5:2 A5:1 B5:1 E5:4 |"
        "E5:1 G5:1 C6:2 E6:2 D6:1 C6:1 | B5:3 D#6:1 F#6:4 |"
        "D6:3 B5:1 G5:2 B5:2 | A5:3 F#5:1 D5:2 A5:2 | C6:2 B5:1 C6:1 E6:2 C6:2 | B5:4 G5:2 E5:2 |"
        "G5:1 A5:1 C6:2 G5:1 A5:1 C6:2 | A5:1 B5:1 D6:2 A5:1 B5:1 D6:2 | F#5:2 B5:2 D#6:2 F#6:2 |"
        "D#6:2 B5:2 F#5:1 G5:1 A5:1 B5:1",
        (TROMPETA, CUERDAS, BAJO), "ataques", "corcheas",
        {"bombo": "X..xX.x.", "caja": "..X...X.", "charles": "xxxxxxxx"}, ["VS_NORAPOKE"], volumen=110, doblar=METALES),
    "victoria": cancion(
        150, 8, "C F G C Am F G C",
        "G5:1 G5:1 G5:1 C6:3 E6:2 | F6:2 E6:1 D6:1 C6:4 | D6:2 B5:2 G5:2 D6:2 | E6:4 C6:4 |"
        "A5:2 C6:2 E6:3 D6:1 | C6:2 A5:2 F5:2 A5:2 | B5:1 C6:1 D6:2 B5:2 G5:2 | C6:4 r:4",
        (TROMPETA, CUERDAS, TUBA), "contratiempo", "pasos",
        {"bombo": "X...X...", "caja": "..x...xx", "charles": "x.x.x.x."}, ["WIN1"], doblar=FLAUTA),
    # ------------------------------------------------------------ jefes y sus premios
    "amenaza": cancion(
        100, 8, "Em Em C B Em Em Bb B",
        "E4:2 r:1 G4:1 E4:2 A#4:2 | B4:4 r:2 B3:1 D4:1 | C5:2 r:1 E5:1 C5:2 G4:2 | F#4:4 D#5:4 |"
        "E5:2 r:1 G5:1 E5:2 A#5:2 | B5:4 r:4 | Bb4:2 D5:2 F5:2 Bb5:2 | B5:2 F#5:2 D#5:4",
        (OBOE, PIZZ, BAJO), "contratiempo", "acecho",
        {"aro": "....x...", "charles": "x.x.x.x."}, ["EYE_ROCKET"]),
    "jefe": cancion(
        168, 8, "Am Am F G Am Am F E Dm Dm Am Am Bb Bb E E",
        "A4:1 A4:1 C5:1 A4:1 E5:2 D5:1 C5:1 | B4:2 C5:1 B4:1 A4:4 | F5:1 F5:1 A5:1 F5:1 C6:2 A5:2 |"
        "B5:2 G5:1 D5:1 G5:4 | A5:2 E5:1 C5:1 A5:2 B5:1 C6:1 | B5:1 A5:1 G#5:1 A5:1 E5:4 |"
        "F5:2 G5:1 A5:1 C6:2 A5:2 | G#5:3 B5:1 E6:4 | D5:1 F5:1 A5:1 D6:1 C6:2 A5:2 | F5:2 E5:1 F5:1 D5:4 |"
        "E5:1 A5:1 C6:1 E6:1 D6:2 C6:2 | B5:2 A5:1 B5:1 A5:4 | D6:2 Bb5:2 F5:2 Bb5:2 |"
        "D6:1 C6:1 Bb5:1 A5:1 Bb5:4 | B5:2 G#5:2 E5:2 G#5:2 | B5:1 C6:1 B5:1 G#5:1 E5:4",
        (METALES, CUERDAS, BAJO), "ataques", "corcheas",
        {"bombo": "X.xXX.x.", "caja": "..X...Xx", "charles": "xxxxxxxx"}, ["VS_GYMREADER"], volumen=110,
        doblar=TROMPETA),
    "final": cancion(
        150, 8, "Dm Dm Bb A Dm Dm Gm A F C Gm Dm Bb C A A",
        "D5:3 A4:1 D5:2 F5:2 | E5:1 F5:1 E5:1 D5:1 A4:4 | Bb4:3 D5:1 F5:2 Bb5:2 | A5:4 C#5:2 E5:2 |"
        "D5:1 D5:1 F5:1 D5:1 A5:2 G5:1 F5:1 | E5:2 F5:2 D5:4 | G5:2 Bb5:2 D6:2 Bb5:2 | C#6:3 B5:1 A5:4 |"
        "C6:4 A5:2 F5:2 | G5:4 E5:2 C5:2 | Bb5:2 A5:1 G5:1 D5:2 G5:2 | F5:2 E5:1 D5:1 A5:4 |"
        "F5:2 F5:1 F5:1 Bb5:2 D6:2 | E5:2 E5:1 E5:1 G5:2 C6:2 | C#6:2 A5:2 E5:2 A5:2 | C#6:1 D6:1 E6:2 C#6:4",
        (METALES, CUERDAS, TUBA), "ataques", "corcheas",
        {"bombo": "X..XX..X", "caja": "..X...X.", "charles": "x.x.x.xx"}, ["VS_CHAMP"], volumen=115,
        doblar=TROMPETA),
    "victoria_jefe": cancion(
        132, 8, "C F C G Am F G C",
        "C5:1 E5:1 G5:1 C6:3 G5:2 | A5:3 C6:1 F6:4 | E6:2 C6:2 G5:2 C6:2 | D6:6 r:2 |"
        "C6:2 E6:2 A5:3 C6:1 | F6:2 E6:1 D6:1 C6:2 A5:2 | B5:2 D6:2 G6:2 F6:2 | E6:4 C6:2 r:2",
        (TROMPETA, CUERDAS, TUBA), "ataques", "pasos",
        {"bombo": "X...X...", "caja": "x.xxx.xx"}, ["WIN3"], doblar=METALES),
    # ------------------------------------------------------------ fanfarrias (suenan una vez)
    "bandera": cancion(
        132, 8, "C F,G C",
        "G4:1 C5:1 E5:1 G5:2 E5:1 G5:2 | A5:2 A5:1 A5:1 B5:2 D6:2 | C6:6 r:2",
        (TROMPETA, METALES, TUBA), "ataques", "pasos",
        {"bombo": "X...X...", "caja": "x.x.xxxx"}, ["ME_BADGE"], volumen=110, doblar=None, bucle=False),
    "nakama": cancion(
        150, 8, "F Bb,C F",
        "C5:1 F5:1 A5:1 C6:2 A5:1 F5:2 | D6:2 Bb5:2 E6:2 G5:2 | F6:6 r:2",
        (ACORDEON, GUITARRA, TUBA), "contratiempo", "pasos",
        {"pandereta": "x.x.x.xx"}, ["ME_POKEGET"], bucle=False),
    "nivel": cancion(
        150, 8, "C", "G5:1 C6:1 E6:1 G6:3 r:2",
        (CAMPANA, PIZZ, BAJO), "colchon", "largo", {}, ["ME_LVUP"], bucle=False),
    # ------------------------------------------------------------ cambiar de forma y recordar
    "forma": cancion(
        120, 8, "Am F G Am Am F G E",
        "A4:1 C5:1 E5:1 A5:1 C5:1 E5:1 A5:1 C6:1 | F4:1 A4:1 C5:1 F5:1 A4:1 C5:1 F5:1 A5:1 |"
        "G4:1 B4:1 D5:1 G5:1 B4:1 D5:1 G5:1 B5:1 | A4:1 C5:1 E5:1 A5:1 C6:2 E6:2 |"
        "A5:1 C6:1 E6:1 C6:1 A5:1 C6:1 E6:1 A6:1 | F5:1 A5:1 C6:1 A5:1 F5:1 A5:1 C6:1 F6:1 |"
        "G5:1 B5:1 D6:1 B5:1 G5:1 B5:1 D6:1 G6:1 | G#5:2 B5:2 E6:4",
        (MARIMBA, CUERDAS, BAJO), "colchon", "corcheas",
        {"bombo": "X...X...", "charles": "..x...x."}, ["SHINKA"]),
    "forma_nueva": cancion(
        132, 8, "C F,G C",
        "E5:1 G5:1 C6:2 B5:1 C6:1 E6:2 | F6:2 D6:2 G6:2 B5:2 | C6:6 r:2",
        (METALES, CUERDAS, TUBA), "ataques", "pasos",
        {"bombo": "X...X...", "caja": "..x...xx"}, ["ME_SHINKAOME"], bucle=False),
    "recuerdo": cancion(
        72, 6, "F C Dm Bb F C Bb F",
        "C6:4 A5:2 | G5:4 E5:2 | F5:2 A5:2 D6:2 | D6:4 Bb5:2 | A5:2 C6:2 F6:2 | E6:4 C6:2 | D6:2 Bb5:2 G5:2 |"
        "F5:6",
        (CAMPANA, CUERDAS, BAJO_PUA), "colchon", "vals", {}, ["E_MINAKI"], ligado=0.98),
}


def partes(c):
    """[(programa, volumen, panorama, notas)] de una canción; todas duran lo mismo."""
    ac, mel = c["acordes"], c["melodia"]
    assert len(ac) == len(mel), (len(ac), len(mel))
    lead, arm, ins_bajo = c["ins"]
    m = melodia(mel, c["por"], c["swing"], c["ligado"])
    pistas = [(lead, 112, 64, m),
              (arm, 66, 40, acompana(c["estilo"], ac, c["por"], c["swing"])),
              (ins_bajo, 104, 64, bajo(c["bajo"], ac, c["por"], c["swing"]))]
    if c["estilo"] != "colchon":
        pistas.append((CUERDAS, 44, 88, acompana("colchon", ac, c["por"])))
    if c["golpes"]:
        pistas.append((BATERIA, 82, 64, bateria(c["golpes"], len(ac), c["por"], c["swing"])))
    if c["doblar"]:                              # la segunda vuelta, con otra voz encima
        mitad = len(ac) // 2 * c["por"] * TICKS
        pistas.append((c["doblar"], 70, 96, [n for n in m if n[0] >= mitad]))
    largo = len(ac) * c["por"] * TICKS
    return pistas, largo


# ---------------------------------------------------------------- SSEQ
def varlen(v):
    b = [v & 0x7F]
    while v > 0x7F:
        v >>= 7
        b.append(0x80 | v & 0x7F)
    return bytes(reversed(b))


def sseq(c):
    pistas, largo = partes(c)
    cuerpos = []
    for i, (prog, vol, pan, notas) in enumerate(pistas):
        cab = bytearray([0xC7, 0x00, 0x81]) + varlen(prog) + bytes([0xC1, vol, 0xC0, pan])
        if i == 0:
            cab += bytes([0xE1]) + struct.pack("<H", c["bpm"])
        cuerpo, t = bytearray(), 0
        for ini, dura, nota, fuerza in sorted(notas):
            if ini > t:
                cuerpo += b"\x80" + varlen(ini - t)
                t = ini
            cuerpo += bytes([nota, fuerza]) + varlen(dura)
        cuerpo += b"\x80" + varlen(largo - t)
        cuerpos.append((bytes(cab), bytes(cuerpo)))
    n = len(cuerpos)
    cabecera = 3 + 5 * (n - 1)
    inicios, pos = [], cabecera
    for cab, cuerpo in cuerpos:
        inicios.append(pos)
        pos += len(cab) + len(cuerpo) + (4 if c["bucle"] else 1)
    datos = bytearray([0xFE]) + struct.pack("<H", (1 << n) - 1)
    for i in range(1, n):
        datos += bytes([0x93, i]) + inicios[i].to_bytes(3, "little")
    for i, (cab, cuerpo) in enumerate(cuerpos):
        datos += cab + cuerpo + (b"\x94" + (inicios[i] + len(cab)).to_bytes(3, "little") if c["bucle"] else b"\xff")
    datos += b"\x00" * (-len(datos) % 4)
    bloque = struct.pack("<4sII", b"DATA", 12 + len(datos), 0x1C) + datos
    return struct.pack("<4sHHIHH", b"SSEQ", 0xFEFF, 0x0100, 16 + len(bloque), 16, 1) + bytes(bloque)


# ---------------------------------------------------------------- el archivo de sonido
class Sdat:
    def __init__(self, ruta):
        self.d = bytearray(open(ruta, "rb").read())
        u32 = lambda o: struct.unpack_from("<I", self.d, o)[0]
        self.info, self.fat, self.file = u32(0x18), u32(0x20), u32(0x28)
        n = u32(self.fat + 8)
        self.ficheros = []
        for i in range(n):
            o, s = struct.unpack_from("<II", self.d, self.fat + 12 + 16 * i)
            self.ficheros.append(bytes(self.d[o:o + s]))

    def registro(self, clase, i):
        r = self.info + struct.unpack_from("<I", self.d, self.info + 8 + 4 * clase)[0]
        assert i < struct.unpack_from("<I", self.d, r)[0]
        o = struct.unpack_from("<I", self.d, r + 4 + 4 * i)[0]
        assert o, (clase, i)
        return self.info + o

    def nombre(self, clase, i):
        """El nombre simbólico de un registro (bloque SYMB)."""
        u32 = lambda o: struct.unpack_from("<I", self.d, o)[0]
        symb = u32(0x10)
        o = u32(symb + u32(symb + 8 + 4 * clase) + 4 + 4 * i)
        return bytes(self.d[symb + o:self.d.index(0, symb + o)]).decode() if o else ""

    def cuantos(self, clase):
        u32 = lambda o: struct.unpack_from("<I", self.d, o)[0]
        return u32(self.info + u32(self.info + 8 + 4 * clase))

    def guardar(self, ruta):
        n = len(self.ficheros)
        fat = bytearray(struct.pack("<4sII", b"FAT ", 12 + 16 * n, n)) + bytes(16 * n)
        cuerpo_ini = self.fat + len(fat)                  # aquí empieza el bloque FILE
        datos = bytearray(struct.pack("<4sIII", b"FILE", 0, n, 0))
        datos += bytes(-(cuerpo_ini + len(datos)) % 32)
        for i, f in enumerate(self.ficheros):
            struct.pack_into("<II", fat, 12 + 16 * i, cuerpo_ini + len(datos), len(f))
            datos += f + bytes(-len(f) % 32)
        struct.pack_into("<I", datos, 4, len(datos))
        d = self.d[:self.fat] + fat + datos
        struct.pack_into("<I", d, 0x08, len(d))
        struct.pack_into("<II", d, 0x20, self.fat, len(fat))
        struct.pack_into("<II", d, 0x28, cuerpo_ini, len(datos))
        open(ruta, "wb").write(d)


def _ruta_sdat(phg):
    return os.path.join(phg, "files", "data", "sound", "gs_sound_data.sdat")


def numeros(phg):
    """Nombre corto de cada canción del juego -> su número de secuencia. Las fanfarrias, con ME_ delante."""
    with open(os.path.join(phg, "include", "constants", "sndseq.h")) as f:
        h = f.read()
    n = {k: int(v) for k, v in re.findall(r"#define SEQ_GS_(\w+)\s+(\d+)\b", h)}
    n.update({"ME_" + k: int(v) for k, v in re.findall(r"#define SEQ_ME_(\w+)\s+(\d+)\b", h)})
    return n


FINALES = 6             # desde este jefe (Arlong, Smoker y los de la Grand Line) suena el tema final


def musica_de_jefe(phg):
    """Los jefes pelean con su propio tema y, al caer, suena su propia victoria."""
    casos = "".join("    case SPECIES_%s:\n        return SEQ_GS_%s;\n" % (h, "VS_CHAMP" if k >= FINALES else "VS_GYMREADER")
                    for k, h in enumerate(combate.ESPECIES_JEFE))
    ruta = os.path.join(phg, "src", "encounter.c")
    with open(ruta) as f:
        c = f.read()
    llamada = "BattleSetup_GetWildBattleMusic(setup)"
    assert llamada in c
    c = c.replace(llamada, "OnePiece_MusicaDelRival(setup, %s)" % llamada)
    i = c.index("typedef struct") if "typedef struct" in c else c.index("static ")
    c = (c[:i] + "static s32 OnePiece_MusicaDelRival(BattleSetup *setup, s32 musica) {\n"
         "    switch (GetMonData(Party_GetMonByIndex(setup->party[BATTLER_ENEMY], 0), MON_DATA_SPECIES, NULL)) {\n"
         + casos + "    default:\n        return musica;\n    }\n}\n\n" + c[i:])
    for cabecera in ("constants/species.h", "constants/sndseq.h", "constants/battle.h", "pokemon.h", "party.h"):
        if '#include "%s"' % cabecera not in c:
            c = '#include "%s"\n' % cabecera + c
    with open(ruta, "w") as f:
        f.write(c)

    ruta = os.path.join(phg, "src", "battle", "battle_command.c")
    with open(ruta) as f:
        c = f.read()
    viejo = """            PlayBGM(SEQ_GS_WIN2);
            data->ctx->unk_3144 = TRUE;"""
    assert c.count(viejo) == 1
    c = c.replace(viejo, "            switch (data->ctx->battleMons[BATTLER_ENEMY].species) {\n"
                  + "".join("            case SPECIES_%s:\n" % h for h in combate.ESPECIES_JEFE)
                  + "                PlayBGM(SEQ_GS_WIN3);\n                break;\n"
                    "            default:\n                PlayBGM(SEQ_GS_WIN2);\n                break;\n"
                    "            }\n            data->ctx->unk_3144 = TRUE;")
    with open(ruta, "w") as f:
        f.write(c)


# los interiores que son tabernas suenan a taberna; el restaurante, a la cocina del Cucharón
INTERIORES = {"AZALEA_KURT_HOUSE": "SEQ_GS_C_TAMAMUSHI", "OLIVINE_CAFE": "SEQ_GS_C_TAMAMUSHI",
              "VIOLET_POKEMON_SCHOOL": "SEQ_GS_C_TAMAMUSHI", "CELADON_RESTAURANT": "SEQ_GS_T_CHOUJI",
              # Whiskey Peak
              "PALLET": "SEQ_GS_T_MASARA", "PALLET_TOWN_REDS_HOUSE_1F": "SEQ_GS_C_TAMAMUSHI",
              # Little Garden
              "VIRIDIAN": "SEQ_GS_D_KOUEN",
              # Isla de Drum: la aldea, la clínica y las dos casas suenan a nieve
              # Alabasta: el desierto, la taberna y el café, el casino y el palacio
              "CERULEAN": "SEQ_GS_C_HANADA", "SAFFRON_FIGHTING_DOJO": "SEQ_GS_C_TAMAMUSHI",
              "CERULEAN_EAST_HOUSE": "SEQ_GS_C_TAMAMUSHI", "CELADON_GAME_CORNER": "SEQ_GS_C_TOKIWA",
              "BATTLE_FRONTIER_BATTLE_CASTLE": "SEQ_GS_C_KUCHIBA",
              "PEWTER": "SEQ_GS_C_NIBI", "SS_AQUA_1F_SOUTHEAST_ROOMS": "SEQ_GS_C_NIBI",
              "PEWTER_NORTHEAST_HOUSE": "SEQ_GS_C_NIBI", "PEWTER_SOUTHWEST_HOUSE": "SEQ_GS_C_NIBI",
              # Jaya: Mock Town, sus dos locales, el hotel y la casa de Cricket
              "VERMILION": "SEQ_GS_C_TANBA", "VERMILION_CENTRAL_HOUSE": "SEQ_GS_C_TAMAMUSHI",
              "VERMILION_SOUTH_HOUSE": "SEQ_GS_C_TAMAMUSHI", "VERMILION_FISHING_DUDE_HOUSE": "SEQ_GS_C_NIBI",
              "LAVENDER_SOUTHWEST_HOUSE": "SEQ_GS_C_FUSUBE",
              # Skypiea: la ciudad del cielo, sus casas y el santuario de Enel
              "LAVENDER": "SEQ_GS_C_ENJU", "LAVENDER_HOUSE_OF_MEMORIES": "SEQ_GS_C_KIKYOU",
              "LAVENDER_VOLUNTEER_POKEMON_HOUSE": "SEQ_GS_C_TAMAMUSHI",
              "LAVENDER_NAME_RATER": "SEQ_GS_TO_SUZU",
              # Bastión Cormorán: la base y sus salas
              "FUCHSIA": "SEQ_GS_C_KUCHIBA", "FUCHSIA_SAFARI_ZONE_WARDEN_HOUSE": "SEQ_GS_C_NIBI",
              "SAFFRON_MR_PSYCHIC_HOUSE": "SEQ_GS_D_KOUEN", "FUCHSIA_SOUTHWEST_HOUSE": "SEQ_GS_C_KIKYOU",
              "FUCHSIA_POKEMART": "SEQ_GS_C_KIKYOU", "FUCHSIA_GYM": "SEQ_GS_C_TAMAMUSHI",
              "FUCHSIA_PAL_PARK_ENTRANCE": "SEQ_GS_C_ENJU", "SAFFRON_COPYCAT_HOUSE_1F": "SEQ_GS_C_NIBI",
              # Praderas del Anillo: el prado, la cabaña, la caseta y el camarote
              "CELADON": "SEQ_GS_C_YOSHINO", "CELADON_CONDOMINIUMS_1F": "SEQ_GS_C_KIKYOU",
              "CELADON_CONDOMINIUMS_2F": "SEQ_GS_C_TAMAMUSHI", "CELADON_CONDOMINIUMS_3F": "SEQ_GS_C_KUCHIBA",
              # Isla Duermevela: el pueblo, la posada, el telar y el santuario
              "SAFFRON": "SEQ_GS_T_CHION", "SAFFRON_POKEMART": "SEQ_GS_C_TAMAMUSHI",
              "SAFFRON_COPYCAT_HOUSE_2F": "SEQ_GS_C_KIKYOU", "SAFFRON_SILPH_CO_HQ": "SEQ_GS_RYUUNOANA",
              "INDIGO_PLATEAU": "SEQ_GS_C_TANBA", "CERULEAN_NORTH_HOUSE": "SEQ_GS_C_KUCHIBA",
              "CERULEAN_WEST_HOUSE": "SEQ_GS_D_KOUEN",
              # Puerto Azud: la ciudad, el despacho, el taller y la taberna
              "CINNABAR_ISLAND": "SEQ_GS_C_ASAGI", "VERMILION_POKEMART": "SEQ_GS_C_KIKYOU",
              "CERULEAN_POKEMART": "SEQ_GS_C_KUCHIBA", "LAVENDER_POKEMART": "SEQ_GS_C_TAMAMUSHI",
              # Cabo Sentencia: el patio, la sala de juicios, el cuartel y el archivo
              "ROUTE_5": "SEQ_GS_C_YAMABUKI", "VIRIDIAN_POKEMART": "SEQ_GS_C_TOKIWA",
              "PEWTER_POKEMART": "SEQ_GS_C_KOGANE", "CERULEAN_BIKE_MANIAC_HOUSE": "SEQ_GS_C_HANADA",
              "ROUTE_1": "SEQ_GS_D_KOORINONUKE",
              "ROUTE_2": "SEQ_GS_D_UNKNOWN_ISEKI",
              # Balneario Coral: el recinto, la recepción, el taller, la carpa y la plataforma de actos
              "ROUTE_3": "SEQ_GS_T_CHOUJI", "ROUTE_16_HOUSE": "SEQ_GS_C_ENJU", "ROUTE_2_HOUSE": "SEQ_GS_UTSUGI_RABO",
              "ROUTE_28_HOUSE": "SEQ_GS_GAME", "ROUTE_5_HOUSE": "SEQ_GS_D_CHAMPROAD",
              "PEWTER_GYM": "SEQ_GS_D_AJITO", "CERULEAN_GYM": "SEQ_GS_D_AJITO",
              "PALLET_TOWN_OAKS_LAB": "SEQ_GS_C_NIBI",
              # Isla Penumbra: la enfermería, el vestíbulo, el cuarto de la dama y la azotea
              "SAFFRON_GYM": "SEQ_GS_D_AJITO", "VIRIDIAN_ROUTE_1_GATEHOUSE": "SEQ_GS_D_SHINTO",
              "PEWTER_MUSEUM_OF_SCIENCE": "SEQ_GS_C_TAMAMUSHI", "CELADON_GYM": "SEQ_GS_D_CHAMPROAD",
              # Manglares Pompa: los islotes, la cantina, la casa de pujas, el puesto y el refugio
              "ROUTE_4": "SEQ_GS_C_YOSHINO", "ROUTE_25_SEA_COTTAGE": "SEQ_GS_C_KIKYOU",
              "CELADON_DEPARTMENT_STORE_1F": "SEQ_GS_GAME", "CELADON_DEPARTMENT_STORE_2F": "SEQ_GS_C_NIBI",
              "ROUTE_12_FISHING_BROTHER_HOUSE": "SEQ_GS_C_ENJU"}


def _muda():
    """Un archivo de ondas (SWAR) con una sola muestra en silencio."""
    onda = struct.pack("<BBHHHI", 0, 0, 10512, 1594, 0, 4) + bytes(16)        # PCM de 8 bits, todo ceros
    cuerpo = bytes(32) + struct.pack("<II", 1, 0x40) + onda
    bloque = b"DATA" + struct.pack("<I", 8 + len(cuerpo)) + cuerpo
    return b"SWAR" + struct.pack("<HHIHH", 0xFEFF, 0x0100, 0x10 + len(bloque), 0x10, 1) + bloque


def silenciar_gritos(s):
    """Aquí pelean personas: los gritos de los Pokémon (WAVE_ARC_PV...) quedan mudos."""
    nuevo, mudos = len(s.ficheros), 0
    for i in range(s.cuantos(3)):
        if s.nombre(3, i).startswith("WAVE_ARC_PV"):
            r = s.registro(3, i)
            viejo = struct.unpack_from("<I", s.d, r)[0]
            struct.pack_into("<I", s.d, r, (viejo & 0xFF000000) | nuevo)
            mudos += 1
    assert mudos >= 493, mudos
    s.ficheros.append(_muda())


def instalar(phg):
    s = Sdat(_ruta_sdat(phg))
    silenciar_gritos(s)
    num = numeros(phg)
    ocupadas = set()
    for nombre, c in CANCIONES.items():
        datos = sseq(c)
        for seq in (num[x] for x in c["seq"]):
            assert seq not in ocupadas, (nombre, seq)
            ocupadas.add(seq)
            r = s.registro(0, seq)
            struct.pack_into("<H", s.d, r, len(s.ficheros))       # fichero nuevo: algunos se comparten
            s.d[r + 6] = c["volumen"]
        s.ficheros.append(datos)
    s.guardar(_ruta_sdat(phg))
    musica_de_jefe(phg)

    ruta = os.path.join(phg, "src", "data", "map_headers.h")
    with open(ruta) as f:
        h = f.read()
    for a in arcos.LISTA:                    # los paquetes 28 en adelante: cada isla, la suya; dentro, la de su molde
        INTERIORES[a.hueco["mapa"][4:]] = a.mod.MUSICA
        for clave, d in a.interiores.items():
            INTERIORES[d["hueco"]["mapa"][4:]] = getattr(a.mod, "MUSICAS", {}).get(clave, arcos.MOLDES[d["molde"]][3])
    for mapa, seq in INTERIORES.items():
        i = h.index("[MAP_%s] = {" % mapa)
        for campo in (".dayMusicId = ", ".nightMusicId = "):
            j = h.index(campo, i) + len(campo)
            h = h[:j] + seq + h[h.index(",", j):]
    with open(ruta, "w") as f:
        f.write(h)
    print("música: %d piezas propias" % len(CANCIONES))


if __name__ == "__main__":
    if sys.argv[1] == "escucha":
        import sintetizador
        sintetizador.escucha(sys.argv[2], sys.argv[3])
    else:
        instalar(sys.argv[1])
