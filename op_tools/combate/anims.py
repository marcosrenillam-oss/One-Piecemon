#!/usr/bin/env python3
"""Genera data/op_battle_anim_scripts.inc: los guiones de animación propios.

Los ataques usan las piezas de src/op_battle_anims.c:
  controlador (puño/pie/cabeza/palma) + N tramos de goma que lo unen al hombro,
  y proyectiles lineales (fusil, bala, navaja, saco, anillos, mandíbulas...).

Uso: python3 op_tools/combate/anims.py
"""
import os
import random

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
SALIDA = os.path.join(RAIZ, "data/op_battle_anim_scripts.inc")

RECTO, BARRIDO, HACHA, METRALLETA, CAMPANA = range(5)
TRAMOS = 15


def brazo(plantilla, modo, ranura, ida, espera, x=0, y=0, tramos=TRAMOS):
    """Controlador + tramos de goma (creados en el mismo fotograma)."""
    l = [f"\tcreatesprite {plantilla}, ANIM_TARGET, 3, {modo}, {ranura}, {ida}, {espera}, {x}, {y}"]
    for i in range(1, tramos + 1):
        l.append(f"\tcreatesprite gOPTramoSpriteTemplate, ANIM_ATTACKER, 2, {ranura}, {i}, {tramos + 1}")
    return l


def lineal(plantilla, desde, x0, y0, hasta, x1, y1, n, espera, sobre="ANIM_TARGET", sub=2):
    return [f"\tcreatesprite {plantilla}, {sobre}, {sub}, {desde}, {x0}, {y0}, {hasta}, {x1}, {y1}, {n}, {espera}"]


def golpe(x=0, y=0, anim=1, sonido="SE_M_COMET_PUNCH", sacudida=(3, 0, 6, 1)):
    l = [f"\tcreate_basic_hitsplat_sprite ANIM_TARGET, 3, x={x}, y={y}, relative_to=ANIM_TARGET, animation={anim}"]
    if sonido:
        l.append(f"\tplaysewithpan {sonido}, SOUND_PAN_TARGET")
    if sacudida:
        l.append("\tcreatevisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, %d, %d, %d, %d" % sacudida)
    return l


def guion(nombre, cuerpo):
    return [f"gBattleAnimMove_{nombre}::"] + cuerpo + ["\twaitforvisualfinish", "\tend", ""]


