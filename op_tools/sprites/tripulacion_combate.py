#!/usr/bin/env python3
"""Sprites de combate de la tripulación de Shanks (LUCKY ROUX, BENN BECKMAN, YASOPP, BONK PUNCH y
MONSTER) a partir de las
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
Uso: tripulacion_combate.py lucky|benn|yasopp|bonk|monster [--preview salida.png]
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

# Todas las formas usan el sprite de combate de la lámina ("SPRITES DE COMBATE") tal cual,
# de frente y de espaldas; la forma solo se nota en el aura, como en Shanks.
LUCKY_FRENTE = ("lucky_roux_completo", (456, 638, 592, 732))
LUCKY_ESPALDA = ("lucky_roux_completo", (611, 638, 742, 732))
BENN_FRENTE = ("benn_completo", (448, 645, 588, 750))
BENN_ESPALDA = ("benn_completo", (603, 643, 742, 750))
ROJO = ((200, 32, 40), (248, 128, 104))
MORADO = ((128, 48, 192), (216, 160, 255))
ORO = ((216, 144, 8), (255, 232, 96))
NARANJA = ((216, 88, 16), (255, 184, 72))
# Yasopp, Bonk y Monster traen en la lámina un frente y una espalda por forma: se usan tal cual
YA, BK, MO, HG = "yasopp_completo", "bonk_completo", "monster_completo", "higuma_completo"

PERSONAJES = {
    "lucky": {
        "simbolo": "LuckyRoux", "shiny": "verde_a_azul",
        # de espaldas, grande y cortado por abajo con el cuadro de texto, como Benn y Shanks:
        # no se le ven los pies
        "esc_frente": 58, "esc_espalda": 0.93,
        "formas": {
            "base": dict(carpeta="luckyroux", mapa="luckyroux"),
            "combate": dict(carpeta="luckyroux_combate", mapa="luckyroux_combate", aura=ROJO, nivel=2,
                            muestra=[(232, 168, 24)]),
            "maximo": dict(carpeta="luckyroux_maximo", mapa="luckyroux_maximo", aura=ROJO, nivel=3,
                           muestra=[(232, 168, 24)]),
        },
    },
    "benn": {
        "simbolo": "Benn", "shiny": "morado_a_verde",
        "esc_frente": 58, "esc_espalda": 0.74,
        "formas": {
            "base": dict(carpeta="benn", mapa="benn"),
            "haki": dict(carpeta="benn_haki", mapa="benn_haki", aura=MORADO, nivel=2),
            "haki_av": dict(carpeta="benn_haki_av", mapa="benn_haki_av", aura=MORADO, nivel=3),
        },
    },
    "yasopp": {
        "simbolo": "Yasopp", "shiny": "marron_a_gris",
        "esc_frente": 58, "alto_frente": 61, "esc_espalda": 0.43,
        "formas": {
            "base": dict(carpeta="yasopp", mapa="yasopp",
                         frente=(YA, (270, 233, 389, 445)), espalda=(YA, (390, 238, 506, 443))),
            "combate": dict(carpeta="yasopp_combate", mapa="yasopp_combate",
                            frente=(YA, (516, 232, 631, 445)), espalda=(YA, (632, 239, 752, 443))),
            "haki": dict(carpeta="yasopp_haki", mapa="yasopp_haki", aura=ORO, nivel=2,
                         frente=(YA, (762, 232, 880, 445)), espalda=(YA, (881, 232, 1001, 445))),
            "maximo": dict(carpeta="yasopp_maximo", mapa="yasopp_maximo", aura=ORO, nivel=3,
                           frente=(YA, (1006, 233, 1131, 445)), espalda=(YA, (1132, 233, 1250, 445))),
        },
    },
    "bonk": {
        "simbolo": "Bonk", "shiny": "marron_a_gris",
        "esc_frente": 58, "esc_espalda": 0.5,
        "formas": {
            "base": dict(carpeta="bonk", mapa="bonk",
                         frente=(BK, (34, 409, 202, 567)), espalda=(BK, (215, 409, 400, 567))),
            "combate": dict(carpeta="bonk_combate", mapa="bonk_combate", aura=NARANJA, nivel=2,
                            frente=(BK, (440, 409, 595, 567)), espalda=(BK, (624, 409, 785, 567))),
            "maximo": dict(carpeta="bonk_maximo", mapa="bonk_maximo", aura=NARANJA, nivel=3,
                           frente=(BK, (812, 405, 1006, 567)), espalda=(BK, (1007, 405, 1195, 567))),
        },
    },
    "higuma": {
        "simbolo": "Higuma", "shiny": "marron_a_gris",
        "esc_frente": 60, "alto_frente": 62, "esc_espalda": 0.31,
        "formas": {
            "base": dict(carpeta="higuma", mapa="higuma", icono=(HG, (15, 600, 128, 727)),
                         frente=(HG, (268, 156, 545, 446)), espalda=(HG, (598, 156, 905, 446))),
        },
    },
    "monster": {
        "simbolo": "Monster", "shiny": "marron_a_gris",
        "esc_frente": 60, "esc_espalda": 0.5,
        "formas": {
            "base": dict(carpeta="monster", mapa="monster",
                         frente=(MO, (37, 432, 173, 539)), espalda=(MO, (227, 428, 363, 537))),
            "combate": dict(carpeta="monster_combate", mapa="monster_combate", aura=ROJO, nivel=2,
                            frente=(MO, (407, 422, 575, 539)), espalda=(MO, (592, 418, 757, 539))),
            "maximo": dict(carpeta="monster_maximo", mapa="monster_maximo", aura=ORO, nivel=3,
                           frente=(MO, (789, 406, 990, 540)), espalda=(MO, (999, 395, 1201, 540))),
        },
    },
}


def cortar(nombre, caja, filas_sombra=10):
    """Recorta la figura de la lámina sin el fondo ni la sombra gris de los pies."""
    A = np.array(Image.open(os.path.join(REF, nombre + ".webp")).convert("RGB")).astype(int)
    x0, y0, x1, y1 = caja
    a = A[y0:y1, x0:x1]
    mx, mn = a.max(axis=2), a.min(axis=2)
    sombra = (mn > 110) & (mx - mn < (28 if filas_sombra <= 10 else 44)) & (mn < 215)
    sombra[: max(0, (y1 - y0) - filas_sombra)] = False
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


def lucky_frente(forma):
    """Las tres formas son el Lucky de la lámina tal cual (con su pistola); la forma se nota
    en el aura roja."""
    return cortar(*LUCKY_FRENTE)


def lucky_espalda(forma):
    """La espalda de la lámina tal cual (con su capa) en las tres formas."""
    return cortar(*LUCKY_ESPALDA)


def benn_frente(forma):
    """Las tres formas parten del Benn de la lámina; el Haki se nota en el aura."""
    return cortar(*BENN_FRENTE)


def benn_espalda(forma):
    return cortar(*BENN_ESPALDA)


DIBUJO = {"lucky": (lucky_frente, lucky_espalda), "benn": (benn_frente, benn_espalda)}


def de_lamina(clave):
    """Frente y espalda de cada forma con su caja de la lámina."""
    formas = PERSONAJES[clave]["formas"]
    return (lambda f: cortar(*formas[f]["frente"], filas_sombra=45),
            lambda f: cortar(*formas[f]["espalda"], filas_sombra=45))


for _c in ("yasopp", "bonk", "monster", "higuma"):
    DIBUJO[_c] = de_lamina(_c)


def shiny(cols, modo):
    out = []
    for r, g, b in cols:
        if modo == "verde_a_azul" and g > r + 30 and g > b + 20:
            r, g, b = r, int(g * 0.75), min(248, g)
        elif modo == "marron_a_gris" and r > b + 30 and g > b + 10 and r - b < 140:
            m = (r + g + b) // 3
            r, g, b = m, m, min(248, m + 24)
        elif modo == "morado_a_verde" and b > g + 50 and r > g + 20:
            r, g, b = int(g * 0.8), min(248, b), int(r * 0.7)
        out.append((r & 0xF8, g & 0xF8, b & 0xF8))
    return out


def hacer(clave, preview=None):
    P = PERSONAJES[clave]
    especie = os.path.join(RAIZ, "src/data/pokemon/species_info/gen_1_families.h")
    t = open(especie).read()
    fn_fr, fn_es = DIBUJO[clave]
    esc_fr = min(min(P["esc_frente"] / f.size[0], P.get("alto_frente", 56) / f.size[1]) for f in map(fn_fr, P["formas"]))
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
        es.paste(p, (64 - p.size[0] // 2, max(1, 64 - int(p.size[1] * 0.8))), p)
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
        filas.append((fr, es, dest))
        ruta_mapa = os.path.join(RAIZ, "graphics/object_events/pics/onepiece/%s.png" % cfg["mapa"])
        if "icono" in cfg:                           # el icono de la lámina ("Icono / Menú")
            ic = L.reducir(R.contorno(L.reducir(cortar(*cfg["icono"], filas_sombra=0), 30, 30, margen=0)), 32, 32, margen=1)
            n = LC.guardar_icono(ic, dest)
            simbolo = "gMonIcon_OP_%s" % P["simbolo"]
            m = re.search(r"\.iconSprite = %s,\s*\.iconPalIndex = \d+" % simbolo, t)
            if m:
                t = t[:m.start()] + re.sub(r"iconPalIndex = \d+", "iconPalIndex = %d" % n, m.group(0)) + t[m.end():]
            print(clave, forma, "-> icono de la lámina con la paleta", n)
            continue
        if not os.path.exists(ruta_mapa) or Image.open(ruta_mapa).size[1] != 32:
            print(clave, forma, "(sin icono todavía: falta su muñeco del mapa)")
            continue
        mapa = Image.open(ruta_mapa).convert("RGBA")
        if mapa.size[0] == 144:                      # muñeco de 16x32: centrado en el icono
            ic = Image.new("RGBA", (32, 32), mapa.getpixel((0, 0)))
            ic.paste(mapa.crop((0, 0, 16, 32)), (8, 0))
        else:
            ic = mapa.crop((0, 0, 32, 32))
        px = np.array(ic)
        px[..., 3] = np.where((px[..., :3] == np.array(mapa.getpixel((0, 0)))[:3]).all(axis=2), 0, 255)
        n = LC.guardar_icono(Image.fromarray(px, "RGBA"), dest)
        suf = "".join(p.capitalize() for p in forma.split("_")) if forma != "base" else ""
        simbolo = "gMonIcon_OP_%s%s" % (P["simbolo"], suf)
        m = re.search(r"\.iconSprite = %s,\s*\.iconPalIndex = \d+" % simbolo, t)
        if m:
            t = t[:m.start()] + re.sub(r"iconPalIndex = \d+", "iconPalIndex = %d" % n, m.group(0)) + t[m.end():]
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
            if os.path.exists(os.path.join(dest, "icon.png")):
                c.paste(Image.open(os.path.join(dest, "icon.png")).convert("RGB").crop((0, 0, 32, 32)).resize((96, 96), 0), (i * 280 + 80, 272))
        c.save(preview)


if __name__ == "__main__":
    hacer(sys.argv[1], sys.argv[-1] if "--preview" in sys.argv else None)
