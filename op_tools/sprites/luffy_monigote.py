#!/usr/bin/env python3
"""LUFFY en el mapa como un muñeco de Pokémon Esmeralda de verdad.

Parte del muñeco de Brendan ya convertido en Luffy (graphics/object_events/pics/people/
brendan/walking.png y running.png: 9 fotogramas de andar y 9 de correr, 16x32, con su
paso y su balanceo de Esmeralda) y le pone lo de cada Gear de las láminas del usuario
(op_tools/sprites/referencias/luffy_mapa_4_formas.webp y luffy_mapa_5_formas.webp):
  base        sombrero de paja, chaleco rojo, pantalón azul
  Gear Second sin sombrero (pelo de punta), piel rosada y vapor rosa alrededor
  Gear Third  sin sombrero, con los dos puños gigantes
  Gear Fourth sin sombrero, brazos y puños de Haki rojinegros, vapor lila
  Gear Fifth  pelo blanco como una nube, ropa blanca con faja naranja, vapor lila

Genera (lienzos de 32x32 para que el vapor y los puños quepan sin recortar nada):
  graphics/object_events/pics/onepiece/luffy_<forma>.png        18 fotogramas (como Brendan:
      0 abajo, 1 arriba, 2 izquierda, 3-4 abajo, 5-6 arriba, 7-8 izquierda andando y
      9-17 lo mismo corriendo; la derecha es la izquierda volteada)
  graphics/object_events/pics/onepiece/luffy_<forma>_balsa.png  8 fotogramas: 0-3 vacíos
      (navegando solo se ve el barco), 4-7 quieto abajo, arriba, izquierda, derecha
  graphics/object_events/palettes/onepiece/luffy_<forma>.pal
Uso: python3 op_tools/sprites/luffy_monigote.py [--preview salida.png]
"""
import os, sys
import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
BRENDAN = os.path.join(RAIZ, "graphics/object_events/pics/people/brendan")
PICS = os.path.join(RAIZ, "graphics/object_events/pics/onepiece")
PALS = os.path.join(RAIZ, "graphics/object_events/palettes/onepiece")

# índices de la paleta del muñeco
T, PIEL1, PIEL2, PIEL3, PELO, ALA, PELO_OSC, AZUL = 0, 1, 2, 3, 4, 5, 6, 7
ROJO, AMAR, ROJO_V, ROJO_OSC, ROJO_CL, ROJO_2, AMAR_CL, NEGRO = 8, 9, 10, 11, 12, 13, 14, 15
# sin sombrero, los amarillos y el marrón del ala quedan libres:
AURA, AURA_CL = AMAR, AMAR_CL

VISTA = ["frente", "espalda", "lado", "frente", "frente", "espalda", "espalda", "lado", "lado"]

# pelo de punta de Luffy (f contorno, 4 pelo, 6 sombra, 5 brillo); la última fila cae
# donde estaba el ala del sombrero, justo encima de la línea de pelo del muñeco
PELO_PUNTA = {
    "frente": ["...f..ff..f...",
               "..f4ff44ff4f..",
               ".f4444444444f.",
               "f445444444544f",
               "f444444444444f",
               "f44f444444f44f",
               ".f4444444444f."],
    "espalda": ["...f..ff..f...",
                "..f4ff44ff4f..",
                ".f4444444444f.",
                "f444454444444f",
                "f444444444444f",
                "f444444445444f",
                ".f4444444444f."],
    "lado": ["......f..f....",
             "....ff4ff4ff..",
             "...f44444444ff",
             "..f4454444444f",
             ".f444444444444",
             ".f44f4444444f.",
             "..f44444444f.."],
}
# pelo de Gear Fifth: una nube blanca (e blanco, 9 lila claro de sombra, f contorno lila)
PELO_NUBE = {
    "frente": [".f.ff..ff.ff.f.",
               "fef99fef9fef9eff",
               "feeeeeeeeeeeeef.",
               "fe9eeeeeeeee9eef",
               "feeeeeeeeeeeeeef",
               "fee9eeeeeeee9eef",
               ".feefeeeeeefeef.",
               "..ff.feeeef.ff.."],
    "espalda": [".f.ff..ff.ff.f.",
                "fef99fef9fef9eff",
                "feeeeeeeeeeeeef.",
                "fe9eeeeeeeee9eef",
                "feeeeeeeeeeeeeef",
                "feeeeee9eeeeeeef",
                ".feeeeeeeeeeeef.",
                "..feeeeeeeeeef.."],
    "lado": ["....f.ff.ff.f..",
             "...fef9fef9ff.f",
             "..feeeeeeeeeefe",
             ".fe9eeeeeeee9ef",
             ".feeeeeeeeeeeef",
             "..fee9eeeeee9ef",
             "...feeeeeeeeef.",
             "....ffeeeefff.."],
}