def generar():
    random.seed(7)
    g = []

    # Pistola Goma: el brazo se estira recto, golpe y vuelve.
    g += guion("OP_PistolaGoma",
               ["\tplaysewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER"]
               + brazo("gOPPunoSpriteTemplate", RECTO, 0, 7, 6)
               + ["\tdelay 7"] + golpe(sacudida=(4, 0, 6, 1)))

    # Globo Goma: Luffy se infla como un globo.
    g += guion("OP_GloboGoma",
               ["\tplaysewithpan SE_BALLOON_RED, SOUND_PAN_ATTACKER",
                "\tcreatevisualtask AnimTask_ScaleMonAndRestore, 5, -6, -4, 14, ANIM_ATTACKER, 0",
                "\tdelay 12",
                "\tplaysewithpan SE_BALLOON_RED, SOUND_PAN_ATTACKER",
                "\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 1, 0, 10, 1"])

    # Metralleta Goma: el brazo salta a sitios distintos sin parar y salen muchos puños.
    cuerpo = ["\tplaysewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER"]
    cuerpo += brazo("gOPPunoSpriteTemplate", METRALLETA, 0, 1, 26)
    cuerpo += brazo("gOPPunoSpriteTemplate", METRALLETA, 1, 1, 26, tramos=10)
    for k in range(7):
        x, y = random.randint(-18, 18), random.randint(-18, 14)
        cuerpo += lineal("gOPPunoLinealSpriteTemplate", "ANIM_ATTACKER", 12, -4, "ANIM_TARGET", x, y, 4, 3)
        cuerpo += ["\tdelay 2"]
        cuerpo += golpe(x, y, anim=random.choice((1, 2)),
                        sonido="SE_M_COMET_PUNCH" if k % 2 == 0 else None,
                        sacudida=(2, 0, 2, 1) if k % 2 == 0 else None)
        cuerpo += ["\tdelay 1"]
    g += guion("OP_MetralletaGoma", cuerpo)

    # Látigo Goma: la pierna se estira y barre al rival de lado a lado.
    g += guion("OP_LatigoGoma",
               ["\tplaysewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER"]
               + brazo("gOPPieSpriteTemplate", BARRIDO, 0, 8, 10, 0, 6)
               + ["\tdelay 10"] + golpe(-10, 10, sonido="SE_M_VITAL_THROW2", sacudida=(5, 0, 8, 1))
               + ["\tdelay 5"] + golpe(12, 0, anim=2, sonido=None, sacudida=None))

    # Bazooka Goma: los dos brazos van hacia atrás y salen a la vez con las palmas.
    g += guion("OP_BazookaGoma",
               ["\tplaysewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER",
                "\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 1, 0, 8, 1",
                "\tdelay 10",
                "\tplaysewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER"]
               + brazo("gOPPalmaSpriteTemplate", RECTO, 0, 9, 10, -2, -8)
               + brazo("gOPPalmaSpriteTemplate", RECTO, 1, 9, 10, -2, 8)
               + ["\tdelay 9",
                  "\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 4, 0, 10, 1"]
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(8, 0, 12, 1)))

    # Hacha Goma: la pierna sube altísima y cae como un hacha.
    g += guion("OP_HachaGoma",
               ["\tplaysewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER"]
               + brazo("gOPPieSpriteTemplate", HACHA, 0, 10, 10, 0, -6)
               + ["\tdelay 16",
                  "\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 0, 4, 10, 1"]
               + golpe(0, -6, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(0, 5, 10, 1)))

    # Campana Goma: el cuello se estira hacia atrás y la cabeza sale disparada.
    g += guion("OP_CampanaGoma",
               ["\tplaysewithpan SE_M_HEADBUTT, SOUND_PAN_ATTACKER"]
               + brazo("gOPCabezaSpriteTemplate", CAMPANA, 0, 8, 6)
               + ["\tdelay 16"] + golpe(0, 0, anim=0, sonido="SE_M_VITAL_THROW2", sacudida=(6, 0, 8, 1)))

    # --- rey marino ---
    # Constricción: anillos del cuerpo bajan sobre el rival y lo aprietan.
    cuerpo = ["\tplaysewithpan SE_M_BIND, SOUND_PAN_TARGET"]
    for k, y in enumerate((-16, -2, 12)):
        cuerpo += lineal("gOPAnilloSpriteTemplate", "ANIM_TARGET", 0, y - 30, "ANIM_TARGET", 0, y, 8, 30 - k * 6)
        cuerpo += ["\tdelay 6"]
    cuerpo += ["\tcreatevisualtask AnimTask_ScaleMonAndRestore, 5, 4, -2, 8, ANIM_TARGET, 0",
               "\tplaysewithpan SE_M_BIND, SOUND_PAN_TARGET",
               "\tcreatevisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 2, 0, 8, 2"]
    g += guion("OP_Constriccion", cuerpo)

    # Mordisco: las fauces se cierran sobre el rival.
    g += guion("OP_Mordisco",
               ["\tplaysewithpan SE_M_BITE, SOUND_PAN_TARGET"]
               + lineal("gOPMandibulaArribaSpriteTemplate", "ANIM_TARGET", 0, -42, "ANIM_TARGET", 0, -10, 8, 8)
               + lineal("gOPMandibulaAbajoSpriteTemplate", "ANIM_TARGET", 0, 42, "ANIM_TARGET", 0, 10, 8, 8)
               + ["\tdelay 8"] + golpe(0, 0, anim=1, sonido="SE_M_BITE", sacudida=(4, 0, 10, 1)))

    # --- marines ---
    # Culatazo: el fusil vuela de culata contra el rival.
    g += guion("OP_Culatazo",
               ["\tplaysewithpan SE_M_TAIL_WHIP, SOUND_PAN_ATTACKER"]
               + lineal("gOPFusilSpriteTemplate", "ANIM_ATTACKER", 14, 0, "ANIM_TARGET", -4, 0, 7, 6)
               + ["\tdelay 7"] + golpe(-4, 0, sonido="SE_M_VITAL_THROW", sacudida=(3, 0, 6, 1)))

    # Disparo: fogonazo en el cañón y bala hasta el rival.
    g += guion("OP_Disparo",
               lineal("gOPFusilSpriteTemplate", "ANIM_ATTACKER", 14, 2, "ANIM_ATTACKER", 14, 2, 1, 16, sobre="ANIM_ATTACKER")
               + ["\tdelay 4", "\tplaysewithpan SE_BANG, SOUND_PAN_ATTACKER"]
               + lineal("gOPFogonazoSpriteTemplate", "ANIM_ATTACKER", 30, -6, "ANIM_ATTACKER", 30, -6, 1, 6, sobre="ANIM_ATTACKER")
               + lineal("gOPBalaSpriteTemplate", "ANIM_ATTACKER", 30, -6, "ANIM_TARGET", 0, 0, 6, 0)
               + ["\tdelay 6"] + golpe(0, 0, anim=2, sonido="SE_M_COMET_PUNCH", sacudida=(3, 0, 5, 1)))

    # ¡Firmes!: la insignia de la Marina aparece encima y el marine se cuadra.
    g += guion("OP_Firmes",
               ["\tplaysewithpan SE_M_DETECT, SOUND_PAN_ATTACKER"]
               + lineal("gOPInsigniaSpriteTemplate", "ANIM_ATTACKER", 0, -10, "ANIM_ATTACKER", 0, -34, 12, 20, sobre="ANIM_ATTACKER", sub=0)
               + ["\tcreatevisualtask AnimTask_ScaleMonAndRestore, 5, 0, -3, 8, ANIM_ATTACKER, 0",
                  "\tblend_color_cycle selector=F_PAL_ATTACKER, delay=2, num_blends=2, initial_blend_y=0, target_blend_y=10, color=RGB(31, 26, 4)"])

    # --- bandidos ---
    g += guion("OP_Navajazo",
               ["\tplaysewithpan SE_M_CUT, SOUND_PAN_TARGET"]
               + lineal("gOPNavajaSpriteTemplate", "ANIM_TARGET", -20, -20, "ANIM_TARGET", 16, 16, 8, 2)
               + ["\tdelay 5"] + golpe(0, 0, anim=2, sonido="SE_M_CUT", sacudida=(3, 0, 6, 1)))

    g += guion("OP_Robo",
               ["\tplaysewithpan SE_M_TAIL_WHIP, SOUND_PAN_ATTACKER"]
               + lineal("gOPNavajaSpriteTemplate", "ANIM_ATTACKER", 14, 0, "ANIM_TARGET", 0, 0, 7, 2)
               + ["\tdelay 7"] + golpe(0, 0, anim=2, sonido="SE_M_CUT", sacudida=(3, 0, 6, 1))
               + ["\tdelay 6", "\tplaysewithpan SE_M_PAY_DAY, SOUND_PAN_TARGET"]
               + lineal("gOPSacoSpriteTemplate", "ANIM_TARGET", 0, -6, "ANIM_ATTACKER", 0, -6, 14, 6))

    # --- pirata borracho ---
    # Botellazo: la botella de ron vuela dando tumbos y se rompe en la cabeza.
    g += guion("OP_Botellazo",
               ["\tplaysewithpan SE_M_TAIL_WHIP, SOUND_PAN_ATTACKER"]
               + lineal("gOPBotellaSpriteTemplate", "ANIM_ATTACKER", 10, -16, "ANIM_TARGET", 0, -12, 10, 2)
               + ["\tdelay 10"] + golpe(0, -12, anim=0, sonido="SE_GLASS_FLUTE", sacudida=(4, 0, 8, 1))
               + ["\tplaysewithpan SE_M_COMET_PUNCH, SOUND_PAN_TARGET"])

    # Trago de ron: se lleva la botella a la boca, se pone colorado y se viene arriba.
    g += guion("OP_TragoRon",
               ["\tplaysewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER"]
               + lineal("gOPBotellaSpriteTemplate", "ANIM_ATTACKER", 14, -4, "ANIM_ATTACKER", 4, -20, 12, 24, sobre="ANIM_ATTACKER", sub=0)
               + ["\tdelay 14",
                  "\tplaysewithpan SE_M_SWAGGER2, SOUND_PAN_ATTACKER",
                  "\tblend_color_cycle selector=F_PAL_ATTACKER, delay=2, num_blends=3, initial_blend_y=0, target_blend_y=10, color=RGB(31, 4, 4)",
                  "\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 2, 0, 12, 1"])

    # --- gaviota mensajera ---
    # Periodicazo: tira el periódico enrollado a la cara del rival.
    g += guion("OP_Periodicazo",
               ["\tplaysewithpan SE_M_WING_ATTACK, SOUND_PAN_ATTACKER"]
               + lineal("gOPPeriodicoSpriteTemplate", "ANIM_ATTACKER", 0, -8, "ANIM_TARGET", 0, -4, 9, 4)
               + ["\tdelay 9"] + golpe(0, -4, anim=1, sonido="SE_M_DOUBLE_SLAP", sacudida=(3, 0, 6, 1)))

    cab = ["@ ONE PIECE: guiones de animación propios.",
           "@ Generado por op_tools/combate/anims.py. No editar a mano.", ""]
    return "\n".join(cab + g)


NOMBRES = ["PistolaGoma", "GloboGoma", "MetralletaGoma", "LatigoGoma", "BazookaGoma", "HachaGoma",
           "CampanaGoma", "Constriccion", "Mordisco", "Culatazo", "Disparo", "Firmes", "Navajazo", "Robo",
           "Botellazo", "TragoRon", "Periodicazo"]

if __name__ == "__main__":
    with open(SALIDA, "w") as f:
        f.write(generar())
    print("Escrito", os.path.relpath(SALIDA, RAIZ), "con", len(NOMBRES), "guiones")
