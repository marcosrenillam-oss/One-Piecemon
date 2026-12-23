#!/usr/bin/env python3
"""Mar de Loguetown (Fase 7): al este del Mar de Arlong. Arriba, Loguetown; a la derecha, el mar
de la entrada a la Grand Line.

Uso: python3 op_tools/maps/build_mar_loguetown.py [--preview out.png]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import base_mar

base_mar.construir(
    "MarLoguetown", "mar_loguetown",
    corrientes=[(6, 22, 24, 2, "E"), (30, 10, 2, 14, "N"), (36, 26, 20, 2, "E")],
    piezas=[("roca_g", 12, 8), ("remolino", 20, 14), ("roca_p", 40, 12), ("roca_g", 48, 18),
            ("remolino", 8, 30), ("roca_p", 24, 30), ("roca_g", 52, 6), ("remolino", 42, 32)])
