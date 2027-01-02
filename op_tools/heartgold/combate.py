#!/usr/bin/env python3
"""Combates de One-Piecemon en HeartGold: personajes (en huecos de especie), sus técnicas
(en huecos de movimiento, con la animación del movimiento del que toman el sitio), sprites,
iconos y altura en pantalla. Se ejecuta sobre la carpeta de pokeheartgold:

    python3 combate.py CARPETA

Los datos salen de las láminas del usuario (tabla de técnicas de Luffy) y de lo ya definido
para Esmeralda."""
import glob
import json
import os
import re
import shutil
import struct
import sys
import textwrap

import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import arcos
import banderas
import nsbmd
import combate_sprites as CS
import efectos
import tecnicas as T
import fieras
import paralelo
import pulsera
import textos_combate

NOMBRES_TIPO = ["NORMAL", "FIGHTING", "FLYING", "POISON", "GROUND", "ROCK", "BUG", "GHOST", "STEEL", "MYSTERY",
                "FIRE", "WATER", "GRASS", "ELECTRIC", "PSYCHIC", "ICE", "DRAGON", "DARK"]
TIPO = dict(normal=0, lucha=1, cielo=2, veneno=3, tierra=4, acero=8, fuego=10, mar=11, planta=12, rayo=13,
            haki=14, hielo=15, sombra=17)
NORMAL, LUCHA, VENENO, ACERO, AGUA, PSIQUICO, SINIESTRO = 0, 1, 3, 8, 11, 14, 17      # TYPE_*
HIELO = 15
PLANTA_T = 12
TIERRA_T = 4
CIELO, FUEGO, RAYO = 2, 10, 13
FISICO, ESTADO = 0, 2

# técnica: clave -> (movimiento que cede el sitio, nombre, tipo, potencia, precisión, PP, extra, descripción)
# extra: None (golpe normal), "multi", "flinch", "prio", "crit" o "igual" (conserva el efecto del donante)
TECNICAS = {
    "pistol": ("MACH_PUNCH", "Goma Pistol", LUCHA, 40, 100, 30, "prio", "Estira el brazo y\ngolpea antes que\nnadie."),
    "gatling": ("COMET_PUNCH", "Goma Gatling", LUCHA, 18, 100, 20, "multi", "Lluvia de puños:\ngolpea de 2 a 5\nveces."),
    "bazooka": ("MEGA_PUNCH", "Goma Bazooka", LUCHA, 85, 90, 15, None, "Estira los dos\nbrazos y golpea\ncon fuerza."),
    "bullet": ("HEADBUTT", "Goma Bullet", LUCHA, 70, 100, 15, "flinch", "Embiste como una\nbala. Puede hacer\nretroceder."),
    "jetpistol": ("BULLET_PUNCH", "Jet Pistol", LUCHA, 75, 100, 15, "prio", "Un Pistol a toda\nvelocidad. Golpea\nprimero."),
    "whip": ("LOW_KICK", "Goma Whip", LUCHA, 65, 100, 20, None, "Barre al rival\ncon la pierna\nestirada."),
    "rocket": ("TAKE_DOWN", "Goma Rocket", NORMAL, 80, 95, 15, None, "Sale disparado\ncontra el rival\ncomo un cohete."),
    "stamp": ("STOMP", "Goma Stamp", LUCHA, 75, 100, 15, "flinch", "Pisotón elástico.\nPuede hacer\nretroceder."),
    "balloon": ("PROTECT", "Goma Balloon", NORMAL, 0, 0, 10, "igual", "Se hincha como\nun globo y frena\nel golpe."),
    "sling": ("BODY_SLAM", "Goma Sling", NORMAL, 85, 100, 15, None, "Rebota y carga\ncon mucho más\nimpulso."),
    "gigant": ("HAMMER_ARM", "Gigant Pistol", LUCHA, 120, 85, 10, None, "Un Pistol con el\npuño gigante."),
    "cannon": ("SKY_UPPERCUT", "Goma Cannon", LUCHA, 90, 90, 15, None, "Golpe con gran\nretroceso de los\nbrazos."),
    "hammer": ("BRICK_BREAK", "Goma Hammer", LUCHA, 85, 95, 15, None, "Martillazo\nelástico de mucho\npoder."),
    "elephant": ("DYNAMIC_PUNCH", "Elephant Gun", LUCHA, 120, 85, 10, None, "Puñetazo enorme\ncubierto de Haki."),
    "kong": ("CLOSE_COMBAT", "Kong Gun", LUCHA, 125, 85, 10, None, "Golpe potentísimo\ncon Haki."),
    "hydra": ("ARM_THRUST", "Goma Hydra", LUCHA, 25, 100, 10, "multi", "Golpes desde\nvarios lados: de\n2 a 5 veces."),
    "meteor": ("METEOR_MASH", "Goma Meteor", LUCHA, 130, 85, 5, None, "Sube y cae con un\ngolpe elástico\ntremendo."),
    "kingkong": ("SUPERPOWER", "King Kong Gun", LUCHA, 140, 90, 5, None, "Un Kong Gun aún\nmás colosal."),
    "tornado": ("ROLLING_KICK", "Goma Tornado", LUCHA, 110, 95, 10, None, "Gira el cuerpo y\ngolpea como un\ntorbellino."),
    "sky": ("JUMP_KICK", "Goma Sky", NORMAL, 115, 95, 10, "crit", "Salta por el aire\ny ataca desde\narriba."),
    "bajrang": ("FOCUS_PUNCH", "Bajrang Gun", LUCHA, 150, 90, 5, None, "El puñetazo final,\ngigantesco y\ndevastador."),
}
EFECTO_DE = {None: "POUND", "multi": "COMET_PUNCH", "flinch": "HEADBUTT", "prio": "MACH_PUNCH", "crit": "KARATE_CHOP"}

LUFFY = [(1 if n == 0 else 5 * n, t) for n, t in enumerate(
    ["pistol", "gatling", "bazooka", "bullet", "jetpistol", "whip", "rocket", "stamp", "balloon", "sling", "gigant",
     "cannon", "hammer", "elephant", "kong", "hydra", "meteor", "kingkong", "tornado", "sky", "bajrang"])]

# especie: hueco -> dict. stats = (PS, ATQ, DEF, VEL, AT.ESP, DEF.ESP)
ESPECIES = {
    "BULBASAUR": dict(nombre="LUFFY", sprite=("luffy", "base"), alto=66, stats=(60, 80, 50, 75, 40, 45),
                      tipos=(LUCHA, LUCHA), aprende=LUFFY, evo=(20, "IVYSAUR"), exp=100, icono="luffy"),
    "IVYSAUR": dict(nombre="LUFFY G2", sprite=("luffy", "g2"), alto=66, stats=(65, 95, 60, 100, 50, 60),
                    tipos=(LUCHA, LUCHA), aprende=LUFFY, evo=(35, "VENUSAUR"), exp=140, icono="luffy_g2"),
    "VENUSAUR": dict(nombre="LUFFY G3", sprite=("luffy", "g3"), alto=74, stats=(75, 110, 75, 80, 55, 70),
                     tipos=(LUCHA, LUCHA), aprende=LUFFY, evo=(50, "CHARMANDER"), exp=180, icono="luffy_g3"),
    "CHARMANDER": dict(nombre="LUFFY G4", sprite=("luffy", "g4"), alto=74, stats=(85, 120, 95, 100, 60, 80),
                       tipos=(LUCHA, LUCHA), aprende=LUFFY, evo=(65, "CHARMELEON"), exp=210, icono="luffy_g4"),
    "CHARMELEON": dict(nombre="LUFFY G5", sprite=("luffy", "g5"), alto=74, stats=(95, 130, 100, 115, 90, 90),
                       tipos=(LUCHA, LUCHA), aprende=LUFFY, evo=None, exp=240, icono="luffy_g5"),
}


def _jefe(nombre, clave, alto, stats, tipos, exp, icono=None):
    """Un personaje con sus 21 técnicas, una cada 5 niveles."""
    return dict(nombre=nombre, sprite=(clave, "base"), alto=alto, stats=stats, tipos=tipos, exp=exp, evo=None,
                icono=icono, quien=clave)


ESPECIES.update({
    "SQUIRTLE": _jefe("HIGUMA", "higuma", 72, (55, 60, 50, 45, 30, 40), (NORMAL, ACERO), 220, "higuma"),
    "WARTORTLE": _jefe("ALVIDA", "alvida", 72, (70, 65, 60, 45, 35, 45), (NORMAL, LUCHA), 240, "alvida"),
    "BLASTOISE": _jefe("MORGAN", "morgan", 76, (80, 75, 80, 40, 35, 60), (ACERO, NORMAL), 255, "morgan"),
    "CATERPIE": _jefe("BUGGY", "buggy", 74, (80, 70, 65, 65, 70, 60), (NORMAL, NORMAL), 255),
    "METAPOD": _jefe("KURO", "kuro", 76, (80, 85, 55, 95, 40, 55), (SINIESTRO, SINIESTRO), 255),
    "BUTTERFREE": _jefe("DON KRIEG", "krieg", 76, (100, 80, 100, 35, 70, 75), (ACERO, ACERO), 255),
    "WEEDLE": _jefe("ARLONG", "arlong", 78, (105, 95, 75, 70, 75, 70), (AGUA, SINIESTRO), 255),
    "KAKUNA": _jefe("SMOKER", "smoker", 76, (110, 80, 80, 65, 90, 75), (VENENO, VENENO), 255),
    "BEEDRILL": _jefe("ZORO", "zoro", 68, (70, 100, 60, 80, 50, 55), (ACERO, LUCHA), 120, "zoro"),
    "PIDGEY": _jefe("NAMI", "nami", 68, (60, 45, 50, 90, 100, 70), (NORMAL, PSIQUICO), 120, "nami"),
    "PIDGEOTTO": _jefe("USOPP", "usopp", 70, (65, 70, 50, 75, 75, 60), (NORMAL, NORMAL), 120),
    "PIDGEOT": _jefe("SANJI", "sanji", 70, (70, 100, 55, 95, 50, 60), (LUCHA, LUCHA), 120),
})


# Monte Colubo: combates de entrenamiento (sin recompensa de tripulación)
ESPECIES.update({
    "PIKACHU": _jefe("DADAN", "dadan", 72, (75, 70, 70, 45, 35, 50), (NORMAL, NORMAL), 200),
    "RAICHU": _jefe("GARP", "garp", 76, (120, 120, 100, 80, 60, 90), (LUCHA, LUCHA), 255),
    "SANDSHREW": _jefe("ACE", "ace", 58, (55, 62, 45, 70, 50, 42), (NORMAL, NORMAL), 150),
    "SANDSLASH": _jefe("SABO", "sabo", 60, (55, 58, 50, 68, 45, 45), (NORMAL, NORMAL), 150),
})


