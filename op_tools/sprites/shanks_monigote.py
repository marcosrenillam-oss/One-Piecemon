#!/usr/bin/env python3
"""SHANKS en el mapa como un muñeco de Pokémon Esmeralda (láminas del usuario:
op_tools/sprites/referencias/shanks_combate_formas.webp, "Sprites overworld", y
shanks_formas_resumen.webp).

No es un recorte de la lámina: el cuerpo es el de STEVEN (un adulto de Esmeralda, con
sus 9 fotogramas de andar), y encima se pinta a Shanks píxel a píxel:
  - la cabeza entera: pelo rojo despeinado que cae por los lados, la cara y las tres
    cicatrices sobre el ojo izquierdo (plantillas CABEZA),
  - la capa negra que cuelga de los hombros (de frente tapa los brazos; de espaldas
    lo tapa todo; de lado cae por detrás),
  - camisa blanca abierta, pantalón marrón con fajín y sandalias.

Las 4 formas (lámina: Base, Haki, Haki Avanzado, Emperador) comparten el muñeco y se
diferencian por el aura de Haki que lo rodea y cambia en cada fotograma:
  base       sin aura
  haki       chispas rojas a los lados
  haki_av    chispas + anillo rojo discontinuo alrededor de la cabeza
  emperador  chispas + anillo alrededor de todo el cuerpo + vetas rojas en la capa

Escribe en graphics/object_events/pics/onepiece/ shanks_<forma>.png (lienzo de 32x32,
9 fotogramas en el orden de Esmeralda: 0 abajo, 1 arriba, 2 izquierda, 3-4 andar abajo,
5-6 arriba, 7-8 izquierda) y en graphics/object_events/palettes/onepiece/ su .pal.
El NPC de Villa Foosha usa la forma base.
"""
import os, sys
import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
STEVEN = os.path.join(RAIZ, "graphics/object_events/pics/people/steven.png")
PICS = os.path.join(RAIZ, "graphics/object_events/pics/onepiece")
PALS = os.path.join(RAIZ, "graphics/object_events/palettes/onepiece")

# índices de la paleta de Shanks
T, PIEL1, PIEL2, PIEL3, PIEL_OSC = 0, 1, 2, 3, 4
ROJO_CL, ROJO, ROJO_OSC = 5, 6, 7
CAPA_CL, CAPA = 8, 9
PANT, PANT_OSC, SANDALIA = 10, 11, 12
BLANCO_SOM, BLANCO, NEGRO = 13, 14, 15

PALETA = {
    "base": [(115, 197, 164), (255, 213, 180), (248, 184, 136), (216, 136, 96), (120, 64, 48),
             (248, 112, 88), (216, 40, 48), (112, 16, 32),
             (88, 88, 112), (48, 48, 64),
             (168, 120, 72), (104, 64, 40), (232, 160, 64),
             (200, 200, 216), (248, 248, 248), (16, 16, 24)],
}
PALETA["haki"] = list(PALETA["base"])
PALETA["haki_av"] = list(PALETA["base"])
PALETA["emperador"] = list(PALETA["base"])
PALETA["emperador"][CAPA_CL] = (120, 24, 40)       # la capa del Emperador tiene vetas rojas
PALETA["emperador"][CAPA] = (40, 32, 48)

# Plantillas de la cabeza (16 de ancho). R/r/l pelo oscuro/medio/claro, 1-4 piel,
# k ojo, S cicatriz, '.' vacío, '_' deja lo que hay debajo (el cuello y el cuerpo).
COD = {"R": ROJO_OSC, "r": ROJO, "l": ROJO_CL, "1": PIEL1, "2": PIEL2, "3": PIEL3, "4": PIEL_OSC,
       "k": NEGRO, "S": ROJO_OSC, ".": T}
