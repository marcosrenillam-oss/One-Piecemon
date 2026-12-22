#!/usr/bin/env python3
"""Las 21 técnicas de LUFFY: una cada 5 niveles del 1 al 100, todas de ataque (láminas del
usuario). Las Gears no son técnicas: son las evoluciones de LUFFY (Nv. 45, 65, 75 y 85, como en la lámina del mapa).

Escribe:
  - las entradas de src/data/moves_info.h de los huecos que se reutilizan (TECNICAS),
  - el aprendizaje por nivel sOP_LuffyLevelUpLearnset (src/data/pokemon/level_up_learnsets/onepiece.h),
  - src/data/op_mensajes_movimientos.h: el mensaje largo de combate
    ("¡LUFFY usó\\nGoma-Goma no Pistol!", "¡LUFFY activó\\nGear Second!").
Las animaciones (gBattleAnimMove_OP_*) están en op_tools/combate/anims.py.
Se puede volver a ejecutar.
"""
import os, re

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
MOVES = os.path.join(RAIZ, "src/data/moves_info.h")
LEARN = os.path.join(RAIZ, "src/data/pokemon/level_up_learnsets/onepiece.h")
MENSAJES = os.path.join(RAIZ, "src/data/op_mensajes_movimientos.h")

LUCHA, FRUTA = "TYPE_FIGHTING", "TYPE_FAIRY"   # Lucha y Fruta del Diablo
F, E = "FISICO", "ESTADO"

