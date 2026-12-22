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
        pf = corta(A, fcaja, suelo)
        ajuste = min(62 / pf.size[0], 62 / pf.size[1])
        if esc_fr is None:
            esc_fr = ajuste
        # Shanks no encoge por llevar aura: como mucho un poco; las puntas del aura pueden rozar el borde
        fr = L.colocar(L.escalar(pf, max(ajuste, esc_fr * 0.9)), 64, 64, abajo=1)
        fr2 = L.colocar(fr, 64, 64, abajo=-1)
        p = corta(A, ecaja)
        if esc_es is None:                                     # las 4 espaldas a la misma escala
            esc_es = min(64 / p.size[0], 64 / p.size[1])
        e = L.escalar(p, min(esc_es, 64 / p.size[0], 64 / p.size[1]))
        es = L.colocar(e, 64, 64, abajo=0)
        pal = L.paleta_croma([fr, fr, es])
        L.guardar(np.vstack([L.indexar(fr, pal), L.indexar(fr2, pal)]), TRANSP, pal, os.path.join(dest, "anim_front.png"))
        L.guardar(L.indexar(es, pal), TRANSP, pal, os.path.join(dest, "back.png"))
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
