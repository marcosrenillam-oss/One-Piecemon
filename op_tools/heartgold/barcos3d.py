#!/usr/bin/env python3
"""Los barcos amarrados son modelos 3D hechos a partir de la vista de perfil de cada barco en las
láminas del usuario: el casco tiene volumen (proa en punta, costados abiertos, castillos), encima va
una cubierta con las tablas del propio juego y sobre ella el aparejo con sus velas y banderas.

Ocupan el sitio de edificios de ciudades de Johto que aquí no existen, en el archivo de edificios del
exterior (files/a/0/4/0 y su lista de animaciones, files/a/1/0/7): el juego los carga igual que a los
suyos. (Añadirlos al final, a partir del 340, cuelga el juego.)"""
import math
import os
import struct

import numpy as np
from PIL import Image, ImageEnhance

import nsbmd
import texturas_op

# los huecos: edificios de Ciudad Trigal, Ciudad Orquídea y compañía
HUECOS = list(range(251, 262)) + list(range(284, 291))

# La memoria de vídeo de la DS va muy justa (si se pasa, lo último en cargar, tu barco, sale a
# rayas negras): cada barco gasta según su tamaño. (casco, aparejo) en téxeles.
def tamanos(largo):
    if largo >= 120:
        return (128, 16), (64, 64)
    if largo >= 90:
        return (128, 16), (64, 32)
    return (64, 16), (32, 32)


# nombre: (tamaño, largo en el juego, manga, lámina, x0, y0, x1, cubierta, agua, castillos)
# Las medidas son puntos de la lámina del usuario, sobre la vista de perfil con la proa a la
# izquierda: de arriba (y0) a la cubierta va el aparejo y de la cubierta al agua, el casco.
# Los castillos (xa, xb, techo) son lo que sube por encima de la cubierta y forma parte del casco:
# el castillo de popa, los mascarones de cabeza de gato, pez o tiburón.
BARCOS = {
    "redforce": (1.3, 136, 17, "rojo", 806, 20, 1432, 296, 402, ((1318, 1432, 205), (868, 946, 250))),
    "bezan": (1.1, 104, 15, "syrup", 931, 622, 1104, 740, 773, ((931, 972, 682), (1038, 1104, 712))),
    "dreadnaught": (1.3, 136, 17, "baratie", 990, 136, 1230, 252, 284, ((1148, 1230, 218),)),
    "mihawk": (0.65, 64, 10, "baratie", 1032, 334, 1180, 454, 480, ()),
    "sabagashira": (1.0, 100, 16, "baratie", 1003, 522, 1228, 636, 669, ((1003, 1072, 590), (1166, 1228, 596))),
    "fullbody": (0.9, 96, 14, "baratie", 1004, 716, 1218, 846, 879, ((1150, 1218, 826),)),
    "shark": (1.1, 104, 16, "arlong", 262, 236, 390, 346, 370, ((262, 306, 308), (352, 390, 326))),
    "marina": (1.0, 100, 15, "arlong", 262, 514, 386, 608, 629, ((346, 386, 588),)),
    "pesquero": (0.65, 62, 11, "arlong", 268, 748, 380, 820, 843, ()),
}


def _bgr555(c):
    return (c[0] >> 3) | ((c[1] >> 3) << 5) | ((c[2] >> 3) << 10)


