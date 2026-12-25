#!/usr/bin/env python3
"""Sprites de combate para HeartGold (frente y espalda de 80x80), sacados de las láminas del
usuario con los mismos recortes que ya se afinaron para Esmeralda, pero a más resolución.

dibujar(clave) -> (frente, espalda, paleta) como RGBA de 80x80 y 15 colores.
guardar(dir_phg, numero, clave) escribe los PNG de files/poketool/pokegra/pokegra/NNNN.
"""
import os, sys
import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "sprites"))
import desde_lamina as L
import retoque_combate as R
import tripulacion_combate as TC
import luffy_combate_usuario as LU
import fieras

TRANSP = (115, 197, 164)
LADO = 80
SUELO_FRENTE, SUELO_ESPALDA = 4, 0      # filas vacías bajo los pies (se anotan en height.narc)

_luffy = None


def _lamina_luffy():
    global _luffy
    if _luffy is None:
        _luffy = np.array(Image.open(os.path.join(LU.REF, "luffy_formas_combate.webp")).convert("RGB")).astype(int)
    return _luffy


# jefes y tripulación nuevos: frente y espalda recortados de sus láminas de combate
# (op_tools/sprites/referencias/combate_<clave>.webp): clave -> (caja del frente, caja de la espalda)
HOJAS = {"buggy": ((8, 8, 174, 192), (182, 8, 347, 192)), "kuro": ((8, 8, 144, 260), (152, 8, 284, 260)),
         "arlong": ((8, 8, 238, 235), (246, 8, 441, 235)), "smoker": ((8, 8, 200, 155), (208, 8, 400, 156)),
         "usopp": ((22, 8, 163, 185), (171, 8, 319, 185)), "krieg": ((8, 8, 120, 111), (128, 8, 242, 115)),
         "sanji": ((8, 8, 72, 65), (80, 8, 144, 80))}


# Monte Colubo: primer fotograma de cada fila de su lámina (heartgold/laminas/colubo_combate.webp)
COLUBO = {"garp": ((105, 311, 199, 397), (105, 401, 199, 489)), "dadan": ((616, 311, 710, 397), (616, 401, 710, 489)),
          "ace": ((1126, 311, 1219, 397), (1126, 401, 1219, 489)), "sabo": ((105, 737, 199, 831), (105, 836, 199, 925))}


