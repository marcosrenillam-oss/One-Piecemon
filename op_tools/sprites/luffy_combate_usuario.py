#!/usr/bin/env python3
"""LUFFY en combate, sus 5 formas, a partir de las láminas del usuario
(op_tools/sprites/referencias/luffy_formas_combate.webp: espalda a la izquierda
y frente en el centro de cada fila; luffy_mapa_balsa.webp: el icono).

Por forma (base, g2, g3, g4, g5) genera en graphics/pokemon/onepiece/luffy[_gN]/:
  anim_front.png  64x128  frente (2 fotogramas: quieto y respirando)
  back.png        64x64   espalda
  icon.png        32x64   icono del equipo (2 fotogramas)
  normal.pal, shiny.pal
y escribe el índice de paleta del icono en species_info (gen_1_families.h).
Sustituye a op_tools/sprites/luffy_combate.py (el dibujo hecho por código).
"""
import os, sys, re
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import desde_lamina as L

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
REF = os.path.join(RAIZ, "op_tools/sprites/referencias")
TRANSP = (115, 197, 164)

# (caja del frente, fila donde empieza la plataforma blanca, caja de la espalda)
FORMAS = {
    "base": ((240, 68, 405, 188), 156, (15, 96, 205, 187)),
    "g2":   ((205, 206, 405, 326), 292, (15, 236, 205, 325)),
    "g3":   ((205, 342, 405, 463), 438, (15, 372, 205, 462)),
    "g4":   ((195, 480, 405, 598), 570, (15, 523, 205, 598)),
    "g5":   ((205, 618, 405, 735), 704, (15, 663, 205, 735)),
}
DIR = {"base": "luffy", "g2": "luffy_g2", "g3": "luffy_g3", "g4": "luffy_g4", "g5": "luffy_g5"}
ICONO_BASE = (425, 795, 590, 955)          # "Icono / Mini" en luffy_mapa_balsa
ESC_MIN = 0.36                              # con aura no se encoge más: el aura se corta en los bordes


