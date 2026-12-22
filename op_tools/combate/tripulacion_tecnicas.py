#!/usr/bin/env python3
"""Las 21 técnicas de LUCKY ROUX y las 21 de BENN BECKMAN: una cada 5 niveles del 1 al 100,
con los nombres de las láminas del usuario ("Lista completa de movimientos" de
op_tools/sprites/referencias/lucky_roux_completo.webp y benn_completo.webp).

Escribe, como shanks_tecnicas.py:
  - las entradas de src/data/moves_info.h de los huecos que se reutilizan,
  - sOP_LuckyRouxLevelUpLearnset y sOP_BennLevelUpLearnset
    (src/data/pokemon/level_up_learnsets/onepiece.h),
  - src/data/op_mensajes_movimientos.h (todos los mensajes largos, con los de Luffy y Shanks).
Las animaciones (gBattleAnimMove_OP_Lk* / OP_Bn*) están en op_tools/combate/anims.py.
Se puede volver a ejecutar.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shanks_tecnicas as ST

FUEGO, HAKI, NORMAL = "TYPE_FIRE", "TYPE_PSYCHIC", "TYPE_NORMAL"
F, ES, E = ST.F, ST.ES, ST.E

# como en shanks_tecnicas.py; extras nuevos:
#   lejos (un tiro: no hay contacto), cura N (recupera 1/N de los PS), proteger (se protege ese
#   turno), efecto "EFFECT_X" (el efecto tal cual: Mofa, Fijar blanco), menos {stat: n} + prob
#   (al dañar puede bajar esa característica del rival).
LUCKY = [
    (1, "SNIPE_SHOT", "Disparo Pistola", "usó", FUEGO, F, 40, 100, 35, 0, {"lejos": 1},
     "OP_LkDisparo", "Un tiro con su pistola. Lo\nprimero que aprende."),
    (5, "BOLT_BEAK", "Placaje", "usó", NORMAL, F, 45, 100, 35, 0, {},
     "OP_LkPlacaje", "Se lanza con todo su peso\ncontra el rival."),
    (10, "FISHIOUS_REND", "Embestida", "usó", NORMAL, F, 60, 100, 20, 1, {},
     "OP_LkEmbestida", "Carga como un barril antes\nde que el rival se mueva."),
    (15, "PYRO_BALL", "Disparo Disperso", "usó", FUEGO, F, 55, 90, 20, 0, {"lejos": 1, "ambos": 1},
     "OP_LkDisperso", "Tiros en abanico que dan a\nlos dos rivales."),
    (20, "TAR_SHOT", "Intimidación", "usó", NORMAL, E, 0, 100, 30, 0, {"baja": {"attack": 1}},
     "OP_LkIntimidacion", "Su tamaño asusta al rival.\nLe baja el Ataque."),
    (25, "BREAKING_SWIPE", "Golpe de Cuerpo", "usó", NORMAL, F, 85, 100, 15, 0, {"flinch": 30},
     "OP_LkGolpeCuerpo", "Cae encima con su peso.\nPuede amedrentar."),
    (30, "LIFE_DEW", "Recuperación", "usó", NORMAL, E, 0, 0, 10, 0, {"cura": 2},
     "OP_LkRecuperacion", "Se come un buen trozo de\ncarne. Recupera PS."),
    (35, "DECORATE", "Apoyo", "dio", NORMAL, E, 0, 0, 20, 0, {"sube": {"defense": 1, "spDef": 1}},
     "OP_LkApoyo", "Cubre a la tripulación. Sube\nsu Defensa y su Def. Esp."),
    (40, "OVERDRIVE", "Cañonazo Cercano", "usó", FUEGO, F, 90, 100, 10, 0, {"lejos": 1},
     "OP_LkCanonazo", "Dispara a bocajarro con\ntodo el cañón."),
    (45, "DRUM_BEATING", "Disparo Preciso", "usó", FUEGO, F, 75, 0, 15, 0, {"lejos": 1, "crit": 1},
     "OP_LkPreciso", "Apunta con calma. Nunca\nfalla y busca el punto débil."),
    (50, "SKITTER_SMACK", "Ráfaga de Tiros", "usó", FUEGO, F, 90, 95, 10, 0, {"lejos": 1},
     "OP_LkRafaga", "Vacía el cargador sobre el\nrival en un instante."),
    (55, "NO_RETREAT", "Refuerzo", "usó", NORMAL, E, 0, 0, 20, 0, {"sube": {"attack": 1, "defense": 1}},
     "OP_LkRefuerzo", "Saca músculo. Sube su\nAtaque y su Defensa."),
    (60, "JUNGLE_HEALING", "Comida Rápida", "usó", NORMAL, E, 0, 0, 10, 1, {"cura": 3},
     "OP_LkComida", "Engulle algo antes que\nnadie. Recupera PS."),
    (65, "TEATIME", "Provocación", "usó", NORMAL, E, 0, 100, 20, 0, {"efecto": "EFFECT_TAUNT"},
     "OP_LkProvocacion", "Se ríe del rival, que solo\npiensa en atacarle."),
    (70, "SCORCHING_SANDS", "Disparo Cargado", "usó", FUEGO, F, 110, 90, 10, 0, {"lejos": 1},
     "OP_LkCargado", "Carga el arma hasta arriba\ny suelta un tiro enorme."),
    (75, "LASH_OUT", "Tiro Implacable", "usó", FUEGO, F, 100, 100, 10, 0, {"lejos": 1, "defmenos": 30},
     "OP_LkImplacable", "Tiros sin parar. Puede\nbajar la Defensa."),
    (80, "FIERY_WRATH", "Fuego Cobertura", "abrió", FUEGO, F, 95, 100, 10, 0, {"lejos": 1, "ambos": 1, "flinch": 20},
     "OP_LkCobertura", "Fuego de cobertura contra\nlos dos rivales."),
    (85, "MAGIC_POWDER", "Defensa Grupal", "usó", NORMAL, E, 0, 0, 10, 4, {"proteger": 1},
     "OP_LkDefensa", "Se pone delante y lo para\ntodo ese turno."),
    (90, "COACHING", "Precisión Total", "usó", NORMAL, E, 0, 0, 15, 0, {"sube": {"accuracy": 2, "attack": 1}},
     "OP_LkPrecision", "Afina la puntería. Sube\nmucho Precisión y el Ataque."),
    (95, "STUFF_CHEEKS", "Carne Gigante", "se comió una", NORMAL, E, 0, 0, 5, 0, {"cura": 1},
     "OP_LkCarne", "Una pata de carne enorme.\nRecupera todos sus PS."),
    (100, "BURNING_JEALOUSY", "Comandante", "usó", FUEGO, F, 150, 100, 5, 0, {"lejos": 1, "crit": 1},
     "OP_LkComandante", "Toda la artillería a la vez.\nNo deja nada en pie."),
]
BENN = [
    (1, "TRAILBLAZE", "Disparo", "usó", FUEGO, F, 40, 100, 35, 0, {"lejos": 1},
     "OP_BnDisparo", "Un tiro seco con la\nescopeta."),
    (5, "TAKE_HEART", "Apuntar", "empezó a", NORMAL, E, 0, 0, 20, 0, {"efecto": "EFFECT_LOCK_ON"},
     "OP_BnApuntar", "Fija el blanco. El próximo\nataque no fallará."),
    (10, "ICE_SPINNER", "Tiro Rápido", "usó", FUEGO, F, 40, 100, 30, 1, {"lejos": 1},
     "OP_BnRapido", "Desenfunda y dispara antes\nque nadie."),
    (15, "AQUA_CUTTER", "Corte de Tiro", "usó", FUEGO, F, 60, 100, 25, 0, {"lejos": 1, "crit": 1},
     "OP_BnCorteTiro", "Una bala que corta el aire.\nSuele dar en el punto débil."),
    (20, "CHILLING_WATER", "Intimidación", "usó", HAKI, E, 0, 100, 30, 0, {"baja": {"attack": 1}},
     "OP_BnIntimidacion", "Una mirada fría. Baja el\nAtaque del rival."),
    (25, "PSYBLADE", "Disparo Preciso", "usó", FUEGO, F, 75, 0, 15, 0, {"lejos": 1, "crit": 1},
     "OP_BnPreciso", "Un tiro que nunca falla y\nbusca el punto débil."),
    (30, "ESPER_WING", "Supresión", "usó", FUEGO, F, 70, 100, 15, 0, {"lejos": 1, "menos": ({"speed": 1}, 50)},
     "OP_BnSupresion", "Fuego de supresión. Puede\nbajar la Velocidad."),
    (35, "TRIPLE_ARROWS", "Haki Observación", "activó", HAKI, E, 0, 0, 15, 0, {"sube": {"accuracy": 1, "evasion": 1}},
     "OP_BnObservacion", "Lee al rival. Sube su\nPrecisión y su Evasión."),
    (40, "POUNCE", "Doble Disparo", "usó", FUEGO, F, 80, 90, 15, 0, {"lejos": 1},
     "OP_BnDoble", "Dos tiros seguidos al mismo\npunto."),
    (45, "MATCHA_GOTCHA", "Marcado", "usó", HAKI, E, 0, 100, 20, 0, {"baja": {"evasion": 2}},
     "OP_BnMarcado", "Marca al rival con su Haki.\nBaja mucho su Evasión."),
    (50, "ARMOR_CANNON", "Disparo Cargado", "usó", FUEGO, F, 100, 90, 10, 0, {"lejos": 1},
     "OP_BnCargado", "Carga el disparo de Haki y\nlo suelta de golpe."),
    (55, "THUNDERCLAP", "Contraataque", "usó", HAKI, F, 85, 100, 10, 0, {"flinch": 20},
     "OP_BnContra", "Para el golpe y devuelve la\njugada. Puede amedrentar."),
    (60, "HARD_PRESS", "Precisión Total", "usó", NORMAL, E, 0, 0, 15, 0, {"sube": {"accuracy": 2, "attack": 1}},
     "OP_BnPrecision", "Afina la puntería. Sube\nmucho Precisión y el Ataque."),
    (65, "TEMPER_FLARE", "Ráfaga de Haki", "desató una", HAKI, ES, 95, 100, 10, 0, {"flinch": 20},
     "OP_BnRafagaHaki", "Haki que estalla alrededor.\nPuede amedrentar."),
    (70, "SUPERCELL_SLAM", "Haki del Rey", "liberó", HAKI, ES, 110, 100, 5, 0, {"flinch": 30, "ambos": 1},
     "OP_BnConquistador", "La voluntad del rey: tumba\na los rivales. Amedrenta."),
    (75, "PSYCHIC_NOISE", "Tiro Implacable", "ejecutó", FUEGO, F, 100, 100, 10, 0, {"lejos": 1, "defmenos": 30},
     "OP_BnImplacable", "Tiros sin parar. Puede\nbajar la Defensa."),
    (80, "ALLURING_VOICE", "Tiro Lejano", "usó", FUEGO, F, 110, 95, 10, 0, {"lejos": 1, "crit": 1},
     "OP_BnLejano", "Desde muy lejos y sin\nfallar el punto débil."),
    (85, "DIRE_CLAW", "Presión Continua", "ejerció", HAKI, E, 0, 100, 10, 0, {"baja": {"attack": 1, "spAtk": 1, "speed": 1}},
     "OP_BnPresion", "Su Haki aplasta al rival.\nBaja Ataque, At. Esp. y Vel."),
    (90, "GRAV_APPLE", "Estratega", "pensó como un", NORMAL, E, 0, 0, 10, 0, {"sube": {"attack": 1, "defense": 1, "speed": 1}},
     "OP_BnEstratega", "Planea cada paso. Sube\nAtaque, Defensa y Vel."),
    (95, "APPLE_ACID", "Interrupción", "usó", HAKI, F, 80, 100, 10, 1, {"lejos": 1},
     "OP_BnInterrupcion", "Corta el ataque del rival\nantes de que empiece."),
    (100, "STRANGE_STEAM", "Dominio del Haki", "mostró su", HAKI, ES, 150, 100, 5, 0, {"flinch": 20},
     "OP_BnDominio", "Todo su Haki de golpe. El\nrival no puede ni moverse."),
]
LARGO = {"SNIPE_SHOT": "Disparo de Pistola", "MAGIC_POWDER": "Defensa de la Tripulación",
         "FIERY_WRATH": "Fuego de Cobertura",
         "TRIPLE_ARROWS": "Haki de Observación", "SUPERCELL_SLAM": "Haki del Conquistador",
         "ALLURING_VOICE": "Tiro de Larga Distancia", "DIRE_CLAW": "Presión Constante",
         "TAKE_HEART": "apuntar", "GRAV_APPLE": "estratega", "STUFF_CHEEKS": "Carne Gigante"}
PERSONAJES = [("LUCKY ROUX", "sOP_LuckyRouxLevelUpLearnset", LUCKY), ("BENN BECKMAN", "sOP_BennLevelUpLearnset", BENN)]


def entrada(t):
    nivel, hueco, nombre, verbo, tipo, clase, pot, prec, pp, prio, ex, anim, desc = t
    if not ({"lejos", "cura", "proteger", "efecto", "menos"} & set(ex)):
        return ST.entrada(t)
    if "efecto" in ex:                                   # Mofa, Fijar blanco: el efecto tal cual
        ex2 = dict(ex)
        del ex2["efecto"]
        e = ST.entrada((nivel, hueco, nombre, verbo, tipo, clase, pot, prec, pp, prio, ex2, anim, desc))
        return e.replace("        .effect = EFFECT_STAT_CHANGE,", "        .effect = %s," % ex["efecto"])
    if "lejos" in ex and not ({"menos"} & set(ex)):
        ex2 = {k: v for k, v in ex.items() if k != "lejos"}
        e = ST.entrada((nivel, hueco, nombre, verbo, tipo, clase, pot, prec, pp, prio, ex2, anim, desc))
        return e.replace("        .makesContact = TRUE,\n", "")
    if "menos" in ex:
        stats, prob = ex["menos"]
        ex2 = {k: v for k, v in ex.items() if k not in ("menos", "lejos")}
        e = ST.entrada((nivel, hueco, nombre, verbo, tipo, clase, pot, prec, pp, prio, ex2, anim, desc))
        if "lejos" in ex:
            e = e.replace("        .makesContact = TRUE,\n", "")
        efecto = ("        .additionalEffects = ADDITIONAL_EFFECTS({\n            .moveEffect = MOVE_EFFECT_STAT_MINUS,\n"
                  + "".join("            .%s = %d,\n" % kv for kv in stats.items())
                  + "            .chance = %d,\n        }),\n" % prob)
        return e.replace("        .contestEffect", efecto + "        .contestEffect", 1)
    # cura y proteger: estado sobre sí mismo
    l1, l2 = desc.split("\n")
    o = ["    [MOVE_%s] =" % hueco, "    {",
         '        .name = COMPOUND_STRING("%s"),' % nombre,
         "        .description = COMPOUND_STRING(",
         '            "%s\\n"' % l1, '            "%s"),' % l2]
    if "cura" in ex:
        o += ["        .effect = EFFECT_RESTORE_HP,"]
    else:
        o += ["        .effect = EFFECT_PROTECT,"]
    o += ["        .power = 0,", "        .type = %s," % tipo, "        .accuracy = 0,", "        .pp = %d," % pp,
          "        .target = TARGET_USER,", "        .priority = %d," % prio,
          "        .category = DAMAGE_CATEGORY_STATUS,"]
    if "cura" in ex:
        o += ["        .ignoresProtect = TRUE,", "        .mirrorMoveBanned = TRUE,", "        .healingMove = TRUE,",
              "        .snatchAffected = TRUE,",
              "        .additionalEffects = ADDITIONAL_EFFECTS({",
              "            .moveEffect = MOVE_EFFECT_RESTORE_HP,",
              "            .argument.maxHpFraction = %d," % ex["cura"], "        }),"]
    else:
        o += ["        .argument = { .protectMethod = PROTECT_NORMAL },",
              "        .ignoresProtect = TRUE,", "        .mirrorMoveBanned = TRUE,", "        .metronomeBanned = TRUE,",
              "        .copycatBanned = TRUE,", "        .assistBanned = TRUE,",
              "        .additionalEffects = ADDITIONAL_EFFECTS({",
              "            .moveEffect = MOVE_EFFECT_PROTECT,", "        }),"]
    o += ["        .contestEffect = CONTEST_EFFECT_HIGHLY_APPEALING,",
          "        .contestCategory = CONTEST_CATEGORY_TOUGH,",
          "        .contestComboStarterId = 0,",
          "        .contestComboMoves = {0},",
          "        .battleAnimScript = gBattleAnimMove_%s," % anim,
          "    },", ""]
    return "\n".join(o) + "\n"


def mensaje(tec):
    """El mensaje de uso: '¡LUCKY ROUX usó\\nDisparo de Pistola!'."""
    return "%s\\n%s" % (tec[3], LARGO.get(tec[1], tec[2]))


def main():
    t = open(ST.MOVES).read()
    for quien, _, lista in PERSONAJES:
        for tec in lista:
            assert len(tec[2]) <= 16, tec[2]
            hueco = tec[1]
            i = t.index("    [MOVE_%s] =\n    {\n" % hueco)
            j = t.index("\n    },\n", i) + len("\n    },\n")
            while t[j] == "\n":
                j += 1
            com = "    // ONE PIECE: técnica de %s (Nv. %d)\n" % (quien, tec[0])
            k = t.rfind("\n", 0, i - 1) + 1
            if t[k:i].startswith("    // ONE PIECE: técnica de"):
                i = k
            t = t[:i] + com + entrada(tec) + "\n" + t[j:]
    open(ST.MOVES, "w").write(t)

    l = open(ST.LEARN).read()
    for quien, simb, lista in PERSONAJES:
        cab = "static const struct LevelUpMove %s[] = {" % simb
        cuerpo = cab + "\n"
        for tec in lista:
            cuerpo += "    LEVEL_UP_MOVE(%3d, MOVE_%s),%s// %s\n" % (
                tec[0], tec[1], " " * max(1, 22 - len(tec[1])), LARGO.get(tec[1], tec[2]))
        cuerpo += "    LEVEL_UP_END\n};\n"
        if cab in l:
            i = l.index(cab)
            j = l.index("};\n", i) + 3
            l = l[:i] + cuerpo + l[j:]
        else:
            l = l.rstrip("\n") + "\n\n// ONE PIECE: %s (op_tools/combate/tripulacion_tecnicas.py)\n" % quien + cuerpo
    open(ST.LEARN, "w").write(l)
    ST.escribir_mensajes()
    print("LUCKY ROUX y BENN: %d técnicas" % (len(LUCKY) + len(BENN)))


if __name__ == "__main__":
    main()
