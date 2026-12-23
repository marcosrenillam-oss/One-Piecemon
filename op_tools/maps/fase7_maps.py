#!/usr/bin/env python3
"""Registra los mapas de la Fase 7 (Loguetown y la entrada a la Grand Line: fin del East Blue).

  MarLoguetown      mar al este del Mar de Arlong (build_mar_loguetown.py)
  Loguetown         la ciudad del principio y del fin (build_loguetown.py)
  Loguetown_*       base de la Marina, armería, ropa, taberna y casas (mapas de Esmeralda)
  MarGrandLine      la tormenta, el faro y la RED LINE con la REVERSE MOUNTAIN (build_grandline.py)

VAR_OP_FASE7: 0 sin cruzar | 1 rumbo a Loguetown | 2 en Loguetown | 3 rumbo a la Grand Line |
              4 juramento del barril hecho | 5 ya se ha visto la Reverse Mountain (fin del East Blue)

Idempotente. Ejecutar después de fase6_maps.py (y volver a ejecutar fase6_maps.py para el paso).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from foosha_maps import warp, sign
from fase2_maps import h
import registro

MAPS = {}
V = "VAR_OP_FASE7"
OFF = 4                  # Loguetown (56 de ancho) empieza en la columna 4 del mar

m = h("MAP_MAR_LOGUETOWN", "MarLoguetown", "LAYOUT_MAR_LOGUETOWN", "MUS_SAILING", "MAP_TYPE_OCEAN_ROUTE",
      "WEATHER_SUNNY_CLOUDS", True, "MAPSEC_MAR_DEL_ESTE")
m["connections"] = [{"map": "MAP_MAR_ARLONG", "offset": 0, "direction": "left"},
                    {"map": "MAP_LOGUETOWN", "offset": OFF, "direction": "up"},
                    {"map": "MAP_MAR_GRAND_LINE", "offset": 0, "direction": "right"}]
m["coord_events"] = ([registro.trig(62, y, 1, "MarLoguetown_EventScript_PasoCerrado", V, 0) for y in range(36)]
                     + [registro.trig(62, y, 2, "MarLoguetown_EventScript_PasoGrandLine", V, 0) for y in range(36)])
MAPS["MarLoguetown"] = m

m = h("MAP_LOGUETOWN", "Loguetown", "LAYOUT_LOGUETOWN", "MUS_SLATEPORT", "MAP_TYPE_CITY",
      "WEATHER_SUNNY_CLOUDS", True, "MAPSEC_LOGUETOWN")
m["connections"] = [{"map": "MAP_MAR_LOGUETOWN", "offset": -OFF, "direction": "down"}]
m["warp_events"] = [
    warp(8, 8, "MAP_LOGUETOWN_MARINA", 0),       # 0 base de la Marina
    warp(17, 8, "MAP_LOGUETOWN_ARMERIA", 0),     # 1
    warp(33, 8, "MAP_LOGUETOWN_ROPA", 0),        # 2
    warp(45, 8, "MAP_LOGUETOWN_BAR", 0),         # 3
    warp(49, 8, "MAP_LOGUETOWN_CASA1", 0),       # 4
    warp(5, 15, "MAP_LOGUETOWN_CASA2", 0),       # 5
    warp(5, 27, "MAP_LOGUETOWN_CASA3", 0),       # 6
]
m["bg_events"] = [sign(28, 21, "Loguetown_EventScript_Patibulo"), sign(30, 32, "Loguetown_EventScript_Cartel")]
m["bg_events"] += [sign(x, y, "Loguetown_EventScript_CasaCerrada")
                   for (x, y) in ((11, 15), (43, 15), (49, 15), (11, 27), (47, 27))]
m["object_events"] = []
m["coord_events"] = [registro.trig(x, 35, 1, "Loguetown_EventScript_Llegada", V, 0) for x in range(2, 54)]
MAPS["Loguetown"] = m

L = "MAPSEC_LOGUETOWN"
registro.interior(MAPS, "Loguetown_Marina", "MAP_LOGUETOWN_MARINA", "LAYOUT_RUSTBORO_CITY_DEVON_CORP_1F",
                  [(5, 8, 0), (6, 8, 0)], "MAP_LOGUETOWN", L)
registro.interior(MAPS, "Loguetown_Armeria", "MAP_LOGUETOWN_ARMERIA", "LAYOUT_MAUVILLE_CITY_BIKE_SHOP",
                  [(3, 8, 1), (4, 8, 1)], "MAP_LOGUETOWN", L)
registro.interior(MAPS, "Loguetown_Ropa", "MAP_LOGUETOWN_ROPA", "LAYOUT_FORTREE_CITY_DECORATION_SHOP",
                  [(3, 5, 2), (4, 5, 2)], "MAP_LOGUETOWN", L)
registro.interior(MAPS, "Loguetown_Bar", "MAP_LOGUETOWN_BAR", "LAYOUT_ROUTE104_MR_BRINEYS_HOUSE",
                  [(5, 8, 3), (6, 8, 3)], "MAP_LOGUETOWN", L)
registro.interior(MAPS, "Loguetown_Casa1", "MAP_LOGUETOWN_CASA1", "LAYOUT_SOOTOPOLIS_CITY_HOUSE1",
                  [(3, 6, 4), (4, 6, 4)], "MAP_LOGUETOWN", L)
registro.interior(MAPS, "Loguetown_Casa2", "MAP_LOGUETOWN_CASA2", "LAYOUT_VERDANTURF_TOWN_WANDAS_HOUSE",
                  [(7, 7, 5), (8, 7, 5)], "MAP_LOGUETOWN", L)
registro.interior(MAPS, "Loguetown_Casa3", "MAP_LOGUETOWN_CASA3", "LAYOUT_SOOTOPOLIS_CITY_HOUSE2",
                  [(3, 6, 6), (4, 6, 6)], "MAP_LOGUETOWN", L)

m = h("MAP_MAR_GRAND_LINE", "MarGrandLine", "LAYOUT_MAR_GRAND_LINE", "MUS_ABNORMAL_WEATHER", "MAP_TYPE_OCEAN_ROUTE",
      "WEATHER_RAIN_THUNDERSTORM", True, "MAPSEC_RED_LINE")
m["connections"] = [{"map": "MAP_MAR_LOGUETOWN", "offset": 0, "direction": "left"}]
m["coord_events"] = [registro.trig(8, y, 3, "MarGrandLine_EventScript_Barril", V, 0) for y in range(40)]
m["coord_events"] += [registro.trig(52, y, 4, "MarGrandLine_EventScript_Fin", V, 0) for y in range(18, 22)]
m["coord_events"] += [registro.trig(52, y, 5, "MarGrandLine_EventScript_FinOtra", V, 0) for y in range(18, 22)]
MAPS["MarGrandLine"] = m

LAYOUTS = [
    ("LAYOUT_MAR_LOGUETOWN", "MarLoguetown", 64, 36, "gTileset_GeneralFoosha", "gTileset_MarLoguetown"),
    ("LAYOUT_LOGUETOWN", "Loguetown", 56, 48, "gTileset_GeneralFoosha", "gTileset_Loguetown"),
    ("LAYOUT_MAR_GRAND_LINE", "MarGrandLine", 64, 40, "gTileset_GeneralFoosha", "gTileset_MarGrandLine"),
]
SECCIONES = [("MAPSEC_LOGUETOWN", "LOGUETOWN", 15, 12), ("MAPSEC_RED_LINE", "RED LINE", 17, 11)]

if __name__ == "__main__":
    registro.registrar(MAPS, LAYOUTS, SECCIONES,
                       encuentros=[("MAP_MAR_ARLONG", "MAP_MAR_LOGUETOWN", "gMarLoguetown"),
                                   ("MAP_MAR_LOGUETOWN", "MAP_MAR_GRAND_LINE", "gMarGrandLine")])
    print("Mapas Fase 7:", ", ".join(MAPS))
