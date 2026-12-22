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

Las 4 formas (lámina: Base, Haki, Haki Avanzado, Emperador; ideas de la lámina de
variantes) cambian la silueta, no solo el aura, para que se note al andar:
  base       tal cual (es el Shanks de Villa Foosha)
  haki       el Haki le levanta el pelo en puntas; estelas rojas que suben por los costados
  haki_av    puntas más altas y pelo brillante, la capa ondea al viento, llamas a los pies
             y dos estelas por lado
  emperador  abrigo de Yonkō con hombreras doradas, melena larga, capa hasta el suelo con
             vetas rojas, llamas a los pies y estelas altas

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
PALETA["haki_av"][ROJO_CL] = (255, 144, 120)       # el pelo brilla con el Haki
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
    """Los 9 fotogramas de 16x32 de Shanks base, con sus filas clave (vista, arriba, ini, fin)."""
    out, meta = [], []
    for f, s in enumerate(steven()):
        vista = VISTA[f]
        c, ini, fin = cuerpo(s, vista)
        c = capa(c, vista, ini, fin)
        arriba = min(y for y in range(32) if s[y].any())
        c = cabeza(c, vista, arriba)
        out.append(c)
        meta.append((vista, arriba, ini, fin))
    return out, meta


PELO = (ROJO_OSC, ROJO, ROJO_CL)


def pon(c, y, x, v, solo_vacio=True):
    if 0 <= y < 32 and 0 <= x < 32 and (not solo_vacio or c[y, x] == T):
        c[y, x] = v


def contorno_pelo(c, y0, y1):
    """El pelo que toca el vacío lleva el rojo oscuro de contorno."""
    m = c.copy()
    for y in range(max(0, y0), min(32, y1)):
        for x in range(32):
            if m[y, x] in (ROJO, ROJO_CL):
                for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    yy, xx = y + dy, x + dx
                    if not (0 <= yy < 32 and 0 <= xx < 32) or m[yy, xx] == T:
                        c[y, x] = ROJO_OSC
                        break


def puntas(c, vista, arriba, f, alturas, inclina=0):
    """El Haki levanta el pelo: mechones de punta que se mueven al andar."""
    filas = c[arriba:arriba + 4]
    xs = [x for x in range(32) if any(v in PELO for v in filas[:, x])]
    hx0, hx1 = min(xs), max(xs)
    ytop = {x: min(y for y in range(arriba, arriba + 6) if c[y, x] in PELO) for x in xs}
    if vista == "lado":
        centros = list(range(hx0 + 4, hx1 + 1, 3))
        inclina += 2                                   # de lado, el pelo se va hacia atrás
    else:
        centros = list(range(hx0 + 2, hx1 - 1, 3))
    vaiven = (0, 1, 0, -1)[f % 4] if f >= 3 else 0
    for n, xc in enumerate(centros):
        h = alturas[n % len(alturas)]
        base = ytop.get(xc, arriba)
        for k in range(0, h + 1):
            y = base - k
            ancho = 1 if k < h - 1 else 0
            x = xc + int(round((inclina + vaiven) * k / max(h, 1)))
            for dx in range(-ancho, ancho + 1):
                col = ROJO_CL if dx == 0 and 0 < k < h - 1 else ROJO
                pon(c, y, x + dx, col)
                for yy in range(y + 1, ytop.get(x + dx, base) + 1):   # sin huecos hasta la cabeza
                    pon(c, yy, x + dx, ROJO)
    contorno_pelo(c, arriba - 8, arriba + 5)


