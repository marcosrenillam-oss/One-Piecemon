"""El tiempo de cada isla, con los efectos del propio juego (nieve y lluvia) y la arena de Alabasta.

El juego tiene el valor WEATHER_SANDSTORM pero no dibuja nada: aquí usa las partículas de la nieve
con una paleta color arena, soplando de lado. El clima es solo decorado: no entra en los combates
(la nieve y la arena quitarían vida cada turno y romperían el equilibrio).

    python3 clima.py <carpeta de pokeheartgold>      # después de gente.py, que copia las cabeceras
"""
import os
import re
import struct
import sys

import arcos
import nsbmd

# mapa -> tiempo (include/constants/weather.h)
CLIMA = {"MAP_PEWTER": "WEATHER_SNOW",              # Isla de Drum: nevando
         "MAP_CERULEAN": "WEATHER_SANDSTORM",       # Alabasta: viento con arena
         "MAP_GOLDENROD": "WEATHER_RAIN",           # Loguetown: llueve
         "MAP_SAFFRON": "WEATHER_UNKNOWN_10",        # Isla Duermevela: niebla
         "MAP_INDIGO_PLATEAU": "WEATHER_RAIN",       # Cala del Temporal: la tormenta
         "MAP_ROUTE_1": "WEATHER_SNOW",       # Isla Carámbano
         "MAP_ROUTE_2": "WEATHER_LOW_LIGHT"}  # Isla Penumbra: noche cerrada
CLIMA.update({a.hueco["mapa"]: "WEATHER_" + a.mod.CLIMA for a in arcos.LISTA if getattr(a.mod, "CLIMA", None)})

# listas de recursos del archivo de clima a/0/6/3 (dibujo, paleta, celdas, animación) y los miembros
# que usa la nieve; la arena es una entrada más en cada lista con la paleta nueva
_LISTAS = {57: 20, 58: None, 55: 19, 56: 18}
_PALETA_NIEVE = 21
_ID_ARENA = 1010


def cambia(ruta, viejo, nuevo, veces=1):
    s = open(ruta).read()
    assert s.count(viejo) == veces, (ruta, viejo, s.count(viejo))
    open(ruta, "w").write(s.replace(viejo, nuevo))


def poner_en_los_mapas(destino):
    ruta = os.path.join(destino, "src", "data", "map_headers.h")
    s = open(ruta).read()
    for mapa, tiempo in CLIMA.items():
        i = s.index("[%s] = {" % mapa)
        j = s.index("}", i)
        bloque, n = re.subn(r"(\.weather = )\w+", r"\g<1>%s" % tiempo, s[i:j])
        assert n == 1, mapa
        s = s[:i] + bloque + s[j:]
    if '#include "constants/weather.h"' not in s:
        s = '#include "constants/weather.h"\n' + s
    open(ruta, "w").write(s)


def _arena(color):
    """Tiñe de arena un color BGR555."""
    r, g, b = color & 31, (color >> 5) & 31, (color >> 10) & 31
    return r | (int(g * 0.82) << 5) | (int(b * 0.48) << 10)


