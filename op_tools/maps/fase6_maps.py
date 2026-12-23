#!/usr/bin/env python3
"""Registra los mapas de la Fase 6 (Isla Konomi: Cocoyashi y Arlong Park).

  MarArlong            mar al este del Baratie (build_mar_arlong.py)
  IslaKonomi           Cocoyashi, el mandarinar y Arlong Park (build_konomi.py)
  Konomi_*             casas de GENZO, NAKO, NAMI y vecinos (mapas de Esmeralda)
  ArlongPark           el salón del palacio (vestíbulo del Palacio Batalla)
  ArlongPark_Mapas     el cuarto donde NAMI dibuja los mapas (casa de Arenia)

Idempotente. Ejecutar después de fase5_maps.py (y volver a ejecutar fase5_maps.py para el paso).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from foosha_maps import warp, sign
from fase2_maps import h
import registro

MAPS = {}

m = h("MAP_MAR_ARLONG", "MarArlong", "LAYOUT_MAR_ARLONG", "MUS_SAILING", "MAP_TYPE_OCEAN_ROUTE",
      "WEATHER_SUNNY", True, "MAPSEC_MAR_DEL_ESTE")
m["connections"] = [{"map": "MAP_MAR_BARATIE", "offset": 0, "direction": "left"},
                    {"map": "MAP_ISLA_KONOMI", "offset": 0, "direction": "down"}]
if registro.existe("MarLoguetown"):       # Fase 7
    m["connections"].append({"map": "MAP_MAR_LOGUETOWN", "offset": 0, "direction": "right"})
    m["coord_events"] = [registro.trig(62, y, 0, "MarArlong_EventScript_PasoLoguetown", "VAR_OP_FASE7", 0)
                         for y in range(36)]
MAPS["MarArlong"] = m

m = h("MAP_ISLA_KONOMI", "IslaKonomi", "LAYOUT_ISLA_KONOMI", "MUS_FALLARBOR", "MAP_TYPE_TOWN",
      "WEATHER_SUNNY", True, "MAPSEC_COCOYASHI")
m["connections"] = [{"map": "MAP_MAR_ARLONG", "offset": 0, "direction": "up"}]
m["warp_events"] = [
    warp(8, 18, "MAP_KONOMI_GENZO", 0),         # 0
    warp(14, 18, "MAP_KONOMI_NAKO", 0),         # 1
    warp(22, 18, "MAP_KONOMI_CASA1", 0),        # 2
    warp(7, 26, "MAP_KONOMI_CASA2", 0),         # 3
    warp(11, 33, "MAP_KONOMI_NAMI", 0),         # 4
    warp(47, 23, "MAP_ARLONG_PARK", 0),         # 5
]
m["bg_events"] = [sign(18, 13, "IslaKonomi_EventScript_Cartel"),
                  sign(13, 33, "IslaKonomi_EventScript_Mandarinar"),
                  sign(20, 45, "IslaKonomi_EventScript_Tumba"),
                  sign(39, 26, "IslaKonomi_EventScript_ArlongPark"),
                  sign(37, 26, "IslaKonomi_EventScript_Aviso")]
m["bg_events"] += [sign(x, y, "IslaKonomi_EventScript_CasaCerrada") for (x, y) in ((25, 25), (17, 26))]
m["object_events"] = []
m["coord_events"] = [registro.trig(x, 13, 1, "IslaKonomi_EventScript_Llegada", "VAR_OP_FASE6", 0) for x in range(2, 58)]
MAPS["IslaKonomi"] = m

C = "MAPSEC_COCOYASHI"
registro.interior(MAPS, "Konomi_Genzo", "MAP_KONOMI_GENZO", "LAYOUT_RUSTBORO_CITY_HOUSE1",
                  [(5, 7, 0), (6, 7, 0)], "MAP_ISLA_KONOMI", C)
registro.interior(MAPS, "Konomi_Nako", "MAP_KONOMI_NAKO", "LAYOUT_HOUSE2",
                  [(3, 7, 1), (4, 7, 1)], "MAP_ISLA_KONOMI", C)
registro.interior(MAPS, "Konomi_Casa1", "MAP_KONOMI_CASA1", "LAYOUT_HOUSE3",
                  [(3, 7, 2), (4, 7, 2)], "MAP_ISLA_KONOMI", C)
registro.interior(MAPS, "Konomi_Casa2", "MAP_KONOMI_CASA2", "LAYOUT_PACIFIDLOG_TOWN_HOUSE1",
                  [(4, 8, 3), (5, 8, 3)], "MAP_ISLA_KONOMI", C)
registro.interior(MAPS, "Konomi_Nami", "MAP_KONOMI_NAMI", "LAYOUT_FORTREE_CITY_HOUSE1",
                  [(3, 5, 4), (4, 5, 4)], "MAP_ISLA_KONOMI", C)
a = registro.interior(MAPS, "ArlongPark", "MAP_ARLONG_PARK", "LAYOUT_BATTLE_FRONTIER_BATTLE_PALACE_LOBBY",
                      [(12, 11, 5), (13, 11, 5)], "MAP_ISLA_KONOMI", "MAPSEC_ARLONG_PARK", "MUS_ABANDONED_SHIP")
a["warp_events"].append(warp(5, 4, "MAP_ARLONG_PARK_MAPAS", 0))          # 2: cuarto de los mapas
a["bg_events"] = [sign(17, 4, "ArlongPark_EventScript_Puerta")]
registro.interior(MAPS, "ArlongPark_Mapas", "MAP_ARLONG_PARK_MAPAS", "LAYOUT_ROUTE114_LANETTES_HOUSE",
                  [(5, 7, 2), (6, 7, 2)], "MAP_ARLONG_PARK", "MAPSEC_ARLONG_PARK", "MUS_ABANDONED_SHIP")

LAYOUTS = [
    ("LAYOUT_MAR_ARLONG", "MarArlong", 64, 36, "gTileset_GeneralFoosha", "gTileset_MarArlong"),
    ("LAYOUT_ISLA_KONOMI", "IslaKonomi", 64, 56, "gTileset_GeneralFoosha", "gTileset_IslaKonomi"),
]
SECCIONES = [("MAPSEC_COCOYASHI", "COCOYASHI", 12, 13), ("MAPSEC_ARLONG_PARK", "ARLONG PARK", 13, 13)]

if __name__ == "__main__":
    registro.registrar(MAPS, LAYOUTS, SECCIONES, encuentros=[("MAP_MAR_BARATIE", "MAP_MAR_ARLONG", "gMarArlong")])
    print("Mapas Fase 6:", ", ".join(MAPS))
