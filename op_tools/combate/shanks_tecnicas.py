#!/usr/bin/env python3
"""Las 21 técnicas de SHANKS: una cada 5 niveles del 1 al 100, con los nombres de la
lámina del usuario (op_tools/sprites/referencias/shanks_combate_formas.webp, "Lista
completa de movimientos"; las animaciones, de shanks_ataques.webp y shanks_vfx.webp).

Escribe:
  - las entradas de src/data/moves_info.h de los huecos que se reutilizan (TECNICAS),
  - el aprendizaje por nivel sOP_ShanksLevelUpLearnset (src/data/pokemon/level_up_learnsets/onepiece.h),
  - src/data/op_mensajes_movimientos.h con los mensajes largos de LUFFY y de SHANKS
    ("¡SHANKS usó\\nHaki del Conquistador!").
Las animaciones (gBattleAnimMove_OP_*) están en op_tools/combate/anims.py.
Se puede volver a ejecutar.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
MOVES = os.path.join(RAIZ, "src/data/moves_info.h")
LEARN = os.path.join(RAIZ, "src/data/pokemon/level_up_learnsets/onepiece.h")
MENSAJES = os.path.join(RAIZ, "src/data/op_mensajes_movimientos.h")

ESPADA, HAKI, NORMAL, MAR = "TYPE_STEEL", "TYPE_PSYCHIC", "TYPE_NORMAL", "TYPE_WATER"
F, ES, E = "FISICO", "ESPECIAL", "ESTADO"

# nivel, hueco, nombre (máx. 16), verbo, tipo, clase, potencia, precisión, PP, prioridad,
# extra, animación, descripción (2 líneas)
#   extra: corte (es un tajo: lo potencia Espadachín), crit, flinch, defmenos (prob. de bajar la
#   Defensa), sube {stat: n} (estado, a sí mismo), baja {stat: n} (estado, al rival),
#   ambos (a los dos rivales), conservar (deja el efecto original del hueco: Mofa).
TECNICAS = [
    (1, "X_SCISSOR", "Corte", "usó", ESPADA, F, 40, 100, 35, 0, {"corte": 1},
     "OP_Corte", "Un corte limpio con el\nsable."),
    (5, "NIGHT_SLASH", "Tajo", "usó", ESPADA, F, 55, 100, 25, 0, {"corte": 1, "crit": 1},
     "OP_Tajo", "Tajo rápido en diagonal.\nSuele dar en un punto débil."),
    (10, "LEAF_BLADE", "Espadazo", "usó", ESPADA, F, 70, 100, 20, 0, {"corte": 1},
     "OP_Espadazo", "Golpe con todo el peso del\nsable."),
    (15, "TICKLE", "Desarme", "usó", NORMAL, E, 0, 100, 20, 0, {"baja": {"attack": 2}},
     "OP_Desarme", "Le quita el arma de un\ngolpe. Baja mucho su Ataque."),
    (20, "ROCK_POLISH", "Agilidad", "usó", NORMAL, E, 0, 0, 30, 0, {"sube": {"speed": 2}},
     "OP_Agilidad", "Se mueve sin hacer ruido.\nSube mucho su Velocidad."),
    (25, "SMART_STRIKE", "Golpe Preciso", "usó", ESPADA, F, 70, 0, 15, 0, {"corte": 1},
     "OP_GolpePreciso", "Estocada que va justo al\nhueco. Nunca falla."),
    (30, "TAUNT", "Provocación", "usó", NORMAL, E, 0, 100, 20, 0, {"conservar": 1},
     "OP_Provocacion", "Se ríe del rival, que solo\npiensa en atacarle."),
    (35, "NOBLE_ROAR", "Intimidar", "usó", HAKI, E, 0, 100, 30, 0, {"baja": {"attack": 1, "spAtk": 1}},
     "OP_Intimidar", "Una mirada que hiela. Baja\nel Ataque y el At. Esp."),
    (40, "ACCELEROCK", "Embestida", "usó", NORMAL, F, 60, 100, 20, 1, {},
     "OP_Embestida", "Carga de hombro antes de que\nel rival se mueva."),
    (45, "SHADOW_CLAW", "Amago", "usó", ESPADA, F, 60, 100, 10, 2, {"corte": 1},
     "OP_Amago", "Finta un corte y da el otro.\nAtaca primero."),
    (50, "HONE_CLAWS", "Haki Observación", "activó", HAKI, E, 0, 0, 15, 0, {"sube": {"accuracy": 1, "evasion": 1}},
     "OP_HakiObservacion", "Lee los movimientos. Sube\nsu Precisión y su Evasión."),
    (55, "ACID_ARMOR", "Haki Armadura", "activó", HAKI, E, 0, 0, 15, 0, {"sube": {"defense": 2, "attack": 1}},
     "OP_HakiArmadura", "Se endurece de Haki. Sube\nmucho Def. y algo el Ataque."),
    (60, "SACRED_SWORD", "Corte Rojo", "usó", ESPADA, F, 90, 100, 15, 0, {"corte": 1},
     "OP_CorteRojo", "Un tajo rojo que deja una\nestela en el aire."),
    (65, "PSYCHO_CUT", "Tajo de Presión", "usó", HAKI, F, 90, 100, 15, 0, {"corte": 1, "crit": 1},
     "OP_TajoPresion", "Corta con la presión del\nHaki. Suele dar en el blanco."),
    (70, "BARRIER", "Haki de Emisión", "activó", HAKI, E, 0, 0, 10, 0, {"sube": {"attack": 1, "spAtk": 1, "speed": 1}},
     "OP_HakiEmision", "Suelta el Haki fuera. Sube\nAtaque, At. Esp. y Vel."),
    (75, "SPIRIT_BREAK", "Ruptura Interna", "usó", HAKI, F, 100, 95, 10, 0, {"defmenos": 30},
     "OP_RupturaInterna", "Rompe por dentro sin tocar.\nPuede bajar la Defensa."),
    (80, "AURA_SPHERE", "Onda de Haki", "lanzó", HAKI, ES, 100, 100, 10, 0, {"flinch": 20},
     "OP_OndaHaki", "Onda de Haki que recorre el\ncampo. Puede amedrentar."),
    (85, "KOWTOW_CLEAVE", "Kamusari", "usó", ESPADA, F, 120, 90, 5, 0, {"corte": 1, "crit": 1},
     "OP_Kamusari", "Tajo envuelto en rayos de\nHaki que parte el cielo."),
    (90, "EXTRASENSORY", "Haki del Rey", "liberó", HAKI, ES, 110, 100, 5, 0, {"flinch": 30, "ambos": 1},
     "OP_HakiConquistador", "La voluntad del rey: tumba\na los rivales. Amedrenta."),
    (95, "ORIGIN_PULSE", "Red Force", "llamó al", MAR, ES, 130, 90, 5, 0, {},
     "OP_RedForce", "Su barco embiste entre las\nolas contra el rival."),
    (100, "ATTACK_ORDER", "Fin del Combate", "usó", ESPADA, F, 150, 100, 1, 0, {"corte": 1, "crit": 1},
     "OP_FinCombate", "El último tajo. Acaba con\ncualquier pelea."),
]
# nombre largo del mensaje cuando el del menú se acorta
LARGO = {"HONE_CLAWS": "Haki de Observación", "ACID_ARMOR": "Haki de Armadura",
         "EXTRASENSORY": "Haki del Conquistador", "ORIGIN_PULSE": "Red Force"}


def entrada(t):
    nivel, hueco, nombre, verbo, tipo, clase, pot, prec, pp, prio, ex, anim, desc = t
    assert len(nombre) <= 16, nombre
    l1, l2 = desc.split("\n")
    o = ["    [MOVE_%s] =" % hueco, "    {",
         '        .name = COMPOUND_STRING("%s"),' % nombre,
         "        .description = COMPOUND_STRING(",
         '            "%s\\n"' % l1, '            "%s"),' % l2]
    if ex.get("conservar"):
        o.append("        .effect = EFFECT_TAUNT,")
    elif clase == E:
        o.append("        .effect = EFFECT_STAT_CHANGE,")
    else:
        o.append("        .effect = EFFECT_HIT,")
    if clase == E:
        objetivo = "TARGET_USER" if "sube" in ex else "TARGET_SELECTED"
    else:
        objetivo = "TARGET_BOTH" if ex.get("ambos") else "TARGET_SELECTED"
    cat = {F: "DAMAGE_CATEGORY_PHYSICAL", ES: "DAMAGE_CATEGORY_SPECIAL", E: "DAMAGE_CATEGORY_STATUS"}[clase]
    o += ["        .power = %d," % pot, "        .type = %s," % tipo, "        .accuracy = %d," % prec,
          "        .pp = %d," % pp, "        .target = %s," % objetivo,
          "        .priority = %d," % prio, "        .category = %s," % cat]
    if clase == F:
        o.append("        .makesContact = TRUE,")
    if ex.get("corte"):
        o.append("        .slicingMove = TRUE,")
    if clase == E and "sube" in ex:
        o += ["        .snatchAffected = TRUE,", "        .ignoresProtect = TRUE,", "        .mirrorMoveBanned = TRUE,"]
    if ex.get("crit"):
        o.append("        .criticalHitStage = %d," % ex["crit"])
    efs = []
    if "flinch" in ex:
        efs.append(".moveEffect = MOVE_EFFECT_FLINCH,\n            .chance = %d," % ex["flinch"])
    if "defmenos" in ex:
        efs.append(".moveEffect = MOVE_EFFECT_STAT_MINUS,\n            .defense = 1,\n            .chance = %d," % ex["defmenos"])
    if "sube" in ex:
        efs.append(".moveEffect = STAT_CHANGE_EFFECT_PLUS,\n" + "\n".join("            .%s = %d," % kv for kv in ex["sube"].items()))
    if "baja" in ex:
        efs.append(".moveEffect = STAT_CHANGE_EFFECT_MINUS,\n" + "\n".join("            .%s = %d," % kv for kv in ex["baja"].items()))
    if efs:
        o.append("        .additionalEffects = ADDITIONAL_EFFECTS({\n            " + efs[0] + "\n        }),")
    o += ["        .contestEffect = CONTEST_EFFECT_HIGHLY_APPEALING,",
          "        .contestCategory = CONTEST_CATEGORY_COOL,",
          "        .contestComboStarterId = 0,",
          "        .contestComboMoves = {0},",
          "        .battleAnimScript = gBattleAnimMove_%s," % anim,
          "    },", ""]
    return "\n".join(o) + "\n"


def escribir_mensajes():
    """Mensaje largo de combate de las técnicas de LUFFY y de SHANKS."""
    import luffy_tecnicas as LT
    m = ["// ONE PIECE: generado por op_tools/combate/shanks_tecnicas.py (y luffy_tecnicas.py)",
         "// Mensaje de combate de las técnicas de LUFFY, SHANKS y su tripulación con su nombre completo.",
         "static const u8 *OP_MensajeUsoMovimiento(u32 move)", "{", "    switch (move)", "    {"]
    for tec in LT.TECNICAS:
        m.append('    case MOVE_%s: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} %s\\n%s!");' % (tec[1], tec[4], tec[3]))
    for tec in TECNICAS:
        m.append('    case MOVE_%s: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} %s\\n%s!");' % (
            tec[1], tec[3], LARGO.get(tec[1], tec[2])))
    import tripulacion_tecnicas as TT                 # LUCKY ROUX, BENN, YASOPP, BONK PUNCH y MONSTER
    for tec in TT.TODAS:
        m.append('    case MOVE_%s: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} %s!");' % (tec[1], TT.mensaje(tec)))
    m += ["    default: return NULL;", "    }", "}", ""]
    open(MENSAJES, "w").write("\n".join(m))


def main():
    t = open(MOVES).read()
    for tec in TECNICAS:
        hueco = tec[1]
        i = t.index("    [MOVE_%s] =\n    {\n" % hueco)
        j = t.index("\n    },\n", i) + len("\n    },\n")
        while t[j] == "\n":
            j += 1
        com = "    // ONE PIECE: técnica de SHANKS (Nv. %d)\n" % tec[0]
        k = t.rfind("\n", 0, i - 1) + 1
        if t[k:i].startswith("    // ONE PIECE: técnica de SHANKS"):
            i = k
        t = t[:i] + com + entrada(tec) + "\n" + t[j:]
    open(MOVES, "w").write(t)

    l = open(LEARN).read()
    cab = "static const struct LevelUpMove sOP_ShanksLevelUpLearnset[] = {"
    cuerpo = cab + "\n"
    for tec in TECNICAS:
        cuerpo += "    LEVEL_UP_MOVE(%3d, MOVE_%s),%s// %s\n" % (tec[0], tec[1], " " * max(1, 22 - len(tec[1])), LARGO.get(tec[1], tec[2]))
    cuerpo += "    LEVEL_UP_END\n};\n"
    if cab in l:
        i = l.index(cab)
        j = l.index("};\n", i) + 3
        l = l[:i] + cuerpo + l[j:]
    else:
        l = l.rstrip("\n") + "\n\n// ONE PIECE: SHANKS (op_tools/combate/shanks_tecnicas.py)\n" + cuerpo
    open(LEARN, "w").write(l)
    escribir_mensajes()
    print("SHANKS: %d técnicas" % len(TECNICAS))


if __name__ == "__main__":
    main()
