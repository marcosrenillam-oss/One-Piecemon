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
    obj(P + "OP_HIGUMA", 15, 11, "0x0", "FLAG_OP_HIDE_FOOSHA_HIGUMA", "MOVEMENT_TYPE_FACE_UP", "LOCALID_FOOSHA_HIGUMA"),
    obj(P + "OP_BANDIDO", 14, 12, "0x0", "FLAG_OP_HIDE_FOOSHA_HIGUMA", "MOVEMENT_TYPE_FACE_UP", "LOCALID_FOOSHA_BANDIDO_1"),
    obj(P + "OP_BANDIDO", 16, 12, "0x0", "FLAG_OP_HIDE_FOOSHA_HIGUMA", "MOVEMENT_TYPE_FACE_UP", "LOCALID_FOOSHA_BANDIDO_2"),
    # Escena de Higuma en el pueblo: aparecen con addobject (ocultos al cargar)
    obj(P + "OP_SHANKS", 9, 12, "0x0", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_FOOSHA_SHANKS_PUEBLO"),
    obj(P + "OP_BENN", 9, 13, "0x0", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_FOOSHA_BENN_PUEBLO"),
    obj(P + "OP_MAKINO", 16, 9, "0x0", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_FOOSHA_MAKINO_PUEBLO"),
    obj(P + "OP_SHANKS", 16, 27, "0x0", "FLAG_OP_HIDE_FOOSHA_SHANKS", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_FOOSHA_SHANKS"),
    obj("OBJ_EVENT_GFX_SPECIES(GYARADOS)", 16, 30, "0x0", "FLAG_OP_HIDE_FOOSHA_SEA_KING", "MOVEMENT_TYPE_FACE_UP", "LOCALID_FOOSHA_SEA_KING", elev=1),
    obj(P + "OP_MAKINO", 14, 27, "VillaFoosha_EventScript_MakinoOrilla", "FLAG_OP_HIDE_FOOSHA_MAKINO", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_FOOSHA_MAKINO_ORILLA"),
    obj(P + "MR_BRINEYS_BOAT", 17, 28, "0x0", "FLAG_OP_HIDE_FOOSHA_BOAT", "MOVEMENT_TYPE_FACE_DOWN", "LOCALID_FOOSHA_BOTE", elev=1),
    obj(P + "OLD_MAN_2", 19, 10, "VillaFoosha_EventScript_Alcalde", move="MOVEMENT_TYPE_WANDER_AROUND", rx=1, ry=1, local_id="LOCALID_FOOSHA_ALCALDE"),
    obj(P + "WOMAN_2", 22, 19, "VillaFoosha_EventScript_Aldeana", move="MOVEMENT_TYPE_WANDER_LEFT_AND_RIGHT", rx=2),
    obj(P + "BOY_1", 6, 12, "VillaFoosha_EventScript_Nino", move="MOVEMENT_TYPE_WANDER_AROUND", rx=2, ry=1),
    obj(P + "FISHERMAN", 21, 27, "VillaFoosha_EventScript_Pescador", move="MOVEMENT_TYPE_FACE_DOWN"),
]
m["warp_events"] = [
    warp(15, 8, "MAP_VILLA_FOOSHA_BAR_MAKINO", 0),
    warp(7, 5, "MAP_VILLA_FOOSHA_CASA_ALCALDE", 0),
    warp(10, 19, "MAP_VILLA_FOOSHA_CASA_LUFFY", 0),
    warp(20, 16, "MAP_VILLA_FOOSHA_CASA_ALDEANO", 0),
    warp(20, 24, "MAP_VILLA_FOOSHA_CASA_PESCADOR", 0),
]
# El bote está sobre el agua (otra altura): se habla con él mediante un
# evento fijo en su casilla, que funciona desde la orilla.
m["bg_events"] = [sign(8, 9, "VillaFoosha_EventScript_Cartel"),
                  sign(17, 28, "VillaFoosha_EventScript_Bote")]
MAPS["VillaFoosha"] = m

# ---------------- Bar de Makino ----------------
m = header("MAP_VILLA_FOOSHA_BAR_MAKINO", "VillaFoosha_BarMakino", "LAYOUT_VILLA_FOOSHA_BAR_MAKINO",
           "MUS_LITTLEROOT", "MAP_TYPE_INDOOR", "WEATHER_NONE", False)
m["object_events"] = [
    obj(P + "OP_MAKINO", 7, 2, "VillaFoosha_BarMakino_EventScript_Makino", "FLAG_OP_HIDE_BAR_MAKINO", local_id="LOCALID_BAR_MAKINO"),
    obj(P + "OP_SHANKS", 6, 4, "VillaFoosha_BarMakino_EventScript_Shanks", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_BAR_SHANKS"),
    obj(P + "OP_BENN", 10, 5, "0x0", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_LEFT", "LOCALID_BAR_BENN"),
    obj(P + "OP_LUCKY_ROUX", 2, 5, "0x0", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_RIGHT", "LOCALID_BAR_LUCKY_ROUX"),
    obj(P + "OP_YASOPP", 3, 6, "0x0", "FLAG_OP_HIDE_BAR_CREW", "MOVEMENT_TYPE_FACE_UP", "LOCALID_BAR_YASOPP"),
    obj(P + "OP_HIGUMA", 6, 8, "0x0", "FLAG_OP_HIDE_BAR_HIGUMA", "MOVEMENT_TYPE_FACE_UP", "LOCALID_BAR_HIGUMA"),
    obj(P + "OP_BANDIDO", 5, 8, "0x0", "FLAG_OP_HIDE_BAR_HIGUMA", "MOVEMENT_TYPE_FACE_UP", "LOCALID_BAR_BANDIDO_1"),
    obj(P + "OP_BANDIDO", 7, 8, "0x0", "FLAG_OP_HIDE_BAR_HIGUMA", "MOVEMENT_TYPE_FACE_UP", "LOCALID_BAR_BANDIDO_2"),
]
m["warp_events"] = [warp(6, 8, "MAP_VILLA_FOOSHA", 0, 3), warp(7, 8, "MAP_VILLA_FOOSHA", 0, 3)]
MAPS["VillaFoosha_BarMakino"] = m

# ---------------- Casas ----------------
def house(name, id_, layout, door, warp_id, objs):
    m = header(id_, name, layout, "MUS_LITTLEROOT", "MAP_TYPE_INDOOR", "WEATHER_NONE", False)
    m["object_events"] = objs
    m["warp_events"] = [warp(door[0], door[1], "MAP_VILLA_FOOSHA", warp_id), warp(door[0] + 1, door[1], "MAP_VILLA_FOOSHA", warp_id)]
    MAPS[name] = m

house("VillaFoosha_CasaAlcalde", "MAP_VILLA_FOOSHA_CASA_ALCALDE", "LAYOUT_HOUSE1", (3, 8), 1,
      [obj(P + "OLD_WOMAN", 6, 4, "VillaFoosha_CasaAlcalde_EventScript_Anciana", move="MOVEMENT_TYPE_FACE_LEFT")])
house("VillaFoosha_CasaLuffy", "MAP_VILLA_FOOSHA_CASA_LUFFY", "LAYOUT_HOUSE_WITH_BED", (3, 7), 2, [])
house("VillaFoosha_CasaAldeano", "MAP_VILLA_FOOSHA_CASA_ALDEANO", "LAYOUT_HOUSE1", (3, 8), 3,
      [obj(P + "MAN_1", 5, 5, "VillaFoosha_CasaAldeano_EventScript_Aldeano", move="MOVEMENT_TYPE_WANDER_AROUND", rx=1, ry=1)])
house("VillaFoosha_CasaPescador", "MAP_VILLA_FOOSHA_CASA_PESCADOR", "LAYOUT_HOUSE1", (3, 8), 4,
      [obj(P + "FISHERMAN", 6, 4, "VillaFoosha_CasaPescador_EventScript_Pescador", move="MOVEMENT_TYPE_FACE_LEFT")])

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
    g[GROUP] = list(MAPS)
    json.dump(g, open(p, "w"), indent=2)
    # layouts
    p = os.path.join(R, "data/layouts/layouts.json")
    lj = json.load(open(p))
    ids = {l.get("id") for l in lj["layouts"]}
    pc = T.layouts()["LAYOUT_POKEMON_CENTER_1F"]
    pet = T.layouts()["LAYOUT_PETALBURG_CITY"]
    new = [
        {"id": "LAYOUT_VILLA_FOOSHA", "name": "VillaFoosha_Layout", "width": 30, "height": 38,
         "primary_tileset": pet["primary_tileset"], "secondary_tileset": pet["secondary_tileset"],
         "border_filepath": "data/layouts/VillaFoosha/border.bin", "blockdata_filepath": "data/layouts/VillaFoosha/map.bin",
         "layout_version": "emerald"},
        {"id": "LAYOUT_VILLA_FOOSHA_BAR_MAKINO", "name": "VillaFoosha_BarMakino_Layout", "width": pc["width"], "height": pc["height"],
         "primary_tileset": pc["primary_tileset"], "secondary_tileset": pc["secondary_tileset"],
         "border_filepath": "data/layouts/VillaFoosha_BarMakino/border.bin", "blockdata_filepath": "data/layouts/VillaFoosha_BarMakino/map.bin",
         "layout_version": "emerald"},
    ]
    for l in new:
        if l["id"] not in ids:
            lj["layouts"].append(l)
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
    # punto de curación
    p = os.path.join(R, "src/data/heal_locations.json")
    hl = json.load(open(p))
    if not any(x["id"] == "HEAL_LOCATION_VILLA_FOOSHA" for x in hl["heal_locations"]):
        hl["heal_locations"].append({"id": "HEAL_LOCATION_VILLA_FOOSHA", "map": "MAP_VILLA_FOOSHA", "x": 15, "y": 9,
                                     "respawn_map": "MAP_VILLA_FOOSHA_BAR_MAKINO", "respawn_npc": "LOCALID_BAR_MAKINO"})
        json.dump(hl, open(p, "w"), indent=2, ensure_ascii=False)
    print("Mapas:", ", ".join(MAPS))

if __name__ == "__main__":
    main()
