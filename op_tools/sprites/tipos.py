#!/usr/bin/env python3
"""Tipos de One Piece: redibuja las etiquetas de tipo (graphics/types/*.png) con los
nombres nuevos y renombra los tipos en src/data/types_info.h.

Los tipos conservan su tabla de eficacias; solo cambia el nombre y el sentido:
  LUCHA (puños), CIELO, VENENO, TIERRA, ROCA, BICHO, ALMA (espectros), ESPADA (acero),
  FUEGO, MAR (agua), PLANTA, RAYO, HAKI (psíquico), HIELO, DRAGON, SOMBRA, FRUTA
  (usuarios de Frutas del Diablo; antes hada).
Es idempotente: borra el texto (colores 14 y 15) y lo vuelve a escribir centrado.

Uso: python3 op_tools/sprites/tipos.py
"""
import os, re
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
TINTA, SOMBRA = 15, 14

F = {
    "A": ".##. #..# #..# #### #..# #..# #..#",
    "B": "###. #..# #..# ###. #..# #..# ###.",
    "C": ".##. #..# #... #... #... #..# .##.",
    "D": "###. #..# #..# #..# #..# #..# ###.",
    "E": "#### #... #... ###. #... #... ####",
    "F": "#### #... #... ###. #... #... #...",
    "G": ".##. #..# #... #.## #..# #..# .##.",
    "H": "#..# #..# #..# #### #..# #..# #..#",
    "I": "### .#. .#. .#. .#. .#. ###",
    "K": "#..# #..# #.#. ##.. #.#. #..# #..#",
    "L": "#... #... #... #... #... #... ####",
    "M": "#..# #### #..# #..# #..# #..# #..#",
    "N": "#..# ##.# ##.# #.## #.## #..# #..#",
    "O": ".##. #..# #..# #..# #..# #..# .##.",
    "P": "###. #..# #..# ###. #... #... #...",
    "R": "###. #..# #..# ###. #..# #..# #..#",
    "S": ".##. #..# #... .##. ...# #..# .##.",
    "T": "### .#. .#. .#. .#. .#. .#.",
    "U": "#..# #..# #..# #..# #..# #..# .##.",
    "W": "#..# #..# #..# #..# #..# #### #..#",
    "Y": "#.# #.# #.# #.# .#. .#. .#.",
    "V": "#..# #..# #..# #..# #..# .##. .##.",
}

# archivo -> (texto de la etiqueta, nombre en types_info.h o None)
TIPOS = {
    "normal": ("NORMAL", "TYPE_NORMAL", "Normal"),
    "fight": ("LUCHA", "TYPE_FIGHTING", "Lucha"),
    "flying": ("CIELO", "TYPE_FLYING", "Cielo"),
    "poison": ("VENENO", "TYPE_POISON", "Veneno"),
    "ground": ("TIERRA", "TYPE_GROUND", "Tierra"),
    "rock": ("ROCA", "TYPE_ROCK", "Roca"),
    "bug": ("BICHO", "TYPE_BUG", "Bicho"),
    "ghost": ("ALMA", "TYPE_GHOST", "Alma"),
    "steel": ("ESPADA", "TYPE_STEEL", "Espada"),
    "fire": ("FUEGO", "TYPE_FIRE", "Fuego"),
    "water": ("MAR", "TYPE_WATER", "Mar"),
    "grass": ("PLANTA", "TYPE_GRASS", "Planta"),
    "electric": ("RAYO", "TYPE_ELECTRIC", "Rayo"),
    "psychic": ("HAKI", "TYPE_PSYCHIC", "Haki"),
    "ice": ("HIELO", "TYPE_ICE", "Hielo"),
    "dragon": ("DRAGON", "TYPE_DRAGON", "Dragón"),
    "dark": ("SOMBRA", "TYPE_DARK", "Sombra"),
    "fairy": ("FRUTA", "TYPE_FAIRY", "Fruta"),
    "stellar": ("ESTELA", "TYPE_STELLAR", "Estela"),
    "contest_cool": ("GENIAL", None, None),
    "contest_beauty": ("BELLO", None, None),
    "contest_cute": ("MONO", None, None),
    "contest_smart": ("LISTO", None, None),
    "contest_tough": ("DURO", None, None),
}


def dibujar(ruta, texto):
    im = Image.open(ruta)
    px = im.load()
    W = im.size[0]
    from collections import Counter
    FONDO = Counter(px[x, y] for x in range(1, W - 1) for y in range(3, 13)
                    if px[x, y] not in (TINTA, SOMBRA)).most_common(1)[0][0]
    for y in range(3, 13):
        for x in range(1, W - 1):
            if px[x, y] in (TINTA, SOMBRA):
                px[x, y] = FONDO
    anchos = [len(F[c].split()[0]) for c in texto]
    total = sum(anchos) + len(anchos)  # cada letra + su columna de sombra
    x = max(1, (W - total) // 2 + (1 if total < W - 3 else 0))
    tinta = set()
    for c, w in zip(texto, anchos):
        for j, fila in enumerate(F[c].split()):
            for i, v in enumerate(fila):
                if v == "#":
                    tinta.add((x + i, 4 + j))
        x += w + 1
    assert max(p[0] for p in tinta) <= W - 3, texto
    for (a, b) in tinta:
        for dx, dy in ((1, 0), (0, 1), (1, 1)):
            q = (a + dx, b + dy)
            if q not in tinta:
                px[q] = SOMBRA
    for p in tinta:
        px[p] = TINTA
    im.save(ruta)


def renombrar():
    ruta = os.path.join(RAIZ, "src/data/types_info.h")
    s = open(ruta, encoding="utf-8").read()
    for _, (_, const, nombre) in TIPOS.items():
        if not const:
            continue
        s, n = re.subn(r"(\[%s\] =\s*\{\s*\.name = _\(\")[^\"]*(\"\))" % const, r"\g<1>%s\g<2>" % nombre, s)
        assert n == 1, const
    open(ruta, "w", encoding="utf-8").write(s)


def main():
    for f, (texto, _, _) in TIPOS.items():
        dibujar(os.path.join(RAIZ, "graphics/types/%s.png" % f), texto)
    renombrar()
    print("Tipos One Piece:", ", ".join(t[0] for t in TIPOS.values()))


if __name__ == "__main__":
    main()