PALETA_BASE = [(115, 197, 164), (255, 213, 180), (255, 197, 148), (222, 148, 115), (48, 40, 56),
               (140, 96, 40), (32, 24, 40), (64, 96, 200), (200, 40, 40), (240, 200, 80), (232, 48, 40),
               (160, 24, 24), (255, 98, 90), (150, 30, 30), (255, 240, 160), (0, 0, 0)]


def leer():
    fr = []
    for n in ("walking", "running"):
        a = np.array(Image.open(os.path.join(BRENDAN, n + ".png")))
        fr += [a[:, i * 16:(i + 1) * 16].copy() for i in range(9)]
    return fr


def en_lienzo(f16):
    c = np.zeros((32, 32), np.uint8)
    c[:, 8:24] = f16
    return c


def plantilla(c, filas, abajo, cx, mapa):
    h, w = len(filas), len(filas[0])
    x0 = cx - w // 2
    for j, fila in enumerate(filas):
        for i, ch in enumerate(fila):
            if ch == ".":
                continue
            y, x = abajo - (h - 1 - j), x0 + i
            if 0 <= y < 32 and 0 <= x < 32:
                c[y, x] = mapa[ch]


def quitar_sombrero(c, vista, pelo):
    """Borra el sombrero y pone el pelo. Devuelve (fila del ala, centro de la cabeza)."""
    filas_amar = [y for y in range(32) if np.isin(c[y], (AMAR, AMAR_CL)).any()]
    ala = next(y for y in range(filas_amar[0], 32) if (c[y] == ALA).any())   # fila marrón bajo el ala
    arriba = min(y for y in range(32) if c[y].any())
    c[arriba:ala + 1] = 0
    xs = np.nonzero(c[ala + 1])[0]
    cx = int(round((xs.min() + xs.max() + 1) / 2))
    if pelo == "nube":
        plantilla(c, PELO_NUBE[vista], ala + 1, cx + (1 if vista == "lado" else 0),
                  {"f": AMAR, "e": AMAR_CL, "9": AMAR})
        # el resto del pelo (línea de pelo y patillas) también blanco
        for y in range(ala + 1, ala + 6):
            for x in range(32):
                if c[y, x] == PELO:              # (los ojos son PELO_OSC: se quedan)
                    c[y, x] = AMAR_CL
    else:
        plantilla(c, PELO_PUNTA[vista], ala, cx + (1 if vista == "lado" else 0),
                  {"f": NEGRO, "4": PELO, "6": PELO_OSC, "5": PELO_OSC})
    return ala, cx


def bola(c, cx, cy, r, colores):
    """Puño gigante redondo: colores = (contorno, oscuro, medio, claro)."""
    cont, osc, med, cla = colores
    for y in range(cy - r - 1, cy + r + 2):
        for x in range(cx - r - 1, cx + r + 2):
            if not (0 <= y < 32 and 0 <= x < 32):
                continue
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if d <= r - 0.3:
                k = (x - cx + y - cy) / r
                c[y, x] = cla if k < -0.6 else (osc if k > 0.55 else med)
            elif d <= r + 0.7:
                c[y, x] = cont


def pos_manos(c, ala, vista):
    """Dónde poner los puños: a la altura de las manos, a los lados del cuerpo."""
    ys, xs = np.nonzero(c[ala + 6:ala + 14])
    x0, x1 = xs.min(), xs.max()
    y = ala + 10
    if vista == "lado":
        return [(x0 - 1, y + 1)]                   # mira a la izquierda: el puño delante
    return [(x0 - 2, y), (x1 + 2, y)]


def vapor(c, color, claro, semilla, denso=True):
    """Aura de vapor alrededor del muñeco, como un contorno que se mueve en cada paso."""
    lleno = c != 0
    alrededor = np.zeros_like(lleno)
    for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        alrededor |= np.roll(np.roll(lleno, dy, 0), dx, 1)
    anillo = alrededor & ~lleno
    rng = np.random.default_rng(semilla)
    ys, xs = np.nonzero(anillo)
    for y, x in zip(ys, xs):
        if y > 27:                                  # por los pies no sale vapor
            continue
        if (x + y + semilla) % (2 if denso else 3) == 0:
            c[y, x] = color
    # volutas que suben desde los hombros y la cabeza
    top = min(np.nonzero(lleno.any(axis=1))[0])
    for k in range(4 if denso else 3):
        x = int(rng.integers(4, 28))
        y = int(rng.integers(top, top + 12))
        for j in range(int(rng.integers(2, 4))):
            yy, xx = y - j, x + (j % 2 if k % 2 else -(j % 2))
            if 0 <= yy < 32 and 0 <= xx < 32 and c[yy, xx] == 0:
                c[yy, xx] = claro if j == 0 else color


