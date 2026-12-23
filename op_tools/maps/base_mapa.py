#!/usr/bin/env python3
"""Base común para los mapas exteriores del East Blue (Fase 4 en adelante).

Un Mapa se dibuja con un plano de letras y luego se le ponen encima edificios y objetos
copiados de los mapas de Pokémon Esmeralda (o dibujados aparte):

  ~  mar (con orilla de arena automática)      .  arena / tierra (borde de hierba automático)
  ,  hierba                                     f  flores
  T  bosque (árboles redondos de Calagua 2x2)   t  bosque de pinos (el de los bordes de ruta)
  =  acantilado (arriba, alto; abajo, bajo)     s  escalera en el acantilado (de 2 en 2)
  e  empedrado de Portual                       _  losas de Calagua
  #  arena sin bordes (se rellena luego)

Uso típico:
    M = Mapa("VillaSyrup", "villa_syrup", PLANO)
    M.copy(B.LAYOUT_..., ...)
    M.save(); M.preview(ruta)
"""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T
import compilador as K
from PIL import Image

GEN = "gTileset_General"
LAY = T.layouts()
_blocks = {}

LILY = "LAYOUT_LILYCOVE_CITY"
SP = "LAYOUT_SLATEPORT_CITY"
R104 = "LAYOUT_ROUTE104"
DW = "LAYOUT_DEWFORD_TOWN"
MV = "LAYOUT_MAUVILLE_CITY"
RB = "LAYOUT_RUSTBORO_CITY"
BFE = "LAYOUT_BATTLE_FRONTIER_OUTSIDE_EAST"
BFW = "LAYOUT_BATTLE_FRONTIER_OUTSIDE_WEST"


def blk(mid, coll=0, elev=3):
    return mid | (coll << 10) | (elev << 12)


def bloques(layout):
    if layout not in _blocks:
        _blocks[layout] = T.read_blocks(LAY[layout])
    return _blocks[layout]


AGUA = blk(368, 0, 1)
GRASS = blk(1)
FLOWERS = blk(4)
SIGN = blk(3, 1, 3)
TREE_A, TREE_B = blk(468, 1, 0), blk(469, 1, 0)
TREE_C, TREE_D = blk(476, 1, 0), blk(477, 1, 0)
TREE_E, TREE_F = blk(484, 1, 0), blk(485, 1, 0)
ACANTILADO = blk(121, 1, 0)
ESCALERA = (blk(175, 0, 3), blk(207, 0, 3))
ORILLA = {"NW": 283, "N": 284, "NE": 285, "W": 291, "C": 292, "E": 293,
          "SW": 299, "S": 300, "SE": 301, "iNE": 317, "iNW": 318, "iSE": 325, "iSW": 326}
PARCHE = {(1, 1): 280, (0, 1): 281, (-1, 1): 282, (1, 0): 288, (0, 0): 289, (-1, 0): 290,
          (1, -1): 296, (0, -1): 297, (-1, -1): 298}