def recursos_de_arena(destino):
    """Añade al archivo de clima la paleta de arena y devuelve su número de entrada en las listas."""
    ruta = os.path.join(destino, "files", "a", "0", "6", "3")
    miembros, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    paleta = bytearray(miembros[_PALETA_NIEVE])
    assert paleta[:4] == b"RLCN"
    for o in range(40, len(paleta) - 1, 2):
        struct.pack_into("<H", paleta, o, _arena(struct.unpack_from("<H", paleta, o)[0]))
    miembros = list(miembros) + [bytes(paleta)]
    nueva = len(miembros) - 1
    entrada = None
    for lista, miembro in _LISTAS.items():
        d = miembros[lista]
        v = list(struct.unpack("<%dI" % (len(d) // 4), d))
        fin = next(i for i in range(1, len(v), 6) if v[i] == 0xFFFFFFFE)
        n = (fin - 1) // 6
        assert entrada in (None, n), "las listas de clima no coinciden"
        entrada = n
        nieve = v[1 + 6 * 1: 1 + 6 * 2]              # entrada 1 de cada lista: la nieve
        assert nieve[1] == (_PALETA_NIEVE if miembro is None else miembro), (lista, nieve)
        nieve[1] = nueva if miembro is None else miembro
        nieve[3] = _ID_ARENA
        miembros[lista] = struct.pack("<%dI" % (len(v) + 6), *(v[:fin] + nieve + v[fin:]))
    open(ruta, "wb").write(nsbmd.narc_escribir(miembros, fnt))
    return entrada


def efecto_de_arena(destino, entrada):
    ruta = os.path.join(destino, "src", "field", "weather_manager.c")
    s = open(ruta).read()
    # la tabla de tiempos: el hueco 7 (arena, vacío en el juego) pasa a ser como la nieve con sus gráficos
    a = s.index("static WeatherSystem_Sub0 ov01_022098B0[] = {")
    b = s.index("\n};", a)
    trozos = re.split(r"(?m)^(?=    \{)", s[a:b + 1])
    nieve = trozos[1 + 4]
    assert "ov01_021ECD08" in nieve and "ov01_021ECD08" not in trozos[1 + 7]
    nuevo, n = re.subn(r"\.unk0 = \w+,", ".unk0 = %d," % entrada, nieve)
    assert n == 1
    trozos[1 + 7] = nuevo
    s = s[:a] + "".join(trozos) + s[b + 1:]
    open(ruta, "w").write(s)

    es_arena = "%s->unk4 == &%s->weatherSystem->unk0[WEATHER_SANDSTORM]"
    # la niebla de la nieve es blanca; con arena, ocre
    cambia(ruta, "0x726F, GX_RGB(24, 24, 24), 2, v0->unkF64);",
           "0x726F, " + es_arena % ("v0", "v0") + " ? GX_RGB(27, 22, 13) : GX_RGB(24, 24, 24), 2, v0->unkF64);")
    cambia(ruta, "0x726f, GX_RGB(24, 24, 24));",
           "0x726f, " + es_arena % ("v0", "v0") + " ? GX_RGB(27, 22, 13) : GX_RGB(24, 24, 24));")
    # y las partículas, en vez de caer, cruzan la pantalla de derecha a izquierda
    cambia(ruta, """        WeatherDraw_SetSpriteMatrix(v1->sprite, &vec);
    }
}

static void ov01_021ED070(""", """        if (""" + es_arena % ("a0", "a0") + """) {
            data[1] = 14 + (MTRandom() % 40);
            data[2] = 1;
            data[4] = -(6 + 2 * frame);
            data[5] = 1000;
            vec.x = ((MTRandom() % 460) - 20) << FX32_SHIFT;
            vec.y = ((MTRandom() % 200) - 8) << FX32_SHIFT;
        }

        WeatherDraw_SetSpriteMatrix(v1->sprite, &vec);
    }
}

static void ov01_021ED070(""")


def bruma_suave(destino):
    """La niebla del juego es blanca y lo lava todo: más lejana y de un lila de sueño (solo la
    usan WEATHER_UNKNOWN_9 y 10, que aquí son los de la Isla Duermevela)."""
    ruta = os.path.join(destino, "src", "field", "weather_manager.c")
    for viejo, nuevo in (("GX_FOGSLOPE_0x0200, 0x7555, 0x7fff, 1, v0->unkF64);",
                          "GX_FOGSLOPE_0x0200, 0x7A00, GX_RGB(22, 23, 31), 1, v0->unkF64);"),
                         ("ov01_021EC678(v1->unk1C.fog, GX_FOGSLOPE_0x0200, 0x7555, 0x7fff);",
                          "ov01_021EC678(v1->unk1C.fog, GX_FOGSLOPE_0x0200, 0x7A00, GX_RGB(22, 23, 31));")):
        cambia(ruta, viejo, nuevo)
    # lo que de verdad blanquea es la capa de niebla, a 9/16 de opacidad: se queda en 4/16
    s = open(ruta).read()
    i = s.index("static void ov01_021ED584(SysTask *task, void *data) {")
    j = s.index("static void ov01_021ED710(SysTask *task, void *data) {", i)
    trozo = s[i:j]
    for viejo, nuevo in (("ov01_021EB830(&v1->unk0, 0, 9, 30);", "ov01_021EB830(&v1->unk0, 0, 4, 30);"),
                         ("ov01_021EB818(9, 7);", "ov01_021EB818(4, 12);"),
                         ("ov01_021EB830(&v1->unk0, 9, 0, 30);", "ov01_021EB830(&v1->unk0, 4, 0, 30);")):
        assert trozo.count(viejo) == 1, viejo
        trozo = trozo.replace(viejo, nuevo)
    open(ruta, "w").write(s[:i] + trozo + s[j:])


def sin_clima_en_combate(destino):
    cambia(os.path.join(destino, "src", "battle", "battle_setup.c"),
           "setup->weatherType = LocalFieldData_GetWeatherType(local);",
           "setup->weatherType = 0; // el tiempo del mapa es solo decorado\n    (void)local;")


def main(destino):
    poner_en_los_mapas(destino)
    efecto_de_arena(destino, recursos_de_arena(destino))
    sin_clima_en_combate(destino)
    bruma_suave(destino)
    print("clima: %s" % ", ".join("%s %s" % (m[4:], t[8:]) for m, t in CLIMA.items()))


if __name__ == "__main__":
    main(sys.argv[1])
