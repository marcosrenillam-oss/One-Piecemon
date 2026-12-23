#!/usr/bin/env python3
"""Registra los mapas de la Fase 3 (Orange Town).

  MarOrange           mar al este del Mar de Alvida, con Orange Town arriba (build_mar_orange.py)
  OrangeTown          el pueblo que Buggy ha dejado vacío (build_orange.py)
  OrangeTown_*        el bar de Buggy (build_orange_interiores.py), la tienda de CHOUCHOU, la
                      casa del alcalde BOODLE y dos casas (mapas de Esmeralda)

Idempotente. Ejecutar después de fase2_maps.py. Los guiones se escriben a mano en
data/maps/<mapa>/scripts.inc (si no existe, se crea vacío).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T
from foosha_maps import warp, sign, GROUP
from fase2_maps import h, guardar_json, trig

R = T.ROOT
MAPS = {}
OFFSET_ORANGE = 10      # Orange Town empieza en la columna 10 del Mar de Orange

# ---------------- Mar del Este, tramo de Orange Town ----------------
m = h("MAP_MAR_ORANGE", "MarOrange", "LAYOUT_MAR_ORANGE", "MUS_SAILING", "MAP_TYPE_OCEAN_ROUTE",
      "WEATHER_SUNNY", True, "MAPSEC_MAR_DEL_ESTE")
m["connections"] = [{"map": "MAP_MAR_ALVIDA", "offset": 0, "direction": "left"},
                    {"map": "MAP_ORANGE_TOWN", "offset": OFFSET_ORANGE, "direction": "up"},
                    {"map": "MAP_MAR_SYRUP", "offset": 0, "direction": "down"}]   # Fase 4
# Fase 4: el paso al sur (fila 33). Hasta llegar a Orange Town la corriente devuelve la balsa.
m["coord_events"] = [{"type": "trigger", "x": x, "y": 33, "elevation": 0, "var": "VAR_OP_FASE4", "var_value": "0",
                      "script": "MarOrange_EventScript_PasoSyrup"} for x in range(64)]
MAPS["MarOrange"] = m

# ---------------- Orange Town ----------------
m = h("MAP_ORANGE_TOWN", "OrangeTown", "LAYOUT_ORANGE_TOWN", "MUS_VERDANTURF", "MAP_TYPE_TOWN",
      "WEATHER_SUNNY", True, "MAPSEC_ORANGE_TOWN")
m["connections"] = [{"map": "MAP_MAR_ORANGE", "offset": -OFFSET_ORANGE, "direction": "down"}]
m["warp_events"] = [
    warp(21, 6, "MAP_ORANGE_TOWN_BAR", 0),          # 0 bar de Buggy
    warp(5, 15, "MAP_ORANGE_TOWN_ALCALDE", 0),      # 1 casa del alcalde Boodle
    warp(12, 15, "MAP_ORANGE_TOWN_CASA1", 0),       # 2
    warp(28, 15, "MAP_ORANGE_TOWN_TIENDA", 0),      # 3 tienda de comida para mascotas
    warp(27, 21, "MAP_ORANGE_TOWN_CASA2", 0),       # 4
]
m["bg_events"] = [sign(26, 15, "OrangeTown_EventScript_CartelTienda"),
                  sign(18, 18, "OrangeTown_EventScript_CartelEscombros"),
                  sign(20, 26, "OrangeTown_EventScript_Cartel"),
                  sign(33, 21, "OrangeTown_EventScript_CasaCerrada"),
                  sign(37, 15, "OrangeTown_EventScript_CasaCerrada")]
m["object_events"] = []          # los personajes (Buggy, Mohji, Cabaji, Boodle, Chouchou...) llegarán con sus láminas
m["coord_events"] = [trig(x, 29, 1, "OrangeTown_EventScript_Llegada", "VAR_OP_FASE3") for x in (21, 22)]
MAPS["OrangeTown"] = m


def interior(name, id_, layout, puerta, warp_id, music="MUS_VERDANTURF", ancho=2):
    m = h(id_, name, layout, music, "MAP_TYPE_INDOOR", "WEATHER_NONE", False, "MAPSEC_ORANGE_TOWN")
    m["warp_events"] = [warp(puerta[0] + i, puerta[1], "MAP_ORANGE_TOWN", warp_id) for i in range(ancho)]
    m["object_events"] = []
    MAPS[name] = m
    return m


m = interior("OrangeTown_Bar", "MAP_ORANGE_TOWN_BAR", "LAYOUT_ORANGE_TOWN_BAR", (6, 9), 0, "MUS_AQUA_MAGMA_HIDEOUT")
m["bg_events"] = [sign(x, 2, "OrangeTown_Bar_EventScript_Nevera") for x in (1, 2, 12, 13)]
m["bg_events"] += [sign(x, 1, "OrangeTown_Bar_EventScript_Bandera") for x in (4, 5)]
m["bg_events"] += [sign(x, 1, "OrangeTown_Bar_EventScript_SeBusca") for x in (7, 11, 12)]
m = interior("OrangeTown_Alcalde", "MAP_ORANGE_TOWN_ALCALDE", "LAYOUT_MOSSDEEP_CITY_STEVENS_HOUSE", (3, 7), 1)
m = interior("OrangeTown_Casa1", "MAP_ORANGE_TOWN_CASA1", "LAYOUT_ROUTE116_TUNNELERS_REST_HOUSE", (4, 8), 2)
m = interior("OrangeTown_Tienda", "MAP_ORANGE_TOWN_TIENDA", "LAYOUT_LAVARIDGE_TOWN_HERB_SHOP", (3, 7), 3)
m["bg_events"] = [sign(x, 3, "OrangeTown_Tienda_EventScript_Mostrador") for x in range(0, 5)]
m = interior("OrangeTown_Casa2", "MAP_ORANGE_TOWN_CASA2", "LAYOUT_HOUSE_WITH_BED", (3, 7), 4)

LAYOUTS = [
    ("LAYOUT_MAR_ORANGE", "MarOrange", 64, 36, "gTileset_GeneralFoosha", "gTileset_MarOrange"),
    ("LAYOUT_ORANGE_TOWN", "OrangeTown", 44, 44, "gTileset_GeneralFoosha", "gTileset_OrangeTown"),
    ("LAYOUT_ORANGE_TOWN_BAR", "OrangeTown_Bar", 15, 10, "gTileset_Building", "gTileset_OrangeBar"),
]
SECCIONES = [("MAPSEC_ORANGE_TOWN", "ORANGE TOWN", 7, 12)]


def main():
    for name, m in MAPS.items():
        d = os.path.join(R, "data/maps", name)
        os.makedirs(d, exist_ok=True)
        json.dump(m, open(os.path.join(d, "map.json"), "w"), indent=2, ensure_ascii=False)
        sc = os.path.join(d, "scripts.inc")
        if not os.path.exists(sc):
            open(sc, "w").write("%s_MapScripts::\n\t.byte 0\n" % name)
    p = os.path.join(R, "data/maps/map_groups.json")
    g = json.load(open(p))
    g[GROUP] = g[GROUP] + [n for n in MAPS if n not in g[GROUP]]   # sin mover los que ya están (partidas guardadas)
    guardar_json(p, g, True)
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
    p = os.path.join(R, "data/event_scripts.s")
    s = open(p).read()
    anchor = '\t.include "data/maps/PetalburgCity/scripts.inc"\n'
    add = "".join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in MAPS if '"data/maps/%s/scripts.inc"' % n not in s)
    if add:
        open(p, "w").write(s.replace(anchor, add + anchor, 1))
    p = os.path.join(R, "src/data/region_map/region_map_sections.json")
    rs = json.load(open(p))
    for (sid, nombre, x, y) in SECCIONES:
        if not any(e["id"] == sid for e in rs["map_sections"]):
            rs["map_sections"].append({"id": sid, "name": nombre, "x": x, "y": y, "width": 1, "height": 1})
    guardar_json(p, rs)
    # encuentros en el mar de Orange: los del Mar de Alvida, 3 niveles más fuertes
    p = os.path.join(R, "src/data/wild_encounters.json")
    we = json.load(open(p))
    for grupo in we["wild_encounter_groups"]:
        enc = grupo.get("encounters", [])
        base = next((e for e in enc if e.get("map") == "MAP_MAR_ALVIDA"), None)
        if base is None or any(e.get("map") == "MAP_MAR_ORANGE" for e in enc):
            continue
        nuevo = json.loads(json.dumps(base))
        nuevo["map"], nuevo["base_label"] = "MAP_MAR_ORANGE", "gMarOrange"
        for mon in nuevo["water_mons"]["mons"]:
            mon["min_level"] += 3
            mon["max_level"] += 3
        enc.insert(enc.index(base) + 1, nuevo)
    guardar_json(p, we)
    print("Mapas Fase 3:", ", ".join(MAPS))


if __name__ == "__main__":
    main()
