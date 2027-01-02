#!/usr/bin/env python3
"""Muñecos de mapa de HeartGold/SoulSilver a partir de las láminas del usuario.

Formato de HGSS (files/fielddata/field_sprites): PNG indexado de 16 colores (el 0,
transparente), 32 px de ancho y fotogramas de 32x32 uno debajo de otro:
  0-3 arriba, 4-7 abajo, 8-11 izquierda, 12-15 derecha (quieto, paso, quieto, paso)
  16-31 lo mismo al correr (con la B va todo igual: mismos dibujos, como pidió el usuario).
El muñeco se pone a su tamaño de dibujo (unos 30 px de alto) con los pies en la fila 29,
donde los apoya Eathan.

Uso: python3 op_tools/heartgold/munecos.py DESTINO
     (DESTINO = carpeta raíz de pokeheartgold o de heartgold/overlay)
"""
import os, sys
import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "op_tools", "sprites"))
import arcos
import desde_lamina as L
import muneco_hgss
import paralelo
import luffy_mapa_usuario as LM

REF = os.path.join(RAIZ, "op_tools", "sprites", "referencias")
TRANSP = (198, 189, 156)          # color 0 de las paletas de HGSS (no se ve)
PIES = 2                          # filas libres bajo los pies (Eathan los apoya en la fila 29)


def guardar16(idx, paleta, ruta):
    """PNG indexado con paleta de 16 colores exactos (nitrobtx no admite más entradas)."""
    im = Image.fromarray(idx, "P")
    cols = [TRANSP] + list(paleta)
    cols += [(0, 0, 0)] * (16 - len(cols))
    im.putpalette([v for c in cols for v in c])
    im.save(ruta, bits=4)


