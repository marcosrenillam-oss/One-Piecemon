#!/usr/bin/env python3
"""Los barcos amarrados son modelos 3D, no dibujos sueltos: el casco es el velero del propio juego
(as_yacht, el de Ciudad Olivo) con los colores de cada banda, y encima van sus velas y su bandera,
recortadas de las láminas del usuario y puestas como una pieza más del modelo.

Ocupan el sitio de edificios de ciudades de Johto que aquí no existen, en el archivo de edificios del
exterior (files/a/0/4/0 y su lista de animaciones, files/a/1/0/7): el juego los carga y los anima
igual que a los suyos. (Añadirlos al final, a partir del 340, cuelga el juego.)"""
import os
import struct

import numpy as np
from PIL import Image

import nsbmd

VELERO = 119                    # as_yacht
# los huecos: edificios de Ciudad Trigal, Ciudad Orquídea y compañía
HUECOS = list(range(251, 262)) + list(range(284, 291))

# nombre: (tamaño, color del casco, color de la madera, lámina, recuadro de la vela y la bandera,
#          ancho de la vela en el juego, a unidades de 16 por casilla)
# La memoria de vídeo va justa: el pesquero va sin vela (le vale la del velero) y los dos de la
# Marina comparten la misma.
BARCOS = {
    "redforce": (1.3, (176, 48, 40), (214, 150, 60), "rojo", (295, 505, 562, 767), 58),
    "bezan": (1.1, (66, 56, 84), (176, 132, 52), "syrup", (964, 218, 1078, 330), 46),
    "dreadnaught": (1.3, (74, 62, 60), (132, 52, 44), "baratie", (795, 106, 927, 238), 56),
    "mihawk": (0.65, (64, 50, 70), (110, 44, 52), "baratie", (813, 319, 907, 405), 36),
    "sabagashira": (1.0, (222, 170, 40), (170, 92, 40), "baratie", (838, 519, 884, 590), 26),
    "fullbody": (0.9, (200, 214, 236), (44, 84, 160), "arlong", (152, 498, 240, 589), 44),
    "shark": (1.1, (130, 122, 156), (132, 60, 52), "arlong", (143, 229, 247, 318), 50),
    "marina": (1.0, (206, 220, 240), (36, 78, 150), "arlong", (152, 498, 240, 589), 46),
    "pesquero": (0.65, (150, 96, 58), (102, 62, 40), None, None, 0),
}

LADO = 64                       # las velas: textura de 64 de alto y 64 (32 las estrechas) de ancho, 16 colores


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