# ---- Grand Line: Whiskey Peak ----
ESPECIES.update({
    "NIDORAN_F": _jefe("IGARAM", "igaram", 76, (110, 80, 90, 55, 95, 85), (NORMAL, NORMAL), 220),
    "NIDORINA": _jefe("MS. MONDAY", "missmonday", 76, (115, 105, 80, 55, 40, 70), (LUCHA, LUCHA), 220),
    "NIDOQUEEN": _jefe("MR. 5", "mr5", 76, (95, 90, 80, 70, 85, 70), (10, 10), 255),
    "NIDORAN_M": _jefe("VALENTINE", "valentine", 70, (85, 90, 75, 100, 80, 70), (NORMAL, 2), 230),
    "NIDORINO": _jefe("ROBIN", "robin", 76, (100, 105, 85, 90, 105, 90), (LUCHA, 12), 255),
    "NIDOKING": _jefe("MR. 9", "mr9", 70, (80, 85, 65, 80, 50, 60), (ACERO, NORMAL), 170),
    "CLEFAIRY": _jefe("RUSSELL", "russell", 72, (75, 90, 65, 70, 40, 55), (ACERO, ACERO), 160),
    "CLEFABLE": _jefe("MIRA", "mira", 70, (75, 90, 60, 80, 40, 55), (LUCHA, LUCHA), 160),
    "VULPIX": _jefe("KATO", "kato", 72, (70, 65, 55, 75, 90, 55), (ACERO, NORMAL), 160),
    "NINETALES": _jefe("VELA", "vela", 72, (65, 80, 55, 95, 60, 65), (SINIESTRO, NORMAL), 160),
    "ZUBAT": _jefe("DORRY", "dorry", 78, (130, 110, 100, 45, 60, 80), (ACERO, LUCHA), 255),
    "GOLBAT": _jefe("BROGY", "brogy", 78, (135, 112, 100, 40, 55, 80), (ACERO, NORMAL), 255),
    "ODDISH": _jefe("MR. 3", "mr3", 76, (85, 70, 90, 75, 90, 75), (NORMAL, NORMAL), 255),
    "GLOOM": _jefe("MR.3 CERA", "mr3", 76, (90, 95, 120, 45, 80, 85), (ACERO, ACERO), 255),
    "VILEPLUME": _jefe("GOLDENWEEK", "goldenweek", 68, (80, 40, 70, 80, 85, 90), (PSIQUICO, PSIQUICO), 200),
    "PARAS": _jefe("T. REX", "trex", 78, (100, 105, 70, 70, 40, 65), (SINIESTRO, NORMAL), 200),
    "PARASECT": _jefe("TRICERA", "tricera", 72, (110, 90, 105, 40, 35, 75), (4, NORMAL), 200),
    "VENONAT": _jefe("SAURÓPODO", "sauro", 80, (130, 80, 80, 30, 40, 80), (NORMAL, NORMAL), 200),
    "VENOMOTH": _jefe("PTERÁNODON", "ptero", 66, (70, 75, 55, 100, 70, 60), (2, NORMAL), 180),
    "DIGLETT": _jefe("SMILODON", "smilodon", 70, (80, 100, 60, 95, 35, 55), (SINIESTRO, NORMAL), 190),
    "DUGTRIO": _jefe("PEZ COLOSO", "pez", 80, (140, 100, 85, 40, 90, 75), (AGUA, AGUA), 230),
    "JIGGLYPUFF": _jefe("MR. 13", "mr13", 62, (70, 70, 60, 70, 65, 60), (NORMAL, NORMAL), 140),
    "WIGGLYTUFF": _jefe("MS. FRIDAY", "friday", 70, (70, 75, 55, 90, 45, 55), (2, SINIESTRO), 140),
})


# ---- Isla de Drum ----
ESPECIES.update({
    "MEOWTH": _jefe("CHOPPER", "chopper", 58, (80, 90, 80, 85, 70, 85), (NORMAL, NORMAL), 130),
    "PERSIAN": _jefe("WAPOL", "wapol", 74, (110, 100, 110, 45, 80, 80), (NORMAL, ACERO), 255),
    "PSYDUCK": _jefe("WAPOL CASA", "wapol", 78, (125, 90, 125, 35, 95, 90), (ACERO, ACERO), 255),
    "GOLDUCK": _jefe("WAPOL ARMA", "wapol", 78, (115, 115, 100, 55, 90, 80), (ACERO, NORMAL), 255),
    "MANKEY": _jefe("DALTON", "dalton", 78, (110, 110, 95, 70, 55, 80), (NORMAL, ACERO), 255),
    "PRIMEAPE": _jefe("CHESS", "chess", 78, (85, 80, 70, 90, 100, 70), (ACERO, NORMAL), 220),
    "GROWLITHE": _jefe("KUROMARIMO", "kuromarimo", 74, (95, 105, 85, 70, 50, 70), (LUCHA, LUCHA), 220),
    "ARCANINE": _jefe("CHESSMARI.", "chessmarimo", 78, (100, 110, 85, 80, 95, 80), (LUCHA, ACERO), 230),
    "POLIWAG": _jefe("LAPAHN", "lapahn", 74, (90, 95, 70, 85, 30, 60), (NORMAL, NORMAL), 190),
    "POLIWHIRL": _jefe("OSO MONTÉS", "bear", 76, (110, 100, 80, 50, 40, 70), (NORMAL, LUCHA), 200),
    "POLIWRATH": _jefe("WALKIE", "walkie", 68, (120, 85, 85, 70, 40, 80), (NORMAL, NORMAL), 200),
    "ABRA": _jefe("RENO", "reno", 68, (80, 80, 65, 85, 40, 60), (NORMAL, NORMAL), 170),
    "KADABRA": _jefe("CABRA", "cabra", 60, (70, 65, 60, 70, 40, 60), (NORMAL, NORMAL), 140),
    "ALAKAZAM": _jefe("SOLDADO", "soldado_dr", 66, (75, 75, 70, 60, 50, 55), (ACERO, NORMAL), 150),
})
# según las láminas, lo último que aprenden antes de su nivel es todo apoyo: se unen (o pelean) con ataques
ESPECIES["MEOWTH"]["llega"] = (58, ["Salto de Reno", "Puñetazo Arm", "Puño Heavy"])
ESPECIES["VILEPLUME"]["llega"] = (48, ["Colors Trap", "Color Ira"])
# Wapol es una sola persona con tres formas: mismas técnicas, tres dibujos
ESPECIES["PSYDUCK"]["sprite"] = ("wapol_casa", "base")
ESPECIES["GOLDUCK"]["sprite"] = ("wapol_arma", "base")


# ---- Alabasta ----
ESPECIES.update({
    "MACHOP": _jefe("CROCODILE", "crocodile", 80, (115, 110, 95, 85, 115, 95), (4, SINIESTRO), 255),
    "MACHOKE": _jefe("CROC ARENA", "crocodile", 80, (120, 115, 100, 95, 125, 100), (4, 4), 255),
    "MACHAMP": _jefe("MR. 1", "mr1", 78, (120, 120, 130, 60, 60, 80), (ACERO, LUCHA), 255),
    "BELLSPROUT": _jefe("MR.1 ACERO", "mr1", 78, (120, 130, 140, 60, 60, 90), (ACERO, ACERO), 255),
    "WEEPINBELL": _jefe("MS. DOUBLE", "doublefinger", 74, (100, 105, 85, 85, 80, 80), (ACERO, NORMAL), 250),
    "VICTREEBEL": _jefe("MS. PÚAS", "doublefinger", 76, (105, 115, 90, 85, 80, 85), (ACERO, ACERO), 250),
    "TENTACOOL": _jefe("BON CLAY", "bonclay", 80, (105, 110, 80, 100, 80, 80), (LUCHA, NORMAL), 250),
    "TENTACRUEL": _jefe("BON NAMI", "bonclay", 72, (105, 110, 80, 105, 80, 80), (LUCHA, NORMAL), 250),
    "GEODUDE": _jefe("MR. 4", "mr4", 78, (130, 110, 90, 40, 80, 80), (NORMAL, 10), 240),
    "GRAVELER": _jefe("MS. MERRY", "merry", 70, (100, 95, 95, 80, 60, 75), (NORMAL, 4), 230),
    "GOLEM": _jefe("MS. TOPO", "merry", 72, (110, 105, 105, 85, 60, 80), (4, 4), 230),
    "PONYTA": _jefe("LASSOO", "lassoo", 56, (90, 80, 80, 70, 95, 70), (NORMAL, NORMAL), 200),
    "RAPIDASH": _jefe("LASS. ARMA", "lassoo", 56, (95, 80, 100, 50, 105, 80), (ACERO, 10), 200),
    "SLOWPOKE": _jefe("PELL", "pell", 78, (100, 100, 80, 110, 80, 80), (2, NORMAL), 240),
    "SLOWBRO": _jefe("PELL ALADO", "pell", 80, (105, 110, 80, 120, 80, 80), (2, 2), 240),
    "MAGNEMITE": _jefe("CHAKA", "chaka", 78, (110, 115, 90, 95, 60, 75), (SINIESTRO, ACERO), 240),
    "MAGNETON": _jefe("CHACAL", "chaka", 76, (110, 120, 95, 105, 60, 80), (SINIESTRO, SINIESTRO), 240),
    "FARFETCHD": _jefe("ACE", "ace_al", 76, (100, 100, 80, 105, 120, 90), (10, 10), 255),
    "DODUO": _jefe("VIVI", "vivi", 72, (85, 80, 70, 100, 80, 85), (NORMAL, PSIQUICO), 200),
    "DODRIO": _jefe("TASHIGI", "tashigi", 74, (90, 100, 75, 90, 50, 70), (ACERO, ACERO), 220),
    "SEEL": _jefe("KOZA", "koza", 74, (95, 95, 75, 80, 50, 70), (LUCHA, NORMAL), 220),
    "DEWGONG": _jefe("KAROO", "karoo", 64, (90, 70, 70, 110, 60, 70), (2, NORMAL), 180),
    "GRIMER": _jefe("SOLDADO", "soldado_al", 72, (85, 85, 85, 60, 50, 70), (ACERO, NORMAL), 190),
    "MUK": _jefe("REBELDE", "rebelde", 72, (80, 90, 70, 70, 50, 65), (NORMAL, 4), 190),
    "SHELLDER": _jefe("DUGONG", "dugong", 62, (90, 90, 70, 60, 60, 70), (AGUA, LUCHA), 180),
    "CLOYSTER": _jefe("CAMELLO", "camello", 76, (100, 85, 70, 65, 40, 70), (4, NORMAL), 180),
    "GASTLY": _jefe("PATO", "pato", 66, (80, 85, 65, 90, 75, 65), (2, NORMAL), 180),
    "HAUNTER": _jefe("BANANAWANI", "bananawani", 76, (130, 105, 90, 45, 60, 75), (AGUA, SINIESTRO), 220),
    "GENGAR": _jefe("SANDORA", "sandora", 80, (125, 110, 95, 60, 65, 75), (4, SINIESTRO), 220),
    "ONIX": _jefe("WARUSAGI", "warusagi", 66, (75, 75, 60, 100, 60, 60), (2, SINIESTRO), 170),
    "DROWZEE": _jefe("ROBIN", "robin", 76, (85, 90, 75, 95, 115, 95), (PSIQUICO, PSIQUICO), 130),
})
# las formas: la misma persona y las mismas técnicas, con su otro dibujo
for _hueco, _dibujo in (("MACHOKE", "crocodile_arena"), ("BELLSPROUT", "mr1_acero"), ("VICTREEBEL", "puas"),
                        ("TENTACRUEL", "bon_nami"), ("GOLEM", "merry_topo"), ("RAPIDASH", "lassoo_arma"),
                        ("SLOWBRO", "pell_alado"), ("MAGNETON", "chacal")):
    ESPECIES[_hueco]["sprite"] = (_dibujo, "base")
ESPECIES["DODUO"]["llega"] = (66, ["Peacock Slasher", "Ataque Decidido"])
ESPECIES["TENTACOOL"]["llega"] = (65, ["Remolino Danza", "Patada en Arco"])
ESPECIES["TENTACRUEL"]["llega"] = (65, ["Remolino Danza", "Patada en Arco"])



# ---- Jaya ----
ESPECIES.update({
    "HORSEA": _jefe("BELLAMY", "bellamy", 78, (115, 120, 90, 110, 50, 80), (LUCHA, NORMAL), 255),
    "SEADRA": _jefe("B. RESORTE", "bellamy", 78, (115, 125, 85, 130, 50, 80), (LUCHA, LUCHA), 255),
    "GOLDEEN": _jefe("SARQUISS", "sarquiss", 80, (100, 110, 85, 100, 50, 75), (ACERO, ACERO), 250),
    "SEAKING": _jefe("CRICKET", "cricket", 76, (120, 115, 105, 70, 100, 90), (AGUA, LUCHA), 255),
    "STARYU": _jefe("MASIRA", "masira", 80, (135, 120, 95, 60, 60, 80), (LUCHA, AGUA), 250),
    "STARMIE": _jefe("SHOUJOU", "shoujou", 80, (130, 70, 85, 70, 120, 90), (NORMAL, NORMAL), 250),
    "MR_MIME": _jefe("TEACH", "teach", 80, (150, 125, 110, 60, 70, 100), (NORMAL, SINIESTRO), 255),
    "SCYTHER": _jefe("BURGESS", "burgess", 80, (130, 135, 110, 65, 50, 85), (LUCHA, LUCHA), 255),
    "JYNX": _jefe("VAN AUGUR", "augur", 78, (90, 70, 75, 115, 130, 85), (NORMAL, NORMAL), 250),
    "ELECTABUZZ": _jefe("DOC Q", "docq", 80, (100, 65, 90, 60, 115, 100), (VENENO, VENENO), 240),
    "MAGMAR": _jefe("STRONGER", "stronger", 72, (85, 80, 70, 95, 40, 70), (NORMAL, NORMAL), 180),
    "PINSIR": _jefe("P. BRUTO", "jy_bruto", 76, (100, 100, 80, 55, 40, 65), (LUCHA, NORMAL), 190),
    "TAUROS": _jefe("ESPADACHÍN", "jy_espada", 74, (85, 95, 70, 90, 40, 60), (ACERO, ACERO), 190),
    "MAGIKARP": _jefe("ARTILLERO", "jy_artillero", 72, (80, 70, 60, 80, 95, 60), (NORMAL, NORMAL), 190),
    "GYARADOS": _jefe("GRUMETE", "jy_grumete", 70, (80, 80, 65, 75, 50, 60), (NORMAL, NORMAL), 160),
    "LAPRAS": _jefe("ESCARABAJO", "escarabajo", 64, (100, 100, 120, 45, 45, 70), (PLANTA_T, ACERO), 190),
    "DITTO": _jefe("REPTIL", "reptil", 60, (80, 100, 70, 100, 45, 60), (NORMAL, SINIESTRO), 180),
    "EEVEE": _jefe("SOUTH BIRD", "southbird", 72, (80, 75, 65, 95, 75, 65), (2, NORMAL), 180),
})
ESPECIES["SEADRA"]["sprite"] = ("bellamy_resorte", "base")


