#!/usr/bin/env python3
"""Registra los mapas de la Fase 4 (Villa Syrup, Islas Gecko).

  MarSyrup          mar al sur del Mar de Orange (build_mar_syrup.py)
  VillaSyrup        el pueblo de USOPP y la mansión de KAYA (build_syrup.py)
  VillaSyrup_*      mansión de Kaya, casa de Usopp, restaurante MESHI y tres casas
                    (mapas de Esmeralda)

Idempotente. Ejecutar después de fase3_maps.py.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from foosha_maps import warp, sign
from fase2_maps import h
import registro

MAPS = {}
OFFSET_SYRUP = -8       # Villa Syrup (izquierda): su fila 35 (la playa) cae en la fila 27 del mar

m = h("MAP_MAR_SYRUP", "MarSyrup", "LAYOUT_MAR_SYRUP", "MUS_SAILING", "MAP_TYPE_OCEAN_ROUTE",
      "WEATHER_SUNNY", True, "MAPSEC_MAR_DEL_ESTE")
m["connections"] = [{"map": "MAP_MAR_ORANGE", "offset": 0, "direction": "up"},
                    {"map": "MAP_VILLA_SYRUP", "offset": OFFSET_SYRUP, "direction": "left"}]
if registro.existe("MarBaratie"):          # Fase 5: al este, el mar del Baratie
    m["connections"].append({"map": "MAP_MAR_BARATIE", "offset": 0, "direction": "right"})
    m["coord_events"] = [registro.trig(62, y, 0, "MarSyrup_EventScript_PasoBaratie", "VAR_OP_FASE5", 0)
                         for y in range(36)]
MAPS["MarSyrup"] = m

m = h("MAP_VILLA_SYRUP", "VillaSyrup", "LAYOUT_VILLA_SYRUP", "MUS_PETALBURG", "MAP_TYPE_TOWN",
      "WEATHER_SUNNY", True, "MAPSEC_VILLA_SYRUP")
m["connections"] = [{"map": "MAP_MAR_SYRUP", "offset": -OFFSET_SYRUP, "direction": "right"}]
m["warp_events"] = [
    warp(10, 11, "MAP_VILLA_SYRUP_MANSION", 0),     # 0 mansión de Kaya
    warp(11, 11, "MAP_VILLA_SYRUP_MANSION", 1),     # 1
    warp(22, 12, "MAP_VILLA_SYRUP_USOPP", 0),       # 2 casa de Usopp
    warp(15, 20, "MAP_VILLA_SYRUP_MESHI", 0),       # 3 restaurante MESHI
    warp(29, 6, "MAP_VILLA_SYRUP_CASA1", 0),        # 4
    warp(5, 20, "MAP_VILLA_SYRUP_CASA2", 0),        # 5
    warp(22, 26, "MAP_VILLA_SYRUP_CASA3", 0),       # 6
]
m["bg_events"] = [sign(29, 23, "VillaSyrup_EventScript_Cartel"),
                  sign(32, 27, "VillaSyrup_EventScript_Cuesta"),
                  sign(23, 13, "VillaSyrup_EventScript_CartelUsopp"),
                  sign(17, 37, "VillaSyrup_EventScript_Costa"),
                  sign(9, 15, "VillaSyrup_EventScript_Verja"),
                  sign(12, 15, "VillaSyrup_EventScript_Verja")]
m["bg_events"] += [sign(x, y, "VillaSyrup_EventScript_CasaCerrada") for (x, y) in ((34, 12), (4, 26), (10, 26), (35, 26))]
m["object_events"] = []          # Usopp, Kaya, Merry, Kuro, Jango, los niños... llegarán con sus láminas
# llegada: al pisar la playa (columna 42 de la playa del este o fila 38 de la del sur)
m["coord_events"] = ([registro.trig(42, y, 1, "VillaSyrup_EventScript_Llegada", "VAR_OP_FASE4") for y in range(2, 38)]
                     + [registro.trig(x, 38, 1, "VillaSyrup_EventScript_Llegada", "VAR_OP_FASE4") for x in range(2, 44)])
MAPS["VillaSyrup"] = m

registro.interior(MAPS, "VillaSyrup_Mansion", "MAP_VILLA_SYRUP_MANSION", "LAYOUT_SLATEPORT_CITY_POKEMON_FAN_CLUB",
                  [(6, 10, 0), (7, 10, 1)], "MAP_VILLA_SYRUP", "MAPSEC_VILLA_SYRUP", "MUS_LILYCOVE")
registro.interior(MAPS, "VillaSyrup_Usopp", "MAP_VILLA_SYRUP_USOPP", "LAYOUT_HOUSE1",
                  [(3, 8, 2), (4, 8, 2)], "MAP_VILLA_SYRUP", "MAPSEC_VILLA_SYRUP")
registro.interior(MAPS, "VillaSyrup_Meshi", "MAP_VILLA_SYRUP_MESHI", "LAYOUT_LILYCOVE_CITY_POKEMON_TRAINER_FAN_CLUB",
                  [(5, 13, 3), (6, 13, 3)], "MAP_VILLA_SYRUP", "MAPSEC_VILLA_SYRUP")
registro.interior(MAPS, "VillaSyrup_Casa1", "MAP_VILLA_SYRUP_CASA1", "LAYOUT_HOUSE_WITH_BED",
                  [(3, 7, 4), (4, 7, 4)], "MAP_VILLA_SYRUP", "MAPSEC_VILLA_SYRUP")
registro.interior(MAPS, "VillaSyrup_Casa2", "MAP_VILLA_SYRUP_CASA2", "LAYOUT_LILYCOVE_CITY_HOUSE2",
                  [(2, 7, 5), (3, 7, 5)], "MAP_VILLA_SYRUP", "MAPSEC_VILLA_SYRUP")
registro.interior(MAPS, "VillaSyrup_Casa3", "MAP_VILLA_SYRUP_CASA3", "LAYOUT_ROUTE116_TUNNELERS_REST_HOUSE",
                  [(4, 8, 6), (5, 8, 6)], "MAP_VILLA_SYRUP", "MAPSEC_VILLA_SYRUP")

LAYOUTS = [
    ("LAYOUT_MAR_SYRUP", "MarSyrup", 64, 36, "gTileset_GeneralFoosha", "gTileset_MarSyrup"),
    ("LAYOUT_VILLA_SYRUP", "VillaSyrup", 50, 46, "gTileset_GeneralFoosha", "gTileset_VillaSyrup"),
]
SECCIONES = [("MAPSEC_VILLA_SYRUP", "VILLA SYRUP", 8, 13)]

if __name__ == "__main__":
    registro.registrar(MAPS, LAYOUTS, SECCIONES, encuentros=[("MAP_MAR_ORANGE", "MAP_MAR_SYRUP", "gMarSyrup")])
    print("Mapas Fase 4:", ", ".join(MAPS))
