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
import retoque_combate as R

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
REF = os.path.join(RAIZ, "op_tools/sprites/referencias")
TRANSP = (115, 197, 164)

# Todas las formas salen del sprite de combate grande de la lámina ("SPRITES DE COMBATE"):
# nada de muñecos del mapa ampliados. Cada forma cambia lo que dice la lámina de formas.
LUCKY_FRENTE = ("lucky_roux_completo", (456, 638, 592, 732))
LUCKY_ESPALDA = ("lucky_roux_completo", (611, 638, 742, 732))
BENN_FRENTE = ("benn_completo", (448, 645, 588, 750))
BENN_ESPALDA = ("benn_completo", (603, 643, 742, 750))
ROJO = ((200, 32, 40), (248, 128, 104))
MORADO = ((128, 48, 192), (216, 160, 255))

PERSONAJES = {
    "lucky": {
        "simbolo": "LuckyRoux", "shiny": "verde_a_azul",
        "esc_frente": 61, "esc_espalda": 0.66,
        "formas": {
            "base": dict(carpeta="luckyroux", mapa="luckyroux"),
            "combate": dict(carpeta="luckyroux_combate", mapa="luckyroux_combate"),
            "maximo": dict(carpeta="luckyroux_maximo", mapa="luckyroux_maximo", aura=ROJO, nivel=1),
        },
    },
    "benn": {
        "simbolo": "Benn", "shiny": "morado_a_verde",
        "esc_frente": 58, "esc_espalda": 0.74,
        "formas": {
            "base": dict(carpeta="benn", mapa="benn"),
            "haki": dict(carpeta="benn_haki", mapa="benn_haki", aura=MORADO, nivel=1),
            "haki_av": dict(carpeta="benn_haki_av", mapa="benn_haki_av", aura=MORADO, nivel=2),
        },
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


# ---------------------------------------------------------------- colores de Lucky
VERDE, VERDE_O = (72, 160, 64), (40, 104, 40)
BLANCO, BLANCO_O = (248, 244, 224), (196, 196, 176)
PIEL, PIEL_O = (248, 184, 128), (208, 128, 80)
AZUL, AZUL_O = (48, 56, 104), (28, 32, 64)
MARRON, MARRON_O = (152, 92, 40), (96, 56, 24)
ORO, ORO_O = (240, 184, 56), (176, 112, 24)
CAPA, CAPA_O, CAPA_C = (40, 44, 72), (26, 28, 48), (68, 74, 112)
LINEA = (24, 20, 28)
CARNE, CARNE_O, CARNE_C = (184, 96, 48), (120, 56, 24), (232, 152, 88)
HUESO, HUESO_O = (248, 240, 216), (200, 184, 152)


def _lienzo(pieza, izq=0, der=0, arriba=0, abajo=0):
    a = np.array(pieza)
    H, W = a.shape[:2]
    b = np.zeros((H + arriba + abajo, W + izq + der, 4), np.uint8)
    b[arriba:arriba + H, izq:izq + W] = a
    return b


def lucky_frente(forma):
    """Base: con su carne con hueso; Combate: la pistola de la lámina; Máximo: además la capa
    negra de capitán con charreteras doradas (como en la lámina de formas)."""
    a = np.array(cortar(*LUCKY_FRENTE))
    H, W = a.shape[:2]
    if forma == "base":
        # fuera la pistola (lo que no es piel a la derecha de la mano)
        r, g, b = (a[..., k].astype(int) for k in range(3))
        piel = (r > 200) & (g > 130) & (b > 70) & (r - b > 60)
        quita = np.zeros((H, W), bool)
        quita[:39, 91:] = True
        quita &= ~piel
        a[quita, 3] = 0
        c = np.zeros_like(a)
        # el hueso cruza la carne y asoma por los dos lados
        hueso = np.zeros((H, W), bool)
        for s in np.linspace(0, 1, 60):
            x, y = 96 + 26 * s, 36 - 22 * s
            hueso |= R.elipse(H, W, x, y, 2.2, 2.2)
        hueso |= R.elipse(H, W, 122, 13, 3.2, 3.2) | R.elipse(H, W, 125, 16, 3.0, 3.0)
        R.pinta(c, hueso, lambda y, x: HUESO if (x + y) % 5 else HUESO_O, LINEA, 2)
        carne = R.elipse(H, W, 108, 24, 12, 10)
        R.pinta(c, carne, lambda y, x: CARNE_C if (x - 104) ** 2 + (y - 20) ** 2 < 30 else
                (CARNE_O if (x - 110) ** 2 + (y - 28) ** 2 > 70 else CARNE), LINEA, 2)
        brillo = R.elipse(H, W, 103, 19, 2.5, 1.5)
        c[brillo & carne, :3] = (252, 208, 160)
        # la mano por encima del hueso
        m = a[..., 3] > 0
        c[m] = a[m]
        a = c
    if forma == "maximo":
        a = _lienzo(Image.fromarray(a), izq=6, der=0, arriba=0, abajo=0)
        H, W = a.shape[:2]
        c = np.zeros_like(a)
        capa = R.poligono(H, W, [(22, 17), (82, 17), (98, 76), (88, 84), (14, 84), (2, 76)])
        R.pinta(c, capa, lambda y, x: CAPA_C if (x * 3 + y) % 23 < 2 else (CAPA_O if x < 20 or x > 86 else CAPA), LINEA, 2)
        dob = capa & ~R.dilata(~capa, 3) & (np.mgrid[:H, :W][0] > 78)
        c[dob, :3] = ORO
        m = a[..., 3] > 0
        c[m] = a[m]
        # charreteras doradas sobre los hombros, con flecos
        for cx in (17, 80):
            hom = R.elipse(H, W, cx, 24, 9, 4)
            R.pinta(c, hom, lambda y, x: ORO if y < 25 else ORO_O, LINEA, 1)
            for k in range(-3, 4, 2):
                c[28:32, cx + k, :3] = ORO_O
                c[28:32, cx + k, 3] = 255
        a = c
    return Image.fromarray(a, "RGBA")


def lucky_espalda(forma):
    """Máximo: la espalda con capa de la lámina. Base y Combate no llevan capa: la cabeza
    (pañuelo de rayas) es la de la lámina y el cuerpo se dibuja con la camiseta de rayas, los
    brazos y el pantalón. Combate lleva además la bandolera y la pistola en la cadera."""
    pieza = cortar(*LUCKY_ESPALDA)
    if forma == "maximo":
        return pieza
    a = np.array(pieza)
    H, W = a.shape[:2]
    r, g, b = (a[..., k].astype(int) for k in range(3))
    oro = (r > 190) & (g > 120) & (b < 110) & (r - b > 90)
    filas_oro = np.nonzero(oro.sum(axis=1) > 6)[0]
    yh = int(filas_oro.min()) if len(filas_oro) else 22          # donde acaba la cabeza
    cab = a.copy()
    cab[yh:] = 0
    xs = np.nonzero(cab[..., 3].any(axis=0))[0]
    cx = (xs.min() + xs.max()) / 2
    c = np.zeros((H, W, 4), np.uint8)
    yy, xx = np.mgrid[:H, :W]

    def rayas(y, x):
        claro = int((x - cx + 200) // 7) % 2 == 0
        d = abs(x - cx) / 44
        base = np.array(BLANCO if claro else VERDE, float)
        osc = np.array(BLANCO_O if claro else VERDE_O, float)
        f = min(1, max(0, (d - 0.45) / 0.5))
        return tuple((base * (1 - f) + osc * f).astype(int))
    # piernas y zapatos, pantalón, brazos, cuerpo
    for sx in (-1, 1):
        pie = R.elipse(H, W, cx + sx * 20, yh + 60, 10, 5)
        R.pinta(c, pie, MARRON_O, LINEA, 2)
    pant = R.elipse(H, W, cx, yh + 46, 37, 14) & (yy > yh + 36)
    R.pinta(c, pant, lambda y, x: AZUL_O if abs(x - cx) > 26 or y > yh + 55 else AZUL, LINEA, 2)
    for sx in (-1, 1):
        brazo = R.elipse(H, W, cx + sx * 43, yh + 24, 8, 15)
        R.pinta(c, brazo, lambda y, x: PIEL_O if (x - cx) * sx > 45 else PIEL, LINEA, 2)
    cuerpo = R.elipse(H, W, cx, yh + 22, 41, 22)
    R.pinta(c, cuerpo, rayas, LINEA, 2)
    cint = cuerpo & (yy >= yh + 36) & (yy <= yh + 40)
    c[cint, :3] = MARRON
    c[cint & (yy == yh + 40), :3] = MARRON_O
    for sx in (-1, 1):                                            # mangas cortas de rayas
        mx = cx + sx * 37
        manga = R.elipse(H, W, mx, yh + 10, 9, 8)
        R.pinta(c, manga, lambda y, x, mx=mx: (BLANCO if int((x - mx + 203) // 6) % 2 else VERDE)
                if abs(x - mx) < 6 else (BLANCO_O if int((x - mx + 203) // 6) % 2 else VERDE_O), LINEA, 2)
    nuca = R.elipse(H, W, cx, yh + 1, 17, 6)
    R.pinta(c, nuca, lambda y, x: (56, 40, 36) if y < yh + 3 else PIEL_O, LINEA, 2)
    if forma == "combate":
        for s in np.linspace(0, 1, 90):                            # bandolera
            x, y = cx - 30 + 62 * s, yh + 6 + 30 * s
            ban = R.elipse(H, W, x, y, 2.6, 2.6) & cuerpo
            c[ban, :3] = MARRON
        hebilla = R.elipse(H, W, cx + 2, yh + 21, 3.5, 3)
        R.pinta(c, hebilla, ORO, LINEA, 1)
        fun = R.poligono(H, W, [(cx + 24, yh + 34), (cx + 36, yh + 34), (cx + 38, yh + 50), (cx + 26, yh + 50)])
        R.pinta(c, fun, MARRON_O, LINEA, 2)
        culata = R.poligono(H, W, [(cx + 27, yh + 27), (cx + 33, yh + 27), (cx + 34, yh + 35), (cx + 28, yh + 35)])
        R.pinta(c, culata, (120, 120, 128), LINEA, 1)
    m = cab[..., 3] > 0
    c[m] = cab[m]
    ys, xs = np.nonzero(c[..., 3])
    return Image.fromarray(c[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


def benn_frente(forma):
    """Las tres formas parten del Benn de la lámina; el Haki se nota en el aura."""
    return cortar(*BENN_FRENTE)


def benn_espalda(forma):
    return cortar(*BENN_ESPALDA)


DIBUJO = {"lucky": (lucky_frente, lucky_espalda), "benn": (benn_frente, benn_espalda)}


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
    fn_fr, fn_es = DIBUJO[clave]
    esc_fr = min(min(P["esc_frente"] / f.size[0], 56 / f.size[1]) for f in map(fn_fr, P["formas"]))
    filas = []
    for forma, cfg in P["formas"].items():
        dest = os.path.join(RAIZ, "graphics/pokemon/onepiece", cfg["carpeta"])
        os.makedirs(dest, exist_ok=True)
        # frente: misma escala en todas las formas; el aura se pinta ya reducida, dentro del recuadro
        pf = L.escalar(fn_fr(forma), esc_fr)
        fr = R.contorno(L.colocar(pf, 64, 64, abajo=1))
        if "aura" in cfg:
            fr = R.aura(fr, *cfg["aura"], nivel=cfg["nivel"], semilla=3)
        fr2 = L.colocar(fr, 64, 64, abajo=0)
        # espalda: más cerca (como las de Esmeralda), cortada solo por abajo
        pe = fn_es(forma)
        p = R.contorno(L.escalar(pe, P["esc_espalda"]))
        es = Image.new("RGBA", (128, 64), (0, 0, 0, 0))
        es.paste(p, (64 - p.size[0] // 2, 1), p)
        if "aura" in cfg:
            es = R.aura(es, *cfg["aura"], nivel=cfg["nivel"], semilla=9)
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
