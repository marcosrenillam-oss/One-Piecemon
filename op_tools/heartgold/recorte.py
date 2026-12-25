"""Recorte de una figura de las láminas del usuario sin comerse nada de dentro.

El papel se quita inundando desde fuera y se detiene en el contorno oscuro del dibujo, así la ropa
blanca, las pieles y la cera se quedan enteras. Lo que queda encerrado (entre las piernas, bajo un
brazo) solo se quita si es exactamente del color del papel o si se señala con una semilla."""
import numpy as np
from PIL import Image

import desde_lamina as L


def _vecinos(m):
    n = m.copy()
    n[1:] |= m[:-1]
    n[:-1] |= m[1:]
    n[:, 1:] |= m[:, :-1]
    n[:, :-1] |= m[:, 1:]
    return n


def _borde(m):
    p = np.pad(m, 1)
    return m & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:])


def _desde_fuera(paso):
    """Los píxeles de `paso` que se alcanzan desde el filo del recorte."""
    etq, _ = L._componentes(paso)
    filo = set(np.concatenate([etq[0], etq[-1], etq[:, 0], etq[:, -1]]).tolist()) - {0}
    return np.isin(etq, list(filo))


def cortar(lamina, caja, semillas=(), sombra=True, quitar_morado=False, tolerancia=17):
    """lamina: imagen RGB. semillas: puntos (x, y) de la lámina que son papel encerrado."""
    A = np.asarray(lamina.crop(caja)).astype(int)
    alto, ancho = A.shape[:2]
    mx, mn = A.max(axis=2), A.min(axis=2)
    orla = np.concatenate([A[2], A[-3], A[:, 2], A[:, -3]])
    claros = orla[orla.min(axis=1) > 200]
    papel = np.median(claros, axis=0) if len(claros) else np.array([253, 246, 236])
    dif = np.abs(A - papel).max(axis=2)
    r, g, b = A[..., 0], A[..., 1], A[..., 2]
    # las rayas verde azulado y azul de los marcos de la lámina
    marco = ((g > r + 40) & (b > r + 25) & (np.abs(g - b) < 45) & (mx < 150))
    casi = (dif <= tolerancia) | ((mn > 249) & bool(papel.min() > 244))
    paso = casi | marco
    paso[:2] = paso[-2:] = True
    paso[:, :2] = paso[:, -2:] = True
    fuera = _desde_fuera(paso)
    # el suavizado del borde: hasta 2 píxeles que todavía son casi papel
    palido = (dif < 62) & (mn > 170)
    for _ in range(2):
        fuera |= _vecinos(fuera) & palido
    # papel encerrado: solo el que es clavado al papel, y nunca de cintura para arriba
    dentro = casi & ~fuera
    etq, tam = L._componentes(dentro)
    ys_fig = np.nonzero((~fuera).any(axis=1))[0]
    medio = ys_fig.min() + (ys_fig.max() - ys_fig.min()) * 0.5
    for i in range(1, len(tam)):
        if tam[i] < 30:
            continue
        sel = etq == i
        ys = np.nonzero(sel)[0]
        if ys.mean() > medio and np.median(dif[sel]) <= 5:
            fuera |= sel
    for sx, sy in semillas:
        x, y = sx - caja[0], sy - caja[1]
        if 0 <= x < ancho and 0 <= y < alto and etq[y, x]:
            fuera |= etq == etq[y, x]
    for _ in range(1):
        fuera |= _vecinos(fuera) & palido & ~(dentro & ~fuera)
    opaco = ~fuera & ~marco
    if quitar_morado:                       # el fantasma lila de Asura detrás de las cabezas
        opaco &= ~((b > r + 12) & (b > g + 30) & (r > g + 5))
    if sombra:                              # la sombra gris o azulada bajo los pies
        ys = np.nonzero(opaco.any(axis=1))[0]
        base = ys.max() - max(5, (ys.max() - ys.min()) // 11)
        lum = (r * 299 + g * 587 + b * 114) // 1000
        tono = (((b >= r - 4) & (mx - mn < 95)) | (mx - mn < 40)) & (lum > 55) & (lum < 236)
        banda = np.zeros(opaco.shape, bool)
        banda[base:] = True
        quita = opaco & tono & banda
        etq, tam = L._componentes(quita)
        toca = _vecinos(~opaco)
        for i in range(1, len(tam)):
            sel = etq == i
            if tam[i] >= 12 and (sel & toca).any() and np.nonzero(sel)[0].max() >= ys.max() - 6:
                opaco &= ~sel
        # la raya fina que deja el canto de la sombra entre los pies
        fina = opaco.copy()
        fina[:-2] &= ~opaco[2:] | ~opaco[1:-1]
        fina[1:-1] &= ~(opaco[:-2] & opaco[2:])
        fina[:base] = False
        etq, tam = L._componentes(fina)
        for i in range(1, len(tam)):
            sy, sx = np.nonzero(etq == i)
            if sx.max() - sx.min() >= 14 and sy.max() - sy.min() <= 3:
                opaco &= ~(etq == i)
    # sin la sombra, el papel de entre las piernas vuelve a comunicar con el de fuera
    hueco = ~opaco
    etq, _ = L._componentes(casi & opaco | hueco)
    filo = set(np.concatenate([etq[0], etq[-1], etq[:, 0], etq[:, -1]]).tolist()) - {0}
    abierto = np.isin(etq, list(filo)) & opaco
    bajo = np.zeros(opaco.shape, bool)
    ys = np.nonzero(opaco.any(axis=1))[0]
    bajo[int(ys.min() + (ys.max() - ys.min()) * 0.55):] = True
    opaco &= ~(abierto & bajo)
    a = np.dstack([A, np.where(opaco, 255, 0)]).astype(np.uint8)
    etq, tam = L._componentes(a[..., 3] > 0)
    grande = max(tam[1:]) if len(tam) > 1 else 0
    for i in range(1, len(tam)):
        ys, xs = np.nonzero(etq == i)
        raya = (ys.max() - ys.min() <= 3 and xs.max() - xs.min() >= 12) or \
               (xs.max() - xs.min() <= 3 and ys.max() - ys.min() >= 12)
        if tam[i] < 0.025 * grande or raya:
            a[etq == i, 3] = 0
    ys, xs = np.nonzero(a[..., 3])
    return Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


def doble(im):
    """Agranda al doble como se hace con el pixel art (Scale2x): las diagonales no salen en escalera."""
    a = np.asarray(im)
    v = a.astype(np.uint32)
    v = v[..., 0] | v[..., 1] << 8 | v[..., 2] << 16 | (v[..., 3] >= 128).astype(np.uint32) << 24
    v[v < 1 << 24] = 0
    p = np.pad(v, 1)
    B, D, E, F, H = p[:-2, 1:-1], p[1:-1, :-2], v, p[1:-1, 2:], p[2:, 1:-1]
    con = (B != H) & (D != F)
    out = np.zeros((v.shape[0] * 2, v.shape[1] * 2), np.uint32)
    out[0::2, 0::2] = np.where(con & (D == B), D, E)
    out[0::2, 1::2] = np.where(con & (B == F), F, E)
    out[1::2, 0::2] = np.where(con & (D == H), D, E)
    out[1::2, 1::2] = np.where(con & (H == F), F, E)
    rgba = np.stack([out & 255, out >> 8 & 255, out >> 16 & 255, (out >> 24) * 255], axis=2).astype(np.uint8)
    return Image.fromarray(rgba, "RGBA")


def agrandar(im, colores=20):
    """Para los dibujos más pequeños que el sprite: se juntan los colores casi iguales y se dobla
    como pixel art, en vez de estirarlos y que salgan borrosos."""
    a = np.asarray(im).copy()
    op = a[..., 3] >= 128
    pix = Image.fromarray(a[op][None, :, :3], "RGB")
    q = pix.quantize(colores, method=Image.MEDIANCUT, dither=Image.NONE)
    a[op, :3] = np.asarray(q.convert("RGB"))[0]
    return doble(Image.fromarray(a, "RGBA"))


def ajusta_caja(lamina, caja, margen=48):
    """La caja escrita a mano a veces parte una mano o un arma: se estira hasta abarcar entera la
    figura que hay dentro (sin llegar a rótulos ni marcos, que tocan el filo de la zona buscada)."""
    x0, y0, x1, y1 = caja
    X0, Y0 = max(0, x0 - margen), max(0, y0 - margen)
    X1, Y1 = min(lamina.width, x1 + margen), min(lamina.height, y1 + margen)
    A = np.asarray(lamina.crop((X0, Y0, X1, Y1))).astype(int)
    orla = A.reshape(-1, 3)
    claros = orla[orla.min(axis=1) > 215]
    papel = np.median(claros, axis=0) if len(claros) else np.array([253, 246, 236])
    m = (np.abs(A - papel).max(axis=2) > 40) & (A.min(axis=2) < 175)
    etq, tam = L._componentes(m)
    dentro = np.zeros(m.shape, bool)
    dentro[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = True
    peso = np.bincount(etq[dentro], minlength=len(tam))
    peso[0] = 0
    if peso.max() == 0:
        return caja
    nx0, ny0, nx1, ny1 = x1, y1, x0, y0
    alto, ancho = m.shape
    principal = int(peso.argmax())
    libre = [True, True, True, True]
    for i in np.nonzero(peso)[0]:
        ys, xs = np.nonzero(etq == i)
        toca = [xs.min() == 0, ys.min() == 0, xs.max() == ancho - 1, ys.max() == alto - 1]
        if i == principal:
            libre = [not t for t in toca]
        elif any(toca) or peso[i] < 0.6 * len(xs) or len(xs) < 0.02 * tam[principal]:
            continue
        nx0, ny0 = min(nx0, X0 + xs.min()), min(ny0, Y0 + ys.min())
        nx1, ny1 = max(nx1, X0 + xs.max() + 1), max(ny1, Y0 + ys.max() + 1)
    return (nx0 - 5 if libre[0] else x0, ny0 - 5 if libre[1] else y0,
            nx1 + 5 if libre[2] else x1, ny1 + 5 if libre[3] else y1)
