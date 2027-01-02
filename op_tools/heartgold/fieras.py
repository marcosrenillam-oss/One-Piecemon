"""Combates salvajes: marines rasos, piratas, bandidos y gaviotas en la hierba alta de cada isla.
Solo dan experiencia (no hay con qué reclutarlos) y perderlos no manda a ningún centro Pokémon:
se sigue donde se estaba, curado."""
import json
import os
import re

import arcos
import banderas

# hueco de especie: (nombre, carpeta del dibujo, quién es para las técnicas, stats, experiencia)
# stats = (PS, ATQ, DEF, VEL, AT.ESP, DEF.ESP)
ENEMIGOS = {
    "RATTATA": ("MARINE", "marine_a", "marine", (45, 48, 45, 45, 30, 35), 60),
    "RATICATE": ("MARINE", "marine_b", "marine", (60, 55, 55, 30, 30, 40), 75),
    "SPEAROW": ("PIRATA", "pirata_a", "pirata", (48, 55, 40, 55, 30, 35), 62),
    "FEAROW": ("PIRATA", "pirata_b", "pirata", (58, 62, 48, 45, 30, 38), 78),
    "EKANS": ("BANDIDO", "bandido", "bandido", (42, 52, 35, 68, 30, 30), 58),
    "ARBOK": ("GAVIOTA", "gaviota", "gaviota", (38, 45, 32, 75, 45, 32), 50),
}
CARPETAS = {e[1] for e in ENEMIGOS.values()}
# los que son un animal del propio juego: la gaviota es WINGULL, con sus dibujos y su icono
DEL_JUEGO = {"gaviota": 278}

# isla: (banco de encuentros del juego, nivel más bajo, quién sale, manchas de hierba alta)
# las manchas son (x0, z0, x1, z1) en casillas de la rejilla de la isla
ZONAS = {
    "foosha": ("T20", 2, ("EKANS", "SPEAROW", "ARBOK"),
               [(74, 70, 79, 73), (49, 36, 54, 39), (66, 53, 71, 55), (76, 53, 82, 55)]),   # pueblo y monte
    "shells": ("T22", 10, ("RATTATA", "ARBOK", "RATICATE"), [(56, 72, 61, 75), (72, 57, 77, 60), (53, 45, 58, 48)]),
    "orange": ("R29", 14, ("SPEAROW", "EKANS", "FEAROW"), [(83, 44, 88, 47), (59, 45, 64, 48), (34, 43, 39, 46)]),
    "syrup": ("T27", 18, ("EKANS", "FEAROW", "ARBOK"), [(80, 74, 87, 78), (75, 42, 82, 46), (87, 42, 94, 46)]),
    "conomi": ("T24", 28, ("FEAROW", "RATICATE", "EKANS"), [(79, 63, 86, 67), (41, 69, 48, 73), (107, 72, 114, 76)]),
    "loguetown": ("R30", 32, ("RATTATA", "RATICATE", "FEAROW"), [(33, 78, 40, 82), (120, 78, 127, 82)]),
    # Grand Line: en Whiskey Peak rondan los cazarrecompensas sin nombre
    "little": ("R31", 44, ("PARAS", "VENOMOTH", "DIGLETT"), [(65, 88, 69, 93), (86, 63, 92, 67), (76, 41, 81, 45)]),
    "drum": ("R32", 54, ("POLIWAG", "ABRA", "POLIWHIRL"),
             [(49, 90, 54, 94), (83, 107, 88, 111), (97, 89, 102, 93), (83, 89, 88, 93)]),   # la nieve alta
    "alabasta": ("R33", 62, ("ONIX", "SHELLDER", "GENGAR"),                  # el desierto abierto
                 [(41, 61, 47, 65), (64, 68, 70, 72), (79, 45, 85, 49), (59, 36, 65, 40), (100, 61, 106, 65)]),
    # en Jaya la hierba alta ya está en su plano (islas.jaya): el escarabajo, el reptil y un artillero
    "jaya": ("R34", 64, ("LAPRAS", "DITTO", "MAGIKARP"), []),
    # en Skypiea igual: la fauna del cielo de tus láminas (camarón, pez y tiburón de las nubes)
    "skypiea": ("R35", 68, ("CROCONAW", "FERALIGATR", "TOTODILE"), []),
    "whiskey": ("T01", 36, ("SPEAROW", "EKANS", "FEAROW"), [(64, 42, 72, 46), (105, 50, 111, 55), (36, 61, 40, 65)]),
}
# los dos pueblos cuyo mapa original no tenía encuentros usan el banco de una ruta que aquí no existe
ZONAS = {k: (b, banderas.nivel(n), q, m) for k, (b, n, q, m) in ZONAS.items()}
for _a in arcos.LISTA:                   # los paquetes 28 en adelante: cada isla, el banco de su propia ruta
    if getattr(_a.mod, "SALVAJES", None):
        _tope = _a.nivel or banderas.TOPES[31 + [j[1] for j in arcos.JEFES].index(_a.clave)]
        ZONAS[_a.clave] = (_a.hueco["eventos"][4:], _tope - 8, tuple(arcos.LUCHA[q]["hueco"] if q in arcos.LUCHA else q
                                                               for q in _a.mod.SALVAJES), [])