CABEZA = {
    "frente": (10, [
        "....RRRRRRRR....",
        "..RRrrrlllrrRR..",
        ".RrrrlllrrrlrrR.",
        ".RrrllrrrrrrllR.",
        "RrrlrrrrrrrrrlrR",
        "RrrrRrr1Rrr1RrrR",
        "RrrR1r111rS1RrrR",
        "RrR11k1111k11RrR",
        "RrR21k1111k12RrR",
        ".RR2211111S22RR.",
        ".Rr4322222334rR.",
        "_Rr__________rR_",
        "__R__________R__",
    ]),
    "espalda": (10, [
        "....RRRRRRRR....",
        "..RRrrlllrrrRR..",
        ".RrrllllllrrrrR.",
        ".RrlllrrrrrrrrR.",
        "RrrllrrrrrrrrrrR",
        "RrrlrrrrrrrrrrrR",
        "RrrrrrrrrrrrrrrR",
        "RrrrrRrrrrRrrrrR",
        "RrrrrRrrrrRrrrrR",
        ".RrrRrrrrrrRrrR.",
        ".RRrrRRrrRRrrRR.",
        "__RR__RR__RR_R__",
    ]),
    "lado": (10, [
        "......RRRRR.....",
        "....RRrllrrRR...",
        "...RrllllrrrrR..",
        "..RrllrrrrrrrrR.",
        ".RrlrrrrrrrrrrR.",
        ".RrrrRrrrrrlrrrR",
        "Rrr1r1RrrrrrrrrR",
        ".R11111RrrrrrrrR",
        "4111k11RrrrrrrR.",
        ".411k11RrrrrrrR.",
        ".422223RrrRrrR..",
        "..43333RrRrrR...",
        "__________RR____",
    ]),
}
VISTA = {0: "frente", 1: "espalda", 2: "lado", 3: "frente", 4: "frente", 5: "espalda", 6: "espalda", 7: "lado", 8: "lado"}


def steven():
    a = np.array(Image.open(STEVEN))
    return [a[:, f * 16:(f + 1) * 16].copy() for f in range(9)]


def borde(c, y, x):
    """¿El píxel toca el vacío (o el borde del lienzo)?"""
    h, w = c.shape
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        yy, xx = y + dy, x + dx
        if yy < 0 or yy >= h or xx < 0 or xx >= w or c[yy, xx] == 0:
            return True
    return False


def cuerpo(s, vista):
    """Recolorea el cuerpo de Steven (sin la cabeza) con la ropa de Shanks."""
    c = np.zeros_like(s)
    filas = [y for y in range(32) if (s[y] == 15).any()]
    ini = filas[0]                              # primera fila con negro: el cuello de la chaqueta
    fin = max(y for y in range(32) if s[y].any())
    for y in range(ini, fin + 1):
        for x in range(16):
            v = s[y, x]
            if v == 0:
                continue
            if v in (1, 2, 3, 4):
                n = v
            elif v in (14, 8):
                n = BLANCO
            elif v == 9:
                n = BLANCO_SOM
            elif v == 10:
                n = PIEL2 if vista == "frente" else BLANCO       # el pecho que deja ver la camisa abierta
            elif v == 15:
                n = NEGRO if borde(s, y, x) else CAPA
            elif v == 13:
                n = CAPA
            elif v == 12:
                n = CAPA_CL
            elif v == 11:
                n = CAPA_CL
            else:
                n = CAPA
            if y >= fin - 1 and v in (12, 13):                # sandalias
                n = SANDALIA if v == 12 else PIEL3
            elif fin - 4 <= y <= fin - 2 and v in (15, 13, 12) and not (v == 15 and borde(s, y, x)):
                n = {15: PANT, 13: PANT_OSC, 12: PANT}[v]      # pantalón marrón
            if y == fin - 4 and v == 13 and vista != "espalda":
                n = PANT_OSC                                    # el fajín
            c[y, x] = n
    return c, ini, fin


def capa(c, vista, ini, fin):
    """La capa negra que cuelga de los hombros."""
    if vista == "frente":
        for y in range(ini + 1, fin - 1):
            for x in (1, 2, 3, 12, 13, 14):
                ext = x in (1, 14)
                c[y, x] = NEGRO if ext or y == fin - 2 else (CAPA_CL if x in (2, 13) else CAPA)
            for x in (0, 15):
                c[y, x] = T
        for x in (4, 11):                     # el borde de la capa contra la camisa
            for y in range(ini + 1, fin - 1):
                if c[y, x] in (PIEL1, PIEL2, PIEL3, PIEL_OSC):
                    c[y, x] = NEGRO
    elif vista == "espalda":
        for y in range(ini, fin - 1):
            a0, a1 = (2, 13) if y == ini else (1, 14)          # los hombros, y luego cae ancha
            c[y, 0] = c[y, 15] = T
            if y == ini:
                c[y, 1] = c[y, 14] = T
            for x in range(a0, a1 + 1):
                ext = x in (a0, a1) or y == fin - 2
                c[y, x] = NEGRO if ext else (CAPA_CL if x in (4, 11) and y > ini + 1 or y == ini + 1 else CAPA)
    else:                                     # de lado (mira a la izquierda): la capa cae por detrás
        xs = [x for x in range(16) if c[ini:fin + 1, x].any()]
        x0 = (min(xs) + max(xs)) // 2 + 1
        for y in range(ini + 1, fin - 1):
            for x in range(x0, min(16, x0 + 5)):
                ext = x == x0 + 4 or y == fin - 2
                c[y, x] = NEGRO if ext else (CAPA_CL if x == x0 + 1 else CAPA)
            c[y, x0 - 1] = NEGRO if c[y, x0 - 1] in (CAPA, CAPA_CL, NEGRO) else c[y, x0 - 1]
    return c