def _rgb(v):
    return tuple(((v >> s) & 31) * 255 // 31 for s in (0, 5, 10))


def _tono(color, luz):
    """'color' aclarado u oscurecido según la luz (0..1) del punto original."""
    if luz >= 0.72:
        k = (luz - 0.72) / 0.28 * 0.45
        return tuple(int(c + (255 - c) * k) for c in color)
    k = 0.35 + 0.65 * luz / 0.72
    return tuple(int(c * k) for c in color)


def _juntar(mdl, tex0):
    """Un BMD0 con su modelo y sus texturas."""
    cab = struct.pack("<4sHHIHH", b"BMD0", 0xFEFF, 2, 24 + len(mdl) + len(tex0), 16, 2)
    return cab + struct.pack("<II", 24, 24 + len(mdl)) + mdl + tex0


def _sin_papel(a):
    """La vista de la lámina con el papel de alrededor transparente (RGBA)."""
    orla = np.concatenate([a[0], a[:, 0], a[:, -1]])
    fondo = np.median(orla, axis=0)
    igual = np.abs(a - fondo).max(axis=2) <= 34
    if fondo.min() > 215:
        igual |= (a.min(axis=2) > 222) & (a.max(axis=2) - a.min(axis=2) < 16)
    # solo es fondo lo que se alcanza desde el borde (las velas también son blancas) y los huecos
    # grandes entre palos y jarcias
    fuera = np.zeros_like(igual)
    fuera[0], fuera[-1], fuera[:, 0], fuera[:, -1] = igual[0], igual[-1], igual[:, 0], igual[:, -1]
    while True:
        mas = fuera.copy()
        mas[1:] |= fuera[:-1]
        mas[:-1] |= fuera[1:]
        mas[:, 1:] |= fuera[:, :-1]
        mas[:, :-1] |= fuera[:, 1:]
        mas &= igual
        if (mas == fuera).all():
            break
        fuera = mas
    if fondo.min() <= 215:                       # sobre fondo oscuro no hay blancos que confundir
        fuera = igual
    else:                                        # papel encerrado entre cabos: es más blanco que una vela
        fuera = fuera | (a.min(axis=2) > 247)
    return np.dstack([a, np.where(fuera, 0, 255)]).astype(np.uint8)


def vistas(laminas, ficha):
    """Del perfil del usuario salen dos dibujos: el casco (con sus castillos) y el aparejo."""
    _, _, _, lamina, x0, y0, x1, yc, ya, castillos = ficha
    im = Image.open(os.path.join(laminas, "barcos_%s.webp" % lamina)).convert("RGB")
    a = _sin_papel(np.array(im.crop((x0 - 3, y0 - 3, x1 + 3, ya))).astype(int))[3:, 3:-3]
    alto_casco = ya - min([yc] + [t for _, _, t in castillos])
    casco = a[ya - y0 - alto_casco:].copy()
    aparejo = a[:yc - y0].copy()
    en_castillo = np.zeros(a.shape[:2], bool)
    for xa, xb, t in castillos:
        en_castillo[t - y0:, xa - x0:xb - x0] = True
    aparejo[en_castillo[:yc - y0]] = 0
    fuera = ~en_castillo[ya - y0 - alto_casco:]
    fuera[alto_casco - (ya - yc):] = False
    casco[fuera] = 0
    tam_casco, tam_aparejo = tamanos(ficha[1])
    return (Image.fromarray(casco).resize(tam_casco, Image.LANCZOS),
            Image.fromarray(aparejo).resize(tam_aparejo, Image.LANCZOS))


def _textura_rgba(im):
    """Textura de 16 colores (el 0, transparente) de cualquier tamaño potencia de dos."""
    a = np.array(im.convert("RGBA"))
    solido = a[..., 3] >= 128
    pix = Image.fromarray(a[..., :3][solido][None, :, :])
    pal = pix.quantize(15, Image.MEDIANCUT, dither=Image.NONE)
    cols = np.array(pal.getpalette()[:45]).reshape(-1, 3)
    dif = ((a[..., None, :3].astype(int) - cols[None, None]) ** 2).sum(axis=-1)
    idx = np.where(solido, dif.argmin(axis=-1) + 1, 0).astype(np.uint8).ravel()
    datos = bytes((idx[0::2] | (idx[1::2] << 4)).astype(np.uint8))
    ancho, alto = im.size
    param = ((ancho.bit_length() - 4) << 20) | ((alto.bit_length() - 4) << 23) | (3 << 26) | (1 << 29)
    paleta = struct.pack("<H", _bgr555((255, 0, 255)))
    paleta += b"".join(struct.pack("<H", _bgr555(tuple(int(v) for v in c))) for c in cols)
    paleta += b"\0" * (32 - len(paleta))
    return (param, 0x80008000 | ancho | (alto << 11), datos), (0, paleta)


def _manga(u):
    """Media anchura del casco a lo largo (0 proa, 1 popa): proa en punta y popa redondeada."""
    if u < 0.34:
        return 0.08 + 0.92 * math.sin(u / 0.34 * math.pi / 2) ** 0.8
    if u > 0.84:
        return 1.0 - (u - 0.84) / 0.16 * 0.4
    return 1.0


def _mallas(ficha):
    """Las caras del barco: costados del casco (con volumen), cubierta de tablas, cierres de popa
    y de los castillos, y el aparejo, algo abombado y echado hacia atrás para que la cámara lo vea."""
    _, largo, manga, _, x0, y0, x1, yc, ya, castillos = ficha
    k = largo / (x1 - x0)
    alto_casco = (ya - min([yc] + [t for _, _, t in castillos])) * k
    cubierta = (ya - yc) * k
    alto_tela = min((yc - y0) * k, 76.0)
    casco, tablas, tela = [], [], []
    (ancho_casco, alto_t_casco), (ancho_tela, alto_t) = tamanos(largo)
    n = 16
    cortes = {0.0, 1.0} | {i / n for i in range(n + 1)}
    for xa, xb, _ in castillos:
        cortes |= {(xa - x0) / (x1 - x0), (xb - x0) / (x1 - x0)}
    cortes = sorted(min(1.0, max(0.0, c)) for c in cortes)

    def piso(u):
        x = x0 + u * (x1 - x0)
        techos = [t for xa, xb, t in castillos if xa <= x <= xb]
        return (ya - min(techos)) * k if techos else cubierta

    def t_de(y):
        return alto_t_casco * (alto_casco - y) / alto_casco

    pisos = []
    for ua, ub in zip(cortes, cortes[1:]):
        if ub - ua < 1e-6:
            continue
        xa, xb = -largo / 2 + largo * ua, -largo / 2 + largo * ub
        wa, wb = manga * _manga(ua), manga * _manga(ub)
        sa, sb = ancho_casco * ua, ancho_casco * ub
        for lado in (1, -1):
            # bajo la cubierta el costado se abre hacia arriba, como un casco
            casco.append([((xa, 0, lado * wa * 0.62), (sa, alto_t_casco)), ((xb, 0, lado * wb * 0.62), (sb, alto_t_casco)),
                          ((xb, cubierta, lado * wb), (sb, t_de(cubierta))),
                          ((xa, cubierta, lado * wa), (sa, t_de(cubierta)))])
            if alto_casco > cubierta + 0.5:        # borda y castillos, en vertical
                casco.append([((xa, cubierta, lado * wa), (sa, t_de(cubierta))),
                              ((xb, cubierta, lado * wb), (sb, t_de(cubierta))),
                              ((xb, alto_casco, lado * wb), (sb, 0)), ((xa, alto_casco, lado * wa), (sa, 0))])
        h = piso((ua + ub) / 2) - 1.5
        largo_t = min(16.0, xb - xa)
        for za, zb in ((-wa * 0.95, 0), (0, wa * 0.95)):
            s1 = largo_t
            t1 = min(16.0, zb - za)
            tablas.append([((xa, h, za), (0, 0)), ((xa, h, zb), (0, t1)),
                           ((xb, h, zb * wb / wa), (s1, t1)), ((xb, h, za * wb / wa), (s1, 0))])
        pisos.append((xa, h, wa * 0.95))
    # el frente de cada castillo y el espejo de popa, de tablas
    saltos = [(x, min(a, b), max(a, b), w) for (_, a, _), (x, b, w) in zip(pisos, pisos[1:]) if abs(a - b) > 1]
    saltos.append((largo / 2, 0.5, pisos[-1][1], manga * _manga(1.0) * 0.8))
    for x, abajo, arriba, w in saltos:
        alto = min(16.0, arriba - abajo)
        for za, zb in ((-w, 0), (0, w)):
            ancho_t = min(16.0, zb - za)
            tablas.append([((x, abajo, za), (0, alto)), ((x, abajo, zb), (ancho_t, alto)),
                           ((x, arriba, zb), (ancho_t, 0)), ((x, arriba, za), (0, 0))])
    m = 6
    base = cubierta - 1.0
    for i in range(m):
        ua, ub = i / m, (i + 1) / m
        xa, xb = -largo / 2 + largo * ua, -largo / 2 + largo * ub
        za, zb = 4.5 * math.sin(math.pi * ua), 4.5 * math.sin(math.pi * ub)
        tela.append([((xa, base + alto_tela, za - 7), (ancho_tela * ua, 0)), ((xa, base, za), (ancho_tela * ua, alto_t)),
                     ((xb, base, zb), (ancho_tela * ub, alto_t)), ((xb, base + alto_tela, zb - 7), (ancho_tela * ub, 0))])
    return casco, tela, tablas


def _barco(k, ficha, laminas, info, nodos, material, cubierta):
    """Un modelo 3D entero con sus tres texturas: casco y aparejo del dibujo, tablas del juego."""
    casco, aparejo = vistas(laminas, ficha)
    imagenes = {"op_bc%d" % k: casco, "op_bv%d" % k: aparejo, "op_btab": cubierta}
    tex, plt = {}, {}
    for nombre, im in imagenes.items():
        tex[nombre], plt[nombre + "_pl"] = _textura_rgba(im)
    grupos = []
    for nombre, caras in zip(imagenes, _mallas(ficha)):
        ancho, alto = imagenes[nombre].size
        bloque = bytearray(material)
        struct.pack_into("<HH", bloque, 32, ancho, alto)
        struct.pack_into("<ii", bloque, 36, 4096, 4096)
        grupos.append(dict(mat="m_" + nombre, tex=nombre, plt=nombre + "_pl", bloque=bytes(bloque), caras=caras))
    bmd = nsbmd.modelo("op_barco%d" % k, grupos, info, nodos)
    mdl = bmd[nsbmd.u32(bmd, 16):]
    return _juntar(mdl, nsbmd.btx_escribir(tex, plt)[20:])


def _texturas_molino():
    """Del molino de la lámina del usuario: la fachada con su puerta, la pared, el tejado y las aspas."""
    im = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "heartgold",
                                 "barco", "molino.png")).convert("RGB")
    a = np.array(im)
    fondo = (a[..., 0] > 240) & (a[..., 1] < 20) & (a[..., 2] > 240)
    rgba = Image.fromarray(np.dstack([a, np.where(fondo, 0, 255)]).astype(np.uint8), "RGBA")
    fachada = rgba.crop((17, 93, 49, 125))
    pared = rgba.crop((18, 93, 26, 117)).resize((16, 32), Image.NEAREST)
    tejado = rgba.crop((22, 76, 42, 90)).resize((32, 16), Image.NEAREST)
    # un aspa (la de arriba a la izquierda, que no tapa a la torre) y sus tres giros
    aspa = np.array(rgba.crop((4, 37, 32, 65)))
    y, x = np.mgrid[0:28, 0:28]
    aspa[..., 3] = np.where((np.abs(x - y) <= 9) & (x + y < 49), aspa[..., 3], 0)
    aspa = Image.fromarray(aspa, "RGBA")
    aspas = Image.new("RGBA", (64, 64))
    for giro, sitio in ((0, (4, 4)), (270, (32, 4)), (180, (32, 32)), (90, (4, 32))):
        girada = aspa.rotate(giro, Image.NEAREST)
        aspas.alpha_composite(girada, sitio)
    eje = np.array(aspas)
    yy, xx = np.mgrid[0:64, 0:64]
    d = np.hypot(xx - 31.5, yy - 31.5)
    eje[d <= 5] = (74, 40, 30, 255)
    eje[d <= 3] = (150, 88, 52, 255)
    return {"op_mof": fachada, "op_mop": pared, "op_mot": tejado, "op_moa": Image.fromarray(eje, "RGBA")}


