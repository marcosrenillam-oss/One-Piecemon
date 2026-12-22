#!/usr/bin/env python3
"""SEÑOR DE LA COSTA: rey marino original (no es ningún Pokémon).

Al estilo del rey marino del primer capítulo: una anguila gigante gris verdosa
de cabeza ancha de pez, boca enorme llena de colmillos, ojos pequeños y
amarillos, agallas a los lados y aletas del mismo tono que el cuerpo.
Se dibuja con formas (cuerpo a lo largo de una curva, cabeza con elipses) a 4x
y se reduce a la resolución de la GBA; luego se añaden contorno y detalles.

Ronda 4: dibujado como un sprite de Pokémon de GBA: el cuerpo entero enroscado (sin
agua pintada), contorno de color, y en el mapa el formato de los Pokémon que te siguen
(abajo, arriba y de lado, dos pasos cada uno).

Genera en graphics/pokemon/onepiece/senor_costa/:
  anim_front.png (64x128, 2 fotogramas), back.png (64x64), icon.png (32x64),
  overworld.png (192x32, 6 fotogramas), normal.pal, shiny.pal, overworld_*.pal
Uso: python3 op_tools/sprites/rey_marino.py [--preview salida.png]
"""
import math, os, sys
import numpy as np
from PIL import Image

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DEST = os.path.join(RAIZ, "graphics/pokemon/onepiece/senor_costa")

PAL = [
    (152, 208, 160),  # 0 transparente
    (20, 40, 44),     # 1 contorno (verde muy oscuro, como en los sprites de GBA)
    (156, 196, 172),  # 2 gris verdoso claro (brillo)
    (104, 150, 132),  # 3 gris verdoso
    (70, 110, 102),   # 4 gris verdoso oscuro
    (42, 72, 72),     # 5 sombra
    (236, 228, 196),  # 6 vientre claro
    (196, 184, 148),  # 7 vientre sombra
    (128, 176, 176),  # 8 aleta clara
    (84, 132, 140),   # 9 aleta
    (52, 88, 100),    # 10 aleta oscura
    (88, 16, 32),     # 11 boca
    (224, 104, 112),  # 12 lengua
    (248, 248, 240),  # 13 dientes / espuma
    (248, 216, 56),   # 14 ojo
    (88, 160, 224),   # 15 agua
]
SHINY = list(PAL)
SHINY[2:6] = [(200, 176, 120), (160, 128, 80), (120, 88, 56), (80, 56, 40)]   # pardo
SHINY[8:11] = [(232, 176, 112), (192, 128, 72), (128, 80, 48)]

T, CONT, VC, VS, A1, A2, A3, BOCA, LENGUA, DIENTE, OJO, AGUA = 0, 1, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15
LUZ = np.array([-0.55, -0.6, 0.58]); LUZ = LUZ / np.linalg.norm(LUZ)


def bezier(p, n=240):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = [np.array(q, float) for q in p]
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3