def _paleta_casco(pal, casco, madera):
    """Los blancos y grises del velero toman el color del casco; los marrones, el de la madera."""
    out = bytearray()
    for k in range(len(pal) // 2):
        r, g, b = _rgb(struct.unpack_from("<H", pal, 2 * k)[0])
        luz = (0.3 * r + 0.59 * g + 0.11 * b) / 255
        gris = max(r, g, b) - min(r, g, b) <= 40
        if k and gris and 0.28 < luz:
            r, g, b = _tono(casco, luz)
        elif k and r > b + 30 and 0.12 < luz < 0.6:                   # la madera de la cubierta
            r, g, b = _tono(madera, min(1.0, luz * 1.6))
        out += struct.pack("<H", _bgr555((r, g, b)))
    return bytes(out)


def _renombrar(mdl, cambios):
    """Cambia en un bloque MDL0 los nombres de las texturas y paletas que piden sus materiales
    (no los de los materiales, que usan las animaciones)."""
    mdl = bytearray(mdl)
    n = mdl[9]
    base = 8 + 8 + 4 * (n + 1) + 4 + 16 * n          # MDL0, diccionario de modelos
    modelo = nsbmd.u32(mdl, 8 + 8 + 4 * (n + 1) + 4)
    mat = modelo + nsbmd.u32(mdl, modelo + 8)
    del base
    for o in (mat + nsbmd.u16(mdl, mat), mat + nsbmd.u16(mdl, mat + 2)):
        cuantos = mdl[o + 1]
        ref = o + nsbmd.u16(mdl, o + 6)
        elem, nombres = nsbmd.u16(mdl, ref), ref + nsbmd.u16(mdl, ref + 2)
        entradas = []
        for i in range(cuantos):
            nom = bytes(mdl[nombres + 16 * i:nombres + 16 * i + 16]).rstrip(b"\0").decode("latin1")
            entradas.append((cambios.get(nom, nom), bytes(mdl[ref + 4 + elem * i:ref + 4 + elem * (i + 1)])))
        nuevo = nsbmd.diccionario(entradas)
        mdl[o:o + len(nuevo)] = nuevo
    return bytes(mdl)


def _juntar(mdl, tex0):
    """Un BMD0 con su modelo y sus texturas."""
    cab = struct.pack("<4sHHIHH", b"BMD0", 0xFEFF, 2, 24 + len(mdl) + len(tex0), 16, 2)
    return cab + struct.pack("<II", 24, 24 + len(mdl)) + mdl + tex0


def _casco(yate, k, casco, madera):
    o_mdl, o_tex = nsbmd.u32(yate, 16), nsbmd.u32(yate, 20)
    tex, plt = nsbmd.texturas(yate, o_tex)
    paleta = "op_c%d_pl" % k
    # la imagen es la misma para todos (una sola copia en la memoria de vídeo): cambia la paleta
    bandera, colores = plt.pop("as_yacht_pl")
    plt[paleta] = (bandera, _paleta_casco(colores, casco, madera))
    mdl = yate[o_mdl:o_mdl + nsbmd.u32(yate, o_mdl + 4)]
    mdl = _renombrar(mdl, {"as_yacht_pl": paleta})
    return _juntar(mdl, nsbmd.btx_escribir(tex, plt)[20:])


def aparejo(laminas, lamina, caja, lado):
    """La vela y la bandera del dibujo del usuario, sin el papel de alrededor, en lado x 64."""
    a = np.array(Image.open(os.path.join(laminas, "barcos_%s.webp" % lamina)).convert("RGB").crop(caja)).astype(int)
    orla = np.concatenate([a[0], a[:, 0], a[:, -1]])
    fondo = np.median(orla, axis=0)
    igual = np.abs(a - fondo).max(axis=2) <= 30
    if fondo.min() > 215:
        igual |= (a.min(axis=2) > 226) & (a.max(axis=2) - a.min(axis=2) < 12)
    # solo es fondo lo que se alcanza desde el borde (las velas también son blancas)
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
    rgba = np.dstack([a, np.where(fuera, 0, 255)]).astype(np.uint8)
    im = Image.fromarray(rgba, "RGBA")
    im = im.crop(im.getbbox())
    k = min(lado / im.width, LADO / im.height)
    w, h = max(1, round(im.width * k)), max(1, round(im.height * k))
    peq = im.resize((w, h), Image.LANCZOS)
    out = Image.new("RGBA", (lado, LADO))
    out.paste(peq, ((lado - w) // 2, LADO - h))          # apoyada abajo, centrada
    return out, (w, h)


def _textura_rgba(im):
    a = np.array(im)
    solido = a[..., 3] >= 128
    pix = Image.fromarray(a[..., :3][solido][None, :, :])
    pal = pix.quantize(15, Image.MEDIANCUT, dither=Image.NONE)
    cols = np.array(pal.getpalette()[:45]).reshape(-1, 3)
    dif = ((a[..., None, :3].astype(int) - cols[None, None]) ** 2).sum(axis=-1)
    idx = np.where(solido, dif.argmin(axis=-1) + 1, 0).astype(np.uint8).ravel()
    datos = bytes((idx[0::2] | (idx[1::2] << 4)).astype(np.uint8))
    ancho = im.width
    param = ((ancho.bit_length() - 4) << 20) | (3 << 23) | (3 << 26) | (1 << 29)
    paleta = struct.pack("<H", _bgr555((255, 0, 255)))
    paleta += b"".join(struct.pack("<H", _bgr555(tuple(int(v) for v in c))) for c in cols)
    paleta += b"\0" * (32 - len(paleta))
    return (param, 0x80008000 | ancho | (LADO << 11), datos), (0, paleta)


def _vela(k, dibujo, im, tam, ancho, info, nodos, material):
    """Un plano de pie, mirando al sur (a la cámara), con la vela pintada. Las que comparten dibujo
    comparten también la textura."""
    nombre, paleta = "op_v%d" % dibujo, "op_v%d_pl" % dibujo
    tex, plt = _textura_rgba(im)
    w, h = tam
    bloque = bytearray(material)
    lado = im.width
    struct.pack_into("<HH", bloque, 32, lado, LADO)
    struct.pack_into("<ii", bloque, 36, 4096, 4096)
    escala = ancho / w
    medio, alto = lado * escala / 2, LADO * escala
    base = 24.0                                                  # la cubierta del velero
    z, x = 2.0, 4.0                                              # por delante del mástil
    cara = [((x - medio, base + alto, z - 6), (0, 0)), ((x - medio, base, z), (0, LADO)),
            ((x + medio, base, z), (lado, LADO)), ((x + medio, base + alto, z - 6), (lado, 0))]
    grupo = dict(mat="m_" + nombre, tex=nombre, plt=paleta, bloque=bytes(bloque), caras=[cara])
    bmd = nsbmd.modelo("op_vela%d" % k, [grupo], info, nodos)
    mdl = bmd[nsbmd.u32(bmd, 16):]
    return _juntar(mdl, nsbmd.btx_escribir({nombre: tex}, {paleta: plt})[20:])


def mas_animaciones(destino, cuantas=48):
    """El juego solo admite 16 animaciones de edificio a la vez y cada velero usa dos: con los barcos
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
    """Pone los modelos de cada barco. Devuelve {barco: ([casco, vela], tamaño)}."""
    mas_animaciones(destino)
    base = os.path.join(destino, "files", "a")
    ruta_m, ruta_a = os.path.join(base, "0", "4", "0"), os.path.join(base, "1", "0", "7")
    modelos, fnt = nsbmd.narc_leer(open(ruta_m, "rb").read())
    anims, fnt_a = nsbmd.narc_leer(open(ruta_a, "rb").read())
    yate, quieto = modelos[VELERO], anims[0]
    out, huecos, dibujos = {}, iter(HUECOS), []
    for k, (nombre, (escala, casco, madera, lamina, caja, ancho)) in enumerate(BARCOS.items()):
        c = next(huecos)
        modelos[c], anims[c] = _casco(yate, k, casco, madera), anims[VELERO]
        out[nombre] = ([c], escala)
        if lamina:
            if (lamina, caja) not in dibujos:
                dibujos.append((lamina, caja))
            im, tam = aparejo(laminas, lamina, caja, 32 if ancho <= 40 else 64)
            v = next(huecos)
            modelos[v], anims[v] = _vela(k, dibujos.index((lamina, caja)), im, tam, ancho, info, nodos, material), quieto
            out[nombre][0].append(v)
    open(ruta_m, "wb").write(nsbmd.narc_escribir(modelos, fnt))
    open(ruta_a, "wb").write(nsbmd.narc_escribir(anims, fnt_a))
    print("barcos 3D: %d modelos" % sum(len(m) for m, _ in out.values()))
    return out