def corta(A, caja, suelo=None):
    """Quita el fondo lila de la lámina (y la plataforma blanca bajo los pies);
    deja el aura de las Gears, que es blanca o rosa."""
    x0, y0, x1, y1 = caja
    a = A[y0:y1, x0:x1]
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    fondo = (b - r > 40) & (b > 170) & (r < 215)
    if suelo is not None:
        plat = (a.max(axis=2) > 90) & ((b - r) >= 10) & (b >= g)
        plat[:suelo - y0] = False
        fondo |= plat
    fig = ~fondo
    etiq, tam = L._componentes(fig)
    mayor = max(tam[1:])
    fig = np.isin(etiq, [i for i in range(1, len(tam)) if tam[i] >= mayor * 0.03])
    ys, xs = np.nonzero(fig)
    rgba = np.dstack([a, fig * 255]).astype(np.uint8)[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return Image.fromarray(rgba, "RGBA")


def encajar(pieza, lado=64, margen=1):
    w, h = pieza.size
    esc = max(min((lado - 2 * margen) / w, (lado - 2 * margen) / h), ESC_MIN)
    return L.colocar(L.escalar(pieza, esc), lado, lado, abajo=margen)


def espalda(pieza, forma, esc_base):
    """Espalda como en la lámina: las 5 están dibujadas a la misma escala, así que todas se
    reducen igual que la base y se apoyan abajo. Las Gears son más anchas que el recuadro de
    64x64 de la GBA (vapor, brazo gigante, puños de Haki, nubes de Nika): se devuelve un lienzo
    de 128x64 con el sombrero (o la cabeza) en el centro; las columnas 32-95 son la espalda
    normal y las de los lados van en back_lados.png (src/op_alas_espalda.c las pinta a los
    lados de LUFFY en combate)."""
    if forma == "base":
        return encajar(pieza, margen=0)
    a = np.array(pieza).astype(int)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    som = (al > 0) & (r > 200) & (g > 150) & (b < 90)
    som[a.shape[0] // 2:] = False
    xs = np.nonzero(som)[1]
    if len(xs) < 20:                          # Gear Fifth: sin sombrero, el centro de la figura
        xs = np.nonzero(al.any(axis=0))[0]
    # En la lámina el Gear Fourth y el Gear Fifth salen más bajos (el cartel del nombre les
    # quita sitio): se agrandan hasta la altura de la base, sin pasar del lienzo de 128 de ancho,
    # para que en combate se vean enteros y no hundidos tras el cuadro de texto.
    w, h = pieza.size
    esc = max(esc_base, min(61 / h, 126 / w))
    cx = (xs.min() + xs.max()) / 2 * esc
    p = L.escalar(pieza, esc)
    lienzo = Image.new("RGBA", (128, 64), (0, 0, 0, 0))
    lienzo.paste(p, (int(round(64 - cx)), 64 - p.size[1]), p)
    return lienzo


def shiny(cols):
    """Variocolor: el rojo del chaleco pasa a azul (como en algún arte promocional)."""
    out = []
    for r, g, b in cols:
        if r > 120 and r > g * 1.6 and r > b * 1.6:
            out.append((b & 0xF8, (g + 20) & 0xF8, min(248, r) & 0xF8))
        else:
            out.append((r, g, b))
    return out


def paleta_icono(img, opciones=(0, 1, 2, 3, 4, 5)):
    a = np.array(img).astype(int)
    m = a[..., 3] > 0
    mejor = None
    for n in opciones:
        ruta = os.path.join(RAIZ, "graphics/pokemon/icon_palettes/pal%d.pal" % n)
        cand = [tuple(map(int, l.split())) for l in open(ruta).read().split("\n")[3:19]]
        d = ((a[m][:, None, :3] - np.array(cand[1:])[None]) ** 2).sum(axis=2).min(axis=1).sum()
        if mejor is None or d < mejor[0]:
            mejor = (d, n, cand)
    return mejor[1], mejor[2]


def guardar_icono(ic, dest):
    n, ip = paleta_icono(ic, (2, 5) if dest.endswith("luffy") else (0, 1, 2, 3, 4, 5))
    ic0 = Image.new("RGBA", (32, 32)); ic0.paste(ic, (0, 0), ic)
    ic1 = Image.new("RGBA", (32, 32)); ic1.paste(ic, (0, -1), ic)
    L.guardar(np.vstack([L.indexar(ic0, ip[1:]), L.indexar(ic1, ip[1:])]), ip[0], ip[1:], os.path.join(dest, "icon.png"))
    return n


def main():
    A = np.array(Image.open(os.path.join(REF, "luffy_formas_combate.webp")).convert("RGB")).astype(int)
    especie = os.path.join(RAIZ, "src/data/pokemon/species_info/gen_1_families.h")
    t = open(especie).read()
    p = corta(A, FORMAS["base"][2])
    esc_base = min(64 / p.size[0], 64 / p.size[1])     # la escala de la espalda base
    for forma, (fcaja, suelo, ecaja) in FORMAS.items():
        dest = os.path.join(RAIZ, "graphics/pokemon/onepiece", DIR[forma])
        os.makedirs(dest, exist_ok=True)
        fr = encajar(corta(A, fcaja, suelo))
        fr2 = L.colocar(fr, 64, 64, abajo=-1)              # respira: 1 píxel abajo
        es = espalda(corta(A, ecaja), forma, esc_base)
        pal = L.paleta_croma([fr, fr, es])          # el frente pesa el doble
        L.guardar(np.vstack([L.indexar(fr, pal), L.indexar(fr2, pal)]), TRANSP, pal, os.path.join(dest, "anim_front.png"))
        if es.size[0] == 128:
            idx = L.indexar(es, pal)
            L.guardar(np.ascontiguousarray(idx[:, 32:96]), TRANSP, pal, os.path.join(dest, "back.png"))
            L.guardar(np.vstack([idx[:, :32], idx[:, 96:]]), TRANSP, pal, os.path.join(dest, "back_lados.png"))
        else:
            L.guardar(L.indexar(es, pal), TRANSP, pal, os.path.join(dest, "back.png"))
        L.jasc(os.path.join(dest, "normal.pal"), [TRANSP] + pal)
        L.jasc(os.path.join(dest, "shiny.pal"), [TRANSP] + shiny(pal))
        # icono: el que dibujó el usuario para la forma base; las Gears, su sprite de mapa de frente
        if forma == "base":
            lam = Image.open(os.path.join(REF, "luffy_mapa_balsa.webp"))
            ic = L.reducir(L.recortar(lam, ICONO_BASE, None, tolerancia=40), 32, 30, margen=0)
            ic = L.colocar(ic, 32, 32, abajo=1)
        else:
            mapa = Image.open(os.path.join(RAIZ, "graphics/object_events/pics/onepiece/luffy_%s.png" % forma)).convert("RGBA")
            ic = mapa.crop((0, 0, 32, 32))
            px = np.array(ic); px[..., 3] = np.where((px[..., :3] == np.array(mapa.getpixel((0, 0)))[:3]).all(axis=2), 0, 255)
            ic = Image.fromarray(px, "RGBA")
        n = guardar_icono(ic, dest)
        simbolo = "gMonIcon_OP_Luffy" + ("" if forma == "base" else forma.upper())
        m = re.search(r"\.iconSprite = %s,\s*\.iconPalIndex = \d+" % simbolo, t)
        if m:
            t = t[:m.start()] + re.sub(r"iconPalIndex = \d+", "iconPalIndex = %d" % n, m.group(0)) + t[m.end():]
        print(forma, "-> icono con la paleta", n)
    open(especie, "w").write(t)
    if "--preview" in sys.argv:
        c = Image.new("RGB", (5 * 200, 3 * 136), TRANSP)
        for i, forma in enumerate(FORMAS):
            d = os.path.join(RAIZ, "graphics/pokemon/onepiece", DIR[forma])
            fa = Image.open(os.path.join(d, "anim_front.png")).convert("RGB")
            c.paste(fa.crop((0, 0, 64, 64)).resize((128, 128), 0), (i * 200, 0))
            c.paste(Image.open(os.path.join(d, "back.png")).convert("RGB").resize((128, 128), 0), (i * 200, 136))
            c.paste(Image.open(os.path.join(d, "icon.png")).convert("RGB").crop((0, 0, 32, 32)).resize((96, 96), 0), (i * 200, 272))
        c.save(sys.argv[-1])


if __name__ == "__main__":
    main()
