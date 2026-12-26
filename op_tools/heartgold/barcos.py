#!/usr/bin/env python3
"""Los barcos amarrados en los puertos: el de cada banda, recortado de las láminas del usuario.

Son figuras de 64x64 como las de los gigantes, así que se mecen solas y no gastan memoria de texturas
del mapa. Cada una ocupa el hueco de una figura fija del juego que aquí no sale.

Cada figura lleva solo la vista con la que está amarrada (2 cuadros, 4 KB). Con las cuatro vistas
(16 KB) se llenaba la memoria de vídeo y tu barca salía en negro.

No hay lámina del barco de Buggy, de Wapol ni de Baroque Works: en esos puertos queda un pesquero."""
import os
import sys

import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
LAMINAS = os.path.join(AQUI, "..", "..", "heartgold", "laminas", "barcos_")

# cajas de cada vista en su lámina: arriba (popa), abajo (proa), izquierda y derecha
_BARATIE = {n: {"arriba": (517, a + 4, 735, b - 4), "abajo": (746, a + 4, 978, b - 4), "izquierda": (990, a + 4, 1224, b - 4),
                "derecha": (1234, a + 4, 1514, b - 4)}
            for n, a, b in (("dreadnaught", 102, 305), ("mihawk", 315, 505), ("sabagashira", 515, 696),
                            ("fullbody", 702, 898))}
_ARLONG = {n: {"abajo": (141, a, 251, b), "izquierda": (256, a, 391, b), "arriba": (396, a, 505, b),
               "derecha": (510, a, 626, b)}
           for n, a, b in (("shark", 229, 381), ("marina", 498, 640), ("pesquero", 747, 855))}
BARCOS = {                       # nombre: (lámina, vistas, ancho de perfil en el juego)
    "redforce": ("rojo", {"derecha": (100, 18, 735, 438), "izquierda": (800, 18, 1435, 438),
                          "abajo": (290, 505, 570, 990), "arriba": (975, 462, 1200, 988)}, 62),
    "bezan": ("syrup", {"abajo": (932, 218, 1118, 407), "arriba": (932, 418, 1118, 602),
                        "izquierda": (932, 620, 1118, 792), "derecha": (932, 803, 1118, 975)}, 60),
    "dreadnaught": ("baratie", _BARATIE["dreadnaught"], 62),
    "mihawk": ("baratie", _BARATIE["mihawk"], 44),
    "sabagashira": ("baratie", _BARATIE["sabagashira"], 58),
    "fullbody": ("baratie", _BARATIE["fullbody"], 54),
    "shark": ("arlong", _ARLONG["shark"], 60),
    "marina": ("arlong", _ARLONG["marina"], 54),
    "pesquero": ("arlong", _ARLONG["pesquero"], 42),
}
# dónde amarra cada uno (casillas del plano de su isla): (barco, x, z, mira, lo que se lee)
_PESCA = ["Una barca de pesca.", "Huele a sardina."]
PUERTOS = {
    "foosha": [("redforce", 38, 29, "izquierda", ["El Red Force, el barco de los", "Piratas del Pelirrojo."]),
               ("pesquero", 22, 29, "derecha", _PESCA)],
    "shells": [("marina", 23, 56, "derecha", ["Un buque de la Marina.", "Lo vigilan día y noche."])],
    "orange": [("pesquero", 22, 55, "derecha", _PESCA)],
    "syrup": [("bezan", 24, 3, "derecha", ["El Bezan Black, el barco de los", "Piratas del Gato Negro."])],
    "cucharon": [("dreadnaught", 55, 16, "izquierda", ["El Dreadnaught Sabre, el buque", "de Don Krieg. Está hecho trizas."]),
                 ("sabagashira", 32, 27, "izquierda", ["El Sabagashira I, el barco", "con cabeza de pez del Baratie."]),
                 ("mihawk", 8, 14, "derecha", ["Una barca negra como un ataúd,", "con velas verdes encendidas."]),
                 ("fullbody", 14, 27, "derecha", ["El barco del capitán Fullbody,", "de la Marina."])],
    "conomi": [("shark", 86, 53, "izquierda", ["El Shark Superb, el barco de", "los Piratas de Arlong."])],
    "loguetown": [("marina", 40, 59, "derecha", ["Un buque de la Marina.", "Es el puerto de Smoker."]),
                  ("pesquero", 72, 59, "izquierda", _PESCA)],
    "whiskey": [("pesquero", 68, 55, "izquierda", _PESCA)],
    "alabasta": [("marina", 63, 90, "derecha", ["Un buque de la Marina.", "Siguen a alguien."])],
}