def _molino(info, nodos, material):
    """El molino entero en 3D: torre de ocho caras, tejado en punta y las aspas delante."""
    imagenes = _texturas_molino()
    caras = {n: [] for n in imagenes}

    def punto(k, radio, y):
        f = math.radians(67.5 + 45 * k)
        return (radio * math.cos(f), y, radio * math.sin(f))

    for k in range(8):
        nombre = "op_mof" if k == 0 else "op_mop"
        w, h = imagenes[nombre].size
        # la cara 0 mira al sur; de izquierda a derecha va del vértice k+1 al k
        caras[nombre].append([(punto(k + 1, 19, 0), (0, h)), (punto(k, 19, 0), (w, h)),
                              (punto(k, 15, 32), (w, 0)), (punto(k + 1, 15, 32), (0, 0))])
        caras["op_mot"].append([(punto(k + 1, 19, 31), (0, 16)), (punto(k, 19, 31), (16, 16)),
                                ((0, 50, 0), (8, 0)), ((0, 50, 0), (8, 0))])
    caras["op_moa"].append([((-32, 8, 25), (0, 64)), ((32, 8, 25), (64, 64)),
                            ((32, 66, 5), (64, 0)), ((-32, 66, 5), (0, 0))])
    tex, plt = {}, {}
    for nombre, im in imagenes.items():
        tex[nombre], plt[nombre + "_pl"] = _textura_rgba(im)
    grupos = []
    for nombre, lista in caras.items():
        ancho, alto = imagenes[nombre].size
        bloque = bytearray(material)
        struct.pack_into("<HH", bloque, 32, ancho, alto)
        struct.pack_into("<ii", bloque, 36, 4096, 4096)
        grupos.append(dict(mat="m_" + nombre, tex=nombre, plt=nombre + "_pl", bloque=bytes(bloque), caras=lista))
    bmd = nsbmd.modelo("op_molino", grupos, info, nodos)
    mdl = bmd[nsbmd.u32(bmd, 16):]
    return _juntar(mdl, nsbmd.btx_escribir(tex, plt)[20:])


