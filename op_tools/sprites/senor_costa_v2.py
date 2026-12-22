#!/usr/bin/env python3
"""SEÑOR DE LA COSTA desde las láminas nuevas del usuario:
  op_tools/sprites/referencias/senor_costa_completo.webp  (combate y recursos)
  op_tools/sprites/referencias/senor_costa_mapa.webp      (en el agua, 4 direcciones x 3)

Recorta cada dibujo tal cual (sin rediseñar), quita el fondo crema y lo reduce a la GBA:
  anim_front.png  64x128  frente (2 fotogramas iguales: sin saltos)
  back.png        64x64   espalda (grande, cortada por abajo) + back_lados.png (lo que sale por los lados)
  icon.png        32x64   icono (2 fotogramas)
  overworld.png   384x64  en el agua, 64x64 como los Pokémon grandes que te siguen:
                          abajo x2, arriba x2, izquierda x2 (la derecha es su espejo)
  normal.pal, shiny.pal, overworld_normal.pal, overworld_shiny.pal
Sustituye a rey_marino_usuario.py.
"""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import desde_lamina as L
import rey_marino_usuario as V1

RAIZ = V1.RAIZ
DEST = V1.DEST
REF = os.path.join(RAIZ, "op_tools/sprites/referencias")
TRANSP = V1.TRANSP

FRENTE = (270, 148, 592, 462)
ESPALDA = (594, 148, 906, 462)
ICONO = (8, 590, 255, 738)
# celdas de la lámina del mapa: columnas (paso, neutro, paso opuesto) y filas
COLS = [(282, 680), (690, 1095), (1105, 1524)]
FILAS = {"abajo": (184, 381), "arriba": (390, 577), "derecha": (587, 779), "izquierda": (789, 994)}


def corte(lam, caja):
    return L.recortar(lam, caja, None, tolerancia=28, desde_borde=True)