# nivel, hueco, nombre del menú (máx. 16), nombre largo del mensaje, verbo, tipo, clase,
# potencia, precisión, PP, prioridad, extra, animación, descripción (2 líneas)
TECNICAS = [
    (1, "MACH_PUNCH", "Goma Pistol", "Goma-Goma no Pistol", "usó", LUCHA, F, 40, 100, 30, 1, {},
     "OP_PistolaGoma", "Estira el brazo y golpea\nantes que nadie."),
    (5, "COMET_PUNCH", "Goma Gatling", "Goma-Goma no Gatling", "usó", LUCHA, F, 18, 100, 20, 0, {"multi": True},
     "OP_MetralletaGoma", "Una lluvia de puñetazos:\ngolpea de 2 a 5 veces."),
    (10, "MEGA_PUNCH", "Goma Bazooka", "Goma-Goma no Bazooka", "usó", LUCHA, F, 85, 90, 15, 0, {},
     "OP_BazookaGoma", "Salta hacia atrás y empuja\ncon las dos palmas."),
    (15, "LOW_KICK", "Goma Whip", "Goma-Goma no Whip", "usó", FRUTA, F, 65, 100, 20, 0, {"flinch": 20},
     "OP_LatigoGoma", "Barre al rival con la pierna\nestirada. Puede amedrentar."),
    (20, "DOUBLE_IRON_BASH", "Goma Cannon", "Goma-Goma no Cannon", "usó", LUCHA, F, 90, 90, 15, 0, {},
     "OP_CanonGoma", "Retuerce los dos brazos y\nlos suelta de golpe."),
    (25, "STOMPING_TANTRUM", "Goma Stamp", "Goma-Goma no Stamp", "usó", FRUTA, F, 75, 100, 15, 0, {"flinch": 30},
     "OP_StampGoma", "Pisotón elástico con la\nsuela. Puede amedrentar."),
    (30, "AXE_KICK", "Goma Hammer", "Goma-Goma no Hammer", "usó", LUCHA, F, 85, 95, 15, 0, {},
     "OP_HammerGoma", "Junta los puños en alto y\nlos deja caer de golpe."),
    (35, "JET_PUNCH", "Goma Rocket", "Goma-Goma no Rocket", "usó", FRUTA, F, 80, 95, 15, 0, {"crit": 1},
     "OP_RocketGoma", "Se lanza como un cohete.\nSuele dar en un punto débil."),
    (40, "HEADBUTT", "Goma Bell", "Goma-Goma no Bell", "usó", FRUTA, F, 85, 100, 15, 0, {"confuse": 20},
     "OP_CampanaGoma", "Cabezazo como el badajo de\nuna campana. Puede confundir."),
    # Las Gears son evoluciones (Nv. 45, 65, 75 y 85), no técnicas
    (45, "BULLET_PUNCH", "Jet Pistol", "Goma-Goma no Jet Pistol", "usó", LUCHA, F, 75, 100, 15, 1, {},
     "OP_JetPistol", "Pistol a la velocidad del\nGear Second. Golpea primero."),
    (50, "ARM_THRUST", "Jet Gatling", "Goma-Goma no Jet Gatling", "usó", LUCHA, F, 25, 100, 10, 0, {"multi": True},
     "OP_JetGatling", "Ráfaga de puños ardiendo:\ngolpea de 2 a 5 veces."),
    (55, "SHIFT_GEAR", "Jet Bazooka", "Goma-Goma no Jet Bazooka", "usó", LUCHA, F, 95, 95, 10, 0, {},
     "OP_JetBazooka", "Las dos palmas a la\nvelocidad del Gear Second."),
    (60, "METEOR_MASH", "Jet Cannon", "Goma-Goma no Jet Cannon", "usó", LUCHA, F, 100, 90, 10, 0, {},
     "OP_JetCannon", "Golpe masivo con la máxima\npresión de la sangre."),

    (65, "HAMMER_ARM", "Gigant Pistol", "Goma-Goma no Gigant Pistol", "usó", LUCHA, F, 120, 85, 10, 0, {},
     "OP_GigantPistol", "Un puño gigante que lo\naplasta todo."),
    (70, "HEAVY_SLAM", "Gigant Stamp", "Goma-Goma no Gigant Stamp", "usó", FRUTA, F, 120, 85, 10, 0, {"flinch": 20},
     "OP_GigantStamp", "Pisotón de un pie gigante.\nPuede amedrentar."),
    (75, "COIL", "Gigant Axe", "Goma-Goma no Gigant Axe", "usó", FRUTA, F, 125, 85, 10, 0, {"flinch": 20},
     "OP_GigantAxe", "Hachazo descendente con una\npierna gigante."),
    (80, "BULK_UP", "Elephant Gun", "Goma-Goma no Elephant Gun", "usó", LUCHA, F, 130, 85, 5, 0, {},
     "OP_ElephantGun", "Un puño gigante cubierto\nde Haki negro."),
    (85, "GIGATON_HAMMER", "King Kong Gun", "Goma-Goma no King Kong Gun", "usó", LUCHA, F, 140, 90, 5, 0, {},
     "OP_KingKongGun", "Un puño de Haki del tamaño\nde una isla."),
    (90, "AUTOTOMIZE", "Leo Bazooka", "Goma-Goma no Leo Bazooka", "usó", LUCHA, F, 140, 90, 5, 0, {},
     "OP_LeoBazooka", "Las dos palmas con Haki,\ncomo la zarpa de un león."),

    (95, "DRAIN_PUNCH", "Dawn Rocket", "Goma-Goma no Dawn Rocket", "usó", FRUTA, F, 130, 90, 5, 0, {"crit": 1},
     "OP_DawnRocket", "Se lanza envuelto en fuego\ncontra el rival."),
    (100, "CLANGOROUS_SOUL", "Bajrang Gun", "Goma-Goma no Bajrang Gun", "usó", LUCHA, F, 150, 90, 1, 0, {},
     "OP_BajrangGun", "El golpe final: un puño\ncolosal envuelto en rayos."),
]


