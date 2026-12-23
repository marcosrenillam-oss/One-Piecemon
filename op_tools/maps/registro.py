#!/usr/bin/env python3
"""Registro común de mapas (Fase 4 en adelante): escribe los map.json, el grupo OnePiece, los
layouts propios, los includes de guiones, las secciones del mapa de la región y los encuentros
del mar (copiados del mar anterior con 3 niveles más)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilesets as T
from foosha_maps import warp, GROUP
from fase2_maps import h, guardar_json

R = T.ROOT


def existe(nombre):
    """¿Ya está hecho el mapa (de una fase posterior)? Para conectar con él solo entonces."""
    return os.path.exists(os.path.join(R, "data/layouts", nombre, "map.bin"))


def trig(x, y, var_value, script, var, elevation=3):
    return {"type": "trigger", "x": x, "y": y, "elevation": elevation, "var": var, "var_value": str(var_value),
            "script": script}


def interior(MAPS, name, id_, layout, puertas, destino, mapsec, music="MUS_VERDANTURF"):
    """Interior con mapa de Esmeralda. puertas = [(x, y, id del warp de vuelta en `destino`)]."""
    m = h(id_, name, layout, music, "MAP_TYPE_INDOOR", "WEATHER_NONE", False, mapsec)
    m["warp_events"] = [warp(x, y, destino, w) for (x, y, w) in puertas]
    m["object_events"] = []
    MAPS[name] = m
    return m


def registrar(MAPS, LAYOUTS, SECCIONES, encuentros=()):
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
    p = os.path.join(R, "src/data/wild_encounters.json")
    we = json.load(open(p))
    for (desde, mapa, label) in encuentros:
        for grupo in we["wild_encounter_groups"]:
            enc = grupo.get("encounters", [])
            base = next((e for e in enc if e.get("map") == desde), None)
            if base is None or any(e.get("map") == mapa for e in enc):
                continue
            nuevo = json.loads(json.dumps(base))
            nuevo["map"], nuevo["base_label"] = mapa, label
            for mon in nuevo["water_mons"]["mons"]:
                mon["min_level"] += 3
                mon["max_level"] += 3
            enc.insert(enc.index(base) + 1, nuevo)
    guardar_json(p, we)