def main():
    lam = Image.open(os.path.join(REF, "senor_costa_completo.webp")).convert("RGB")
    os.makedirs(DEST, exist_ok=True)
    fr = L.reducir(corte(lam, FRENTE), 64, 64, margen=0)
    # espalda: más grande, como las de la tripulación: entera por arriba y cortada por abajo
    # (el agua) con el cuadro de texto; lo que sale por los lados va a back_lados.png
    pe = corte(lam, ESPALDA)
    pe = L.escalar(pe, 79 / pe.size[1])
    es = Image.new("RGBA", (128, 64), (0, 0, 0, 0))
    es.paste(pe, (64 - pe.size[0] // 2, 64 - int(pe.size[1] * 0.8)), pe)
    pal = L.paleta_comun([fr, es])
    L.guardar(np.vstack([L.indexar(fr, pal), L.indexar(fr, pal)]), TRANSP, pal, os.path.join(DEST, "anim_front.png"))
    idx = L.indexar(es, pal)
    L.guardar(np.ascontiguousarray(idx[:, 32:96]), TRANSP, pal, os.path.join(DEST, "back.png"))
    L.guardar(np.vstack([idx[:, :32], idx[:, 96:]]), TRANSP, pal, os.path.join(DEST, "back_lados.png"))
    L.jasc(os.path.join(DEST, "normal.pal"), [TRANSP] + pal)
    L.jasc(os.path.join(DEST, "shiny.pal"), [TRANSP] + V1.shiny(pal))

    # icono con la paleta de iconos del juego que mejor le encaja
    ic = L.reducir(corte(lam, ICONO), 32, 30, margen=0)
    mejor = None
    for n in (2, 5):
        cand = [tuple(map(int, l.split())) for l in open(os.path.join(RAIZ, "graphics/pokemon/icon_palettes/pal%d.pal" % n)).read().split("\n")[3:19]]
        a = np.array(ic).astype(int); m = a[..., 3] > 0
        d = ((a[m][:, None, :3] - np.array(cand[1:])[None]) ** 2).sum(axis=2).min(axis=1).sum()
        if mejor is None or d < mejor[0]:
            mejor = (d, n, cand)
    _, ICON_PAL, ip = mejor
    especie = os.path.join(RAIZ, "src/data/pokemon/species_info/gen_1_families.h")
    t = open(especie).read()
    i = t.index(".iconSprite = gMonIcon_OP_SenorCosta,")
    j = t.index(".iconPalIndex = ", i)
    k = t.index(",", j)
    t = t[:j] + ".iconPalIndex = %d" % ICON_PAL + t[k:]
    # en el mapa: 64x64
    i = t.index("sPicTable_OP_SenorCosta,")
    j = t.index("SIZE_", i)
    k = t.index(",", j)
    t = t[:j] + "SIZE_64x64" + t[k:]
    open(especie, "w").write(t)
    ic0 = Image.new("RGBA", (32, 32)); ic0.paste(ic, (0, 2))
    ic1 = Image.new("RGBA", (32, 32)); ic1.paste(ic, (0, 1))
    L.guardar(np.vstack([L.indexar(ic0, ip[1:]), L.indexar(ic1, ip[1:])]), ip[0], ip[1:], os.path.join(DEST, "icon.png"))

    mapa = Image.open(os.path.join(REF, "senor_costa_mapa.webp")).convert("RGB")
    piezas = []
    for fila in ("abajo", "arriba", "izquierda"):
        for col in (0, 2):
            (x0, x1), (y0, y1) = COLS[col], FILAS[fila]
            piezas.append(corte(mapa, (x0, y0, x1, y1)))
    esc = min(min(62 / p.size[0], 62 / p.size[1]) for p in piezas)
    ow = [L.colocar(L.escalar(p, esc), 64, 64, abajo=1) for p in piezas]
    opal = L.paleta_comun(ow)
    L.guardar(np.hstack([L.indexar(o, opal) for o in ow]), TRANSP, opal, os.path.join(DEST, "overworld.png"))
    L.jasc(os.path.join(DEST, "overworld_normal.pal"), [TRANSP] + opal)
    L.jasc(os.path.join(DEST, "overworld_shiny.pal"), [TRANSP] + V1.shiny(opal))
    for ruta, viejo, nuevo in (
            ("src/data/graphics/pokemon.h", 'senor_costa/overworld.png", ".4bpp", "-mwidth 4 -mheight 4"',
             'senor_costa/overworld.png", ".4bpp", "-mwidth 8 -mheight 8"'),
            ("src/data/object_events/object_event_pic_tables_followers.h",
             "overworld_ascending_frames(gObjectEventPic_OP_SenorCosta, 4, 4)",
             "overworld_ascending_frames(gObjectEventPic_OP_SenorCosta, 8, 8)")):
        p = os.path.join(RAIZ, ruta)
        s = open(p).read()
        if viejo in s:
            open(p, "w").write(s.replace(viejo, nuevo))

    print("Señor de la Costa v2 ->", DEST, "(icono paleta %d)" % ICON_PAL)
    if "--preview" in sys.argv:
        S = sys.argv[-1]
        c = Image.new("RGB", (64 * 4 * 3 + 40, 64 * 4 + 64 * 3 + 20), (200, 220, 200))
        a = Image.open(os.path.join(DEST, "anim_front.png")).convert("RGB")
        c.paste(a.crop((0, 0, 64, 64)).resize((256, 256), 0), (0, 0))
        c.paste(Image.open(os.path.join(DEST, "back.png")).convert("RGB").resize((256, 256), 0), (266, 0))
        c.paste(Image.open(os.path.join(DEST, "back_lados.png")).convert("RGB").resize((128, 512), 0), (532, 0))
        c.paste(Image.open(os.path.join(DEST, "overworld.png")).convert("RGB").resize((384 * 2, 128), 0), (0, 266))
        c.paste(Image.open(os.path.join(DEST, "icon.png")).convert("RGB").resize((64, 128), 0), (0, 266 + 136))
        c.save(S)


if __name__ == "__main__":
    main()
