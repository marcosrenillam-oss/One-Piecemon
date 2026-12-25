#!/usr/bin/env python3
"""Sprites de combate para HeartGold (frente y espalda de 80x80), sacados de las láminas del
usuario con los mismos recortes que ya se afinaron para Esmeralda, pero a más resolución.

dibujar(clave) -> (frente, espalda, paleta) como RGBA de 80x80 y 15 colores.
guardar(dir_phg, numero, clave) escribe los PNG de files/poketool/pokegra/pokegra/NNNN.
"""
import os, shutil, sys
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


# Grand Line: varios personajes por lámina: clave -> (lámina, caja del frente, caja de la espalda)
VARIOS = {
    "igaram": ("wp_01", (1262, 165, 1380, 310), (1386, 165, 1506, 310)),
    "missmonday": ("wp_01", (1262, 606, 1380, 768), (1386, 606, 1506, 768)),
    "mr5": ("wp_02", (912, 188, 1022, 428), (1046, 188, 1156, 428)),
    "valentine": ("wp_02", (902, 622, 1018, 878), (1042, 622, 1158, 878)),
    "robin": ("wp_03", (40, 728, 165, 1020), (200, 728, 338, 1020)),
    "mr9": ("wp_04", (236, 748, 346, 946), (346, 748, 446, 946)),
    "russell": ("wp_05", (18, 663, 138, 808), (140, 663, 262, 808)),
    "mira": ("wp_05", (276, 663, 398, 808), (400, 663, 522, 808)),
    "kato": ("wp_05", (530, 663, 652, 808), (654, 663, 774, 808)),
    "vela": ("wp_05", (784, 663, 906, 808), (908, 663, 1024, 808)),
    "mr13": ("wp_05", (1038, 663, 1158, 808), (1160, 663, 1274, 808)),
    "friday": ("wp_05", (1286, 663, 1410, 808), (1412, 663, 1526, 808)),
}


# Little Garden: las láminas están en heartgold/laminas (las mismas de los muñecos del mapa)
_LG = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "lg_")
VARIOS.update({
    "dorry": (_LG + "gigantes", (55, 770, 340, 962), (405, 775, 700, 962)),
    "brogy": (_LG + "gigantes", (812, 772, 1122, 964), (1178, 775, 1426, 964)),
    "mr3": (_LG + "agentes", (1025, 150, 1272, 350), (1285, 188, 1478, 350)),
    "goldenweek": (_LG + "agentes", (1022, 394, 1242, 570), (1282, 394, 1464, 570)),
    "mr3cera": (_LG + "agentes", (1022, 592, 1252, 848), (1282, 592, 1478, 848)),
})
FAUNA = {"trex": (94, 245), "tricera": (251, 404), "sauro": (411, 562), "ptero": (573, 679), "smilodon": (712, 846),
         "pez": (853, 1004)}
VARIOS.update({n: (_LG + "fauna", (1025, y0, 1268, y1), (1270, y0, 1506, y1)) for n, (y0, y1) in FAUNA.items()})


# Isla de Drum: recortes de sus láminas de personaje (heartgold/laminas/dr_*.webp)
_DR = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "dr_")
VARIOS.update({
    "chopper": (_DR + "chopper", (318, 564, 470, 724), (318, 775, 470, 940)),
    "wapol": (_DR + "wapol", (30, 383, 196, 532), (208, 383, 370, 532)),
    "wapol_casa": (_DR + "wapol", (776, 362, 942, 534), (956, 362, 1112, 534)),
    "wapol_arma": (_DR + "wapol", (1148, 352, 1332, 535), (1338, 352, 1518, 535)),
    "dalton": (_DR + "dalton", (1188, 108, 1334, 328), (1376, 108, 1516, 328)),
    "chess": (_DR + "chess", (20, 163, 166, 472), (192, 176, 345, 472)),
    "kuromarimo": (_DR + "chess", (490, 205, 682, 468), (678, 205, 842, 468)),
    "chessmarimo": (_DR + "chess", (975, 148, 1182, 468), (1200, 156, 1380, 468)),
    "lapahn": (_DR + "fauna", (476, 552, 576, 662), (577, 552, 670, 662)),
    "bear": (_DR + "fauna", (694, 552, 790, 664), (791, 552, 888, 664)),
    "walkie": (_DR + "fauna", (906, 555, 1008, 662), (1009, 555, 1108, 662)),
    "reno": (_DR + "fauna", (1128, 555, 1219, 664), (1219, 555, 1308, 664)),
    "cabra": (_DR + "fauna", (1345, 562, 1422, 662), (1423, 562, 1508, 662)),
    "soldado_dr": (_DR + "fauna", (45, 562, 134, 662), (137, 562, 230, 662)),
})
CLAROS = ("lapahn", "walkie", "cabra")          # blancos: no hay sombra que buscar bajo los pies
HUECO_DR = {"wapol": 3, "lapahn": 3}             # contornos con roturas más grandes
PIES_DR = ("dalton", "chess", "kuromarimo", "chessmarimo")


def _crece(m):
    n = m.copy()
    n[1:] |= m[:-1]
    n[:-1] |= m[1:]
    n[:, 1:] |= n[:, :-1].copy()
    n[:, :-1] |= n[:, 1:].copy()
    return n