def mas_animaciones(destino, cuantas=48):
    """El juego solo admite 16 animaciones de edificio a la vez: con los barcos y los edificios
    de un puerto se pasaba y se colgaba."""
    for ruta, antes, despues in (
            (("include", "field", "map_prop_animation.h"),
             "#define MAP_PROP_ANIMATION_MANAGER_MAX_ANIMATIONS               16",
             "#define MAP_PROP_ANIMATION_MANAGER_MAX_ANIMATIONS               %d" % cuantas),
            (("src", "field", "map_prop_animation.c"), "HEAP_ID_FIELD1, 0x10);",
             "HEAP_ID_FIELD1, MAP_PROP_ANIMATION_MANAGER_MAX_ANIMATIONS);")):
        ruta = os.path.join(destino, *ruta)
        with open(ruta) as f:
            s = f.read()
        if despues not in s:
            assert s.count(antes) == 1, ruta
            with open(ruta, "w") as f:
                f.write(s.replace(antes, despues))


def dibujar_enteros(destino, huecos):
    """El juego guarda por cada hueco qué piezas de material y malla dibuja (bm_field_matshp.dat). En un
    hueco prestado esa lista es la del edificio antiguo: se deja en blanco para que dibuje el modelo entero."""
    ruta = os.path.join(destino, "files", "fielddata", "build_model", "bm_field_matshp.dat")
    d = bytearray(open(ruta, "rb").read())
    for h in huecos:
        struct.pack_into("<HH", d, 4 + 4 * h, 0, 0xFFFF)
    open(ruta, "wb").write(d)


