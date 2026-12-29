#!/usr/bin/env python3
"""Los adornos sueltos de las islas (barriles, cajas, mesas, rocas...) son objetos 3D del propio juego,
no dibujos planos. Los de interior (files/a/1/4/8) se copian a huecos del archivo de edificios del
exterior; solo se les cambia la paleta cuando hace falta que sean de madera."""
import os
import struct

import nsbmd
from barcos3d import _bgr555, _rgb, _tono

# adorno: (archivo, modelo, tamaño, color de la madera o None para dejarlo como está)
INTERIOR, EXTERIOR = "148", "040"
OBJETOS = {
    "op_barril": (INTERIOR, 81, 1.0, (170, 108, 54)),
    "op_caja": (INTERIOR, 75, 1.0, None),
    "op_mesa": (INTERIOR, 90, 1.0, (178, 124, 68)),
    "op_roca": (EXTERIOR, 196, 1.0, None),
    "op_tocon": (EXTERIOR, 193, 1.0, None),
    "op_estandarte": (EXTERIOR, 96, 1.0, None),
    "op_aseco": (EXTERIOR, 234, 1.0, None),        # el árbol seco
    "op_lila": (EXTERIOR, 87, 0.7, None),          # las tiendas del campamento: la carpa del juego
    "op_pozo": (EXTERIOR, 200, 1.0, None),         # la fuente pequeña
    "op_circo": (EXTERIOR, 87, 1.0, "circo"),      # la carpa de Buggy, en rojo
}
# huecos para los de interior y los repintados: edificios que aquí no existen
HUECOS = [236, 237, 238, 239]
POR_TROZO = 32                  # el juego no carga más edificios que estos en cada trozo de mapa


def _repintado(modelo, color):
    """El modelo con sus paletas (menos la de la sombra) llevadas al color que se pide."""
    d = bytearray(modelo)
    o_tex = nsbmd.u32(d, 20)
    tex, plt = nsbmd.texturas(modelo, o_tex)
    for nombre, (bandera, pal) in plt.items():
        if nombre.startswith("h_kage"):
            continue
        nueva = bytearray()
        for k in range(len(pal) // 2):
            r, g, b = _rgb(struct.unpack_from("<H", pal, 2 * k)[0])
            if k and color == "circo":              # de la carpa solo cambia la lona: de morada a roja
                if b > g and r > g:
                    r, g, b = min(255, b + 40), g // 3, g // 3
            elif k:
                r, g, b = _tono(color, (0.3 * r + 0.59 * g + 0.11 * b) / 255)
            nueva += struct.pack("<H", _bgr555((r, g, b)))
        i = bytes(d).find(bytes(pal), o_tex)
        assert i >= 0, nombre
        d[i:i + len(pal)] = nueva
    return bytes(d)


def anadir_modelos(destino):
    """Copia los objetos de interior a sus huecos. Devuelve {adorno: (modelo del exterior, tamaño)}."""
    base = os.path.join(destino, "files", "a")
    ruta_m, ruta_a = os.path.join(base, "0", "4", "0"), os.path.join(base, "1", "0", "7")
    modelos, fnt = nsbmd.narc_leer(open(ruta_m, "rb").read())
    anims, fnt_a = nsbmd.narc_leer(open(ruta_a, "rb").read())
    dentro, _ = nsbmd.narc_leer(open(os.path.join(base, "1", "4", "8"), "rb").read())
    out, huecos = {}, iter(HUECOS)
    for adorno, (archivo, n, escala, color) in OBJETOS.items():
        if archivo == INTERIOR or color:
            h = next(huecos)
            original = dentro[n] if archivo == INTERIOR else modelos[n]
            modelos[h] = _repintado(original, color) if color else original
            anims[h] = anims[0]                             # quieto
            out[adorno] = (h, escala)
        else:
            out[adorno] = (n, escala)
    open(ruta_m, "wb").write(nsbmd.narc_escribir(modelos, fnt))
    open(ruta_a, "wb").write(nsbmd.narc_escribir(anims, fnt_a))
    print("objetos 3D: %d" % len(out))
    return out


def poner(islas, piezas):
    """Cambia cada adorno plano de la lista por su objeto, en la misma casilla."""
    for isla in islas:
        quedan, nuevos = [], []
        for a in isla.get("adornos", ()):
            if a[0] == "mata" and a[1] in piezas:
                modelo, escala = piezas[a[1]]
                nuevos.append((modelo, int(a[2]) + 0.5, int(a[3]) + 0.5, a[7], escala))
            else:
                quedan.append(a)
        isla["adornos"] = quedan
        isla["edificios"] = isla["edificios"] + nuevos