class Lienzo:
    """Dibujo a alta resolución (4x) en coordenadas normalizadas 0..1."""
    def __init__(self, tam, esc=4):
        self.tam, self.H = tam, tam * esc
        self.idx = np.zeros((self.H, self.H), np.uint8)
        self.parte = np.zeros((self.H, self.H), np.uint8)   # 0 nada, 1 cuerpo, 2 aleta, 3 cabeza, 4 agua
        g = (np.arange(self.H) + 0.5) / self.H
        self.X, self.Y = np.meshgrid(g, g)

    def pintar(self, mascara, valores, parte):
        self.idx[mascara] = valores[mascara] if isinstance(valores, np.ndarray) else valores
        self.parte[mascara] = parte

    def cuerpo(self, ctrl, r0, r1, vientre=+1, aletas=True, solo_arriba=None):
        """Cuerpo de serpiente a lo largo de una curva de Bézier, radio de r0 a r1."""
        pts = bezier(ctrl)
        tan = np.gradient(pts, axis=0); tan /= np.linalg.norm(tan, axis=1)[:, None]
        perp = np.stack([-tan[:, 1], tan[:, 0]], 1)
        rad = np.linspace(r0, r1, len(pts))
        P = np.stack([self.X.ravel(), self.Y.ravel()], 1)
        best = np.full(len(P), 9.0); bi = np.zeros(len(P), int)
        for i in range(0, len(pts)):
            d = np.hypot(P[:, 0] - pts[i, 0], P[:, 1] - pts[i, 1]) - rad[i]
            m = d < best; best[m] = d[m]; bi[m] = i
        dentro = (best < 0).reshape(self.idx.shape)
        if solo_arriba is not None:
            dentro &= self.Y < solo_arriba
        i = bi.reshape(self.idx.shape)
        v = np.stack([self.X - pts[i, 0], self.Y - pts[i, 1]], -1)
        s = (v[..., 0] * perp[i, 0] + v[..., 1] * perp[i, 1]) / rad[i]   # -1..1 a lo ancho
        s = np.clip(s, -0.999, 0.999)
        n = np.stack([perp[i, 0] * s, perp[i, 1] * s, np.sqrt(1 - s * s)], -1)
        luz = n @ LUZ
        col = np.where(luz > 0.78, 2, np.where(luz > 0.45, 3, np.where(luz > 0.1, 4, 5))).astype(np.uint8)
        # vientre con placas
        arco = np.cumsum(np.r_[0, np.hypot(*np.diff(pts, axis=0).T)])
        placa = ((arco[i] * 64 / 3.2) % 1.0) < 0.22
        es_v = s * vientre > 0.38
        vcol = np.where((luz > 0.35) & ~placa, VC, VS).astype(np.uint8)
        col = np.where(es_v, vcol, col)
        # manchas claras en el lomo
        mancha = (np.abs(s * vientre + 0.35) < 0.16) & (((arco[i] * 64 / 5.0) % 1.0) < 0.3)
        col = np.where(mancha & ~es_v, 3, col)
        self.pintar(dentro, col, 1)
        if aletas:   # aletas dorsales en el lado contrario al vientre
            for k in range(20, len(pts) - 40, 34):
                base = pts[k] - perp[k] * vientre * rad[k] * 0.8
                punta = base - perp[k] * vientre * rad[k] * 2.0 + tan[k] * rad[k] * 1.6
                atras = pts[k + 30] - perp[k + 30] * vientre * rad[k + 30] * 0.8
                self.triangulo(base, punta, atras, 2)
        return pts, perp, rad

    def triangulo(self, a, b, c, parte, color=None, forzar=False):
        X, Y = self.X, self.Y
        def lado(p, q):
            return (X - q[0]) * (p[1] - q[1]) - (p[0] - q[0]) * (Y - q[1])
        d1, d2, d3 = lado(a, b), lado(b, c), lado(c, a)
        m = ~(((d1 < 0) | (d2 < 0) | (d3 < 0)) & ((d1 > 0) | (d2 > 0) | (d3 > 0)))
        if parte == 2 and not forzar:
            m &= self.parte == 0
        if color is None:   # aleta: degradado del borde a la punta
            t = np.clip(np.hypot(X - b[0], Y - b[1]) / max(1e-6, np.hypot(a[0] - b[0], a[1] - b[1])), 0, 1)
            color = np.where(t < 0.35, A1, np.where(t < 0.75, A2, A3)).astype(np.uint8)
        self.pintar(m, color, parte)

    def elipse(self, cx, cy, rx, ry, color, parte, ang=0.0, sombreado=False):
        c, s = math.cos(ang), math.sin(ang)
        dx, dy = self.X - cx, self.Y - cy
        u, v = (dx * c + dy * s) / rx, (-dx * s + dy * c) / ry
        m = u * u + v * v < 1
        if sombreado:
            z = np.sqrt(np.clip(1 - u * u - v * v, 0, 1))
            luz = np.stack([u, v, z], -1) @ LUZ
            color = np.where(luz > 0.75, 2, np.where(luz > 0.42, 3, np.where(luz > 0.05, 4, 5))).astype(np.uint8)
        self.pintar(m, color, parte)
        return m

    def agua(self, y0, amp=0.012, cx=0.5, rx=0.6):
        ola = y0 + amp * np.sin(self.X * 40)
        borde = ((self.X - cx) / rx) ** 2 + ((self.Y - 1.0) / (1.0 - y0 + 0.04)) ** 2 < 1
        m = (self.Y > ola) & borde
        espuma = m & ((self.Y < ola + 0.025) | ~(((self.X - cx) / (rx - 0.05)) ** 2 + ((self.Y - 1.0) / (1.0 - y0)) ** 2 < 1))
        self.pintar(m, AGUA, 4)
        self.pintar(espuma, DIENTE, 4)

    def reducir(self):
        e = self.H // self.tam
        return self.idx[e // 2::e, e // 2::e].copy(), self.parte[e // 2::e, e // 2::e].copy()


def contorno(idx, parte):
    """Contorno al estilo de los sprites de Pokémon de GBA: borde exterior oscuro (1) y
    líneas interiores del tono más oscuro del cuerpo (5) entre cabeza, cuerpo y aletas."""
    h, w = idx.shape
    out = idx.copy()
    prio = {0: 0, 4: 1, 1: 2, 2: 2, 3: 3}
    for y in range(h):
        for x in range(w):
            p = parte[y, x]
            if p in (0, 4):
                continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                xx, yy = x + dx, y + dy
                q = parte[yy, xx] if 0 <= xx < w and 0 <= yy < h else 0
                if q == 0:
                    out[y, x] = CONT
                    break
                if q != p and q != 4 and prio[q] > prio[p]:
                    out[y, x] = 5 if p != 2 else A3
                    break
    return out


def px(a, x, y, c):
    if 0 <= y < a.shape[0] and 0 <= x < a.shape[1]:
        a[y, x] = c


def cabeza(L, cx, cy, esc, boca):
    """Cabeza mirando a la izquierda. boca: 0 cerrada .. 1 muy abierta."""
    S = lambda v: v * esc
    # agallas: tres láminas detrás de la cabeza, del color de las aletas
    for k in range(3):
        a = -0.5 + k * 0.45
        base = (cx + S(0.15), cy + S(0.03))
        L.triangulo(base, (cx + S(0.15) + S(0.13) * math.cos(a), cy + S(0.03) + S(0.13) * math.sin(a)),
                    (cx + S(0.15) + S(0.13) * math.cos(a + 0.42), cy + S(0.03) + S(0.13) * math.sin(a + 0.42)), 2,
                    forzar=True)
    ab = S(0.025 + 0.09 * boca)
    # mandíbula inferior
    L.elipse(cx - S(0.08), cy + S(0.075) + ab, S(0.19), S(0.07), 0, 3, ang=-0.1 - 0.3 * boca, sombreado=True)
    # interior de la boca
    if boca > 0:
        L.triangulo((cx - S(0.25), cy + S(0.05)), (cx + S(0.1), cy + S(0.03)), (cx - S(0.2), cy + S(0.05) + ab * 1.6), 3, BOCA)
        L.elipse(cx - S(0.06), cy + S(0.06) + ab * 0.7, S(0.1), S(0.03), LENGUA, 3)
    # cráneo y hocico
    L.elipse(cx + S(0.01), cy - S(0.02), S(0.19), S(0.13), 0, 3, sombreado=True)
    L.elipse(cx - S(0.12), cy + S(0.015), S(0.17), S(0.08), 0, 3, ang=0.05, sombreado=True)


def detalles(a, cx, cy, esc, boca, tam):
    """Ojos, dientes y bigotes a resolución final."""
    P = lambda x, y: (int(round(x * tam)), int(round(y * tam)))
    S = lambda v: v * esc
    ab = S(0.025 + 0.09 * boca)
    # ojo amarillo con pupila rasgada y ceja enfadada
    ex, ey = P(cx - S(0.04), cy - S(0.06))
    big = tam >= 64
    for dx in range(-1, 2 if big else 1):
        px(a, ex + dx, ey, OJO)
        if big:
            px(a, ex + dx, ey + 1, OJO)
    px(a, ex, ey, CONT)
    if big:
        px(a, ex, ey + 1, CONT)
    for dx in range(-2, 3 if big else 2):
        px(a, ex + dx, ey - 1 - (dx > 0), CONT)
    if boca > 0:
        # colmillos de arriba (hacia abajo) y de abajo (hacia arriba)
        x0, x1 = cx - S(0.25), cx + S(0.05)
        n = 6 if big else 3
        for k in range(n):
            t = (k + 0.5) / n
            x = x0 + (x1 - x0) * t
            ux, uy = P(x, cy + S(0.06) + S(0.004) * k)
            px(a, ux, uy, DIENTE)
            if big and k % 2 == 0:
                px(a, ux, uy + 1, DIENTE)
            lx, ly = P(x + S(0.02), cy + S(0.05) + ab * (1.45 - 0.9 * t))
            px(a, lx, ly, DIENTE)
            if big and k % 2 == 1:
                px(a, lx, ly - 1, DIENTE)



def aleta_cola(L, base, ang, largo, abre=0.9):
    """Aleta de la cola en abanico, con dos lóbulos."""
    for d in (-abre / 2, abre / 2):
        a1, a2 = ang + d - 0.22, ang + d + 0.22
        L.triangulo(base, (base[0] + largo * math.cos(a1), base[1] + largo * math.sin(a1)),
                    (base[0] + largo * math.cos(a2), base[1] + largo * math.sin(a2)), 2)


def frente(boca, tam=64, bob=0.0):
    """Cuerpo entero (como un sprite de Pokémon, sin agua): la cabeza abajo a la izquierda
    rugiendo, el lomo se arquea por detrás hacia la derecha y la cola baja enroscada."""
    L = Lienzo(tam)
    # lomo arqueado por detrás de la cabeza
    L.cuerpo([(0.40, 0.55 + bob), (0.52, 0.30), (0.62, 0.10), (0.80, 0.12)], 0.12, 0.115, vientre=+1)
    L.cuerpo([(0.80, 0.12), (1.00, 0.14), (1.02, 0.48), (0.84, 0.62)], 0.115, 0.09, vientre=+1)
    # cola enroscada abajo a la derecha, acaba en abanico
    L.cuerpo([(0.84, 0.62), (0.58, 0.76), (0.58, 0.98), (0.78, 0.88)], 0.09, 0.035, vientre=+1, aletas=False)
    aleta_cola(L, (0.78, 0.88), -0.5, 0.19, abre=1.2)
    cabeza(L, 0.30, 0.50 + bob, 1.15, boca)
    idx, parte = L.reducir()
    idx = contorno(idx, parte)
    detalles(idx, 0.30, 0.50 + bob, 1.15, boca, tam)
    return idx


def espalda(tam=64):
    """De espaldas: el lomo arqueado y la nuca con las agallas, mirando hacia el rival."""
    L = Lienzo(tam)
    L.cuerpo([(0.62, 0.60), (0.50, 0.32), (0.40, 0.12), (0.22, 0.14)], 0.13, 0.12, vientre=-1)
    L.cuerpo([(0.22, 0.14), (0.00, 0.16), (-0.02, 0.52), (0.16, 0.64)], 0.12, 0.09, vientre=-1)
    L.cuerpo([(0.16, 0.64), (0.36, 0.80), (0.30, 0.99), (0.07, 0.92)], 0.09, 0.035, vientre=-1, aletas=False)
    aleta_cola(L, (0.07, 0.92), -2.2, 0.22, abre=1.2)
    cx, cy = 0.70, 0.62
    for k in range(3):
        for lado in (-1, 1):
            ang = (-2.2 if lado < 0 else -0.95) + lado * 0.38 * k
            L.triangulo((cx, cy), (cx + 0.2 * math.cos(ang - 0.17), cy + 0.2 * math.sin(ang - 0.17)),
                        (cx + 0.2 * math.cos(ang + 0.17), cy + 0.2 * math.sin(ang + 0.17)), 2, forzar=True)
    L.elipse(cx, cy, 0.2, 0.15, 0, 3, ang=0.1, sombreado=True)
    L.elipse(cx + 0.02, cy + 0.12, 0.15, 0.08, 0, 3, sombreado=True)
    idx, parte = L.reducir()
    return contorno(idx, parte)


def mapa(vista, paso, tam=32):
    """Sprite del mapa (32x32) en el formato de los Pokémon que te siguen: cuerpo entero.
    vista: 'abajo', 'arriba' o 'lado' (mirando a la izquierda)."""
    L = Lienzo(tam)
    b = 0.025 * paso
    if vista == "abajo":
        L.cuerpo([(0.12, 0.92), (0.05, 0.55), (0.40, 0.66), (0.40, 0.42 + b)], 0.15, 0.13, vientre=-1, aletas=False)
        L.cuerpo([(0.92, 0.94), (0.96, 0.62), (0.70, 0.72), (0.78, 0.50)], 0.1, 0.05, vientre=+1, aletas=False)
        aleta_cola(L, (0.78, 0.5), -1.6, 0.2)
        cabeza(L, 0.46, 0.34 + b, 1.45, 0.7 + 0.3 * paso)
        idx, parte = L.reducir()
        idx = contorno(idx, parte)
        detalles(idx, 0.46, 0.34 + b, 1.45, 0.7 + 0.3 * paso, tam)
        return idx
    if vista == "arriba":
        L.cuerpo([(0.50, 1.0), (0.05, 0.85), (0.15, 0.45), (0.50, 0.50)], 0.12, 0.06, vientre=-1, aletas=False)
        aleta_cola(L, (0.5, 0.5), -0.4, 0.2)
        L.cuerpo([(0.95, 1.0), (0.55, 0.95), (0.55, 0.65), (0.55, 0.42 + b)], 0.17, 0.15, vientre=+1, aletas=False)
        for k in range(3):
            for lado in (-1, 1):
                ang = (-2.0 if lado < 0 else -1.15) + lado * 0.4 * k
                base = (0.55, 0.36 + b)
                L.triangulo(base, (base[0] + 0.24 * math.cos(ang - 0.2), base[1] + 0.24 * math.sin(ang - 0.2)),
                            (base[0] + 0.24 * math.cos(ang + 0.2), base[1] + 0.24 * math.sin(ang + 0.2)), 2,
                            forzar=True)
        L.elipse(0.55, 0.32 + b, 0.24, 0.17, 0, 3, sombreado=True)
        idx, parte = L.reducir()
        return contorno(idx, parte)
    # lado: de perfil, mirando a la izquierda, con el cuerpo ondulando detrás
    L.cuerpo([(0.40, 0.62 + b), (0.70, 0.95), (0.95, 0.55), (0.98, 0.32 - b)], 0.14, 0.06, vientre=+1, aletas=False)
    aleta_cola(L, (0.97, 0.33 - b), -1.3, 0.2)
    cabeza(L, 0.36, 0.42 + b, 1.45, 0.5 + 0.4 * paso)
    idx, parte = L.reducir()
    idx = contorno(idx, parte)
    detalles(idx, 0.36, 0.42 + b, 1.45, 0.5 + 0.4 * paso, tam)
    return idx


def a_png(arr, pal, ruta):
    im = Image.fromarray(arr.astype(np.uint8), "P")
    im.putpalette([v for c in pal for v in c])
    im.save(ruta, bits=4) if False else im.save(ruta)


def jasc(ruta, pal):
    with open(ruta, "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n")
        for c in pal:
            f.write("%d %d %d\n" % c)


def leer_jasc(ruta):
    v = open(ruta).read().split()
    n = [int(x) for x in v[3:3 + 48]]
    return [tuple(n[i * 3:i * 3 + 3]) for i in range(16)]


def a_paleta(arr, origen, destino):
    """Reasigna índices al color más cercano de otra paleta (para el icono)."""
    lut = []
    for i, c in enumerate(origen):
        if i == 0:
            lut.append(0); continue
        lut.append(min(range(1, 16), key=lambda j: sum((a - b) ** 2 for a, b in zip(c, destino[j]))))
    return np.array(lut, np.uint8)[arr]


def main():
    os.makedirs(DEST, exist_ok=True)
    f0, f1 = frente(0.55), frente(1.0, bob=-0.02)
    a_png(np.vstack([f0, f1]), PAL, os.path.join(DEST, "anim_front.png"))
    a_png(espalda(), PAL, os.path.join(DEST, "back.png"))
    icono_pal = leer_jasc(os.path.join(RAIZ, "graphics/pokemon/icon_palettes/pal4.pal"))
    ic = np.vstack([mapa("abajo", 0), mapa("abajo", 1)])
    a_png(a_paleta(ic, PAL, icono_pal), icono_pal, os.path.join(DEST, "icon.png"))
    ow = [mapa("abajo", 0), mapa("abajo", 1), mapa("arriba", 0), mapa("arriba", 1),
          mapa("lado", 0), mapa("lado", 1)]
    a_png(np.hstack(ow), PAL, os.path.join(DEST, "overworld.png"))
    for nombre, pal in (("normal", PAL), ("shiny", SHINY)):
        jasc(os.path.join(DEST, nombre + ".pal"), pal)
        jasc(os.path.join(DEST, "overworld_%s.pal" % nombre), pal)
    print("Señor de la Costa ->", DEST)
    if "--preview" in sys.argv:
        img = Image.new("RGB", (64 * 4 * 3 + 32 * 4 + 40, 64 * 4 + 32 * 4 + 20), (152, 208, 160))
        for k, a in enumerate((f0, f1, espalda())):
            im = Image.fromarray(a, "P"); im.putpalette([v for c in PAL for v in c])
            img.paste(im.convert("RGB").resize((256, 256), 0), (k * 266, 0))
        ici = Image.open(os.path.join(DEST, "icon.png")).convert("RGB")
        img.paste(ici.resize((128, 256), 0), (3 * 266, 0))
        owi = Image.open(os.path.join(DEST, "overworld.png")).convert("RGB")
        img.paste(owi.resize((192 * 4, 128), 0), (0, 266))
        img.save(sys.argv[-1])


if __name__ == "__main__":
    main()
