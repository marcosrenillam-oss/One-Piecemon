#!/usr/bin/env python3
"""Animaciones propias de las técnicas en HeartGold. Cada técnica usa el dibujo de su fila en la
lámina del personaje (heartgold/efectos, ver efectos_recortar.py) y uno de los movimientos de
heartgold/anim_op.c. Aquí se convierten los dibujos en sprites de DS, se meten en el archivo de
animaciones de combate (a/0/1/0), se escriben las tablas y se enganchan al combate."""
import json
import os
import struct

import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, "..", ".."))
EFECTOS = os.path.join(RAIZ, "heartgold", "efectos")
ESMERALDA = os.path.join(RAIZ, "graphics", "battle_anims", "sprites", "onepiece")

# el movimiento de cada una de las 21 técnicas, en el orden de la lámina (letras de anim_op.c)
PATRONES = {
    "igaram": "oooupgosodpusposuoouF",
    "missmonday": "ggtemgcdrgtacetmguekG",
    "mr5": "pkkpnngockknglpkavklF",
    "dorry": "tggttgccmcmpgGmcGcmtF",
    "brogy": "tmgmcgtmkgcmgctGcuvgF",
    "mr3": "kmcgcmmukmcuckmcvmkmF",
    "goldenweek": "kccckkkkcckmckkkcccvF",
    "valentine": "tuutuczhceszcuczrzrcF",
    "robin": "ggttgsdrkdgkgcGdrslgF",
    "luffy": "bMBebbecheGBcGGMzGrzF",
    "buggy": "tugppsrvgawmrvuaxallF",
    "usopp": "panappcaapGcppkkmGauF",
    "kuro": "tsutxdxutrutxtxuxuerF",
    "krieg": "egsgesgwcnsmspoulsklF",
    "sanji": "gggcgrzcmxrgegkugmemF",
    "arlong": "tetpettrexswxlkuorcrF",
    "smoker": "vgppnpnpnukvcnnerrkvF",
    "higuma": "tgdsgtxtgdxesttugxetF",
    "zoro": "xcxretpmmxeGptrmetGuF",
    "nami": "gpupppcrdaluppvurdllF",
    "alvida": "ggtcdsexcceuterggmeeF",
    "morgan": "tgsttgduerctctxuctccF",
    "chopper": "uddgsezguvuducsezmuuG",
    "wapol": "guurpsguvlcsluvpsovrF",
    "dalton": "tgseetsucestreuvvGuxF",
    "chess": "plpppdl",
    "kuromarimo": "ggrgnmu",
    "chessmarimo": "pglegmF",
    # Alabasta
    "crocodile": "ptcglsmolrtcndrsrpocF",
    "mr1": "ttxmussetttrpkpottslF",
    "doublefinger": "pmelplteteocsktplmklF",
    "bonclay": "gtrtdumrzendrtvutudvF",
    "ace_al": "gpopookcksGxckrmlokoF",
    "vivi": "tpvdguupdduugudvvuueF",
    # Jaya
    "bellamy": "gguggmeeggzmumwuezerF",
    "sarquiss": "tsdttxrsetxetsxtwtxpF",
    "cricket": "gpkekgnglrckkekzpnopF",
    "augur": "ppdppuppkpdppuplpdplF",
    "docq": "aaunnnneeddnnaannedkF",
    "mr4": "gpkpaoF", "merry": "gggelrG", "lassoo": "paadaen",
    "pell": "tztpeet", "chaka": "ttededn",
}
HAKI = {("luffy", 14), ("luffy", 15), ("luffy", 18), ("luffy", 21)}      # el brazo negro y rojo
DURACION = dict(F=62, G=44, n=46, l=44, z=40, a=40, u=40, s=40, r=40, h=40, m=34, M=34, o=38, t=30, g=30, p=30,
                b=32, B=32, x=32, e=30, c=32, v=40, d=34, w=36, k=32)
TAMANOS = [(32, 16), (32, 32), (64, 32), (64, 64)]
FORMA = {(32, 16): (1, 2), (32, 32): (0, 2), (64, 32): (1, 3), (64, 64): (0, 3)}      # shape, size del OAM
CUADROS = 3


from tecnicas import PATRONES_SKY     # las de Skypiea van junto a sus técnicas
PATRONES.update(PATRONES_SKY)
import sabaody            # el archipiélago: sus efectos son las tiras de su paquete (laminas/sb_vfx)
PATRONES.update(sabaody.PATRONES)
import arcos              # los paquetes 28 en adelante: laminas/ar_vfx, de las muestras de efectos del usuario
PATRONES.update(arcos.PATRONES)
VFX = os.path.join(RAIZ, "heartgold", "laminas", "sb_vfx")
# tipo de efecto de la tabla -> tira que lo dibuja
TIRA = dict(rafaga="corte", doble="corte", velocidad="lightstep", cura="bubble", red="room", onda="form",
            fuego="light", proyectil="laser")