# las figuras que hacen falta (un barco visto de un lado) y el hueco que ocupa cada una
HUECOS = ["LAPRAS", "DRATINI", "DRAGONITE", "MEWTWO", "MILTANK", "BLISSEY", "KANGASKHAN", "BAYLEEF",
          "AIPOM", "MARILL", "MURKROW", "SUICUNE", "ENTEI", "RAIKOU"]
VARIANTES = sorted({(n, mira) for puerto in PUERTOS.values() for n, _x, _z, mira, _l in puerto})
assert len(VARIANTES) <= len(HUECOS), "faltan huecos de figura para los barcos"
MUNECO = {"barco_%s_%s" % v: "SPRITE_FOLLOWER_MON_STATIC_" + h for v, h in zip(VARIANTES, HUECOS)}


def casco(a, b):
    """Las casillas que tapa un barco amarrado en (a, b)."""
    return {(a + dx, b + dz) for dx in range(-2, 3) for dz in range(-2, 2)}


def sitio(rejilla, x, z, ocupado=()):
    """La casilla más cercana a (x, z) con agua libre de sobra para un barco."""
    def libre(a, b):
        return all(0 <= d < len(rejilla) and 0 <= c < len(rejilla[0]) and rejilla[d][c] == "~" and (c, d) not in ocupado
                   for c, d in casco(a, b))
    cerca = sorted(((dx * dx + dz * dz, x + dx, z + dz) for dx in range(-16, 17) for dz in range(-16, 17)))
    for _, a, b in cerca:
        if libre(a, b):
            return a, b
    raise AssertionError("no hay sitio para un barco cerca de %d, %d" % (x, z))


def amarrar(isla):
    """Apunta en la isla dónde queda cada barco (en casillas de su plano) y cierra el agua que ocupa.
    Se llama con el mapa ya enmarcado: así caben también en el mar abierto de alrededor."""
    mx, mz = isla["desfase"], isla["desfase_z"]
    isla["marco"], isla["barcos"], ocupado = (mx, mz), [], set()
    for nombre, x, z, mira, lineas in PUERTOS.get(isla["clave"], ()):
        a, b = sitio(isla["rejilla"], x + mx, z + mz, ocupado)
        ocupado |= casco(a, b)
        isla["barcos"].append((nombre, a - mx, b - mz, mira, lineas))
    isla["bloqueos"] = isla["bloqueos"] | ocupado


