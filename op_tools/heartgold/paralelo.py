"""Reparte entre los núcleos un trabajo que es igual para muchas piezas sueltas (muñecos, dibujos de
combate, escenas). Cada pieza escribe solo lo suyo; el resultado es el mismo que de una en una."""
import multiprocessing
import os

_f = None


def _una(x):
    return _f(x)


def mapa(f, cosas, trozo=4):
    """[f(x) for x in cosas], a la vez y en el mismo orden."""
    global _f
    cosas = list(cosas)
    _f = f                                   # con fork lo heredan los hijos: f puede ser una función local
    with multiprocessing.get_context("fork").Pool(max(1, len(os.sched_getaffinity(0)))) as p:
        return p.map(_una, cosas, trozo)
