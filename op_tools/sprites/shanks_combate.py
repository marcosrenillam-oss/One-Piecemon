#!/usr/bin/env python3
"""SHANKS en combate, sus 4 formas, a partir de la lámina del usuario
(op_tools/sprites/referencias/shanks_combate_formas.webp, "Sprites de combate":
frente arriba y espalda abajo de cada columna Base / Haki / Haki Avanzado / Emperador).

Por forma genera en graphics/pokemon/onepiece/shanks[_forma]/:
  anim_front.png  64x128  frente (2 fotogramas: quieto y respirando)
  back.png        64x64   espalda
  icon.png        32x64   icono del equipo (2 fotogramas): su muñeco del mapa de frente
  normal.pal, shiny.pal
Se conserva el aura roja de Haki (los rayos que lo rodean); se quitan el fondo crema,
la rejilla y la plataforma lila de debajo de los pies.
"""
import os, sys, re
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import desde_lamina as L
import retoque_combate as R
import luffy_combate_usuario as LC

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
LAMINA = os.path.join(RAIZ, "op_tools/sprites/referencias/shanks_combate_formas.webp")
TRANSP = (115, 197, 164)

# forma: (caja del frente, fila donde empieza la plataforma, caja de la espalda)
COLS = {"base": (663, 784), "haki": (791, 913), "haki_av": (921, 1043), "emperador": (1051, 1166)}
FORMAS = {f: ((x0, 288, x1, 396), 364, (x0, 405, x1, 520)) for f, (x0, x1) in COLS.items()}
DIR = {"base": "shanks", "haki": "shanks_haki", "haki_av": "shanks_haki_av", "emperador": "shanks_emperador"}
MAPA = {"base": "shanks", "haki": "shanks_haki", "haki_av": "shanks_haki_av", "emperador": "shanks_emperador"}


