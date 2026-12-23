#!/usr/bin/env python3
"""Registra los mapas de la Fase 2 (Isla de Alvida y Shells Town).

  MarAlvida           mar entre el Mar del Este, la Isla de Alvida (abajo) y Shells Town (arriba)
  IslaAlvida          la isla de la capitana Alvida (op_tools/maps/build_alvida.py)
  ShellsTown          el pueblo de la base de la Marina (op_tools/maps/build_shells.py)
  ShellsTown_*        base (vestíbulo y despacho de Morgan), restaurante FOOD FOOD y casas

Idempotente. Ejecutar después de foosha_maps.py. Los guiones se escriben a mano en
data/maps/<mapa>/scripts.inc (si no existe, se crea vacío).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T
from foosha_maps import warp, sign, header, obj, GROUP

R = T.ROOT
MAPS = {}


def h(id_, name, layout, music, mtype, weather, popup, sec):
    m = header(id_, name, layout, music, mtype, weather, popup)
    m["region_map_section"] = sec
    return m


# ---------------- Mar del Este, tramo de Alvida ----------------
m = h("MAP_MAR_ALVIDA", "MarAlvida", "LAYOUT_MAR_ALVIDA", "MUS_SAILING", "MAP_TYPE_OCEAN_ROUTE",
      "WEATHER_SUNNY", True, "MAPSEC_MAR_DEL_ESTE")
m["connections"] = [{"map": "MAP_MAR_ESTE", "offset": 0, "direction": "left"},
                    {"map": "MAP_SHELLS_TOWN", "offset": 18, "direction": "up"},
                    {"map": "MAP_ISLA_ALVIDA", "offset": 2, "direction": "down"},
                    {"map": "MAP_MAR_ORANGE", "offset": 0, "direction": "right"}]   # Fase 3
# Fase 3: el paso al Mar de Orange (columna 62). Hasta acabar en Shells Town la corriente
# devuelve la balsa; después avisa una vez de que se va rumbo a Orange Town.
m["coord_events"] = [{"type": "trigger", "x": 62, "y": y, "elevation": 0, "var": "VAR_OP_FASE3", "var_value": "0",
                      "script": "MarAlvida_EventScript_PasoOrange"} for y in range(36)]
MAPS["MarAlvida"] = m

def orilla(layout, prim, sec, anillos=2):
    """Casillas de tierra transitables a 1..anillos pasos del agua (por donde se desembarca)."""
    import struct, re
    L = [l for l in json.load(open(os.path.join(R, "data/layouts/layouts.json")))["layouts"] if l.get("id") == layout][0]
    w, hh = L["width"], L["height"]
    v = struct.unpack("<%dH" % (w * hh), open(os.path.join(R, L["blockdata_filepath"]), "rb").read())
    src = open(os.path.join(R, "include/constants/metatile_behaviors.h")).read()
    names = re.findall(r"^\s+(MB_\w+)", src[src.index("enum"):], re.M)
    def at(p):
        d = open(os.path.join(R, p), "rb").read()
        return list(struct.unpack("<%dH" % (len(d) // 2), d))
    A = at("data/tilesets/primary/%s/metatile_attributes.bin" % prim)
    A = (A + [0] * 512)[:512] + at("data/tilesets/secondary/%s/metatile_attributes.bin" % sec)
    agua = lambda x, y: names[A[v[y * w + x] & 0x3FF] & 0xFF] in ("MB_DEEP_WATER", "MB_OCEAN_WATER", "MB_POND_WATER")
    libre = lambda x, y: not agua(x, y) and not (v[y * w + x] >> 10) & 3
    dist = {}
    frente = [(x, y) for y in range(hh) for x in range(w) if agua(x, y)]
    for d in range(1, anillos + 1):
        nuevo = []
        for (x, y) in frente:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                q = (x + dx, y + dy)
                if 0 <= q[0] < w and 0 <= q[1] < hh and q not in dist and libre(*q):
                    dist[q] = d
                    nuevo.append(q)
        frente = nuevo
    return sorted(dist, key=lambda q: (q[1], q[0]))


ORILLA = orilla("LAYOUT_ISLA_ALVIDA", "general", "isla_alvida")

# ---------------- Isla de Alvida ----------------
m = h("MAP_ISLA_ALVIDA", "IslaAlvida", "LAYOUT_ISLA_ALVIDA", "MUS_ROUTE104", "MAP_TYPE_ROUTE",
      "WEATHER_SUNNY", True, "MAPSEC_ISLA_ALVIDA")
m["connections"] = [{"map": "MAP_MAR_ALVIDA", "offset": -2, "direction": "up"}]
m["bg_events"] = [sign(19, 4, "IslaAlvida_EventScript_Cartel"),
                  sign(14, 11, "IslaAlvida_EventScript_BoteCoby"),
                  sign(15, 11, "IslaAlvida_EventScript_BoteCoby"),
                  sign(39, 10, "IslaAlvida_EventScript_Muelle"),
                  sign(39, 11, "IslaAlvida_EventScript_Muelle")]
G = "OBJ_EVENT_GFX_OP_"
m["object_events"] = [
    # escena de la isla (VAR_OP_FASE2 = 1): Koby junto a su bote, la banda y la capitana llegan por el este
    obj(G + "KOBY", 14, 12, "0x0", "FLAG_OP_HIDE_ALVIDA_KOBY", "MOVEMENT_TYPE_FACE_UP", "LOCALID_ALVIDA_KOBY"),
    obj(G + "HEPPOKO", 26, 14, "0x0", "FLAG_OP_HIDE_ALVIDA_CREW", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_ALVIDA_HEPPOKO"),
    obj(G + "PEPPOKO", 27, 14, "0x0", "FLAG_OP_HIDE_ALVIDA_CREW", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_ALVIDA_PEPPOKO"),
    obj(G + "POPPOKO", 28, 14, "0x0", "FLAG_OP_HIDE_ALVIDA_CREW", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_ALVIDA_POPPOKO"),
    obj(G + "ALVIDA", 28, 13, "0x0", "FLAG_OP_HIDE_ALVIDA_ALVIDA", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_ALVIDA_ALVIDA"),
    # piratas de Alvida por la isla (combate opcional, una vez cada uno)
    obj(G + "PIRATA_A", 36, 10, "IslaAlvida_EventScript_PirataA", "0", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_ALVIDA_PIRATA_A"),
    obj(G + "PIRATA_B", 30, 9, "IslaAlvida_EventScript_PirataB", "0", "MOVEMENT_TYPE_WANDER_AROUND", "LOCALID_ALVIDA_PIRATA_B", rx=1, ry=1),
    obj(G + "PIRATA_C", 13, 5, "IslaAlvida_EventScript_PirataC", "0", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_ALVIDA_PIRATA_C"),
    obj(G + "PIRATA_D", 24, 18, "IslaAlvida_EventScript_PirataD", "0", "MOVEMENT_TYPE_WALK_LEFT_AND_RIGHT", "LOCALID_ALVIDA_PIRATA_D", rx=2),
]
# al pisar tierra por primera vez (la orilla y la franja de detrás) empieza la escena
m["coord_events"] = [{"type": "trigger", "x": x, "y": y, "elevation": 3, "var": "VAR_OP_FASE2", "var_value": "0",
                      "script": "IslaAlvida_EventScript_Desembarco"} for (x, y) in ORILLA]
MAPS["IslaAlvida"] = m

# ---------------- Shells Town ----------------
m = h("MAP_SHELLS_TOWN", "ShellsTown", "LAYOUT_SHELLS_TOWN", "MUS_SLATEPORT", "MAP_TYPE_TOWN",
      "WEATHER_SUNNY", True, "MAPSEC_SHELLS_TOWN")
m["connections"] = [{"map": "MAP_MAR_ALVIDA", "offset": -18, "direction": "down"}]
m["warp_events"] = [
    warp(22, 10, "MAP_SHELLS_TOWN_BASE_MARINA", 0),     # 0 base de la Marina
    warp(27, 20, "MAP_SHELLS_TOWN_RESTAURANTE", 0),     # 1 restaurante FOOD FOOD
    warp(5, 20, "MAP_SHELLS_TOWN_CASA1", 0),            # 2
    warp(11, 20, "MAP_SHELLS_TOWN_CASA2", 0),           # 3
    warp(13, 27, "MAP_SHELLS_TOWN_CASA3", 0),           # 4
]
m["bg_events"] = [sign(20, 16, "ShellsTown_EventScript_Cartel"),
                  sign(24, 21, "ShellsTown_EventScript_CartelRestaurante"),
                  sign(31, 10, "ShellsTown_EventScript_Cuartel"),
                  sign(37, 27, "ShellsTown_EventScript_CasaCerrada"),
                  sign(31, 27, "ShellsTown_EventScript_CasaCerrada"),
                  sign(5, 27, "ShellsTown_EventScript_CasaCerrada")]
# el patio de Zoro: se mira por encima del muro
m["bg_events"] += [{"type": "sign", "x": x, "y": 10, "elevation": 0, "player_facing_dir": "BG_EVENT_PLAYER_FACING_NORTH",
                    "script": "ShellsTown_EventScript_Patio"} for x in range(7, 15)]


def trig(x, y, var_value, script, var="VAR_OP_FASE2"):
    return {"type": "trigger", "x": x, "y": y, "elevation": 3, "var": var, "var_value": str(var_value), "script": script}


m["object_events"] = [
    # Zoro atado al poste del patio (hasta que LUFFY le devuelve las espadas)
    obj(G + "ZORO", 10, 7, "ShellsTown_EventScript_ZoroAtado", "FLAG_OP_HIDE_SHELLS_ZORO", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_SHELLS_ZORO"),
    # escena del patio (VAR_OP_FASE2 = 3)
    obj(G + "KOBY", 21, 14, "0x0", "FLAG_OP_HIDE_SHELLS_KOBY", "MOVEMENT_TYPE_FACE_UP", "LOCALID_SHELLS_KOBY"),
    obj(G + "RIKA", 8, 8, "0x0", "FLAG_OP_HIDE_SHELLS_ESCENA", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_SHELLS_RIKA"),
    obj(G + "RIKA", 11, 11, "0x0", "FLAG_OP_HIDE_SHELLS_ESCENA", "MOVEMENT_TYPE_FACE_UP", "LOCALID_SHELLS_RIKA_FUERA"),
    obj(G + "HELMEPPO", 14, 5, "0x0", "FLAG_OP_HIDE_SHELLS_ESCENA", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_SHELLS_HELMEPPO"),
    obj(G + "RIPPER", 14, 4, "0x0", "FLAG_OP_HIDE_SHELLS_ESCENA", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_SHELLS_RIPPER"),
    # el capitán Morgan y sus marines delante del patio (VAR_OP_FASE2 = 7)
    obj(G + "MORGAN", 7, 11, "0x0", "FLAG_OP_HIDE_SHELLS_MORGAN", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_SHELLS_MORGAN"),
    obj(G + "MARINE_A", 9, 11, "0x0", "FLAG_OP_HIDE_SHELLS_MORGAN", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_SHELLS_MARINE_A"),
    obj(G + "MARINE_D", 10, 11, "0x0", "FLAG_OP_HIDE_SHELLS_MORGAN", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_SHELLS_MARINE_D"),
    obj(G + "ZORO", 13, 11, "0x0", "FLAG_OP_HIDE_SHELLS_ZORO_LIBRE", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_SHELLS_ZORO_LIBRE"),
    obj(G + "HELMEPPO", 3, 11, "0x0", "FLAG_OP_HIDE_SHELLS_HELMEPPO", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_SHELLS_HELMEPPO_FIN"),
    # despedida en el muelle (VAR_OP_FASE2 = 8)
    obj(G + "KOBY_RECLUTA", 20, 31, "0x0", "FLAG_OP_HIDE_SHELLS_DESPEDIDA", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_SHELLS_KOBY_RECLUTA"),
    obj(G + "RIPPER", 24, 31, "0x0", "FLAG_OP_HIDE_SHELLS_DESPEDIDA", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_SHELLS_RIPPER_MUELLE"),
    obj(G + "MARINE_B", 25, 31, "0x0", "FLAG_OP_HIDE_SHELLS_DESPEDIDA", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_SHELLS_MARINE_B_MUELLE"),
    obj(G + "RIKA", 19, 30, "0x0", "FLAG_OP_HIDE_SHELLS_DESPEDIDA", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_SHELLS_RIKA_MUELLE"),
    # guardia de la base y patrulla
    obj(G + "MARINE_C", 23, 11, "ShellsTown_EventScript_Guardia", "FLAG_OP_HIDE_SHELLS_GUARDIA", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_SHELLS_GUARDIA"),
    obj(G + "UKKARI", 34, 14, "ShellsTown_EventScript_Ukkari", "0", "MOVEMENT_TYPE_WALK_LEFT_AND_RIGHT", "LOCALID_SHELLS_UKKARI", rx=3),
    # vecinos de Shells Town
    obj(G + "PESCADOR", 30, 30, "ShellsTown_EventScript_Pescador", "0", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_SHELLS_PESCADOR"),
    obj(G + "CARPINTERO", 36, 23, "ShellsTown_EventScript_Carpintero", "0", "MOVEMENT_TYPE_WANDER_AROUND", "LOCALID_SHELLS_CARPINTERO", rx=1, ry=1),
    obj(G + "VENDEDORA", 17, 21, "ShellsTown_EventScript_Vendedora", "0", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_SHELLS_VENDEDORA"),
    obj(G + "COSTURERA", 8, 22, "ShellsTown_EventScript_Costurera", "0", "MOVEMENT_TYPE_WANDER_AROUND", "LOCALID_SHELLS_COSTURERA", rx=2, ry=1),
    obj(G + "NINO", 27, 15, "ShellsTown_EventScript_Nino", "0", "MOVEMENT_TYPE_WANDER_AROUND", "LOCALID_SHELLS_NINO", rx=2, ry=1),
]
m["coord_events"] = (
    [trig(x, 32, 0, "ShellsTown_EventScript_MuelleCerrado") for x in (21, 22)]
    + [trig(x, 32, 2, "ShellsTown_EventScript_Llegada") for x in (21, 22)]
    + [trig(x, 12, 3, "ShellsTown_EventScript_ElPatio") for x in (21, 22)]
    + [trig(22, 11, v, "ShellsTown_EventScript_BaseCerrada") for v in (4,)]
    + [trig(x, 31, 8, "ShellsTown_EventScript_Despedida") for x in (21, 22)])
MAPS["ShellsTown"] = m


def interior(name, id_, layout, puerta, warp_id, music="MUS_LILYCOVE", extra_warps=(), ancho=2):
    m = h(id_, name, layout, music, "MAP_TYPE_INDOOR", "WEATHER_NONE", False, "MAPSEC_SHELLS_TOWN")
    m["warp_events"] = [warp(puerta[0] + i, puerta[1], "MAP_SHELLS_TOWN", warp_id) for i in range(ancho)] + list(extra_warps)
    MAPS[name] = m
    return m


m = interior("ShellsTown_BaseMarina", "MAP_SHELLS_TOWN_BASE_MARINA", "LAYOUT_RUSTBORO_CITY_DEVON_CORP_1F", (5, 8), 0,
             "MUS_AQUA_MAGMA_HIDEOUT", [warp(14, 1, "MAP_SHELLS_TOWN_DESPACHO", 0)])
m["bg_events"] = [sign(x, 4, "ShellsTown_BaseMarina_EventScript_Mostrador") for x in range(3, 8)]
m["object_events"] = [
    obj(G + "MARINE_B", 13, 5, "ShellsTown_BaseMarina_EventScript_MarineB", "FLAG_OP_HIDE_BASE_GUARDIAS", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_BASE_MARINE_B"),
    obj(G + "MARINE_C", 15, 5, "ShellsTown_BaseMarina_EventScript_MarineC", "FLAG_OP_HIDE_BASE_GUARDIAS", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_BASE_MARINE_C"),
]
m = h("MAP_SHELLS_TOWN_DESPACHO", "ShellsTown_Despacho", "LAYOUT_RUSTBORO_CITY_DEVON_CORP_3F", "MUS_AQUA_MAGMA_HIDEOUT",
      "MAP_TYPE_INDOOR", "WEATHER_NONE", False, "MAPSEC_SHELLS_TOWN")
m["warp_events"] = [warp(2, 1, "MAP_SHELLS_TOWN_BASE_MARINA", 2)]
m["bg_events"] = [sign(x, 6, "ShellsTown_Despacho_EventScript_Mesa") for x in range(7, 12)]
m["object_events"] = [
    obj(G + "HELMEPPO", 9, 3, "0x0", "FLAG_OP_HIDE_DESPACHO", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_DESPACHO_HELMEPPO"),
    obj(G + "ROKKAKU", 5, 3, "0x0", "FLAG_OP_HIDE_DESPACHO", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_DESPACHO_ROKKAKU"),
]
MAPS["ShellsTown_Despacho"] = m
m = interior("ShellsTown_Restaurante", "MAP_SHELLS_TOWN_RESTAURANTE", "LAYOUT_SHELLS_TOWN_RESTAURANTE", (6, 9), 1)
m["bg_events"] = [sign(x, 5, "ShellsTown_Restaurante_EventScript_Barra") for x in (10, 11)]
m["object_events"] = [
    obj(G + "RIRIKA", 12, 4, "ShellsTown_Restaurante_EventScript_Ririka", "0", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_REST_RIRIKA"),
    obj(G + "RIKA", 3, 4, "ShellsTown_Restaurante_EventScript_Rika", "FLAG_OP_HIDE_REST_RIKA", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_REST_RIKA"),
    obj(G + "KOBY", 3, 7, "ShellsTown_Restaurante_EventScript_Koby", "FLAG_OP_HIDE_REST_KOBY", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_REST_KOBY"),
    obj(G + "HELMEPPO", 6, 4, "0x0", "FLAG_OP_HIDE_REST_HELMEPPO", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_REST_HELMEPPO"),
    obj(G + "SORO", 7, 4, "0x0", "FLAG_OP_HIDE_REST_HELMEPPO", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_REST_SORO"),
    obj(G + "MARINE_D", 5, 4, "0x0", "FLAG_OP_HIDE_REST_HELMEPPO", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_REST_MARINE"),
]
m = interior("ShellsTown_Casa1", "MAP_SHELLS_TOWN_CASA1", "LAYOUT_LILYCOVE_CITY_HOUSE2", (2, 7), 2)
m["object_events"] = [obj(G + "COSTURERA", 5, 4, "ShellsTown_Casa1_EventScript_Abuela", "0", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_CASA1_ABUELA"),
                      obj(G + "NINA", 3, 6, "ShellsTown_Casa1_EventScript_Nina", "0", "MOVEMENT_TYPE_WANDER_AROUND", "LOCALID_CASA1_NINA", rx=1, ry=1)]
m = interior("ShellsTown_Casa2", "MAP_SHELLS_TOWN_CASA2", "LAYOUT_RUSTBORO_CITY_HOUSE1", (5, 7), 3)
m["object_events"] = [obj(G + "HOMBRE_1", 8, 3, "ShellsTown_Casa2_EventScript_Hombre", "0", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_CASA2_HOMBRE"),
                      obj(G + "MUJER_1", 2, 5, "ShellsTown_Casa2_EventScript_Mujer", "0", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_CASA2_MUJER")]
m = interior("ShellsTown_Casa3", "MAP_SHELLS_TOWN_CASA3", "LAYOUT_SOOTOPOLIS_CITY_HOUSE1", (3, 6), 4)
m["object_events"] = [obj(G + "MARINE_A", 5, 2, "ShellsTown_Casa3_EventScript_Marine", "0", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_CASA3_MARINE"),
                      obj(G + "MUJER_2", 1, 4, "ShellsTown_Casa3_EventScript_Madre", "0", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_CASA3_MADRE")]

LAYOUTS = [
    ("LAYOUT_MAR_ALVIDA", "MarAlvida", 64, 36, "gTileset_GeneralFoosha", "gTileset_MarAlvida"),
    ("LAYOUT_ISLA_ALVIDA", "IslaAlvida", 44, 26, "gTileset_GeneralFoosha", "gTileset_IslaAlvida"),
    ("LAYOUT_SHELLS_TOWN", "ShellsTown", 44, 46, "gTileset_GeneralFoosha", "gTileset_ShellsTown"),
    ("LAYOUT_SHELLS_TOWN_RESTAURANTE", "ShellsTown_Restaurante", 15, 11, "gTileset_Building", "gTileset_ShellsRestaurante"),
]
SECCIONES = [("MAPSEC_ISLA_ALVIDA", "ISLA DE ALVIDA", 4, 14), ("MAPSEC_SHELLS_TOWN", "SHELLS TOWN", 5, 12)]


def guardar_json(p, data, ascii_=False):
    """Escribe el JSON con el mismo formato que tenía (sangría 2 y salto final si lo había)."""
    nl = open(p).read().endswith("\n")
    open(p, "w").write(json.dumps(data, indent=2, ensure_ascii=ascii_) + ("\n" if nl else ""))


def main():
    for name, m in MAPS.items():
        d = os.path.join(R, "data/maps", name)
        os.makedirs(d, exist_ok=True)
        json.dump(m, open(os.path.join(d, "map.json"), "w"), indent=2, ensure_ascii=False)
        sc = os.path.join(d, "scripts.inc")
        if not os.path.exists(sc):
            open(sc, "w").write("%s_MapScripts::\n\t.byte 0\n" % name)
    # grupo de mapas: los nuevos al final, sin mover los que ya había
    p = os.path.join(R, "data/maps/map_groups.json")
    g = json.load(open(p))
    g[GROUP] = g[GROUP] + [n for n in MAPS if n not in g[GROUP]]   # sin mover los que ya están (partidas guardadas)
    guardar_json(p, g, True)
    # layouts
    p = os.path.join(R, "data/layouts/layouts.json")
    lj = json.load(open(p))
    for (lid, carpeta, w, hh, prim, sec) in LAYOUTS:
        l = {"id": lid, "name": carpeta + "_Layout", "width": w, "height": hh, "primary_tileset": prim,
             "secondary_tileset": sec, "border_filepath": "data/layouts/%s/border.bin" % carpeta,
             "blockdata_filepath": "data/layouts/%s/map.bin" % carpeta, "layout_version": "emerald"}
        for i, x in enumerate(lj["layouts"]):
            if x.get("id") == lid:
                lj["layouts"][i] = l
                break
        else:
            lj["layouts"].append(l)
    guardar_json(p, lj, True)
    # includes de guiones
    p = os.path.join(R, "data/event_scripts.s")
    s = open(p).read()
    anchor = '\t.include "data/maps/PetalburgCity/scripts.inc"\n'
    add = "".join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in MAPS if '"data/maps/%s/scripts.inc"' % n not in s)
    if add:
        open(p, "w").write(s.replace(anchor, add + anchor, 1))
    # secciones del mapa (al final, para no mover las demás)
    p = os.path.join(R, "src/data/region_map/region_map_sections.json")
    rs = json.load(open(p))
    for (sid, nombre, x, y) in SECCIONES:
        if not any(e["id"] == sid for e in rs["map_sections"]):
            rs["map_sections"].append({"id": sid, "name": nombre, "x": x, "y": y, "width": 1, "height": 1})
    guardar_json(p, rs)
    # encuentros en el mar de Alvida: los mismos que en el Mar del Este, un poco más fuertes
    p = os.path.join(R, "src/data/wild_encounters.json")
    we = json.load(open(p))
    for grupo in we["wild_encounter_groups"]:
        enc = grupo.get("encounters", [])
        base = next((e for e in enc if e.get("map") == "MAP_MAR_ESTE"), None)
        if base is None or any(e.get("map") == "MAP_MAR_ALVIDA" for e in enc):
            continue
        nuevo = json.loads(json.dumps(base))
        nuevo["map"], nuevo["base_label"] = "MAP_MAR_ALVIDA", "gMarAlvida"
        for mon in nuevo["water_mons"]["mons"]:
            mon["min_level"] += 3
            mon["max_level"] += 3
        enc.insert(enc.index(base) + 1, nuevo)
    guardar_json(p, we)
    print("Mapas Fase 2:", ", ".join(MAPS))


if __name__ == "__main__":
    main()