def _recorta(lamina, caja):
    """Fuera el papel (o el fondo azul) de alrededor; la espuma del agua se queda."""
    from munecos import L          # aquí dentro: islas.py importa este módulo y no necesita los muñecos
    a = np.array(lamina.crop(caja)).astype(int)
    orla = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    fondo = np.median(orla, axis=0)
    igual = np.abs(a - fondo).max(axis=2) <= 26
    if fondo.min() > 215:                    # papel claro con cuadrícula o manchas
        igual |= (a.min(axis=2) > 228) & (a.max(axis=2) - a.min(axis=2) < 14)
    etq, _ = L._componentes(igual)
    borde = set(np.concatenate([etq[0], etq[-1], etq[:, 0], etq[:, -1]])) - {0}
    lleno = ~np.isin(etq, list(borde))
    etq, tam = L._componentes(lleno)
    for i in range(1, len(tam)):
        if tam[i] < 0.02 * max(tam[1:]):
            lleno[etq == i] = False
    ys, xs = np.nonzero(lleno)
    rgba = np.dstack([a, lleno * 255]).astype(np.uint8)
    return Image.fromarray(rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")


def _reduce(img, esc):
    tam = (max(1, round(img.width * esc)), max(1, round(img.height * esc)))
    pre = img.convert("RGBa").resize(tam, Image.LANCZOS).convert("RGBA")
    a = np.array(pre)
    a[..., 3] = np.where(a[..., 3] > 120, 255, 0)
    return Image.fromarray(a, "RGBA")


def hoja(nombre, mira):
    """Los dos cuadros de la figura: el barco visto de ese lado y el mismo un punto más alto."""
    from munecos import L
    lam_n, vistas, ancho = BARCOS[nombre]
    lam = Image.open(LAMINAS + lam_n + ".webp").convert("RGB")
    fig = _recorta(lam, vistas[mira])
    esc = ancho / _recorta(lam, vistas["derecha"]).width     # el mismo tamaño se mire por donde se mire
    fig = _reduce(fig, min(esc, 62 / fig.height, 62 / fig.width))
    pal = L.paleta_croma([fig], 15)
    idx = L.indexar(fig, pal)
    h, w = idx.shape
    cuadros = []
    for sube in (0, 1):
        lienzo = np.zeros((64, 64), np.uint8)
        y0, x0 = 63 - sube - h, (64 - w) // 2
        lienzo[y0:y0 + h, x0:x0 + w] = idx
        cuadros.append(lienzo)
    return np.vstack(cuadros), pal


def instalar(destino):
    """Da de alta las figuras (después de munecos.registrar)."""
    from munecos import guardar16
    base = os.path.join(destino, "files", "fielddata", "field_sprites")
    with open(os.path.join(base, "field_sprites.order")) as f:
        orden = f.read()
    if "op_barco_" in orden:
        return
    primero = len([l for l in orden.split("\n") if l])
    nombres = ["%s_%s" % v for v in VARIANTES]
    for n, variante in zip(nombres, VARIANTES):
        carpeta = os.path.join(base, "follower_pokemon", "op_barco_" + n)
        os.makedirs(carpeta, exist_ok=True)
        idx, pal = hoja(*variante)
        for archivo in ("op_barco_%s.png" % n, "op_barco_%s_shiny.png" % n):
            guardar16(idx, pal, os.path.join(carpeta, archivo))
    with open(os.path.join(base, "field_sprites.order"), "w") as f:
        f.write(orden.rstrip("\n") + "".join("\nop_barco_%s.nsbtx" % n for n in nombres) + "\n")

    def cambiar(ruta, hacer):
        ruta = os.path.join(destino, *ruta.split("/"))
        with open(ruta) as f:
            s = f.read()
        with open(ruta, "w") as f:
            f.write(hacer(s))

    def meson(s):
        lista = "follower_mon_big_files = [\n"
        assert lista in s
        return s.replace(lista, lista + "".join("    { 'mon' : 'op_barco_%s', 'form' : '' },\n" % n for n in nombres), 1)

    def constantes(s):
        i = s.rindex("#endif")
        return s[:i] + "".join("#define MMODEL_OP_BARCO_%s %d\n" % (n.upper(), primero + k)
                               for k, n in enumerate(nombres)) + "\n" + s[i:]

    def tabla(s):
        lineas = s.split("\n")
        modelo = next(l for l in lineas if l.startswith("\t.short SPRITE_FOLLOWER_MON_KYOGRE,"))
        for n in nombres:
            sprite = MUNECO["barco_" + n]
            (i,) = [i for i, l in enumerate(lineas) if l.startswith("\t.short %s," % sprite)]
            lineas[i] = modelo.replace("SPRITE_FOLLOWER_MON_KYOGRE", sprite).replace(
                "MMODEL_FOLLOWER_MON_KYOGRE", "MMODEL_OP_BARCO_" + n.upper())
        return "\n".join(lineas)

    cambiar("files/fielddata/field_sprites/meson.build", meson)
    cambiar("include/constants/mmodel.h", constantes)
    cambiar("asm/overlay_01_sprite_data.s", tabla)
    print("barcos amarrados: %d figuras" % len(nombres))


if __name__ == "__main__":
    if sys.argv[1] == "--hoja":               # hoja de control: python3 barcos.py --hoja salida.png
        h = Image.new("RGB", (2 * 66, len(VARIANTES) * 66), (60, 120, 200))
        for k, v in enumerate(VARIANTES):
            idx, pal = hoja(*v)
            rgb = np.array([(60, 120, 200)] + list(pal) + [(0, 0, 0)] * (15 - len(pal)), np.uint8)[idx]
            for j in range(2):
                h.paste(Image.fromarray(rgb[64 * j:64 * j + 64]), (66 * j, 66 * k))
        h.resize((h.width * 2, h.height * 2), Image.NEAREST).save(sys.argv[2])
    else:
        instalar(sys.argv[1])