# ---- Skypiea ----
ESPECIES.update({
    "VAPOREON": _jefe("ENEL", "enel", 80, (140, 110, 90, 125, 140, 100), (RAYO, RAYO), 255),
    "FLAREON": _jefe("SATORI", "satori", 72, (125, 90, 85, 70, 95, 85), (PSIQUICO, NORMAL), 240),
    "PORYGON": _jefe("SHURA", "shura", 78, (95, 115, 85, 115, 90, 75), (CIELO, ACERO), 245),
    "OMANYTE": _jefe("GEDATSU", "gedatsu", 80, (110, 100, 95, 80, 100, 85), (NORMAL, CIELO), 245),
    "OMASTAR": _jefe("OHM", "ohm", 80, (105, 130, 105, 95, 70, 90), (ACERO, LUCHA), 250),
    "KABUTO": _jefe("WYPER", "wyper", 76, (115, 125, 90, 105, 85, 85), (FUEGO, LUCHA), 255),
    "KABUTOPS": _jefe("KAMAKIRI", "kamakiri", 76, (90, 115, 75, 110, 80, 65), (FUEGO, ACERO), 230),
    "AERODACTYL": _jefe("BRAHAM", "braham", 76, (90, 80, 70, 115, 110, 70), (NORMAL, RAYO), 230),
    "SNORLAX": _jefe("GENBO", "genbo", 80, (140, 105, 100, 45, 95, 80), (LUCHA, FUEGO), 235),
    "ARTICUNO": _jefe("RAKI", "raki", 74, (85, 80, 65, 100, 105, 75), (NORMAL, NORMAL), 220),
    "ZAPDOS": _jefe("GAN FALL", "ganfall", 80, (105, 110, 115, 70, 75, 95), (ACERO, CIELO), 240),
    "MOLTRES": _jefe("PIERRE", "pierre", 70, (90, 80, 65, 100, 70, 70), (CIELO, NORMAL), 180),
    "DRAGONITE": _jefe("YAMA", "yama", 80, (150, 120, 100, 50, 60, 80), (LUCHA, LUCHA), 240),
    "MEWTWO": _jefe("HOTORI", "hotori", 66, (95, 75, 75, 80, 100, 75), (NORMAL, FUEGO), 180),
    "MEW": _jefe("KOTORI", "kotori", 66, (95, 75, 75, 85, 95, 75), (NORMAL, CIELO), 180),
    "CHIKORITA": _jefe("NOLAND", "noland", 76, (115, 120, 100, 85, 75, 95), (ACERO, NORMAL), 255),
    "BAYLEEF": _jefe("KALGARA", "kalgara", 80, (125, 135, 95, 90, 60, 80), (ACERO, LUCHA), 255),
    "MEGANIUM": _jefe("NOLA", "nola", 80, (140, 100, 90, 70, 60, 80), (NORMAL, NORMAL), 230),
    "CYNDAQUIL": _jefe("HOLY", "holy", 70, (90, 90, 70, 80, 40, 65), (NORMAL, LUCHA), 180),
    "QUILAVA": _jefe("FUZA", "fuza", 74, (90, 85, 70, 100, 90, 70), (FUEGO, CIELO), 200),
    "TYPHLOSION": _jefe("SU", "su", 52, (70, 55, 55, 95, 60, 65), (NORMAL, CIELO), 140),
    "TOTODILE": _jefe("T. CELESTE", "tiburon_cielo", 70, (90, 95, 70, 80, 45, 55), (AGUA, CIELO), 180),
    "CROCONAW": _jefe("PEZ CIELO", "pez_cielo", 66, (80, 75, 60, 90, 50, 55), (AGUA, CIELO), 160),
    "FERALIGATR": _jefe("CAMARÓN", "camaron", 80, (110, 110, 100, 55, 60, 75), (AGUA, AGUA), 210),
    "SENTRET": _jefe("EJECUTOR", "ejecutor", 72, (85, 90, 75, 70, 70, 65), (ACERO, NORMAL), 180),
    "FURRET": _jefe("EJECUTORA", "ejecutora", 72, (80, 85, 70, 90, 70, 65), (ACERO, CIELO), 180),
    "HOOTHOOT": _jefe("GUERRERO", "shandia_a", 72, (90, 95, 75, 80, 60, 65), (LUCHA, NORMAL), 180),
    "NOCTOWL": _jefe("GUERRERA", "shandia_b", 72, (80, 80, 65, 95, 80, 65), (NORMAL, LUCHA), 180),
})


# ---- Bastión Cormorán ----
ESPECIES.update({
    "LEDYBA": _jefe("JONATHAN", "jonathan", 74, (130, 120, 120, 80, 100, 100), (ACERO, NORMAL), 255),
    "LEDIAN": _jefe("DRAKE", "drake", 74, (110, 120, 105, 95, 70, 80), (ACERO, LUCHA), 250),
    "SPINARAK": _jefe("SHEPHERD", "shepherd", 74, (100, 110, 95, 95, 100, 90), (SINIESTRO, ACERO), 250),
    "ARIADOS": _jefe("CENTINELA", "centinela", 72, (90, 95, 90, 70, 60, 70), (ACERO, NORMAL), 180),
    "CROBAT": _jefe("MARINERO", "marino_nv", 70, (85, 95, 75, 80, 55, 65), (NORMAL, NORMAL), 180),
    "CHINCHOU": _jefe("OFICIAL", "oficial_nv", 74, (95, 105, 85, 85, 70, 75), (ACERO, NORMAL), 200),
    "LANTURN": _jefe("MECÁNICO", "mecanico", 72, (100, 100, 95, 55, 65, 65), (ACERO, NORMAL), 180),
    # Praderas del Anillo
    "SMOOCHUM": _jefe("PORCHE", "porche", 70, (80, 80, 65, 95, 80, 70), (PLANTA_T, NORMAL), 180),
    "CLEFFA": _jefe("HAMBURG", "hamburg", 76, (110, 110, 90, 60, 50, 60), (LUCHA, NORMAL), 200),
    "IGGLYBUFF": _jefe("PICKLES", "pickles", 76, (120, 100, 100, 40, 50, 70), (NORMAL, LUCHA), 200),
    "TOGEPI": _jefe("BIG PAN", "bigpan", 80, (125, 105, 90, 50, 60, 70), (AGUA, NORMAL), 200),
    "NATU": _jefe("CAPOTE", "capote", 68, (80, 95, 70, 95, 60, 60), (AGUA, NORMAL), 180),
    "MAREEP": _jefe("CHIQI", "chiqi", 72, (85, 100, 70, 115, 60, 60), (NORMAL, LUCHA), 200),
    "FLAAFFY": _jefe("CHIQI", "chiqi_animal", 52, (85, 110, 70, 130, 55, 60), (NORMAL, SINIESTRO), 200),
    "XATU": _jefe("FOXY", "foxy", 72, (110, 105, 90, 80, 105, 95), (NORMAL, SINIESTRO), 255),
    # Isla Duermevela: el caballito y su forma hinchada (segunda parte de la pelea)
    "AZURILL": _jefe("TATSU", "tatsu", 56, (100, 70, 90, 75, 80, 90), (AGUA, NORMAL), 255),
    "BUDEW": _jefe("TATSU", "tatsu", 76, (130, 70, 100, 50, 80, 100), (AGUA, NORMAL), 255),
    # Cala del Temporal: Kibagaeru, sus piratas, el cangrejo de Foxy y Kuzan
    "ELEKID": _jefe("KIBAGAERU", "kiba", 68, (110, 105, 90, 70, 60, 80), (NORMAL, ACERO), 255),
    "MAGBY": _jefe("BRUTO", "pira", 62, (80, 85, 65, 60, 40, 55), (NORMAL, ACERO), 170),
    "WYNAUT": _jefe("MAÑOSO", "pirb", 62, (75, 75, 60, 80, 50, 55), (NORMAL, ACERO), 170),
    "CHINGLING": _jefe("ÁGIL", "muja", 58, (70, 80, 55, 100, 40, 55), (NORMAL, ACERO), 170),
    "BONSLY": _jefe("TIRADORA", "mujb", 58, (70, 75, 55, 90, 60, 55), (NORMAL, NORMAL), 170),
    "MIME_JR": _jefe("CANGREJO", "cangrejo", 74, (110, 100, 120, 45, 70, 90), (AGUA, ACERO), 220),
    "HAPPINY": _jefe("KUZAN", "kuzan", 72, (110, 100, 95, 80, 100, 100), (HIELO, HIELO), 255),
    # Water Seven (Lucci: humano y, en la segunda parte, el híbrido leopardo)
    "MUNCHLAX": _jefe("FRANKY", "franky", 76, (120, 115, 100, 80, 80, 65), (ACERO, LUCHA), 255),
    "RIOLU": _jefe("PAULIE", "paulie", 74, (95, 100, 80, 70, 70, 95), (NORMAL, LUCHA), 220),
    "MANTYKE": _jefe("LUCCI", "lucci", 72, (95, 115, 85, 85, 80, 115), (LUCHA, SINIESTRO), 255),
    "HOPPIP": _jefe("LUCCI", "lucci_leo", 78, (110, 125, 95, 75, 80, 115), (SINIESTRO, LUCHA), 255),
    "SKIPLOOM": _jefe("KAKU", "kaku", 72, (95, 110, 85, 80, 75, 105), (LUCHA, ACERO), 220),
    "JUMPLUFF": _jefe("KALIFA", "kalifa", 72, (85, 95, 75, 90, 80, 105), (NORMAL, LUCHA), 220),
    "AIPOM": _jefe("BLUENO", "blueno", 78, (120, 105, 110, 70, 90, 55), (LUCHA, SINIESTRO), 220),
    "SUNKERN": _jefe("WANZE", "wanze", 72, (105, 95, 85, 80, 75, 80), (LUCHA, PLANTA_T), 200),
    "YANMA": _jefe("NERO", "nero", 70, (85, 100, 70, 80, 65, 110), (LUCHA, NORMAL), 200),
    "WOOPER": _jefe("T BONE", "tbone", 76, (100, 115, 95, 70, 70, 75), (ACERO, ACERO), 220),
    "MURKROW": _jefe("JERRY", "jerry", 74, (100, 105, 80, 45, 70, 85), (LUCHA, NORMAL), 200),
    # Enies Lobby
    "SKARMORY": _jefe("GARP", "garp_v", 76, (110, 110, 100, 65, 75, 85), (LUCHA, LUCHA), 255),
    "HOUNDOUR": _jefe("KOBY", "koby_v", 70, (90, 95, 85, 105, 60, 80), (LUCHA, NORMAL), 200),
    "PHANPY": _jefe("HELMEPPO", "helmeppo_v", 70, (85, 100, 80, 95, 60, 75), (ACERO, NORMAL), 190),
    "STANTLER": _jefe("BOGARD", "bogard", 76, (90, 100, 90, 90, 60, 80), (ACERO, NORMAL), 200),
    "SMEARGLE": _jefe("PUZZLE", "puzzle", 76, (95, 105, 90, 100, 70, 85), (ACERO, LUCHA), 250),
    "TYROGUE": _jefe("ACCINO", "accino", 76, (82, 68, 68, 58, 60, 60), (FUEGO, LUCHA), 255),
    "MILTANK": _jefe("ACCINO", "accino_calor", 78, (80, 74, 64, 64, 62, 68), (FUEGO, FUEGO), 255),
    "LARVITAR": _jefe("CAMPACINO", "campacino", 66, (90, 95, 85, 60, 60, 70), (LUCHA, HIELO), 190),
    "TREECKO": _jefe("BRINDO", "brindo", 66, (90, 95, 85, 60, 60, 70), (LUCHA, HIELO), 190),
    "GROVYLE": _jefe("ARBELL", "arbell", 72, (80, 90, 75, 110, 75, 75), (HIELO, NORMAL), 195),
    "SCEPTILE": _jefe("SALCHOW", "salchow", 72, (82, 95, 78, 105, 65, 75), (HIELO, LUCHA), 195),
    "TORCHIC": _jefe("HOCKERA", "hockera", 72, (80, 90, 80, 100, 85, 75), (HIELO, NORMAL), 195),
    "POOCHYENA": _jefe("DOMO", "domo", 56, (78, 78, 82, 70, 65, 75), (HIELO, NORMAL), 170),
    "MISDREAVUS": _jefe("JABRA", "jabra", 74, (100, 110, 90, 90, 60, 85), (LUCHA, SINIESTRO), 240),
    "TEDDIURSA": _jefe("JABRA", "jabra_lobo", 78, (105, 118, 90, 95, 65, 90), (SINIESTRO, LUCHA), 250),
    "SLUGMA": _jefe("LUCCI", "lucci_neg", 74, (100, 118, 88, 90, 80, 115), (LUCHA, SINIESTRO), 255),
    "SWINUB": _jefe("LUCCI", "lucci_hib", 78, (110, 126, 95, 80, 85, 115), (SINIESTRO, LUCHA), 255),
    "HERACROSS": _jefe("KAKU", "kaku_jirafa", 78, (110, 115, 90, 60, 80, 80), (LUCHA, NORMAL), 220),
    "CORSOLA": _jefe("KUMADORI", "kumadori", 76, (105, 95, 95, 60, 75, 85), (LUCHA, NORMAL), 220),
    "REMORAID": _jefe("FUKUROU", "fukurou", 72, (115, 100, 95, 60, 80, 75), (LUCHA, ACERO), 220),
    "DELIBIRD": _jefe("SPANDAM", "spandam", 72, (70, 55, 55, 45, 50, 55), (SINIESTRO, NORMAL), 160),
    "SHUCKLE": _jefe("FUNKFREED", "funkfreed", 62, (120, 110, 100, 45, 50, 65), (ACERO, NORMAL), 220),
})
for _hueco, _sabe in (("MUNCHLAX", ("Coup de Vent", "Golpe de Pistón", "Strong Hammer", "Weapons Left")),
                      ("RIOLU", ("Anzuelo y Plomo", "Lanzamiento", "Round Turn", "Cuerda Rápida")),
                      ("MANTYKE", ("Shigan", "Rankyaku", "Golpe Rápido", "Tekkai")),
                      ("HOPPIP", ("Shigan Feral", "Embate Felino", "Garra Feral", "Rankyaku")),
                      ("SKIPLOOM", ("Rankyaku", "Shigan", "Tajo Doble", "Caída de Mástil")),
                      ("JUMPLUFF", ("Látigo Doble", "Golpe de Tacón", "Círculo Látigo", "Rankyaku")),
                      ("AIPOM", ("Embate de Hierro", "Tránsito Aéreo", "Golpe de Salida", "Tekkai")),
                      ("SUNKERN", ("Ramen Kenpo", "Látigo de Ramen", "Puño con Ramen", "Lluvia de Fideos")),
                      ("YANMA", ("Rankyaku", "Patada Lateral", "Doble Rankyaku", "Golpe Fugaz")),
                      ("WOOPER", ("Tajo Cruzado", "Corte de Proa", "Corte Lejano", "Estocada")),
                      ("MURKROW", ("Uppercut", "Directo", "Doble Gancho", "Ráfaga de Jabs")),
                      ("SKARMORY", ("Puño del Amor", "Tiro de cañón", "Puño de acero", "Guardia firme")),
                      ("HOUNDOUR", ("Puño veloz", "Soru", "Doble puño", "Golpe centrado")),
                      ("PHANPY", ("Doble kukri", "Tajo giratorio", "Corte de aire", "Guardia doble")),
                      ("STANTLER", ("Corte de espada", "Estocada", "Guardia", "Paso breve")),
                      ("SMEARGLE", ("Ráfaga de cadena", "Cadena en arco", "Avance del Fénix", "Muro de cadena")),
                      ("TYROGUE", ("Atsuyaki Tamago", "Ráfaga térmica", "Gatling térmica", "Calor corporal")),
                      ("MILTANK", ("Fusión de hielo", "Onda expansiva", "Puño ardiente", "Aura de calor")),
                      ("LARVITAR", ("Deslizamiento", "Ataque gemelo", "Cruce de gemelos", "Embate")),
                      ("TREECKO", ("Paso de hielo", "Ataque gemelo", "Cruce de gemelos", "Giro")),
                      ("GROVYLE", ("Giro", "Doble giro", "Danza en pareja", "Cruce")),
                      ("SCEPTILE", ("Patada de hielo", "Giro coordinado", "Doble patinada", "Danza en pareja")),
                      ("TORCHIC", ("Tiro de pista", "Golpe de hockey", "Giro en hielo", "Ráfaga de pista")),
                      ("POOCHYENA", ("Deslizamiento", "Bola de nieve", "Escudo de nieve", "Doble tripazo")),
                      ("MISDREAVUS", ("Jusshigan", "Garra de Viento", "Patada Alta", "Tekkai")),
                      ("TEDDIURSA", ("Garras en Cruz", "Colmillo Aéreo", "Rankyaku", "Jusshigan")),
                      ("SLUGMA", ("Shigan", "Rankyaku", "Golpe Rápido", "Tekkai")),
                      ("SWINUB", ("Shigan Feral", "Embate Felino", "Garra Feral", "Rankyaku")),
                      ("CORSOLA", ("Shishi Shigan", "Látigo de Pelo", "León de Pelo", "Patada Molino")),
                      ("REMORAID", ("Jugon", "Tekkai Dama", "Hoja Aérea", "Combo de Puños")),
                      ("DELIBIRD", ("Sablazo", "Estocada Torpe", "Berrinche", "Señalar")),
                      ("SHUCKLE", ("Trompazo", "Sable Mayor", "Temblor", "Extender Sable"))):
    ESPECIES[_hueco]["sabe"] = _sabe

