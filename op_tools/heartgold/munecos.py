#!/usr/bin/env python3
"""Muñecos de mapa de HeartGold/SoulSilver a partir de las láminas del usuario.

Formato de HGSS (files/fielddata/field_sprites): PNG indexado de 16 colores (el 0,
transparente), 32 px de ancho y fotogramas de 32x32 uno debajo de otro:
  0-3 arriba, 4-7 abajo, 8-11 izquierda, 12-15 derecha (quieto, paso, quieto, paso)
  16-31 lo mismo al correr (con la B va todo igual: mismos dibujos, como pidió el usuario).
El muñeco se pone a su tamaño de dibujo (unos 30 px de alto) con los pies en la fila 29,
donde los apoya Eathan.

Uso: python3 op_tools/heartgold/munecos.py DESTINO
     (DESTINO = carpeta raíz de pokeheartgold o de heartgold/overlay)
"""
import os, sys
import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "op_tools", "sprites"))
import desde_lamina as L
import luffy_mapa_usuario as LM

REF = os.path.join(RAIZ, "op_tools", "sprites", "referencias")
TRANSP = (198, 189, 156)          # color 0 de las paletas de HGSS (no se ve)
PIES = 2                          # filas libres bajo los pies (Eathan los apoya en la fila 29)


def guardar16(idx, paleta, ruta):
    """PNG indexado con paleta de 16 colores exactos (nitrobtx no admite más entradas)."""
    im = Image.fromarray(idx, "P")
    cols = [TRANSP] + list(paleta)
    cols += [(0, 0, 0)] * (16 - len(cols))
    im.putpalette([v for c in cols for v in c])
    im.save(ruta, bits=4)


def hoja_hgss(por_dir, alto, correr=True):
    """por_dir: {'arriba'|'abajo'|'izquierda'|'derecha': [quieto, paso1, paso2]} (RGBA sin escalar)
    -> (índices, paleta). Protagonista: 32 fotogramas (andar y correr); NPC: 16 (andar)."""
    ref = por_dir["abajo"][0]
    esc = alto / ref.height
    cuadros = []
    for d in ("arriba", "abajo", "izquierda", "derecha"):
        q, p1, p2 = [L.colocar(L.escalar(f, esc), 32, 32, abajo=PIES) for f in por_dir[d]]
        cuadros += [q, p1, q, p2]
    if correr:
        cuadros = cuadros + cuadros                  # correr = andar
    pal = L.paleta_comun(cuadros)
    return np.vstack([L.indexar(c, pal) for c in cuadros]).astype(np.uint8), pal


def luffy_base():
    lam = Image.open(os.path.join(REF, "luffy_mapa_4_formas.webp")).convert("RGB")
    filas = LM.filas_forma(lam, 110, 442, LM.FILAS4, 3)
    abajo, arriba, derecha, izquierda = filas
    return {"abajo": abajo, "arriba": arriba, "derecha": derecha, "izquierda": izquierda}


# NPC de las láminas: (lámina, fila y0-y1, x de cada dirección, nº de pasos dibujados,
#                      qué pasos usar: quieto, paso1, paso2)
NPC = {
    "shanks": ("shanks_mapa_animaciones", (247, 314),
               {"abajo": (205, 448), "arriba": (462, 712), "derecha": (732, 982), "izquierda": (1000, 1252)},
               4, (0, 1, 3)),
    "lucky": ("lucky_roux_mapa", (146, 272),
              {"abajo": (226, 535), "arriba": (553, 862), "derecha": (880, 1190), "izquierda": (1206, 1520)},
              3, (0, 1, 2)),
    "benn": ("benn_mapa", (201, 344),
             {"abajo": (248, 552), "arriba": (566, 874), "derecha": (882, 1196), "izquierda": (1216, 1528)},
             3, (0, 1, 2)),
    "makino": ("habitantes_1", (252, 444),
               {"abajo": (226, 538), "arriba": (553, 875), "derecha": (890, 1196), "izquierda": (1206, 1520)},
               3, (0, 1, 2)),
}
# a qué muñeco de HGSS sustituye cada uno (de momento, sobre gráficos que no usamos)
SUSTITUYE = {"shanks": "npc/kurt.png", "makino": "npc/twin.png",
             "lucky": "npc/collector.png", "benn": "npc/pokefan_m.png"}
ALTO = {"luffy": 28, "shanks": 30, "benn": 30, "lucky": 28, "makino": 27}


def npc(nombre):
    lam_n, (y0, y1), xs, n, (q, p1, p2) = NPC[nombre]
    lam = Image.open(os.path.join(REF, lam_n + ".webp")).convert("RGB")
    out = {}
    for d, (x0, x1) in xs.items():
        f = [L.recortar(lam, c, None, tolerancia=26, desde_borde=True, huecos=False)
             for c in L.celdas(lam, (x0, y0, x1, y1), n)]
        out[d] = [f[q], f[p1], f[p2]]
    return out


def main(destino):
    carpeta = os.path.join(destino, "files", "fielddata", "field_sprites", "player")
    os.makedirs(carpeta, exist_ok=True)
    idx, pal = hoja_hgss(luffy_base(), ALTO["luffy"])
    guardar16(idx, pal, os.path.join(carpeta, "player_m.png"))
    print("player_m.png (Luffy)")
    base = os.path.join(destino, "files", "fielddata", "field_sprites")
    for nombre, archivo in SUSTITUYE.items():
        os.makedirs(os.path.dirname(os.path.join(base, archivo)), exist_ok=True)
        idx, pal = hoja_hgss(npc(nombre), ALTO[nombre], correr=False)
        guardar16(idx, pal, os.path.join(base, archivo))
        print(archivo, "(%s)" % nombre)


if __name__ == "__main__":
    main(sys.argv[1])
