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
# Láminas DS (tres columnas paso/reposo/paso; filas espalda, izquierda, derecha, frente).
# Coordenadas medidas sobre la lámina reducida a 1400 de ancho.
LAMINAS = os.path.join(RAIZ, "heartgold", "laminas")
FILAS_DS = ("arriba", "izquierda", "derecha", "abajo")
ARRIBA_V, ABAJO_V = (379, 432, 484, 536), (58, 52)
DS = {
    # nombre: (lámina, x de las 3 columnas, y de las 4 filas, (ancho, alto) de casilla)
    "makino": ("foosha_vecinos", (107, 175, 240), ARRIBA_V, ABAJO_V),
    "alcalde": ("foosha_vecinos", (387, 450, 516), ARRIBA_V, ABAJO_V),
    "gyoru": ("foosha_vecinos", (664, 732, 800), ARRIBA_V, ABAJO_V),
    "chicken": ("foosha_vecinos", (946, 1012, 1082), ARRIBA_V, ABAJO_V),
    "minatomo": ("foosha_vecinos", (1223, 1289, 1356), ARRIBA_V, ABAJO_V),
    "pescador": ("foosha_aldeanos", (287, 350, 417), (195, 249, 313, 374), (50, 52)),
    "agricultor": ("foosha_aldeanos", (753, 818, 883), (195, 249, 313, 374), (50, 52)),
    "comerciante": ("foosha_aldeanos", (1218, 1283, 1348), (195, 249, 313, 374), (50, 52)),
    "vecina": ("foosha_aldeanos", (287, 350, 417), (546, 604, 662, 721), (50, 52)),
    "nino": ("foosha_aldeanos", (753, 818, 883), (546, 604, 662, 721), (50, 52)),
    "nina": ("foosha_aldeanos", (1218, 1283, 1348), (546, 604, 662, 721), (50, 52)),
    "alvida": ("alvida_capitana", (222, 368, 510), (516, 662, 810, 368), (130, 136)),
    "koby": ("alvida_koby", (825, 1049, 1279), (271, 368, 471, 175), (108, 92)),
}
# la tripulación de la lámina de Alvida: tres columnas por persona
for _n, _x, _w in (("heppoko", (237, 286, 335), 46), ("peppoko", (397, 445, 493), 46), ("poppoko", (563, 618, 674), 54),
                   ("pirata_a", (737, 785, 833), 46), ("pirata_b", (912, 962, 1012), 48),
                   ("pirata_c", (1095, 1140, 1185), 46), ("pirata_d", (1272, 1320, 1368), 46)):
    DS[_n] = ("alvida_tripulacion", _x, (485, 570, 653, 405), (_w, 66))

# Shells Town (mismo formato; la de Morgan está medida escalada a 1400 como las demás)
DS["zoro"] = ("shells_zoro", (148, 280, 405), (468, 606, 745, 331), (105, 118))
DS["helmeppo"] = ("shells_helmeppo", (173, 281, 394), (460, 592, 726, 325), (90, 112))
DS["morgan"] = ("shells_morgan", (618, 839, 1045), (691, 976, 1247, 397), (188, 250))
for _n, _x in (("ripper", (90, 148, 205)), ("rokkaku", (290, 348, 405)), ("ukkari", (487, 545, 603)),
               ("soldado_a", (685, 740, 795)), ("soldado_b", (875, 930, 985)), ("soldado_c", (1065, 1120, 1175)),
               ("soldado_d", (1255, 1310, 1365))):
    DS[_n] = ("shells_marines", _x, (466, 539, 610, 391), (52, 68))
for _n, _x in (("rika", (180, 231, 283)), ("ririka", (504, 557, 610))):
    DS[_n] = ("shells_habitantes", _x, (237, 309, 382, 163), (48, 68))
DS["soro"] = ("shells_habitantes", (864, 916, 969), (249, 322, 386, 165), (52, 68))
for _n, _x in (("marinero", (148, 190, 232)), ("carpintero", (385, 429, 473)), ("vendedora", (627, 669, 712)),
               ("costurera", (864, 906, 949))):
    DS[_n] = ("shells_habitantes", _x, (672, 751, 834, 601), (46 if _n == "carpintero" else 43, 68))

