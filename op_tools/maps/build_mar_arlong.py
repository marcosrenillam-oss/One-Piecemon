#!/usr/bin/env python3
"""Mar de Arlong (Fase 6): al este del Baratie; al sur está la Isla Konomi.

Uso: python3 op_tools/maps/build_mar_arlong.py [--preview out.png]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base_mar

base_mar.construir(
    "MarArlong", "mar_arlong",
    corrientes=[(6, 16, 20, 2, "E"), (26, 16, 2, 13, "S"), (40, 8, 16, 2, "E")],
    piezas=[("roca_g", 10, 6), ("remolino", 18, 22), ("roca_p", 34, 12), ("roca_g", 44, 20),
            ("remolino", 52, 26), ("roca_p", 6, 28), ("roca_g", 36, 28), ("remolino", 30, 4),
            ("roca_p", 58, 14), ("roca_p", 14, 30)])
