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

    # --- técnicas de Luffy con los efectos de la lámina del usuario ---
    def fijo(pl, quien, x, y, dur):
        """Un efecto quieto sobre el atacante o el rival durante 'dur' fotogramas."""
        return lineal(pl, quien, x, y, quien, x, y, 1, dur, sobre=quien)

    def destello(x=0, y=0, dur=8):
        return fijo("gOPEstrellaSpriteTemplate", "ANIM_TARGET", x, y, dur)

    def tinte(quien, color, ida=10):
        sel = "F_PAL_ATTACKER" if quien == "ANIM_ATTACKER" else "F_PAL_TARGET"
        return [f"\tcreatevisualtask AnimTask_BlendBattleAnimPal, 10, {sel}, 2, 0, {ida}, {color}"]

    def sin_tinte(quien, color, ida=10):
        sel = "F_PAL_ATTACKER" if quien == "ANIM_ATTACKER" else "F_PAL_TARGET"
        return [f"\tcreatevisualtask AnimTask_BlendBattleAnimPal, 10, {sel}, 2, {ida}, 0, {color}"]

    # Goma-Goma no Cannon: los dos puños salen girando a la vez, con estela de fuego.
    g += guion("OP_CanonGoma",
               ["\tplaysewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER",
                "\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 2, 0, 10, 1", "\tdelay 10",
                "\tplaysewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER"]
               + brazo("gOPPunoSpriteTemplate", RECTO, 0, 8, 10, -4, -6)
               + brazo("gOPPunoSpriteTemplate", RECTO, 1, 8, 10, -4, 6)
               + lineal("gOPFuegoSpriteTemplate", "ANIM_ATTACKER", 16, -6, "ANIM_TARGET", -16, -6, 8, 0)
               + lineal("gOPFuegoSpriteTemplate", "ANIM_ATTACKER", 16, 6, "ANIM_TARGET", -16, 6, 8, 0)
               + ["\tdelay 8"] + destello(0, 0, 10)
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(7, 0, 10, 1)))

    # Goma-Goma no Stamp: la suela sale disparada y el suelo salta.
    g += guion("OP_StampGoma",
               ["\tplaysewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER"]
               + brazo("gOPPieSpriteTemplate", RECTO, 0, 7, 8, 0, 4)
               + ["\tdelay 7"] + fijo("gOPRocasSpriteTemplate", "ANIM_TARGET", 0, 16, 14) + destello(0, 0, 8)
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(6, 0, 8, 1))
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 3, 0, 8, 1"])

    # Goma-Goma no Hammer: los puños suben muy alto y caen juntos como un martillo.
    g += guion("OP_HammerGoma",
               ["\tplaysewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER"]
               + brazo("gOPPunoSpriteTemplate", HACHA, 0, 10, 10, -4, -6)
               + brazo("gOPPunoSpriteTemplate", HACHA, 1, 10, 10, 4, -6, tramos=10)
               + ["\tdelay 16", "\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 0, 4, 10, 1"]
               + destello(0, -4, 8) + golpe(0, -6, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(0, 6, 10, 1)))

    # Goma-Goma no Rocket: se agarra lejos, se estira y sale volando contra el rival.
    g += guion("OP_RocketGoma",
               ["\tplaysewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER"]
               + brazo("gOPPunoSpriteTemplate", RECTO, 0, 8, 6, 0, -8)
               + brazo("gOPPunoSpriteTemplate", RECTO, 1, 8, 6, 0, 8, tramos=10)
               + ["\tdelay 8", "\tplaysewithpan SE_M_SKY_UPPERCUT, SOUND_PAN_ATTACKER",
                  "\tcreatevisualtask AnimTask_WindUpLunge, 5, ANIM_ATTACKER, -12, 4, 10, 10, 12, 6"]
               + fijo("gOPHumoSpriteTemplate", "ANIM_ATTACKER", -16, 14, 14)
               + ["\tdelay 18"] + destello(0, 0, 8)
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(6, 0, 10, 1)))

    # Jet Pistol: el puño sale con estela de fuego y casi no se ve.
    g += guion("OP_JetPistol",
               ["\tplaysewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER"]
               + lineal("gOPFuegoSpriteTemplate", "ANIM_ATTACKER", 12, -2, "ANIM_TARGET", -18, 0, 4, 2)
               + lineal("gOPPunoLinealSpriteTemplate", "ANIM_ATTACKER", 12, -2, "ANIM_TARGET", -4, 0, 4, 4)
               + ["\tdelay 4"] + destello() + golpe(sonido="SE_M_MEGA_KICK", sacudida=(5, 0, 6, 1)))

    # Jet Gatling: muchos puños ardiendo a la vez.
    cuerpo = ["\tplaysewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER"]
    for k in range(9):
        x, y = random.randint(-18, 18), random.randint(-18, 14)
        cuerpo += lineal("gOPFuegoSpriteTemplate", "ANIM_ATTACKER", 12, -4, "ANIM_TARGET", x - 14, y, 3, 1)
        cuerpo += lineal("gOPPunoLinealSpriteTemplate", "ANIM_ATTACKER", 12, -4, "ANIM_TARGET", x, y, 3, 2)
        cuerpo += ["\tdelay 2"]
        cuerpo += golpe(x, y, anim=random.choice((1, 2)), sonido="SE_M_COMET_PUNCH" if k % 2 == 0 else None,
                        sacudida=(2, 0, 2, 1) if k % 3 == 0 else None)
    cuerpo += destello(0, 0, 8)
    g += guion("OP_JetGatling", cuerpo)

    # Jet Cannon: una estela roja enorme que revienta en el rival.
    g += guion("OP_JetCannon",
               ["\tplaysewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER", "\tdelay 6",
                "\tplaysewithpan SE_M_MEGA_KICK, SOUND_PAN_ATTACKER"]
               + lineal("gOPEstelaSpriteTemplate", "ANIM_ATTACKER", 10, -4, "ANIM_TARGET", -6, 0, 6, 4)
               + ["\tdelay 6"] + destello(0, 0, 10)
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(8, 0, 12, 1))
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 4, 0, 10, 1"])

    # Gigant Pistol: el puño gigante cruza la pantalla.
    g += guion("OP_GigantPistol",
               ["\tplaysewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER", "\tdelay 4",
                "\tplaysewithpan SE_M_MEGA_KICK, SOUND_PAN_ATTACKER"]
               + lineal("gOPGiganteSpriteTemplate", "ANIM_ATTACKER", 10, 0, "ANIM_TARGET", -18, 0, 10, 8)
               + ["\tdelay 10", "\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 6, 0, 14, 1"]
               + destello(4, 0, 10) + golpe(4, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(10, 0, 14, 1)))

    # Gigant Stamp: el pie gigante cae desde arriba y el suelo salta.
    g += guion("OP_GigantStamp",
               ["\tplaysewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER"]
               + lineal("gOPGiganteSpriteTemplate", "ANIM_TARGET", -4, -64, "ANIM_TARGET", -4, -4, 10, 8)
               + ["\tdelay 10", "\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 0, 6, 14, 1"]
               + fijo("gOPRocasSpriteTemplate", "ANIM_TARGET", -14, 16, 16)
               + fijo("gOPRocasSpriteTemplate", "ANIM_TARGET", 14, 16, 16)
               + destello(0, 4, 10) + golpe(0, 4, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(0, 8, 14, 1)))

    # King Kong Gun: el puño de Haki gigante.
    g += guion("OP_KingKongGun",
               ["\tplaysewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER"]
               + fijo("gOPAuraSpriteTemplate", "ANIM_ATTACKER", 8, 0, 16)
               + ["\tdelay 12", "\tplaysewithpan SE_M_MEGA_KICK, SOUND_PAN_ATTACKER"]
               + lineal("gOPHakiSpriteTemplate", "ANIM_ATTACKER", 10, -6, "ANIM_TARGET", -6, -4, 12, 10)
               + ["\tdelay 12", "\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 18, 1"]
               + destello(-6, 0, 10) + destello(8, -10, 8)
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(12, 0, 18, 1)))

    # Gomu Gomu no Dawn Rocket: sale disparado envuelto en fuego.
    cuerpo = ["\tplaysewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER"]
    cuerpo += fijo("gOPHumoSpriteTemplate", "ANIM_ATTACKER", 0, 14, 20)
    cuerpo += ["\tdelay 8", "\tplaysewithpan SE_M_MEGA_KICK, SOUND_PAN_ATTACKER"]
    for k in range(3):
        cuerpo += lineal("gOPFuegoSpriteTemplate", "ANIM_ATTACKER", 4, -10 + k * 10, "ANIM_TARGET", -20, -10 + k * 10, 7, 2)
    cuerpo += lineal("gOPEstelaSpriteTemplate", "ANIM_ATTACKER", 8, 0, "ANIM_TARGET", -6, 0, 8, 6)
    cuerpo += ["\tdelay 8"] + destello(0, 0, 12)
    cuerpo += golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(10, 0, 14, 1))
    cuerpo += ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 6, 0, 12, 1"]
    g += guion("OP_DawnRocket", cuerpo)

    # Jet Bazooka: las dos palmas salen de golpe con estela de fuego.
    cuerpo = ["\tplaysewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER"]
    cuerpo += lineal("gOPFuegoSpriteTemplate", "ANIM_ATTACKER", 10, -8, "ANIM_TARGET", -20, -8, 5, 2)
    cuerpo += lineal("gOPFuegoSpriteTemplate", "ANIM_ATTACKER", 10, 8, "ANIM_TARGET", -20, 8, 5, 2)
    cuerpo += brazo("gOPPalmaSpriteTemplate", RECTO, 0, 5, 8, -2, -8)
    cuerpo += brazo("gOPPalmaSpriteTemplate", RECTO, 1, 5, 8, -2, 8)
    cuerpo += ["\tdelay 6", "\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 5, 0, 10, 1"]
    cuerpo += destello(0, 0, 10) + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(9, 0, 12, 1))
    g += guion("OP_JetBazooka", cuerpo)

    # Gigant Axe: la pierna gigante sube y cae como un hacha sobre el rival.
    cuerpo = ["\tplaysewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER"]
    cuerpo += fijo("gOPHumoSpriteTemplate", "ANIM_ATTACKER", 0, 10, 14)
    cuerpo += ["\tdelay 6", "\tplaysewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER"]
    cuerpo += lineal("gOPGiganteSpriteTemplate", "ANIM_TARGET", -30, -72, "ANIM_TARGET", -2, -6, 9, 8)
    cuerpo += ["\tdelay 9", "\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 0, 7, 16, 1"]
    cuerpo += fijo("gOPRocasSpriteTemplate", "ANIM_TARGET", -16, 16, 16)
    cuerpo += fijo("gOPRocasSpriteTemplate", "ANIM_TARGET", 16, 16, 16)
    cuerpo += destello(0, 0, 10) + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(0, 9, 14, 1))
    g += guion("OP_GigantAxe", cuerpo)

    # Elephant Gun: el puño gigante se cubre de Haki negro y cae sobre el rival.
    cuerpo = ["\tplaysewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER"]
    cuerpo += tinte("ANIM_ATTACKER", "RGB(6, 0, 2)", 6)
    cuerpo += fijo("gOPAuraSpriteTemplate", "ANIM_ATTACKER", 12, 0, 14)
    cuerpo += ["\tdelay 12", "\tplaysewithpan SE_M_MEGA_KICK, SOUND_PAN_ATTACKER"]
    cuerpo += lineal("gOPHakiSpriteTemplate", "ANIM_ATTACKER", 10, -24, "ANIM_TARGET", -4, -2, 11, 10)
    cuerpo += ["\tdelay 11", "\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 7, 0, 16, 1"]
    cuerpo += fijo("gOPRocasSpriteTemplate", "ANIM_TARGET", 0, 18, 14)
    cuerpo += destello(-4, 0, 10) + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(11, 0, 16, 1))
    cuerpo += sin_tinte("ANIM_ATTACKER", "RGB(6, 0, 2)", 6)
    g += guion("OP_ElephantGun", cuerpo)

    # Leo Bazooka: las dos palmas con Haki, como una zarpa.
    cuerpo = ["\tplaysewithpan SE_M_SWAGGER, SOUND_PAN_ATTACKER"]
    cuerpo += tinte("ANIM_ATTACKER", "RGB(20, 0, 4)", 8)
    cuerpo += fijo("gOPAuraSpriteTemplate", "ANIM_ATTACKER", -20, 4, 16)
    cuerpo += fijo("gOPAuraSpriteTemplate", "ANIM_ATTACKER", 20, 4, 16)
    cuerpo += ["\tdelay 10", "\tplaysewithpan SE_M_JUMP_KICK, SOUND_PAN_ATTACKER"]
    cuerpo += brazo("gOPPalmaSpriteTemplate", RECTO, 0, 7, 10, -4, -10)
    cuerpo += brazo("gOPPalmaSpriteTemplate", RECTO, 1, 7, 10, -4, 10)
    cuerpo += ["\tdelay 7"] + fijo("gOPAuraSpriteTemplate", "ANIM_TARGET", 0, 0, 14)
    cuerpo += ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 14, 1"]
    cuerpo += destello(0, -8, 10) + destello(0, 8, 10)
    cuerpo += golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(10, 0, 14, 1))
    cuerpo += sin_tinte("ANIM_ATTACKER", "RGB(20, 0, 4)", 8)
    g += guion("OP_LeoBazooka", cuerpo)

    # Bajrang Gun: el puño colosal entre nubes de Nika y rayos; la pantalla destella.
    cuerpo = ["\tplaysewithpan SE_M_DRAGON_RAGE, SOUND_PAN_ATTACKER"]
    cuerpo += fijo("gOPHumoSpriteTemplate", "ANIM_ATTACKER", -30, -10, 24)
    cuerpo += fijo("gOPHumoSpriteTemplate", "ANIM_ATTACKER", 30, -10, 24)
    cuerpo += ["\tdelay 14", "\tplaysewithpan SE_M_MEGA_KICK, SOUND_PAN_ATTACKER"]
    cuerpo += lineal("gOPHakiSpriteTemplate", "ANIM_ATTACKER", 10, -16, "ANIM_TARGET", -4, -4, 14, 12)
    cuerpo += ["\tdelay 6", "\tplaysewithpan SE_M_THUNDERBOLT2, SOUND_PAN_TARGET"]
    cuerpo += ["\tdelay 8", "\tcreatevisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 16, 0, RGB_WHITE",
               "\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 4, 24, 1"]
    cuerpo += destello(-8, -8, 12) + destello(8, 6, 12) + destello(0, -16, 10)
    cuerpo += golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(14, 0, 22, 1))
    g += guion("OP_BajrangGun", cuerpo)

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

    # --- técnicas de SHANKS con los efectos de su lámina (shanks_vfx.webp) ---
    SH = lambda n: "gOPSh%sSpriteTemplate" % n
    ATQ, RIV = "ANIM_ATTACKER", "ANIM_TARGET"

    def embiste(lejos=4, dur=6):
        return [f"\tcreatesprite gHorizontalLungeSpriteTemplate, ANIM_ATTACKER, 2, {lejos}, {dur}"]

    def suena(se, lado="SOUND_PAN_ATTACKER"):
        return [f"\tplaysewithpan {se}, {lado}"]

    def fondo(color, ida=8, vuelta=False):
        a, b = (ida, 0) if vuelta else (0, ida)
        return [f"\tcreatevisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, {a}, {b}, {color}"]

    # Corte: un tajo blanco de sable.
    g += guion("OP_Corte", suena("SE_M_CUT") + embiste() + ["\tdelay 3"]
               + fijo(SH("Corte"), RIV, 0, 0, 10) + golpe(4, 0, anim=2, sonido=None, sacudida=(3, 0, 6, 1)))
    # Tajo: dos tajos en diagonal muy seguidos.
    g += guion("OP_Tajo", suena("SE_M_CUT") + embiste(5, 5) + ["\tdelay 2"]
               + lineal(SH("Corte"), RIV, -14, -14, RIV, 10, 10, 5, 6)
               + ["\tdelay 4"] + suena("SE_M_RAZOR_WIND", "SOUND_PAN_TARGET")
               + lineal(SH("Corte"), RIV, 14, -12, RIV, -10, 10, 5, 6)
               + ["\tdelay 3"] + golpe(0, 0, anim=1, sonido=None, sacudida=(4, 0, 8, 1)))
    # Espadazo: el sable cae con todo su peso y chocan los aceros.
    g += guion("OP_Espadazo", suena("SE_M_SWORDS_DANCE") + embiste(6, 8) + ["\tdelay 4"]
               + lineal(SH("Corte"), RIV, 0, -24, RIV, 0, 4, 6, 6) + ["\tdelay 6"]
               + fijo(SH("Choque"), RIV, 0, 0, 10)
               + golpe(0, 0, anim=0, sonido="SE_M_CUT", sacudida=(6, 0, 10, 1)))
    # Desarme: choque de espadas y el rival pierde el arma.
    g += guion("OP_Desarme", suena("SE_M_CUT") + embiste(3, 5) + ["\tdelay 3"]
               + fijo(SH("Choque"), RIV, -6, -6, 12) + ["\tdelay 4"]
               + lineal(SH("Destello"), RIV, -6, -6, RIV, 20, -30, 10, 0)
               + suena("SE_M_SKETCH", "SOUND_PAN_TARGET")
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 8, 1"])
    # Agilidad: líneas de velocidad y Shanks desaparece y vuelve.
    g += guion("OP_Agilidad", suena("SE_M_DOUBLE_TEAM")
               + lineal(SH("Velocidad"), ATQ, 24, 0, ATQ, -24, 0, 8, 0, sobre=ATQ)
               + ["\tdelay 4"] + lineal(SH("Velocidad"), ATQ, 24, -10, ATQ, -24, -10, 8, 0, sobre=ATQ)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 3, 0, 10, 1"])
    # Golpe Preciso: una estocada recta y un destello justo en el hueco.
    g += guion("OP_GolpePreciso", fijo(SH("Destello"), RIV, 0, -4, 8) + ["\tdelay 6"]
               + suena("SE_M_RAZOR_WIND") + embiste(8, 4)
               + lineal(SH("Rafaga"), ATQ, 10, 0, RIV, 0, 0, 5, 4) + ["\tdelay 5"]
               + golpe(0, -4, anim=0, sonido="SE_M_CUT", sacudida=(5, 0, 8, 1)))
    # Provocación: se ríe y le guiña al rival.
    g += guion("OP_Provocacion", suena("SE_M_SWAGGER")
               + fijo(SH("Destello"), ATQ, 0, -30, 14)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 1, 0, 14, 1", "\tdelay 14"]
               + suena("SE_M_SWAGGER2", "SOUND_PAN_TARGET") + tinte(RIV, "RGB(31, 6, 6)", 8)
               + ["\tdelay 8"] + sin_tinte(RIV, "RGB(31, 6, 6)", 8))
    # Intimidar: rayos rojos alrededor del rival, que tiembla.
    g += guion("OP_Intimidar", suena("SE_M_LEER") + tinte(ATQ, "RGB(31, 0, 0)", 6)
               + fijo(SH("Rayo"), RIV, 0, -20, 16) + fijo(SH("Rayo"), RIV, 0, 14, 16)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 16, 1"]
               + tinte(RIV, "RGB(4, 0, 0)", 6) + ["\tdelay 16"]
               + sin_tinte(RIV, "RGB(4, 0, 0)", 6) + sin_tinte(ATQ, "RGB(31, 0, 0)", 6))
    # Embestida: carga de hombro con líneas de velocidad.
    g += guion("OP_Embestida", suena("SE_M_DOUBLE_TEAM")
               + lineal(SH("Velocidad"), ATQ, -10, 0, ATQ, -36, 0, 6, 0, sobre=ATQ)
               + embiste(10, 4) + ["\tdelay 4"]
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(6, 0, 8, 1)))
    # Amago: amaga arriba (el tajo se desvanece) y corta abajo.
    g += guion("OP_Amago", suena("SE_M_FAINT_ATTACK") + fijo(SH("Corte"), RIV, 0, -22, 5) + ["\tdelay 5"]
               + embiste(6, 4) + suena("SE_M_CUT", "SOUND_PAN_TARGET")
               + lineal(SH("Corte"), RIV, -16, 10, RIV, 12, 4, 4, 5) + ["\tdelay 4"]
               + golpe(0, 6, anim=1, sonido=None, sacudida=(4, 0, 6, 1)))
    # Haki de Observación: ondas que salen de Shanks; lo ve todo.
    g += guion("OP_HakiObservacion", suena("SE_M_DETECT") + tinte(ATQ, "RGB(31, 4, 4)", 6)
               + fijo(SH("Pulso"), ATQ, 0, -10, 10) + ["\tdelay 8"]
               + fijo(SH("Pulso"), ATQ, 0, -18, 10) + ["\tdelay 12"]
               + sin_tinte(ATQ, "RGB(31, 4, 4)", 6))
    # Haki de Armadura: el cuerpo se vuelve negro como el acero.
    g += guion("OP_HakiArmadura", suena("SE_M_HARDEN") + tinte(ATQ, "RGB(2, 2, 4)", 10)
               + fijo(SH("Aura"), ATQ, -14, 6, 16) + fijo(SH("Aura"), ATQ, 14, 6, 16)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 1, 0, 12, 1", "\tdelay 18"]
               + sin_tinte(ATQ, "RGB(2, 2, 4)", 10))
    # Corte Rojo: el tajo rojo cruza el campo y deja estela.
    g += guion("OP_CorteRojo", suena("SE_M_RAZOR_WIND") + embiste(6, 6)
               + lineal(SH("CorteRojo"), ATQ, 16, -4, RIV, 0, 0, 8, 4) + ["\tdelay 8"]
               + fijo(SH("Rafaga"), RIV, 0, 0, 8)
               + golpe(0, 0, anim=0, sonido="SE_M_CUT", sacudida=(6, 0, 10, 1)))
    # Tajo de Presión: un tajo rojo y la onda de presión en el suelo.
    g += guion("OP_TajoPresion", suena("SE_M_RAZOR_WIND2") + embiste(5, 6) + ["\tdelay 3"]
               + fijo(SH("CorteRojo"), RIV, 0, -6, 10) + fijo(SH("Onda"), RIV, 0, 16, 14)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 4, 0, 10, 1"]
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(7, 0, 10, 1)))
    # Haki de Emisión: llamas de Haki y un rayo encima.
    g += guion("OP_HakiEmision", suena("SE_M_PSYBEAM") + tinte(ATQ, "RGB(31, 0, 2)", 8)
               + fijo(SH("Aura"), ATQ, -16, 4, 18) + fijo(SH("Aura"), ATQ, 16, 4, 18)
               + fijo(SH("Rayo"), ATQ, 0, -30, 18)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 2, 0, 14, 1", "\tdelay 20"]
               + sin_tinte(ATQ, "RGB(31, 0, 2)", 8))
    # Ruptura Interna: no toca al rival; el golpe le estalla por dentro.
    g += guion("OP_RupturaInterna", suena("SE_M_SWAGGER") + embiste(3, 6) + ["\tdelay 6"]
               + fijo(SH("Destello"), RIV, 0, 0, 6) + ["\tdelay 4"]
               + tinte(RIV, "RGB(31, 0, 0)", 4) + fijo(SH("Rafaga"), RIV, -6, 4, 10) + fijo(SH("Choque"), RIV, 6, -6, 10)
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK2", sacudida=(9, 0, 12, 1))
               + ["\tdelay 8"] + sin_tinte(RIV, "RGB(31, 0, 0)", 6))
    # Onda de Haki: la onda roja cruza el campo.
    g += guion("OP_OndaHaki", suena("SE_M_PSYBEAM2") + tinte(ATQ, "RGB(31, 0, 0)", 6)
               + lineal(SH("Pulso"), ATQ, 16, -6, RIV, 0, 0, 10, 4) + ["\tdelay 6"]
               + lineal(SH("Pulso"), ATQ, 16, -6, RIV, 0, 0, 10, 4) + ["\tdelay 10"]
               + golpe(0, 0, anim=0, sonido="SE_M_GUST", sacudida=(6, 0, 12, 1))
               + sin_tinte(ATQ, "RGB(31, 0, 0)", 6))
    # Kamusari: carga rayos de Haki en el sable y parte el cielo.
    g += guion("OP_Kamusari", suena("SE_M_THUNDERBOLT") + fijo(SH("Rayo"), ATQ, 0, -26, 14)
               + fondo("RGB(6, 0, 0)", 8) + ["\tdelay 12"] + suena("SE_M_RAZOR_WIND")
               + embiste(8, 6) + lineal(SH("CorteRojo"), ATQ, 16, -10, RIV, 0, -2, 7, 4) + ["\tdelay 7"]
               + fijo(SH("Rayo"), RIV, 0, -4, 14) + fijo(SH("Rafaga"), RIV, 0, 2, 12)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 6, 0, 14, 1"]
               + golpe(0, 0, anim=0, sonido="SE_M_THUNDERBOLT2", sacudida=(10, 0, 14, 1))
               + ["\tdelay 8"] + fondo("RGB(6, 0, 0)", 8, vuelta=True))
    # Haki del Conquistador: el cielo se oscurece, estalla el Haki y los rivales caen de rodillas.
    g += guion("OP_HakiConquistador", fondo("RGB(4, 0, 0)", 10) + suena("SE_M_UPROAR")
               + tinte(ATQ, "RGB(31, 0, 0)", 8) + fijo(SH("Conquistador"), ATQ, 0, -6, 20)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 2, 0, 18, 1", "\tdelay 18"]
               + suena("SE_M_EXPLOSION", "SOUND_PAN_TARGET") + fijo(SH("Conquistador"), RIV, 0, -4, 16)
               + fijo(SH("Onda"), RIV, 0, 18, 16)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 18, 1",
                  "\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 18, 1", "\tdelay 18"]
               + sin_tinte(ATQ, "RGB(31, 0, 0)", 8) + fondo("RGB(4, 0, 0)", 10, vuelta=True))
    # Red Force: el barco de Shanks embiste entre las olas.
    g += guion("OP_RedForce", suena("SE_M_SURF") + fondo("RGB(4, 10, 24)", 8)
               + lineal(SH("Barco"), ATQ, -40, 6, RIV, 0, 4, 18, 6, sub=3) + ["\tdelay 16"]
               + suena("SE_M_WATERFALL", "SOUND_PAN_TARGET") + fijo(SH("Onda"), RIV, 0, 16, 12)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 6, 0, 12, 1"]
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(10, 0, 14, 1))
               + ["\tdelay 6"] + fondo("RGB(4, 10, 24)", 8, vuelta=True))
    # Fin del Combate: un último tajo con todo el Haki del Emperador.
    g += guion("OP_FinCombate", fondo("RGB(2, 0, 0)", 8) + suena("SE_M_DOUBLE_TEAM")
               + fijo(SH("Aura"), ATQ, 0, 6, 14) + tinte(ATQ, "RGB(31, 0, 0)", 6) + ["\tdelay 10"]
               + suena("SE_M_RAZOR_WIND") + embiste(10, 4)
               + lineal(SH("Velocidad"), ATQ, 0, 0, RIV, -20, 0, 5, 0)
               + lineal(SH("CorteRojo"), ATQ, 16, -6, RIV, 0, 0, 5, 6) + ["\tdelay 5"]
               + fijo(SH("Rafaga"), RIV, 0, 0, 10) + fijo(SH("Conquistador"), RIV, 0, 0, 16)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 16, 1"]
               + golpe(0, 0, anim=0, sonido="SE_M_EXPLOSION", sacudida=(12, 0, 16, 1))
               + ["\tdelay 10"] + sin_tinte(ATQ, "RGB(31, 0, 0)", 6) + fondo("RGB(2, 0, 0)", 8, vuelta=True))

    # --- técnicas de LUCKY ROUX y BENN BECKMAN con los efectos de sus láminas ("VFX de combate") ---
    LKe = lambda n: "gOPLk%sSpriteTemplate" % n
    BNe = lambda n: "gOPBn%sSpriteTemplate" % n

    def tiro(fogonazo, bala=None, impacto=None, se="SE_M_EXPLOSION", n=7, y=-6):
        """Fogonazo en el cañón, la bala cruza y estalla en el rival."""
        bala = bala or fogonazo
        impacto = impacto or LKe("Impacto")
        return (suena(se) + fijo(fogonazo, ATQ, 22, y, 5)
                + lineal(bala, ATQ, 22, y, RIV, 0, 0, n, 0) + [f"\tdelay {n}"]
                + fijo(impacto, RIV, 0, 0, 8) + golpe(0, 0, anim=1, sonido=None, sacudida=(4, 0, 6, 1)))

    # LUCKY ROUX
    g += guion("OP_LkDisparo", tiro(LKe("Disparo"), se="SE_M_DOUBLE_SLAP") + fijo(LKe("Humo"), ATQ, 22, -10, 10))
    g += guion("OP_LkPlacaje", suena("SE_M_TAKE_DOWN") + embiste(8, 6) + ["\tdelay 5"]
               + fijo(LKe("Onda"), RIV, -6, 0, 8) + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(5, 0, 8, 1)))
    g += guion("OP_LkEmbestida", suena("SE_M_DOUBLE_TEAM")
               + lineal(LKe("Carga"), ATQ, -10, 0, ATQ, -40, 0, 6, 0, sobre=ATQ) + embiste(12, 4) + ["\tdelay 4"]
               + fijo(LKe("Polvo"), RIV, 0, 12, 10) + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK2", sacudida=(7, 0, 8, 1)))
    g += guion("OP_LkDisperso", suena("SE_M_EXPLOSION") + fijo(LKe("Rafaga"), ATQ, 22, -6, 6)
               + lineal(LKe("Disparo"), ATQ, 22, -6, RIV, -14, -12, 7, 0) + ["\tdelay 2"]
               + lineal(LKe("Disparo"), ATQ, 22, -6, RIV, 0, 0, 7, 0) + ["\tdelay 2"]
               + lineal(LKe("Disparo"), ATQ, 22, -6, RIV, 14, 10, 7, 0) + ["\tdelay 6"]
               + fijo(LKe("Impacto"), RIV, -10, -8, 8) + fijo(LKe("Impacto"), RIV, 10, 8, 8)
               + golpe(0, 0, anim=1, sonido=None, sacudida=(4, 0, 8, 1)))
    g += guion("OP_LkIntimidacion", suena("SE_M_LEER")
               + ["\tcreatevisualtask AnimTask_ScaleMonAndRestore, 5, -3, -3, 14, ANIM_ATTACKER, 0"]
               + tinte(RIV, "RGB(2, 2, 8)", 6) + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 14, 1",
                                                     "\tdelay 16"] + sin_tinte(RIV, "RGB(2, 2, 8)", 6))
    g += guion("OP_LkGolpeCuerpo", suena("SE_M_JUMP_KICK")
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 2, 0, 6, 1"] + embiste(10, 6) + ["\tdelay 6"]
               + fijo(LKe("Derribo"), RIV, 0, 12, 12) + fijo(LKe("Choque"), RIV, 0, 4, 10)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 5, 0, 10, 1"]
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(8, 0, 10, 1)))
    g += guion("OP_LkRecuperacion", suena("SE_M_MORNING_SUN") + fijo(LKe("Carne"), ATQ, 10, -16, 14) + ["\tdelay 10"]
               + suena("SE_M_MILK_DRINK") + fijo(LKe("Cura"), ATQ, 0, -8, 16)
               + tinte(ATQ, "RGB(12, 31, 12)", 6) + ["\tdelay 14"] + sin_tinte(ATQ, "RGB(12, 31, 12)", 6))
    g += guion("OP_LkApoyo", suena("SE_M_HARDEN") + fijo(LKe("Cura"), ATQ, -12, -12, 14) + fijo(LKe("Cura"), ATQ, 12, -6, 14)
               + tinte(ATQ, "RGB(31, 26, 8)", 6) + ["\tdelay 14"] + sin_tinte(ATQ, "RGB(31, 26, 8)", 6))
    g += guion("OP_LkCanonazo", suena("SE_M_EXPLOSION") + embiste(10, 5) + ["\tdelay 3"]
               + fijo(LKe("Escopeta"), RIV, -18, 0, 8) + ["\tdelay 4"] + fijo(LKe("Explosion"), RIV, 0, 0, 12)
               + fijo(LKe("Humo"), ATQ, 22, -10, 12)
               + golpe(0, 0, anim=0, sonido="SE_M_SELF_DESTRUCT", sacudida=(8, 0, 10, 1)))
    g += guion("OP_LkPreciso", fijo(LKe("Mira"), RIV, 0, 0, 14) + ["\tdelay 10"]
               + tiro(LKe("Disparo"), se="SE_M_DOUBLE_SLAP", n=5))
    g += guion("OP_LkRafaga", sum([suena("SE_M_DOUBLE_SLAP") + fijo(LKe("Rafaga"), ATQ, 22, -6, 3)
                                   + lineal(LKe("Disparo"), ATQ, 22, -6, RIV, (k % 3 - 1) * 10, (k % 2) * 8 - 4, 5, 0)
                                   + ["\tdelay 3"] for k in range(5)], [])
               + ["\tdelay 4"] + fijo(LKe("Impacto"), RIV, 0, 0, 8) + fijo(LKe("Humo"), ATQ, 22, -10, 10)
               + golpe(0, 0, anim=1, sonido="SE_M_EXPLOSION", sacudida=(5, 0, 10, 1)))
    g += guion("OP_LkRefuerzo", suena("SE_M_HARDEN")
               + ["\tcreatevisualtask AnimTask_ScaleMonAndRestore, 5, -4, -4, 12, ANIM_ATTACKER, 0"]
               + tinte(ATQ, "RGB(31, 12, 4)", 6) + fijo(LKe("Fuego"), ATQ, 0, 10, 14) + ["\tdelay 14"]
               + sin_tinte(ATQ, "RGB(31, 12, 4)", 6))
    g += guion("OP_LkComida", suena("SE_M_MILK_DRINK") + lineal(LKe("Carne"), ATQ, 24, -20, ATQ, 4, -12, 5, 4, sobre=ATQ)
               + ["\tdelay 8"] + fijo(LKe("Cura"), ATQ, 0, -8, 12)
               + tinte(ATQ, "RGB(12, 31, 12)", 4) + ["\tdelay 10"] + sin_tinte(ATQ, "RGB(12, 31, 12)", 4))
    g += guion("OP_LkProvocacion", suena("SE_M_SWAGGER")
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 1, 0, 14, 1"]
               + fijo(LKe("Carne"), ATQ, 14, -18, 14) + ["\tdelay 14"]
               + suena("SE_M_SWAGGER2", "SOUND_PAN_TARGET") + tinte(RIV, "RGB(31, 6, 6)", 8)
               + ["\tdelay 8"] + sin_tinte(RIV, "RGB(31, 6, 6)", 8))
    g += guion("OP_LkCargado", suena("SE_M_CHARGE") + tinte(ATQ, "RGB(31, 20, 4)", 8) + ["\tdelay 12"]
               + tiro(LKe("Escopeta"), impacto=LKe("Explosion"), se="SE_M_SELF_DESTRUCT", n=8)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 4, 0, 10, 1"] + sin_tinte(ATQ, "RGB(31, 20, 4)", 6))
    g += guion("OP_LkImplacable", sum([suena("SE_M_DOUBLE_SLAP") + fijo(LKe("Disparo"), ATQ, 22, -6, 3)
                                       + lineal(LKe("Disparo"), ATQ, 22, -6, RIV, 0, (k % 3 - 1) * 6, 5, 0)
                                       + ["\tdelay 2"] for k in range(7)], [])
               + ["\tdelay 4"] + fijo(LKe("Explosion"), RIV, 0, 0, 10)
               + golpe(0, 0, anim=0, sonido="SE_M_EXPLOSION", sacudida=(7, 0, 12, 1)))
    g += guion("OP_LkCobertura", fondo("RGB(10, 4, 0)", 8) + sum([suena("SE_M_EXPLOSION")
               + lineal(LKe("Escopeta"), ATQ, 20, -8 + k * 6, RIV, (k - 1) * 14, (k - 1) * 8, 7, 0) + ["\tdelay 3"]
               for k in range(3)], []) + ["\tdelay 6"]
               + fijo(LKe("Explosion"), RIV, -12, 0, 10) + fijo(LKe("Explosion"), RIV, 12, 4, 10)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 5, 0, 12, 1"]
               + golpe(0, 0, anim=0, sonido="SE_M_SELF_DESTRUCT", sacudida=(8, 0, 12, 1))
               + ["\tdelay 6"] + fondo("RGB(10, 4, 0)", 8, vuelta=True))
    g += guion("OP_LkDefensa", suena("SE_M_REFLECT") + tinte(ATQ, "RGB(31, 28, 12)", 6)
               + fijo(LKe("Onda"), ATQ, 16, -4, 14) + ["\tdelay 14"] + sin_tinte(ATQ, "RGB(31, 28, 12)", 6))
    g += guion("OP_LkPrecision", suena("SE_M_LOCK_ON") + fijo(LKe("Mira"), ATQ, 0, -6, 18)
               + tinte(ATQ, "RGB(31, 24, 4)", 6) + ["\tdelay 16"] + sin_tinte(ATQ, "RGB(31, 24, 4)", 6))
    g += guion("OP_LkCarne", suena("SE_M_MORNING_SUN") + lineal(LKe("Carne"), ATQ, 0, -40, ATQ, 6, -14, 10, 10, sobre=ATQ)
               + ["\tdelay 10", "\tcreatevisualtask AnimTask_ScaleMonAndRestore, 5, -4, -4, 12, ANIM_ATTACKER, 0"]
               + suena("SE_M_MILK_DRINK") + fijo(LKe("Cura"), ATQ, -8, -10, 14) + fijo(LKe("Cura"), ATQ, 8, -2, 14)
               + tinte(ATQ, "RGB(12, 31, 12)", 6) + ["\tdelay 14"] + sin_tinte(ATQ, "RGB(12, 31, 12)", 6))
    g += guion("OP_LkComandante", fondo("RGB(8, 0, 0)", 10) + suena("SE_M_UPROAR") + fijo(LKe("Fuego"), ATQ, 0, 8, 16)
               + tinte(ATQ, "RGB(31, 4, 4)", 6) + ["\tdelay 12"]
               + sum([suena("SE_M_EXPLOSION") + lineal(LKe("Escopeta"), ATQ, 20, -10 + (k % 3) * 8, RIV, (k % 3 - 1) * 12, (k % 2) * 10 - 5, 6, 0)
                      + ["\tdelay 3"] for k in range(6)], [])
               + ["\tdelay 4"] + fijo(LKe("Explosion"), RIV, 0, 0, 14) + fijo(LKe("Derribo"), RIV, 0, 14, 14)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 16, 1"]
               + golpe(0, 0, anim=0, sonido="SE_M_SELF_DESTRUCT", sacudida=(12, 0, 16, 1))
               + ["\tdelay 8"] + sin_tinte(ATQ, "RGB(31, 4, 4)", 6) + fondo("RGB(8, 0, 0)", 10, vuelta=True))

    # BENN BECKMAN
    MOR = "RGB(18, 6, 28)"
    g += guion("OP_BnDisparo", tiro(BNe("Disparo"), impacto=BNe("Impacto"), se="SE_M_DOUBLE_SLAP") + fijo(BNe("Humo"), ATQ, 22, -10, 10))
    g += guion("OP_BnApuntar", suena("SE_M_LOCK_ON") + fijo(BNe("Observacion"), RIV, 0, 0, 20)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 1, 0, 6, 1", "\tdelay 16"])
    g += guion("OP_BnRapido", suena("SE_M_DOUBLE_TEAM") + tiro(BNe("Disparo"), impacto=BNe("Destello"), se="SE_M_DOUBLE_SLAP", n=4))
    g += guion("OP_BnCorteTiro", suena("SE_M_RAZOR_WIND") + lineal(BNe("Viento"), ATQ, 20, -6, RIV, 0, 0, 7, 4)
               + ["\tdelay 7"] + fijo(BNe("Destello"), RIV, 0, 0, 8) + golpe(0, 0, anim=1, sonido="SE_M_CUT", sacudida=(4, 0, 8, 1)))
    g += guion("OP_BnIntimidacion", suena("SE_M_LEER") + tinte(ATQ, MOR, 6) + fijo(BNe("Presion"), RIV, 0, 4, 16)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 14, 1", "\tdelay 16"] + sin_tinte(ATQ, MOR, 6))
    g += guion("OP_BnPreciso", fijo(BNe("Observacion"), RIV, 0, 0, 12) + ["\tdelay 8"]
               + tiro(BNe("Precision"), impacto=BNe("Destello"), se="SE_M_DOUBLE_SLAP", n=5))
    g += guion("OP_BnSupresion", sum([suena("SE_M_DOUBLE_SLAP") + fijo(BNe("Disparo"), ATQ, 22, -6, 3)
                                      + lineal(BNe("Disparo"), ATQ, 22, -6, RIV, 0, 12 - k * 6, 5, 0) + ["\tdelay 3"]
                                      for k in range(4)], [])
               + ["\tdelay 4"] + fijo(LKe("Polvo"), RIV, 0, 12, 10) + golpe(0, 0, anim=1, sonido=None, sacudida=(4, 0, 8, 1)))
    g += guion("OP_BnObservacion", suena("SE_M_DETECT") + tinte(ATQ, "RGB(6, 12, 31)", 6)
               + fijo(BNe("Observacion"), ATQ, 0, -8, 14) + ["\tdelay 14"] + sin_tinte(ATQ, "RGB(6, 12, 31)", 6))
    g += guion("OP_BnDoble", tiro(BNe("Disparo"), impacto=BNe("Impacto"), se="SE_M_DOUBLE_SLAP", n=5)
               + ["\tdelay 4"] + tiro(BNe("Disparo"), impacto=BNe("Impacto"), se="SE_M_DOUBLE_SLAP", n=5))
    g += guion("OP_BnMarcado", suena("SE_M_LOCK_ON") + fijo(BNe("Observacion"), RIV, 0, 0, 10) + ["\tdelay 8"]
               + fijo(BNe("Destello"), RIV, 0, 0, 10) + tinte(RIV, MOR, 6) + ["\tdelay 10"] + sin_tinte(RIV, MOR, 6))
    g += guion("OP_BnCargado", suena("SE_M_CHARGE") + fijo(BNe("Aura"), ATQ, 0, 6, 16) + tinte(ATQ, MOR, 8) + ["\tdelay 14"]
               + tiro(BNe("Precision"), impacto=BNe("Impacto"), se="SE_M_SELF_DESTRUCT", n=8)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 4, 0, 10, 1"] + sin_tinte(ATQ, MOR, 6))
    g += guion("OP_BnContra", suena("SE_M_DETECT") + fijo(BNe("Destello"), ATQ, 10, -10, 8) + ["\tdelay 6"]
               + suena("SE_M_RAZOR_WIND") + embiste(10, 4) + lineal(BNe("Viento"), ATQ, 10, 0, RIV, 0, 0, 4, 4)
               + ["\tdelay 4"] + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(6, 0, 8, 1)))
    g += guion("OP_BnPrecision", suena("SE_M_LOCK_ON") + fijo(BNe("Observacion"), ATQ, 0, -6, 18)
               + tinte(ATQ, "RGB(6, 12, 31)", 6) + ["\tdelay 16"] + sin_tinte(ATQ, "RGB(6, 12, 31)", 6))
    g += guion("OP_BnRafagaHaki", suena("SE_M_PSYBEAM") + tinte(ATQ, MOR, 6) + fijo(BNe("Aura"), ATQ, -14, 6, 14)
               + fijo(BNe("Aura"), ATQ, 14, 6, 14) + ["\tdelay 10"] + suena("SE_M_PSYBEAM2", "SOUND_PAN_TARGET")
               + fijo(BNe("Presion"), RIV, 0, 4, 14) + fijo(BNe("Impacto"), RIV, 0, -6, 10)
               + golpe(0, 0, anim=0, sonido=None, sacudida=(6, 0, 12, 1)) + ["\tdelay 6"] + sin_tinte(ATQ, MOR, 6))
    g += guion("OP_BnConquistador", fondo("RGB(4, 0, 0)", 10) + suena("SE_M_UPROAR") + tinte(ATQ, "RGB(31, 0, 0)", 8)
               + lineal(BNe("Conquistador"), ATQ, 16, -6, RIV, 0, 0, 10, 6) + ["\tdelay 8"]
               + lineal(BNe("Conquistador"), ATQ, 16, -6, RIV, 0, 0, 10, 6) + ["\tdelay 10"]
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 6, 0, 14, 1",
                  "\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 14, 1", "\tdelay 14"]
               + sin_tinte(ATQ, "RGB(31, 0, 0)", 8) + fondo("RGB(4, 0, 0)", 10, vuelta=True))
    g += guion("OP_BnImplacable", sum([suena("SE_M_DOUBLE_SLAP") + fijo(BNe("Disparo"), ATQ, 22, -6, 3)
                                       + lineal(BNe("Disparo"), ATQ, 22, -6, RIV, 0, (k % 3 - 1) * 6, 5, 0)
                                       + ["\tdelay 2"] for k in range(7)], [])
               + ["\tdelay 4"] + fijo(BNe("Impacto"), RIV, 0, 0, 10)
               + golpe(0, 0, anim=0, sonido="SE_M_EXPLOSION", sacudida=(7, 0, 12, 1)))
    g += guion("OP_BnLejano", fijo(BNe("Observacion"), RIV, 0, 0, 10) + ["\tdelay 8"]
               + suena("SE_M_SELF_DESTRUCT") + fijo(BNe("Precision"), ATQ, 24, -6, 6)
               + lineal(BNe("Precision"), ATQ, 24, -6, RIV, 0, 0, 12, 0) + ["\tdelay 12"]
               + fijo(BNe("Destello"), RIV, 0, 0, 8) + fijo(BNe("Impacto"), RIV, 0, 0, 10)
               + golpe(0, 0, anim=0, sonido=None, sacudida=(8, 0, 10, 1)))
    g += guion("OP_BnPresion", fondo("RGB(6, 0, 10)", 8) + suena("SE_M_UPROAR") + tinte(ATQ, MOR, 8)
               + fijo(BNe("Presion"), RIV, -10, 6, 18) + fijo(BNe("Presion"), RIV, 10, 6, 18)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 18, 1", "\tdelay 18"]
               + sin_tinte(ATQ, MOR, 8) + fondo("RGB(6, 0, 10)", 8, vuelta=True))
    g += guion("OP_BnEstratega", suena("SE_M_DETECT") + fijo(BNe("Observacion"), ATQ, 0, -10, 12) + ["\tdelay 8"]
               + suena("SE_M_HARDEN") + fijo(BNe("Aura"), ATQ, 0, 8, 14) + tinte(ATQ, MOR, 6) + ["\tdelay 14"]
               + sin_tinte(ATQ, MOR, 6))
    g += guion("OP_BnInterrupcion", suena("SE_M_DOUBLE_TEAM") + fijo(BNe("Destello"), ATQ, 20, -6, 4)
               + lineal(BNe("Precision"), ATQ, 22, -6, RIV, 0, 0, 4, 0) + ["\tdelay 4"]
               + fijo(BNe("Impacto"), RIV, 0, 0, 8) + golpe(0, 0, anim=1, sonido="SE_M_EXPLOSION", sacudida=(5, 0, 8, 1)))
    g += guion("OP_BnDominio", fondo("RGB(4, 0, 8)", 10) + suena("SE_M_UPROAR") + tinte(ATQ, MOR, 8)
               + fijo(BNe("Aura"), ATQ, -14, 6, 20) + fijo(BNe("Aura"), ATQ, 14, 6, 20) + fijo(BNe("Observacion"), ATQ, 0, -14, 20)
               + ["\tdelay 16"] + suena("SE_M_SELF_DESTRUCT", "SOUND_PAN_TARGET")
               + lineal(BNe("Conquistador"), ATQ, 16, -6, RIV, 0, 0, 8, 4) + lineal(BNe("Precision"), ATQ, 22, -6, RIV, 0, 0, 8, 0)
               + ["\tdelay 8"] + fijo(BNe("Presion"), RIV, 0, 6, 16) + fijo(BNe("Impacto"), RIV, 0, -4, 12)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 16, 1"]
               + golpe(0, 0, anim=0, sonido="SE_M_EXPLOSION", sacudida=(12, 0, 16, 1))
               + ["\tdelay 8"] + sin_tinte(ATQ, MOR, 8) + fondo("RGB(4, 0, 8)", 10, vuelta=True))

    # --- YASOPP, BONK PUNCH y MONSTER con los efectos de sus láminas ---
    YAe = lambda n: "gOPYa%sSpriteTemplate" % n
    BKe = lambda n: "gOPBk%sSpriteTemplate" % n
    MOe = lambda n: "gOPMo%sSpriteTemplate" % n
    ORO, AZUL, NAR = "RGB(31, 24, 4)", "RGB(8, 14, 31)", "RGB(31, 14, 2)"

    def bala(n=7, y=-6, imp=None, se="SE_M_DOUBLE_SLAP", tx=0, ty=0):
        """Disparo del mosquete de Yasopp: fogonazo, bala y estallido en el rival."""
        return (suena(se) + fijo(YAe("Fogonazo"), ATQ, 24, y, 4)
                + lineal(YAe("Fogonazo"), ATQ, 24, y, RIV, tx, ty, n, 0) + [f"\tdelay {n}"]
                + fijo(imp or YAe("Impacto"), RIV, tx, ty, 8) + golpe(tx, ty, anim=1, sonido=None, sacudida=(4, 0, 6, 1)))

    def aura(quien, color, ida=6):
        return tinte(quien, color, ida)

    def puno(efecto="Impacto", lejos=10, dur=5, x=0, y=0, sonido="SE_M_COMET_PUNCH", sac=(6, 0, 8, 1)):
        """Bonk se lanza y el puño estalla en el rival."""
        return (suena("SE_M_TAKE_DOWN") + embiste(lejos, dur) + [f"\tdelay {dur}"]
                + fijo(BKe(efecto), RIV, x, y, 8) + golpe(x, y, anim=0, sonido=sonido, sacudida=sac))

    def zarpa(x=0, y=0, se="SE_M_SCRATCH"):
        return suena(se, "SOUND_PAN_TARGET") + fijo(MOe("Tajo"), RIV, x, y, 8) + golpe(x, y, anim=1, sonido=None, sacudida=(3, 0, 6, 1))

    def brinco(x=0, y=0):
        """Monster salta en arco hasta el rival."""
        return (suena("SE_M_JUMP_KICK") + lineal(MOe("Salto"), ATQ, 0, -10, RIV, x, y - 10, 8, 0) + ["\tdelay 8"]
                + fijo(MOe("Chispa"), RIV, x, y, 8) + golpe(x, y, anim=1, sonido="SE_M_COMET_PUNCH", sacudida=(4, 0, 6, 1)))

    # YASOPP
    g += guion("OP_YaDisparo", bala(n=5))
    g += guion("OP_YaPunteria", suena("SE_M_LOCK_ON") + fijo(YAe("Mira"), ATQ, 0, -6, 16) + aura(ATQ, ORO)
               + ["\tdelay 14"] + sin_tinte(ATQ, ORO, 6))
    g += guion("OP_YaDoble", bala(n=5, tx=-6, ty=-4) + ["\tdelay 3"] + bala(n=5, tx=6, ty=4))
    g += guion("OP_YaPaso", suena("SE_M_DOUBLE_TEAM") + fijo(YAe("Ondas"), ATQ, -10, 0, 12)
               + lineal(YAe("Estela"), ATQ, 20, 0, ATQ, -24, 0, 8, 0, sobre=ATQ)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 3, 0, 8, 1", "\tdelay 12"])
    g += guion("OP_YaImpacto", bala(n=6, imp=YAe("Bala"), se="SE_M_EXPLOSION")
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(6, 0, 8, 1)))
    g += guion("OP_YaLejano", fijo(YAe("Ojo"), ATQ, 0, -16, 10) + ["\tdelay 8"]
               + suena("SE_M_SELF_DESTRUCT") + fijo(YAe("Fogonazo"), ATQ, 24, -6, 5)
               + lineal(YAe("Bala"), ATQ, 24, -6, RIV, 0, 0, 12, 0) + ["\tdelay 12"]
               + fijo(YAe("Impacto"), RIV, 0, 0, 10) + golpe(0, 0, anim=0, sonido=None, sacudida=(6, 0, 10, 1)))
    g += guion("OP_YaMira", suena("SE_M_LOCK_ON") + fijo(YAe("Foco"), RIV, 0, 0, 18) + fijo(YAe("Mira"), RIV, 0, 0, 18)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 1, 0, 8, 1", "\tdelay 18"])
    g += guion("OP_YaRebote", suena("SE_M_DOUBLE_SLAP") + fijo(YAe("Fogonazo"), ATQ, 24, -6, 4)
               + lineal(YAe("Fogonazo"), ATQ, 24, -6, RIV, -20, -34, 6, 0) + ["\tdelay 6"]
               + suena("SE_M_VITAL_THROW", "SOUND_PAN_TARGET") + fijo(YAe("Foco"), RIV, -20, -34, 4)
               + lineal(YAe("Fogonazo"), RIV, -20, -34, RIV, 0, 0, 4, 0) + ["\tdelay 4"]
               + fijo(YAe("Impacto"), RIV, 0, 0, 8) + golpe(0, 0, anim=1, sonido=None, sacudida=(5, 0, 8, 1)))
    g += guion("OP_YaCobertura", suena("SE_M_REFLECT") + aura(ATQ, "RGB(20, 16, 10)")
               + fijo(YAe("Ondas"), ATQ, 14, -4, 14) + ["\tdelay 14"] + sin_tinte(ATQ, "RGB(20, 16, 10)", 6))
    g += guion("OP_YaRafaga", sum([suena("SE_M_DOUBLE_SLAP") + fijo(YAe("Fogonazo"), ATQ, 24, -6, 3)
                                   + lineal(YAe("Fogonazo"), ATQ, 24, -6, RIV, (k % 3 - 1) * 12, (k % 2) * 10 - 5, 5, 0)
                                   + ["\tdelay 3"] for k in range(5)], [])
               + ["\tdelay 4"] + fijo(YAe("Impacto"), RIV, -10, -6, 8) + fijo(YAe("Impacto"), RIV, 10, 6, 8)
               + golpe(0, 0, anim=1, sonido="SE_M_EXPLOSION", sacudida=(5, 0, 10, 1)))
    g += guion("OP_YaOjo", suena("SE_M_DETECT") + fijo(YAe("Ojo"), ATQ, 0, -14, 18) + aura(ATQ, ORO, 8)
               + ["\tdelay 16"] + sin_tinte(ATQ, ORO, 8))
    g += guion("OP_YaPreciso", fijo(YAe("Mira"), RIV, 0, 0, 12) + ["\tdelay 10"] + bala(n=4, imp=YAe("Bala"), se="SE_M_SELF_DESTRUCT"))
    g += guion("OP_YaEsquiva", suena("SE_M_DOUBLE_TEAM") + fijo(YAe("Ondas"), ATQ, 0, -4, 14)
               + lineal(YAe("Estela"), ATQ, -24, 6, ATQ, 24, 6, 8, 0, sobre=ATQ) + ["\tdelay 4"]
               + lineal(YAe("Estela"), ATQ, 24, -10, ATQ, -24, -10, 8, 0, sobre=ATQ)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 4, 0, 10, 1", "\tdelay 12"])
    g += guion("OP_YaMarca", suena("SE_M_LOCK_ON") + fijo(YAe("Foco"), RIV, 0, 0, 16) + ["\tdelay 6"]
               + fijo(YAe("Mira"), RIV, 0, 0, 12) + aura(RIV, "RGB(31, 6, 6)") + ["\tdelay 12"] + sin_tinte(RIV, "RGB(31, 6, 6)", 6))
    g += guion("OP_YaConcentracion", suena("SE_M_DETECT") + aura(ATQ, ORO, 8) + fijo(YAe("Ojo"), ATQ, 0, -16, 16)
               + fijo(YAe("Foco"), ATQ, 0, 2, 16) + ["\tdelay 16"] + sin_tinte(ATQ, ORO, 8))
    g += guion("OP_YaPercepcion", suena("SE_M_DETECT") + aura(ATQ, AZUL) + fijo(YAe("Ojo"), ATQ, 0, -16, 12) + ["\tdelay 10"]
               + suena("SE_M_PSYBEAM", "SOUND_PAN_TARGET") + lineal(YAe("Ondas"), ATQ, 20, -6, RIV, 0, 0, 8, 0) + ["\tdelay 8"]
               + fijo(YAe("Impacto"), RIV, 0, 0, 8) + golpe(0, 0, anim=0, sonido=None, sacudida=(5, 0, 10, 1))
               + sin_tinte(ATQ, AZUL, 6))
    g += guion("OP_YaSalva", fondo("RGB(10, 6, 0)", 8) + sum([suena("SE_M_EXPLOSION") + fijo(YAe("Fogonazo"), ATQ, 24, -10 + k * 4, 3)
               + lineal(YAe("Bala"), ATQ, 24, -10 + k * 4, RIV, (k % 3 - 1) * 14, (k % 2) * 12 - 6, 6, 0) + ["\tdelay 3"]
               for k in range(4)], []) + ["\tdelay 5"]
               + fijo(YAe("Impacto"), RIV, -12, 0, 10) + fijo(YAe("Impacto"), RIV, 12, 4, 10)
               + golpe(0, 0, anim=0, sonido="SE_M_SELF_DESTRUCT", sacudida=(8, 0, 12, 1)) + ["\tdelay 6"]
               + fondo("RGB(10, 6, 0)", 8, vuelta=True))
    g += guion("OP_YaEstelar", suena("SE_M_SELF_DESTRUCT") + fijo(YAe("Fogonazo"), ATQ, 24, -6, 5)
               + lineal(YAe("Estelar"), ATQ, 20, -6, RIV, -8, 0, 9, 0) + ["\tdelay 9"]
               + fijo(YAe("Impacto"), RIV, 0, 0, 10) + golpe(0, 0, anim=0, sonido="SE_M_EXPLOSION", sacudida=(7, 0, 10, 1)))
    g += guion("OP_YaPrediccion", suena("SE_M_DETECT") + aura(ATQ, AZUL, 8) + fijo(YAe("Ojo"), ATQ, 0, -16, 18)
               + fijo(YAe("Ondas"), ATQ, 0, 4, 18) + ["\tdelay 18"] + sin_tinte(ATQ, AZUL, 8))
    g += guion("OP_YaImpactoEstelar", fondo("RGB(2, 2, 10)", 8) + aura(ATQ, ORO) + fijo(YAe("Mira"), RIV, 0, 0, 10) + ["\tdelay 8"]
               + suena("SE_M_SELF_DESTRUCT") + lineal(YAe("Estelar"), ATQ, 20, -6, RIV, -8, 0, 8, 0) + ["\tdelay 8"]
               + fijo(YAe("Bala"), RIV, 0, 0, 10) + fijo(YAe("Impacto"), RIV, 0, 0, 12)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 5, 0, 12, 1"]
               + golpe(0, 0, anim=0, sonido="SE_M_EXPLOSION", sacudida=(9, 0, 12, 1)) + ["\tdelay 6"]
               + sin_tinte(ATQ, ORO, 6) + fondo("RGB(2, 2, 10)", 8, vuelta=True))
    g += guion("OP_YaUltimo", fondo("RGB(2, 2, 8)", 10) + suena("SE_M_DETECT") + aura(ATQ, ORO, 8)
               + fijo(YAe("Ojo"), ATQ, 0, -16, 14) + fijo(YAe("Foco"), RIV, 0, 0, 20) + fijo(YAe("Mira"), RIV, 0, 0, 20)
               + ["\tdelay 16"] + suena("SE_M_SELF_DESTRUCT") + fijo(YAe("Fogonazo"), ATQ, 24, -6, 6)
               + lineal(YAe("Estelar"), ATQ, 20, -6, RIV, -8, 0, 10, 0) + ["\tdelay 4"]
               + lineal(YAe("Bala"), ATQ, 20, -6, RIV, 0, 0, 8, 0) + ["\tdelay 8"]
               + fijo(YAe("Impacto"), RIV, -8, -6, 14) + fijo(YAe("Impacto"), RIV, 8, 6, 14)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 16, 1"]
               + golpe(0, 0, anim=0, sonido="SE_M_SELF_DESTRUCT", sacudida=(12, 0, 16, 1)) + ["\tdelay 8"]
               + sin_tinte(ATQ, ORO, 8) + fondo("RGB(2, 2, 8)", 10, vuelta=True))

    # BONK PUNCH
    g += guion("OP_BkPunetazo", puno(sonido="SE_M_COMET_PUNCH", sac=(4, 0, 6, 1)))
    g += guion("OP_BkGuardia", suena("SE_M_HARDEN") + aura(ATQ, "RGB(20, 20, 24)") + fijo(BKe("Ondas"), ATQ, 14, -4, 14)
               + ["\tdelay 14"] + sin_tinte(ATQ, "RGB(20, 20, 24)", 6))
    g += guion("OP_BkGancho", suena("SE_M_TAKE_DOWN") + embiste(10, 5) + lineal(BKe("Estela"), ATQ, 0, 8, RIV, -10, 0, 5, 0)
               + ["\tdelay 5"] + fijo(BKe("Impacto"), RIV, -6, -4, 8) + golpe(-6, -4, anim=0, sonido="SE_M_COMET_PUNCH", sacudida=(5, 0, 8, 1)))
    g += guion("OP_BkEmpuje", suena("SE_M_TAKE_DOWN") + embiste(14, 6) + lineal(BKe("Ondas"), ATQ, 10, 0, RIV, -6, 0, 6, 0)
               + ["\tdelay 6"] + fijo(BKe("Polvo"), RIV, 0, 12, 10) + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(6, 0, 8, 1)))
    g += guion("OP_BkPasoFirme", suena("SE_M_MEGA_KICK") + fijo(BKe("Polvo"), ATQ, 0, 16, 12)
               + ["\tcreatevisualtask AnimTask_ScaleMonAndRestore, 5, -3, -3, 12, ANIM_ATTACKER, 0",
                  "\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 3, 0, 8, 1"]
               + aura(ATQ, NAR) + ["\tdelay 12"] + sin_tinte(ATQ, NAR, 6))
    g += guion("OP_BkDirecto", suena("SE_M_DOUBLE_TEAM") + lineal(BKe("Estela"), ATQ, 0, 0, RIV, -12, 0, 4, 0) + embiste(12, 4)
               + ["\tdelay 4"] + fijo(BKe("Impacto"), RIV, 0, 0, 8) + golpe(0, 0, anim=0, sonido="SE_M_COMET_PUNCH", sacudida=(5, 0, 8, 1)))
    g += guion("OP_BkBloqueo", suena("SE_M_REFLECT") + aura(ATQ, "RGB(24, 24, 28)") + fijo(BKe("Ondas"), ATQ, 16, -4, 14)
               + fijo(BKe("Estallido"), ATQ, 0, 14, 12) + ["\tdelay 14"] + sin_tinte(ATQ, "RGB(24, 24, 28)", 6))
    g += guion("OP_BkDoble", puno(x=-8, y=-6, sac=(4, 0, 6, 1)) + ["\tdelay 3"] + puno(x=8, y=4, sac=(5, 0, 6, 1)))
    g += guion("OP_BkUppercut", suena("SE_M_TAKE_DOWN") + embiste(10, 5) + ["\tdelay 5"]
               + lineal(BKe("Impacto"), RIV, 0, 12, RIV, 0, -18, 6, 2) + ["\tdelay 3"]
               + golpe(0, -10, anim=0, sonido="SE_M_MEGA_KICK2", sacudida=(0, 6, 8, 1)))
    g += guion("OP_BkOnda", suena("SE_M_TAKE_DOWN") + embiste(8, 5) + ["\tdelay 3"] + suena("SE_M_PSYBEAM2", "SOUND_PAN_TARGET")
               + lineal(BKe("Ondas"), ATQ, 16, -2, RIV, -8, 0, 8, 2) + ["\tdelay 8"]
               + fijo(BKe("Impacto"), RIV, -10, 0, 8) + fijo(BKe("Impacto"), RIV, 10, 4, 8)
               + golpe(0, 0, anim=0, sonido=None, sacudida=(6, 0, 10, 1)))
    g += guion("OP_BkCarga", suena("SE_M_CHARGE") + aura(ATQ, "RGB(31, 6, 2)", 8) + fijo(BKe("Rojo"), ATQ, 0, 8, 16)
               + ["\tcreatevisualtask AnimTask_ScaleMonAndRestore, 5, -4, -4, 12, ANIM_ATTACKER, 0", "\tdelay 16"]
               + sin_tinte(ATQ, "RGB(31, 6, 2)", 8))
    g += guion("OP_BkContra", suena("SE_M_REFLECT") + fijo(BKe("Ondas"), ATQ, 14, -4, 8) + ["\tdelay 8"]
               + puno("Golpe", lejos=12, sonido="SE_M_MEGA_KICK", sac=(7, 0, 8, 1)))
    g += guion("OP_BkSuelo", suena("SE_M_TAKE_DOWN") + embiste(6, 4) + ["\tdelay 4"] + suena("SE_M_EARTHQUAKE", "SOUND_PAN_TARGET")
               + fijo(BKe("Estallido"), RIV, 0, 14, 14) + fijo(BKe("Escombros"), RIV, 0, 6, 14)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 6, 0, 14, 1"]
               + golpe(0, 6, anim=0, sonido=None, sacudida=(8, 0, 12, 1)))
    g += guion("OP_BkFinta", suena("SE_M_DOUBLE_TEAM") + lineal(BKe("Estela"), ATQ, 0, -12, ATQ, -24, -12, 4, 0, sobre=ATQ)
               + ["\tdelay 4"] + puno(lejos=14, dur=4))
    g += guion("OP_BkReforzado", suena("SE_M_HARDEN") + aura(ATQ, "RGB(16, 16, 20)", 6) + ["\tdelay 6"]
               + puno("Golpe", lejos=14, sonido="SE_M_MEGA_KICK2", sac=(8, 0, 10, 1)) + sin_tinte(ATQ, "RGB(16, 16, 20)", 6))
    g += guion("OP_BkSismico", fondo("RGB(8, 4, 0)", 8) + suena("SE_M_EARTHQUAKE") + embiste(6, 4) + ["\tdelay 4"]
               + fijo(BKe("Estallido"), RIV, -12, 14, 16) + fijo(BKe("Estallido"), RIV, 12, 16, 16)
               + fijo(BKe("Roca"), RIV, -6, -4, 12) + fijo(BKe("Polvo"), RIV, 8, 8, 14)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 18, 1"]
               + golpe(0, 6, anim=0, sonido="SE_M_ROCK_THROW", sacudida=(10, 0, 14, 1)) + ["\tdelay 6"]
               + fondo("RGB(8, 4, 0)", 8, vuelta=True))
    g += guion("OP_BkDobleGancho", puno("Golpe", x=-8, y=-4, sac=(6, 0, 6, 1)) + ["\tdelay 2"]
               + puno("Golpe", x=8, y=4, sonido="SE_M_MEGA_KICK2", sac=(7, 0, 8, 1)))
    g += guion("OP_BkRuptura", puno(lejos=12) + fijo(BKe("Roca"), RIV, -10, -6, 12) + fijo(BKe("Escombros"), RIV, 6, 8, 12)
               + ["\tdelay 6"] + golpe(0, 0, anim=0, sonido="SE_M_ROCK_THROW", sacudida=(6, 0, 8, 1)))
    g += guion("OP_BkColosal", fondo("RGB(10, 2, 0)", 8) + suena("SE_M_CHARGE") + fijo(BKe("Rojo"), ATQ, 0, 8, 14)
               + aura(ATQ, "RGB(31, 6, 2)") + ["\tdelay 12"]
               + puno("Golpe", lejos=16, dur=6, sonido="SE_M_MEGA_KICK2", sac=(10, 0, 12, 1))
               + fijo(BKe("Estallido"), RIV, 0, 14, 12) + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 14, 1", "\tdelay 8"]
               + sin_tinte(ATQ, "RGB(31, 6, 2)", 6) + fondo("RGB(10, 2, 0)", 8, vuelta=True))
    g += guion("OP_BkCombo", sum([suena("SE_M_COMET_PUNCH") + embiste(6, 3) + ["\tdelay 3"]
                                  + fijo(BKe("Impacto"), RIV, (k % 3 - 1) * 10, (k % 2) * 10 - 5, 5)
                                  + golpe((k % 3 - 1) * 10, (k % 2) * 10 - 5, anim=1, sonido=None, sacudida=(3, 0, 4, 1))
                                  for k in range(5)], [])
               + puno("Golpe", lejos=14, sonido="SE_M_MEGA_KICK2", sac=(9, 0, 10, 1)))
    g += guion("OP_BkSupremo", fondo("RGB(12, 0, 0)", 10) + suena("SE_M_UPROAR") + aura(ATQ, "RGB(31, 4, 0)", 8)
               + fijo(BKe("Rojo"), ATQ, 0, 8, 18) + ["\tdelay 14"] + suena("SE_M_DOUBLE_TEAM")
               + lineal(BKe("Estela"), ATQ, 0, 0, RIV, -14, 0, 5, 0) + embiste(16, 6) + ["\tdelay 6"]
               + fijo(BKe("Golpe"), RIV, 0, 0, 14) + fijo(BKe("Estallido"), RIV, 0, 14, 16) + fijo(BKe("Escombros"), RIV, 0, 4, 16)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 12, 0, 18, 1"]
               + golpe(0, 0, anim=0, sonido="SE_M_SELF_DESTRUCT", sacudida=(12, 0, 16, 1)) + ["\tdelay 8"]
               + sin_tinte(ATQ, "RGB(31, 4, 0)", 8) + fondo("RGB(12, 0, 0)", 10, vuelta=True))

    # MONSTER
    g += guion("OP_MoAranazo", suena("SE_M_TAKE_DOWN") + embiste(8, 4) + ["\tdelay 4"] + zarpa())
    g += guion("OP_MoSalto", brinco())
    g += guion("OP_MoMordisco", suena("SE_M_TAKE_DOWN") + embiste(10, 4) + ["\tdelay 4"] + suena("SE_M_BITE", "SOUND_PAN_TARGET")
               + fijo(MOe("Impacto"), RIV, 0, -4, 8) + golpe(0, -4, anim=0, sonido=None, sacudida=(5, 0, 8, 1)))
    g += guion("OP_MoColetazo", suena("SE_M_TAIL_WHIP") + embiste(6, 4) + ["\tdelay 4"] + fijo(MOe("Tajo"), RIV, 0, 8, 10)
               + aura(RIV, "RGB(10, 10, 16)") + ["\tdelay 8"] + sin_tinte(RIV, "RGB(10, 10, 16)", 6))
    g += guion("OP_MoAgilidad", suena("SE_M_DOUBLE_TEAM") + lineal(MOe("Estela"), ATQ, -24, 6, ATQ, 24, 6, 6, 0, sobre=ATQ)
               + ["\tdelay 3"] + lineal(MOe("Estela"), ATQ, 24, -6, ATQ, -24, -6, 6, 0, sobre=ATQ)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 4, 0, 10, 1", "\tdelay 12"])
    g += guion("OP_MoVoltereta", fijo(MOe("Espiral"), ATQ, 0, -6, 8) + ["\tdelay 6"] + brinco(0, -4))
    g += guion("OP_MoGrito", suena("SE_M_SCREECH") + lineal(BKe("Ondas"), ATQ, 16, -10, RIV, 0, -4, 10, 2)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 12, 1", "\tdelay 12"])
    g += guion("OP_MoZarpazo", suena("SE_M_TAKE_DOWN") + embiste(10, 4) + ["\tdelay 4"] + zarpa(-6, -6) + ["\tdelay 3"]
               + zarpa(6, 6, "SE_M_RAZOR_WIND"))
    g += guion("OP_MoFinta", suena("SE_M_DOUBLE_TEAM") + fijo(MOe("Nube"), ATQ, 0, 8, 10)
               + lineal(MOe("Estela"), ATQ, 0, 0, RIV, -10, 0, 5, 0) + ["\tdelay 5"]
               + fijo(MOe("Impacto"), RIV, 0, 0, 8) + golpe(0, 0, anim=1, sonido="SE_M_COMET_PUNCH", sacudida=(4, 0, 6, 1)))
    g += guion("OP_MoRebote", sum([suena("SE_M_JUMP_KICK") + fijo(MOe("Salto"), RIV, (k - 1) * 18, -14 + k * 4, 6) + ["\tdelay 4"]
                                   for k in range(3)], []) + fijo(MOe("Impacto"), RIV, 0, 0, 8)
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(5, 0, 8, 1)))
    g += guion("OP_MoVeloz", suena("SE_M_DOUBLE_TEAM") + lineal(MOe("Estela"), ATQ, 0, 0, RIV, -10, 0, 3, 0) + embiste(12, 3)
               + ["\tdelay 3"] + fijo(MOe("Golpe"), RIV, 0, 0, 8) + golpe(0, 0, anim=0, sonido="SE_M_COMET_PUNCH", sacudida=(5, 0, 8, 1)))
    g += guion("OP_MoPatada", brinco(0, -6) + zarpa(0, 4, "SE_M_MEGA_KICK"))
    g += guion("OP_MoAcrobacia", fijo(MOe("Espiral"), ATQ, 0, -6, 8) + fijo(MOe("Salto"), ATQ, 0, -18, 8) + ["\tdelay 6"]
               + brinco(-8, -4) + zarpa(8, 4, "SE_M_RAZOR_WIND"))
    g += guion("OP_MoDistraccion", suena("SE_M_SWAGGER") + fijo(MOe("Huella"), RIV, -10, -6, 12) + ["\tdelay 4"]
               + fijo(MOe("Huella"), RIV, 10, 6, 12) + fijo(MOe("Espiral"), RIV, 0, -16, 14)
               + aura(RIV, "RGB(31, 8, 8)") + ["\tdelay 12"] + sin_tinte(RIV, "RGB(31, 8, 8)", 6))
    g += guion("OP_MoPuno", suena("SE_M_TAKE_DOWN") + embiste(12, 5) + ["\tdelay 5"] + fijo(MOe("Golpe"), RIV, 0, 0, 10)
               + golpe(0, 0, anim=0, sonido="SE_M_COMET_PUNCH", sacudida=(7, 0, 8, 1)))
    g += guion("OP_MoSaltoDoble", brinco(-10, 0) + ["\tdelay 2"] + brinco(10, 4))
    g += guion("OP_MoGiro", suena("SE_M_SWIFT") + fijo(MOe("Espiral"), ATQ, 0, 0, 10)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 2, 0, 8, 1", "\tdelay 8"]
               + embiste(12, 4) + ["\tdelay 4"] + zarpa(-6, 0) + fijo(MOe("Golpe"), RIV, 4, 4, 8)
               + golpe(4, 4, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(6, 0, 8, 1)))
    g += guion("OP_MoCarrera", suena("SE_M_DOUBLE_TEAM") + fijo(MOe("Nube"), ATQ, -8, 10, 12)
               + lineal(MOe("Estela"), ATQ, 0, 4, RIV, -10, 4, 6, 0) + embiste(16, 6) + ["\tdelay 6"]
               + fijo(MOe("Golpe"), RIV, 0, 0, 10) + fijo(MOe("Nube"), RIV, 0, 12, 12)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 4, 0, 10, 1"]
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK2", sacudida=(8, 0, 10, 1)))
    g += guion("OP_MoCombo", sum([zarpa((k % 3 - 1) * 10, (k % 2) * 10 - 5, "SE_M_SCRATCH" if k % 2 else "SE_M_BITE")
                                  + fijo(MOe("Chispa"), RIV, (1 - k % 3) * 8, 4, 4) + ["\tdelay 2"] for k in range(5)], [])
               + fijo(MOe("Golpe"), RIV, 0, 0, 10) + golpe(0, 0, anim=0, sonido="SE_M_COMET_PUNCH", sacudida=(8, 0, 10, 1)))
    g += guion("OP_MoEmbestida", suena("SE_M_TAKE_DOWN") + lineal(MOe("Estela"), ATQ, 0, 0, RIV, -12, 0, 5, 0) + embiste(18, 6)
               + ["\tdelay 6"] + fijo(MOe("Golpe"), RIV, 0, 0, 10) + fijo(MOe("Nube"), RIV, 0, 12, 12)
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK2", sacudida=(9, 0, 10, 1)))
    g += guion("OP_MoFuria", fondo("RGB(12, 2, 0)", 10) + suena("SE_M_UPROAR") + aura(ATQ, "RGB(31, 6, 0)", 8)
               + fijo(MOe("Espiral"), ATQ, 0, -8, 14) + fijo(BKe("Rojo"), ATQ, 0, 8, 14) + ["\tdelay 12"]
               + sum([zarpa((k % 3 - 1) * 12, (k % 2) * 12 - 6, "SE_M_RAZOR_WIND") + ["\tdelay 2"] for k in range(4)], [])
               + brinco(0, 0) + fijo(MOe("Golpe"), RIV, 0, 0, 14)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 16, 1"]
               + golpe(0, 0, anim=0, sonido="SE_M_SELF_DESTRUCT", sacudida=(12, 0, 16, 1)) + ["\tdelay 8"]
               + sin_tinte(ATQ, "RGB(31, 6, 0)", 8) + fondo("RGB(12, 2, 0)", 10, vuelta=True))

    # SEÑOR DE LA COSTA (efectos de su lámina: salpicadura, mordisco, onda de agua)
    SCe = lambda n: "gOPSc%sSpriteTemplate" % n
    HGe = lambda n: "gOPHg%sSpriteTemplate" % n
    MARC, ROJO_SC = "RGB(4, 10, 26)", "RGB(31, 4, 2)"

    def fauces(x=0, y=0, se="SE_M_BITE", sac=(4, 0, 8, 1)):
        """Las fauces del rey marino: se abren sobre el rival y se cierran."""
        return (suena("SE_M_TAKE_DOWN") + embiste(8, 4) + ["\tdelay 3"] + fijo(SCe("Fauces"), RIV, x, y - 4, 8)
                + ["\tdelay 6"] + suena(se, "SOUND_PAN_TARGET") + fijo(SCe("Cierra"), RIV, x, y, 8)
                + golpe(x, y, anim=1, sonido=None, sacudida=sac))

    def agua(n=8, y=0, se="SE_M_SURF"):
        """Salpicadura que sale del rey marino y rompe en el rival."""
        return (suena(se) + fijo(SCe("Gota"), ATQ, 16, 10, 6) + lineal(SCe("Gota"), ATQ, 16, 6, RIV, 0, y, n, 0)
                + [f"\tdelay {n}"] + fijo(SCe("Salpica"), RIV, 0, y + 4, 10)
                + golpe(0, y, anim=1, sonido="SE_M_WATERFALL", sacudida=(4, 0, 6, 1)))

    def ola(grande=False, ambos=False, ida=8):
        """Onda de agua que se abre bajo el rival (oleaje)."""
        pl = SCe("Oleaje" if grande else "Ola")
        o = suena("SE_M_SURF") + lineal(SCe("Ola"), ATQ, 10, 16, RIV, 0, 16, ida, 0) + [f"\tdelay {ida}"]
        o += fijo(pl, RIV, 0, 14, 14) + fijo(SCe("Salpica"), RIV, -10, 2, 10) + fijo(SCe("Salpica"), RIV, 10, 4, 10)
        if ambos:
            o += fijo(pl, RIV, 0, -6, 10)
        return o + golpe(0, 4, anim=0, sonido="SE_M_WATERFALL", sacudida=(6, 0, 10, 1))

    g += guion("OP_ScMordisco", fauces())
    g += guion("OP_ScColetazo", suena("SE_M_TAIL_WHIP") + fijo(SCe("Gota"), ATQ, -16, 10, 10)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 3, 0, 8, 1", "\tdelay 8"]
               + fijo(SCe("Salpica"), ATQ, -12, 6, 10) + ["\tdelay 8"])
    g += guion("OP_ScSalpicadura", agua())
    g += guion("OP_ScGrunido", suena("SE_M_LEER") + fijo(SCe("Fauces"), ATQ, 10, -10, 16)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 10, 1", "\tdelay 16"])
    g += guion("OP_ScEmbestida", suena("SE_M_TAKE_DOWN") + lineal(SCe("Gota"), ATQ, 0, 12, RIV, -10, 12, 5, 0) + embiste(16, 6)
               + ["\tdelay 6"] + fijo(SCe("Salpica"), RIV, 0, 6, 10) + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(6, 0, 8, 1)))
    g += guion("OP_ScOleaje", ola(ambos=True))
    g += guion("OP_ScSumergirse", suena("SE_M_DIVE") + fijo(SCe("Ola"), ATQ, 0, 14, 16) + fijo(SCe("Salpica"), ATQ, 0, 6, 12)
               + aura(ATQ, MARC, 8) + ["\tdelay 16"] + sin_tinte(ATQ, MARC, 8))
    g += guion("OP_ScGolpeCola", suena("SE_M_TAIL_WHIP") + embiste(10, 5) + ["\tdelay 4"]
               + lineal(SCe("Gota"), RIV, -20, -6, RIV, 10, 4, 5, 0) + ["\tdelay 5"] + fijo(SCe("Salpica"), RIV, 4, 4, 10)
               + golpe(4, 0, anim=0, sonido="SE_M_VITAL_THROW", sacudida=(6, 0, 8, 1)))
    g += guion("OP_ScDentellada", fauces(-4, -4, sac=(6, 0, 10, 1)) + fijo("gOPEstrellaSpriteTemplate", RIV, 6, -8, 8) + ["\tdelay 6"])
    g += guion("OP_ScCargaAcuatica", suena("SE_M_SURF") + lineal(SCe("Oleaje"), ATQ, 0, 14, RIV, -10, 14, 6, 0) + embiste(18, 6)
               + ["\tdelay 6"] + fijo(SCe("Salpica"), RIV, 0, 4, 10) + golpe(0, 0, anim=0, sonido="SE_M_WATERFALL", sacudida=(7, 0, 8, 1)))
    g += guion("OP_ScRemolino", suena("SE_M_WHIRLPOOL", "SOUND_PAN_TARGET") + fijo(SCe("Ola"), RIV, 0, 12, 10) + ["\tdelay 4"]
               + fijo(SCe("Oleaje"), RIV, 0, 8, 16) + fijo(SCe("Ola"), RIV, 0, -2, 14)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 14, 1", "\tdelay 14"])
    g += guion("OP_ScOleada", fondo(MARC, 8) + ola(True, True) + ["\tdelay 4"] + fondo(MARC, 8, vuelta=True))
    g += guion("OP_ScAgitacion", suena("SE_M_DRAGON_RAGE") + aura(ATQ, "RGB(8, 16, 31)", 6) + fijo(SCe("Ola"), ATQ, 0, 14, 14)
               + fijo(SCe("Salpica"), ATQ, -14, 4, 10) + fijo(SCe("Salpica"), ATQ, 14, 4, 10)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_ATTACKER, 2, 0, 12, 1", "\tdelay 14"]
               + sin_tinte(ATQ, "RGB(8, 16, 31)", 6))
    g += guion("OP_ScAcecho", suena("SE_M_LEER") + aura(ATQ, ROJO_SC, 4) + fijo(SCe("Cierra"), ATQ, 8, -10, 16) + ["\tdelay 14"]
               + sin_tinte(ATQ, ROJO_SC, 4))
    g += guion("OP_ScMordidaFeroz", aura(ATQ, ROJO_SC, 4) + fauces(0, 0, "SE_M_BITE", sac=(8, 0, 12, 1))
               + fijo(SCe("Salpica"), RIV, 0, 10, 8) + ["\tdelay 4"] + sin_tinte(ATQ, ROJO_SC, 4))
    g += guion("OP_ScBarrido", suena("SE_M_TAIL_WHIP") + embiste(10, 6) + ["\tdelay 4"]
               + lineal(SCe("Oleaje"), RIV, -30, 12, RIV, 30, 12, 8, 0) + ["\tdelay 8"]
               + fijo(SCe("Salpica"), RIV, -12, 4, 8) + fijo(SCe("Salpica"), RIV, 12, 4, 8)
               + golpe(0, 4, anim=0, sonido="SE_M_WATERFALL", sacudida=(8, 0, 10, 1)))
    g += guion("OP_ScTifon", fondo(MARC, 10) + suena("SE_M_GUST") + fijo(SCe("Oleaje"), RIV, 0, 14, 20) + fijo(SCe("Ola"), RIV, 0, 0, 18)
               + fijo(SCe("Ola"), RIV, 0, -14, 16) + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 18, 1", "\tdelay 6"]
               + suena("SE_M_WHIRLPOOL", "SOUND_PAN_TARGET") + ["\tdelay 14"] + fondo(MARC, 10, vuelta=True))
    g += guion("OP_ScEmbestidaMarina", fondo(MARC, 8) + suena("SE_M_DIVE") + fijo(SCe("Ola"), ATQ, 0, 14, 10) + ["\tdelay 8"]
               + lineal(SCe("Oleaje"), ATQ, 0, 12, RIV, -8, 12, 6, 0) + embiste(20, 6) + ["\tdelay 6"]
               + fijo(SCe("Salpica"), RIV, -8, 2, 12) + fijo(SCe("Salpica"), RIV, 8, 6, 12)
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK2", sacudida=(10, 0, 12, 1)) + fondo(MARC, 8, vuelta=True))
    g += guion("OP_ScOleajeGigante", fondo(MARC, 10) + ola(True, True, 10) + fijo(SCe("Oleaje"), RIV, 0, -16, 12)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 8, 0, 16, 1", "\tdelay 10"]
               + fondo(MARC, 10, vuelta=True))
    g += guion("OP_ScFauces", fondo("RGB(10, 0, 0)", 8) + fijo(SCe("Fauces"), RIV, 0, -10, 14) + suena("SE_M_LEER") + ["\tdelay 10"]
               + fauces(0, 0, "SE_M_BITE", sac=(10, 0, 14, 1)) + ["\tdelay 4"] + fondo("RGB(10, 0, 0)", 8, vuelta=True))
    g += guion("OP_ScFuria", fondo(MARC, 12) + suena("SE_M_DRAGON_RAGE") + aura(ATQ, ROJO_SC, 6)
               + fijo(SCe("Ola"), ATQ, 0, 14, 14) + ["\tdelay 10"] + ola(True, True, 8)
               + fauces(0, 0, "SE_M_BITE", sac=(12, 0, 16, 1))
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 18, 1", "\tdelay 10"]
               + sin_tinte(ATQ, ROJO_SC, 6) + fondo(MARC, 12, vuelta=True))

    # HIGUMA (efectos de su lámina: cortes, desplazamiento y efectos característicos)
    def sablazo(pl="Tajo", x=0, y=0, lejos=8, se="SE_M_CUT", sac=(4, 0, 6, 1)):
        return (suena(se) + embiste(lejos, 5) + ["\tdelay 3"] + fijo(HGe(pl), RIV, x, y, 10)
                + golpe(x, y, anim=2, sonido=None, sacudida=sac))

    def carrera(lejos=14, dur=5):
        return (suena("SE_M_DOUBLE_TEAM") + lineal(HGe("Carrera"), ATQ, 0, 0, RIV, -16, 0, dur, 0)
                + embiste(lejos, dur) + [f"\tdelay {dur}"])

    g += guion("OP_HgTajo", sablazo("Tajito"))
    g += guion("OP_HgEmpujon", suena("SE_M_TAKE_DOWN") + lineal(HGe("Rafaga"), ATQ, 0, 0, RIV, -12, 0, 4, 0) + embiste(12, 5)
               + ["\tdelay 5"] + fijo(HGe("Polvo"), RIV, 0, 12, 10) + golpe(0, 0, anim=0, sonido="SE_M_COMET_PUNCH", sacudida=(5, 0, 6, 1)))
    g += guion("OP_HgIntimidar", suena("SE_M_LEER") + aura(ATQ, "RGB(16, 0, 4)", 6) + fijo(HGe("Destello"), ATQ, 10, -16, 14)
               + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 10, 1", "\tdelay 14"]
               + sin_tinte(ATQ, "RGB(16, 0, 4)", 6))
    g += guion("OP_HgGuardia", suena("SE_M_HARDEN") + fijo(HGe("Media"), ATQ, 12, -4, 14) + aura(ATQ, "RGB(20, 20, 24)", 6)
               + ["\tdelay 14"] + sin_tinte(ATQ, "RGB(20, 20, 24)", 6))
    g += guion("OP_HgGolpeBajo", carrera(12, 4) + fijo(HGe("Destello"), RIV, 0, 8, 8)
               + golpe(0, 8, anim=0, sonido="SE_M_COMET_PUNCH", sacudida=(5, 0, 8, 1)))
    g += guion("OP_HgEstocada", suena("SE_M_DOUBLE_TEAM") + embiste(14, 5) + lineal(HGe("Corte"), ATQ, 10, 0, RIV, -4, 0, 5, 0)
               + ["\tdelay 5"] + fijo(HGe("Destello"), RIV, 0, 0, 8) + golpe(0, 0, anim=2, sonido="SE_M_HORN_ATTACK", sacudida=(5, 0, 6, 1)))
    g += guion("OP_HgFinta", suena("SE_M_DOUBLE_TEAM") + lineal(HGe("Rafaga"), ATQ, 0, -10, ATQ, -24, -10, 4, 0, sobre=ATQ)
               + ["\tdelay 4"] + sablazo("Tajo", 6, -4, 14))
    g += guion("OP_HgCorteLateral", suena("SE_M_RAZOR_WIND") + embiste(10, 5) + ["\tdelay 3"]
               + lineal(HGe("Media"), RIV, -20, 0, RIV, 16, 0, 6, 0) + ["\tdelay 6"] + golpe(0, 0, anim=2, sonido="SE_M_CUT", sacudida=(6, 0, 8, 1)))
    g += guion("OP_HgPatada", suena("SE_M_TAKE_DOWN") + embiste(12, 5) + ["\tdelay 5"] + fijo(HGe("Polvo"), RIV, 0, 10, 10)
               + fijo("gOPEstrellaSpriteTemplate", RIV, 0, -2, 8) + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK", sacudida=(6, 0, 8, 1)))
    g += guion("OP_HgDesarme", suena("SE_M_CUT") + embiste(10, 5) + ["\tdelay 3"] + fijo(HGe("Tajito"), RIV, 8, 6, 8)
               + ["\tdelay 4"] + suena("SE_M_SWORDS_DANCE", "SOUND_PAN_TARGET") + lineal(HGe("Destello"), RIV, 8, 6, RIV, 30, -24, 10, 0)
               + ["\tdelay 10"])
    g += guion("OP_HgCorteDoble", sablazo("Tajo", -6, -6) + ["\tdelay 3"] + sablazo("Media", 6, 6, 4, "SE_M_RAZOR_WIND", (6, 0, 8, 1)))
    g += guion("OP_HgEmbestida", carrera(18, 6) + fijo(HGe("Polvo"), RIV, 0, 10, 12) + fijo("gOPEstrellaSpriteTemplate", RIV, 0, 0, 8)
               + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK2", sacudida=(8, 0, 10, 1)))
    g += guion("OP_HgParada", suena("SE_M_REFLECT") + fijo(HGe("Media"), ATQ, 14, -6, 14) + fijo(HGe("Destello"), ATQ, 16, -10, 10)
               + aura(ATQ, "RGB(24, 24, 28)", 6) + ["\tdelay 14"] + sin_tinte(ATQ, "RGB(24, 24, 28)", 6))
    g += guion("OP_HgContra", suena("SE_M_SWORDS_DANCE") + fijo(HGe("Destello"), ATQ, 14, -6, 8) + ["\tdelay 8"]
               + sablazo("Media", 0, 0, 14, "SE_M_RAZOR_WIND", (7, 0, 8, 1)))
    g += guion("OP_HgTajoFuerte", aura(ATQ, "RGB(16, 0, 4)", 4) + sablazo("Viento", 0, 0, 14, "SE_M_RAZOR_WIND", (8, 0, 10, 1))
               + fijo(HGe("Tajo"), RIV, 4, 4, 8) + ["\tdelay 6"] + sin_tinte(ATQ, "RGB(16, 0, 4)", 4))
    g += guion("OP_HgPasoRapido", suena("SE_M_DOUBLE_TEAM") + lineal(HGe("Carrera"), ATQ, -20, 4, ATQ, 20, 4, 6, 0, sobre=ATQ)
               + ["\tdelay 4"] + fijo(HGe("Rafaga"), ATQ, -10, 6, 10) + ["\tdelay 10"])
    g += guion("OP_HgPomo", carrera(14, 5) + fijo("gOPEstrellaSpriteTemplate", RIV, 0, -6, 8) + fijo(HGe("Destello"), RIV, 0, -6, 8)
               + golpe(0, -6, anim=0, sonido="SE_M_VITAL_THROW2", sacudida=(7, 0, 10, 1)))
    g += guion("OP_HgCorteCruzado", suena("SE_M_RAZOR_WIND") + embiste(12, 5) + ["\tdelay 3"]
               + lineal(HGe("Corte"), RIV, -16, -16, RIV, 8, 8, 5, 0) + lineal(HGe("Viento"), RIV, 16, -16, RIV, -8, 8, 5, 0)
               + ["\tdelay 6"] + fijo(HGe("Destello"), RIV, 0, 0, 10) + golpe(0, 0, anim=2, sonido="SE_M_CUT", sacudida=(9, 0, 10, 1)))
    g += guion("OP_HgSorpresa", suena("SE_M_DOUBLE_TEAM") + lineal(HGe("Rafaga"), ATQ, 0, 0, ATQ, -20, 0, 4, 0, sobre=ATQ)
               + ["\tdelay 6"] + carrera(16, 4) + fijo(HGe("Tajo"), RIV, 0, 0, 8) + fijo(HGe("Polvo"), RIV, 0, 12, 10)
               + golpe(0, 0, anim=2, sonido="SE_M_CUT", sacudida=(8, 0, 10, 1)))
    g += guion("OP_HgCertero", fondo("RGB(2, 2, 8)", 8) + suena("SE_M_DETECT") + fijo(HGe("Destello"), RIV, 0, 0, 10) + ["\tdelay 10"]
               + carrera(16, 4) + lineal(HGe("Viento"), RIV, -24, -8, RIV, 12, 6, 5, 0) + ["\tdelay 5"]
               + fijo(HGe("Tajo"), RIV, 0, 0, 10) + golpe(0, 0, anim=2, sonido="SE_M_RAZOR_WIND", sacudida=(10, 0, 12, 1))
               + fondo("RGB(2, 2, 8)", 8, vuelta=True))
    g += guion("OP_HgBandido", fondo("RGB(12, 0, 2)", 10) + suena("SE_M_LEER") + aura(ATQ, "RGB(28, 2, 6)", 8)
               + fijo(HGe("Destello"), ATQ, 10, -14, 12) + ["\tdelay 12"] + carrera(18, 5)
               + lineal(HGe("Corte"), RIV, -16, -16, RIV, 8, 8, 4, 0) + lineal(HGe("Viento"), RIV, 16, -16, RIV, -8, 8, 4, 0)
               + ["\tdelay 4"] + fijo(HGe("Media"), RIV, 0, 0, 10) + fijo(HGe("Polvo"), RIV, 0, 14, 14)
               + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 16, 1"]
               + golpe(0, 0, anim=2, sonido="SE_M_SELF_DESTRUCT", sacudida=(12, 0, 16, 1)) + ["\tdelay 8"]
               + sin_tinte(ATQ, "RGB(28, 2, 6)", 8) + fondo("RGB(12, 0, 2)", 10, vuelta=True))

    # FASE 2: ZORO, NAMI, KOBY, HELMEPPO, MORGAN y ALVIDA (op_tools/combate/fase2_tecnicas.py)
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import fase2_tecnicas as F2
    g += F2.guiones(dict(guion=guion, fijo=fijo, lineal=lineal, golpe=golpe, embiste=embiste, suena=suena,
                         fondo=fondo, aura=aura, sin_tinte=sin_tinte))

    cab = ["@ ONE PIECE: guiones de animación propios.",
           "@ Generado por op_tools/combate/anims.py. No editar a mano.", ""]
    return "\n".join(cab + g)


NOMBRES = ["PistolaGoma", "GloboGoma", "MetralletaGoma", "LatigoGoma", "BazookaGoma", "HachaGoma",
           "CampanaGoma", "Constriccion", "Mordisco", "Culatazo", "Disparo", "Firmes", "Navajazo", "Robo",
           "Botellazo", "TragoRon", "Periodicazo",
           # técnicas de Luffy con los efectos de la lámina del usuario
           "CanonGoma", "StampGoma", "HammerGoma", "RocketGoma", "JetPistol", "JetGatling",
           "JetCannon", "GigantPistol", "GigantStamp", "KingKongGun", "DawnRocket", "JetBazooka", "GigantAxe", "ElephantGun", "LeoBazooka", "BajrangGun",
           # técnicas de Shanks
           "Corte", "Tajo", "Espadazo", "Desarme", "Agilidad", "GolpePreciso", "Provocacion", "Intimidar",
           "Embestida", "Amago", "HakiObservacion", "HakiArmadura", "CorteRojo", "TajoPresion", "HakiEmision",
           "RupturaInterna", "OndaHaki", "Kamusari", "HakiConquistador", "RedForce", "FinCombate",
           # técnicas de Lucky Roux
           "LkDisparo", "LkPlacaje", "LkEmbestida", "LkDisperso", "LkIntimidacion", "LkGolpeCuerpo", "LkRecuperacion",
           "LkApoyo", "LkCanonazo", "LkPreciso", "LkRafaga", "LkRefuerzo", "LkComida", "LkProvocacion", "LkCargado",
           "LkImplacable", "LkCobertura", "LkDefensa", "LkPrecision", "LkCarne", "LkComandante",
           # técnicas de Benn Beckman
           "BnDisparo", "BnApuntar", "BnRapido", "BnCorteTiro", "BnIntimidacion", "BnPreciso", "BnSupresion",
           "BnObservacion", "BnDoble", "BnMarcado", "BnCargado", "BnContra", "BnPrecision", "BnRafagaHaki",
           "BnConquistador", "BnImplacable", "BnLejano", "BnPresion", "BnEstratega", "BnInterrupcion", "BnDominio",
           # técnicas de Yasopp
           "YaDisparo", "YaPunteria", "YaDoble", "YaPaso", "YaImpacto", "YaLejano", "YaMira", "YaRebote", "YaCobertura",
           "YaRafaga", "YaOjo", "YaPreciso", "YaEsquiva", "YaMarca", "YaConcentracion", "YaPercepcion", "YaSalva",
           "YaEstelar", "YaPrediccion", "YaImpactoEstelar", "YaUltimo",
           # técnicas de Bonk Punch
           "BkPunetazo", "BkGuardia", "BkGancho", "BkEmpuje", "BkPasoFirme", "BkDirecto", "BkBloqueo", "BkDoble",
           "BkUppercut", "BkOnda", "BkCarga", "BkContra", "BkSuelo", "BkFinta", "BkReforzado", "BkSismico",
           "BkDobleGancho", "BkRuptura", "BkColosal", "BkCombo", "BkSupremo",
           # técnicas de Monster
           "MoAranazo", "MoSalto", "MoMordisco", "MoColetazo", "MoAgilidad", "MoVoltereta", "MoGrito", "MoZarpazo",
           "MoFinta", "MoRebote", "MoVeloz", "MoPatada", "MoAcrobacia", "MoDistraccion", "MoPuno", "MoSaltoDoble",
           "MoGiro", "MoCarrera", "MoCombo", "MoEmbestida", "MoFuria",
           # técnicas del Señor de la Costa
           "ScMordisco", "ScColetazo", "ScSalpicadura", "ScGrunido", "ScEmbestida", "ScOleaje", "ScSumergirse",
           "ScGolpeCola", "ScDentellada", "ScCargaAcuatica", "ScRemolino", "ScOleada", "ScAgitacion", "ScAcecho",
           "ScMordidaFeroz", "ScBarrido", "ScTifon", "ScEmbestidaMarina", "ScOleajeGigante", "ScFauces", "ScFuria",
           # técnicas de Higuma
           "HgTajo", "HgEmpujon", "HgIntimidar", "HgGuardia", "HgGolpeBajo", "HgEstocada", "HgFinta", "HgCorteLateral",
           "HgPatada", "HgDesarme", "HgCorteDoble", "HgEmbestida", "HgParada", "HgContra", "HgTajoFuerte",
           "HgPasoRapido", "HgPomo", "HgCorteCruzado", "HgSorpresa", "HgCertero", "HgBandido"]
# técnicas de la Fase 2 (Zoro, Nami, Koby, Helmeppo, Morgan y Alvida)
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fase2_tecnicas as _F2
NOMBRES += [n[3:] for n in _F2.NOMBRES]

if __name__ == "__main__":
    with open(SALIDA, "w") as f:
        f.write(generar())
    print("Escrito", os.path.relpath(SALIDA, RAIZ), "con", len(NOMBRES), "guiones")