# a qué muñeco de HGSS sustituye cada uno (de momento, sobre gráficos que no usamos)
SUSTITUYE = {"shanks": "npc/kurt.png", "makino": "npc/twin.png",
             "lucky": "npc/collector.png", "benn": "npc/pokefan_m.png",
             "alcalde": "npc/expert_m.png", "gyoru": "npc/pokemon_breeder_m.png",
             "chicken": "npc/pokemon_breeder_f.png", "minatomo": "npc/black_belt.png",
             "pescador": "npc/ace_trainer_m.png", "agricultor": "npc/guitarist.png",
             "comerciante": "npc/beauty.png", "vecina": "npc/expert_f.png",
             "nino": "npc/school_kid.png", "nina": "npc/lass.png",
             "alvida": "npc/reporter.png", "koby": "npc/waiter.png", "heppoko": "npc/roughneck.png",
             "peppoko": "npc/biker.png", "poppoko": "npc/worker.png", "pirata_a": "npc/boarder.png",
             "pirata_b": "npc/firebreather.png", "pirata_c": "npc/clown.png", "pirata_d": "npc/pokemaniac.png",
             "zoro": "npc/blue.png", "helmeppo": "npc/rich_boy.png", "morgan": "npc/giovanni.png",
             "ripper": "npc/policeman.png", "rokkaku": "npc/captain.png", "ukkari": "npc/suit.png",
             "soldado_a": "npc/rocket_grunt_m.png", "soldado_b": "npc/wifi_plaza_attentant_m.png",
             "soldado_c": "npc/jogger.png", "soldado_d": "npc/cameraman.png", "rika": "npc/school_kid_f.png",
             "ririka": "npc/waitress.png", "soro": "npc/juggler.png", "marinero": "npc/sage.png",
             "carpintero": "npc/rancher.png", "vendedora": "npc/cowgirl.png", "costurera": "npc/artist.png"}
ALTO = {"luffy": 28, "shanks": 30, "benn": 30, "lucky": 28, "makino": 27, "alcalde": 26, "gyoru": 29,
        "chicken": 28, "minatomo": 29, "pescador": 28, "agricultor": 28, "comerciante": 27, "vecina": 27,
        "nino": 24, "nina": 24, "alvida": 30, "koby": 26, "heppoko": 28, "peppoko": 29, "poppoko": 29,
        "pirata_a": 28, "pirata_b": 30, "pirata_c": 28, "pirata_d": 28,
        "zoro": 30, "helmeppo": 29, "morgan": 31, "ripper": 30, "rokkaku": 30, "ukkari": 31, "soldado_a": 28,
        "soldado_b": 29, "soldado_c": 28, "soldado_d": 28, "rika": 24, "ririka": 28, "soro": 24,
        "marinero": 28, "carpintero": 29, "vendedora": 27, "costurera": 27}


def limpiar(img):
    """Se queda con el dibujo principal (quita restos de rayas de la cuadrícula)."""
    a = np.array(img)
    m = a[..., 3] > 0
    etiq, _ = L._componentes(L._dilatar(m, 1))
    n = int(etiq.max())
    if n > 1:
        mayor = max(range(1, n + 1), key=lambda i: int((m & (etiq == i)).sum()))
        a[etiq != mayor, 3] = 0
    img = Image.fromarray(a)
    return img.crop(img.getbbox())


TOLERANCIA = {"pirata_d": 22}       # pañuelo gris claro sobre fondo crema


def npc_ds(nombre):
    lam_n, cols, filas, (w, h) = DS[nombre]
    lam = Image.open(os.path.join(LAMINAS, lam_n + ".webp")).convert("RGB")
    k = lam.width / 1400
    out = {}
    for d, y in zip(FILAS_DS, filas):
        f = []
        for x in cols:
            caja = (round((x - w / 2) * k), round((y - h / 2) * k), round((x + w / 2) * k), round((y + h / 2) * k))
            f.append(limpiar(L.recortar(lam, caja, None, tolerancia=TOLERANCIA.get(nombre, 30), desde_borde=True, huecos=False)))
        area = [int((np.array(i)[..., 3] > 0).sum()) for i in f]
        f = [f[1] if a < 0.8 * area[1] else i for i, a in zip(f, area)]     # casilla mal separada del fondo
        out[d] = [f[1], f[0], f[2]]          # quieto, paso, paso
    return out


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
        figuras = npc_ds(nombre) if nombre in DS else npc(nombre)
        idx, pal = hoja_hgss(figuras, ALTO[nombre], correr=False)
        guardar16(idx, pal, os.path.join(base, archivo))
        print(archivo, "(%s)" % nombre)


if __name__ == "__main__":
    main(sys.argv[1])
