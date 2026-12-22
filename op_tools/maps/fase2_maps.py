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
from foosha_maps import warp, sign, header, GROUP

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
                    {"map": "MAP_ISLA_ALVIDA", "offset": 2, "direction": "down"}]
MAPS["MarAlvida"] = m

# ---------------- Isla de Alvida ----------------
m = h("MAP_ISLA_ALVIDA", "IslaAlvida", "LAYOUT_ISLA_ALVIDA", "MUS_ROUTE104", "MAP_TYPE_ROUTE",
      "WEATHER_SUNNY", True, "MAPSEC_ISLA_ALVIDA")
m["connections"] = [{"map": "MAP_MAR_ALVIDA", "offset": -2, "direction": "up"}]
m["bg_events"] = [sign(19, 4, "IslaAlvida_EventScript_Cartel"),
                  sign(14, 11, "IslaAlvida_EventScript_BoteCoby"),
                  sign(15, 11, "IslaAlvida_EventScript_BoteCoby"),
                  sign(39, 10, "IslaAlvida_EventScript_Muelle"),
                  sign(39, 11, "IslaAlvida_EventScript_Muelle")]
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
MAPS["ShellsTown"] = m


def interior(name, id_, layout, puerta, warp_id, music="MUS_LILYCOVE", extra_warps=(), ancho=2):
    m = h(id_, name, layout, music, "MAP_TYPE_INDOOR", "WEATHER_NONE", False, "MAPSEC_SHELLS_TOWN")
    m["warp_events"] = [warp(puerta[0] + i, puerta[1], "MAP_SHELLS_TOWN", warp_id) for i in range(ancho)] + list(extra_warps)
    MAPS[name] = m
    return m


m = interior("ShellsTown_BaseMarina", "MAP_SHELLS_TOWN_BASE_MARINA", "LAYOUT_RUSTBORO_CITY_DEVON_CORP_1F", (5, 8), 0,
             "MUS_AQUA_MAGMA_HIDEOUT", [warp(14, 1, "MAP_SHELLS_TOWN_DESPACHO", 0)])
m["bg_events"] = [sign(x, 4, "ShellsTown_BaseMarina_EventScript_Mostrador") for x in range(3, 8)]
m = h("MAP_SHELLS_TOWN_DESPACHO", "ShellsTown_Despacho", "LAYOUT_RUSTBORO_CITY_DEVON_CORP_3F", "MUS_AQUA_MAGMA_HIDEOUT",
      "MAP_TYPE_INDOOR", "WEATHER_NONE", False, "MAPSEC_SHELLS_TOWN")
m["warp_events"] = [warp(2, 1, "MAP_SHELLS_TOWN_BASE_MARINA", 2)]
m["bg_events"] = [sign(x, 6, "ShellsTown_Despacho_EventScript_Mesa") for x in range(7, 12)]
MAPS["ShellsTown_Despacho"] = m
m = interior("ShellsTown_Restaurante", "MAP_SHELLS_TOWN_RESTAURANTE", "LAYOUT_SHELLS_TOWN_RESTAURANTE", (6, 9), 1)
m["bg_events"] = [sign(x, 5, "ShellsTown_Restaurante_EventScript_Barra") for x in (10, 11)]
interior("ShellsTown_Casa1", "MAP_SHELLS_TOWN_CASA1", "LAYOUT_LILYCOVE_CITY_HOUSE2", (2, 7), 2)
interior("ShellsTown_Casa2", "MAP_SHELLS_TOWN_CASA2", "LAYOUT_RUSTBORO_CITY_HOUSE1", (5, 7), 3)
interior("ShellsTown_Casa3", "MAP_SHELLS_TOWN_CASA3", "LAYOUT_SOOTOPOLIS_CITY_HOUSE1", (3, 6), 4)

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
    g[GROUP] = [n for n in g[GROUP] if n not in MAPS] + list(MAPS)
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