# (en la pelea usa cuatro concretas de las suyas, no las últimas que tocan por nivel)
ESPECIES["BUDEW"]["sprite"] = ("tatsu_g", "base")
ESPECIES["AZURILL"]["sabe"] = ("Burbuja", "Cola Espiral", "Absorción", "Sueño Breve")
ESPECIES["BUDEW"]["sabe"] = ("Giro Flotante", "Marea Mental", "Eco Perdido", "Cuerpo Inflado")

# ---- el barco fantasma (Thriller Bark) ----
ESPECIES.update({
    "WURMPLE": _jefe("BROOK", "brook", 76, (80, 105, 75, 110, 70, 80), (ACERO, NORMAL), 200),
    "LINOONE": _jefe("FRANKY", "franky", 76, (105, 110, 100, 70, 85, 75), (ACERO, LUCHA), 200),
    "SILCOON": _jefe("PERONA", "perona", 72, (70, 55, 62, 70, 80, 70), (SINIESTRO, PSIQUICO), 255),
    "BEAUTIFLY": _jefe("MORIA", "moria", 76, (85, 74, 66, 50, 74, 68), (SINIESTRO, SINIESTRO), 255),
    "CASCOON": _jefe("ABSALOM", "absalom", 74, (70, 72, 62, 66, 48, 60), (NORMAL, LUCHA), 230),
    "DUSTOX": _jefe("RYUMA", "ryuma", 74, (68, 80, 62, 80, 50, 60), (ACERO, SINIESTRO), 240),
    "LOTAD": _jefe("OARS", "oars", 78, (105, 84, 70, 35, 45, 60), (LUCHA, 4), 250),
    "LOMBRE": _jefe("KUMA", "kuma", 78, (90, 70, 80, 55, 80, 75), (2, LUCHA), 250),
    "LUDICOLO": _jefe("CINDRY", "cindry", 70, (60, 50, 60, 70, 55, 55), (SINIESTRO, NORMAL), 160),
    "SEEDOT": _jefe("JIGORO", "jigoro", 70, (62, 68, 55, 65, 40, 52), (SINIESTRO, ACERO), 170),
    "MIGHTYENA": _jefe("CERBERO", "cerbero", 72, (72, 70, 55, 72, 40, 52), (SINIESTRO, NORMAL), 170),
    "SHIFTRY": _jefe("CAP. JOHN", "john_z", 72, (68, 68, 58, 60, 50, 55), (SINIESTRO, ACERO), 180),
    "NUZLEAF": _jefe("GENERAL Z.", "general_z", 72, (72, 72, 62, 52, 40, 55), (SINIESTRO, LUCHA), 180),
    "TAILLOW": _jefe("SOLDADO Z.", "soldado_z", 70, (55, 62, 50, 55, 35, 45), (SINIESTRO, ACERO), 140),
    "URSARING": _jefe("DORAN", "doran", 70, (78, 62, 72, 70, 80, 75), (NORMAL, ACERO), 230),
    # el archipiélago de las pompas: los novatos, los veteranos y la Marina
    "SWELLOW": _jefe("LAW", "law", 72, (78, 82, 64, 80, 82, 66), (PSIQUICO, ACERO), 235),
    "WINGULL": _jefe("KID", "kid", 74, (86, 90, 74, 66, 60, 68), (ACERO, LUCHA), 235),
    "PELIPPER": _jefe("KILLER", "killer", 74, (76, 88, 66, 84, 55, 62), (ACERO, NORMAL), 225),
    "RALTS": _jefe("BONNEY", "bonney", 70, (74, 66, 62, 78, 82, 74), (PSIQUICO, NORMAL), 225),
    "KIRLIA": _jefe("HAWKINS", "hawkins", 74, (80, 76, 78, 62, 76, 74), (SINIESTRO, ACERO), 230),
    "GARDEVOIR": _jefe("X DRAKE", "x_drake", 74, (84, 84, 76, 70, 56, 66), (ACERO, TIERRA_T), 230),
    "SURSKIT": _jefe("UROUGE", "urouge", 76, (96, 88, 80, 48, 50, 70), (LUCHA, CIELO), 230),
    "MASQUERAIN": _jefe("APOO", "apoo", 74, (76, 64, 62, 80, 88, 68), (NORMAL, NORMAL), 225),
    "SHROOMISH": _jefe("BEGE", "bege", 70, (82, 70, 92, 46, 72, 80), (ACERO, NORMAL), 225),
    "BRELOOM": _jefe("RAYLEIGH", "rayleigh", 74, (88, 94, 82, 86, 78, 82), (PSIQUICO, ACERO), 250),
    "SLAKOTH": _jefe("KIZARU", "kizaru", 78, (86, 78, 76, 100, 98, 80), (RAYO, RAYO), 255),
    "VIGOROTH": _jefe("SENTOMARU", "sentomaru", 74, (94, 84, 92, 50, 62, 78), (LUCHA, ACERO), 235),
    "SLAKING": _jefe("PACIFISTA", "pacifista", 78, (96, 82, 96, 44, 84, 84), (ACERO, RAYO), 245),
    "NINCADA": _jefe("DUVAL", "duval", 74, (84, 74, 70, 58, 56, 64), (NORMAL, ACERO), 220),
    "NINJASK": _jefe("HATCHAN", "hatchan", 72, (80, 74, 68, 56, 60, 66), (AGUA, ACERO), 200),
    "WHISMUR": _jefe("MOTOBARO", "motobaro", 74, (92, 82, 68, 60, 40, 60), (NORMAL, TIERRA_T), 200),
    "LOUDRED": _jefe("BEPO", "bepo", 74, (86, 82, 72, 72, 50, 68), (LUCHA, NORMAL), 200),
})
ESPECIES["LINOONE"]["llega"] = (89, ["Coup de Vent", "Strong Hammer"])
for _hueco, _sabe in (("SWELLOW", ("Corte en ROOM", "Intercambio", "ROOM estable", "Corte cirujano")),
                      ("WINGULL", ("Puño chatarra", "Doble chatarra", "Campo magnético", "Puño imán final")),
                      ("PELIPPER", ("Giro de hojas", "Ráfaga de hojas", "Torbellino", "Giro final")),
                      ("RALTS", ("Cambio de edad", "Onda de edad", "Toque preciso", "Dominio de edad")),
                      ("KIRLIA", ("Muñeco de paja", "Corte circular", "Pasar el daño", "Impacto de paja")),
                      ("GARDEVOIR", ("Corte de hacha", "Mordisco", "Golpe de cola", "Carga dino")),
                      ("SURSKIT", ("Golpe de pilar", "Inga Zarashi", "Ráfaga de puños", "Impacto enorme")),
                      ("MASQUERAIN", ("Onda sonora", "Crescendo", "Gran armonía", "Traca final")),
                      ("SHROOMISH", ("Orden a bordo", "Troneras", "Defensa a dos", "Apoyo final")),
                      ("BRELOOM", ("Haki del rey", "Arco de espada", "Onda de aura", "Tajo veterano")),
                      ("SLAKOTH", ("Yata no Kagami", "Ama no Murakumo", "Ráfaga de luz", "Destello final")),
                      ("VIGOROTH", ("Ashigara Dokkoi", "Hachazo", "Onda de palma", "Empuje final")),
                      ("SLAKING", ("Láser de boca", "Láser doble", "Rayo de barrido", "Láser final")),
                      ("NINCADA", ("Carga de montura", "Red de equipo", "Barrido a lomos", "Carga de jinetes"))):
    ESPECIES[_hueco]["sabe"] = _sabe