def cabeza(c, vista, arriba):
    """Pinta la plantilla desde la fila donde empieza la cabeza de Steven (al andar baja 1)."""
    _, filas = CABEZA[vista]
    y0 = arriba
    for dy, fila in enumerate(filas):
        assert len(fila) == 16, (vista, dy, fila)
        for x, ch in enumerate(fila):
            if ch == "_":
                continue
            c[y0 + dy, x] = COD[ch]
    return c


def shanks_16():
    """Los 9 fotogramas de 16x32 de Shanks base."""
    out = []
    for f, s in enumerate(steven()):
        vista = VISTA[f]
        c, ini, fin = cuerpo(s, vista)
        c = capa(c, vista, ini, fin)
        c = cabeza(c, vista, min(y for y in range(32) if s[y].any()))
        out.append(c)
    return out


def aura(c, forma, f):
    """El Haki en el lienzo de 32x32 (cambia con el fotograma)."""
    if forma == "base":
        return c
    rng = np.random.default_rng(f * 7 + len(forma))
    fig = c != T
    ys, xs = np.nonzero(fig)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    # chispas: rayitos rojos en zigzag a los lados
    for lado in (-1, 1):
        bx = (x0 - 3) if lado < 0 else (x1 + 3)
        by = int(rng.integers(y0 + 2, y0 + 10))
        for k in range(5):
            x = bx + (k % 2) * lado
            y = by + k
            if 0 <= x < 32 and 0 <= y < 32 and c[y, x] == T:
                c[y, x] = ROJO if k % 2 else ROJO_CL
    if forma in ("haki_av", "emperador"):
        # anillo discontinuo: alrededor de la cabeza (Haki Avanzado) o de todo el cuerpo (Emperador)
        alto = (y1 - y0) if forma == "emperador" else 13
        cy, cx = y0 + alto / 2, (x0 + x1) / 2
        ry, rx = alto / 2 + 2, (x1 - x0) / 2 + 3
        for t in range(0, 360, 6):
            if (t // 18 + f) % 2:
                continue
            ang = np.radians(t)
            y, x = int(round(cy + ry * np.sin(ang))), int(round(cx + rx * np.cos(ang)))
            if 0 <= x < 32 and 0 <= y < 32 and c[y, x] == T:
                c[y, x] = ROJO
    if forma == "emperador":
        for (y, x) in zip(ys, xs):            # vetas rojas en la capa
            if c[y, x] == CAPA and (y + x + f) % 5 == 0:
                c[y, x] = CAPA_CL
    return c


def guardar(fotos, pal, ruta):
    im = Image.fromarray(np.hstack(fotos).astype(np.uint8), "P")
    plano = []
    for col in pal:
        plano += list(col)
    im.putpalette(plano + [0] * (768 - len(plano)))
    im.save(ruta)


def jasc(ruta, pal):
    with open(ruta, "w") as f:
        f.write("JASC-PAL\r\n0100\r\n16\r\n")
        for r, g, b in pal:
            f.write("%d %d %d\r\n" % (r, g, b))


def main():
    base = shanks_16()
    hechas = {}
    for forma in ("base", "haki", "haki_av", "emperador"):
        fotos = []
        for f, c16 in enumerate(base):
            c = np.zeros((32, 32), np.uint8)
            c[:, 8:24] = c16
            fotos.append(aura(c, forma, f))
        nombre = "shanks" if forma == "base" else "shanks_" + forma
        guardar(fotos, PALETA[forma], os.path.join(PICS, nombre + ".png"))
        jasc(os.path.join(PALS, nombre + ".pal"), PALETA[forma])
        hechas[forma] = fotos
    print("SHANKS en el mapa: 4 formas x 9 fotogramas")
    if "--preview" in sys.argv:
        esc = 5
        c = Image.new("RGB", (9 * 32 * esc, 4 * 32 * esc), (120, 184, 96))
        for i, forma in enumerate(hechas):
            pal = PALETA[forma]
            for f, a in enumerate(hechas[forma]):
                rgb = np.array([pal[v] for v in a.flatten()], np.uint8).reshape(32, 32, 3)
                rgb[a == T] = (120, 184, 96)
                c.paste(Image.fromarray(rgb).resize((32 * esc, 32 * esc), 0), (f * 32 * esc, i * 32 * esc))
        c.save(sys.argv[-1])


if __name__ == "__main__":
    main()
