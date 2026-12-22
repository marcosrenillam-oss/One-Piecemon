#!/usr/bin/env python3
"""Sprites de combate de la tripulación de Shanks (LUCKY ROUX, BENN BECKMAN) a partir de las
láminas del usuario (op_tools/sprites/referencias/<nombre>_completo.webp y <nombre>_mapa.webp).

Por forma genera en graphics/pokemon/onepiece/<carpeta>/:
  anim_front.png  64x128  frente (quieto y respirando), entero dentro del recuadro
  back.png        64x64   espalda (+ back_lados.png si el aura sale del recuadro)
  icon.png        32x64   su muñeco del mapa de frente
  normal.pal, shiny.pal

Como en Shanks: nada queda cortado en recto. El frente cabe entero; la espalda solo se corta
por abajo, como en Esmeralda, y lo que sale por los lados va a back_lados.png
(src/op_alas_espalda.c). Donde la lámina no trae la espalda de una forma con aura, se le pinta
el aura de Haki (rojo de Lucky, morado de Benn) alrededor de la espalda dibujada.
Uso: tripulacion_combate.py lucky|benn [--preview salida.png]
"""
import os, sys, re
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import desde_lamina as L
import luffy_combate_usuario as LC
import shanks_combate as SC

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
REF = os.path.join(RAIZ, "op_tools/sprites/referencias")
TRANSP = (115, 197, 164)

# (lámina, caja) de frente y espalda; "aura": color de aura que se pinta en la espalda
PERSONAJES = {
    "lucky": {
        "simbolo": "LuckyRoux",
        "formas": {
            "base": dict(carpeta="luckyroux", mapa="luckyroux",
                         frente=("lucky_roux_completo", (303, 498, 370, 572)),
                         espalda=("lucky_roux_mapa", (548, 145, 660, 270))),
            "combate": dict(carpeta="luckyroux_combate", mapa="luckyroux_combate",
                            frente=("lucky_roux_completo", (456, 645, 592, 730)),
                            espalda=("lucky_roux_completo", (611, 645, 742, 730))),
            "maximo": dict(carpeta="luckyroux_maximo", mapa="luckyroux_maximo",
                           frente=("lucky_roux_completo", (502, 496, 592, 572)),
                           espalda=("lucky_roux_completo", (611, 645, 742, 730)), aura=((216, 40, 48), (248, 120, 96)),
                           aura_frente=True),
        },
        "shiny": "verde_a_azul",
    },
    "benn": {
        "simbolo": "Benn",
        "formas": {
            "base": dict(carpeta="benn", mapa="benn",
                         frente=("benn_completo", (448, 645, 588, 750)),
                         espalda=("benn_completo", (603, 643, 742, 750))),
            "haki": dict(carpeta="benn_haki", mapa="benn_haki",
                         frente=("benn_completo", (408, 514, 474, 588)),
                         espalda=("benn_completo", (603, 643, 742, 750)), aura=((136, 56, 200), (208, 144, 248))),
            "haki_av": dict(carpeta="benn_haki_av", mapa="benn_haki_av",
                            frente=("benn_completo", (505, 520, 586, 588)),
                            espalda=("benn_completo", (603, 643, 742, 750)), aura=((136, 56, 200), (216, 160, 255)),
                            fuerte=True),
        },
        "shiny": "morado_a_verde",
    },
}