def _sin_sombra(img, recorta=True):
    """Fuera la sombra gris que la lámina pinta bajo los pies."""
    a = np.array(img).copy()
    alto = a.shape[0]
    mx, mn = a[..., :3].max(axis=2).astype(int), a[..., :3].min(axis=2).astype(int)
    sombra = (mn > 80) & (mx - mn < 60) & (a[..., 3] > 0)
    sombra[: alto - max(4, alto // 14)] = False
    a[sombra, 3] = 0
    if recorta:
        ys, xs = np.nonzero(a[..., 3])
        a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return Image.fromarray(a, "RGBA")


def _limpia(img):
    """Quita lo que se cuela de la lámina: el crema encerrado (entre las piernas), la sombra
    de los pies y los trozos sueltos pequeños."""
    a = np.array(img).copy()
    r, g, b = (a[..., i].astype(int) for i in range(3))
    crema = (r >= 232) & (g >= 226) & (b >= 195) & (r - b >= 5) & (a[..., 3] > 0)
    etq, tam = L._componentes(crema)
    for i in range(1, len(tam)):
        if tam[i] >= 40:
            a[etq == i, 3] = 0
    a = np.array(_sin_sombra(Image.fromarray(a, "RGBA"), recorta=False))
    etq, tam = L._componentes(a[..., 3] > 0)
    for i in range(1, len(tam)):
        if tam[i] < 0.03 * max(tam):
            a[etq == i, 3] = 0
    ys, xs = np.nonzero(a[..., 3])
    return Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


def _encaja(pieza, ancho, alto, abajo):
    esc = min(ancho / pieza.size[0], alto / pieza.size[1])
    return L.colocar(L.escalar(pieza, esc), LADO, LADO, abajo=abajo)


# Los personajes de la lámina de Esmeralda: clave -> (quién, forma)
def _suelto(carpeta, cara):
    """Los enemigos salvajes ya tienen su dibujo de 64x64 de la versión de Esmeralda."""
    im = Image.open(os.path.join(AQUI, "..", "..", "graphics", "pokemon", "onepiece", carpeta, cara + ".png"))
    a = np.array(im.convert("RGBA")).copy()
    a[np.array(im) == 0, 3] = 0
    a = a[:64]
    ys, xs = np.nonzero(a[..., 3])
    return Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


def _piezas(clave, forma):
    if clave == "luffy":
        A = _lamina_luffy()
        fcaja, suelo, ecaja = LU.FORMAS[forma]
        return LU.corta(A, fcaja, suelo), LU.corta(A, ecaja), {}
    if clave in COLUBO:
        lam = Image.open(os.path.join(AQUI, "..", "..", "heartgold", "laminas", "colubo_combate.webp")).convert("RGB")
        fr, es = (_limpia(L.recortar(lam, c, None, tolerancia=24, desde_borde=True, huecos=False)) for c in COLUBO[clave])
        return fr, es, {}
    if clave in HOJAS:
        fr, es = (_limpia(TC.cortar("combate_" + clave, c, filas_sombra=45)) for c in HOJAS[clave])
        return fr, es, {}
    fr, es = TC.DIBUJO[clave]
    a, b = fr(forma), es(forma)
    if clave in ("zoro", "nami"):
        a, b = _sin_sombra(a), _sin_sombra(b)
    return a, b, TC.PERSONAJES[clave]["formas"][forma]


def dibujar(clave, forma="base", alto=72):
    """alto = altura del frente en píxeles (los grandes, hasta 76)."""
    if clave in fieras.CARPETAS:            # píxel a píxel: ni se escalan ni se les repasa el borde
        fr = L.colocar(_suelto(clave, "anim_front"), LADO, LADO, abajo=SUELO_FRENTE)
        es = L.colocar(_suelto(clave, "back"), LADO, LADO, abajo=SUELO_ESPALDA)
        return fr, es, L.paleta_croma([fr, fr, es])
    im_fr, im_es, cfg = _piezas(clave, forma)
    fr = R.contorno(_encaja(im_fr, LADO - 4, alto, SUELO_FRENTE))
    es = R.contorno(_encaja(im_es, LADO - 2, LADO - 2, SUELO_ESPALDA))
    if "aura" in cfg:
        fr = R.aura(fr, *cfg["aura"], nivel=cfg["nivel"], semilla=3)
        es = R.aura(es, *cfg["aura"], nivel=cfg["nivel"], semilla=9)
    imgs = [fr, fr, es]
    if cfg.get("muestra"):
        m = np.zeros((24, 24 * len(cfg["muestra"]), 4), np.uint8)
        for k, col in enumerate(cfg["muestra"]):
            m[:, 24 * k:24 * k + 24] = list(col) + [255]
        imgs.append(Image.fromarray(m, "RGBA"))
    return fr, es, L.paleta_croma(imgs)


def guardar(phg, numero, clave, forma="base", alto=72):
    """Los dos fotogramas de 80x80 (el segundo, respirando 1 px) en male/ y female/."""
    fr, es, pal = dibujar(clave, forma, alto)
    carpeta = os.path.join(phg, "files", "poketool", "pokegra", "pokegra", "%04d" % numero)
    for nombre, img, suelo in (("front", fr, SUELO_FRENTE), ("back", es, SUELO_ESPALDA)):
        dos = np.hstack([L.indexar(img, pal),
                         L.indexar(L.colocar(img.crop(img.getbbox()), LADO, LADO, abajo=max(0, suelo - 1),
                                             dx=img.getbbox()[0] + (img.getbbox()[2] - img.getbbox()[0]) // 2 - LADO // 2),
                                   pal)])
        for sexo in ("male", "female"):
            ruta = os.path.join(carpeta, sexo, nombre + ".png")
            if os.path.exists(ruta) and os.path.getsize(ruta):
                # el juego espera 4 bits y 16 colores; con 8 bits el sprite sale deshecho
                im = Image.fromarray(np.ascontiguousarray(dos), "P")
                im.putpalette([v for col in [TRANSP] + list(pal) for v in col])
                im.save(ruta, bits=4)
    return fr, es, pal


if __name__ == "__main__":            # hoja de control: python3 combate_sprites.py salida.png clave:forma ...
    casos = [a.split(":") for a in sys.argv[2:]]
    hoja = Image.new("RGB", (160 * len(casos), 80), (200, 220, 200))
    for k, c in enumerate(casos):
        fr, es, pal = dibujar(c[0], c[1] if len(c) > 1 else "base")
        for j, img in enumerate((fr, es)):
            idx = L.indexar(img, pal)
            rgb = np.array([(200, 220, 200)] + list(pal), np.uint8)[idx]
            hoja.paste(Image.fromarray(rgb), (160 * k + 80 * j, 0))
    hoja.resize((hoja.width * 4, 320), Image.NEAREST).save(sys.argv[1])
