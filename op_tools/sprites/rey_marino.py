#!/usr/bin/env python3
"""SEÑOR DE LA COSTA: rey marino original (no es ningún Pokémon).

Una anguila gigante verde que sale del mar: cabeza enorme con la boca llena de
colmillos, ojos amarillos, bigotes largos, cresta y aletas rojas.
Se dibuja con formas (cuerpo a lo largo de una curva, cabeza con elipses) a 4x
y se reduce a la resolución de la GBA; luego se añaden contorno y detalles.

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
    (24, 32, 40),     # 1 contorno
    (136, 200, 120),  # 2 verde claro (brillo)
    (80, 152, 96),    # 3 verde
    (48, 112, 80),    # 4 verde oscuro
    (32, 72, 64),     # 5 verde sombra
    (240, 224, 168),  # 6 vientre claro
    (200, 168, 112),  # 7 vientre sombra
    (248, 152, 72),   # 8 aleta clara
    (216, 80, 48),    # 9 aleta
    (136, 40, 40),    # 10 aleta oscura
    (88, 16, 32),     # 11 boca
    (224, 104, 112),  # 12 lengua
    (248, 248, 240),  # 13 dientes / espuma
    (248, 216, 56),   # 14 ojo
    (88, 160, 224),   # 15 agua
]
SHINY = list(PAL)
SHINY[2:6] = [(200, 176, 120), (160, 128, 80), (120, 88, 56), (80, 56, 40)]   # pardo
SHINY[8:11] = [(120, 200, 248), (64, 136, 216), (40, 72, 144)]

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
        col = np.where(mancha & ~es_v, 2, col)
        self.pintar(dentro, col, 1)
        if aletas:   # aletas dorsales en el lado contrario al vientre
            for k in range(20, len(pts) - 40, 34):
                base = pts[k] - perp[k] * vientre * rad[k] * 0.8
                punta = base - perp[k] * vientre * rad[k] * 2.0 + tan[k] * rad[k] * 1.6
                atras = pts[k + 30] - perp[k + 30] * vientre * rad[k + 30] * 0.8
                self.triangulo(base, punta, atras, 2)
        return pts, perp, rad

    def triangulo(self, a, b, c, parte, color=None):
        X, Y = self.X, self.Y
        def lado(p, q):
            return (X - q[0]) * (p[1] - q[1]) - (p[0] - q[0]) * (Y - q[1])
        d1, d2, d3 = lado(a, b), lado(b, c), lado(c, a)
        m = ~(((d1 < 0) | (d2 < 0) | (d3 < 0)) & ((d1 > 0) | (d2 > 0) | (d3 > 0)))
        m &= self.parte == 0 if parte == 2 else True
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
    """Contorno de 1 px: borde exterior y separación entre cabeza/cuerpo/aletas."""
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
                if q == 0 or (q != p and q != 4 and prio[q] > prio[p]):
                    out[y, x] = CONT
                    break
    return out


def px(a, x, y, c):
    if 0 <= y < a.shape[0] and 0 <= x < a.shape[1]:
        a[y, x] = c


def cabeza(L, cx, cy, esc, boca):
    """Cabeza mirando a la izquierda. boca: 0 cerrada .. 1 muy abierta."""
    S = lambda v: v * esc
    # gorguera (aleta detrás de la cabeza)
    for k in range(4):
        a = -0.9 + k * 0.5
        base = (cx + S(0.16), cy + S(0.02))
        L.triangulo(base, (cx + S(0.16) + S(0.2) * math.cos(a), cy + S(0.02) + S(0.2) * math.sin(a)),
                    (cx + S(0.16) + S(0.2) * math.cos(a + 0.4), cy + S(0.02) + S(0.2) * math.sin(a + 0.4)), 2)
    # cresta
    for k in range(3):
        bx = cx - S(0.02) + k * S(0.07)
        L.triangulo((bx, cy - S(0.1)), (bx + S(0.05), cy - S(0.24) + k * S(0.02)), (bx + S(0.08), cy - S(0.08)), 3)
    ab = S(0.025 + 0.09 * boca)
    # mandíbula inferior
    L.elipse(cx - S(0.07), cy + S(0.07) + ab, S(0.17), S(0.06), 0, 3, ang=-0.12 - 0.35 * boca, sombreado=True)
    # interior de la boca
    if boca > 0:
        L.triangulo((cx - S(0.25), cy + S(0.05)), (cx + S(0.1), cy + S(0.03)), (cx - S(0.2), cy + S(0.05) + ab * 1.6), 3, BOCA)
        L.elipse(cx - S(0.06), cy + S(0.06) + ab * 0.7, S(0.1), S(0.03), LENGUA, 3)
    # cráneo y hocico
    L.elipse(cx, cy - S(0.02), S(0.17), S(0.12), 0, 3, sombreado=True)
    L.elipse(cx - S(0.13), cy + S(0.02), S(0.14), S(0.065), 0, 3, ang=0.08, sombreado=True)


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
    # bigotes largos
    for (ox, oy, fx, fy) in ((-0.27, 0.03, -0.38, 0.30), (-0.2, 0.05, -0.24, 0.36)):
        p0 = np.array([cx + S(ox), cy + S(oy)]); p3 = np.array([cx + S(fx), cy + S(fy)])
        p1 = p0 + np.array([-S(0.12), S(0.02)]); p2 = p3 + np.array([S(0.05), -S(0.1)])
        for x, y in bezier([p0, p1, p2, p3], 80):
            px(a, *P(x, y), A1)


def frente(boca, tam=64):
    L = Lienzo(tam)
    # cola que asoma del agua a la izquierda
    L.cuerpo([(0.02, 1.02), (0.06, 0.62), (0.3, 0.62), (0.34, 1.02)], 0.06, 0.07, vientre=-1)
    L.triangulo((0.02, 0.86), (-0.04, 0.68), (0.1, 0.8), 2)
    # cuerpo en S hasta el cuello
    L.cuerpo([(0.8, 1.05), (1.02, 0.6), (0.62, 0.66), (0.56, 0.34)], 0.12, 0.1, vientre=-1)
    cabeza(L, 0.42, 0.3, 1.25, boca)
    L.agua(0.86)
    idx, parte = L.reducir()
    idx = contorno(idx, parte)
    detalles(idx, 0.42, 0.3, 1.25, boca, tam)
    return idx


def pequeno(boca, mirar=-1, bob=0, tam=32):
    """Cabeza y cuello asomando del agua (icono y sprite del mapa)."""
    L = Lienzo(tam)
    L.cuerpo([(0.72, 1.05), (0.86, 0.7), (0.64, 0.62), (0.6, 0.4 + bob)], 0.15, 0.13, vientre=-1, aletas=False)
    cabeza(L, 0.5, 0.36 + bob, 1.55, boca)
    L.agua(0.84)
    idx, parte = L.reducir()
    idx = contorno(idx, parte)
    detalles(idx, 0.5, 0.36 + bob, 1.55, boca, tam)
    if mirar > 0:
        idx = idx[:, ::-1].copy()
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
    f0, f1 = frente(0.55), frente(1.0)
    a_png(np.vstack([f0, f1]), PAL, os.path.join(DEST, "anim_front.png"))
    a_png(f0[:, ::-1].copy(), PAL, os.path.join(DEST, "back.png"))
    icono_pal = leer_jasc(os.path.join(RAIZ, "graphics/pokemon/icon_palettes/pal4.pal"))
    ic = np.vstack([pequeno(0.6), pequeno(1.0, bob=0.03)])
    a_png(a_paleta(ic, PAL, icono_pal), icono_pal, os.path.join(DEST, "icon.png"))
    ow = [pequeno(0.6), pequeno(1.0, bob=0.03), pequeno(0.2, mirar=1), pequeno(0.5, mirar=1, bob=0.03),
          pequeno(0.6), pequeno(1.0, bob=0.03)]
    a_png(np.hstack(ow), PAL, os.path.join(DEST, "overworld.png"))
    for nombre, pal in (("normal", PAL), ("shiny", SHINY)):
        jasc(os.path.join(DEST, nombre + ".pal"), pal)
        jasc(os.path.join(DEST, "overworld_%s.pal" % nombre), pal)
    print("Señor de la Costa ->", DEST)
    if "--preview" in sys.argv:
        img = Image.new("RGB", (64 * 4 * 3 + 32 * 4 + 40, 64 * 4 + 32 * 4 + 20), (40, 40, 48))
        for k, a in enumerate((f0, f1, f0[:, ::-1])):
            im = Image.fromarray(a, "P"); im.putpalette([v for c in PAL for v in c])
            img.paste(im.convert("RGB").resize((256, 256), 0), (k * 266, 0))
        ici = Image.open(os.path.join(DEST, "icon.png")).convert("RGB")
        img.paste(ici.resize((128, 256), 0), (3 * 266, 0))
        owi = Image.open(os.path.join(DEST, "overworld.png")).convert("RGB")
        img.paste(owi.resize((192 * 4, 128), 0), (0, 266))
        img.save(sys.argv[-1])


if __name__ == "__main__":
    main()