def cortar(nombre, caja):
    """Recorta la figura de la lámina sin el fondo ni la sombra gris de los pies."""
    A = np.array(Image.open(os.path.join(REF, nombre + ".webp")).convert("RGB")).astype(int)
    x0, y0, x1, y1 = caja
    a = A[y0:y1, x0:x1]
    mx, mn = a.max(axis=2), a.min(axis=2)
    sombra = (mn > 110) & (mx - mn < 28) & (mn < 215)
    sombra[: max(0, (y1 - y0) - 10)] = False
    B = A.copy()
    B[y0:y1, x0:x1][sombra] = (250, 246, 236)
    pieza = np.array(SC.corta(B, caja))
    # fuera las rayas de los marcos y etiquetas de la lámina (trozos planos y anchos)
    etq, tam = L._componentes(pieza[..., 3] > 0)
    for i in range(1, len(tam)):
        ys, xs = np.nonzero(etq == i)
        if ys.max() - ys.min() <= 3 and xs.max() - xs.min() >= 12:
            pieza[etq == i, 3] = 0
    ys, xs = np.nonzero(pieza[..., 3])
    return Image.fromarray(pieza[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


def dilata(m, r):
    out = m.copy()
    for _ in range(r):
        n = out.copy()
        n[1:] |= out[:-1]; n[:-1] |= out[1:]; n[:, 1:] |= out[:, :-1]; n[:, :-1] |= out[:, 1:]
        out = n
    return out


def con_aura(pieza, oscuro, claro, fuerte=False):
    """Aura de Haki alrededor de la figura: lenguas de fuego que suben por los lados y por
    encima, con el borde de dentro más claro, como el aura de las láminas del usuario."""
    a = np.array(pieza)
    pad = 16 if fuerte else 12
    H, W = a.shape[:2]
    b = np.zeros((H + pad, W + 2 * pad, 4), np.uint8)
    b[pad:, pad:pad + W] = a
    m = b[..., 3] > 0
    Hb, Wb = m.shape
    aura = np.zeros_like(m)
    nucleo = np.zeros_like(m)
    rng = np.random.default_rng(7 if fuerte else 3)
    filas = np.nonzero(m.any(axis=1))[0]
    alto_fig = filas.max() - filas.min()
    # cada lengua nace en el contorno y sube ondulando
    n = 22 if fuerte else 13
    for k in range(n):
        y = int(filas.min() + alto_fig * rng.uniform(0.0, 0.85))
        xs = np.nonzero(m[y])[0]
        if not len(xs):
            continue
        lado = -1 if k % 2 == 0 else 1
        x = xs.min() - 1 if lado < 0 else xs.max() + 1
        largo = int(rng.integers(8, 18 if fuerte else 13))
        fase = rng.uniform(0, 6.3)
        for s in range(largo):
            yy = y - s
            xx = int(round(x + lado * (2 + 1.6 * np.sin(fase + s * 0.55))))
            grosor = (3 if fuerte else 2) if s < largo * 0.6 else 1
            for dx in range(grosor):
                X = xx + lado * dx
                if 0 <= yy < Hb and 0 <= X < Wb:
                    aura[yy, X] = True
                    if dx == 0 and s < largo * 0.5:
                        nucleo[yy, X] = True
    # unas llamas sobre la cabeza
    cab = np.nonzero(m[filas.min()])[0]
    for k in range(4 if fuerte else 2):
        x = int(cab.min() + (k + 0.5) * (cab.max() - cab.min() + 1) / (4 if fuerte else 2))
        for s in range(int(rng.integers(5, 10))):
            yy = filas.min() - 2 - s
            xx = x + int(round(1.3 * np.sin(s * 0.8 + k)))
            if 0 <= yy:
                aura[yy, xx] = True
    aura &= ~m
    b[aura] = list(oscuro) + [255]
    b[nucleo & ~m] = list(claro) + [255]
    return Image.fromarray(b, "RGBA")


def shiny(cols, modo):
    out = []
    for r, g, b in cols:
        if modo == "verde_a_azul" and g > r + 30 and g > b + 20:
            r, g, b = r, int(g * 0.75), min(248, g)
        elif modo == "morado_a_verde" and b > g + 50 and r > g + 20:
            r, g, b = int(g * 0.8), min(248, b), int(r * 0.7)
        out.append((r & 0xF8, g & 0xF8, b & 0xF8))
    return out


def hacer(clave, preview=None):
    P = PERSONAJES[clave]
    especie = os.path.join(RAIZ, "src/data/pokemon/species_info/gen_1_families.h")
    t = open(especie).read()
    base_es = cortar(*P["formas"]["base"]["espalda"])
    esc_es = 62 / base_es.size[1]
    filas = []
    for forma, cfg in P["formas"].items():
        dest = os.path.join(RAIZ, "graphics/pokemon/onepiece", cfg["carpeta"])
        os.makedirs(dest, exist_ok=True)
        pf = cortar(*cfg["frente"])
        if cfg.get("aura_frente"):
            pf = con_aura(pf, *cfg["aura"], fuerte=cfg.get("fuerte", False))
        fr = L.colocar(L.escalar(pf, min(62 / pf.size[0], 62 / pf.size[1])), 64, 64, abajo=1)
        fr2 = L.colocar(fr, 64, 64, abajo=0)
        pe = cortar(*cfg["espalda"])
        if "aura" in cfg:
            pe = con_aura(pe, *cfg["aura"], fuerte=cfg.get("fuerte", False))
        es = SC.espalda_ancha(pe, esc_es)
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
        L.jasc(os.path.join(dest, "shiny.pal"), [TRANSP] + shiny(pal, P["shiny"]))
        mapa = Image.open(os.path.join(RAIZ, "graphics/object_events/pics/onepiece/%s.png" % cfg["mapa"])).convert("RGBA")
        ic = mapa.crop((0, 0, 32, 32))
        px = np.array(ic)
        px[..., 3] = np.where((px[..., :3] == np.array(mapa.getpixel((0, 0)))[:3]).all(axis=2), 0, 255)
        n = LC.guardar_icono(Image.fromarray(px, "RGBA"), dest)
        suf = "".join(p.capitalize() for p in forma.split("_")) if forma != "base" else ""
        simbolo = "gMonIcon_OP_%s%s" % (P["simbolo"], suf)
        m = re.search(r"\.iconSprite = %s,\s*\.iconPalIndex = \d+" % simbolo, t)
        if m:
            t = t[:m.start()] + re.sub(r"iconPalIndex = \d+", "iconPalIndex = %d" % n, m.group(0)) + t[m.end():]
        filas.append((fr, es, dest))
        print(clave, forma, "-> icono con la paleta", n)
    open(especie, "w").write(t)
    if preview:
        c = Image.new("RGB", (len(filas) * 280, 3 * 136), TRANSP)
        for i, (fr, es, dest) in enumerate(filas):
            c.paste(Image.open(os.path.join(dest, "anim_front.png")).convert("RGB").crop((0, 0, 64, 64)).resize((128, 128), 0), (i * 280 + 64, 0))
            bk = Image.open(os.path.join(dest, "back.png"))
            a = np.zeros((64, 128), np.uint8)
            a[:, 32:96] = np.array(bk)
            lp = os.path.join(dest, "back_lados.png")
            if os.path.exists(lp):
                l = np.array(Image.open(lp))
                a[:, :32], a[:, 96:] = l[:64], l[64:]
            im = Image.fromarray(a, "P")
            im.putpalette(bk.getpalette())
            c.paste(im.convert("RGB").resize((256, 128), 0), (i * 280, 136))
            c.paste(Image.open(os.path.join(dest, "icon.png")).convert("RGB").crop((0, 0, 32, 32)).resize((96, 96), 0), (i * 280 + 80, 272))
        c.save(preview)


if __name__ == "__main__":
    hacer(sys.argv[1], sys.argv[-1] if "--preview" in sys.argv else None)
