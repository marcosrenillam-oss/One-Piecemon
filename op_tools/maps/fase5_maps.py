#!/usr/bin/env python3
"""Registra los mapas de la Fase 5 (el BARATIE).

  MarBaratie            mar al este del Mar de Syrup con el restaurante-barco (build_mar_baratie.py)
  Baratie_Restaurante   el comedor (vestíbulo del concurso de Calagua)
  Baratie_Bodega        la bodega bajo cubierta (bodega del S.S. Tidal)

Idempotente. Ejecutar después de fase4_maps.py (y volver a ejecutar fase4_maps.py para el paso).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from foosha_maps import warp, sign
from fase2_maps import h
import registro

MAPS = {}
X, Y = 22, 10            # como en build_mar_baratie.py

m = h("MAP_MAR_BARATIE", "MarBaratie", "LAYOUT_MAR_BARATIE", "MUS_SAILING", "MAP_TYPE_OCEAN_ROUTE",
      "WEATHER_SUNNY", True, "MAPSEC_BARATIE")
m["connections"] = [{"map": "MAP_MAR_SYRUP", "offset": 0, "direction": "left"}]
if registro.existe("MarArlong"):          # Fase 6
    m["connections"].append({"map": "MAP_MAR_ARLONG", "offset": 0, "direction": "right"})
    m["coord_events"] = [registro.trig(62, y, 0, "MarBaratie_EventScript_PasoArlong", "VAR_OP_FASE6", 0)
                         for y in range(40)]
else:
    m["coord_events"] = []
m["warp_events"] = [warp(X + 9, Y + 5, "MAP_BARATIE_RESTAURANTE", 0),     # 0 puerta del restaurante
                    warp(X + 16, Y + 6, "MAP_BARATIE_BODEGA", 0)]         # 1 trampilla de la bodega
m["bg_events"] = [sign(X + 3, Y + 6, "MarBaratie_EventScript_Carta")]
m["coord_events"] += [registro.trig(x, Y + 8, 1, "MarBaratie_EventScript_Llegada", "VAR_OP_FASE5", 0)
                      for x in (X + 9, X + 10)]
MAPS["MarBaratie"] = m

r = registro.interior(MAPS, "Baratie_Restaurante", "MAP_BARATIE_RESTAURANTE", "LAYOUT_LILYCOVE_CITY_CONTEST_LOBBY",
                      [(14, 11, 0), (15, 11, 0)], "MAP_MAR_BARATIE", "MAPSEC_BARATIE", "MUS_LILYCOVE")
r["bg_events"] = [sign(x, 3, "Baratie_Restaurante_EventScript_Barra") for x in range(9, 18)]
r["bg_events"] += [sign(9, 1, "Baratie_Restaurante_EventScript_Cocina"), sign(21, 1, "Baratie_Restaurante_EventScript_Cocina")]
b = registro.interior(MAPS, "Baratie_Bodega", "MAP_BARATIE_BODEGA", "LAYOUT_SS_TIDAL_LOWER_DECK",
                      [(15, 2, 1)], "MAP_MAR_BARATIE", "MAPSEC_BARATIE", "MUS_SAILING")

LAYOUTS = [("LAYOUT_MAR_BARATIE", "MarBaratie", 64, 40, "gTileset_GeneralFoosha", "gTileset_MarBaratie")]
SECCIONES = [("MAPSEC_BARATIE", "BARATIE", 10, 13)]

if __name__ == "__main__":
    registro.registrar(MAPS, LAYOUTS, SECCIONES, encuentros=[("MAP_MAR_SYRUP", "MAP_MAR_BARATIE", "gMarBaratie")])
    print("Mapas Fase 5:", ", ".join(MAPS))