def melena(c, vista, arriba):
    """Emperador: melena larga que cae sobre los hombros y la espalda."""
    filas = c[arriba:arriba + 10]
    xs = [x for x in range(32) if any(v in PELO for v in filas[:, x])]
    hx0, hx1 = min(xs), max(xs)
    y0 = arriba + 10
    if vista == "frente":
        return
        for lado in (0, 1):
            for k in range(6):
                y = y0 + k
                cols = (hx0, hx0 + 1, hx0 + 2) if lado == 0 else (hx1 - 2, hx1 - 1, hx1)
                if k >= 4:
                    cols = cols[:2] if lado == 0 else cols[1:]
                for x in cols:
                    c[y, x] = ROJO_OSC if x in (hx0, hx1) or k == 5 else ROJO
    elif vista == "espalda":
        for k in range(8):
            y = y0 + k
            m = k // 3
            for x in range(hx0 + 1 + m, hx1 - m):
                borde_ = x in (hx0 + 1 + m, hx1 - m - 1) or k == 7
                c[y, x] = ROJO_OSC if borde_ or (x - hx0) % 3 == 0 and k > 1 else ROJO
            if k == 7:
                for x in range(hx0 + 1 + m, hx1 - m, 2):
                    pon(c, y + 1, x, ROJO_OSC)
    else:
        for k in range(7):
            y = y0 + k
            for x in range(hx1 - 5 + k // 3, hx1 + 1):
                c[y, x] = ROJO_OSC if x in (hx1 - 5 + k // 3, hx1) or k == 6 else ROJO
    contorno_pelo(c, y0, y0 + 9)


def hombreras(c, vista, ini):
    """Emperador: el abrigo de Yonkō con hombreras doradas y flecos sobre los hombros."""
    G, g = SANDALIA, PIEL_OSC
    cod = {"N": NEGRO, "G": G, "g": g}
    if vista in ("frente", "espalda"):
        izq = ["NGGGG", "NGgGg", ".g.g."]
        for k, fila in enumerate(izq):
            for d, ch in enumerate(fila):
                if ch != ".":
                    c[ini + k, 7 + d] = cod[ch]
            for d, ch in enumerate(fila[::-1]):
                if ch != ".":
                    c[ini + k, 20 + d] = cod[ch]
    else:
        for k, fila in enumerate(["GGGGN", "gGgGN", "g.g.."]):
            for d, ch in enumerate(fila):
                if ch != ".":
                    c[ini + k, 15 + d] = cod[ch]


def capa_viento(c, vista, ini, fin, f, largo):
    """La capa ondea (Haki Avanzado) o cae larga hasta el suelo (Emperador)."""
    capa_ = (CAPA, CAPA_CL, NEGRO)
    for y in range(ini + 3, fin + 1):
        fila = [x for x in range(32) if c[y, x] in capa_]
        if not fila:
            continue
        if vista == "lado":
            x1 = max(fila)
            extra = (1 + (y + f) % 4 + (y - ini) // 3) if not largo else 1 + (y - ini) // 4
            for d in range(1, extra + 1):
                pon(c, y, x1 + d, NEGRO if d == extra else CAPA)
                if d < extra:
                    c[y, x1 + d - 1] = CAPA if c[y, x1 + d - 1] == NEGRO else c[y, x1 + d - 1]
        else:
            x0, x1 = min(fila), max(fila)
            if largo:
                extra = (y - ini) // 6
            else:
                extra = (0, 1, 2, 1)[(y + f) % 4] if y > ini + 4 else 0
            for lado, xb in ((-1, x0), (1, x1)):
                for d in range(1, extra + 1):
                    pon(c, y, xb + lado * d, NEGRO)
                    if c[y, xb + lado * (d - 1)] == NEGRO:
                        c[y, xb + lado * (d - 1)] = CAPA
    if largo:                                         # el bajo de la capa llega al suelo
        for y in (fin - 1, fin):
            for x in range(32):
                if c[y - 1, x] in (CAPA, CAPA_CL) and c[y, x] == T:
                    c[y, x] = NEGRO


LLAMA = ["..l..", ".lr..", ".rlr.", "rrRr.", "rRRrr", ".RRr."]


def llama(c, x, ybase, alto, espejo=False):
    """Lengua de fuego de Haki (como en la fila «Haki del Rey» de la lámina)."""
    filas = LLAMA[-alto:] if alto <= len(LLAMA) else LLAMA
    for k, fila in enumerate(filas[::-1]):
        if espejo:
            fila = fila[::-1]
        for d, ch in enumerate(fila):
            if ch != ".":
                pon(c, ybase - k, x + d - 2, {"l": ROJO_CL, "r": ROJO, "R": ROJO_OSC}[ch])


def estela(c, x, ybase, alto, f, lado):
    """Estela de Haki que sube ondulando por el costado (fila «Haki del Rey» de la lámina)."""
    onda = (0, 1, 1, 0, -1, -1)
    for k in range(alto):
        xx = x + lado * onda[(k + f) % 6]
        col = ROJO_OSC if k < alto // 3 else (ROJO if k < alto - 2 else ROJO_CL)
        pon(c, ybase - k, xx, col)
        if alto // 4 <= k < alto - 3:
            pon(c, ybase - k, xx - lado, ROJO if col != ROJO_OSC else ROJO_OSC)


def aura(c, forma, f, meta):
    """Lo que distingue cada forma en el mapa (cambia con el fotograma)."""
    vista, arriba, ini, fin = meta
    if forma == "base":
        return c
    if forma == "haki":
        puntas(c, vista, arriba, f, (2, 3, 2, 3, 2))
    elif forma == "haki_av":
        capa_viento(c, vista, ini, fin, f, largo=False)
        puntas(c, vista, arriba, f, (3, 5, 4, 5, 3))
    else:
        capa_viento(c, vista, ini, fin, f, largo=True)
        melena(c, vista, arriba)
        puntas(c, vista, arriba, f, (2, 3, 2, 3, 2))
        hombreras(c, vista, ini)
        for (y, x) in zip(*np.nonzero(c == CAPA)):      # vetas rojas en la capa
            if (y + x + f) % 5 == 0:
                c[y, x] = CAPA_CL
    ys, xs = np.nonzero(c != T)
    x0, x1 = xs.min(), xs.max()
    sube = f % 2
    if forma == "haki":
        estela(c, x0 - 2, fin - 2, 11 + sube, f, -1)
        estela(c, x1 + 2, fin - 2, 12 - sube, f + 3, 1)
    elif forma == "haki_av":
        llama(c, x0 - 2, fin, 4 + sube)
        llama(c, x1 + 2, fin, 5 - sube, espejo=True)
        estela(c, x0 - 2, fin - 4, 14 + sube, f, -1)
        estela(c, x1 + 2, fin - 4, 15 - sube, f + 3, 1)
        estela(c, x0 - 5, fin - 2, 9, f + 2, -1)
        estela(c, x1 + 5, fin - 2, 9, f + 5, 1)
    else:
        llama(c, x0 - 1, fin, 6 - sube)
        llama(c, x1 + 1, fin, 5 + sube, espejo=True)
        estela(c, x0 - 3, fin - 3, 19 + sube, f, -1)
        estela(c, x1 + 3, fin - 3, 20 - sube, f + 3, 1)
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
    base, meta = shanks_16()
    hechas = {}
    for forma in ("base", "haki", "haki_av", "emperador"):
        fotos = []
        for f, c16 in enumerate(base):
            c = np.zeros((32, 32), np.uint8)
            c[:, 8:24] = c16
            fotos.append(aura(c, forma, f, meta[f]))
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
