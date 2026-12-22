#!/usr/bin/env python3
"""Utilidades para pasar dibujos grandes (láminas del usuario) a sprites de GBA.

  recortar(img, caja, fondos)   -> RGBA sin el fondo liso, recortado a lo dibujado
  reducir(rgba, ancho, alto)    -> RGBA del tamaño pedido (encajado abajo y centrado)
  paleta_comun(imgs, n=15)      -> lista de colores (15 + transparente)
  indexar(rgba, paleta)         -> matriz de índices (0 = transparente)
"""
import numpy as np
from PIL import Image


def _componentes(mascara):
    """Etiqueta las manchas conectadas (4 vecinos) de una máscara booleana."""
    h, w = mascara.shape
    etiq = np.zeros((h, w), np.int32)
    tam = [0]
    n = 0
    for y0 in range(h):
        for x0 in range(w):
            if mascara[y0, x0] and not etiq[y0, x0]:
                n += 1
                pila = [(y0, x0)]
                etiq[y0, x0] = n
                c = 0
                while pila:
                    y, x = pila.pop()
                    c += 1
                    for yy, xx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                        if 0 <= yy < h and 0 <= xx < w and mascara[yy, xx] and not etiq[yy, xx]:
                            etiq[yy, xx] = n
                            pila.append((yy, xx))
                tam.append(c)
    return etiq, tam


def recortar(img, caja, fondos, tolerancia=30, minimo=0.04, desde_borde=False):
    """Quita los colores de fondo y las manchas sueltas pequeñas (otras figuras
    que se cuelan en la caja); devuelve el RGBA recortado a lo dibujado.
    desde_borde: solo es fondo lo que se alcanza desde el borde de la caja (para
    fondos blancos con figuras que también tienen blanco dentro, como las velas)."""
    a = np.array(img.convert("RGB").crop(caja)).astype(int)
    fondo = np.zeros(a.shape[:2], bool)
    for f in fondos:
        fondo |= (np.abs(a - np.array(f)).sum(axis=2) < tolerancia)
    if desde_borde:
        etiq, _ = _componentes(fondo)
        borde = set(np.unique(np.concatenate([etiq[0], etiq[-1], etiq[:, 0], etiq[:, -1]]))) - {0}
        # huecos cerrados (entre cabos, en la barandilla) que son del gris neutro
        # del fondo y no del blanco cálido de las velas
        for i in range(1, etiq.max() + 1):
            if i in borde:
                continue
            px = a[etiq == i]
            if len(px) and px.mean() > 244 and abs(px[:, 0].mean() - px[:, 2].mean()) < 5:
                borde.add(i)
        fondo = np.isin(etiq, list(borde))
    figura = ~fondo
    # manchas: a resolución reducida para ir rápido
    paso = 3
    peq = figura[::paso, ::paso]
    etiq, tam = _componentes(peq)
    if len(tam) > 1:
        mayor = max(tam[1:])
        buenas = [i for i in range(1, len(tam)) if tam[i] >= mayor * minimo]
        keep = np.isin(etiq, buenas)
        keep = np.repeat(np.repeat(keep, paso, 0), paso, 1)[:figura.shape[0], :figura.shape[1]]
        figura &= keep
    ys, xs = np.nonzero(figura)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    rgba = np.dstack([a, figura * 255]).astype(np.uint8)[y0:y1, x0:x1]
    return Image.fromarray(rgba, "RGBA")


def reducir(rgba, ancho, alto, margen=0, abajo=True):
    """Reduce manteniendo la proporción y lo coloca en un lienzo ancho x alto."""
    w, h = rgba.size
    esc = min((ancho - 2 * margen) / w, (alto - 2 * margen) / h)
    nw, nh = max(1, round(w * esc)), max(1, round(h * esc))
    arr = np.array(rgba).astype(float)
    al = arr[..., 3:4] / 255.0
    pre = np.dstack([arr[..., :3] * al, al[..., 0] * 255])
    peq = np.array(Image.fromarray(pre.astype(np.uint8), "RGBA").resize((nw, nh), Image.BOX)).astype(float)
    a2 = peq[..., 3:4] / 255.0
    rgb = np.where(a2 > 0, peq[..., :3] / np.maximum(a2, 1e-6), 0)
    rgb = np.clip(rgb, 0, 255)
    alfa = (peq[..., 3] >= 110) * 255
    pieza = Image.fromarray(np.dstack([rgb, alfa]).astype(np.uint8), "RGBA")
    lienzo = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    x = (ancho - nw) // 2
    y = alto - nh - margen if abajo else (alto - nh) // 2
    lienzo.paste(pieza, (x, y))
    return lienzo


def paleta_comun(imgs, n=15):
    """Paleta de n colores para todas las imágenes (solo píxeles opacos)."""
    px = []
    for im in imgs:
        a = np.array(im)
        px.append(a[a[..., 3] > 0][:, :3])
    px = np.concatenate(px).astype(np.uint8)
    tira = Image.fromarray(px.reshape(1, -1, 3), "RGB")
    q = tira.quantize(colors=n, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    pal = q.getpalette()[:3 * n]
    cols = [tuple(pal[i:i + 3]) for i in range(0, len(pal), 3)]
    # a la precisión de la GBA y de oscuro a claro
    cols = sorted({(r & 0xF8, g & 0xF8, b & 0xF8) for r, g, b in cols}, key=lambda c: sum(c))
    while len(cols) < n:
        cols.append((0, 0, 0))
    return cols


def indexar(rgba, paleta):
    """Índices 1..15 al color más cercano; 0 donde es transparente."""
    a = np.array(rgba).astype(int)
    pal = np.array(paleta).astype(int)
    d = ((a[..., None, :3] - pal[None, None]) ** 2).sum(axis=3)
    idx = d.argmin(axis=2) + 1
    idx[a[..., 3] == 0] = 0
    return idx.astype(np.uint8)


def guardar(idx, transparente, paleta, ruta):
    im = Image.fromarray(idx, "P")
    flat = [v for c in [transparente] + list(paleta) for v in c]
    im.putpalette(flat + [0] * (768 - len(flat)))
    im.save(ruta)


def jasc(ruta, cols):
    with open(ruta, "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n" + "".join("%d %d %d\n" % tuple(c) for c in cols))