BANCOS_PRESTADOS = {"AZALEA": "R29", "GOLDENROD": "R30", "VIRIDIAN": "R31", "PEWTER": "R32", "CERULEAN": "R33", "VERMILION": "R34",
                   "LAVENDER": "R35"}
FRECUENCIA = 20


def especies():
    """Las entradas de estos enemigos para combate.ESPECIES."""
    return {hueco: dict(nombre=nombre, sprite=(carpeta, "base"), alto=68, stats=stats, tipos=(0, 0), exp=exp,
                        evo=None, icono=carpeta, quien=quien)
            for hueco, (nombre, carpeta, quien, stats, exp) in ENEMIGOS.items()}


def sembrar(clave, rejilla):
    """La rejilla de la isla con sus manchas de hierba alta."""
    filas = [list(f) for f in rejilla]
    for x0, z0, x1, z1 in ZONAS.get(clave, (None, 0, (), []))[3]:
        for z in range(z0, z1):
            for x in range(x0, x1):
                assert filas[z][x] in ".,fFns", (clave, x, z, filas[z][x])
                filas[z][x] = {"n": "z", "s": "Z"}.get(filas[z][x], "h")
    return ["".join(f) for f in filas]


def instalar(phg):
    ruta = os.path.join(phg, "files", "fielddata", "encountdata", "gs_enc_data.json")
    with open(ruta) as f:
        datos = json.load(f)
    por_mapa = {e["map"]: e for e in datos["encounters"]}
    for e in datos["encounters"]:       # navegando no sale nadie: los enemigos están en la hierba
        e["surf"]["rate"] = 0
    for banco, minimo, quienes, _ in ZONAS.values():
        e = por_mapa[banco]
        mons = []
        for i in range(12):
            # las primeras casillas salen más a menudo: el primero de la lista es el más común
            quien = "SPECIES_" + quienes[(0, 1, 0, 1, 2, 0, 1, 2, 0, 1, 2, 2)[i] % len(quienes)]
            mons.append({"level": minimo + (0, 1, 1, 2, 1, 2, 2, 3, 3, 3, 3, 3)[i],
                         "species": {"morn": quien, "day": quien, "nite": quien}})
        e["land"] = {"rate": FRECUENCIA, "mons": mons}
        e["surf"]["rate"] = e["rock_smash"]["rate"] = 0
        for cana in e["fishing"].values():
            cana["rate"] = 0
    with open(ruta, "w") as f:
        json.dump(datos, f, indent=2)

    ruta = os.path.join(phg, "src", "data", "map_headers.h")
    with open(ruta) as f:
        h = f.read()
    for mapa, banco in BANCOS_PRESTADOS.items():
        i = h.index("[MAP_%s] = {" % mapa)
        resto, n = re.subn(r"\.wildEncounterBank = ENCDATA_\w+,", ".wildEncounterBank = ENCDATA_%s," % banco,
                           h[i:], count=1)
        assert n == 1, mapa
        h = h[:i] + resto
    with open(ruta, "w") as f:
        f.write(h)

    ruta = os.path.join(phg, "src", "encounter.c")
    with open(ruta) as f:
        c = f.read()
    viejo = ("        if (IsBattleResultWin(encounter->setup->winFlag) == FALSE) {\n"
             "            WildEncounter_Delete(encounter);\n"
             "            TaskManager_Jump(taskManager, Task_Blackout, NULL);\n"
             "            return FALSE;\n"
             "        }\n")
    assert viejo in c
    c = c.replace(viejo, "        if (IsBattleResultWin(encounter->setup->winFlag) == FALSE) {\n"
                         "            HealParty(SaveArray_Party_Get(fieldSystem->saveData)); // One-Piecemon\n"
                         "        }\n")
    with open(ruta, "w") as f:
        f.write(c)
    print("salvajes: %d enemigos en %d islas" % (len(ENEMIGOS), len(ZONAS)))