for _hueco, _sabe in (("SILCOON", ("Negative Hollow", "Mini Hollow", "Ghost Rap", "Kamikaze Rap")),
                      ("BEAUTIFLY", ("Brick Bat", "Tijeras Sombra", "Doppelman", "Kage Kakumei")),
                      ("CASCOON", ("Cañón Oculto", "Zarpazo Pesado", "Invisibilidad", "Asalto Sorpresa")),
                      ("DUSTOX", ("Iai", "Silbido y Tajo", "Arco de Filo", "Bloqueo de Hoja")),
                      ("LOTAD", ("Pisotón Gigante", "Brazo Estirado", "Embestida Coloso", "Hombro de Roca")),
                      ("LOMBRE", ("Pad Ho", "Burbuja de Aire", "Palmas en Racha", "Desvío")),
                      ("URSARING", ("Espejo Noro", "Activar Resorte", "Escudo Mecánico", "Alarma Resort"))):
    ESPECIES[_hueco]["sabe"] = _sabe

# los jefes que dan bandera pelean con un 20 % más en todo: así el tope de nivel cuenta
ESPECIES["GLOOM"]["sprite"] = ("mr3cera", "base")      # la armadura: mismas técnicas, otro dibujo

ESPECIES_JEFE = ("SQUIRTLE", "WARTORTLE", "BLASTOISE", "CATERPIE", "METAPOD", "BUTTERFREE", "WEEDLE", "KAKUNA",
                 "NIDOQUEEN", "ODDISH", "GLOOM", "PERSIAN", "PSYDUCK", "GOLDUCK",
                 "MACHOP", "MACHOKE", "MACHAMP", "BELLSPROUT", "WEEPINBELL", "VICTREEBEL", "TENTACOOL",
                 "TENTACRUEL", "GEODUDE", "GRAVELER", "GOLEM", "PONYTA", "RAPIDASH", "HORSEA", "SEADRA", "GOLDEEN",
                 "VAPOREON", "FLAREON", "PORYGON", "OMANYTE", "OMASTAR", "KABUTO",
                 "LEDYBA", "LEDIAN", "SPINARAK", "XATU", "AZURILL", "BUDEW", "ELEKID", "HAPPINY",
                 "MUNCHLAX", "MANTYKE", "HOPPIP",
                 "MISDREAVUS", "TEDDIURSA", "SLUGMA", "SWINUB", "SKARMORY", "SMEARGLE", "TYROGUE", "MILTANK",
                 "SILCOON", "BEAUTIFLY", "CASCOON", "DUSTOX", "LOTAD", "LOMBRE", "URSARING",
                 "SWELLOW", "WINGULL", "PELIPPER", "RALTS", "KIRLIA", "GARDEVOIR", "SURSKIT", "MASQUERAIN",
                 "SHROOMISH", "BRELOOM", "SLAKOTH", "VIGOROTH", "SLAKING", "NINCADA", "NINJASK", "WHISMUR", "LOUDRED")