def forma(fr, nombre):
    sal = []
    for i, f16 in enumerate(fr):
        c = en_lienzo(f16)
        vista = VISTA[i % 9]
        if nombre == "base":
            sal.append(c)
            continue
        ala, cx = quitar_sombrero(c, vista, "nube" if nombre == "g5" else "punta")
        if nombre in ("g3", "g4"):
            if nombre == "g4":   # brazos de Haki: la piel de los brazos se vuelve rojinegra
                for y in range(ala + 6, min(32, ala + 14)):
                    for x in range(32):
                        if c[y, x] in (PIEL1, PIEL2, PIEL3) and abs(x - cx) > 3:
                            c[y, x] = ROJO_OSC if c[y, x] != PIEL1 else ROJO
            colores = (NEGRO, PIEL3, PIEL2, PIEL1) if nombre == "g3" else (NEGRO, PELO_OSC, ROJO_OSC, ROJO)
            for (x, y) in pos_manos(c, ala, vista):
                bola(c, x, y, 4 if nombre == "g3" else 4, colores)
        if nombre == "g5":       # ropa blanca y faja naranja
            for y in range(32):
                for x in range(32):
                    v = c[y, x]
                    if v in (ROJO, ROJO_V, ROJO_CL):
                        c[y, x] = AMAR_CL
                    elif v in (ROJO_OSC, ROJO_2):
                        c[y, x] = AMAR
                    elif v == AZUL:
                        c[y, x] = ROJO          # el rojo pasa a ser naranja en esta paleta
        if nombre in ("g2", "g4", "g5"):
            vapor(c, AURA if nombre != "g5" else AMAR, AURA_CL if nombre != "g5" else AMAR_CL, i, denso=nombre != "g5")
        sal.append(c)
    return sal


def paleta(nombre):
    p = list(PALETA_BASE)
    if nombre == "base":
        return p
    if nombre == "g2":
        p[PIEL1], p[PIEL2], p[PIEL3] = (255, 206, 190), (252, 178, 150), (226, 128, 108)
        p[AURA], p[AURA_CL] = (248, 120, 160), (255, 214, 230)
    elif nombre == "g3":
        p[AURA], p[AURA_CL] = (240, 200, 80), (255, 240, 160)
    elif nombre == "g4":
        p[ROJO], p[ROJO_OSC] = (176, 32, 40), (72, 12, 20)
        p[AURA], p[AURA_CL] = (176, 144, 232), (236, 226, 255)
    elif nombre == "g5":
        p[AMAR_CL], p[AMAR] = (248, 248, 248), (184, 168, 228)   # blanco y lila de sombra
        p[ROJO] = (240, 144, 48)                                  # faja naranja
        p[ROJO_OSC], p[ROJO_2] = (184, 168, 228), (184, 168, 228)
    return p


def guardar(arr, pal, ruta):
    im = Image.fromarray(arr.astype(np.uint8), "P")
    flat = [v for c in pal for v in c]
    im.putpalette(flat + [0] * (768 - len(flat)))
    im.save(ruta, transparency=0)


def jasc(ruta, pal):
    with open(ruta, "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n")
        for r, g, b in pal:
            f.write("%d %d %d\n" % (r, g, b))


def main():
    fr = leer()
    hechas = {}
    for nombre in ("base", "g2", "g3", "g4", "g5"):
        cuadros = forma(fr, nombre)
        pal = paleta(nombre)
        guardar(np.vstack(cuadros), pal, os.path.join(PICS, "luffy_%s.png" % nombre))
        quietos = [cuadros[0], cuadros[1], cuadros[2], cuadros[2][:, ::-1]]
        vacio = [np.zeros((32, 32), np.uint8)] * 4
        guardar(np.vstack(vacio + quietos), pal, os.path.join(PICS, "luffy_%s_balsa.png" % nombre))
        jasc(os.path.join(PALS, "luffy_%s.pal" % nombre), pal)
        hechas[nombre] = (cuadros, pal)
    print("muñeco de LUFFY: base, g2, g3, g4, g5 (18 fotogramas 32x32)")
    if "--preview" in sys.argv:
        Z = 4
        c = Image.new("RGB", (18 * 34 * Z, 5 * 34 * Z), (115, 197, 164))
        for k, (cuadros, pal) in enumerate(hechas.values()):
            for i, f in enumerate(cuadros):
                rgb = np.array(pal, np.uint8)[f]
                a = Image.fromarray(rgb).resize((32 * Z, 32 * Z), 0)
                m = Image.fromarray(((f != 0) * 255).astype(np.uint8)).resize((32 * Z, 32 * Z), 0)
                c.paste(a, (i * 34 * Z, k * 34 * Z), m)
        c.save(sys.argv[-1])


if __name__ == "__main__":
    main()