def _sin_halo(img):
    """Antes de reducir: quita la sombra pintada bajo los pies y el cerco claro del fondo."""
    a = np.array(img).astype(int)
    rgb, m = a[..., :3], a[..., 3] > 0
    lum = rgb.mean(axis=2)
    sat = rgb.max(axis=2) - rgb.min(axis=2)
    h = a.shape[0]
    sombra = m & (sat < 40) & (lum > 95) & (lum < 225)
    sombra[: int(h * 0.90)] = False
    m &= ~sombra
    claro = (lum > 190) & (sat < 75)
    for _ in range(max(2, h // 40)):              # el fondo crema que quedó pegado al borde
        fuera = ~m
        vecino = np.zeros_like(m)
        vecino[1:] |= fuera[:-1]; vecino[:-1] |= fuera[1:]
        vecino[:, 1:] |= fuera[:, :-1]; vecino[:, :-1] |= fuera[:, 1:]
        vecino[0] = vecino[-1] = vecino[:, 0] = vecino[:, -1] = True
        m &= ~(vecino & claro)
    a[..., 3] = m * 255
    out = Image.fromarray(a.astype(np.uint8), "RGBA")
    return out.crop(out.getbbox())


def _reducir(idx, esc, oscuros, n):
    """Reduce una imagen indexada eligiendo en cada casilla el color que más hay (sin mezclar
    colores, así no salen bordes borrosos); la línea oscura tiene preferencia."""
    h, w = idx.shape
    nw, nh = max(1, round(w * esc)), max(1, round(h * esc))
    xs, ys = np.linspace(0, w, nw + 1), np.linspace(0, h, nh + 1)
    out = np.zeros((nh, nw), np.uint8)
    for j in range(nh):
        for i in range(nw):
            b = idx[int(ys[j]):max(int(ys[j]) + 1, int(round(ys[j + 1]))),
                    int(xs[i]):max(int(xs[i]) + 1, int(round(xs[i + 1])))]
            c = np.bincount(b.ravel(), minlength=n + 1)
            dentro = c[1:].sum()
            if dentro * 2 < b.size:
                continue
            linea = c[1:] * oscuros
            out[j, i] = 1 + int(linea.argmax() if linea.sum() >= 0.30 * dentro else c[1:].argmax())
    return out


def _ojos(img):
    """Sitio de los ojos del dibujo: manchas oscuras pequeñas rodeadas de piel. Al reducir se
    perderían, así que se vuelven a marcar en su sitio."""
    a = np.array(img).astype(int)
    rgb, m = a[..., :3], a[..., 3] > 0
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    piel = m & (r > 180) & (g > 120) & (b > 80) & (r > g + 15) & (g > b + 5)
    oscuro = m & (rgb.mean(axis=2) < 95)
    etiq, _ = L._componentes(oscuro)
    total = max(1, int(m.sum()))
    out = []
    for i in range(1, int(etiq.max()) + 1):
        ys, xs = np.nonzero(etiq == i)
        if not (0.0008 * total <= len(ys) <= 0.02 * total) or ys.mean() > 0.66 * a.shape[0]:
            continue
        hh, ww = ys.max() - ys.min() + 1, xs.max() - xs.min() + 1
        if ww > 2.2 * hh or hh > 0.16 * a.shape[0]:        # cejas, bocas y arrugas no
            continue
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        k = max(2, ww // 2)
        anillo = np.zeros(m.shape, bool)
        anillo[max(0, y0 - k):y1 + k, max(0, x0 - k):x1 + k] = True
        anillo[y0:y1, x0:x1] = False
        if piel[anillo].mean() > 0.38:
            out.append((float(xs.mean()), float(ys.mean())))
    return out


# Talla de la gente de HeartGold, medida en sus 181 muñecos: 24 puntos de alto, cabeza de 17 de
# ancho y poco más de la mitad de la figura, una quinta parte de línea oscura.
CABEZA = {}            # qué parte de la figura es la cabeza en la lámina (si no, se busca por los ojos)
SIN_PROPORCION = set()  # animales, gigantes y máquinas: solo se limpian, no cambian de proporciones


def _motas(img):
    """Quita rayas y motas sueltas (restos de la lámina) que no forman parte de la figura."""
    a = np.array(img)
    etiq, _ = L._componentes(a[..., 3] > 0)
    n = np.bincount(etiq.ravel())
    if len(n) <= 2:
        return img
    n[0] = 0
    for i in range(1, len(n)):
        ys, xs = np.nonzero(etiq == i)
        if len(ys) and (n[i] < 0.004 * n.sum() or (np.ptp(ys) + 1 <= 0.06 * a.shape[0] and np.ptp(xs) > 4 * np.ptp(ys))):
            a[etiq == i] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


def _cuello(figs, nombre):
    """Fila del cuello, en proporción a la altura, buscada por los ojos de la cara de frente."""
    if nombre in CABEZA:
        return CABEZA[nombre]
    f = figs["abajo"][0]
    ojos = sorted(y / f.height for _, y in _ojos(f))
    return min(0.60, max(0.26, ojos[len(ojos) // 2] * 1.42)) if ojos else 0.46


def _proporcionar(idx, cuello, alto, oscuros):
    """Cabeza y cuerpo por separado, cada uno a la medida de los muñecos del juego."""
    h, w = idx.shape
    c = max(2, round(h * cuello))
    cab, cue = idx[:c], idx[c:]
    alto_cab = round(alto * 0.58)
    def medida(t):
        xs = np.nonzero(t.any(axis=0))[0]
        return (xs[0], xs[-1] + 1) if len(xs) else (0, w)
    x0, x1 = medida(cab)
    ex = min(alto_cab / c, 21 / (x1 - x0))
    u0, u1 = medida(cue)
    ey = (alto - alto_cab) / max(1, h - c)
    bx = min(max(ey, ex * 0.72), 20 / (u1 - u0))
    def encoger(t, sx, filas):
        filas, cols = max(1, filas), max(1, round(t.shape[1] * sx))
        g = np.zeros((filas, cols), np.uint8)
        ys, xs = np.linspace(0, t.shape[0], filas + 1), np.linspace(0, t.shape[1], cols + 1)
        for j in range(filas):
            for i in range(cols):
                b = t[int(ys[j]):max(int(ys[j]) + 1, round(ys[j + 1])), int(xs[i]):max(int(xs[i]) + 1, round(xs[i + 1]))]
                n = np.bincount(b.ravel(), minlength=16)
                if n[1:].sum() * 2 >= b.size:
                    linea = n[1:] * oscuros
                    claro = n[1:] * ~oscuros
                    g[j, i] = 1 + int(linea.argmax() if linea.sum() >= 0.62 * n[1:].sum() or not claro.any() else claro.argmax())
        return g
    a, b = encoger(cab, ex, alto_cab), encoger(cue, bx, alto - alto_cab)
    eje = ((x0 + x1) / 2 * ex, (x0 + x1) / 2 * bx)          # el cuerpo, centrado bajo la cabeza
    izq = max(eje[0], eje[1])
    ancho = int(np.ceil(izq + max(a.shape[1] - eje[0], b.shape[1] - eje[1]))) + 1
    out = np.zeros((alto, ancho), np.uint8)
    xa, xb = round(izq - eje[0]), round(izq - eje[1])
    out[:alto_cab, xa:xa + a.shape[1]] = a
    zona = out[alto_cab:, xb:xb + b.shape[1]]
    zona[b > 0] = b[b > 0]
    xs = np.nonzero(out.any(axis=0))[0]
    return out[:, xs[0]:xs[-1] + 1], lambda ox, oy: (ox * ex + xa - xs[0], oy * alto_cab / c) if oy < c else None


def _luz(pal):
    """La luz de las láminas es más oscura que la del juego: se sube sin tocar la línea negra."""
    cols = np.array(pal).astype(float)
    lum = cols.mean(axis=1, keepdims=True)
    gris = lum + (cols - lum) * 1.18
    sube = 255 * (np.clip(gris, 0, 255) / 255) ** 0.80
    k = np.clip((lum - 22) / 30, 0, 1)
    return [tuple(int(v) for v in c) for c in np.clip(cols * (1 - k) + sube * k, 0, 255).round()]


def hoja_nativa(por_dir, alto, lado=32, pies=PIES, nombre=None):
    """Muñeco con el acabado de los de HGSS a partir de la lámina: 15 colores planos, sin halo,
    contorno oscuro, y las mismas proporciones, talla y luz que los personajes del juego."""
    figs = {d: [_motas(_sin_halo(f)) for f in v] for d, v in por_dir.items()}
    todas = [f for v in figs.values() for f in v]
    pal = L.paleta_croma(todas, 15)
    cols = np.array(pal).astype(float)
    lum = cols.mean(axis=1)
    oscuros = lum < 70
    tinta = 1 + int(lum.argmin())
    # para el contorno: cada color claro tiene su versión oscura dentro de la paleta
    sombra = [1 + int(((cols - c * 0.42) ** 2).sum(axis=1).argmin()) for c in cols]
    media = [1 + int((((cols - c * 0.68) ** 2).sum(axis=1) + 1e5 * (lum < 45)).argmin()) for c in cols]
    persona = lado == 32 and nombre is not None and nombre not in SIN_PROPORCION
    if persona:
        alto, cuello = min(27, alto), _cuello(figs, nombre)
    esc = min(alto / figs["abajo"][0].height, (lado - (2 if lado == 32 else 4)) / max(f.height for f in todas),
              (lado if lado == 32 else lado - 2) / max(f.width for f in todas))
    cuadros = []
    for d in ("arriba", "abajo", "izquierda", "derecha"):
        tres = []
        for f in figs[d]:
            ind = L.indexar(f, pal)
            if persona:
                idx, sitio = _proporcionar(ind, cuello, alto, oscuros)
            else:
                idx, sitio = _reducir(ind, esc, oscuros, 15), lambda ox, oy: (ox * esc, oy * esc)
            m = idx > 0
            # por dentro, la línea gruesa de la lámina se vuelve sombra del color de al lado
            negro = m & np.append(False, lum < 48)[idx]
            lleno = np.pad(idx, 1)
            for y, x in zip(*np.nonzero(negro)):
                v = lleno[y:y + 3, x:x + 3].ravel()
                if (v > 0).all():
                    claros = [int(c) for c in v if lum[c - 1] >= 48]
                    if len(claros) >= 4:
                        idx[y, x] = media[max(set(claros), key=claros.count) - 1]
            if d != "arriba":
                for ox, oy in _ojos(f):
                    q = sitio(ox, oy)
                    if q is None:
                        continue
                    x, y = int(q[0]), int(q[1])
                    for yy in (y, y + 1):
                        if 0 < yy < idx.shape[0] - 1 and 0 < x < idx.shape[1] - 1 and idx[yy, x]:
                            idx[yy, x] = tinta
            fuera = np.pad(~m, 1, constant_values=True)
            borde = m & (fuera[:-2, 1:-1] | fuera[2:, 1:-1] | fuera[1:-1, :-2] | fuera[1:-1, 2:])
            for y, x in zip(*np.nonzero(borde)):
                if lum[idx[y, x] - 1] > 95:
                    idx[y, x] = sombra[idx[y, x] - 1]
            lienzo = np.zeros((lado, lado), np.uint8)
            hh, ww = idx.shape
            y0, x0 = lado - pies - hh, (lado - ww) // 2
            sy, sx = max(0, -y0), max(0, -x0)
            trozo = idx[sy:, sx:sx + lado]
            lienzo[max(0, y0):max(0, y0) + trozo.shape[0], max(0, x0):max(0, x0) + trozo.shape[1]] = trozo
            tres.append(lienzo)
        q, p1, p2 = tres
        cuadros += [q, p1, q, p2] if lado == 32 else [q, p1]
    return np.vstack(cuadros), _luz(pal)


# las cinco formas de Luffy andando: (png del protagonista o de uno de repuesto, alto del cuerpo base)
# Cada forma usa el hueco de un muñeco de jugador que este juego no saca nunca (ver protagonista.py).
FORMAS_MAPA = {"base": "player_m.png", "g2": "player_f.png", "g3": "player_m_rocket.png",
               "g4": "player_f_rocket.png", "g5": "pl_player_f.png",
               "invierno": "pl_player_m.png", "desierto": "dp_player_m.png"}


def luffy_forma(forma):
    """Las 4 direcciones x [quieto, paso, paso] de una forma, tal como están en la lámina, y la
    altura de Luffy base de frente en esa misma lámina (para que todas salgan a la misma escala)."""
    lam_n, x0, x1, n, (q, p1, p2) = LM.FORMAS[forma]
    lam = Image.open(os.path.join(REF, lam_n + ".webp")).convert("RGB")
    cuatro = lam_n.endswith("4_formas")
    filas = LM.filas_forma(lam, x0, x1, LM.FILAS4 if cuatro else LM.FILAS5, n)
    abajo, arriba, derecha, izquierda = [[f[q], f[p1], f[p2]] for f in filas]
    bx0, bx1 = (110, 442) if cuatro else LM.BASE5
    base = LM.filas_forma(lam, bx0, bx1, (LM.FILAS4 if cuatro else LM.FILAS5)[:1], 3 if cuatro else 4)[0][0]
    return {"abajo": abajo, "arriba": arriba, "derecha": derecha, "izquierda": izquierda}, base.height


def hoja_luffy(forma, alto):
    """32 fotogramas de 32x32 (andar y correr) con los píxeles de la lámina: se reduce eligiendo
    color por casilla, sin mezclar, y se centra el cuerpo (no el vapor) para que no baile."""
    figs, ref = luffy_forma(forma)
    todas = [f for v in figs.values() for f in v]
    pal = L.paleta_croma(todas, 15)
    lum = np.array(pal).astype(float).mean(axis=1)
    oscuros = lum < 70
    esc = alto / ref
    cuadros = []
    for d in ("arriba", "abajo", "izquierda", "derecha"):
        tres = []
        for f in figs[d]:
            idx = _reducir(L.indexar(f, pal), esc, oscuros, 15)
            if d != "arriba":
                for ox, oy in _ojos(f):
                    x, y = int(ox * esc), int(oy * esc)
                    for yy in (y, y + 1):
                        if 0 < yy < idx.shape[0] - 1 and 0 < x < idx.shape[1] - 1 and idx[yy, x]:
                            idx[yy, x] = 1 + int(lum.argmin())
            hh, ww = idx.shape
            cx = int(round(np.nonzero(idx)[1].mean() + 0.5))
            lienzo = np.zeros((32, 32), np.uint8)
            x0, y0 = 16 - cx, 32 - PIES - hh
            sx, sy = max(0, -x0), max(0, -y0)
            trozo = idx[sy:, sx:sx + 32 - max(0, x0)]
            lienzo[max(0, y0):max(0, y0) + trozo.shape[0], max(0, x0):max(0, x0) + trozo.shape[1]] = trozo
            tres.append(lienzo)
        q, p1, p2 = tres
        cuadros += [q, p1, q, p2]
    return np.vstack(cuadros + cuadros), pal


# NPC de las láminas: (lámina, fila y0-y1, x de cada dirección, nº de pasos dibujados,
#                      qué pasos usar: quieto, paso1, paso2)
NPC = {
    "shanks": ("shanks_mapa_animaciones", (247, 314),
               {"abajo": (205, 448), "arriba": (462, 712), "derecha": (732, 982), "izquierda": (1000, 1252)},
               4, (0, 1, 3)),
    "lucky": ("lucky_roux_mapa", (146, 272),
              {"abajo": (226, 535), "arriba": (553, 862), "derecha": (880, 1190), "izquierda": (1206, 1520)},
              3, (0, 1, 2)),
    "benn": ("benn_mapa", (201, 344),
             {"abajo": (248, 552), "arriba": (566, 874), "derecha": (882, 1196), "izquierda": (1216, 1528)},
             3, (0, 1, 2)),
    "makino": ("habitantes_1", (252, 444),
               {"abajo": (226, 538), "arriba": (553, 875), "derecha": (890, 1196), "izquierda": (1206, 1520)},
               3, (0, 1, 2)),
}
# Láminas DS (tres columnas paso/reposo/paso; filas espalda, izquierda, derecha, frente).
# Coordenadas medidas sobre la lámina reducida a 1400 de ancho.
LAMINAS = os.path.join(RAIZ, "heartgold", "laminas")
FILAS_DS = ("arriba", "izquierda", "derecha", "abajo")
ARRIBA_V, ABAJO_V = (379, 432, 484, 536), (58, 52)
DS = {
    # nombre: (lámina, x de las 3 columnas, y de las 4 filas, (ancho, alto) de casilla)
    "makino": ("foosha_vecinos", (107, 175, 240), ARRIBA_V, ABAJO_V),
    "alcalde": ("foosha_vecinos", (387, 450, 516), ARRIBA_V, ABAJO_V),
    "gyoru": ("foosha_vecinos", (664, 732, 800), ARRIBA_V, ABAJO_V),
    "chicken": ("foosha_vecinos", (946, 1012, 1082), ARRIBA_V, ABAJO_V),
    "minatomo": ("foosha_vecinos", (1223, 1289, 1356), ARRIBA_V, ABAJO_V),
    "pescador": ("foosha_aldeanos", (287, 350, 417), (195, 249, 313, 374), (50, 52)),
    "agricultor": ("foosha_aldeanos", (753, 818, 883), (195, 249, 313, 374), (50, 52)),
    "comerciante": ("foosha_aldeanos", (1218, 1283, 1348), (195, 249, 313, 374), (50, 52)),
    "vecina": ("foosha_aldeanos", (287, 350, 417), (546, 604, 662, 721), (50, 52)),
    "nino": ("foosha_aldeanos", (753, 818, 883), (546, 604, 662, 721), (50, 52)),
    "nina": ("foosha_aldeanos", (1218, 1283, 1348), (546, 604, 662, 721), (50, 52)),
    "alvida": ("alvida_capitana", (222, 368, 510), (516, 662, 810, 368), (130, 136)),
    "koby": ("alvida_koby", (825, 1049, 1279), (271, 368, 471, 175), (108, 92)),
}
DS["higuma"] = ("foosha_higuma", (438, 815, 1193), (439, 811, 626, 260), (170, 170))
# la tripulación de la lámina de Alvida: tres columnas por persona
for _n, _x, _w in (("heppoko", (237, 286, 335), 46), ("peppoko", (397, 445, 493), 46), ("poppoko", (563, 618, 674), 54),
                   ("pirata_a", (737, 785, 833), 46), ("pirata_b", (912, 962, 1012), 48),
                   ("pirata_c", (1095, 1140, 1185), 46), ("pirata_d", (1272, 1320, 1368), 46)):
    DS[_n] = ("alvida_tripulacion", _x, (485, 570, 653, 405), (_w, 66))

# Shells Town (mismo formato; la de Morgan está medida escalada a 1400 como las demás)
DS["zoro"] = ("shells_zoro", (148, 280, 405), (468, 606, 745, 331), (105, 118))
DS["helmeppo"] = ("shells_helmeppo", (173, 281, 394), (460, 592, 726, 325), (90, 112))
DS["morgan"] = ("shells_morgan", (618, 839, 1045), (691, 976, 1247, 397), (188, 250))
for _n, _x in (("ripper", (90, 148, 205)), ("rokkaku", (290, 348, 405)), ("ukkari", (487, 545, 603)),
               ("soldado_a", (685, 740, 795)), ("soldado_b", (875, 930, 985)), ("soldado_c", (1065, 1120, 1175)),
               ("soldado_d", (1255, 1310, 1365))):
    DS[_n] = ("shells_marines", _x, (466, 539, 610, 391), (52, 68))
for _n, _x in (("rika", (180, 231, 283)), ("ririka", (504, 557, 610))):
    DS[_n] = ("shells_habitantes", _x, (237, 309, 382, 163), (48, 68))
DS["soro"] = ("shells_habitantes", (864, 916, 969), (249, 322, 386, 165), (52, 68))
for _n, _x in (("marinero", (148, 190, 232)), ("carpintero", (385, 429, 473)), ("vendedora", (627, 669, 712)),
               ("costurera", (864, 906, 949))):
    DS[_n] = ("shells_habitantes", _x, (672, 751, 834, 601), (46 if _n == "carpintero" else 43, 68))

# Orange Town (coordenadas sobre cada lámina escalada a 1400 de ancho)
DS["buggy"] = ("orange_buggy", (138, 235, 332), (619, 734, 850, 510), (90, 106))
DS["cabaji"] = ("orange_cabaji", (473, 575, 685), (443, 612, 782, 299), (96, 150))
DS["mohji"] = ("orange_mohji", (407, 497, 590), (460, 626, 792, 295), (84, 140))
DS["boodle"] = ("orange_boodle", (218, 327, 440), (538, 682, 826, 397), (108, 128))
DS["chouchou"] = ("orange_chouchou", (617, 813, 1007), (343, 463, 580, 232), (130, 106))
# habitantes (la lámina mide 1246: sus medidas pasadas a 1400)
_h = 1400 / 1246
for _n, _x, _y in (("poro", (117, 191, 264), 0), ("hocker", (427, 501, 575), 0), ("pescador_o", (737, 811, 885), 0),
                   ("comerciante_o", (1048, 1122, 1195), 0), ("vendedora_o", (117, 191, 264), 1),
                   ("vecina_o", (427, 501, 575), 1), ("nino_o", (737, 811, 885), 1), ("nina_o", (1048, 1122, 1195), 1)):
    _filas = (432, 509, 586, 355) if _y == 0 else (992, 1069, 1147, 913)
    DS[_n] = ("orange_habitantes", tuple(round(x * _h) for x in _x), tuple(round(y * _h) for y in _filas),
              (round(66 * _h), round(72 * _h)))
# la tripulación del circo
for _n, _x, _y in (("malabarista", (286, 340, 394), 0), ("forzudo", (968, 1022, 1076), 0),
                   ("vigia", (286, 340, 394), 1), ("artillero", (968, 1022, 1076), 1)):
    _filas = (279, 335, 392, 222) if _y == 0 else (641, 702, 762, 579)
    DS[_n] = ("orange_circo", _x, _filas, (52, 56))

# Villa Syrup (coordenadas sobre cada lámina a 1400 de ancho; los vecinos sin nombre son del juego)
DS["usopp"] = ("syrup_usopp", (145, 240, 340), (540, 660, 772, 440), (80, 92))
DS["klahadore"] = ("syrup_kuro", (140, 240, 338), (560, 665, 772, 460), (78, 92))
DS["jango"] = ("syrup_jango", (805, 945, 1085), (385, 510, 630, 260), (130, 118))
DS["sham"] = ("syrup_sham", (572, 770, 978), (455, 628, 793, 292), (150, 150))
DS["buchi"] = ("syrup_buchi", (399, 500, 600), (370, 482, 595, 262), (88, 100))
DS["kaya"] = ("syrup_kaya", (180, 290, 398), (408, 490, 570, 325), (80, 78))
DS["merry"] = ("syrup_kaya", (1101, 1212, 1322), (408, 490, 570, 325), (80, 76))

# El restaurante flotante (a 1400 de ancho)
DS["carne"] = ("baratie_carne", (697, 932, 1200), (378, 595, 805, 163), (160, 200))
DS["johnny"] = ("baratie_johnny", (556, 672, 797), (348, 555, 450, 240), (100, 95))
DS["yosaku"] = ("baratie_johnny", (1052, 1180, 1302), (348, 555, 450, 240), (100, 95))
DS["sanji"] = ("baratie_sanji", (143, 227, 312), (335, 392, 451, 277), (58, 56))
DS["mihawk"] = ("baratie_mihawk", (590, 718, 845), (362, 507, 655, 220), (115, 135))
for _n, _x, _y in (("marino_a", (203, 243, 285), (298, 360, 420, 240)), ("marino_b", (665, 708, 752), (298, 360, 420, 240)),
                   ("marino_c", (1135, 1178, 1222), (298, 360, 420, 240)), ("marino_d", (205, 245, 285), (645, 704, 762, 588)),
                   ("marino_e", (668, 710, 752), (645, 704, 762, 588)), ("marino_f", (1135, 1178, 1222), (645, 704, 762, 588))):
    DS[_n] = ("baratie_tripulacion", _x, _y, (40, 56))
# láminas giradas: aquí las x son las cuatro direcciones (arriba, izquierda, derecha, abajo) y las y los pasos
GIRADA = {"valeria", "krieg"}
DS["valeria"] = ("baratie_teniente", (758, 605, 683, 533), (110, 188, 265), (62, 76))
DS["krieg"] = ("baratie_krieg", (370, 272, 457, 180), (372, 372, 372), (86, 100))

DS["zeff"] = ("baratie_zeff", (678, 813, 955), (368, 447, 291, 216), (70, 72))
DS["gin"] = ("baratie_gin", (531, 708, 890), (610, 790, 440, 265), (140, 160))
DS["patty"] = ("baratie_patty", (248, 421, 589), (463, 841, 587, 713), (140, 114))
DS["pearl"] = ("baratie_pearl", (910, 1103, 1295), (258, 323, 390, 194), (70, 57))

# Isla Conomi (a 1400 de ancho)
DS["arlong"] = ("conomi_arlong", (640, 815, 995), (291, 384, 480, 198), (120, 86))
DS["hachi"] = ("conomi_hachi", (474, 557, 638), (524, 661, 801, 390), (80, 108))
DS["kuroobi"] = ("conomi_kuroobi", (631, 795, 956), (452, 627, 802, 277), (150, 165))
DS["chew"] = ("conomi_chew", (630, 803, 975), (443, 611, 783, 277), (160, 160))
DS["momoo"] = ("conomi_momoo", (621, 725, 838), (225, 288, 352, 158), (96, 58))
for _n, _x, _y in (("nako", (141, 210, 281), (335, 383, 432, 291)), ("chabo", (488, 557, 627), (335, 383, 432, 291)),
                   ("aldeano_a", (141, 210, 280), (745, 800, 855, 692)), ("aldeano_b", (488, 557, 627), (745, 800, 855, 692)),
                   ("aldeana_a", (838, 907, 976), (745, 800, 855, 692)), ("aldeana_b", (1187, 1256, 1325), (745, 800, 855, 692))):
    DS[_n] = ("conomi_atlas", _x, _y, (40, 41))
DS["genzo"] = ("conomi_genzo", (704, 802, 896), (382, 237, 312, 165), (70, 68))
DS["nojiko"] = ("conomi_genzo", (704, 802, 896), (778, 628, 702, 556), (70, 68))
DS["nami"] = ("conomi_nami", (146, 189, 235), (279, 326, 225, 169), (38, 52))
for _n, _x, _y in (("gyojin_a", (309, 352, 394), (252, None, 202, 155)), ("gyojin_b", (788, 830, 868), (252, None, 202, 155)),
                   ("gyojin_c", (1254, 1297, 1340), (252, None, 202, 155)), ("gyojin_d", (309, 352, 394), (625, None, 575, 528)),
                   ("gyojin_e", (1254, 1297, 1340), (625, None, 575, 528))):
    DS[_n] = ("conomi_gyojin", _x, _y, (38, 46))          # sin fila izquierda: es la derecha en espejo
DS["nezumi"] = ("conomi_nezumi", (592, 667, 742), (252, 196, 142, 87), (46, 54))
GIRADA.add("pudding")
DS["pudding"] = ("conomi_pudding", (768, 535, 690, 610), (168, 232, 297), (60, 62))

# Loguetown (a 1400 de ancho)
DS["smoker"] = ("logue_smoker", (404, 532, 659), (245, 508, 638, 378), (112, 122))
DS["tashigi"] = ("logue_tashigi", (398, 512, 627), (462, 575, 688, 348), (90, 105))
DS["carmen"] = ("logue_carmen", (808, 915, 1022), (305, 378, 450, 218), (70, 68))
DS["jose"] = ("logue_carmen", (496, 570, 645), (747, 807, 866, 689), (54, 52))
DS["leo"] = ("logue_carmen", (1189, 1266, 1344), (747, 807, 866, 689), (54, 52))
DS["daddy"] = ("logue_daddy", (752, 868, 982), (262, 346, 424, 175), (80, 74))
DS["carol"] = ("logue_daddy", (703, 814, 925), (704, 772, 836, 637), (56, 58))
DS["dragon"] = ("logue_dragon", (645, 752, 860), (385, 495, 600, 278), (74, 92))
for _n, _x, _y in (("marinero", (257, 306, 354), (234, 283, 331, 187)), ("oficial", (957, 1004, 1053), (233, 283, 331, 187)),
                   ("guardia", (257, 306, 354), (510, 556, 603, 462)), ("estibador", (957, 1004, 1053), (510, 556, 603, 462)),
                   ("dama", (257, 306, 354), (786, 832, 880, 739)), ("mercader", (957, 1004, 1053), (786, 832, 880, 739))):
    DS[_n] = ("logue_puerto", _x, (_y[0], None, _y[2], _y[3]), (34, 46))     # la izquierda, en espejo
for _n, _x, _y in (("ipponmatsu", (172, 235, 296), (450, 313, 402, 264)), ("ipponume", (525, 587, 648), (450, 313, 402, 264)),
                   ("sapi", (878, 940, 999), (450, 313, 402, 264)), ("hangar", (1222, 1283, 1342), (450, 313, 402, 264)),
                   ("raoul", (172, 235, 296), (877, 730, 825, 680)), ("yu", (525, 587, 648), (877, 730, 825, 680)),
                   ("packi", (878, 940, 999), (877, 730, 825, 680)), ("koze", (1222, 1283, 1342), (877, 730, 825, 680))):
    DS[_n] = ("logue_barrio", _x, _y, (60 if _n == "packi" else 50, 45))

# a qué muñeco de HGSS sustituye cada uno (de momento, sobre gráficos que no usamos).
# Los vecinos sin nombre no sustituyen a nadie: son personajes originales del juego (ver gente.MUNECO)
SUSTITUYE = {"higuma": "npc/hiker.png", "shanks": "npc/kurt.png", "makino": "npc/twin.png",
             "lucky": "npc/collector.png", "benn": "npc/pokefan_m.png",
             "alcalde": "npc/expert_m.png", "gyoru": "npc/pokemon_breeder_m.png",
             "chicken": "npc/pokemon_breeder_f.png", "minatomo": "npc/black_belt.png",
             
             
             
             "alvida": "npc/reporter.png", "koby": "npc/waiter.png", "heppoko": "npc/roughneck.png",
             "peppoko": "npc/biker.png", "poppoko": "npc/worker.png", "pirata_a": "npc/boarder.png",
             "pirata_b": "npc/firebreather.png", "pirata_c": "npc/clown.png", "pirata_d": "npc/pokemaniac.png",
             "zoro": "npc/blue.png", "helmeppo": "npc/rich_boy.png", "morgan": "npc/giovanni.png",
             "ripper": "npc/policeman.png", "rokkaku": "npc/captain.png", "ukkari": "npc/suit.png",
             "soldado_a": "npc/rocket_grunt_m.png", "soldado_b": "npc/wifi_plaza_attentant_m.png",
             "soldado_c": "npc/jogger.png", "soldado_d": "npc/cameraman.png", "rika": "npc/school_kid_f.png",
             "ririka": "npc/waitress.png", "soro": "npc/juggler.png", 
             
             "buggy": "npc/lance.png", "cabaji": "npc/falkner.png", "mohji": "npc/bruno.png",
             "boodle": "npc/pryce.png", "chouchou": "npc/bugsy.png", "poro": "npc/elder.png",
             "hocker": "npc/ruin_maniac.png", 
             
             "malabarista": "npc/will.png", "forzudo": "npc/koga.png",
             "vigia": "npc/morty.png", "artillero": "npc/gym_guide.png",
             "usopp": "npc/jasmine.png", "klahadore": "npc/claire.png", "jango": "npc/karen.png",
             "sham": "npc/janine.png", "buchi": "npc/brock.png", "kaya": "npc/erika.png",
             "merry": "npc/professor_oak.png",
             "carne": "npc/chuck.png", "johnny": "npc/lt_surge.png", "yosaku": "npc/sabrina.png",
             "sanji": "npc/misty.png", "mihawk": "npc/blaine.png", "marino_a": "npc/silver.png",
             "marino_b": "npc/professor_elm.png", "marino_c": "npc/bill.png", "marino_d": "npc/eusine.png",
             "marino_e": "npc/steven.png", "marino_f": "npc/whitney.png", "valeria": "npc/cynthia.png",
             "krieg": "npc/palmer.png",
             "zeff": "npc/roark.png", "gin": "npc/volkner.png", "patty": "npc/crasher_wake.png",
             "pearl": "npc/byron.png",
             "arlong": "npc/ace_trainer_snow_m.png", "hachi": "npc/skier_f.png", "kuroobi": "npc/cyclist_m.png",
             "chew": "npc/cyclist_f.png", "momoo": "npc/idol.png", "nami": "npc/maid.png", "nojiko": "npc/artist.png",
             "genzo": "npc/cheryl.png", "nako": "npc/riley.png", "chabo": "npc/marley.png", "aldeano_a": "npc/buck.png",
             "aldeano_b": "npc/mira.png", "aldeana_a": "npc/argenta.png", "aldeana_b": "npc/dahlia.png",
             "nezumi": "npc/thorton.png", "pudding": "npc/darach.png", "gyojin_a": "npc/gardenia.png",
             "gyojin_b": "npc/fantina.png", "gyojin_c": "npc/candice.png", "gyojin_d": "npc/maylene.png",
             "gyojin_e": "npc/burglar.png",
             "smoker": "npc/dp_ace_trainer_m.png", "tashigi": "npc/dp_ace_trainer_f.png", "carmen": "npc/dp_beauty.png",
             "jose": "npc/dp_camper.png", "leo": "npc/dp_collector.png", "daddy": "npc/dp_gentleman.png",
             "carol": "npc/dp_twin.png", "dragon": "npc/dp_black_belt.png", "marinero": "npc/dp_youngster.png",
             "oficial": "npc/dp_pokemon_breeder_m.png", "guardia": "npc/dp_guitarist.png",
             "estibador": "npc/dp_pokefan_m.png", "dama": "npc/dp_expert_f.png", "mercader": "npc/dp_expert_m.png",
             "ipponmatsu": "npc/dp_cashier_m.png", "ipponume": "npc/cashier_f.png", "sapi": "npc/dp_scientist_m.png",
             "hangar": "npc/dp_scientist_f.png", "raoul": "npc/dp_bug_catcher.png", "yu": "npc/dp_lass.png",
             "packi": "npc/dp_school_kid_m.png", "koze": "npc/dp_ninja_boy.png"}
ALTO = {"higuma": 31, "luffy": 28, "shanks": 30, "benn": 30, "lucky": 28, "makino": 27, "alcalde": 26, "gyoru": 29,
        "chicken": 28, "minatomo": 29, "pescador": 28, "agricultor": 28, "comerciante": 27, "vecina": 27,
        "nino": 24, "nina": 24, "alvida": 30, "koby": 26, "heppoko": 28, "peppoko": 29, "poppoko": 29,
        "pirata_a": 28, "pirata_b": 30, "pirata_c": 28, "pirata_d": 28,
        "zoro": 30, "helmeppo": 29, "morgan": 31, "ripper": 30, "rokkaku": 30, "ukkari": 31, "soldado_a": 28,
        "soldado_b": 29, "soldado_c": 28, "soldado_d": 28, "rika": 24, "ririka": 28, "soro": 24,
        "marinero": 28, "carpintero": 29, "vendedora": 27, "costurera": 27,
        "buggy": 31, "cabaji": 30, "mohji": 30, "boodle": 27, "chouchou": 22, "poro": 26, "hocker": 27,
        "pescador_o": 28, "comerciante_o": 28, "vendedora_o": 27, "vecina_o": 27, "nino_o": 24, "nina_o": 24,
        "malabarista": 28, "forzudo": 31, "vigia": 29, "artillero": 29,
        "usopp": 29, "klahadore": 30, "jango": 30, "sham": 28, "buchi": 31, "kaya": 28, "merry": 28,
        "carne": 30, "johnny": 29, "yosaku": 29, "sanji": 29, "mihawk": 31, "marino_a": 28, "marino_b": 30,
        "marino_c": 30, "marino_d": 29, "marino_e": 28, "marino_f": 28, "valeria": 29, "krieg": 31, "zeff": 31, "gin": 29, "patty": 30, "pearl": 30, "arlong": 31, "hachi": 31, "kuroobi": 31,
        "chew": 30, "momoo": 21, "nami": 28, "nojiko": 28, "genzo": 30, "nako": 27, "chabo": 24, "aldeano_a": 28,
        "aldeano_b": 29, "aldeana_a": 27, "aldeana_b": 27, "nezumi": 29, "pudding": 31, "gyojin_a": 30, "gyojin_b": 31,
        "gyojin_c": 29, "gyojin_d": 29, "gyojin_e": 31, "smoker": 31,
        "tashigi": 29, "carmen": 30, "jose": 29, "leo": 29, "daddy": 31, "carol": 23, "dragon": 31, "marinero": 29,
        "oficial": 30, "guardia": 31, "estibador": 30, "dama": 29, "mercader": 28, "ipponmatsu": 29, "ipponume": 28,
        "sapi": 29, "hangar": 30, "raoul": 27, "yu": 23, "packi": 28, "koze": 28}


# Monte Colubo (a 1400 de ancho)
for _n, _x, _y in (("garp", (173, 283, 383), 0), ("dadan", (643, 746, 850), 0), ("ace", (1116, 1212, 1320), 0),
                   ("sabo", (173, 283, 383), 1), ("dogra", (643, 746, 850), 1), ("magra", (1116, 1212, 1320), 1)):
    DS[_n] = ("colubo_mapa", _x, ((182, 271, 354, 434), (602, 684, 767, 850))[_y], (86, 73))
ALTO.update({"garp": 31, "dadan": 31, "ace": 25, "sabo": 26, "dogra": 27, "magra": 31})

# Cabos Gemelos (a 1400 de ancho)
DS["crocus"] = ("cabos_crocus", (166, 282, 397), (289, 621, 786, 453), (100, 122))
DS["mr9"] = ("cabos_mr9", (541, 690, 842), (470, 688, 908, 253), (134, 156))
TOLERANCIA_EXTRA = {"mr9": 14, "crocus": 24}
DS["vivi"] = ("cabos_vivi", (501, 576, 650), (543, 683, 824, 404), (72, 114))
SUSTITUYE.update({"garp": "npc/archer.png", "dadan": "npc/ariana.png", "ace": "npc/dp_battle_girl.png",
                  "sabo": "npc/dp_school_kid_f.png", "dogra": "npc/dp_pokefan_f.png", "magra": "npc/dp_psychic.png"})
SUSTITUYE.update({"crocus": "npc/dp_hiker.png", "mr9": "npc/dp_fisherman.png", "vivi": "npc/dp_picnicker.png"})
ALTO.update({"crocus": 30, "mr9": 31, "vivi": 29})

# Whiskey Peak: los tres animales, desde sus láminas (a 1400 de ancho)
def _wp(v):
    return tuple(round(n * 1400 / 1536) for n in v)


DS["karoo"] = ("whiskey_vivi_karoo", _wp((1340, 1412, 1488)), _wp((759, 818, 877, 942)), _wp((62, 52)))
DS["mr13"] = ("whiskey_cazadores", _wp((1074, 1137, 1200)), _wp((515, 558, 600, 470)), _wp((52, 40)))
DS["friday"] = ("whiskey_cazadores", _wp((1324, 1387, 1449)), _wp((515, 558, 600, 470)), _wp((56, 40)))
SUSTITUYE.update({"igaram": "npc/magnus.png", "missmonday": "npc/ace_trainer_snow_f.png", "mr5": "npc/proton.png",
                  "valentine": "npc/caitlin.png", "robin": "npc/daisy.png", "russell": "npc/petrel.png",
                  "mira": "npc/dp_pokemon_breeder_f.png", "kato": "npc/primo.png", "vela": "npc/medium.png",
                  "tabernero_w": "npc/sage.png", "vecina_w": "npc/mary.png", "vecino_w": "npc/scientist_m.png",
                  "nina_w": "npc/ninja_boy.png", "karoo": "npc/swimmer_f.png", "mr13": "npc/swimmer_m.png",
                  "friday": "npc/youngster.png"})
ALTO.update({"igaram": 31, "missmonday": 31, "mr5": 31, "valentine": 29, "robin": 31, "russell": 31, "mira": 28,
             "kato": 30, "vela": 29, "tabernero_w": 29, "vecina_w": 28, "vecino_w": 29, "nina_w": 24, "karoo": 26,
             "mr13": 22, "friday": 27})

# los personajes de HGSS miden unos 25 px
ALTO = {n: (v if n == "luffy" else max(21, round(v * 0.9))) for n, v in ALTO.items()}


# ---- Skypiea: los muñecos salen de los fotogramas de mapa de las láminas ----
def _de(ancho, v):
    return tuple(round(n * 1400 / ancho) for n in v)


def _sueltas(nombre, lamina, ancho, por_dir, caja):
    """por_dir: {dirección: (x1, x2, x3, y)} o {dirección: (x, y1, y2, y3)} si van en columna;
    el del medio es el de estar quieto."""
    casillas = {}
    for d, v in por_dir.items():
        if d.endswith("|"):
            x, ys = v[0], v[1:]
            casillas[d[:-1]] = [(_de(ancho, (x,))[0], _de(ancho, (y,))[0]) for y in ys]
        else:
            xs, y = v[:3], v[3]
            casillas[d] = [(_de(ancho, (x,))[0], _de(ancho, (y,))[0]) for x in xs]
    DS[nombre] = (lamina, None, casillas, _de(ancho, caja))
    SOMBRA_AZUL.add(nombre)


def _cuatro(nombre, lamina, ancho, xs, filas, caja):
    """filas: la y de arriba, izquierda, derecha y abajo; xs: paso, quieto, paso."""
    _sueltas(nombre, lamina, ancho, {d: (*xs, y) for d, y in zip(FILAS_DS, filas)}, caja)


SOMBRA_AZUL = set()
_cuatro("enel", "sk_enel", 1536, (387, 471, 554), (531, 643, 755, 420), (76, 104))
_cuatro("amaru", "sk_enel", 1536, (977, 1085, 1193), (531, 643, 755, 420), (96, 104))
for _n, _f in (("satori", (236, 285, 336, 187)), ("shura", (535, 584, 635, 487)),
               ("gedatsu", (822, 869, 918, 777)), ("ohm", (1100, 1150, 1201, 1053))):
    _cuatro(_n, "sk_sacerdotes", 1247, (510, 580, 650), _f, (60, 41))
for _n, _y in (("wyper", 228), ("kamakiri", 394), ("braham", 570), ("genbo", 734), ("raki", 914)):
    _sueltas(_n, "sk_shandia", 1536, {"derecha": (510, 558, 608, _y), "izquierda": (672, 720, 770, _y),
                                      "abajo": (828, 878, 930, _y), "arriba": (988, 1038, 1090, _y)},
             (48, 102))
for _n, _a, _b, _w in (("ganfall", 185, 256, 84), ("pierre", 337, 409, 84)):
    _sueltas(_n, "sk_ganfall", 1536, {"abajo": (582, 667, 754, _a), "derecha": (845, 934, 1022, _a),
                                      "arriba": (582, 667, 754, _b), "izquierda": (845, 934, 1022, _b)},
             (_w, 66))
# estas van en columnas: una por dirección y los pasos de arriba abajo
for _n, _x, _y, _caja in (("conis", (196, 235, 282, 320), (218, 273, 328), (40, 52)),
                          ("amazona", (912, 955, 1002, 1043), (218, 273, 328), (40, 52)),
                          ("aisa", (205, 242, 282, 320), (691, 745, 799), (38, 48)),
                          ("jefe_shandia", (555, 592, 632, 671), (691, 745, 799), (40, 48)),
                          ("su", (912, 955, 997, 1040), (691, 745, 799), (42, 46)),
                          ("pagaya", (555, 592, 632, 671), (218, 273, 328), (40, 52))):
    _sueltas(_n, "sk_conis", 1536, {"izquierda|": (_x[0], *_y), "abajo|": (_x[1], *_y),
                                    "arriba|": (_x[2], *_y), "derecha|": (_x[3], *_y)}, _caja)
for _n, _x, _y, _caja in (("noland", (572, 655, 740, 827), (244, 297, 350), (78, 50)),
                          ("kalgara", (572, 655, 740, 827), (465, 515, 565), (78, 48))):
    _sueltas(_n, "sk_noland", 1536, {"abajo|": (_x[0], *_y), "arriba|": (_x[1], *_y),
                                     "izquierda|": (_x[2], *_y), "derecha|": (_x[3], *_y)}, _caja)
for _n, _xs in (("yama", (370, 420, 475)), ("hotori", (880, 932, 985)), ("kotori", (1390, 1442, 1495))):
    _cuatro(_n, "sk_yama", 1536, _xs, (388, 260, 320, 195), (50, 58))
for _n, _xs, _w in (("ejecutor", (328, 352, 376), 25), ("ejecutora", (508, 532, 555), 23),
                    ("shandia_a", (1094, 1118, 1140), 23), ("shandia_b", (1275, 1300, 1324), 23)):
    _cuatro(_n, "sk_yama", 1536, _xs, (866, 708, 816, 653), (_w, 46))
ALTO.update({"enel": 30, "amaru": 31, "satori": 27, "shura": 28, "gedatsu": 30, "ohm": 30, "wyper": 29,
             "kamakiri": 29, "braham": 29, "genbo": 31, "raki": 28, "ganfall": 28, "pierre": 26, "conis": 27,
             "amazona": 27, "aisa": 23, "jefe_shandia": 30, "su": 21, "noland": 29, "kalgara": 31, "yama": 31,
             "hotori": 25, "kotori": 25, "ejecutor": 28, "pagaya": 28, "ejecutora": 27, "shandia_a": 28, "shandia_b": 27})



# ---- Bastión Cormorán: fotogramas de caminar recortados de las láminas del usuario ----
# (lámina, x de las columnas paso-quieto-paso, y de las filas arriba-izquierda-derecha-abajo, casilla)
for _n, _lam, _xs, _ys, _caja in (
        ("jonathan", "nv_oficiales", (287, 440, 592), (533, 795, 910, 667), (80, 116)),
        ("drake", "nv_oficiales", (1055, 1208, 1362), (533, 795, 910, 667), (100, 116)),
        ("shepherd", "nv_visita", (231, 650, 441), (655, 855, 953, 755), (90, 92)),
        ("mekao", "nv_visita", (1004, 1420, 1212), (655, 855, 953, 755), (90, 92)),
        ("jessica", "nv_civiles", (1171, 1302, 1433), (155, 355, 456, 255), (74, 94)),
        ("kobato", "nv_civiles", (1171, 1302, 1433), (625, 833, 935, 731), (74, 98)),
        ("shinpachi", "nv_cocina", (136, 225, 307), (782, 868, 965, 698), (70, 80)),
        ("billy", "nv_cocina", (522, 606, 688), (782, 868, 965, 698), (76, 80)),
        ("marley", "nv_cocina", (908, 992, 1076), (782, 868, 965, 698), (70, 80)),
        ("marley2", "nv_cocina", (1292, 1378, 1464), (782, 868, 965, 698), (84, 80))):
    _cuatro(_n, _lam, 1536, _xs, _ys, _caja)
# la lámina de la marinería va por filas: sur, norte, este y oeste, de tres en tres
for _n, _y in (("marino_nv", 218), ("oficial_nv", 336), ("centinela", 452), ("mecanico", 566),
               ("cocina_nv", 681), ("enfermera_nv", 795)):
    _sueltas(_n, "nv_marines", 1536, {"abajo": (419, 456, 492, _y), "arriba": (541, 577, 614, _y),
                                      "derecha": (662, 704, 747, _y), "izquierda": (793, 836, 878, _y)},
             (34, 68))
ALTO.update({"jonathan": 29, "drake": 31, "shepherd": 29, "mekao": 24, "jessica": 28, "kobato": 28,
             "shinpachi": 27, "billy": 29, "marley": 29, "marley2": 26, "marino_nv": 26, "oficial_nv": 27,
             "centinela": 27, "mecanico": 27, "cocina_nv": 27, "enfermera_nv": 26})


# ---- Praderas del Anillo: fotogramas de caminar recortados de las láminas del usuario ----
for _n, _xs, _ys, _caja in (("foxy", (537, 621, 706), (317, 407, 489, 236), (66, 76)),
                            ("porche", (1303, 1384, 1466), (317, 407, 489, 236), (58, 76)),
                            ):
    _cuatro(_n, "lr_foxy", 1536, _xs, _ys, _caja)
for _n, _xs, _caja in (("hamburg", (172, 297, 424), (104, 83)), ("pickles", (684, 810, 938), (112, 83)),
                       ("bigpan", (1191, 1314, 1440), (100, 83))):
    _cuatro(_n, "lr_groggy", 1536, _xs, (779, 868, 959, 688), _caja)
_cuatro("chiqi", "lr_chiqi", 1536, (358, 492, 631), (655, 735, 815, 578), (74, 74))
for _n, _xs, _ys, _caja in (("tonjit", (227, 293, 445), (378, 499, 458, 417), (32, 40)),
                            ("shelly", (724, 793, 947), (377, 498, 457, 416), (48, 40)),
                            ("perrolargo", (1237, 1306, 1467), (376, 498, 459, 416), (56, 40)),
                            ("gatolargo", (223, 295, 450), (790, 932, 886, 842), (60, 46)),
                            ("ciervolargo", (720, 787, 937), (789, 934, 886, 840), (50, 50))):
    _cuatro(_n, "lr_fauna", 1536, _xs, _ys, _caja)
# la hoja de la tripulación trae dos pasos por dirección, en columnas (frente, espalda, izda., dcha.)
for _n, _xs, _y1, _y2, _caja in (("capote", (41, 100, 159, 229), 184, 245, (60, 56)),
                                 ("itomimizu", (1062, 1122, 1183, 1245), 184, 246, (36, 56)),
                                 ("gina", (553, 616, 677, 742), 404, 463, (44, 56)),
                                 ("rokuroshi", (1063, 1125, 1191, 1253), 614, 669, (42, 52))):
    _sueltas(_n, "lr_tripulacion", 1536, {"abajo|": (_xs[0], _y1, _y1, _y2), "arriba|": (_xs[1], _y1, _y1, _y2),
                                          "izquierda|": (_xs[2], _y1, _y1, _y2),
                                          "derecha|": (_xs[3], _y1, _y1, _y2)}, _caja)
ALTO.update({"capote": 30, "itomimizu": 30, "gina": 30, "rokuroshi": 30})
ALTO.update({"foxy": 30, "porche": 30, "hamburg": 31, "pickles": 31, "bigpan": 31, "chiqi": 29, "tonjit": 30,
             "shelly": 30, "perrolargo": 29, "gatolargo": 29, "ciervolargo": 31})

# ---- Isla Duermevela: recortados de la lámina de personajes del usuario ----
_cuatro("tatsu", "od_personajes", 1536, (470, 537, 606), (226, 281, 337, 171), (44, 49))
# hinchado, la vista del vientre es la de frente (los rótulos de la hoja van cambiados)
_cuatro("tatsu_g", "od_personajes", 1536, (472, 542, 610), (431, 544, 601, 489), (56, 54))
_sueltas("drim", "od_personajes", 1536, {"abajo": (241, 241, 241, 753), "arriba": (307, 307, 307, 753),
                                         "izquierda": (369, 369, 369, 753), "derecha": (432, 432, 432, 753)},
         (50, 66))
# los vecinos tienen una vista por postura: se quedan quietos; lo que falta, en espejo
for _n, _v in (("lira", {"abajo": 199, "arriba": 165, "izquierda": 199, "derecha": 231}),
               ("maro", {"abajo": 369, "arriba": 369, "derecha": 402}),
               ("tejedora", {"abajo": 611, "arriba": 611, "izquierda": 645, "derecha": 713}),
               ("selo", {"abajo": 950, "arriba": 883, "derecha": 849})):
    _sueltas(_n, "od_personajes", 1536, {d: (x, x, x, 948) for d, x in _v.items()}, (33, 48))
ALTO.update({"tatsu": 27, "tatsu_g": 31, "drim": 26, "lira": 26, "maro": 30, "tejedora": 27, "selo": 23})


# ---- Cala del Temporal: Kibagaeru, sus piratas, el cangrejo de Foxy y Kuzan ----
for _n, _xs, _caja in (("kiba", (181, 312, 440), (96, 80)), ("pira", (697, 826, 953), (80, 80)),
                       ("pirb", (1207, 1338, 1465), (80, 80))):
    _cuatro(_n, "rf_personajes", 1536, _xs, (297, 380, 463, 214), _caja)
for _n, _xs, _caja in (("muja", (188, 312, 437), (80, 80)), ("mujb", (697, 826, 953), (80, 80)),
                       ("cangrejo", (1207, 1338, 1465), (112, 80))):
    _cuatro(_n, "rf_personajes", 1536, _xs, (741, 828, 912, 657), _caja)
_cuatro("kuzan", "kz_personaje", 1536, (1141, 1273, 1409), (438, 555, 670, 327), (80, 104))
ALTO.update({"kiba": 32, "pira": 28, "pirb": 29, "muja": 27, "mujb": 27, "cangrejo": 30, "kuzan": 33})

# ---- Water Seven: los de la lámina de combatientes (una fila por personaje) y los tres del tren ----
for _n, _y in (("franky", 226), ("paulie", 330), ("lucci", 432), ("lucci_leo", 530), ("kaku", 627),
               ("kalifa", 726), ("blueno", 826), ("wanze", 941)):
    _sueltas(_n, "w7_andar", 1536, {"abajo": (299, 407, 513, _y), "arriba": (623, 731, 838, _y),
                                    "izquierda": (944, 1047, 1155, _y), "derecha": (1262, 1370, 1478, _y)}, (98, 94))
for _n, _xs in (("nero", (186, 307, 427)), ("tbone", (690, 820, 946)), ("jerry", (1210, 1333, 1455))):
    _sueltas(_n, "w7_tren", 1536, {"abajo": (*_xs, 382), "arriba": (*_xs, 563), "izquierda": (*_xs, 738),
                                   "derecha": (*_xs, 908)}, (112, 164))
TOLERANCIA_EXTRA.update({"wanze": 8})                        # gorro blanco sobre crema
# Zambai, Kiwi, Mozu (lámina de la familia) e Iceburg: pasos pequeños, casi siempre de frente
for _n, _y in (("zambai", (440, 498, 527)), ("kiwi", (588, 647, 675)), ("mozu", (735, 797, 827))):
    _xs = (298, 331, 362)
    _sueltas(_n, "w7_familia", 1536, {"abajo": (*_xs, _y[0]), "arriba": (*_xs, _y[0]),
                                      "izquierda": (*_xs, _y[1]), "derecha": (*_xs, _y[2])}, (30, 30))
_xs = (525, 575, 627)
_sueltas("iceburg", "w7_ciudad", 1536, {"abajo": (*_xs, 483), "arriba": (*_xs, 483), "izquierda": (*_xs, 515),
                                        "derecha": (*_xs, 548)}, (30, 31))
ALTO.update({"zambai": 30, "kiwi": 27, "mozu": 27, "iceburg": 30})
ALTO.update({"franky": 30, "paulie": 28, "lucci": 29, "lucci_leo": 30, "kaku": 28, "kalifa": 28, "blueno": 31,
             "wanze": 28, "nero": 28, "tbone": 32, "jerry": 31})


# ---- Enies Lobby: Jabra, Kumadori, Fukurou, Spandam, Lucci de negro y el elefante del sable ----
_sueltas("jabra", "el_agentes", 1536, {"abajo": (543, 612, 678, 638), "derecha": (543, 612, 678, 681),
                                       "arriba": (543, 612, 678, 722), "izquierda": (543, 612, 678, 765)}, (46, 42))
for _n, _f in (("kumadori", (198, 258, 318, 380)), ("fukurou", (495, 556, 617, 676)),
               ("spandam", (793, 857, 916, 971))):
    _sueltas(_n, "el_cp9", 1536, {d: (753, 829, 903, y) for d, y in
                                  zip(("abajo", "izquierda", "derecha", "arriba"), _f)}, (62, 60))
_sueltas("lucci_neg", "el_lucci", 1774, {"abajo": (255, 336, 424, 190), "arriba": (533, 618, 700, 190),
                                         "izquierda": (808, 885, 965, 190), "derecha": (1080, 1165, 1248, 190)},
         (80, 148))
_sueltas("funkfreed", "el_funk", 1774, {"abajo": (333, 453, 573, 547), "arriba": (710, 830, 955, 547),
                                        "izquierda": (1065, 1215, 1360, 547), "derecha": (1468, 1585, 1705, 547)},
         (134, 138))
ALTO.update({"jabra": 29, "kumadori": 30, "fukurou": 28, "spandam": 29, "lucci_neg": 29, "funkfreed": 30})
# Post-Enies Lobby: la Marina de visita (cuatro direcciones, tal cual la lámina)
for _n, _xs in (("garp_v", (97, 145, 192)), ("koby_v", (530, 561, 592)), ("helmeppo_v", (860, 894, 929)),
                ("bogard", (1239, 1276, 1313))):
    _cuatro(_n, "pe_marina", 1536, _xs, (483, 546, 609, 426), (48 if _n == "garp_v" else 36, 56))
    SOMBRA_AZUL.discard(_n)                        # llevan pantalón azul marino
ALTO.update({"garp_v": 31, "koby_v": 27, "helmeppo_v": 28, "bogard": 30})

# ---- la isla helada (Ice Hunter): la familia Accino y los del Fénix, de sus láminas
for _n, _xs, _w in (("accino", (220, 279, 337), 60), ("campacino", (411, 460, 507), 46), ("brindo", (573, 621, 668), 46),
                    ("arbell", (735, 782, 830), 46), ("salchow", (905, 953, 1001), 46), ("hockera", (1075, 1123, 1171), 46)):
    _cuatro(_n, "ih_familia", 1536, _xs, (285, 348, 412, 220), (_w, 60))
    SOMBRA_AZUL.discard(_n)                        # ropa azul o morada: que no la borre
_sueltas("lil", "ih_familia", 1536, {"abajo": (137, 188, 240, 946), "arriba": (312, 360, 414, 946),
                                     "izquierda": (480, 531, 582, 946), "derecha": (657, 710, 765, 946)}, (48, 80))
for _n, _xs in (("puzzle", (117, 151, 185)), ("jiro", (229, 259, 288)), ("fenix_a", (327, 355, 381)),
                ("fenix_b", (425, 425, 457)), ("fenix_c", (507, 507, 545)), ("fenix_d", (592, 592, 627)),
                ("cazador_a", (678, 704, 729)), ("cazador_b", (767, 792, 816)), ("cazador_c", (853, 879, 905)),
                ("domo", (942, 968, 996))):
    _cuatro(_n, "ih_fenix", 1536, _xs, (687, 574, 629, 517), (25 if _n.startswith("cazador") else 27 if _n == "domo" else 30, 52))
    SOMBRA_AZUL.discard(_n)
ALTO.update({"accino": 31, "campacino": 28, "brindo": 28, "arbell": 28, "salchow": 29, "hockera": 29, "lil": 23,
             "puzzle": 29, "jiro": 23, "fenix_a": 30, "fenix_b": 28, "fenix_c": 28, "fenix_d": 28, "cazador_a": 29,
             "cazador_b": 29, "cazador_c": 30, "domo": 19})

# ---- el barco fantasma (Thriller Bark): de sus láminas ----
# Brook y Lola: tres columnas y cuatro filas (arriba, izquierda, derecha, abajo)
_cuatro("brook", "tb_brook", 1536, (450, 532, 614), (394, 486, 580, 296), (64, 92))
_cuatro("lola", "tb_brook", 1536, (800, 882, 963), (393, 485, 575, 300), (78, 84))
for _n, _y in (("moria", 232), ("perona", 456), ("absalom", 680), ("hogback", 904)):
    _sueltas(_n, "tb_moria", 1536, {"derecha": (635, 693, 750, _y), "izquierda": (822, 878, 934, _y),
                                    "abajo": (1001, 1057, 1114, _y), "arriba": (1186, 1241, 1297, _y)}, (56, 92))
    SOMBRA_AZUL.discard(_n)                        # ropa morada: que no la borre
# estos tienen los pasos en dos filas de dos: paso, quieto, paso
for _n, _a, _b in (("oars", 232, 306), ("ryuma", 387, 460), ("kuma", 545, 618)):
    DS[_n] = ("tb_oars", None, {d: [(_de(1536, (x2,))[0], _de(1536, (_a,))[0]), (_de(1536, (x1,))[0], _de(1536, (_a,))[0]),
                                    (_de(1536, (x1,))[0], _de(1536, (_b,))[0])]
                                for d, x1, x2 in (("abajo", 320, 380), ("arriba", 449, 506), ("izquierda", 566, 626),
                                                  ("derecha", 678, 733))}, _de(1536, (58, 72)))
# los zombis, del bestiario (filas: arriba, izquierda, derecha, abajo)
for _n, _xs, _f in (("cindry", (273, 312, 348), (183, 257, 295, 219)), ("jigoro", (661, 697, 733), (183, 257, 295, 219)),
                    ("john_z", (660, 697, 734), (642, 715, 752, 679)), ("general_z", (1045, 1082, 1120), (642, 715, 752, 679))):
    _cuatro(_n, "tb_zombis", 1536, _xs, _f, (34, 35))
    SOMBRA_AZUL.discard(_n)
_cuatro("cerbero", "tb_zombis", 1536, (1045, 1083, 1120), (415, 495, 531, 455), (38, 38))
_cuatro("soldado_z", "tb_zombis", 1536, (1435, 1472, 1507), (647, 722, 760, 685), (34, 36))
SOMBRA_AZUL.discard("cerbero")
SOMBRA_AZUL.discard("soldado_z")
# los que no andan: la misma estampa mirando a donde mire
for _n, _x, _y, _caja in (("risky_1", 595, 752, (56, 104)), ("risky_2", 746, 752, (56, 104))):
    _sueltas(_n, "tb_brook", 1536, {d: (_x, _x, _x, _y) for d in FILAS_DS}, _caja)
    SOMBRA_AZUL.discard(_n)
ALTO.update({"brook": 31, "lola": 28, "moria": 32, "perona": 29, "absalom": 31, "hogback": 27, "oars": 32,
             "ryuma": 29, "kuma": 32, "cindry": 25, "jigoro": 26, "john_z": 28, "general_z": 28,
             "risky_1": 29, "risky_2": 29, "cerbero": 26, "soldado_z": 26})


# ---- el balneario (Spa Island): de su lámina (abajo, arriba, izquierda, derecha en columnas)
for _n, _y, _ab, _ar, _iz, _de_ in (
        ("doran", 275, (198, 228, 261), (305, 334, 363), (403, 435, 466), (512, 546, 579)),
        ("sayo", 387, (198, 228, 261), (305, 334, 363), (403, 435, 466), (512, 546, 579)),
        ("rina", 492, (198, 228, 261), (305, 334, 363), (403, 435, 466), (512, 546, 579)),
        ("nukky", 600, (198, 228, 261), (305, 334, 363), (403, 435, 466), (403, 435, 466)),
        ("emp_a", 520, (1003, 1033, 1063), (1100, 1128, 1154), (1192, 1219, 1248), (1289, 1321, 1349)),
        ("emp_b", 623, (1004, 1033, 1063), (1101, 1128, 1156), (1192, 1221, 1248), (1289, 1321, 1349))):
    _sueltas(_n, "sp_personajes", 1536, {"abajo": (*_ab, _y), "arriba": (*_ar, _y), "izquierda": (*_iz, _y),
                                         "derecha": (*_de_, _y)}, (32, 56) if _n != "nukky" else (34, 40))
    SOMBRA_AZUL.discard(_n)
ALTO.update({"doran": 30, "sayo": 28, "rina": 22, "nukky": 20, "emp_a": 28, "emp_b": 28})

# ---- el archipiélago de las pompas (láminas 03 a 06 de su paquete) ----
def _sb(nombre, lamina, por_dir, caja, alto):
    _sueltas(nombre, lamina, 1536, por_dir, caja)
    SOMBRA_AZUL.discard(nombre)
    ALTO[nombre] = alto


# 03: tres pasos por fila (abajo, arriba, izquierda, derecha)
for _n, _xs, _ys, _caja, _alto in (("hatchan", (348, 421, 493), (128, 184, 243, 299), (64, 53), 28),
                                   ("camie", (850, 927, 1004), (126, 185, 242, 298), (58, 56), 24),
                                   ("duval", (390, 447, 504), (484, 529, 573, 619), (48, 43), 30),
                                   ("motobaro", (354, 410, 470), (706, 748, 791, 838), (64, 44), 26),
                                   ("rayleigh", (1121, 1172, 1228), (708, 747, 791, 837), (44, 43), 30)):
    _sb(_n, "sb_aliados", {d: (*_xs, y) for d, y in zip(("abajo", "arriba", "izquierda", "derecha"), _ys)},
        _caja, _alto)
# los que solo tienen una pose
for _n, _x, _y, _caja, _alto in (("pappag", 1127, 354, (84, 76), 20), ("shakky", 1381, 362, (46, 72), 30)):
    _sb(_n, "sb_aliados", {d: (_x, _x, _x, _y) for d in FILAS_DS}, _caja, _alto)
# 04: una columna por dirección (abajo, arriba, izquierda, derecha)
for _n, _xs, _ys, _caja, _alto in (("law", (87, 153, 221, 286), (330, 411, 494), (64, 76), 31),
                                   ("kid", (374, 446, 522, 600), (314, 383, 450), (66, 66), 31),
                                   ("killer", (685, 754, 830, 895), (329, 413, 498), (66, 76), 31),
                                   ("bonney", (989, 1059, 1129, 1204), (306, 361, 306), (46, 58), 28),
                                   ("bepo", (1287, 1352, 1422, 1494), (329, 413, 498), (60, 76), 30)):
    _sb(_n, "sb_novas_a", {d + "|": (x, _ys[1], _ys[0], _ys[2]) for d, x in zip(("abajo", "arriba", "izquierda",
                                                                                 "derecha"), _xs)}, _caja, _alto)
# 05: izquierda, abajo, derecha, arriba
for _n, _xs, _alto in (("hawkins", (79, 132, 185, 236), 31), ("x_drake", (462, 510, 558, 611), 31),
                       ("urouge", (839, 893, 947, 998), 31), ("apoo", (1226, 1273, 1320, 1367), 32)):
    _sb(_n, "sb_novas_b", {d + "|": (x, 480, 429, 531) for d, x in zip(("izquierda", "abajo", "derecha", "arriba"),
                                                                       _xs)}, (54, 53), _alto)
# 06: tres pasos por fila (abajo, derecha, arriba, izquierda)
for _n, _xs, _caja, _alto in (("bege", (120, 195, 267), (64, 70), 30), ("kizaru", (430, 502, 577), (68, 70), 34),
                              ("sentomaru", (725, 797, 870), (72, 70), 31),
                              ("pacifista", (1017, 1095, 1172), (72, 72), 34)):
    _sb(_n, "sb_marina", {d: (*_xs, y) for d, y in zip(("abajo", "derecha", "arriba", "izquierda"),
                                                       (180, 252, 325, 400))}, _caja, _alto)
# y los de una pose por dirección (abajo, derecha, arriba, izquierda)
for _n, _xs, _y, _caja, _alto in (("charlos", (57, 134, 211, 287), 739, (68, 82), 30),
                                  ("rosward", (388, 466, 539, 612), 739, (68, 82), 31),
                                  ("shalria", (715, 790, 864, 937), 739, (60, 82), 30),
                                  ("disco", (58, 134, 208, 285), 921, (78, 94), 30),
                                  ("marinero_sb", (392, 470, 544, 614), 922, (60, 88), 29),
                                  ("cazador", (713, 787, 865, 942), 920, (58, 86), 30)):
    _sb(_n, "sb_marina", {d: (x, x, x, _y) for d, x in zip(("abajo", "derecha", "arriba", "izquierda"), _xs)},
        _caja, _alto)


def limpiar(img):
    """Se queda con el dibujo principal (quita restos de rayas de la cuadrícula)."""
    a = np.array(img)
    m = a[..., 3] > 0
    etiq, _ = L._componentes(L._dilatar(m, 1))
    n = int(etiq.max())
    if n > 1:
        mayor = max(range(1, n + 1), key=lambda i: int((m & (etiq == i)).sum()))
        a[etiq != mayor, 3] = 0
    img = Image.fromarray(a)
    return img.crop(img.getbbox())


SOMBRA_OSCURA = {"kaya", "merry"}
TOLERANCIA = {"pirata_d": 22, "zeff": 15, "nako": 16, "nezumi": 16, "aldeana_b": 18, "pudding": 18}       # pañuelo gris claro y gorro blanco sobre fondo crema


def sin_sombra_azul(img):
    """Quita la sombra azulada que las láminas pintan bajo los pies."""
    a = np.array(img).astype(int)
    r, b = a[..., 0], a[..., 2]
    lum = a[..., :3].mean(axis=2)
    sombra = (a[..., 3] > 0) & (b >= r + 14) & (lum > 45) & (lum < 215)
    sombra[: int(a.shape[0] * 0.86)] = False
    a[sombra, 3] = 0
    out = Image.fromarray(a.astype(np.uint8), "RGBA")
    return out.crop(out.getbbox())


def npc_ds(nombre):
    lam_n, cols, filas, (w, h) = DS[nombre]
    lam = Image.open(os.path.join(LAMINAS, lam_n + ".webp")).convert("RGB")
    k = lam.width / 1400
    out = {}
    if isinstance(filas, dict):                     # casillas dadas una a una
        tiras = list(filas.items())
    elif nombre in GIRADA:
        tiras = [(d, [(x, y) for y in filas]) for d, x in zip(FILAS_DS, cols)]
    else:
        tiras = [(d, [(x, y) for x in cols]) for d, y in zip(FILAS_DS, filas)]
    for d, casillas in tiras:
        if casillas[0][1] is None:                  # se hace con la otra cara en espejo
            continue
        f = []
        for x, y in casillas:
            caja = (round((x - w / 2) * k), round((y - h / 2) * k), round((x + w / 2) * k), round((y + h / 2) * k))
            f.append(limpiar(L.recortar(lam, caja, None, tolerancia=TOLERANCIA.get(nombre, TOLERANCIA_EXTRA.get(nombre, 30)), desde_borde=True, huecos=False)))
        area = [int((np.array(i)[..., 3] > 0).sum()) for i in f]
        f = [f[1] if a < 0.8 * area[1] else i for i, a in zip(f, area)]     # casilla mal separada del fondo
        if nombre in SOMBRA_OSCURA:                 # la lámina pinta una sombra azul bajo los pies
            f = [i.crop((0, 0, i.width, round(i.height * 0.93))) for i in f]
        if nombre in globals().get("SOMBRA_AZUL", ()):
            f = [sin_sombra_azul(i) for i in f]
        out[d] = [f[1], f[0], f[2]]          # quieto, paso, paso
    if "izquierda" not in out:
        out["izquierda"] = [i.transpose(Image.FLIP_LEFT_RIGHT) for i in out["derecha"]]
    return out


def npc(nombre):
    lam_n, (y0, y1), xs, n, (q, p1, p2) = NPC[nombre]
    lam = Image.open(os.path.join(REF, lam_n + ".webp")).convert("RGB")
    out = {}
    for d, (x0, x1) in xs.items():
        f = [L.recortar(lam, c, None, tolerancia=26, desde_borde=True, huecos=False)
             for c in L.celdas(lam, (x0, y0, x1, y1), n)]
        out[d] = [f[q], f[p1], f[p2]]
    return out


# especie de cada forma de Luffy -> muñeco que lleva el jugador
ESPECIE_A_MUNECO = {"BULBASAUR": "SPRITE_HERO", "IVYSAUR": "SPRITE_HEROINE", "VENUSAUR": "SPRITE_RHERO",
                    "CHARMANDER": "SPRITE_RHEROINE", "CHARMELEON": "SPRITE_PL_GIRL01C"}


def muneco_segun_la_forma(destino):
    """El muñeco del mapa cambia con la forma que tenga Luffy en la banda."""
    ruta = os.path.join(destino, "src", "player_avatar.c")
    with open(ruta) as f:
        c = f.read()
    firma = "u32 PlayerAvatar_GetSpriteByStateAndGender(s32 state, u32 gender) {\n    if (gender == PLAYER_GENDER_MALE) {\n"
    assert c.count(firma) == 1
    funcion = ("static u32 OnePiece_MunecoDeLuffy(void) {\n"
               "    Party *party = SaveArray_Party_Get(SaveData_Get());\n"
               "    u16 *traje = Save_VarsFlags_GetVarAddr(Save_VarsFlags_Get(SaveData_Get()), VAR_UNK_4160);\n"
               "    int i, n = Party_GetCount(party);\n"
               "    Bag *mochila = Save_Bag_Get(SaveData_Get());\n"
               "    // las partidas ya empezadas también tienen el BAÚL\n"
               "    if (n > 0 && !Bag_HasItem(mochila, ITEM_AZURE_FLUTE, 1, HEAP_ID_DEFAULT)) {\n"
               "        Bag_AddItem(mochila, ITEM_AZURE_FLUTE, 1, HEAP_ID_DEFAULT);\n    }\n"
               "    if (*traje == 1) { // el BAÚL: invierno y desierto (vestuario.py)\n"
               "        return SPRITE_PL_BOY01C;\n    }\n"
               "    if (*traje == 2) {\n        return SPRITE_HERO_2;\n    }\n"
               "    if (*traje == 3) {\n        return SPRITE_HEROINE_2;\n    }\n"
               "    for (i = 0; i < n; i++) {\n"
               "        switch (GetMonData(Party_GetMonByIndex(party, i), MON_DATA_SPECIES, NULL)) {\n"
               + "".join("        case SPECIES_%s:\n            return %s;\n" % p for p in ESPECIE_A_MUNECO.items())
               + "        }\n    }\n    return SPRITE_HERO;\n}\n\n")
    c = c.replace(firma, funcion + firma +
                  "        // One-Piecemon: en barca y bici aparte, el jugador es Luffy en su forma actual\n"
                  "        if (state != PLAYER_STATE_CYCLING && state != PLAYER_STATE_SURFING) {\n"
                  "            return OnePiece_MunecoDeLuffy();\n        }\n")
    c = c.replace('#include "overlay_00_thumb.h"\n', '#include "constants/items.h"\n#include "constants/species.h"\n'
                  '#include "bag.h"\n#include "overlay_00_thumb.h"\n'
                  '#include "party.h"\n#include "pokemon.h"\n#include "save.h"\n#include "save_vars_flags.h"\n'
                  '#include "constants/vars.h"\n')
    with open(ruta, "w") as f:
        f.write(c)
    # al volver de un combate el mapa reutiliza el muñeco: se le pone el de ahora antes de dibujarlo
    ruta = os.path.join(destino, "src", "field", "fieldmap.c")
    with open(ruta) as f:
        c = f.read()
    antes = "    ov01_022057DC(fieldSystem->mapObjectManager);\n"
    assert c.count(antes) == 1
    c = c.replace(antes, "    MapObject_SetSpriteID(PlayerAvatar_GetMapObject(fieldSystem->playerAvatar),\n"
                         "        PlayerAvatar_GetSpriteByStateAndGender(PlayerAvatar_GetState(fieldSystem->playerAvatar),\n"
                         "            PlayerAvatar_GetGender(fieldSystem->playerAvatar)));\n" + antes)
    with open(ruta, "w") as f:
        f.write(c)
    print("player_avatar.c: el muñeco cambia con la forma de Luffy")


# ---- Little Garden: los gigantes y los dinosaurios usan los muñecos grandes (64x64) del juego ----
def _lg(v):
    return tuple(round(n * 1400 / 1536) for n in v)


DS["dorry"] = ("lg_gigantes", _lg((520, 611, 701)), _lg((519, 607, 693, 431)), _lg((86, 82)))
DS["brogy"] = ("lg_gigantes", _lg((1293, 1385, 1476)), _lg((519, 607, 693, 431)), _lg((86, 82)))
for _n, _y, _h in (("trex", (116, 189, 226, 153), 36), ("tricera", (273, 345, 382, 309), 36), ("sauro", (430, 505, 540, 468), 38),
                   ("ptero", (590, 652, 684, 620), 30), ("smilodon", (727, 797, 830, 762), 34), ("pez", (873, 947, 983, 910), 36)):
    DS[_n] = ("lg_fauna", _lg((718, 828, 940)), _lg(_y), _lg((100, _h)))
DS["mr3"] = ("lg_agentes", _lg((408, 487, 566)), _lg((318, 408, 494, 228)), _lg((72, 80)))
DS["goldenweek"] = ("lg_agentes", _lg((652, 737, 822)), _lg((322, 411, 497, 236)), _lg((76, 74)))

# muñeco grande: nombre -> (carpeta de follower_pokemon que se sobrescribe, alto en píxeles)
GRANDES = {"dorry": ("groudon", 54), "brogy": ("kyogre", 52), "trex": ("rayquaza", 46), "tricera": ("lugia", 40),
           "sauro": ("ho_oh", 56), "pez": ("dialga", 44), "ptero": ("palkia", 34), "smilodon": ("regigigas", 34)}
# los que no traen un muñeco estático de su tamaño toman el de un legendario que aquí no sale
REDIRIGIR = {"SPRITE_FOLLOWER_MON_STATIC_ARTICUNO": "LUGIA", "SPRITE_FOLLOWER_MON_STATIC_ZAPDOS": "HO_OH",
             "SPRITE_FOLLOWER_MON_STATIC_MOLTRES": "DIALGA", "SPRITE_FOLLOWER_MON_STATIC_LATIAS": "PALKIA",
             "SPRITE_FOLLOWER_MON_STATIC_LATIOS": "REGIGIGAS"}


SUSTITUYE.update({"mr3": "npc/elevator_guy.png", "goldenweek": "npc/kimono_girl.png"})
ALTO.update({"mr3": 28, "goldenweek": 23})

# ---- Isla de Drum ----
DS["chopper"] = ("dr_chopper", _wp((110, 186, 264)), _wp((678, 793, 913, 567)), _wp((74, 92)))
for _n, _x in (("lapahn", (542, 595, 645)), ("bear", (759, 810, 862)), ("walkie", (974, 1027, 1081)),
               ("reno", (1191, 1242, 1292)), ("cabra", (1405, 1455, 1502))):
    DS[_n] = ("dr_fauna", _wp(_x), _wp((801, 868, 936, 734)), _wp((50, 64)))
SUSTITUYE.update({"chopper": "npc/camper.png", "lapahn": "npc/pikachu_npc.png", "bear": "npc/red.png",
                  "walkie": "npc/reds_mom.png", "reno": "npc/rocket_grunt_f.png", "cabra": "npc/sailor.png",
                  "kureha": "npc/nurse_joy.png", "hiriluk": "npc/delivery_guy.png", "maria": "npc/teala.png",
                  "isshi": "npc/medium2.png", "dalton": "npc/fisherman.png", "wapol": "npc/pokefan_f.png",
                  "chess": "npc/psychic.png", "kuromarimo": "npc/mystery_gift_deliveryman.png",
                  "soldado_dr": "npc/frontier_booth_attendant.png",
                  "aldeano_dr": "npc/frontier_multi_attendant.png", "aldeano_dr2": "npc/kid_with_nds.png",
                  "aldeana_dr": "npc/parasol_lady.png", "aldeana_dr2": "npc/picnicker.png",
                  "nino_dr": "npc/cashier_m.png", "nina_dr": "npc/radio_tower_attendant.png"})
ALTO.update({"chopper": 23, "lapahn": 30, "bear": 30, "walkie": 27, "reno": 28, "cabra": 24})


# ---- Alabasta ----
# Las personas salen de recetas.py; los animales, de sus láminas (casillas a 1400 de ancho).
DS["lassoo"] = ("al_mr4", (445, 501, 559), (756, 810, 866, 705), (52, 48))
ALTO.update({"chopper_al": 23, "lassoo": 21, "dugong": 27, "camello": 31, "pato": 27, "bananawani": 30,
             "sandora": 31, "warusagi": 28})
# Los animales de casillas diminutas salen de su dibujo de combate, que es grande y claro.
DE_COMBATE = {"chopper_al": None, "dugong": "dugong", "camello": "camello", "pato": "pato",
              "bananawani": "bananawani", "sandora": "sandora", "warusagi": "warusagi"}


# medido sobre cada lámina, de la coronilla (o el sombrero) a la barbilla
CABEZA.update({
    "wyper": 0.41, "kamakiri": 0.34, "braham": 0.35, "genbo": 0.30, "raki": 0.40, "ganfall": 0.44, "kalgara": 0.52, "conis": 0.52,
    "pagaya": 0.50, "jonathan": 0.38, "drake": 0.33, "shepherd": 0.38, "jessica": 0.46, "kobato": 0.41, "shinpachi": 0.34, "billy": 0.40,
    "marley": 0.29, "marley2": 0.33, "tonjit": 0.41, "gina": 0.60, "rokuroshi": 0.56, "maro": 0.55, "kuzan": 0.33, "franky": 0.52,
    "lucci_leo": 0.48, "kalifa": 0.54, "blueno": 0.57, "nero": 0.37, "tbone": 0.27, "jerry": 0.23, "zambai": 0.50, "kiwi": 0.60,
    "mozu": 0.60, "jabra": 0.55, "lucci_neg": 0.37, "campacino": 0.38, "brindo": 0.38, "helmeppo_v": 0.42, "brook": 0.55, "lola": 0.52,
    "moria": 0.42, "perona": 0.45, "absalom": 0.34, "hogback": 0.33, "ryuma": 0.35, "cindry": 0.47, "cazador_b": 0.46, "risky_1": 0.50,
    "risky_2": 0.54, "doran": 0.43, "sayo": 0.52, "rayleigh": 0.44, "bonney": 0.57, "charlos": 0.39, "rosward": 0.40, "shalria": 0.47,
    "disco": 0.41, "apoo": 0.41, "enel": 0.56, "satori": 0.58,
})
SIN_PROPORCION.update({
    "soro", "chouchou", "momoo", "karoo", "mr13", "friday", "chopper", "chopper_al", "lapahn", "bear", "walkie", "reno",
    "cabra", "lassoo", "dugong", "camello", "pato", "bananawani", "sandora", "warusagi", "stronger", "escarabajo",
    "reptil", "southbird", "amaru", "pierre", "nola", "holy", "fuza", "su", "shelly", "perrolargo", "gatolargo",
    "ciervolargo", "tatsu", "tatsu_g", "cangrejo", "funkfreed", "domo", "cerbero", "nukky", "camie", "pappag",
    "motobaro", "hamburg", "pickles", "bigpan", "oars", "kuma", "pacifista", "sentomaru", "urouge", "fukurou", "kiba",
    "mr3", "hatchan", "duval", "accino", "yama", "kumadori"})


def _con_capa(im):
    """La capa azul del desierto sobre los hombros y el cuerpo de un muñeco de Chopper."""
    a = np.array(im).astype(float)
    y = np.arange(a.shape[0])[:, None] / a.shape[0]
    luz = a[..., :3].mean(axis=2)
    tela = (a[..., 3] > 0) & (y > 0.60) & (y < 0.82) & (luz > 40)
    tono = np.clip(luz / 120.0, 0.55, 1.35)[..., None] * np.array([112.0, 172.0, 218.0])
    a[..., :3][tela] = np.clip(tono, 0, 255)[tela]
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def npc_combate(nombre):
    """Las cuatro direcciones desde el dibujo de frente y de espalda; el paso, un bote de un píxel."""
    import combate_sprites
    if nombre == "chopper_al":                  # su dibujo grande está en la lámina de la tripulación
        lam = Image.open(os.path.join(LAMINAS, "al_tripulacion.webp")).convert("RGB")
        k = lam.width / 1400
        fr, es = (limpiar(L.recortar(lam, tuple(round(n * k) for n in c), None, tolerancia=26, desde_borde=True,
                                     huecos=False)) for c in ((932, 520, 1030, 690), (1034, 520, 1140, 690)))
    else:
        fr, es, _ = combate_sprites._piezas(DE_COMBATE[nombre], "base")
    fr, es = fr.crop(fr.getbbox()), es.crop(es.getbbox())

    def paso(im, d):
        out = Image.new("RGBA", (im.width + 4, im.height + 2), (0, 0, 0, 0))
        out.paste(im, (2 + d, 0))
        return out

    out = {d: [paso(im, 0).crop((0, 0, im.width + 4, im.height + 2)), paso(im, -1), paso(im, 1)]
           for d, im in (("abajo", fr), ("arriba", es), ("izquierda", fr),
                         ("derecha", fr.transpose(Image.FLIP_LEFT_RIGHT)))}
    if nombre == "chopper_al":                  # de lado, sus pasos de Drum con la capa puesta
        lado = npc_ds("chopper")
        for d in ("izquierda", "derecha"):
            esc = fr.height / lado[d][0].height
            out[d] = [_con_capa(i).resize((round(i.width * esc), round(i.height * esc)), Image.NEAREST)
                      for i in lado[d]]
    return out


# Ya no quedan muñecos del juego libres: estos se dan de alta como modelos nuevos (ver registrar).
NUEVOS = ["zoro_al", "nami_al", "usopp_al", "sanji_al", "chopper_al", "vivi_al", "vivi_princesa", "crocodile",
          "mr1", "doublefinger", "bonclay", "mr4", "merry", "lassoo", "pell", "chaka", "cobra", "koza", "toto",
          "terracotta", "ace_al", "capitan_al", "soldado_al", "rebelde", "rebelde_f", "mercader_al",
          "bailarina_al", "pastor_al", "guarda_al", "dugong", "camello", "pato", "bananawani", "sandora",
          "warusagi",
          # Jaya
          "bellamy", "sarquiss", "cricket", "masira", "shoujou", "teach", "burgess", "augur", "docq",
          "terry", "roshio", "spector", "jy_bruto", "jy_espada", "jy_artillero", "jy_grumete", "vecina_jy",
          "stronger", "escarabajo", "reptil", "southbird",
          # Skypiea
          "enel", "satori", "shura", "gedatsu", "ohm", "wyper", "kamakiri", "braham", "genbo", "raki", "ganfall",
          "yama", "hotori", "kotori", "noland", "kalgara", "conis", "pagaya", "amazona", "aisa", "jefe_shandia", "ejecutor",
          "ejecutora", "shandia_a", "shandia_b", "amaru", "pierre", "nola", "holy", "fuza", "su",
          # Bastión Cormorán
          "jonathan", "drake", "shepherd", "mekao", "jessica", "kobato", "shinpachi", "billy", "marley",
          "marley2", "marino_nv", "oficial_nv", "centinela", "mecanico", "cocina_nv", "enfermera_nv",
          # Praderas del Anillo
          "foxy", "porche", "hamburg", "pickles", "bigpan", "chiqi", "tonjit", "shelly", "perrolargo",
          "gatolargo", "ciervolargo",
          "capote", "itomimizu", "gina", "rokuroshi",
          # Isla Duermevela
          "tatsu", "tatsu_g", "drim", "lira", "maro", "tejedora", "selo", "kiba", "pira",
          "pirb", "muja", "mujb", "cangrejo", "kuzan",
          # Water Seven
          "franky", "paulie", "lucci", "lucci_leo", "kaku", "kalifa", "blueno", "wanze", "nero", "tbone", "jerry", "zambai", "kiwi", "mozu", "iceburg",
          # Enies Lobby
          "jabra", "kumadori", "fukurou", "spandam", "lucci_neg", "funkfreed",
          "garp_v", "koby_v", "helmeppo_v", "bogard",
          # Ice Hunter
          "accino", "campacino", "brindo", "arbell", "salchow", "hockera", "lil", "puzzle", "jiro", "fenix_a",
          "fenix_b", "fenix_c", "fenix_d", "cazador_a", "cazador_b", "cazador_c", "domo",
          # Thriller Bark
          "brook", "lola", "moria", "perona", "absalom", "hogback", "oars", "ryuma", "kuma", "cindry", "jigoro",
          "john_z", "general_z", "cerbero", "soldado_z", "risky_1", "risky_2",
          # Spa Island
          "doran", "sayo", "rina", "nukky", "emp_a", "emp_b",
          # Sabaody
          "hatchan", "camie", "pappag", "shakky", "duval", "motobaro", "rayleigh", "law", "kid", "killer", "bonney",
          "bepo", "hawkins", "x_drake", "urouge", "apoo", "bege", "kizaru", "sentomaru", "pacifista", "charlos",
          "rosward", "shalria", "disco", "marinero_sb", "cazador"]
# En Jaya, el caballo de Doc Q y los animales del bosque salen de su dibujo de combate.
DE_COMBATE.update({n: n for n in ("stronger", "escarabajo", "reptil", "southbird")})
ALTO.update({"stronger": 30, "escarabajo": 24, "reptil": 24, "southbird": 26})
# en Skypiea, los animales sin fotogramas de mapa salen de su dibujo de combate
DE_COMBATE.update({n: n for n in ("nola", "holy", "fuza")})
ALTO.update({"nola": 30, "holy": 28, "fuza": 30})
SUSTITUYE.update({n: "npc/op_%s.png" % n for n in NUEVOS})


# los barcos que navegan por el mapa: 64x64, se sacan de los modelos 3D de los puertos (naves.py)
# los que son mucho más grandes que una persona: muñeco de 64 puntos, como las criaturas grandes del juego
GIGANTES = {"hamburg": 38, "pickles": 42, "bigpan": 46, "oars": 52, "nola": 46, "amaru": 42, "fuza": 42, "kuma": 38,
            "pacifista": 38, "tatsu_g": 42, "funkfreed": 40, "moria": 38, "bananawani": 42, "sandora": 42, "urouge": 34,
            "holy": 34}
NUEVOS += arcos.MUNECOS                  # los de los paquetes 28 en adelante, con sus medidas
SUSTITUYE.update({n: "npc/op_%s.png" % n for n in arcos.MUNECOS})
for _n in arcos.MUNECOS:
    _f = arcos.FIGURAS[_n]
    ALTO[_n] = _f.get("alto", 27)
    if "gigante" in _f:
        GIGANTES[_n] = _f["gigante"]
    if "cabeza" in _f:
        CABEZA[_n] = _f["cabeza"]
    if _f.get("entero"):
        SIN_PROPORCION.add(_n)
NAVES = ["nave_marina", "nave_pesca", "nave_pirata", "nave_negra"]


def registrar(destino):
    """Añade al juego los muñecos nuevos: textura, orden dentro del archivo, número de modelo,
    número de sprite y su fila en la tabla sprite -> modelo."""
    def cambiar(ruta, hacer):
        ruta = os.path.join(destino, *ruta.split("/"))
        with open(ruta) as f:
            s = f.read()
        if "op_zoro_al" not in s and "OP_ZORO_AL" not in s:
            with open(ruta, "w") as f:
                f.write(hacer(s))

    def meson(s):
        lista = "field_sprites_textures_32_px_single_palette = [\n"
        assert lista in s
        lista64 = "field_sprites_textures_64_px_single_palette = [\n"
        assert lista64 in s
        s = s.replace(lista64, lista64 + "".join("    { 'file' : 'npc/op_%s.png', 'basename' : 'op_%s' },\n" % (n, n)
                                                 for n in NAVES + list(GIGANTES)), 1)
        return s.replace(lista, lista + "".join("    { 'file' : 'npc/op_%s.png', 'basename' : 'op_%s' },\n" % (n, n)
                                                for n in NUEVOS if n not in GIGANTES), 1)

    orden = os.path.join(destino, "files", "fielddata", "field_sprites", "field_sprites.order")
    with open(orden) as f:
        primero = len([l for l in f.read().split("\n") if l and not l.startswith("op_")])
    cambiar("files/fielddata/field_sprites/meson.build", meson)
    cambiar("files/fielddata/field_sprites/field_sprites.order",
            lambda s: s.rstrip("\n") + "".join("\nop_%s.nsbtx" % n for n in NUEVOS + NAVES) + "\n")

    def antes_del_final(s, texto):
        i = s.rindex("#endif")
        return s[:i] + texto + "\n" + s[i:]

    cambiar("include/constants/mmodel.h", lambda s: antes_del_final(s, "".join(
        "#define MMODEL_OP_%s %d\n" % (n.upper(), primero + k) for k, n in enumerate(NUEVOS + NAVES))))
    cambiar("include/constants/sprites.h", lambda s: antes_del_final(s, "".join(
        "#define SPRITE_OP_%s %d\n" % (n.upper(), 1100 + k) for k, n in enumerate(NUEVOS + NAVES))))

    def tabla(s):
        fin = "\t.short 0xFFFF, 0x0000, 0x000 | (63 << 10)"
        assert s.count(fin) == 1
        return s.replace(fin, "".join("\t.short SPRITE_OP_%s, MMODEL_OP_%s, %s\n"
                                      % (n.upper(), n.upper(), "0x208 | (20 << 10)" if n in GIGANTES else "0x000 | (0 << 10)")
                                      for n in NUEVOS)
                         + "".join("\t.short SPRITE_OP_%s, MMODEL_OP_%s, 0x208 | (20 << 10)\n" % (n.upper(), n.upper())
                                   for n in NAVES) + fin)
    cambiar("asm/overlay_01_sprite_data.s", tabla)


def grandes(destino):
    base = os.path.join(destino, "files", "fielddata", "field_sprites", "follower_pokemon")
    for nombre, (mon, alto) in GRANDES.items():
        idx, pal = hoja_nativa(npc_ds(nombre), alto, lado=64, pies=3)
        for archivo in (mon + ".png", mon + "_shiny.png"):
            guardar16(idx, pal, os.path.join(base, mon, archivo))
        print("muñeco grande %s (%s)" % (nombre, mon))
    ruta = os.path.join(destino, "asm", "overlay_01_sprite_data.s")
    lineas = open(ruta).read().split("\n")
    modelo = next(l for l in lineas if l.startswith("\t.short SPRITE_FOLLOWER_MON_KYOGRE,"))
    for i, l in enumerate(lineas):
        for sprite, mon in REDIRIGIR.items():
            if l.startswith("\t.short %s," % sprite):
                lineas[i] = modelo.replace("SPRITE_FOLLOWER_MON_KYOGRE", sprite).replace("MMODEL_FOLLOWER_MON_KYOGRE",
                                                                                         "MMODEL_FOLLOWER_MON_" + mon)
    open(ruta, "w").write("\n".join(lineas))


def main(destino):
    registrar(destino)
    grandes(destino)
    carpeta = os.path.join(destino, "files", "fielddata", "field_sprites", "player")
    os.makedirs(carpeta, exist_ok=True)
    for forma, archivo in FORMAS_MAPA.items():
        idx, pal = muneco_hgss.montar_luffy(destino, forma)
        guardar16(idx, pal, os.path.join(carpeta, archivo))
        print("%s (Luffy %s)" % (archivo, forma))
    idx, pal = hoja_nativa(arcos.pasos("luffy_32"), ALTO["luffy"], nombre="luffy_32")      # el traje del Nuevo Mundo
    guardar16(np.vstack([idx] * (1024 // len(idx))), pal, os.path.join(carpeta, "dp_player_f.png"))
    # al guardar la partida sale un muñeco aparte: que sea Luffy también
    idx, pal = muneco_hgss.montar_luffy(destino, "base")
    guardar16(idx[4 * 32:6 * 32], pal, os.path.join(carpeta, "player_m_save.png"))
    muneco_segun_la_forma(destino)
    base = os.path.join(destino, "files", "fielddata", "field_sprites")

    def uno(par):
        nombre, archivo = par
        os.makedirs(os.path.dirname(os.path.join(base, archivo)), exist_ok=True)
        hecho = muneco_hgss.montar(destino, nombre)
        if hecho:
            idx, pal = hecho
        else:                                   # los animales: como estaban, desde su lámina
            figuras = (arcos.pasos(nombre) if nombre in arcos.FIGURAS else npc_combate(nombre) if nombre in DE_COMBATE else
                       npc_ds(nombre) if nombre in DS else npc(nombre))
            idx, pal = (hoja_nativa(figuras, GIGANTES[nombre], lado=64, pies=3) if nombre in GIGANTES else
                        hoja_nativa(figuras, ALTO[nombre], nombre=nombre))
        return idx, pal, os.path.join(base, archivo)

    # primero se calculan todos y después se guardan: los cuerpos salen de los muñecos del juego,
    # que están en los mismos archivos que se cambian
    for idx, pal, ruta in paralelo.mapa(uno, SUSTITUYE.items()):
        guardar16(idx, pal, ruta)


if __name__ == "__main__":
    main(sys.argv[1])