def de_vfx(quien, vfx):
    """Los tres primeros fotogramas de la tira (inicio, avance, impacto), uno debajo de otro."""
    tira = "metal" if vfx == "proyectil" and quien == "kid" else TIRA.get(vfx, vfx)
    im = np.array(Image.open(os.path.join(VFX, tira + ".png")).convert("RGBA"))
    rgba = np.concatenate([im[:, 64 * k:64 * (k + 1)] for k in range(CUADROS)], axis=0)
    if vfx == "velocidad":                  # la estela dorada, en azul claro para quien no es de luz
        rgba = rgba[..., [2, 1, 0, 3]]
    elif vfx == "fuego":
        rgba = rgba.copy()
        rgba[..., 1] = (rgba[..., 1].astype(int) * 11 // 20).astype(np.uint8)
        rgba[..., 2] //= 3
    return rgba.copy()

# ---------------- formatos de sprite de DS ----------------
def _fichero(magia, version, bloques):
    cuerpo = b"".join(n + struct.pack("<I", len(d) + 8) + d for n, d in bloques)
    return magia + b"\xff\xfe" + version + struct.pack("<IHH", 16 + len(cuerpo), 16, len(bloques)) + cuerpo


def nclr(colores):
    datos = b"".join(struct.pack("<H", (r >> 3) | (g >> 3) << 5 | (b >> 3) << 10) for r, g, b in colores)
    datos = datos.ljust(32, b"\0")
    return _fichero(b"RLCN", b"\x00\x01", [(b"TTLP", struct.pack("<IIII", 3, 0, len(datos), 16) + datos)])


def ncgr(indices, w, h):
    """indices: matriz (h * cuadros, w). Cada fotograma, sus teselas seguidas."""
    out = bytearray()
    for f in range(indices.shape[0] // h):
        for ty in range(h // 8):
            for tx in range(w // 8):
                t = indices[f * h + ty * 8:f * h + ty * 8 + 8, tx * 8:tx * 8 + 8].ravel()
                out += bytes(int(t[i]) | int(t[i + 1]) << 4 for i in range(0, 64, 2))
    cab = struct.pack("<HHIIIII", 0xFFFF, 0xFFFF, 3, 0x10, 0, len(out), 0x18)
    return _fichero(b"RGCN", b"\x01\x01", [(b"RAHC", cab + bytes(out))])


def ncer(w, h):
    """Una celda por fotograma (nombres de tesela en bloques de 64 bytes)."""
    forma, tam = FORMA[(w, h)]
    paso = (w // 8) * (h // 8) // 2
    radio = int((w * w + h * h) ** 0.5 / 2) // 4 + 1
    celdas, oams = b"", b""
    for f in range(CUADROS):
        celdas += struct.pack("<HHI", 1, radio, f * 6)
        oams += struct.pack("<HHH", ((-h // 2) & 0xFF) | forma << 14, ((-w // 2) & 0x1FF) | tam << 14, f * paso)
    datos = struct.pack("<HHIIIII", CUADROS, 0, 0x18, 1, 0, 0, 0) + celdas + oams
    datos = datos.ljust((len(datos) + 3) // 4 * 4, b"\0")
    return _fichero(b"RECN", b"\x00\x01", [(b"KBEC", datos)])


def nanr():
    """Una secuencia por fotograma: se elige con ManagedSprite_SetAnim."""
    n = CUADROS
    secuencias = b"".join(struct.pack("<HHHHII", 1, 0, 0, 1, 2, i * 8) for i in range(n))
    marcos = b"".join(struct.pack("<IHH", i * 4, 4, 0xBEEF) for i in range(n))
    elementos = b"".join(struct.pack("<HH", i, 0xCCCC) for i in range(n))
    off_marcos = 0x18 + len(secuencias)
    off_datos = off_marcos + len(marcos)
    cab = struct.pack("<HHIIIII", n, n, 0x18, off_marcos, off_datos, 0, 0)
    return _fichero(b"RNAN", b"\x00\x01", [(b"KNBA", cab + secuencias + marcos + elementos)])


# ---------------- dibujos ----------------
def indexar(rgba):
    """(matriz de índices, colores) con el 0 transparente."""
    op = rgba[..., 3] >= 128
    cols = sorted({tuple(int(v) for v in c) for c in rgba[op][:, :3]})
    assert len(cols) <= 15, len(cols)
    pos = {c: i + 1 for i, c in enumerate(cols)}
    out = np.zeros(op.shape, np.uint8)
    for y, x in zip(*np.nonzero(op)):
        out[y, x] = pos[tuple(int(v) for v in rgba[y, x, :3])]
    return out, [(0, 248, 0)] + cols


def _esmeralda(nombre):
    im = Image.open(os.path.join(ESMERALDA, nombre + ".png"))
    idx = np.asarray(im)
    rgb = np.asarray(im.convert("RGB"))
    rgba = np.zeros(idx.shape + (4,), np.uint8)
    rgba[..., :3], rgba[..., 3] = rgb, (idx != 0) * 255
    return rgba


def _goma(haki):
    """El tramo de brazo, repetido a lo ancho; con Haki, negro y rojo."""
    a = np.concatenate([_esmeralda("goma")] * 2, axis=1).copy()
    if haki:
        luz = a[..., :3].astype(int).sum(axis=2)
        for tope, color in ((1000, (232, 72, 72)), (560, (136, 16, 32)), (380, (40, 0, 8))):
            a[(luz <= tope) & (a[..., 3] > 0), :3] = color
    return a


# ---------------- montaje ----------------
def instalar(phg, anims, tecnicas):
    """anims: la lista de ficheros de a/0/1/0, que se amplía. tecnicas: {número de movimiento:
    (personaje, número de técnica 1..21)}."""
    indice = json.load(open(os.path.join(EFECTOS, "indice.json")))
    base = len(anims)
    celdas = [base + i for i in range(len(TAMANOS))]
    anims += [ncer(w, h) for w, h in TAMANOS]
    secuencias = [base + len(TAMANOS) + i for i in range(len(TAMANOS))]
    anims += [nanr() for _ in TAMANOS]
    dibujos = []                    # (fichero NCGR, tamaño, fotogramas)

    hechos = {}                     # los que se repiten se guardan una vez

    def meter(rgba, w, h):
        llave = (w, h, rgba.tobytes())
        if llave in hechos:
            return hechos[llave]
        hechos[llave] = len(dibujos)
        idx, cols = indexar(rgba)
        dibujos.append((len(anims), TAMANOS.index((w, h)), rgba.shape[0] // h))
        anims.append(ncgr(idx, w, h))
        anims.append(nclr(cols))
        return len(dibujos) - 1

    estrella = meter(_esmeralda("estrella"), 32, 32)
    goma = meter(_goma(False), 32, 16)
    haki = meter(_goma(True), 32, 16)
    movs = []
    for mov, (quien, n) in sorted(tecnicas.items()):
        nombre = "%s_%02d" % (quien, n)
        if quien in arcos.TIRAS:
            w, h, f = 64, 64, CUADROS
            rgba = arcos.tira(quien, n - 1)
        elif quien in sabaody.DIBUJOS:
            w, h, f = 64, 64, CUADROS
            rgba = de_vfx(quien, sabaody.DIBUJOS[quien][n - 1])
        else:
            w, h, f = indice[nombre]
            rgba = np.asarray(Image.open(os.path.join(EFECTOS, nombre + ".png")).convert("RGBA"))
        assert rgba.shape[:2] == (h * f, w), (nombre, rgba.shape)
        assert f <= CUADROS, nombre
        patron = PATRONES[quien][n - 1]
        brazo = 0
        if quien == "luffy" and patron in "bBMGF":
            brazo = 2 if (quien, n) in HAKI else 1
        movs.append((mov, meter(rgba, w, h), patron, brazo, DURACION[patron]))
        anims[mov] = struct.pack("<III", 0, DURACION[patron] + 4, 4)      # guion: esperar y terminar
    _codigo(phg, dibujos, celdas, secuencias, movs, estrella, goma, haki)
    return len(movs)


def _codigo(phg, dibujos, celdas, secuencias, movs, estrella, goma, haki):
    s = ["", "// generado por efectos.py", "typedef struct OpFx {", "    u16 ncgr;", "    u8 size;", "    u8 frames;",
         "} OpFx;", "typedef struct OpMov {", "    u16 move;", "    u16 fx;", "    u8 patron;", "    u8 brazo;",
         "    u8 dur;", "} OpMov;",
         "#define OP_FX_ESTRELLA %d" % estrella, "#define OP_FX_GOMA %d" % goma, "#define OP_FX_HAKI %d" % haki,
         "static const u16 sCell[] = { %s };" % ", ".join(map(str, celdas)),
         "static const u16 sAnim[] = { %s };" % ", ".join(map(str, secuencias)),
         "static const OpFx sFx[] = {"]
    s += ["    { %d, %d, %d }," % d for d in dibujos]
    s += ["};", "static const OpMov sMov[] = {"]
    s += ["    { %d, %d, '%s', %d, %d }," % m for m in movs]
    s += ["};"]
    motor = open(os.path.join(RAIZ, "heartgold", "anim_op.c")).read()
    corte = motor.index("#define OP_RES")
    ruta = os.path.join(phg, "src", "battle", "battle_hp_bar.c")
    c = open(ruta).read()
    if "OpAnim_Lanzar" not in c:
        with open(ruta, "w") as f:
            f.write(c + motor[:corte] + "\n".join(s) + "\n\n" + motor[corte:])

    ruta = os.path.join(phg, "asm", "overlay_12_battle_controller_opponent.s")
    a = open(ruta).read()
    if "OpAnim_Lanzar" not in a:
        llamada = "\tadd r3, sp, #0x1c\n\tbl ov07_0221C01C\n"
        assert a.count(llamada) == 1
        a = a.replace(llamada, llamada + "\tldr r0, [sp]\n\tldr r1, [sp, #0xc]\n\tldr r2, [sp, #0x84]\n\tbl OpAnim_Lanzar\n")
        a = a.replace('\t.include "global.inc"\n', '\t.include "global.inc"\n\t.public OpAnim_Lanzar\n', 1)
        with open(ruta, "w") as f:
            f.write(a)
