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


def recortar(img, caja, fondos, tolerancia=30, minimo=0.04, desde_borde=False, huecos=True):
    """Quita los colores de fondo y las manchas sueltas pequeñas (otras figuras
    que se cuelan en la caja); devuelve el RGBA recortado a lo dibujado.
    desde_borde: solo es fondo lo que se alcanza desde el borde de la caja (para
    fondos blancos con figuras que también tienen blanco dentro, como las velas)."""
    a = np.array(img.convert("RGB").crop(caja)).astype(int)
    if fondos is None:                      # los colores de las esquinas de la caja
        fondos = [tuple(a[2, 2]), tuple(a[2, -3]), tuple(a[-3, 2]), tuple(a[-3, -3])]
    fondo = np.zeros(a.shape[:2], bool)
    for f in fondos:
        fondo |= (np.abs(a - np.array(f)).sum(axis=2) < tolerancia)
    if desde_borde:
        etiq, _ = _componentes(fondo)
        borde = set(np.unique(np.concatenate([etiq[0], etiq[-1], etiq[:, 0], etiq[:, -1]]))) - {0}
        # huecos cerrados (entre cabos, en la barandilla) que son del gris neutro
        # del fondo y no del blanco cálido de las velas
        for i in (range(1, etiq.max() + 1) if huecos else ()):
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
    pieza = escalar(rgba, esc)
    nw, nh = pieza.size
    lienzo = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    x = (ancho - nw) // 2
    y = alto - nh - margen if abajo else (alto - nh) // 2
    lienzo.paste(pieza, (x, y))
    return lienzo


def colocar(pieza, ancho, alto, abajo=0, dx=0):
    """Pone una pieza ya escalada centrada en horizontal y con su base a 'abajo'
    píxeles del borde inferior; lo que se salga del lienzo se recorta."""
    lienzo = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    nw, nh = pieza.size
    lienzo.paste(pieza, ((ancho - nw) // 2 + dx, alto - abajo - nh), pieza)
    return lienzo


def escalar(rgba, esc):
    """Reduce con una escala fija (la misma para todos los fotogramas de una lámina)."""
    w, h = rgba.size
    nw, nh = max(1, round(w * esc)), max(1, round(h * esc))
    arr = np.array(rgba).astype(float)
    al = arr[..., 3:4] / 255.0
    pre = np.dstack([arr[..., :3] * al, al[..., 0] * 255])
    peq = np.array(Image.fromarray(pre.astype(np.uint8), "RGBA").resize((nw, nh), Image.BOX)).astype(float)
    a2 = peq[..., 3:4] / 255.0
    rgb = np.where(a2 > 0, peq[..., :3] / np.maximum(a2, 1e-6), 0)
    rgb = np.clip(rgb, 0, 255)
    alfa = (peq[..., 3] >= 110) * 255
    return Image.fromarray(np.dstack([rgb, alfa]).astype(np.uint8), "RGBA")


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


def paleta_croma(imgs, n=15, vueltas=20, croma=2.2):
    """Como paleta_comun, pero afinada con k-medias en un espacio que pesa más el
    color que el brillo: no se pierden tonos que ocupan poco (el pantalón azul)."""
    px = np.concatenate([np.array(i)[np.array(i)[..., 3] > 0][:, :3] for i in imgs]).astype(float)

    def esp(x):
        y = x.mean(-1, keepdims=True)
        return np.concatenate([y, (x - y) * croma], -1)
    c = np.array(paleta_comun(imgs, n)).astype(float)
    P = esp(px)
    for _ in range(vueltas):
        l = ((P[:, None] - esp(c)[None]) ** 2).sum(2).argmin(1)
        for k in range(n):
            if (l == k).any():
                c[k] = px[l == k].mean(0)
    cols = sorted({(int(r) & 0xF8, int(g) & 0xF8, int(b) & 0xF8) for r, g, b in c}, key=sum)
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


def _dilatar(m, n):
    for _ in range(n):
        m2 = m.copy()
        m2[1:] |= m[:-1]; m2[:-1] |= m[1:]; m2[:, 1:] |= m[:, :-1]; m2[:, :-1] |= m[:, 1:]
        m = m2
    return m


def figuras(img, caja, tolerancia=40, area_min=900, dilatar=2):
    """Cajas de los dibujos sueltos dentro de 'caja' (el fondo es el color de las
    esquinas), ordenadas de izquierda a derecha."""
    a = np.array(img.convert("RGB").crop(caja)).astype(int)
    m = np.ones(a.shape[:2], bool)
    for c in (a[2, 2], a[2, -3], a[-3, 2], a[-3, -3]):
        m &= np.abs(a - c).sum(axis=2) > tolerancia
    etiq, _ = _componentes(_dilatar(m, dilatar))
    out = []
    for i in range(1, etiq.max() + 1):
        ys, xs = np.nonzero(etiq == i)
        if len(ys) and (xs.max() - xs.min()) * (ys.max() - ys.min()) >= area_min:
            out.append((xs.min() + caja[0], ys.min() + caja[1], xs.max() + 1 + caja[0], ys.max() + 1 + caja[1]))
    return sorted(out)


def celdas(img, caja, n, **kw):
    """n cajas de fotogramas en fila: las figuras sueltas si salen n; si no (auras o
    puños que se tocan), la caja que las une partida en n trozos iguales."""
    f = figuras(img, caja, **kw)
    if len(f) == n:
        return f
    x0 = min(b[0] for b in f); x1 = max(b[2] for b in f)
    y0 = min(b[1] for b in f); y1 = max(b[3] for b in f)
    w = (x1 - x0) / n
    return [(round(x0 + i * w), y0, round(x0 + (i + 1) * w), y1) for i in range(n)]