class Mapa:
    def __init__(self, nombre, carpeta, plano=None, w=None, h=None, relleno=GRASS, prim=GEN):
        self.nombre, self.carpeta, self.prim = nombre, carpeta, prim
        self.C = K.Compilador(prim)
        if plano is not None:
            self.plano = [f for f in plano.strip("\n").split("\n")]
            self.H, self.W = len(self.plano), len(self.plano[0])
            assert all(len(f) == self.W for f in self.plano), [(i, len(f)) for i, f in enumerate(self.plano) if len(f) != self.W]
        else:
            self.W, self.H, self.plano = w, h, None
        self.out = [relleno] * (self.W * self.H)
        self.borde = AGUA
        self._rec = {}
        if self.plano:
            self._pintar()

    # ------------------------------------------------------------ básicos
    def put(self, x, y, v):
        if 0 <= x < self.W and 0 <= y < self.H:
            self.out[y * self.W + x] = v

    def get(self, x, y):
        return self.out[y * self.W + x]

    def fill(self, x0, y0, w, h, v):
        for y in range(y0, y0 + h):
            for x in range(x0, x0 + w):
                self.put(x, y, v)

    def bloquear(self, x, y):
        """Deja la casilla igual pero sin paso (puertas cerradas, etc.)."""
        v = self.get(x, y)
        self.put(x, y, (v & 0x3FF) | (1 << 10) | (3 << 12))

    def src(self, layout, x, y, recolor=None):
        l = LAY[layout]
        b = bloques(layout)[y * l["width"] + x]
        p, s, mid = l["primary_tileset"], l["secondary_tileset"], b & 0x3FF
        if recolor is None:
            return self.C.mt(p, s, mid) | (b & 0xFC00)
        key = (p, s, mid, recolor)
        if key not in self._rec:
            lo, hi = K.capas(p, s, mid)
            attr = self.C.src_attr(p, s, mid)
            lo2, hi2 = recolor(lo), recolor(hi)
            if lo2.tobytes() == lo.tobytes() and hi2.tobytes() == hi.tobytes():
                self._rec[key] = self.C.mt(p, s, mid)
            else:
                self._rec[key] = self.C.custom(lo2, hi2, attr & 0xFF, (attr >> 12) & 3)
        return self._rec[key] | (b & 0xFC00)

    def copy(self, layout, sx, sy, w, h, dx, dy, recolor=None, saltar=None):
        """Copia un trozo de un mapa de Esmeralda. saltar(x, y) -> True deja esa casilla como está."""
        for y in range(h):
            for x in range(w):
                if saltar and saltar(x, y):
                    continue
                self.put(dx + x, dy + y, self.src(layout, sx + x, sy + y, recolor))

    def img_de(self, layout, x, y):
        l = LAY[layout]
        b = bloques(layout)[y * l["width"] + x]
        lo, hi = K.capas(l["primary_tileset"], l["secondary_tileset"], b & 0x3FF)
        im = Image.new("RGBA", (16, 16))
        im.alpha_composite(lo)
        im.alpha_composite(hi)
        return im

    def tile_img(self, v):
        """Imagen de un bloque ya colocado."""
        mid = v & 0x3FF
        im = Image.new("RGBA", (16, 16))
        if mid < 512:
            lo, hi = K.capas(GEN, "gTileset_Petalburg", mid)
            im.alpha_composite(lo)
            im.alpha_composite(hi)
            return im
        entries, _ = self.C.metas[mid - 512]
        px = im.load()
        for i, t in enumerate(entries):
            ox, oy = (i % 2) * 8, ((i % 4) // 2) * 8
            for y in range(8):
                for x in range(8):
                    c = t[y][x]
                    if c is not None:
                        px[ox + x, oy + y] = c + (255,)
        return im

    def sobre(self, x, y, arte, coll=1, layer=None, behavior=0):
        """Pinta arte (16x16 RGBA) encima de lo que haya en (x, y)."""
        im = self.tile_img(self.get(x, y))
        if layer == K.LAYER_COVERED:
            self.put(x, y, blk(self.C.custom(im, arte, behavior, K.LAYER_COVERED), coll, 3))
        else:
            im.alpha_composite(arte)
            self.put(x, y, blk(self.C.custom(im, None, behavior, K.LAYER_NORMAL), coll, 3))

    def sobre_grande(self, x0, y0, arte, coll=1, arriba=0):
        """Pinta una imagen grande troceada en casillas. Las `arriba` filas de arriba se pintan
        por encima del personaje (sin colisión)."""
        w, h = arte.width // 16, arte.height // 16
        for j in range(h):
            for i in range(w):
                pieza = arte.crop((i * 16, j * 16, i * 16 + 16, j * 16 + 16))
                if pieza.getbbox() is None:
                    continue
                if j < arriba:
                    self.sobre(x0 + i, y0 + j, pieza, 0, K.LAYER_COVERED)
                else:
                    self.sobre(x0 + i, y0 + j, pieza, coll)

    # ------------------------------------------------------------ piezas
    def patch(self, x0, y0, w, h):
        P = [[280, 281, 282], [288, 289, 290], [296, 297, 298]]
        for y in range(h):
            for x in range(w):
                r = 0 if y == 0 else (2 if y == h - 1 else 1)
                c = 0 if x == 0 else (2 if x == w - 1 else 1)
                self.put(x0 + x, y0 + y, blk(P[r][c]))

    def pinos(self, x0, y0, w, h):
        for y in range(h):
            for x in range(w):
                par = (x0 + x) % 2 == 0
                if y == h - 1:
                    v = TREE_E if par else TREE_F
                elif (y0 + y) % 2 == 0:
                    v = TREE_A if par else TREE_B
                else:
                    v = TREE_C if par else TREE_D
                self.put(x0 + x, y0 + y, v)

    def arbol(self, x, y):
        self.copy(LILY, 19, 1, 2, 2, x, y)

    def barco_vela(self, x0, y0):
        self.copy(SP, 34, 44, 3, 3, x0, y0)

    def muelle(self, x0, y0, largo):
        """Muelle vertical de 2 de ancho hacia abajo; la punta (y0+largo) se puede atracar."""
        l = LAY[DW]
        p, s = l["primary_tileset"], l["secondary_tileset"]
        b, t = K.bloque(p, s, [552, 553, 553], 3, 1)
        b.alpha_composite(t)
        b = b.rotate(-90, expand=True)
        pieces = K.trocear(b, 1, 3)
        head, body = self.C.custom(pieces[0]), self.C.custom(pieces[1])
        punta = self.C.custom(self.img_de(DW, 13, 10))
        for xx in (0, 1):
            self.put(x0 + xx, y0, blk(head))
            for y in range(1, largo):
                self.put(x0 + xx, y0 + y, blk(body))
            self.put(x0 + xx, y0 + largo, blk(punta))

    def muelle_arriba(self, x0, y0, largo):
        """Muelle vertical de 2 de ancho hacia arriba; la punta (y0-largo) se puede atracar."""
        l = LAY[DW]
        p, s = l["primary_tileset"], l["secondary_tileset"]
        b, t = K.bloque(p, s, [552, 553, 553], 3, 1)
        b.alpha_composite(t)
        b = b.rotate(90, expand=True)
        pieces = K.trocear(b, 1, 3)
        head, body = self.C.custom(pieces[2]), self.C.custom(pieces[1])
        punta = self.C.custom(self.img_de(DW, 13, 10))
        for xx in (0, 1):
            self.put(x0 + xx, y0, blk(head))
            for y in range(1, largo):
                self.put(x0 + xx, y0 - y, blk(body))
            self.put(x0 + xx, y0 - largo, blk(punta))

    def corriente(self, x0, y0, w, h, d):
        """Corriente de mar (E, W, N, S) como las de base_mar, en este tileset."""
        import base_mar
        if not hasattr(self, "_corr"):
            self._corr = {k: base_mar.corriente(dx, dy, mb, self.C) for k, dx, dy, mb in
                          (("E", 1, 0, base_mar.MB_E), ("W", -1, 0, base_mar.MB_W),
                           ("N", 0, -1, base_mar.MB_N), ("S", 0, 1, base_mar.MB_S))}
        self.fill(x0, y0, w, h, self._corr[d])

    def pieza(self, tipo, x, y):
        """Roca pequeña, roca grande o remolino del mar (tileset primario)."""
        import base_mar
        for j, fila in enumerate(base_mar.PIEZAS[tipo]):
            for i, v in enumerate(fila):
                self.put(x + i, y + j, v)

    # ------------------------------------------------------------ plano
    def c(self, x, y):
        if 0 <= x < self.W and 0 <= y < self.H:
            return self.plano[y][x]
        return "~"

    def _pintar(self):
        tierra = lambda x, y: self.c(x, y) != "~"
        verde = lambda x, y: self.c(x, y) in ",Ttf=s"
        EMP = self.src(SP, 30, 40)
        LOSA = blk(self.src(LILY, 20, 8) & 0x3FF)
        for y in range(self.H):
            for x in range(self.W):
                ch = self.c(x, y)
                if ch == "~":
                    self.put(x, y, AGUA)
                elif ch == "T":
                    rx, ry = x, y
                    while self.c(rx - 1, y) == "T":
                        rx -= 1
                    while self.c(x, ry - 1) == "T":
                        ry -= 1
                    self.put(x, y, self.src(LILY, 19 + (x - rx) % 2, 1 + (y - ry) % 2))
                elif ch == "t":
                    rx = x
                    ry = y
                    while self.c(x, ry + 1) == "t":
                        ry += 1
                    par = x % 2 == 0
                    if y == ry:
                        v = TREE_E if par else TREE_F
                    elif y % 2 == 0:
                        v = TREE_A if par else TREE_B
                    else:
                        v = TREE_C if par else TREE_D
                    self.put(x, y, v)
                elif ch == ",":
                    self.put(x, y, GRASS)
                elif ch == "f":
                    self.put(x, y, FLOWERS)
                elif ch == "=":
                    self.put(x, y, ACANTILADO)
                elif ch == "s":
                    izq = self.c(x - 1, y) != "s" or (x - (x - 1 if self.c(x - 1, y) == "s" else x)) == 0
                    n = 0
                    xx = x
                    while self.c(xx - 1, y) == "s":
                        xx -= 1
                        n += 1
                    self.put(x, y, ESCALERA[n % 2])
                elif ch == "e":
                    self.put(x, y, EMP)
                elif ch == "_":
                    self.put(x, y, LOSA)
                elif ch == "#":
                    self.put(x, y, blk(289))
                elif ch == ".":
                    n, s, w, e = not tierra(x, y - 1), not tierra(x, y + 1), not tierra(x - 1, y), not tierra(x + 1, y)
                    if n or s or w or e:
                        k = ("N" if n else "S" if s else "") + ("W" if w else "E" if e else "")
                        self.put(x, y, blk(ORILLA[k]))
                        continue
                    diag = [(dx, dy) for dx in (-1, 1) for dy in (-1, 1) if not tierra(x + dx, y + dy)]
                    if diag:
                        dx, dy = diag[0]
                        self.put(x, y, blk(ORILLA["i" + ("N" if dy < 0 else "S") + ("W" if dx < 0 else "E")]))
                        continue
                    gx = 1 if verde(x + 1, y) else (-1 if verde(x - 1, y) else 0)
                    gy = 1 if verde(x, y + 1) else (-1 if verde(x, y - 1) else 0)
                    self.put(x, y, blk(PARCHE[(-gx, -gy)]))
                else:
                    raise ValueError("letra %r en %d,%d" % (ch, x, y))

    # ------------------------------------------------------------ guardar
    def save(self, paleta="foosha"):
        d = os.path.join(T.ROOT, "data/tilesets/secondary", self.carpeta)
        n = self.C.escribir(d)
        K.registrar(self.nombre, self.carpeta, n)
        if paleta:
            import paletas_lugar
            paletas_lugar.aplicar_secundario(paleta, d)
        d = os.path.join(T.ROOT, "data/layouts", self.nombre)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "map.bin"), "wb").write(struct.pack("<%dH" % len(self.out), *self.out))
        b = self.borde
        open(os.path.join(d, "border.bin"), "wb").write(struct.pack("<4H", b, b, b, b))

    def preview(self, ruta, prim="gTileset_GeneralFoosha"):
        T.load_tileset.cache_clear()
        L = {"width": self.W, "height": self.H, "primary_tileset": prim if self.prim == GEN else self.prim,
             "secondary_tileset": "gTileset_" + self.nombre}
        T.render_layout(L, self.out, grid=True).save(ruta)

    def main(self):
        self.save()
        if "--preview" in sys.argv:
            self.preview(sys.argv[sys.argv.index("--preview") + 1])
        print("%s: %dx%d" % (self.nombre, self.W, self.H))