for _hueco in ESPECIES_JEFE:
    ESPECIES[_hueco]["stats"] = tuple(min(255, x * 6 // 5) for x in ESPECIES[_hueco]["stats"])
# el Nuevo Mundo: la banda crece. Cada uno pasa por nivel a su aspecto de las láminas del paquete 32, con
# sus mismas técnicas y un 12 % más de fuerza; los huecos salen del final de la lista de los arcos
NUEVO_MUNDO = (("BEEDRILL", "zoro", 74, 78), ("PIDGEOT", "sanji", 74, 78), ("PIDGEY", "nami", 75, 74),
               ("PIDGEOTTO", "usopp", 75, 76), ("MEOWTH", "chopper", 75, 64), ("DROWZEE", "robin", 76, 78),
               ("LINOONE", "franky", 76, 82), ("WURMPLE", "brook", 76, 84))
EVOLUCIONA = dict(zip((e[0] for e in NUEVO_MUNDO), arcos.RESERVADOS))
for _hueco, _quien, _nivel, _alto in NUEVO_MUNDO:
    _esp = ESPECIES[_hueco]
    ESPECIES[EVOLUCIONA[_hueco]] = dict(_esp, sprite=(_quien + "_32", "base"), alto=_alto, icono=None, evo=None,
                                        stats=tuple(min(255, x * 28 // 25) for x in _esp["stats"]))
    _esp["evo"] = (_nivel, EVOLUCIONA[_hueco])
pulsera.crecidos(EVOLUCIONA)
pulsera.especies(ESPECIES)     # los estados de la PULSERA
# los otros estados de combate que Buggy y Smoker tienen en sus láminas: son fases de su pelea (gente.py)
ESTADOS_DE_JEFE = (("RHYHORN", "CATERPIE", "BUGGY", "buggy_festival", 72),
                   ("RHYDON", "CATERPIE", "MINI BUGGY", "buggy_mini", 64),
                   ("CHANSEY", "KAKUNA", "SMOKER", "smoker_parcial", 76),
                   ("TANGELA", "KAKUNA", "HUMO TOTAL", "smoker_humo", 78),
                   ("JOLTEON", "VAPOREON", "AMARU", "amaru", 80),
                   ("DRATINI", "MOLTRES", "PIERRE C.", "pierre_caballo", 76),
                   ("DRAGONAIR", "MOLTRES", "PEGASO", "pierre_alado", 80),
                   ("EXPLOUD", "KIRLIA", "HAWKINS", "hawkins_paja", 78),
                   ("MAKUHITA", "GARDEVOIR", "X DRAKE", "x_drake_dino", 78),
                   ("HARIYAMA", "SURSKIT", "UROUGE", "urouge_big", 80))
for _hueco, _base, _nombre, _dibujo, _alto in ESTADOS_DE_JEFE:
    ESPECIES[_hueco] = dict(ESPECIES[_base], nombre=_nombre, sprite=(_dibujo, "base"), alto=_alto, icono=None)
ESPECIES_JEFE += tuple(e[0] for e in ESTADOS_DE_JEFE)
ESPECIES.update(fieras.especies())
_nuevas, _jefes = arcos.especies(TIPO)                # los paquetes 28 en adelante
assert not set(_nuevas) & set(ESPECIES), set(_nuevas) & set(ESPECIES)
for _hueco in _jefes:
    _nuevas[_hueco]["stats"] = tuple(min(255, x * 6 // 5) for x in _nuevas[_hueco]["stats"])
ESPECIES.update(_nuevas)
ESPECIES_JEFE += _jefes


# ---------------- técnicas de todos: un hueco de movimiento libre por nombre ----------------
# animaciones por clase de golpe (se van turnando dentro de cada personaje)
ANIMACIONES = {
    "corte": ["CUT", "SLASH", "NIGHT_SLASH", "X_SCISSOR", "FURY_CUTTER", "LEAF_BLADE", "PSYCHO_CUT",
              "CROSS_POISON", "SHADOW_CLAW", "METAL_CLAW"],
    "golpe": ["POUND", "MEGA_PUNCH", "STRENGTH", "HAMMER_ARM", "BODY_SLAM", "BRICK_BREAK", "FORCE_PALM",
              "DOUBLE_HIT", "BONE_CLUB", "SLAM"],
    "patada": ["DOUBLE_KICK", "MEGA_KICK", "ROLLING_KICK", "JUMP_KICK"],
    "carrera": ["QUICK_ATTACK", "TAKE_DOWN", "DOUBLE_EDGE", "EXTREME_SPEED", "HEADBUTT"],
    "final": ["GIGA_IMPACT", "CLOSE_COMBAT", "SUPERPOWER", "FOCUS_PUNCH"],
}
A_DISTANCIA = {
    "fuego": ["EMBER", "FLAME_WHEEL", "FLAMETHROWER", "FIRE_BLAST"], "mar": ["WATER_GUN", "WATER_PULSE", "SURF"],
    "hielo": ["ICY_WIND", "ICE_BEAM", "BLIZZARD"], "rayo": ["THUNDER_SHOCK", "THUNDERBOLT", "THUNDER", "DISCHARGE"],
    "cielo": ["GUST", "AIR_SLASH", "TWISTER", "AEROBLAST"], "acero": ["RAZOR_WIND", "AIR_CUTTER", "AIR_SLASH"],
    "haki": ["PSYBEAM", "AURA_SPHERE", "DARK_PULSE"], "sombra": ["SHADOW_BALL", "DARK_PULSE"],
    "normal": ["SWIFT", "HYPER_BEAM", "EGG_BOMB"], "lucha": ["AURA_SPHERE", "FOCUS_BLAST"],
    "tierra": ["ROCK_SLIDE", "ROCK_BLAST"], "planta": ["RAZOR_LEAF", "MAGICAL_LEAF", "PETAL_DANCE"],
    "veneno": ["SMOG", "SLUDGE", "SLUDGE_BOMB"],
}
BAJA = {("accuracy", 1): "SAND_ATTACK", ("accuracy", 2): "SMOKE_SCREEN", ("attack", 1): "GROWL",
        ("attack", 2): "CHARM", ("speed", 1): "SCARY_FACE", ("speed", 2): "SCARY_FACE",
        ("defense", 1): "TAIL_WHIP", ("defense", 2): "SCREECH"}
EN_CASTELLANO = {"punteria": "accuracy", "ataque": "attack", "velocidad": "speed", "defensa": "defense",
                 "defensa2": "defense", "velocidad2": "speed", "ataque2": "attack", "punteria2": "accuracy"}
SUBE = {"evasion": "DOUBLE_TEAM", "defensa": "HARDEN", "defensa2": "IRON_DEFENSE", "ataque": "MEDITATE",
        "ataque2": "SWORDS_DANCE", "velocidad": "AGILITY", "velocidad2": "AGILITY", "especial": "NASTY_PLOT"}


def _efecto(clase, precision, extra):
    """Movimiento del juego cuyo efecto tiene la técnica, y la probabilidad si lleva alguna."""
    if clase == "ESTADO":
        if "proteger" in extra:
            return "PROTECT", None
        if "confundir" in extra:
            return "CONFUSE_RAY", None
        if "dormir" in extra:
            return "HYPNOSIS", None
        if "curar" in extra:
            return "RECOVER", None
        if "purificar" in extra:
            return "REFRESH", None
        if "lluvia" in extra:
            return "RAIN_DANCE", None
        if "sol" in extra:
            return "SUNNY_DAY", None
        if "punteria" in extra:
            return "LOCK_ON", None
        if "sube" in extra:
            v = extra["sube"]
            if isinstance(v, str):
                return SUBE[v], None
            if "attack" in v:
                return ("DRAGON_DANCE" if "speed" in v else "SWORDS_DANCE" if v["attack"] > 1 else "MEDITATE"), None
            if "evasion" in v:
                return "DOUBLE_TEAM", None
            if "defense" in v:
                return ("IRON_DEFENSE" if v["defense"] > 1 else "HARDEN"), None
            if "spAtk" in v:
                return "NASTY_PLOT", None
            return "AGILITY", None
        v = extra["baja"]
        if isinstance(v, str):
            return BAJA[(EN_CASTELLANO[v], 2 if v.endswith("2") else 1)], None
        (est, n), = v.items()
        return BAJA[(est, n)], None
    for clave, mov in (("prio", "QUICK_ATTACK"), ("multi", "COMET_PUNCH"), ("doble", "DOUBLE_KICK"),
                       ("flinch", "HEADBUTT"), ("drenar", "ABSORB"), ("quemar", "EMBER"), ("congelar", "POWDER_SNOW"),
                       ("paralizar", "THUNDER_SHOCK"), ("veneno", "SLUDGE"), ("precmenos", "MUD_SLAP"),
                       ("defmenos", "CRUNCH"), ("confunde", "CONFUSION"), ("crit", "KARATE_CHOP")):
        if clave in extra:
            v = extra[clave]
            return mov, v if clave not in ("prio", "multi", "doble", "crit", "drenar") else None
    return ("SWIFT" if not precision else "POUND"), None


def _huecos(phg, ids):
    """Movimientos que el código del juego no nombra: se pueden rellenar con lo que se quiera."""
    usados = set()
    ignora = ("unk_02091880.s", "item.c", "scrcmd_move_tutor.c", "trainer_ai.c")      # solo listas
    for patron in ("src/**/*.c", "src/**/*.h", "asm/*.s", "files/battledata/script/effect_script/*.s",
                   "files/battledata/script/subscript/*.s"):
        for f in glob.glob(os.path.join(phg, patron), recursive=True):
            if os.path.basename(f) not in ignora:
                usados |= set(re.findall(r"\bMOVE_([A-Z0-9_]+)\b", open(f, errors="ignore").read()))
    propios = {t[0] for t in TECNICAS.values()}
    ocupados = {ids[n] for n in usados | propios if n in ids}
    # del 468 al 500 están las animaciones especiales del juego; a partir del 501, huecos añadidos
    return [n for n, i in sorted(ids.items(), key=lambda x: x[1])
            if i not in ocupados and (0 < i <= 467 or i >= PRIMER_NUEVO)]


PRIMER_NUEVO = 501


def _tecnicas_sin_hueco():
    """Cuántos huecos de movimiento piden las listas de técnicas de todos los personajes."""
    llaves = set()
    for esp in ESPECIES.values():
        if "quien" in esp:
            quien = esp["quien"]
            for fila in T.PERSONAJES[quien]:
                nombre = fila[1]
                llaves.add((quien, nombre) if quien in efectos.PATRONES else nombre)
    return len(llaves)


def ampliar_movimientos(phg, ids, cuantos):
    """El juego trae 467 movimientos: con tanta gente no caben, así que se añaden huecos nuevos
    (del 501 en adelante) a la tabla, los nombres, los guiones de combate y las animaciones."""
    ultimo = PRIMER_NUEVO + cuantos - 1
    for i in range(468, ultimo + 1):
        ids["OP_%04d" % i] = i
    ruta = os.path.join(phg, "include", "constants", "moves.h")
    c = open(ruta).read()
    viejo = "#define NUM_MOVES MOVE_SHADOW_FORCE"
    assert c.count(viejo) == 1
    c = c.replace(viejo, "".join("#define MOVE_OP_%04d %d\n" % (i, i) for i in range(468, ultimo + 1))
                  + "#define NUM_MOVES %d" % ultimo)
    open(ruta, "w").write(c)

    ruta, tabla, fnt = _narc(phg, "files/poketool/waza/waza_tbl.narc")
    tabla += [tabla[0]] * (ultimo + 1 - len(tabla))
    open(ruta, "wb").write(nsbmd.narc_escribir(tabla, fnt))
    ruta, anims, fnt = _narc(phg, "files/a/0/1/0")
    anims += [anims[0]] * (ultimo + 1 - len(anims))
    open(ruta, "wb").write(nsbmd.narc_escribir(anims, fnt))

    carpeta = os.path.join(phg, "files", "battledata", "script", "move_script")
    vacio = open(glob.glob(os.path.join(carpeta, "move_script_0000_*.s"))[0]).read()
    nuevos = ["move_script_%04d_Op.s" % i for i in range(468, ultimo + 1)]
    for f in nuevos:
        open(os.path.join(carpeta, f), "w").write(vacio)
    ruta = os.path.join(carpeta, "meson.build")
    c = open(ruta).read()
    i = c.index("move_seq_asm = files(")
    j = c.index("\n)", i)
    cuerpo = c[:j].rstrip().rstrip(",")
    open(ruta, "w").write(cuerpo + ",\n" + ",\n".join("    '%s'" % f for f in nuevos) + c[j:])

    for numero, por_mov in (("0749", 1), ("0750", 1), ("0751", 1), ("0003_EVERYWHERE", 3)):
        ruta = os.path.join(phg, "files", "msgdata", "msg", "msg_%s.json" % numero)
        d = json.load(open(ruta))
        base = d["messages"][0]["id"].rsplit("_", 1)[0]
        for k in range(len(d["messages"]), (ultimo + 1) * por_mov):
            d["messages"].append({"id": "%s_%05d" % (base, k), "en_US": "-"})
        json.dump(d, open(ruta, "w"), ensure_ascii=False, indent=2)

    # con tantas técnicas, sus nombres y descripciones pasan de 200 KB: la mochila, la ficha y la caja los
    # cargaban enteros y el juego se quedaba sin memoria al abrirlas. Se leen de uno en uno.
    ruta = os.path.join(phg, "src", "msgdata.c")
    c = open(ruta).read()
    firma = "MsgData *NewMsgDataFromNarc(MsgDataLoadType type, NarcId narc_id, s32 file_id, enum HeapID heapID) {\n"
    assert c.count(firma) == 1
    if "One-Piecemon" not in c:
        c = c.replace(firma, firma + "    // One-Piecemon: los textos de las técnicas (749-751) no caben enteros\n"
                      "    if (narc_id == NARC_msgdata_msg && file_id >= 749 && file_id <= 751) {\n"
                      "        type = MSGDATA_LOAD_LAZY;\n    }\n")
        open(ruta, "w").write(c)


def _al_llegar(aprende, nivel, nombres):
    """Con qué ataques aparece: el juego da las cuatro últimas aprendidas hasta su nivel, así que
    esas se repiten justo ahí. Para que la lista siga cabiendo se quitan las primeras, que a quien
    llega ya tan alto no le sirven."""
    clave = {TECNICAS[c][1]: c for _, c in aprende}
    k = sum(1 for n, _ in aprende if n <= nivel)
    return aprende[len(nombres):k] + [(nivel, clave[x]) for x in nombres] + aprende[k:]


def repartir(phg, ids):
    """Da a cada técnica un hueco y apunta en cada especie lo que aprende. Los personajes con
    lámina de efectos tienen huecos propios (su animación es la suya aunque otro llame igual a la
    técnica); los demás comparten por nombre. Devuelve
    {hueco: (tipo, clase, potencia, precisión, pp, movimiento del efecto, probabilidad,
    movimiento de la animación, nombre, descripción)} y {hueco: (personaje, número)}."""
    dibujos = {}
    libres = _huecos(phg, ids)
    por_nombre = {nombre: clave for clave, (_, nombre, *_r) in TECNICAS.items()}
    nuevas = {}
    for esp in ESPECIES.values():
        if "quien" not in esp:
            continue
        turno, aprende = {}, []
        quien = esp["quien"]
        propio = quien in efectos.PATRONES
        for n, (nivel, nombre, tipo, clase, pot, prec, pp, extra, desc, anim) in enumerate(T.PERSONAJES[quien]):
            if "multi" in extra:
                pot = min(pot, 25)       # de 2 a 5 golpes: con más potencia, un solo turno tumbaba a cualquiera
            llave = (quien, nombre) if propio else nombre
            clave = por_nombre.get(llave)
            if clave is None and not propio:            # las que los demás cogen de Buggy
                clave = por_nombre.get(("buggy", nombre))
            if clave is None:
                assert libres, "no quedan huecos de movimiento"
                hueco = libres.pop(0)
                clave = por_nombre[llave] = "t_" + hueco
                efecto, prob = _efecto(clase, prec, extra)
                if anim.isupper():
                    look = anim
                elif clase == "ESTADO":
                    look = efecto
                else:
                    lista = (A_DISTANCIA[tipo] if anim in ("lanza", "cielo") else ANIMACIONES.get(anim, ANIMACIONES["golpe"]))
                    look = lista[turno.get(anim, 0) % len(lista)]
                    turno[anim] = turno.get(anim, 0) + 1
                TECNICAS[clave] = (hueco, nombre)
                if propio:
                    dibujos[hueco] = (quien, n + 1)
                nuevas[hueco] = (TIPO[tipo], clase, pot, prec, pp, efecto, prob, look, nombre, desc)
            aprende.append((nivel, clave))
        if "llega" in esp:
            aprende = _al_llegar(aprende, *esp["llega"])
        if "sabe" in esp:
            nombres = [f[1] for f in T.PERSONAJES[quien]]
            aprende = [(1, aprende[nombres.index(n)][1]) for n in esp["sabe"]]
        esp["aprende"] = aprende
    return nuevas, dibujos


def _constantes(phg, fichero, prefijo):
    s = open(os.path.join(phg, "include", "constants", fichero)).read()
    # MOVE_ATTRIBUTE_* son campos de la tabla de movimientos, no movimientos: repiten números
    return {m[1]: int(m[2]) for m in re.finditer(r"#define %s(\w+)\s+(\d+)" % prefijo, s)
            if not m[1].startswith("ATTRIBUTE_")}


def _narc(phg, ruta):
    p = os.path.join(phg, ruta)
    datos, fnt = nsbmd.narc_leer(open(p, "rb").read())
    return p, list(datos), fnt


def _textos(phg, numero, cambios):
    p = os.path.join(phg, "files", "msgdata", "msg", "msg_%s.json" % numero)
    d = json.load(open(p))
    for i, texto in cambios.items():
        d["messages"][i]["en_US"] = texto
    json.dump(d, open(p, "w"), ensure_ascii=False, indent=2)


def movimientos(phg, ids):
    ruta, tabla, fnt = _narc(phg, "files/poketool/waza/waza_tbl.narc")
    original = list(tabla)
    nombres, mayus, desc = {}, {}, {}
    propias = [t for t in TECNICAS.values()]
    nuevas, dibujos = repartir(phg, ids)
    ruta_a, anims, fnt_a = _narc(phg, "files/a/0/1/0")        # la animación de cada movimiento
    looks = list(anims)
    carpeta = os.path.join(phg, "files", "battledata", "script", "move_script")
    guiones = {int(re.findall(r"move_script_(\d+)", f)[-1]): f for f in glob.glob(os.path.join(carpeta, "move_script_*.s"))}
    textos = {n: open(f).read() for n, f in guiones.items()}
    for hueco, (tipo, clase, potencia, precision, pp, efecto, prob, look, nombre, texto) in nuevas.items():
        m, ref = ids[hueco], ids[efecto]
        e = bytearray(original[ref])
        ef, cat, pot, _, prec, _, pr, rango, prio = struct.unpack_from("<HBBBBBBHb", e, 0)
        if clase == "ESTADO":
            pot = 0
        else:
            cat, pot, prec = (0 if clase == "FISICO" else 1), potencia, precision
            pr = prob if prob is not None else pr
        struct.pack_into("<HBBBBBBHb", e, 0, ef, cat, pot, tipo, prec, pp, pr, rango, prio)
        tabla[m] = bytes(e)
        anims[m] = looks[ids[look]]
        with open(guiones[m], "w") as f:
            f.write(textos[ref])
        nombres[m], mayus[m] = nombre, nombre.upper()
        lineas = textwrap.wrap(texto, 19)
        assert len(lineas) <= 5, (nombre, lineas)
        desc[m] = [linea + "\n" for linea in lineas]
    for n, (_, clave) in enumerate(LUFFY):
        dibujos[TECNICAS[clave][0]] = ("luffy", n + 1)
    hechas = efectos.instalar(phg, anims, {ids[h]: d for h, d in dibujos.items()})
    print("animaciones propias: %d técnicas" % hechas)
    open(ruta_a, "wb").write(nsbmd.narc_escribir(anims, fnt_a))
    for donante, nombre, tipo, potencia, precision, pp, extra, texto in propias:
        m = ids[donante]
        e = bytearray(original[m])
        efecto, cat, _, _, _, _, prob, rango, prio = struct.unpack_from("<HBBBBBBHb", e, 0)
        if extra != "igual":
            ref = original[ids[EFECTO_DE[extra]]]
            efecto, prob, prio = struct.unpack_from("<H", ref, 0)[0], ref[7], struct.unpack_from("<b", ref, 10)[0]
            cat, rango = FISICO, 0
            if extra == "flinch":
                prob = 20
        struct.pack_into("<HBBBBBBHb", e, 0, efecto, cat, potencia, tipo, precision, pp, prob, rango, prio)
        tabla[m] = bytes(e)
        nombres[m], mayus[m] = nombre, nombre.upper()
        desc[m] = [linea + "\n" for linea in texto.split("\n")]
    open(ruta, "wb").write(nsbmd.narc_escribir(tabla, fnt))
    _textos(phg, "0750", nombres)
    _textos(phg, "0751", mayus)
    _textos(phg, "0749", desc)


# los enemigos de la hierba salen a muchos niveles: no se tocan
RASOS = ("RATTATA", "RATICATE", "SPEAROW", "FEAROW", "EKANS", "ARBOK")


def escala(x, factor):
    return max(10, min(250, round(x * factor)))


# lo que le toca a cada rival para que su pelea sea reñida pero justa (equilibrio.py)
EQUILIBRIO = os.path.join(AQUI, "..", "..", "heartgold", "datos", "equilibrio.json")
if os.path.exists(EQUILIBRIO):
    with open(EQUILIBRIO) as _f:
        for _e, _x in json.load(_f).items():
            ESPECIES[_e]["de_serie"] = ESPECIES[_e]["stats"]
            ESPECIES[_e]["stats"] = tuple(escala(s, _x) for s in ESPECIES[_e]["stats"])

# el juego no admite nombres de más de 10 letras: se ven símbolos sueltos
assert not [e["nombre"] for e in ESPECIES.values() if len(e["nombre"]) > 10], \
    [e["nombre"] for e in ESPECIES.values() if len(e["nombre"]) > 10]

MUJERES = ("nami", "alvida", "missmonday", "valentine", "robin", "mira", "vela", "friday", "goldenweek",
           "raki", "ejecutora", "shandia_b")


# El juego guarda cada técnica aprendida en 16 bits (9 para el número: como mucho 511) y aquí
# hay muchas más: cada entrada pasa a ocupar 32 (número abajo, nivel arriba).
FIN = 0xFFFFFFFF


def _alargar(miembro):
    """Una lista del juego (16 bits) en el formato largo."""
    if len(miembro) % 4 == 0 and miembro.endswith(b"\xff\xff\xff\xff"):
        return miembro
    out = []
    for v, in struct.iter_unpack("<H", miembro):
        if v == 0xFFFF:
            break
        out.append((v & 0x1FF) | ((v >> 9) << 16))
    out.append(FIN)
    return struct.pack("<%dI" % len(out), *out)


def _cambiar(phg, fichero, cambios):
    """Sustituciones exactas en un fichero del juego: (viejo, nuevo, veces)."""
    ruta = os.path.join(phg, fichero)
    with open(ruta) as f:
        c = f.read()
    for viejo, nuevo, veces in cambios:
        if c.count(viejo) == 0 and c.count(nuevo) == veces:
            continue                                        # ya estaba cambiado
        assert c.count(viejo) == veces, (fichero, viejo, c.count(viejo))
        c = c.replace(viejo, nuevo)
    with open(ruta, "w") as f:
        f.write(c)


def aprendizaje_largo(phg):
    """El código que lee esas listas, para el formato de 32 bits."""
    _cambiar(phg, "include/pokemon.h", [
        ("#define LEVEL_UP_LEARNSET_END 0xFFFF\n", "#define LEVEL_UP_LEARNSET_END 0xFFFFFFFF\n", 1),
        ("#define LEVEL_UP_LEARNSET_MOVEID_MASK  0x01FF", "#define LEVEL_UP_LEARNSET_MOVEID_MASK  0x0000FFFF", 1),
        ("#define LEVEL_UP_LEARNSET_LEVEL_MASK   0xFE00", "#define LEVEL_UP_LEARNSET_LEVEL_MASK   0xFFFF0000", 1),
        ("#define LEVEL_UP_LEARNSET_LEVEL_SHIFT  9", "#define LEVEL_UP_LEARNSET_LEVEL_SHIFT  16", 1),
        ("int form, u16 *levelUpLearnset);", "int form, u32 *levelUpLearnset);", 1),
    ])
    _cambiar(phg, "src/pokemon.c", [
        ("    u16 *levelUpLearnset;\n", "    u32 *levelUpLearnset;\n", 1),
        ("    levelUpLearnset = Heap_Alloc(HEAP_ID_DEFAULT, MAX_LEARNED_MOVES * sizeof(u16));",
         "    levelUpLearnset = Heap_Alloc(HEAP_ID_DEFAULT, MAX_LEARNED_MOVES * sizeof(u32));", 1),
        ("    u16 *levelUpLearnset = Heap_Alloc(HEAP_ID_DEFAULT, MAX_LEARNED_MOVES * sizeof(u16));",
         "    u32 *levelUpLearnset = Heap_Alloc(HEAP_ID_DEFAULT, MAX_LEARNED_MOVES * sizeof(u32));", 2),
        ("int form, u16 *levelUpLearnset) {", "int form, u32 *levelUpLearnset) {", 1),
    ])
    _cambiar(phg, "src/move_relearner.c", [
        ("    u16 *tableFromFile = Heap_Alloc(heapID, LEVEL_UP_LEARNSET_MAX * 2);",
         "    u32 *tableFromFile = Heap_Alloc(heapID, MAX_LEARNED_MOVES * sizeof(u32));", 1),
        ("    u16 *returnTable = Heap_Alloc(heapID, LEVEL_UP_LEARNSET_MAX * 2);",
         "    u16 *returnTable = Heap_Alloc(heapID, MAX_LEARNED_MOVES * sizeof(u16));", 1),
        ("i < LEVEL_UP_LEARNSET_MAX; i++)", "i < MAX_LEARNED_MOVES; i++)", 1),
        # la lista que devuelve sigue siendo de 16 bits
        ("returnTable[k] = LEVEL_UP_LEARNSET_END;", "returnTable[k] = 0xFFFF;", 1),
        ("return *ptr != LEVEL_UP_LEARNSET_END;", "return *ptr != 0xFFFF;", 1),
    ])


def especies(phg, numeros, movs):
    base = os.path.join(phg, "files", "poketool", "personal")
    datos = json.load(open(os.path.join(base, "personal.json")))
    for hueco, esp in ESPECIES.items():
        d = datos["baseStats"][numeros[hueco]]
        assert d["species"] == hueco, (d["species"], hueco)
        d["hp"], d["atk"], d["def"], d["speed"], d["spatk"], d["spdef"] = esp["stats"]
        d["types"] = ["TYPE_" + NOMBRES_TIPO[t] for t in esp["tipos"]]
        assert esp["exp"] <= 255, (hueco, "la experiencia que da cabe en un byte")
        d["expYield"] = esp["exp"]
        d["abilities"] = ["ABILITY_NONE", "ABILITY_NONE"]
        d["genderRatio"] = 1.0 if esp.get("quien") in MUJERES else 0
        d["tms"], d["hms"] = [], []
    json.dump(datos, open(os.path.join(base, "personal.json"), "w"), indent=2)

    evo = json.load(open(os.path.join(base, "evo.json")))
    propias = {"SPECIES_" + h for h in ESPECIES}
    evo["evoTable"] = [e for e in evo["evoTable"] if e["baseSpecies"] not in propias]
    for hueco, esp in ESPECIES.items():
        if esp["evo"]:
            evo["evoTable"].append(dict(baseSpecies="SPECIES_" + hueco,
                                        evos=[dict(method="EVO_LEVEL", param=esp["evo"][0],
                                                   target="SPECIES_" + esp["evo"][1])]))
    evo["evoTable"].sort(key=lambda e: numeros.get(e["baseSpecies"][8:], 9999))
    json.dump(evo, open(os.path.join(base, "evo.json"), "w"), indent=2)

    ruta, tabla, fnt = _narc(phg, "files/poketool/personal/wotbl.narc")
    tabla = [_alargar(m) for m in tabla]
    for hueco, esp in ESPECIES.items():
        lista = [movs[TECNICAS[t][0]] | (nivel << 16) for nivel, t in esp["aprende"]]
        assert len(lista) <= 21
        lista.append(FIN)
        tabla[numeros[hueco]] = struct.pack("<%dI" % len(lista), *lista)
    open(ruta, "wb").write(nsbmd.narc_escribir(tabla, fnt))

    _textos(phg, "0237", {numeros[h]: e["nombre"] for h, e in ESPECIES.items()})
    _textos(phg, "0238", {numeros[h]: "{COLOR 255}%s{COLOR 0}" % e["nombre"] for h, e in ESPECIES.items()})


def _paleta_jasc(ruta):
    lineas = open(ruta).read().split("\n")
    return [tuple(map(int, x.split())) for x in lineas[3:3 + int(lineas[2])] if x.strip()]


def _icono_de_combate(esp):
    """Dos fotogramas de 32x32 sacados del frente de combate: (índices, colores)."""
    fr = CS.dibujar(esp["sprite"][0], esp["sprite"][1], esp["alto"])[0]
    fr = fr.crop(fr.getbbox())
    k = min(30 / fr.width, 30 / fr.height)
    pieza = CS.L.escalar(fr, k)
    dos = Image.new("RGBA", (32, 64), (0, 0, 0, 0))
    for c in (0, 1):
        dos.paste(pieza, ((32 - pieza.width) // 2, 32 * c + 31 - pieza.height - c), pieza)
    pal = CS.L.paleta_croma([dos])
    return CS.L.indexar(dos, pal), np.array([(0, 0, 0)] + list(pal))


def _icono(esp):
    return None if esp["sprite"][0] in fieras.DEL_JUEGO or esp["icono"] else _icono_de_combate(esp)


def iconos(phg, numeros):
    """Los iconos de 32x32 (dos fotogramas) ya dibujados para Esmeralda, pasados a la paleta de
    iconos que el juego le da a cada hueco."""
    carpeta = os.path.join(phg, "files", "poketool", "icongra", "poke_icon")
    pal = _paleta_jasc(os.path.join(carpeta, "poke_icon_00000000.pal"))
    s = open(os.path.join(phg, "src", "pokemon_icon_idx.c")).read()
    cuerpo = s[s.index("sPokemonPalNoBySpeciesAndForm[] = {"):]
    asignada = [int(x) for x in re.findall(r"^\s*(\d+),", cuerpo[:cuerpo.index("};")], re.M)]
    de_serie = {j: np.array(Image.open(os.path.join(carpeta, "poke_icon_%08d.png" % (j + 7)))) for j in fieras.DEL_JUEGO.values()}
    for (hueco, esp), hecho in zip(ESPECIES.items(), paralelo.mapa(_icono, ESPECIES.values())):
        n = numeros[hueco]
        juego = fieras.DEL_JUEGO.get(esp["sprite"][0])
        if juego:
            idx = de_serie[juego]
            origen = np.array(pal[16 * asignada[juego]:16 * asignada[juego] + 16])
        elif esp["icono"]:
            im = Image.open(os.path.join(AQUI, "..", "..", "graphics", "pokemon", "onepiece", esp["icono"], "icon.png"))
            idx = np.array(im)
            origen = np.array(im.getpalette()[:48]).reshape(16, 3)
        else:
            idx, origen = hecho
        destino = np.array(pal[16 * asignada[n]:16 * asignada[n] + 16])
        mapa = [0] + [1 + int(((destino[1:] - origen[i]) ** 2).sum(1).argmin()) for i in range(1, len(origen))]
        ruta = os.path.join(carpeta, "poke_icon_%08d.png" % (n + 7))
        fuera = Image.open(ruta)
        nuevo = Image.fromarray(np.array(mapa, np.uint8)[idx], "P")
        nuevo.putpalette(fuera.getpalette())
        nuevo.save(ruta, bits=4)


def sprites(phg, numeros):
    import vestuario                                            # los trajes usan huecos propios (202-212)
    pisados = sorted(set(numeros[h] for h in ESPECIES) & set(n for _, n, _, _ in vestuario.ROPA))
    assert not pisados, ("personajes en huecos del BAÚL (se verían con el traje)", pisados)
    ruta, alturas, fnt = _narc(phg, "files/poketool/pokegra/height.narc")

    # los animales del juego se copian antes que nada: su hueco de origen también se puede pisar
    base, de_serie = os.path.join(phg, "files", "poketool", "pokegra", "pokegra"), {}
    for hueco, esp in ESPECIES.items():
        juego = fieras.DEL_JUEGO.get(esp["sprite"][0])
        if juego:
            shutil.copytree(os.path.join(base, "%04d" % juego), os.path.join(base, "%04d" % numeros[hueco]), dirs_exist_ok=True)
            de_serie[hueco] = alturas[4 * juego:4 * juego + 4]

    def una(hueco):
        """Los dibujos de una especie; devuelve sus cuatro alturas."""
        esp, n = ESPECIES[hueco], numeros[hueco]
        juego = fieras.DEL_JUEGO.get(esp["sprite"][0])
        if juego:                                                   # sus dibujos y su altura, tal cual
            return de_serie[hueco]
        CS.guardar(phg, n, esp["sprite"][0], esp["sprite"][1], esp["alto"])
        carpeta = os.path.join(phg, "files", "poketool", "pokegra", "pokegra", "%04d" % n, "male")
        hueco_abajo = {}
        for cara in ("front", "back"):
            a = np.array(Image.open(os.path.join(carpeta, cara + ".png")))[:, :CS.LADO]
            hueco_abajo[cara] = CS.LADO - 1 - int(np.nonzero((a != 0).any(1))[0].max())
        if esp["sprite"][0] == "luffy":
            hueco_abajo["back"] = 0                              # que el juego no vuelva a bajarlo
        return [bytes([hueco_abajo[cara]]) for cara in ("back", "back", "front", "front")]

    for hueco, cuatro in zip(ESPECIES, paralelo.mapa(una, ESPECIES)):
        n = numeros[hueco]
        alturas[4 * n:4 * n + 4] = cuatro                        # también el sexo que la especie no tenía
    open(ruta, "wb").write(nsbmd.narc_escribir(alturas, fnt))
    pies_en_el_suelo(phg, numeros)


def pies_en_el_suelo(phg, numeros):
    """El hueco prestado trae la elevación de su especie (los que vuelan quedan en el aire y con la
    cabeza cortada): las personas pisan el suelo y la fauna del juego conserva la suya."""
    ruta = os.path.join(phg, "files", "a", "1", "8", "0")        # 89 bytes por especie
    miembros, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    original = bytes(miembros[0])
    datos = bytearray(original)
    for hueco, esp in ESPECIES.items():
        n = numeros[hueco]
        juego = fieras.DEL_JUEGO.get(esp["sprite"][0])
        if juego:
            datos[89 * n + 86:89 * n + 89] = original[89 * juego + 86:89 * juego + 89]
        else:
            datos[89 * n + 86:89 * n + 88] = bytes(2)            # altura y desvío de la sombra
    open(ruta, "wb").write(nsbmd.narc_escribir([bytes(datos)] + list(miembros[1:]), fnt))


def sin_entrenador(phg):
    """El protagonista es quien pelea: fuera el dibujo de espaldas del entrenador (Ethan, y su
    copia para los combates en enlace). Cada uno son cinco miembros: el 0 son las celdas y el 4
    el mapa de bits, cifrado."""
    ruta, narc, fnt = _narc(phg, "files/a/0/0/6")
    for dibujo in (0, 15):                  # TRAINER_BACKPIC_ETHAN y ETHAN_2
        celdas = bytearray(narc[5 * dibujo])
        celdas[48:] = bytes(len(celdas) - 48)
        narc[5 * dibujo] = bytes(celdas)
        bits = bytearray(narc[5 * dibujo + 4])
        n = (len(bits) - 48) // 2
        cifra, estado = [0] * n, 0
        for i in range(n - 1, -1, -1):      # el juego descifra de atrás a delante
            cifra[i] = estado & 0xFFFF
            estado = (estado * 0x41C64E6D + 0x6073) & 0xFFFFFFFF
        bits[48:] = struct.pack("<%dH" % n, *cifra)
        narc[5 * dibujo + 4] = bytes(bits)
    open(ruta, "wb").write(nsbmd.narc_escribir(narc, fnt))


def sin_acompanante(phg):
    """En HeartGold el primero del equipo te sigue por el mapa; aquí el primero es el propio
    protagonista, así que nadie va detrás."""
    ruta = os.path.join(phg, "src", "follow_mon.c")
    s = open(ruta).read()
    for firma in ("BOOL FollowMon_IsActive(FieldSystem *fieldSystem) {\n",
                  "BOOL FollowMon_GetPermissionBySpeciesAndMap(int species, u32 mapNo) {\n    BOOL ret;\n"):
        assert s.count(firma) == 1, firma
        s = s.replace(firma, firma + "    return FALSE; // One-Piecemon: sin acompañante\n")
    open(ruta, "w").write(s)


def experiencia(phg, veces=6):
    """Casi no hay hierba donde entrenar: cada victoria da más experiencia para que la tripulación
    llegue al nivel de cada jefe."""
    ruta = os.path.join(phg, "src", "battle", "battle_command.c")
    with open(ruta) as f:
        c = f.read()
    viejo = "totalExp = (totalExp * ctx->battleMons[ctx->battlerIdFainted].level) / 7;"
    assert c.count(viejo) == 1
    c = c.replace(viejo, viejo + "\n        totalExp = totalExp > 65535 / %d ? 65535 : totalExp * %d; // One-Piecemon"
                  % (veces, veces))
    with open(ruta, "w") as f:
        f.write(c)


def topes_y_reparto(phg):
    """Nivel máximo según las banderas ganadas (la experiencia se para ahí) y, para que nadie se
    quede atrás, los tripulantes que no han peleado reciben la mitad."""
    ruta = os.path.join(phg, "src", "battle", "battle_command.c")
    with open(ruta) as f:
        c = f.read()

    def cambia(viejo, nuevo):
        nonlocal c
        assert c.count(viejo) == 1, viejo
        c = c.replace(viejo, nuevo)

    cambia("            ctx->partyGainedExp = 0;\n        }",
           "            ctx->partyGainedExp = totalExp / 2; // One-Piecemon: para los que no pelean\n        }")
    cambia("        if (itemEffect == HOLD_EFFECT_EXP_SHARE || (data->ctx->unk_A4[side] & MaskOfFlagNo(slot))) {",
           "        if (GetMonData(mon, MON_DATA_SPECIES, NULL) != SPECIES_NONE) { // One-Piecemon: toda la banda")
    cambia("            if (itemEffect == HOLD_EFFECT_EXP_SHARE) {",
           "            if (itemEffect == HOLD_EFFECT_EXP_SHARE || !(data->ctx->unk_A4[side] & MaskOfFlagNo(slot))) {")
    cambia("            newExp += totalExp;\n",
           "            { // One-Piecemon: tope de nivel por banderas\n"
           "                static const u8 sTopes[] = { %s };\n"
           "                int banderas = PlayerProfile_CountBadges(BattleSystem_GetPlayerProfile(data->battleSystem, 0));\n"
           "                for (int f = 0x%X; f < 0x%X; f++) { // de la 17 en adelante van en flags\n"
           "                    banderas += Save_VarsFlags_CheckFlagInArray(Save_VarsFlags_Get(SaveData_Get()), f) != 0;\n"
           "                }\n"
           "                // la experiencia de un jefe cuenta ya hasta el tope que abre su bandera\n"
           "                switch (data->ctx->battleMons[data->ctx->battlerIdFainted].species) {\n"
           "%s"
           "                    banderas++;\n"
           "                    break;\n"
           "                }\n"
           "                u32 maximo = GetMonExpBySpeciesAndLevel(GetMonData(mon, MON_DATA_SPECIES, NULL),\n"
           "                    sTopes[banderas > %d ? %d : banderas]);\n"
           "                if (newExp + totalExp > maximo) {\n"
           "                    totalExp = maximo > newExp ? maximo - newExp : 0;\n"
           "                }\n"
           "            }\n"
           "            newExp += totalExp;\n" % (", ".join(map(str, banderas.TOPES)), banderas.PRIMER_FLAG, banderas.PRIMER_FLAG + 32,
           "".join("                case SPECIES_%s:\n" % h for h in ESPECIES_JEFE),
           len(banderas.TOPES) - 1, len(banderas.TOPES) - 1))
    if '#include "constants/species.h"' not in c:
        cambia('#include "constants/sndseq.h"\n', '#include "constants/sndseq.h"\n#include "constants/species.h"\n')
    for cabecera in ("player_data.h", "pokemon.h", "save.h", "save_vars_flags.h"):
        if '#include "%s"' % cabecera not in c:
            cambia('#include "palette.h"\n', '#include "palette.h"\n#include "%s"\n' % cabecera)
    with open(ruta, "w") as f:
        f.write(c)


def nombres_largos(phg):
    """El juego solo reserva 15 letras para el nombre de una técnica; con una más, el menú de
    combate se llena de basura."""
    ruta = os.path.join(phg, "src", "msgdata.c")
    with open(ruta) as f:
        c = f.read()
    ini = c.index("String *GetMoveName(")
    fin = c.index("\n}", ini)
    assert "String_New(16, heapno)" in c[ini:fin]
    c = c[:ini] + c[ini:fin].replace("String_New(16, heapno)", "String_New(32, heapno)") + c[fin:]
    with open(ruta, "w") as f:
        f.write(c)


def perder_contra_jefes(phg):
    """Perder contra un jefe vuelve al guion (curados) en vez de mandar al centro Pokémon, que
    aquí no existe."""
    p = os.path.join(phg, "src", "encounter.c")
    s = open(p).read()
    a = "if (encounter->setup->battleType & BATTLE_TYPE_CAN_LOSE) {"
    if a in s:
        assert s.count(a) == 1
        s = s.replace(a, "if ((encounter->setup->battleType & BATTLE_TYPE_CAN_LOSE) // One-Piecemon\n"
                         "                || Save_VarsFlags_CheckFlagInArray(Save_VarsFlags_Get(fieldSystem->saveData), FLAG_ENGAGING_STATIC_POKEMON)) {")
        s = s.replace('#include "constants/game_stats.h"\n', '#include "constants/flags.h"\n#include "constants/game_stats.h"\n')
        open(p, "w").write(s)


def cuerpo_de_goma(phg):
    """Luffy es de goma: las técnicas de rayo no le hacen nada (sirve contra Enel; el bastón, sí)."""
    ruta = os.path.join(phg, "src", "battle", "overlay_12_0224E4FC.c")
    s = open(ruta).read()
    a = ("    if (CheckBattlerAbilityIfNotIgnored(ctx, battlerIdAttacker, battlerIdTarget, ABILITY_LEVITATE) == TRUE "
         "&& moveType == TYPE_GROUND && itemTarget != HOLD_EFFECT_SPEED_DOWN_GROUNDED) {\n")
    assert s.count(a) == 1
    goma = " || ".join("ctx->battleMons[battlerIdTarget].species == SPECIES_%s" % k
                       for k, e in ESPECIES.items() if e["sprite"][0] == "luffy")
    s = s.replace(a, "    if (moveType == TYPE_ELECTRIC && (%s)) { // One-Piecemon: cuerpo de goma\n"
                     "        *moveStatusFlag |= MOVE_STATUS_NO_EFFECT;\n    } else " % goma + a.lstrip())
    if '#include "constants/species.h"' not in s:
        s = '#include "constants/species.h"\n' + s
    open(ruta, "w").write(s)


def construir(phg):
    numeros = _constantes(phg, "species.h", "SPECIES_")
    movs = _constantes(phg, "moves.h", "MOVE_")
    faltan = _tecnicas_sin_hueco() - len(_huecos(phg, movs))
    if faltan > 0:
        ampliar_movimientos(phg, movs, faltan + 8)
    movimientos(phg, movs)
    aprendizaje_largo(phg)
    especies(phg, numeros, movs)
    sprites(phg, numeros)
    iconos(phg, numeros)
    sin_entrenador(phg)
    sin_acompanante(phg)
    perder_contra_jefes(phg)
    cuerpo_de_goma(phg)
    experiencia(phg)
    topes_y_reparto(phg)
    nombres_largos(phg)
    fieras.instalar(phg)
    textos_combate.traducir(phg)
    pulsera.instalar(phg)
    print("combate: %d personajes, %d técnicas" % (len(ESPECIES), len(TECNICAS)))


if __name__ == "__main__":
    construir(sys.argv[1])
