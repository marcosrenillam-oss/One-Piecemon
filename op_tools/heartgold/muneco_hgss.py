#!/usr/bin/env python3
"""Muñecos de mapa montados con piezas de los personajes de HeartGold.

Cada personaje lleva la cabeza de un muñeco del juego y el cuerpo (con sus pasos) de otro,
pintados con los colores de sus láminas, y encima sus señas (cicatriz, nariz, gafas, espadas...).
Así tienen las mismas proporciones, contorno y sombreado que el resto de la gente del mapa.
Las piezas se leen del juego sin tocar (git HEAD de pokeheartgold), así que se puede repetir.
"""
import io, os, subprocess
import numpy as np
from PIL import Image

from recetas import LUFFY, RECETAS, RAMPAS

CARPETA = "files/fielddata/field_sprites/npc"
CUELLO, OJOS = 22, 19          # filas de la barbilla y de los ojos con el muñeco quieto
_originales = {}


def original(destino, nombre):
    """El muñeco del juego tal como viene: (imagen RGBA de 32 de ancho, 0 = transparente)."""
    if nombre not in _originales:
        ruta = "%s/%s.png" % (CARPETA, nombre)
        datos = subprocess.run(["git", "-C", destino, "show", "HEAD:" + ruta], capture_output=True)
        im = Image.open(io.BytesIO(datos.stdout) if datos.returncode == 0 else os.path.join(destino, ruta))
        idx = np.array(im)
        pal = np.array(im.getpalette()[:48], np.uint8).reshape(-1, 3)
        rgba = np.zeros(idx.shape + (4,), np.uint8)
        rgba[..., :3] = pal[idx]
        rgba[..., 3] = (idx != 0) * 255
        _originales[nombre] = rgba
    return _originales[nombre]


def _hex(c):
    c = c.lstrip("#")
    return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], float)


def _luz(c):
    return 0.299 * c[..., 0] + 0.587 * c[..., 1] + 0.114 * c[..., 2]