def entrada(t):
    nivel, hueco, nombre, largo, verbo, tipo, clase, pot, prec, pp, prio, ex, anim, desc = t
    assert len(nombre) <= 16, nombre
    l1, l2 = desc.split("\n")
    o = ["    [MOVE_%s] =" % hueco, "    {",
         '        .name = COMPOUND_STRING("%s"),' % nombre,
         "        .description = COMPOUND_STRING(",
         '            "%s\\n"' % l1, '            "%s"),' % l2]
    if clase == E:
        o.append("        .effect = %s," % ("EFFECT_CLANGOROUS_SOUL" if ex.get("soul") else "EFFECT_STAT_CHANGE"))
    else:
        o.append("        .effect = EFFECT_HIT,")
    o += ["        .power = %d," % pot, "        .type = %s," % tipo, "        .accuracy = %d," % prec,
          "        .pp = %d," % pp,
          "        .target = %s," % ("TARGET_USER" if clase == E else "TARGET_SELECTED"),
          "        .priority = %d," % prio,
          "        .category = %s," % ("DAMAGE_CATEGORY_STATUS" if clase == E else "DAMAGE_CATEGORY_PHYSICAL")]
    if clase == F:
        o.append("        .makesContact = TRUE,")
        if "Pistol" in nombre or "Gatling" in nombre or "Cannon" in nombre or "Gun" in nombre or "Hammer" in nombre:
            o.append("        .punchingMove = TRUE,")
    else:
        o += ["        .snatchAffected = TRUE,", "        .ignoresProtect = TRUE,", "        .mirrorMoveBanned = TRUE,"]
    if ex.get("multi"):
        o.append("        .multiHit = TRUE,")
    if ex.get("crit"):
        o.append("        .criticalHitStage = %d," % ex["crit"])
    efs = []
    if "flinch" in ex:
        efs.append(".moveEffect = MOVE_EFFECT_FLINCH,\n            .chance = %d," % ex["flinch"])
    if "confuse" in ex:
        efs.append(".moveEffect = MOVE_EFFECT_CONFUSION,\n            .chance = %d," % ex["confuse"])
    if "stats" in ex:
        efs.append(".moveEffect = STAT_CHANGE_EFFECT_PLUS,\n" + "\n".join("            .%s = %d," % kv for kv in ex["stats"].items()))
    if ex.get("soul"):
        efs.append(".moveEffect = STAT_CHANGE_EFFECT_PLUS,\n            .attack = 1,\n            .defense = 1,\n"
                   "            .spAtk = 1,\n            .spDef = 1,\n            .speed = 1,")
    if efs:
        o.append("        .additionalEffects = ADDITIONAL_EFFECTS({\n            " + efs[0] + "\n        }),")
    o += ["        .contestEffect = CONTEST_EFFECT_HIGHLY_APPEALING,",
          "        .contestCategory = CONTEST_CATEGORY_COOL,",
          "        .contestComboStarterId = 0,",
          "        .contestComboMoves = {0},",
          "        .battleAnimScript = gBattleAnimMove_%s," % anim,
          "    },", ""]
    return "\n".join(o) + "\n"


def main():
    t = open(MOVES).read()
    for tec in TECNICAS:
        hueco = tec[1]
        i = t.index("    [MOVE_%s] =\n    {\n" % hueco)
        j = t.index("\n    },\n", i) + len("\n    },\n")
        while t[j] == "\n":           # la línea en blanco que separa las entradas
            j += 1
        com = "    // ONE PIECE: técnica de LUFFY (Nv. %d)\n" % tec[0]
        k = t.rfind("\n", 0, i - 1) + 1
        if t[k:i].startswith("    // ONE PIECE: técnica de LUFFY"):
            i = k
        t = t[:i] + com + entrada(tec) + "\n" + t[j:]
    open(MOVES, "w").write(t)

    # aprendizaje por nivel
    l = open(LEARN).read()
    i = l.index("static const struct LevelUpMove sOP_LuffyLevelUpLearnset[] = {")
    j = l.index("};\n", i) + 3
    cuerpo = "static const struct LevelUpMove sOP_LuffyLevelUpLearnset[] = {\n"
    for tec in TECNICAS:
        cuerpo += "    LEVEL_UP_MOVE(%3d, MOVE_%s),%s// %s\n" % (tec[0], tec[1], " " * max(1, 22 - len(tec[1])), tec[3])
    cuerpo += "    LEVEL_UP_END\n};\n"
    open(LEARN, "w").write(l[:i] + cuerpo + l[j:])

    # mensajes largos
    m = ["// ONE PIECE: generado por op_tools/combate/luffy_tecnicas.py",
         "// Mensaje de combate de las técnicas de LUFFY con su nombre completo.",
         "static const u8 *OP_MensajeUsoMovimiento(u32 move)", "{", "    switch (move)", "    {"]
    for tec in TECNICAS:
        m.append('    case MOVE_%s: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} %s\\n%s!");' % (tec[1], tec[4], tec[3]))
    m += ["    default: return NULL;", "    }", "}", ""]
    open(MENSAJES, "w").write("\n".join(m))
    print("LUFFY: %d técnicas" % len(TECNICAS))


if __name__ == "__main__":
    main()