def anadir_modelos(destino, laminas, info, nodos, material):
    """Pone los modelos de cada barco. Devuelve {barco: ([modelo], escala)}."""
    mas_animaciones(destino)
    base = os.path.join(destino, "files", "a")
    ruta_m, ruta_a = os.path.join(base, "0", "4", "0"), os.path.join(base, "1", "0", "7")
    modelos, fnt = nsbmd.narc_leer(open(ruta_m, "rb").read())
    anims, fnt_a = nsbmd.narc_leer(open(ruta_a, "rb").read())
    quieto = anims[0]
    # tablas del juego, más oscuras que las de los muelles para que no se confundan
    cubierta = texturas_op._del_juego("bridge_c").convert("RGBA").crop((0, 0, 16, 16))
    cubierta = ImageEnhance.Brightness(cubierta).enhance(0.72)
    out, huecos = {}, iter(HUECOS)
    for k, (nombre, ficha) in enumerate(BARCOS.items()):
        c = next(huecos)
        modelos[c], anims[c] = _barco(k, ficha, laminas, info, nodos, material, cubierta), quieto
        out[nombre] = ([c], 1.0)
    c = next(huecos)
    modelos[c], anims[c] = _molino(info, nodos, material), quieto
    out["molino"] = ([c], 1.0)
    open(ruta_m, "wb").write(nsbmd.narc_escribir(modelos, fnt))
    open(ruta_a, "wb").write(nsbmd.narc_escribir(anims, fnt_a))
    print("barcos 3D: %d modelos" % len(out))
    return out