def _pintar(a, fuente, cambios):
    """Repinta las rampas de color de una pieza: el color más usado de cada rampa pasa a ser el
    pedido y los demás conservan su diferencia de sombra y brillo."""
    out = a.copy()
    visto = a[..., 3] > 0
    for rampa, destino in cambios.items():
        lista, _, tope = RAMPAS[fuente][rampa].partition("<")
        colores = [_hex(c) for c in lista.split(",")]
        vale = visto
        if tope:                       # la rampa comparte colores con la cara: solo vale por encima
            fila = np.arange(a.shape[0])
            vale = visto & ((fila % 32 < int(tope) - fila // 32 % 2)[:, None])
        masc = [vale & (np.abs(a[..., :3].astype(int) - c.astype(int)).sum(axis=2) == 0) for c in colores]
        usos = [int(m.sum()) for m in masc]
        if not sum(usos):
            continue
        medio = _luz(colores[int(np.argmax(usos))])
        base = _hex(destino)
        for c, m in zip(colores, masc):
            r = _luz(c) / max(medio, 1.0)
            if r <= 1:                                     # sombra: se oscurece tirando a morado, como el juego
                nuevo = base * np.array([r, r * 0.96, min(1.0, r * 1.06)])
            else:                                          # brillo: hacia el blanco
                t = (_luz(c) - medio) / max(255 - medio, 1.0)
                nuevo = base + (255 - base) * t
            out[m, :3] = np.clip(nuevo, 0, 255).astype(np.uint8)
    return out


def _marco(a, f):
    return a[32 * f:32 * f + 32]


def _senas(cuadro, f, senas):
    """Dibuja las señas: (dirección, x, y, color, ancla). dirección: d (de frente), u, l (mirando a
    la izquierda), r; si no hay 'r', es la 'l' en espejo. ancla: 'o' fila de los ojos, 't' coronilla."""
    d = "udlr"[f // 4]
    paso = f % 2
    filas = np.nonzero(cuadro[..., 3].any(axis=1))[0]
    cima = int(filas[0]) if len(filas) else 6
    hay_r = any(s[0] == "r" for s in senas)
    for dirs, x, y, color, ancla in senas:
        if d in dirs:
            xx = x
        elif d == "r" and "l" in dirs and not hay_r:
            xx = 31 - x
        else:
            continue
        yy = (OJOS - paso + y) if ancla == "o" else (cima + y)
        if 0 <= xx < 32 and 0 <= yy < 32:
            if color is None:
                cuadro[yy, xx] = 0
            else:
                cuadro[yy, xx, :3] = _hex(color).astype(np.uint8)
                cuadro[yy, xx, 3] = 255


def montar(destino, nombre):
    """(índices 32x512, paleta de 15 colores) del personaje, o None si no tiene receta."""
    if nombre not in RECETAS:
        return None
    return _indexar(np.vstack(_cuadros(destino, RECETAS[nombre])))


def _cuadros(destino, r):
    """Los 16 cuadros RGBA de una receta."""
    cabeza, cuerpo = r["cabeza"], r["cuerpo"]
    a = _pintar(original(destino, cabeza), cabeza, r["pc"])
    b = _pintar(original(destino, cuerpo), cuerpo, r["pb"])
    pelo = np.zeros(a.shape[:2], bool)                     # lo que cuelga por debajo de la barbilla
    for rampa in r["cae"]:
        for c in RAMPAS[cabeza][rampa].partition("<")[0].split(","):
            pelo |= np.abs(original(destino, cabeza)[..., :3].astype(int) - _hex(c).astype(int)).sum(axis=2) == 0
    pelo &= original(destino, cabeza)[..., 3] > 0
    cuadros = []
    for f in range(16):
        ca, cu, pl = _marco(a, f), _marco(b, f), _marco(pelo, f)
        corte = CUELLO - f % 2 + r["corte"]
        if cabeza == cuerpo and r["pc"] == r["pb"]:
            out = ca.copy()
        else:
            out = cu.copy()
            out[:corte] = ca[:corte]
            bajo = pl.copy()
            bajo[:corte] = False
            bajo[corte + 5:] = False
            out[bajo] = ca[bajo]
        _senas(out, f, r["senas"])
        cuadros.append(out)
    return cuadros


PUFO = [".bbb.", "bccbb", "bcccb", ".bbb."]
PUNO = [".ooooo..", "olosolo.", "olosoloo", "olllllso", "olssoodo", "olsssodo", ".osssdo.", "..oooo.."]
BRAZO = [".oo..", "ohho.", "ohhho", "ohkko", "okhko", "okkko", ".okko", "..oo."]


def _sello(cuadro, filas, x0, y0, colores, detras=False, espejo=False):
    for j, fila in enumerate(filas):
        for i, ch in enumerate(fila[::-1] if espejo else fila):
            x, y = x0 + i, y0 + j
            if ch != "." and 0 <= x < 32 and 0 <= y < 32 and not (detras and cuadro[y, x, 3]):
                cuadro[y, x, :3] = _hex(colores[ch]).astype(np.uint8)
                cuadro[y, x, 3] = 255


def _efectos(cuadro, f, efectos):
    """Lo que acompaña a las formas: puños gigantes, brazos de Haki y vapor (por detrás)."""
    d = f // 4                                             # 0 espalda, 1 frente, 2 izquierda, 3 derecha
    bote = -(f % 2)
    if "punos" in efectos:
        c = dict(zip("lsd", (efectos["punos"][0], efectos["punos"][0], efectos["punos"][1])), o=efectos["punos"][2])
        c["l"] = "#ffece0"
        sitios = {0: ((1, False), (23, True)), 1: ((1, False), (23, True)), 2: ((4, False),), 3: ((20, True),)}[d]
        for k, (x, espejo) in enumerate(sitios):
            sube = 1 if f % 4 == (1 if k == 0 else 3) else 0
            _sello(cuadro, PUNO, x, 21 + bote - sube, c, espejo=espejo)
    if "haki" in efectos:
        c = dict(zip("hko", efectos["haki"]))
        sitios = {0: ((5, False), (22, True)), 1: ((5, False), (22, True)), 2: ((12, False),), 3: ((15, True),)}[d]
        for x, espejo in sitios:
            _sello(cuadro, BRAZO, x, 21 + bote, c, espejo=espejo)
    if "vapor" in efectos:
        c = dict(c=efectos["vapor"][0], b=efectos["vapor"][1])
        v = f % 4
        sitios = [(2, 9 - v % 2 * 2), (25, 12 + v % 2), (24, 2 + v), (3, 22 - v)]
        if efectos.get("mas_vapor"):
            sitios += [(8, 1 + v % 2 * 2), (18, 0 + (v + 1) % 2 * 2), (1, 16 + v % 2), (26, 20 - v % 2 * 2)]
        for x, y in sitios:
            _sello(cuadro, PUFO, x, y, c, detras=True)


def montar_luffy(destino, forma):
    """32 cuadros (andar y correr) de una de las formas de Luffy."""
    receta, efectos = LUFFY[forma]
    cuadros = _cuadros(destino, receta)
    for f, cuadro in enumerate(cuadros):
        _efectos(cuadro, f, efectos)
    return _indexar(np.vstack(cuadros + cuadros))


def _indexar(a):
    visto = a[..., 3] > 0
    colores, inversa, usos = np.unique(a[visto][:, :3], axis=0, return_inverse=True, return_counts=True)
    colores = colores.astype(float)
    usos = usos.astype(float)
    mapa = np.arange(len(colores))
    vivos = list(range(len(colores)))
    while len(vivos) > 15:                                 # se juntan los dos colores más parecidos
        c = colores[vivos]
        dif = ((c[:, None] - c[None]) ** 2 * np.array([2.0, 4.0, 3.0])).sum(axis=2)
        peso = usos[vivos]
        coste = dif * np.minimum(peso[:, None], peso[None])
        coste[np.tril_indices(len(vivos))] = np.inf
        i, j = np.unravel_index(int(np.argmin(coste)), coste.shape)
        i, j = vivos[i], vivos[j]
        if usos[j] > usos[i]:
            i, j = j, i
        usos[i] += usos[j]
        mapa[mapa == j] = i
        vivos.remove(j)
    idx = np.zeros(a.shape[:2], np.uint8)
    pos = {v: k for k, v in enumerate(vivos)}
    idx[visto] = [1 + pos[mapa[k]] for k in np.ravel(inversa)]
    pal = [tuple(int(v) for v in colores[i]) for i in vivos]
    return idx, pal
