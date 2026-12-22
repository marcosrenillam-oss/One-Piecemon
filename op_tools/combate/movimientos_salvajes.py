#!/usr/bin/env python3
"""Nombres, descripciones y animaciones de los ataques de los enemigos de la ronda 4
(perro, gaviota y pirata borracho) en src/data/moves_info.h.

Idempotente: reescribe .name y .description y, si se indica, .battleAnimScript.
Uso: python3 op_tools/combate/movimientos_salvajes.py
"""
import os
import re

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
RUTA = os.path.join(RAIZ, "src/data/moves_info.h")

# movimiento: (nombre, [descripción en 2 líneas], guion propio o None)
ATAQUES = {
    "QUICK_ATTACK": ("Embestida", ["Se lanza a por el rival", "antes que nadie."], None),
    "GROWL": ("Ladrido", ["Ladra con rabia y baja", "el ATAQUE del rival."], None),
    "HYPER_FANG": ("Colmillazo", ["Hinca los colmillos.", "Puede amedrentar."], None),
    "PECK": ("Picotazo", ["Le da un picotazo", "con el pico afilado."], None),
    "SUPERSONIC": ("Graznido", ["Un graznido que", "aturde al rival."], None),
    "PAY_DAY": ("Periodicazo", ["Tira el periódico a la", "cara. Caen unos berries."],
                "gBattleAnimMove_OP_Periodicazo"),
    "POUND": ("Botellazo", ["Rompe la botella de ron", "en la cabeza del rival."],
              "gBattleAnimMove_OP_Botellazo"),
    "HOWL": ("Trago de ron", ["Echa un trago de ron", "y sube su ATAQUE."],
             "gBattleAnimMove_OP_TragoRon"),
    "DIZZY_PUNCH": ("Puño ebrio", ["Puñetazo a lo loco.", "Puede confundir."], None),
}


def main():
    s = open(RUTA, encoding="utf-8").read()
    for mov, (nombre, desc, guion) in ATAQUES.items():
        ini = s.index("    [MOVE_%s] =\n" % mov)
        fin = s.index("\n    },\n", ini)
        bloque = s[ini:fin]
        bloque = re.sub(r'\.name = COMPOUND_STRING\("[^"]*"\)',
                        '.name = COMPOUND_STRING("%s")' % nombre, bloque, count=1)
        # descripciones con variantes por generación: se dejan en una sola
        bloque = re.sub(r'\.description = COMPOUND_STRING\(\s*#if[^\n]*\n(?:.*\n)*?\s*#endif\n',
                        '.description = COMPOUND_STRING("x"),\n', bloque, count=1)
        nueva = '.description = COMPOUND_STRING(\n            "%s\\n"\n            "%s")' % tuple(desc)
        bloque = re.sub(r'\.description = COMPOUND_STRING\((?:\s*"[^"]*")+\)',
                        lambda m: nueva, bloque, count=1)
        if guion:
            bloque = re.sub(r"\.battleAnimScript = \w+", ".battleAnimScript = " + guion, bloque, count=1)
        s = s[:ini] + bloque + s[fin:]
    open(RUTA, "w", encoding="utf-8").write(s)
    print("Ataques de los enemigos:", ", ".join(v[0] for v in ATAQUES.values()))


if __name__ == "__main__":
    main()
