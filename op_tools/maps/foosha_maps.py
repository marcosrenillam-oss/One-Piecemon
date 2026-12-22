#!/usr/bin/env python3
"""Registra los mapas de Villa Foosha (map.json, layouts, grupo, includes, sección, curación).

Idempotente: se puede volver a ejecutar tras cambiar algo.
Los guiones (scripts.inc) se escriben a mano en data/maps/VillaFoosha*/scripts.inc.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T
R = T.ROOT

def obj(gfx, x, y, script="0x0", flag="0", move="MOVEMENT_TYPE_FACE_DOWN", local_id=None, elev=3, rx=0, ry=0):
    o = {"graphics_id": gfx, "x": x, "y": y, "elevation": elev, "movement_type": move,
         "movement_range_x": rx, "movement_range_y": ry, "trainer_type": "TRAINER_TYPE_NONE",
         "trainer_sight_or_berry_tree_id": "0", "script": script, "flag": flag}
    if local_id:
        o = {"local_id": local_id, **o}
    return o

def warp(x, y, dest, wid, elev=0):
    return {"x": x, "y": y, "elevation": elev, "dest_map": dest, "dest_warp_id": str(wid)}

def sign(x, y, script):
    return {"type": "sign", "x": x, "y": y, "elevation": 0, "player_facing_dir": "BG_EVENT_PLAYER_FACING_ANY", "script": script}

def header(id_, name, layout, music, mtype, weather, name_popup):
    return {"id": id_, "name": name, "layout": layout, "music": music, "region": "REGION_HOENN",
            "region_map_section": "MAPSEC_VILLA_FOOSHA", "requires_flash": False, "weather": weather,
            "map_type": mtype, "allow_cycling": False, "allow_escaping": False,
            "allow_running": mtype != "MAP_TYPE_INDOOR", "show_map_name": name_popup,
            "battle_scene": "MAP_BATTLE_SCENE_NORMAL", "connections": None,
            "object_events": [], "warp_events": [], "coord_events": [], "bg_events": []}

P = "OBJ_EVENT_GFX_"
MAPS = {}

# ---------------- Villa Foosha (exterior) ----------------
m = header("MAP_VILLA_FOOSHA", "VillaFoosha", "LAYOUT_VILLA_FOOSHA", "MUS_LITTLEROOT",
           "MAP_TYPE_TOWN", "WEATHER_SUNNY", True)
m["object_events"] = [
    # Escena 2: Higuma en la plaza, frente al PARTYS BAR
    obj(P + "OP_HIGUMA", 19, 14, "0x0", "FLAG_OP_HIDE_FOOSHA_HIGUMA", "MOVEMENT_TYPE_FACE_UP", "LOCALID_FOOSHA_HIGUMA"),
    obj(P + "OP_BANDIDO", 18, 14, "0x0", "FLAG_OP_HIDE_FOOSHA_HIGUMA", "MOVEMENT_TYPE_FACE_UP", "LOCALID_FOOSHA_BANDIDO_1"),
    obj(P + "OP_BANDIDO_4", 20, 14, "0x0", "FLAG_OP_HIDE_FOOSHA_HIGUMA", "MOVEMENT_TYPE_FACE_UP", "LOCALID_FOOSHA_BANDIDO_2"),
    # aparecen con addobject (ocultos al cargar)
    obj(P + "OP_SHANKS", 13, 13, "0x0", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_FOOSHA_SHANKS_PUEBLO"),
    obj(P + "OP_BENN", 13, 14, "0x0", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_FOOSHA_BENN_PUEBLO"),
    obj(P + "OP_MAKINO", 19, 12, "0x0", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_FOOSHA_MAKINO_PUEBLO"),
    # Escenas 3 y 5: la playa del oeste
    obj(P + "OP_SHANKS", 12, 26, "0x0", "FLAG_OP_HIDE_FOOSHA_SHANKS", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_FOOSHA_SHANKS"),
    obj("OBJ_EVENT_GFX_SPECIES(GYARADOS)", 12, 31, "0x0", "FLAG_OP_HIDE_FOOSHA_SEA_KING", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_FOOSHA_SEA_KING", elev=1),
    obj(P + "OP_MAKINO", 10, 25, "VillaFoosha_EventScript_MakinoOrilla", "FLAG_OP_HIDE_FOOSHA_MAKINO", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_FOOSHA_MAKINO_ORILLA"),
    obj(P + "OP_BALSA", 12, 29, "0x0", "FLAG_OP_HIDE_FOOSHA_BOAT", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_FOOSHA_BOTE", elev=1),
    # El Red Force atracado junto al muelle (128x64)
    obj(P + "OP_RED_FORCE", 31, 31, "0x0", "FLAG_OP_HIDE_FOOSHA_RED_FORCE", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_FOOSHA_RED_FORCE", elev=1),
    # Aldeanos
    obj(P + "OP_WOOP_SLAP", 9, 13, "VillaFoosha_EventScript_Alcalde", move="MOVEMENT_TYPE_WANDER_AROUND", rx=1, ry=1, local_id="LOCALID_FOOSHA_ALCALDE"),
    obj(P + "OP_MUJER_2", 16, 17, "VillaFoosha_EventScript_Aldeana", move="MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT", rx=1),
    obj(P + "OP_NINO", 27, 13, "VillaFoosha_EventScript_Nino", move="MOVEMENT_TYPE_WANDER_AROUND", rx=1, ry=1),
    obj(P + "OP_GYORU", 27, 25, "VillaFoosha_EventScript_Pescador", move="MOVEMENT_TYPE_FACE_DOWN"),
    obj(P + "OP_MUJER_1", 24, 4, "VillaFoosha_EventScript_Molinera", move="MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT", rx=2),
    obj(P + "OP_NINO", 34, 8, "VillaFoosha_EventScript_NinoCapitan", move="MOVEMENT_TYPE_FACE_RIGHT"),
    obj(P + "OP_NINA", 35, 8, "VillaFoosha_EventScript_NinaGrumete", move="MOVEMENT_TYPE_FACE_LEFT"),
    obj(P + "OP_MINATOMO", 37, 15, "VillaFoosha_EventScript_MarineroViejo", move="MOVEMENT_TYPE_FACE_LEFT"),
    obj(P + "OP_CHICKEN", 23, 12, "VillaFoosha_EventScript_Chicken", move="MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT", rx=1),
    obj(P + "OP_HOMBRE_1", 9, 21, "VillaFoosha_EventScript_Hombre", move="MOVEMENT_TYPE_WANDER_AROUND", rx=1, ry=1),
    obj(P + "OP_HOMBRE_2", 5, 24, "VillaFoosha_EventScript_Pescador2", move="MOVEMENT_TYPE_FACE_DOWN"),
]
m["warp_events"] = [
    warp(19, 11, "MAP_VILLA_FOOSHA_BAR_MAKINO", 0),
    warp(6, 14, "MAP_VILLA_FOOSHA_CASA_ALCALDE", 0),
    warp(32, 14, "MAP_VILLA_FOOSHA_CASA_LUFFY", 0),
    warp(6, 20, "MAP_VILLA_FOOSHA_CASA_ALDEANO", 0),
    warp(32, 20, "MAP_VILLA_FOOSHA_CASA_PESCADOR", 0),
]
# El bote está sobre el agua (otra altura): se habla con él mediante un
# evento fijo en su casilla, que funciona desde la orilla.
m["bg_events"] = [sign(14, 12, "VillaFoosha_EventScript_Cartel"),
                  sign(21, 3, "VillaFoosha_EventScript_CartelColubo"),
                  sign(12, 27, "VillaFoosha_EventScript_Bote")]
m["connections"] = [{"map": "MAP_MAR_ESTE", "offset": -12, "direction": "down"}]
MAPS["VillaFoosha"] = m

# ---------------- Mar del Este (al sur de Foosha, op_tools/maps/build_mar.py) ----------------
m = header("MAP_MAR_ESTE", "MarEste", "LAYOUT_MAR_ESTE", "MUS_SAILING",
           "MAP_TYPE_OCEAN_ROUTE", "WEATHER_SUNNY", True)
m["region_map_section"] = "MAPSEC_MAR_DEL_ESTE"
m["connections"] = [{"map": "MAP_VILLA_FOOSHA", "offset": 12, "direction": "up"},
                    # Fase 2: al este, el tramo de Alvida (op_tools/maps/fase2_maps.py)
                    {"map": "MAP_MAR_ALVIDA", "offset": 0, "direction": "right"}]
MAPS["MarEste"] = m

# ---------------- Bar de Makino ----------------
m = header("MAP_VILLA_FOOSHA_BAR_MAKINO", "VillaFoosha_BarMakino", "LAYOUT_VILLA_FOOSHA_BAR_MAKINO",
           "MUS_DEWFORD", "MAP_TYPE_INDOOR", "WEATHER_NONE", False)
m["object_events"] = [
    obj(P + "OP_MAKINO", 7, 2, "VillaFoosha_BarMakino_EventScript_Makino", "FLAG_OP_HIDE_BAR_MAKINO", local_id="LOCALID_BAR_MAKINO"),
    obj(P + "OP_SHANKS", 6, 4, "VillaFoosha_BarMakino_EventScript_Shanks", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_BAR_SHANKS"),
    obj(P + "OP_BENN", 10, 5, "0x0", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_BAR_BENN"),
    obj(P + "OP_LUCKY_ROUX", 2, 5, "0x0", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_BAR_LUCKY_ROUX"),
    obj(P + "OP_YASOPP", 3, 6, "0x0", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_UP", "LOCALID_BAR_YASOPP"),
    obj(P + "OP_HIGUMA", 6, 8, "0x0", "FLAG_OP_HIDE_BAR_HIGUMA", "MOVEMENT_TYPE_FACE_UP", "LOCALID_BAR_HIGUMA"),
    obj(P + "OP_BANDIDO", 5, 8, "0x0", "FLAG_OP_HIDE_BAR_HIGUMA", "MOVEMENT_TYPE_FACE_UP", "LOCALID_BAR_BANDIDO_1"),
    obj(P + "OP_BANDIDO_3", 7, 8, "0x0", "FLAG_OP_HIDE_BAR_HIGUMA", "MOVEMENT_TYPE_FACE_UP", "LOCALID_BAR_BANDIDO_2"),
    # el resto de la tripulación de Shanks en la fiesta
    obj(P + "OP_MARINERO", 12, 4, "VillaFoosha_BarMakino_EventScript_Marinero", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_BAR_MARINERO"),
    obj(P + "OP_VIGIA", 13, 6, "VillaFoosha_BarMakino_EventScript_Vigia", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_BAR_VIGIA"),
    obj(P + "OP_ARTILLERO", 0, 4, "VillaFoosha_BarMakino_EventScript_Artillero", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_BAR_ARTILLERO"),
    obj(P + "OP_GRUMETE", 0, 6, "VillaFoosha_BarMakino_EventScript_Grumete", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_BAR_GRUMETE"),
]
m["warp_events"] = [warp(6, 8, "MAP_VILLA_FOOSHA", 0, 3), warp(7, 8, "MAP_VILLA_FOOSHA", 0, 3)]
MAPS["VillaFoosha_BarMakino"] = m

# ---------------- Casas ----------------
def house(name, id_, layout, door, warp_id, objs):
    m = header(id_, name, layout, "MUS_LITTLEROOT", "MAP_TYPE_INDOOR", "WEATHER_NONE", False)
    m["object_events"] = objs
    m["warp_events"] = [warp(door[0], door[1], "MAP_VILLA_FOOSHA", warp_id), warp(door[0] + 1, door[1], "MAP_VILLA_FOOSHA", warp_id)]
    MAPS[name] = m

house("VillaFoosha_CasaAlcalde", "MAP_VILLA_FOOSHA_CASA_ALCALDE", "LAYOUT_VILLA_FOOSHA_CASA_ALCALDE", (4, 8), 1,
      [obj(P + "OLD_WOMAN", 6, 4, "VillaFoosha_CasaAlcalde_EventScript_Anciana", move="MOVEMENT_TYPE_FACE_LEFT"),
       obj(P + "OP_NINO", 8, 6, "VillaFoosha_CasaAlcalde_EventScript_Nieto", move="MOVEMENT_TYPE_WANDER_UP_AND_DOWN", ry=1)])
house("VillaFoosha_CasaLuffy", "MAP_VILLA_FOOSHA_CASA_LUFFY", "LAYOUT_VILLA_FOOSHA_CASA_LUFFY", (4, 8), 2, [])
house("VillaFoosha_CasaAldeano", "MAP_VILLA_FOOSHA_CASA_ALDEANO", "LAYOUT_VILLA_FOOSHA_CASA_ALDEANO", (4, 8), 3,
      [obj(P + "OP_HOMBRE_2", 7, 6, "VillaFoosha_CasaAldeano_EventScript_Aldeano", move="MOVEMENT_TYPE_WANDER_AROUND", rx=1, ry=1),
       obj(P + "OP_NINA", 2, 3, "VillaFoosha_CasaAldeano_EventScript_Hija", move="MOVEMENT_TYPE_FACE_DOWN")])
house("VillaFoosha_CasaPescador", "MAP_VILLA_FOOSHA_CASA_PESCADOR", "LAYOUT_VILLA_FOOSHA_CASA_PESCADOR", (4, 8), 4,
      [obj(P + "OP_HOMBRE_1", 6, 4, "VillaFoosha_CasaPescador_EventScript_Pescador", move="MOVEMENT_TYPE_FACE_LEFT"),
       obj(P + "OP_MUJER_1", 2, 3, "VillaFoosha_CasaPescador_EventScript_Esposa", move="MOVEMENT_TYPE_FACE_RIGHT")])

GROUP = "gMapGroup_OnePiece"

def main():
    for name, m in MAPS.items():
        d = os.path.join(R, "data/maps", name)
        os.makedirs(d, exist_ok=True)
        json.dump(m, open(os.path.join(d, "map.json"), "w"), indent=2, ensure_ascii=False)
        sc = os.path.join(d, "scripts.inc")
        if not os.path.exists(sc):
            open(sc, "w").write("%s_MapScripts::\n\t.byte 0\n" % name)
    # grupo de mapas
    p = os.path.join(R, "data/maps/map_groups.json")
    g = json.load(open(p))
    if GROUP not in g["group_order"]:
        g["group_order"].append(GROUP)
    # los mapas nuevos van al final para no cambiar los números de los que ya existían
    # (los de la Fase 2 y siguientes, que registra otro script, se quedan detrás)
    g[GROUP] = [n for n in MAPS if n != "MarEste"] + ["MarEste"] + [n for n in g.get(GROUP, []) if n not in MAPS]
    json.dump(g, open(p, "w"), indent=2)
    # layouts
    p = os.path.join(R, "data/layouts/layouts.json")
    lj = json.load(open(p))
    ids = {l.get("id") for l in lj["layouts"]}
    pc = T.layouts()["LAYOUT_POKEMON_CENTER_1F"]
    pet = T.layouts()["LAYOUT_PETALBURG_CITY"]
    new = [
        {"id": "LAYOUT_VILLA_FOOSHA", "name": "VillaFoosha_Layout", "width": 40, "height": 34,
         "primary_tileset": "gTileset_GeneralFoosha", "secondary_tileset": "gTileset_Foosha",
         "border_filepath": "data/layouts/VillaFoosha/border.bin", "blockdata_filepath": "data/layouts/VillaFoosha/map.bin",
         "layout_version": "emerald"},
        {"id": "LAYOUT_VILLA_FOOSHA_BAR_MAKINO", "name": "VillaFoosha_BarMakino_Layout", "width": 14, "height": 9,
         "primary_tileset": "gTileset_Building", "secondary_tileset": "gTileset_FooshaBar",
         "border_filepath": "data/layouts/VillaFoosha_BarMakino/border.bin", "blockdata_filepath": "data/layouts/VillaFoosha_BarMakino/map.bin",
         "layout_version": "emerald"},
    ] + [{"id": "LAYOUT_VILLA_FOOSHA_CASA_" + c.upper(), "name": "VillaFoosha_Casa%s_Layout" % c, "width": 10, "height": 9,
          "primary_tileset": "gTileset_Building", "secondary_tileset": "gTileset_GenericBuilding",
          "border_filepath": "data/layouts/VillaFoosha_Casa%s/border.bin" % c,
          "blockdata_filepath": "data/layouts/VillaFoosha_Casa%s/map.bin" % c, "layout_version": "emerald"}
         for c in ("Alcalde", "Luffy", "Aldeano", "Pescador")] + [
        {"id": "LAYOUT_MAR_ESTE", "name": "MarEste_Layout", "width": 64, "height": 40,
         "primary_tileset": "gTileset_GeneralFoosha", "secondary_tileset": "gTileset_MarEste",
         "border_filepath": "data/layouts/MarEste/border.bin", "blockdata_filepath": "data/layouts/MarEste/map.bin",
         "layout_version": "emerald"}]
    for l in new:
        if l["id"] not in ids:
            lj["layouts"].append(l)
        else:                                   # actualizar tamaño/tilesets
            for i, x in enumerate(lj["layouts"]):
                if x.get("id") == l["id"]:
                    lj["layouts"][i] = l
    json.dump(lj, open(p, "w"), indent=2)
    # includes de guiones
    p = os.path.join(R, "data/event_scripts.s")
    s = open(p).read()
    anchor = '\t.include "data/maps/PetalburgCity/scripts.inc"\n'
    add = "".join('\t.include "data/maps/%s/scripts.inc"\n' % n for n in MAPS if '"data/maps/%s/scripts.inc"' % n not in s)
    if add:
        s = s.replace(anchor, add + anchor, 1)
        open(p, "w").write(s)
    # sección del mapa
    p = os.path.join(R, "src/data/region_map/region_map_sections.json")
    rs = json.load(open(p))
    if not any(x["id"] == "MAPSEC_VILLA_FOOSHA" for x in rs["map_sections"]):
        # al final, para no desplazar los valores de las secciones existentes
        rs["map_sections"].append({"id": "MAPSEC_VILLA_FOOSHA", "name": "VILLA FOOSHA", "x": 2, "y": 13, "width": 1, "height": 1})
        json.dump(rs, open(p, "w"), indent=2, ensure_ascii=False)
    if not any(x["id"] == "MAPSEC_MAR_DEL_ESTE" for x in rs["map_sections"]):
        rs["map_sections"].append({"id": "MAPSEC_MAR_DEL_ESTE", "name": "EAST BLUE", "x": 3, "y": 13, "width": 1, "height": 1})
        json.dump(rs, open(p, "w"), indent=2, ensure_ascii=False)
    # punto de curación
    p = os.path.join(R, "src/data/heal_locations.json")
    hl = json.load(open(p))
    if not any(x["id"] == "HEAL_LOCATION_VILLA_FOOSHA" for x in hl["heal_locations"]):
        hl["heal_locations"].append({"id": "HEAL_LOCATION_VILLA_FOOSHA", "map": "MAP_VILLA_FOOSHA", "x": 19, "y": 12,
                                     "respawn_map": "MAP_VILLA_FOOSHA_BAR_MAKINO", "respawn_npc": "LOCALID_BAR_MAKINO"})
        json.dump(hl, open(p, "w"), indent=2, ensure_ascii=False)
    print("Mapas:", ", ".join(MAPS))

if __name__ == "__main__":
    main()