def corta(A, caja, suelo=None):
    """Quita el fondo crema y la plataforma lila; deja a Shanks y su aura roja."""
    x0, y0, x1, y1 = caja
    a = A[y0:y1, x0:x1]
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx, mn = a.max(axis=2), a.min(axis=2)
    # crema y rejilla gris: solo lo que está unido al borde (la camisa blanca se queda)
    claro = (mn > 150) & (mx - mn < 45)
    etq, _ = L._componentes(claro)
    borde = set(np.unique(np.concatenate([etq[0], etq[-1], etq[:, 0], etq[:, -1]]))) - {0}
    fondo = np.isin(etq, list(borde))
    if suelo is not None:
        plat = (mx > 95) & ((b - r) >= 8) & (b >= g)
        plat[:suelo - y0] = False
        fondo |= plat
    fig = ~fondo
    for _ in range(2):                         # el halo rosa claro del aura, que en GBA se ve como ruido blanco
        hueco = ~fig
        vecino = np.zeros_like(fig)
        vecino[1:] |= hueco[:-1]; vecino[:-1] |= hueco[1:]; vecino[:, 1:] |= hueco[:, :-1]; vecino[:, :-1] |= hueco[:, 1:]
        fig &= ~(vecino & (mn > 165))
    etiq, tam = L._componentes(fig)
    mayor = max(tam[1:])
    fig = np.isin(etiq, [i for i in range(1, len(tam)) if tam[i] >= max(12, mayor * 0.004)])
    ys, xs = np.nonzero(fig)
    rgba = np.dstack([a, fig * 255]).astype(np.uint8)[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return Image.fromarray(rgba, "RGBA")


NIVEL_AURA = {"haki": 1, "haki_av": 2, "emperador": 3}


def sin_aura(pieza):
    """Quita las lenguas de aura roja de fuera de la figura (son hilos finos); el pelo rojo,
    que es una mancha gruesa, y el aura que va por dentro de la capa se quedan."""
    a = np.array(pieza)
    r, g, b = (a[..., k].astype(int) for k in range(3))
    op = a[..., 3] > 0
    rojo = op & (r > 140) & (g < 110) & (b < 130)
    grueso = rojo.copy()
    for _ in range(2):
        n = grueso.copy()
        n[1:] &= grueso[:-1]; n[:-1] &= grueso[1:]; n[:, 1:] &= grueso[:, :-1]; n[:, :-1] &= grueso[:, 1:]
        grueso = n
    grueso = R.dilata(grueso, 2) & rojo
    cuerpo = op & (~rojo | grueso)
    etq, tam = L._componentes(cuerpo)
    fig = etq == (1 + int(np.argmax(tam[1:])))
    fig = R.dilata(fig, 1) & op & (~rojo | R.dilata(fig, 1))
    a[~fig, 3] = 0
    ys, xs = np.nonzero(a[..., 3])
    return Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


def esc_es_base(A):
    """Escala de las espaldas: la de la base, que llena el alto del recuadro."""
    p = espalda_limpia(A, "base")
    return 62 / p.size[1]


def espalda_limpia(A, forma):
    """Espalda de la lámina arreglada: la capa cae en diagonal por los dos lados (en la lámina
    acababa en recto contra el marco) y tapa el brazo: el trozo de manga blanca que asomaba
    entre la capa se veía como un brazo raro."""
    import retoque_combate as R
    a = np.array(corta(A, FORMAS[forma][2])).astype(int)
    H, W = a.shape[:2]
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    op = a[..., 3] > 0
    aura = (r > 150) & (g < 100) & (b < 120)
    # el pelo: la mancha roja más grande de la parte de arriba (el aura son hilos finos)
    rojo = op & (r > 110) & (r > g * 1.6)
    rojo[int(H * 0.6):] = False
    etq, tam = L._componentes(rojo)
    pelo = etq == (1 + int(np.argmax(tam[1:])))
    ys_p, xs_p = np.nonzero(pelo)
    yc = int(np.percentile(ys_p, 97)) + 2                               # debajo del pelo, la capa
    cx = (np.percentile(xs_p, 3) + np.percentile(xs_p, 97)) / 2
    a = a.astype(np.uint8)
    desde = next((y for y in range(H) if a[y, 0, 3] and not aura[y, 0]), H)
    pieza, extra = R.capa_que_cae(Image.fromarray(a, "RGBA"), desde, lados=(True, False), pendiente=0.55)
    p = np.array(pieza)
    # el lado derecho es el izquierdo en espejo: la capa cae igual por los dos lados y no asoma
    # la manga (Shanks tapa su brazo con la capa)
    c = int(round(cx + extra))
    H2, W2 = p.shape[:2]
    q = np.zeros((H2, max(W2, 2 * c + 2), 4), np.uint8)
    q[:, :W2] = p
    for y in range(yc, H2):
        for x in range(c + 1, q.shape[1]):
            q[y, x] = q[y, 2 * c - x] if 0 <= 2 * c - x < W2 else 0
    p = q
    ys, xs = np.nonzero(p[..., 3])
    return Image.fromarray(p[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


def cerrar_capa(pieza):
    """En la lámina la espalda es un busto cortado por el marco: la capa acaba en recto a los
    lados. Aquí se redondean los hombros (la capa cae en curva y no toca los lados) y se le
    pone contorno oscuro por donde se ha cerrado. El aura roja de fuera se queda. Abajo sí
    puede cortarse, como cualquier espalda de Esmeralda."""
    a = np.array(pieza).astype(int)
    H, W = a.shape[:2]
    op = a[..., 3] > 0
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    aura = (r > 150) & (g < 90) & (b < 110)
    filas = np.nonzero(op.any(axis=1))[0]
    cab = op[filas[0]:filas[0] + max(4, H // 5)]
    xs = np.nonzero(cab.any(axis=0))[0]
    cx = (xs.min() + xs.max()) / 2
    cuerpo = op & ~aura
    ancho = cuerpo.sum(axis=1)
    y0 = next((y for y in range(H) if ancho[y] > 0.55 * W), H)     # los hombros
    if y0 >= H:
        return pieza
    semi = min(cx, W - 1 - cx) - 3
    hw0 = max(abs(x - cx) for x in np.nonzero(cuerpo[y0])[0]) * 0.8
    hw0 = min(hw0, semi * 0.8)
    quita = np.zeros_like(op)
    for y in range(y0, H):
        t_ = (y - y0) / max(1, H - 1 - y0)
        hw = hw0 + (semi - hw0) * np.sqrt(t_)
        for x in range(W):
            if cuerpo[y, x] and abs(x - cx) > hw:
                quita[y, x] = True
    a[quita, 3] = 0
    op = a[..., 3] > 0
    oscuro = np.array([24, 20, 36])
    for y in range(y0, H):
        for x in range(W):
            if op[y, x] and not aura[y, x]:
                vec = [(y, x - 1), (y, x + 1), (y - 1, x)]
                if any(0 <= yy < H and 0 <= xx < W and quita[yy, xx] for yy, xx in vec):
                    a[y, x, :3] = oscuro
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def espalda_ancha(pieza, esc):
    """Espalda en un lienzo de 128x64, con la cabeza en el centro: las columnas 32-95 van a
    back.png y lo que sobresale (la capa al vuelo, el aura) a back_lados.png, que
    src/op_alas_espalda.c pinta a los lados en combate. Así nada queda cortado en recto."""
    w, h = pieza.size
    esc = min(esc, 61 / h, 126 / w)
    a = np.array(pieza)
    filas = np.nonzero(a[..., 3].any(axis=1))[0]
    cab = a[filas[0]:filas[0] + max(4, h // 5), :, 3] > 0     # el centro de la cabeza
    xs = np.nonzero(cab.any(axis=0))[0]
    cx = (xs.min() + xs.max()) / 2 * esc
    p = L.escalar(pieza, esc)
    lienzo = Image.new("RGBA", (128, 64), (0, 0, 0, 0))
    x = int(round(64 - cx))
    x = max(1, min(127 - p.size[0], x))
    lienzo.paste(p, (x, 64 - p.size[1]), p)
    return lienzo


def shiny(cols):
    """Variocolor: el pelo rojo pasa a rubio platino."""
    out = []
    for r, g, b in cols:
        if r > 110 and r > g * 1.7 and r > b * 1.5:
            out.append((min(248, r) & 0xF8, min(248, int(r * 0.85)) & 0xF8, min(248, int(r * 0.55)) & 0xF8))
        else:
            out.append((r, g, b))
    return out


def main():
    A = np.array(Image.open(LAMINA).convert("RGB")).astype(int)
    especie = os.path.join(RAIZ, "src/data/pokemon/species_info/gen_1_families.h")
    t = open(especie).read()
    esc_es = esc_fr = None
    for forma, (fcaja, suelo, ecaja) in FORMAS.items():
        dest = os.path.join(RAIZ, "graphics/pokemon/onepiece", DIR[forma])
        os.makedirs(dest, exist_ok=True)
        # Shanks igual de grande en las 4 formas; el aura de fuera se pinta ya reducida, en
        # lenguas finas dentro del recuadro (la de la lámina, al reducirla, quedaba en ruido)
        if esc_fr is None:
            b0 = sin_aura(corta(A, FORMAS["base"][0], FORMAS["base"][1]))
            esc_fr = min(60 / b0.size[0], 54 / b0.size[1])
        pf = L.escalar(sin_aura(corta(A, fcaja, suelo)), esc_fr)
        fr = R.contorno(L.colocar(pf, 64, 64, abajo=1))
        if forma in NIVEL_AURA:
            fr = R.aura(fr, (200, 24, 40), (248, 120, 112), nivel=NIVEL_AURA[forma], semilla=4)
        fr2 = L.colocar(fr, 64, 64, abajo=0)
        es = espalda_ancha(espalda_limpia(A, forma), esc_es_base(A))
        pal = L.paleta_croma([fr, fr, es])
        L.guardar(np.vstack([L.indexar(fr, pal), L.indexar(fr2, pal)]), TRANSP, pal, os.path.join(dest, "anim_front.png"))
        idx = L.indexar(es, pal)
        L.guardar(np.ascontiguousarray(idx[:, 32:96]), TRANSP, pal, os.path.join(dest, "back.png"))
        lados = os.path.join(dest, "back_lados.png")
        if (idx[:, :32] != 0).any() or (idx[:, 96:] != 0).any():
            L.guardar(np.vstack([idx[:, :32], idx[:, 96:]]), TRANSP, pal, lados)
        elif os.path.exists(lados):
            os.remove(lados)
        L.jasc(os.path.join(dest, "normal.pal"), [TRANSP] + pal)
        L.jasc(os.path.join(dest, "shiny.pal"), [TRANSP] + shiny(pal))
        # icono: el muñeco del mapa mirando de frente
        mapa = Image.open(os.path.join(RAIZ, "graphics/object_events/pics/onepiece/%s.png" % MAPA[forma])).convert("RGBA")
        ic = mapa.crop((0, 0, 32, 32))
        px = np.array(ic)
        px[..., 3] = np.where((px[..., :3] == np.array(mapa.getpixel((0, 0)))[:3]).all(axis=2), 0, 255)
        ic = Image.fromarray(px, "RGBA")
        n = LC.guardar_icono(ic, dest)
        simbolo = "gMonIcon_OP_Shanks" + {"base": "", "haki": "Haki", "haki_av": "HakiAv", "emperador": "Emperador"}[forma]
        m = re.search(r"\.iconSprite = %s,\s*\.iconPalIndex = \d+" % simbolo, t)
        if m:
            t = t[:m.start()] + re.sub(r"iconPalIndex = \d+", "iconPalIndex = %d" % n, m.group(0)) + t[m.end():]
        print(forma, "-> icono con la paleta", n)
    open(especie, "w").write(t)
    if "--preview" in sys.argv:
        c = Image.new("RGB", (4 * 200, 3 * 136), TRANSP)
        for i, forma in enumerate(FORMAS):
            d = os.path.join(RAIZ, "graphics/pokemon/onepiece", DIR[forma])
            fa = Image.open(os.path.join(d, "anim_front.png")).convert("RGB")
            c.paste(fa.crop((0, 0, 64, 64)).resize((128, 128), 0), (i * 200, 0))
            c.paste(Image.open(os.path.join(d, "back.png")).convert("RGB").resize((128, 128), 0), (i * 200, 136))
            c.paste(Image.open(os.path.join(d, "icon.png")).convert("RGB").crop((0, 0, 32, 32)).resize((96, 96), 0), (i * 200, 272))
        c.save(sys.argv[-1])


if __name__ == "__main__":
    main()
