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
        "esc_frente": 62, "esc_espalda": 0.72,
        "formas": {
            "base": dict(carpeta="luckyroux", mapa="luckyroux"),
            "combate": dict(carpeta="luckyroux_combate", mapa="luckyroux_combate"),
            "maximo": dict(carpeta="luckyroux_maximo", mapa="luckyroux_maximo", aura=ROJO, nivel=1,
                           muestra=[(232, 168, 24), (14, 16, 30), (64, 70, 112)]),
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


EJE_LUCKY = 45.5          # centro del cuerpo de Lucky en la lámina


def lucky_cuerpo():
    """El Lucky de la lámina con los dos brazos: su lado izquierdo (brazo doblado, puño en la
    cadera) se refleja al derecho; la cara se queda como la dibujó el usuario. Así cabe grande
    en el recuadro, sin el brazo estirado que lo hacía diminuto."""
    a = np.array(cortar(*LUCKY_FRENTE))
    H, W = a.shape[:2]
    Wn = int(2 * EJE_LUCKY) + 2
    b = np.zeros((H, Wn, 4), np.uint8)
    b[:, :min(W, Wn)] = a[:, :min(W, Wn)]
    cara = R.elipse(H, Wn, 46, 19, 27, 20)
    for x in range(int(EJE_LUCKY) + 1, Wn):
        xs = int(round(2 * EJE_LUCKY - x))
        for y in range(H):
            if cara[y, x] and x < W and a[y, x, 3]:
                continue
            b[y, x] = a[y, xs]
    ys, xs = np.nonzero(b[..., 3])
    return b[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def _pistola():
    """La pistola de la lámina (sin la mano), girada para llevarla colgando junto a la pierna."""
    a = np.array(cortar(*LUCKY_FRENTE))[18:40, 88:]
    r, g, b = (a[..., k].astype(int) for k in range(3))
    piel = (r > 200) & (g > 130) & (b > 70) & (r - b > 60)
    a[piel, 3] = 0
    ys, xs = np.nonzero(a[..., 3])
    a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return np.rot90(a, -1)


def lucky_frente(forma):
    """Base: los puños en la cadera; Combate: además la pistola en la mano, apuntando al suelo;
    Máximo: la capa negra de capitán con charreteras doradas (lámina de formas)."""
    a = lucky_cuerpo()
    H, W = a.shape[:2]
    if forma in ("combate", "maximo"):
        g = _pistola()
        gh, gw = g.shape[:2]
        b = np.zeros((H, W + 8, 4), np.uint8)
        b[:, :W] = a
        x0, y0 = W - 16, 34
        m = g[..., 3] > 0
        zona = b[y0:y0 + gh, x0:x0 + gw]
        zona[m[:zona.shape[0], :zona.shape[1]]] = g[:zona.shape[0], :zona.shape[1]][m[:zona.shape[0], :zona.shape[1]]]
        # la mano por encima de la culata
        mano = a[y0:y0 + 14, x0:min(W, x0 + gw)]
        mm = mano[..., 3] > 0
        b[y0:y0 + 14, x0:min(W, x0 + gw)][mm] = mano[mm]
        a = b
        H, W = a.shape[:2]
    if forma == "maximo":
        pad = 5
        b = np.zeros((H + 2, W + 2 * pad, 4), np.uint8)
        b[2:, pad:pad + W] = a
        a = b
        H, W = a.shape[:2]
        cx = EJE_LUCKY + pad
        c = np.zeros_like(a)
        capa = R.poligono(H, W, [(cx - 30, 16), (cx + 30, 16), (cx + 50, H - 8), (cx + 46, H - 1),
                                 (cx - 46, H - 1), (cx - 50, H - 8)])
        yy, xx = np.mgrid[:H, :W]
        R.pinta(c, capa, lambda y, x: CAPA_C if (abs(x - cx) * 2 + y) % 19 < 2 else (CAPA_O if abs(x - cx) > 38 else CAPA), LINEA, 2)
        m = a[..., 3] > 0
        c[m] = a[m]
        for sx in (-1, 1):                    # charreteras doradas con flecos
            hx = cx + sx * 37
            hom = R.elipse(H, W, hx, 30, 7, 3.5)
            R.pinta(c, hom, lambda y, x: (252, 224, 120) if y < 29 else (ORO if y < 32 else ORO_O), LINEA, 1)
            for k in range(-4, 5, 2):
                X = int(round(hx + k))
                c[33:37, X, :3] = ORO
                c[36, X, :3] = ORO_O
                c[33:37, X, 3] = 255
        a = c
    return Image.fromarray(a, "RGBA")


def lucky_espalda(forma):
    """El mismo cuerpo del frente visto por detrás: la cabeza con el pañuelo de rayas y su nudo, la nuca y el pelo, la
    camiseta de rayas y los puños en la cadera; Combate lleva la pistola en la mano y Máximo la
    capa negra con el cuello y las charreteras doradas (como la espalda de la lámina)."""
    a = np.array(lucky_frente("base" if forma == "maximo" else forma)).copy()
    H, W = a.shape[:2]
    a = a[:, ::-1].copy()                     # de espaldas, la mano de la pistola cambia de lado
    cx = W - 1 - EJE_LUCKY
    if forma == "maximo":
        # la capa negra de la lámina tapa la espalda y los brazos; arriba, el cuello dorado
        pad = 6
        b = np.zeros((H, W + 2 * pad, 4), np.uint8)
        b[:, pad:pad + W] = a
        a, W, cx = b, W + 2 * pad, cx + pad
        yy, xx = np.mgrid[:H, :W]
        bajo = H - 9                           # el bajo de la capa: se ven los zapatos debajo
        ancho = 43 + (yy - 30) * 0.32
        ondas = bajo + 2.0 * np.abs(np.sin((xx - cx) * np.pi / 10))
        capa = (yy >= 30) & (np.abs(xx - cx) <= ancho) & (yy <= ondas)
        capa &= ~((yy < 40) & (np.abs(xx - cx) > 32 + (yy - 30) * 1.6))   # hombros redondos

        def tela(y, x):
            k = int(x - cx + 5.5)
            d = k % 13
            arranque = 44 + (k // 13 % 3) * 5     # cada pliegue empieza a una altura
            if y > arranque and d in (0, 1):
                return (14, 16, 30)            # pliegues
            if y > arranque + 2 and d == 2:
                return (64, 70, 112)
            return CAPA_O if abs(x - cx) > 38 + (y - 30) * 0.32 else CAPA
        R.pinta(a, capa, tela, LINEA, 2)
        cuello = R.elipse(H, W, cx, 32, 38, 5) & (np.mgrid[:H, :W][0] >= 29)
        R.pinta(a, cuello, lambda y, x: (248, 216, 88) if y < 31 else ((232, 168, 24) if y < 34 else (168, 104, 16)), LINEA, 1)
        for sx in (-1, 1):
            for k in range(-4, 5, 2):
                X = int(round(cx + sx * 35 + k))
                a[36:41, X, :3] = ORO
                a[40, X, :3] = ORO_O
                a[36:41, X, 3] = 255
    r, g, b = (a[..., k].astype(int) for k in range(3))
    op = a[..., 3] > 0
    cab = R.elipse(H, W, cx, 19, 27, 20) & op
    yy, xx = np.mgrid[:H, :W]
    camiseta = ((g > r + 25) | ((r > 215) & (g > 215) & (b > 190))) & (yy > 15)
    cab &= ~camiseta
    # que la cabeza sea una sola mancha redonda
    cab = R.elipse(H, W, cx, 19, 26, 19) & (op | R.elipse(H, W, cx, 19, 25, 18))
    cab &= ~(camiseta & (yy > 30))

    def color(y, x):
        if y < 27:                            # el pañuelo tapa toda la parte de arriba
            claro = int((x - cx + 200) // 6) % 2 == 0
            lat = abs(x - cx) > 19 or y > 23
            if claro:
                return BLANCO_O if lat else BLANCO
            return VERDE_O if lat else VERDE
        if y < 33:                            # pelo oscuro bajo el pañuelo
            return (88, 64, 52) if (x * 2 + y) % 7 == 0 else (52, 38, 34)
        return PIEL_O if abs(x - cx) > 17 or y > 37 else PIEL
    R.pinta(a, cab, color, LINEA, 2)
    a[cab & (yy == 27), :3] = LINEA
    # nudo del pañuelo a un lado (en la lámina lo lleva en el lado izquierdo), con las puntas
    kx = int(round(cx + 22))
    for dx, ln in ((0, 7), (3, 6)):
        for s in range(ln):
            X0 = kx + dx + s // 3
            for w in range(3):
                X = X0 + w - 1
                a[24 + s, X, :3] = LINEA if w != 1 and s < ln - 1 else (VERDE if (s // 2) % 2 else BLANCO)
                a[24 + s, X, 3] = 255
    nudo = R.elipse(H, W, kx, 24, 3.5, 3)
    R.pinta(a, nudo, VERDE, LINEA, 1)
    # pliegue de la nuca
    for x in range(int(cx) - 12, int(cx) + 13):
        y = 38 - int(round(((x - cx) / 12) ** 2 * 2))
        if cab[y, x]:
            a[y, x, :3] = PIEL_O
    return Image.fromarray(a, "RGBA")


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
        imgs = [fr, fr, es]
        if cfg.get("muestra"):                 # colores pequeños que no deben perderse (oro, pliegues)
            m = np.zeros((24, 24 * len(cfg["muestra"]), 4), np.uint8)
            for k, col in enumerate(cfg["muestra"]):
                m[:, 24 * k:24 * k + 24] = list(col) + [255]
            imgs.append(Image.fromarray(m, "RGBA"))
        pal = L.paleta_croma(imgs)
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
