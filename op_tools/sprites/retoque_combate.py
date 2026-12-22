"""Retoques comunes para los sprites de combate sacados de las láminas del usuario.

- capas(): dibujo por piezas (máscara + color) con su contorno oscuro, como los sprites de GBA.
- contorno(): oscurece el borde de la figura ya reducida, para que no se vea borrosa.
- aura(): aura de Haki pintada a la resolución final (lenguas de 1-2 píxeles), alrededor de
  la figura y sin salirse del recuadro.
- capa_que_cae(): para espaldas recortadas por el marco de la lámina: alarga la capa por los
  lados en diagonal, como si cayera, en vez de acabar en recto.
"""
import numpy as np
from PIL import Image


def borde(m, grosor=1):
    """Píxeles de la máscara que tocan el exterior."""
    out = np.zeros_like(m)
    e = m.copy()
    for _ in range(grosor):
        n = e.copy()
        n[1:] &= e[:-1]; n[:-1] &= e[1:]; n[:, 1:] &= e[:, :-1]; n[:, :-1] &= e[:, 1:]
        out |= e & ~n
        e = n
    return out


def dilata(m, r=1):
    out = m.copy()
    for _ in range(r):
        n = out.copy()
        n[1:] |= out[:-1]; n[:-1] |= out[1:]; n[:, 1:] |= out[:, :-1]; n[:, :-1] |= out[:, 1:]
        out = n
    return out


def elipse(H, W, cx, cy, rx, ry):
    y, x = np.mgrid[:H, :W]
    return ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1


def poligono(H, W, pts):
    from PIL import ImageDraw
    im = Image.new("L", (W, H), 0)
    ImageDraw.Draw(im).polygon([tuple(p) for p in pts], fill=255)
    return np.array(im) > 0


def pinta(lienzo, m, color, linea=None, grosor=2):
    """Pinta una pieza (máscara) con su color (o una función (y, x) -> rgb) y su contorno."""
    ys, xs = np.nonzero(m)
    if callable(color):
        for y, x in zip(ys, xs):
            lienzo[y, x, :3] = color(y, x)
    else:
        lienzo[m, :3] = color
    lienzo[m, 3] = 255
    if linea is not None:
        b = borde(m, grosor)
        lienzo[b, :3] = linea


def contorno(img, oscuro=(24, 20, 28), salvo=None):
    """Borde de 1 píxel oscuro alrededor de la figura (sin tocar los colores ya oscuros ni lo
    que diga 'salvo', p. ej. el aura)."""
    a = np.array(img).astype(int)
    m = a[..., 3] > 0
    b = borde(m)
    lum = a[..., :3].mean(axis=2)
    b &= lum > 70
    if salvo is not None:
        b &= ~salvo
    a[b, :3] = (a[b, :3] * 0.3 + np.array(oscuro) * 0.7).astype(int)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def aura(img, oscuro, claro, nivel=1, semilla=5, margen=1, arriba=True):
    """Aura de Haki a la resolución final: lenguas que nacen en el contorno y suben ondulando.
    nivel 1 = unas pocas finas; 2 = muchas y más gruesas, con llamas sobre la cabeza; 3 = aún más."""
    a = np.array(img).copy()
    H, W = a.shape[:2]
    m = a[..., 3] > 0
    aur = np.zeros_like(m)
    nuc = np.zeros_like(m)
    rng = np.random.default_rng(semilla)
    filas = np.nonzero(m.any(axis=1))[0]
    y0, y1 = filas.min(), filas.max()
    n = {1: 9, 2: 16}.get(nivel, 24)
    for k in range(n):
        y = int(y0 + (y1 - y0) * rng.uniform(0.05, 0.9))
        xs = np.nonzero(m[y])[0]
        if not len(xs):
            continue
        lado = -1 if k % 2 == 0 else 1
        x = xs.min() - 1 if lado < 0 else xs.max() + 1
        largo = int(rng.integers(5, {1: 8, 2: 11}.get(nivel, 13)))
        fase = rng.uniform(0, 6.3)
        for s in range(largo):
            yy = y - s
            xx = int(round(x + lado * (1 + 0.9 * np.sin(fase + s * 0.8))))
            g = 2 if (nivel >= 2 and s < largo * 0.5) else 1
            for d in range(g):
                X = xx + lado * d
                if 0 <= yy < H and 0 <= X < W:
                    aur[yy, X] = True
                    if d == 0 and s < largo * 0.4:
                        nuc[yy, X] = True
    if arriba:
        cab = np.nonzero(m[y0])[0]
        nc = {1: 2, 2: 4}.get(nivel, 5)
        for k in range(nc):
            x = int(cab.min() - 2 + (k + 0.5) * (cab.max() - cab.min() + 5) / nc)
            for s in range(int(rng.integers(3, 7 if nivel >= 2 else 5))):
                yy = y0 - 2 - s
                xx = x + int(round(0.8 * np.sin(s * 1.1 + k)))
                if 0 <= yy < H and 0 <= xx < W:
                    aur[yy, xx] = True
    aur &= ~dilata(m, 0) & ~m
    # dentro del recuadro, sin tocar el borde
    aur[:margen] = aur[H - margen:] = False
    aur[:, :margen] = aur[:, W - margen:] = False
    nuc &= aur
    a[aur] = list(oscuro) + [255]
    a[nuc] = list(claro) + [255]
    return Image.fromarray(a, "RGBA")


def capa_que_cae(pieza, desde, lados=(True, True), pendiente=0.5, linea=(24, 20, 36)):
    """La espalda de la lámina viene cortada por el marco: donde la capa toca el borde
    izquierdo o derecho (por debajo de la fila 'desde'), se alarga hacia fuera en diagonal,
    copiando en espejo los pliegues, y se le pone su contorno."""
    a = np.array(pieza)
    H, W = a.shape[:2]
    extra = int(np.ceil((H - desde) * pendiente)) + 3
    b = np.zeros((H, W + 2 * extra, 4), np.uint8)
    b[:, extra:extra + W] = a
    nuevo = np.zeros(b.shape[:2], bool)
    for y in range(desde, H):
        e = int((y - desde) * pendiente) + 1
        for lado, col in ((0, 0), (1, W - 1)):
            if not lados[lado] or a[y, col, 3] == 0:
                continue
            for j in range(1, e + 1):
                src = min(W - 1, max(0, col + (j + 2 if lado == 0 else -(j + 2))))
                X = extra + col - j if lado == 0 else extra + col + j
                b[y, X] = a[y, src]
                b[y, X, 3] = 255
                nuevo[y, X] = True
    # contorno del tramo nuevo (2 píxeles) y quitar el oscuro que dejó el corte del marco
    m = b[..., 3] > 0
    bd = borde(m, 2) & dilata(nuevo, 2)
    b[bd, :3] = linea
    return Image.fromarray(b, "RGBA"), extra
