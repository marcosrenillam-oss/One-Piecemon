#!/usr/bin/env python3
"""Paletas de color propias para cada lugar.

Cada isla usa una copia del tileset general (mismos dibujos) con sus propias
paletas: así Villa Foosha puede tener hierba más viva y un mar más turquesa sin
cambiar el resto de mapas. Solo se recolorean los colores que vienen del tileset
general; los dibujos propios (tejados, bar...) se quedan igual.

  aplicar_primario(lugar)       -> data/tilesets/primary/general_<lugar>/palettes/*.pal
  aplicar_secundario(lugar, d)  -> recolorea las paletas de un tileset secundario recién compilado

Uso: python3 op_tools/maps/paletas_lugar.py [lugar]  (por defecto, todos)
"""
import colorsys, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GENERAL = os.path.join(ROOT, "data/tilesets/primary/general/palettes")


def leer(ruta):
    v = open(ruta).read().split()
    n = [int(x) for x in v[3:3 + 48]]
    return [tuple(n[i * 3:i * 3 + 3]) for i in range(16)]


def escribir(ruta, pal):
    with open(ruta, "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n")
        for c in pal:
            f.write("%d %d %d\n" % c)


def q5(c):
    return tuple(min(255, (v >> 3) << 3 | (v >> 5)) for v in c)


def _hls(c):
    return colorsys.rgb_to_hls(*(v / 255 for v in c))


def _rgb(h, l, s):
    return tuple(int(round(v * 255)) for v in colorsys.hls_to_rgb(h % 1.0, min(1, max(0, l)), min(1, max(0, s))))


def foosha(c):
    """Villa Foosha: mañana soleada del East Blue. Hierba viva, mar turquesa, arena dorada."""
    h, l, s = _hls(c)
    if s < 0.08:
        return c
    if 0.17 <= h < 0.45:                       # verdes: más amarillos y vivos
        return _rgb(h - 0.09 * (h - 0.17) / 0.28, l + 0.01, s * 1.15)
    if 0.45 <= h < 0.72:                       # azules del mar: hacia el turquesa
        return _rgb(h - 0.03, l - 0.02 * (l < 0.5), s * 1.1)
    if 0.07 <= h < 0.17:                       # arena y caminos: más dorados
        return _rgb(h - 0.008, l + 0.015, s * 1.12)
    return c


LUGARES = {"foosha": foosha}


def colores_generales():
    return {q5(c) for i in range(16) for c in leer(os.path.join(GENERAL, "%02d.pal" % i))[1:]}


def aplicar_primario(lugar):
    fn = LUGARES[lugar]
    dest = os.path.join(ROOT, "data/tilesets/primary/general_%s/palettes" % lugar)
    os.makedirs(dest, exist_ok=True)
    for i in range(16):
        pal = leer(os.path.join(GENERAL, "%02d.pal" % i))
        escribir(os.path.join(dest, "%02d.pal" % i), [pal[0]] + [q5(fn(c)) for c in pal[1:]])
    return dest


def aplicar_secundario(lugar, carpeta):
    """Recolorea (una sola vez, recién compilado) un tileset secundario del lugar."""
    fn, G = LUGARES[lugar], colores_generales()
    d = os.path.join(carpeta, "palettes")
    for i in range(16):
        ruta = os.path.join(d, "%02d.pal" % i)
        pal = leer(ruta)
        escribir(ruta, [pal[0]] + [q5(fn(c)) if q5(c) in G else c for c in pal[1:]])


if __name__ == "__main__":
    for lugar in (sys.argv[1:] or LUGARES):
        print("paletas", lugar, "->", aplicar_primario(lugar))
