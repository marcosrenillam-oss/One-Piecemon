#!/usr/bin/env python3
"""SEÑOR DE LA COSTA a partir de la lámina dibujada por el usuario
(op_tools/sprites/referencias/rey_marino_usuario.png).

Recorta cada dibujo de la lámina, quita el fondo y lo reduce a la GBA:
  anim_front.png  64x128  frente rival (2 fotogramas: boca cerrada y rugido)
  back.png        64x64   espalda
  icon.png        32x64   icono del equipo (2 fotogramas)
  overworld.png   192x32  en el agua: abajo x2, arriba x2, izquierda x2 (la derecha es el espejo)
  normal.pal, shiny.pal, overworld_normal.pal, overworld_shiny.pal
  ../mordisco/front.png   viñeta de la escena del mordisco (el monstruo rugiendo)
Sustituye a op_tools/sprites/rey_marino.py (el dibujo hecho por código).
"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import desde_lamina as L

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DEST = os.path.join(RAIZ, "graphics/pokemon/onepiece/senor_costa")
LAMINA = os.path.join(RAIZ, "op_tools/sprites/referencias/rey_marino_usuario.png")
FONDOS = [(178, 229, 206), (205, 237, 215)]
TRANSP = (152, 208, 160)

# cajas (x0, y0, x1, y1) en la lámina de 1536x1024
FRENTE = (1065, 70, 1520, 425)
ESPALDA = (820, 368, 1248, 705)
ESPALDA_FUERA = (1070, 368, 1248, 422)     # el agua del frente, que se cuela en la caja
ANIM = [(20, 800, 185, 985), (185, 800, 350, 985), (350, 800, 510, 985),
        (510, 800, 670, 985), (670, 800, 830, 985), (830, 800, 992, 985)]
ICONO = (1015, 795, 1235, 985)
COLS = [(182, 362), (382, 562), (582, 762)]
FILAS = {"abajo": (78, 228), "arriba": (236, 380), "izquierda": (390, 530), "derecha": (540, 680)}


def celda(fila, col):
    (x0, x1), (y0, y1) = COLS[col], FILAS[fila]
    return (x0, y0, x1, y1)


def shiny(cols):
    """Variante rara: piel verde azulada y aletas doradas."""
    out = []
    for r, g, b in cols:
        if r > g + 10 and r > b:            # marrones/arena -> verde azulado
            out.append(((r * 5 // 10) & 0xF8, (g * 9 // 10 + 16) & 0xF8, min(255, b + 24) & 0xF8))
        else:
            out.append((r, g, b))
    return out


def main():
    lam = Image.open(LAMINA)
    os.makedirs(DEST, exist_ok=True)
    # combate
    fr = L.reducir(L.recortar(lam, FRENTE, FONDOS), 64, 64, margen=1)
    fr2 = fr                         # mismo encuadre en los dos fotogramas (sin saltos)
    lam_es = lam.convert("RGB").copy()
    lam_es.paste(FONDOS[0], ESPALDA_FUERA)
    es = L.reducir(L.recortar(lam_es, ESPALDA, FONDOS), 64, 64, margen=1)
    pal = L.paleta_comun([fr, fr2, es])
    L.guardar(np.vstack([L.indexar(fr, pal), L.indexar(fr2, pal)]), TRANSP, pal, os.path.join(DEST, "anim_front.png"))
    L.guardar(L.indexar(es, pal), TRANSP, pal, os.path.join(DEST, "back.png"))
    L.jasc(os.path.join(DEST, "normal.pal"), [TRANSP] + pal)
    L.jasc(os.path.join(DEST, "shiny.pal"), [TRANSP] + shiny(pal))
    # icono: con la paleta de iconos del juego que mejor le encaja
    ic = L.reducir(L.recortar(lam, ICONO, FONDOS), 32, 30, margen=0)
    mejor = None
    for n in (2, 5):                 # las que tienen marrones (la gris gana en distancia pero lo apaga)
        cand = [tuple(map(int, l.split())) for l in open(os.path.join(RAIZ, "graphics/pokemon/icon_palettes/pal%d.pal" % n)).read().split("\n")[3:19]]
        a = np.array(ic).astype(int); m = a[..., 3] > 0
        d = ((a[m][:, None, :3] - np.array(cand[1:])[None]) ** 2).sum(axis=2).min(axis=1).sum()
        if mejor is None or d < mejor[0]:
            mejor = (d, n, cand)
    _, ICON_PAL, ip = mejor
    print("icono con la paleta", ICON_PAL)
    especie = os.path.join(RAIZ, "src/data/pokemon/species_info/gen_1_families.h")
    t = open(especie).read()
    i = t.index(".iconSprite = gMonIcon_OP_SenorCosta,")
    j = t.index(".iconPalIndex = ", i)
    k = t.index(",", j)
    open(especie, "w").write(t[:j] + ".iconPalIndex = %d" % ICON_PAL + t[k:])
    ic0 = Image.new("RGBA", (32, 32)); ic0.paste(ic, (0, 2))
    ic1 = Image.new("RGBA", (32, 32)); ic1.paste(ic, (0, 1))
    L.guardar(np.vstack([L.indexar(ic0, ip[1:]), L.indexar(ic1, ip[1:])]), ip[0], ip[1:], os.path.join(DEST, "icon.png"))
    # en el mapa (agua incluida, como los Pokémon que te siguen al surfear)
    ow = []
    for fila in ("abajo", "arriba", "izquierda"):
        for col in (0, 2):
            ow.append(L.reducir(L.recortar(lam, celda(fila, col), FONDOS), 32, 32, margen=0))
    opal = L.paleta_comun(ow)
    L.guardar(np.hstack([L.indexar(o, opal) for o in ow]), TRANSP, opal, os.path.join(DEST, "overworld.png"))
    L.jasc(os.path.join(DEST, "overworld_normal.pal"), [TRANSP] + opal)
    L.jasc(os.path.join(DEST, "overworld_shiny.pal"), [TRANSP] + shiny(opal))
    # viñeta de la escena del mordisco: el monstruo rugiendo con las fauces abiertas
    mo = L.reducir(L.recortar(lam, ANIM[3], FONDOS), 64, 64, margen=2)
    mpal = L.paleta_comun([mo])
    md = os.path.join(RAIZ, "graphics/pokemon/onepiece/mordisco")
    L.guardar(L.indexar(mo, mpal), TRANSP, mpal, os.path.join(md, "front.png"))
    L.jasc(os.path.join(md, "normal.pal"), [TRANSP] + mpal)
    print("Señor de la Costa (lámina del usuario) ->", DEST)
    if "--preview" in sys.argv:
        S = sys.argv[-1]
        c = Image.new("RGB", (64 * 4 * 3 + 32 * 4 + 40, 64 * 4 + 32 * 4 + 20), TRANSP)
        a = Image.open(os.path.join(DEST, "anim_front.png")).convert("RGB")
        c.paste(a.crop((0, 0, 64, 64)).resize((256, 256), 0), (0, 0))
        c.paste(a.crop((0, 64, 64, 128)).resize((256, 256), 0), (266, 0))
        c.paste(Image.open(os.path.join(DEST, "back.png")).convert("RGB").resize((256, 256), 0), (532, 0))
        c.paste(Image.open(os.path.join(DEST, "icon.png")).convert("RGB").resize((128, 256), 0), (798, 0))
        c.paste(Image.open(os.path.join(DEST, "overworld.png")).convert("RGB").resize((768, 128), 0), (0, 266))
        c.save(S)


if __name__ == "__main__":
    main()