def _por_contorno(lamina, caja, hueco=1, pies=False):
    """Recorte para las láminas de la nieve: el papel llega hasta el contorno oscuro y lo de dentro,
    aunque sea tan claro como el papel (pieles blancas), es del personaje. hueco = cuántos píxeles
    se engorda el contorno para tapar sus roturas. pies: fuera también el papel y la sombra gris
    que quedan entre las piernas."""
    A = np.array(lamina.crop(caja)).astype(int)
    mx, mn = A.max(axis=2), A.min(axis=2)
    claro = (mn > 175) & (mx - mn < 45)
    muro = ~claro
    for _ in range(hueco):
        muro = _crece(muro)
    etq, _ = L._componentes(~muro)
    borde = set(np.concatenate([etq[0], etq[-1], etq[:, 0], etq[:, -1]])) - {0}
    fuera = np.isin(etq, list(borde))
    for _ in range(hueco + 1):
        fuera = _crece(fuera) & claro
    if pies:
        alto = A.shape[0]
        bajo = np.zeros(claro.shape, bool)
        bajo[int(alto * 0.84):] = True
        gris = (mn > 95) & (mx - mn < 34)
        etq, tam = L._componentes(claro | gris)
        for i in range(1, len(tam)):
            ys = np.nonzero(etq == i)[0]
            if ys.max() > alto * 0.9 and ys.min() > alto * 0.7:
                fuera |= etq == i
        fuera |= gris & bajo
    a = np.dstack([A, np.where(fuera, 0, 255)]).astype(np.uint8)
    return Image.fromarray(a, "RGBA")


def _rellena_arriba(img, parte=0.45):
    """La capucha blanca de Wapol de espaldas casi no tiene contorno: se rellena de lado a lado."""
    a = np.array(img).copy()
    filas = np.nonzero(a[..., 3].any(axis=1))[0]
    for y in range(filas[0], filas[0] + int((filas[-1] - filas[0]) * parte)):
        xs = np.nonzero(a[y, :, 3])[0]
        if len(xs):
            a[y, xs.min():xs.max() + 1, 3] = 255
    return Image.fromarray(a, "RGBA")


def _sin_matas(img, clave):
    """Quita la hierba (o la sombra azul del que vuela) que la lámina pinta bajo la fauna."""
    a = np.array(img).copy()
    r, g, b = (a[..., i].astype(int) for i in range(3))
    if clave == "ptero":
        fuera = (b > r + 25) & (a[..., 3] > 0)
    else:
        fuera = (g > r + 12) & (g > b + 8) & (a[..., 3] > 0)
    fuera[: int(a.shape[0] * 0.72)] = False
    if clave != "pez":
        a[fuera, 3] = 0
        etq, tam = L._componentes(a[..., 3] > 0)                # las briznas que quedan sueltas
        for i in range(1, len(tam)):
            if tam[i] < 0.04 * max(tam):
                a[etq == i, 3] = 0
    ys, xs = np.nonzero(a[..., 3])
    return Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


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


def _limpia(img, sombra=True, crema_fuera=True):
    """Quita lo que se cuela de la lámina: el crema encerrado (entre las piernas), la sombra
    de los pies y los trozos sueltos pequeños. sombra=False para los que son grises o blancos,
    que si no se quedan sin pies."""
    a = np.array(img).copy()
    r, g, b = (a[..., i].astype(int) for i in range(3))
    crema = (r >= 232) & (g >= 226) & (b >= 195) & (r - b >= 5) & (a[..., 3] > 0)
    etq, tam = L._componentes(crema if crema_fuera else crema & False)
    for i in range(1, len(tam)):
        if tam[i] >= 40:
            a[etq == i, 3] = 0
    if sombra:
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
    if clave in VARIOS:
        clara = clave in FAUNA or clave == "mr3cera" or clave in CLAROS            # no hay sombra que buscar
        if VARIOS[clave][0].startswith(_DR):            # pieles blancas: manda el contorno
            lam = Image.open(VARIOS[clave][0] + ".webp").convert("RGB")
            fr, es = (_limpia(_por_contorno(lam, c, HUECO_DR.get(clave, 1), clave in PIES_DR), sombra=False,
                              crema_fuera=False) for c in VARIOS[clave][1:])
            if clave == "wapol":
                es = _rellena_arriba(es)
            return fr, es, {}
        fr, es = (_limpia(TC.cortar(VARIOS[clave][0], c, filas_sombra=1 if clara else 45), sombra=not clara)
                  for c in VARIOS[clave][1:])
        if clave in FAUNA:
            fr, es = _sin_matas(fr, clave), _sin_matas(es, clave)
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
        # hay especies del juego de un solo sexo, con la otra carpeta vacía: aquí se llenan las dos,
        # que el personaje puede ser de cualquiera
        rutas = [os.path.join(carpeta, sexo, nombre + ".png") for sexo in ("male", "female")]
        llena = next((r for r in rutas if os.path.exists(r) and os.path.getsize(r)), None)
        for ruta in rutas:
            if llena:
                if ruta != llena and os.path.exists(llena + ".key"):
                    shutil.copyfile(llena + ".key", ruta + ".key")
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
