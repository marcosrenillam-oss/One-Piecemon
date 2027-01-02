#!/usr/bin/env python3
"""Cambios del motor para tener todas las islas en un solo océano: la matriz del mapa crece y las
texturas de cada isla se cambian en alta mar sin parar el juego (heartgold/oceano_op.c)."""
import os
import re
import sys

import nsbmd
import oceano
from islas import EDIFICIOS_DE_AREA, ISLAS, TEXTURAS_DE_AREA
from navegar import cambiar

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
TROZOS = oceano.ANCHO * oceano.ALTO


def reservas(destino):
    """Lo que ocupan en la memoria de vídeo los juegos de texturas del mar: (el mayor suelo con sus
    edificios, la mayor paleta de suelo) y (0, la mayor paleta de edificios)."""
    tam = []
    for partes, tabla in ((("4", "4"), TEXTURAS_DE_AREA), (("7", "0"), EDIFICIOS_DE_AREA)):
        datos, _ = nsbmd.narc_leer(open(os.path.join(destino, "files", "a", "0", *partes), "rb").read())
        tam.append([])
        for a in areas():
            x = datos[tabla[a]]
            o = nsbmd.u32(x, 16)
            tam[-1].append((nsbmd.u16(x, o + 12) * 8, nsbmd.u16(x, o + 0x30) * 8))
    sube = lambda v: -(-v // 16) * 16
    return [(sube(max(s[0] + c[0] for s, c in zip(*tam))), sube(max(s[1] for s in tam[0]))),
            (0, sube(max(c[1] for c in tam[1])))]


def areas():
    return sorted({i["area"] for i in ISLAS if i["clave"] in oceano.CARTA})


def instalar(destino):
    r = lambda *p: os.path.join(destino, *p)
    # la matriz: sitio para todos los trozos del océano (las alturas solo las usan los mapas del juego)
    h, c = r("include", "map_matrix.h"), r("src", "map_matrix.c")
    cambiar(h, "#define MAP_MATRIX_MAX_NAME_LENGTH 16\n",
            "#define MAP_MATRIX_MAX_NAME_LENGTH 16\n#define OP_MATRIZ_TROZOS           %d\n" % TROZOS)
    cambiar(h, "    u16 headers[MAP_MATRIX_MAX_SIZE];\n", "    u16 headers[OP_MATRIZ_TROZOS];\n")
    cambiar(h, "    MAPDATA maps;\n", "    struct {\n        u16 models[OP_MATRIZ_TROZOS];\n    } maps;\n")
    cambiar(c, "    for (i = 0; i < MAP_MATRIX_MAX_SIZE; i++) {\n        map_matrix_data->headers[i] = 0;\n"
               "        map_matrix_data->altitudes[i] = 0;\n",
            "    for (i = 0; i < MAP_MATRIX_MAX_SIZE; i++) {\n        map_matrix_data->altitudes[i] = 0;\n    }\n"
            "    for (i = 0; i < OP_MATRIZ_TROZOS; i++) {\n        map_matrix_data->headers[i] = 0;\n")
    cambiar(c, "    GF_ASSERT(y * matrix_width + x < MAP_MATRIX_MAX_SIZE);\n",
            "    if (y * matrix_width + x >= MAP_MATRIX_MAX_SIZE) {\n        return 0;\n    }\n")
    cambiar(r("src", "field_system.c"), "HEAP_ID_FIELD2, 0x1C000)", "HEAP_ID_FIELD2, 0x%X)" % (0x1C000 + 0x4000))

    # las texturas
    asm = r("asm", "overlay_01_021FB878.s")
    s = open(asm).read()
    if "OpOceano_Suelo" not in s:
        nombres = iter(("OpOceano_Suelo", "OpOceano_Casas", "OpOceano_Cero"))
        i, j = s.index("AreaDataManager_Load: ;"), s.index("thumb_func_end AreaDataManager_Load")
        cuerpo, n = re.subn(r"bl GF3dRender_AllocAndLoadTexResources", lambda m: "bl " + next(nombres), s[i:j])
        assert n == 3
        s = s[:i] + cuerpo + s[j:]
        s = s.replace("\n\t.text\n", "\n\t.extern OpOceano_Suelo\n\t.extern OpOceano_Casas\n\t.extern OpOceano_Cero\n\t.text\n", 1)
        assert ".extern OpOceano_Suelo" in s
        open(asm, "w").write(s)

    f = r("src", "field", "fieldmap.c")
    cambiar(f, "static BOOL FieldMap_ChangeZone(FieldSystem *fieldSystem);\n",
            "static BOOL FieldMap_ChangeZone(FieldSystem *fieldSystem);\n"
            "static void OpOceano_Empezar(FieldSystem *fieldSystem);\n"
            "static void OpOceano_Vigilar(FieldSystem *fieldSystem);\n")
    cambiar(f, "        InitGraphicsAndManagers(fieldSystem);\n        AreaDataManager_Load(",
            "        InitGraphicsAndManagers(fieldSystem);\n        OpOceano_Empezar(fieldSystem);\n        AreaDataManager_Load(")
    cambiar(f, "        FieldMap_ChangeZone(fieldSystem);\n    }\n",
            "        FieldMap_ChangeZone(fieldSystem);\n    }\n    OpOceano_Vigilar(fieldSystem);\n")
    s = open(f).read()
    if "sOpReserva" not in s:
        res = reservas(destino)
        s += "\nstatic const u8 sOpAreas[] = { %s };\n" % ", ".join(map(str, areas()))
        s += "static const u32 sOpReserva[2][2] = { { %d, %d }, { %d, %d } }; // suelo y edificios\n" % (*res[0], *res[1])
        s += "BOOL OpOceano_Suelo(NNSG3dResTex *tex);\nBOOL OpOceano_Casas(NNSG3dResTex *tex);\nBOOL OpOceano_Cero(NNSG3dResTex *tex);\n"
        s += open(os.path.join(RAIZ, "heartgold", "oceano_op.c")).read()
        open(f, "w").write(s)
        print("océano: %d trozos, texturas reservadas %s" % (TROZOS, res))


if __name__ == "__main__":
    instalar(sys.argv[1])
