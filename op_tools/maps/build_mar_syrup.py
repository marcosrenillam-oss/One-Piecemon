#!/usr/bin/env python3
"""Mar del Este, tramo de Syrup (Fase 4): al sur del Mar de Orange.

  - Por arriba baja la corriente del Mar de Orange y gira al oeste, hacia la playa del este
    de Villa Syrup (conexión de la izquierda).
  - Más abajo, otra corriente lleva al este, hacia el mar del Baratie (conexión de la derecha).

Uso: python3 op_tools/maps/build_mar_syrup.py [--preview out.png]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base_mar

base_mar.construir(
    "MarSyrup", "mar_syrup",
    corrientes=[(50, 6, 2, 12, "S"), (10, 18, 42, 2, "W"), (14, 27, 44, 2, "E")],
    piezas=[("roca_g", 8, 6), ("remolino", 24, 8), ("roca_p", 38, 5), ("roca_g", 30, 12),
            ("remolino", 44, 22), ("roca_p", 6, 24), ("roca_g", 18, 22), ("remolino", 58, 12),
            ("roca_p", 34, 31), ("roca_g", 52, 31), ("roca_p", 12, 32), ("remolino", 2, 14)])
