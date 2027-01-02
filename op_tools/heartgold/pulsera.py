#!/usr/bin/env python3
"""La PULSERA: los personajes que no evolucionan pero tienen otro estado pueden activarlo en mitad del
combate. En el menú de LUCHAR se pulsa SELECT y, antes de atacar, cambian de dibujo y ganan fuerza hasta
que salen del combate (uno por combate). La da Crocus en los Cabos Gemelos (gente.py)."""
import json
import os
import re

import banderas

AQUI = os.path.dirname(os.path.abspath(__file__))
MOTOR = os.path.join(AQUI, "..", "..", "heartgold", "pulsera_op.c")

# el objeto ocupa el hueco de un objeto clave que aquí no existe, con el dibujo de un brazalete
OBJETO, NUMERO = "ITEM_SUITE_KEY", 451

# Cada estado: personaje, hueco donde va su dibujo, nombre, dibujo, alto, nivel desde el que se puede,
# fuerza en % (ataque, defensa, velocidad, at. especial, def. especial) y el aviso al entrar ({0} = su nombre).
# Los de un mismo personaje van de menor a mayor nivel: es el orden en que salen al pulsar SELECT.
ESTADOS = (
    ("BEEDRILL", "HYPNO", "ASURA", "zoro_asura", 74, 40, (135, 120, 120, 135, 120),
     ["¡{0} entra en modo\n", "ASURA!"]),
    ("BEEDRILL", "EXEGGCUTE", "REY INF.", "zoro_rey", 76, 65, (160, 135, 135, 150, 135),
     ["¡{0} desata al\n", "REY DEL INFIERNO!"]),
    ("PIDGEOT", "KRABBY", "DIABLE", "sanji_diable", 68, 40, (135, 115, 125, 135, 115),
     ["¡La pierna de {0} arde!\n", "¡DIABLE JAMBE!"]),
    ("PIDGEOT", "EXEGGUTOR", "IFRIT", "sanji_ifrit", 70, 58, (150, 125, 140, 150, 125),
     ["¡{0} aviva las llamas!\n", "¡IFRIT JAMBE!"]),
    ("PIDGEOT", "CUBONE", "RAID SUIT", "sanji_raid", 70, 72, (150, 160, 145, 150, 160),
     ["¡{0} viste el\n", "RAID SUIT!"]),
    ("PIDGEOTTO", "VOLTORB", "SOGEKING", "sogeking", 76, 40, (130, 120, 130, 140, 120),
     ["¡{0} se pone la máscara!\n", "¡Llega SOGEKING!"]),
    ("PIDGEOTTO", "MAROWAK", "KABUTO", "usopp_kabuto", 76, 62, (150, 130, 140, 165, 130),
     ["¡{0} empuña el\n", "KABUTO!"]),
    ("PIDGEY", "ELECTRODE", "CLIMATACT", "nami_clima", 72, 40, (130, 120, 125, 145, 125),
     ["¡{0} empuña el\n", "CLIMA-TACT!"]),
    ("MEOWTH", "HITMONLEE", "WALK", "chopper_walk", 68, 1, (110, 110, 160, 110, 110),
     ["¡{0} cambia a su\n", "WALK POINT!"]),
    ("MEOWTH", "HITMONCHAN", "JUMPING", "chopper_jump", 76, 1, (125, 105, 150, 120, 105),
     ["¡{0} cambia a su\n", "JUMPING POINT!"]),
    ("MEOWTH", "KINGLER", "HEAVY", "chopper_heavy", 76, 58, (145, 130, 105, 120, 120),
     ["¡{0} cambia a su\n", "HEAVY POINT!"]),
    ("MEOWTH", "LICKITUNG", "GUARD", "chopper_guard", 68, 60, (105, 180, 90, 105, 180),
     ["¡{0} cambia a su\n", "GUARD POINT!"]),
    ("MEOWTH", "KOFFING", "HORN", "chopper_horn", 76, 64, (160, 130, 130, 120, 120),
     ["¡{0} cambia a su\n", "HORN POINT!"]),
    ("MEOWTH", "WEEZING", "ARM", "chopper_arm", 72, 68, (180, 130, 110, 120, 120),
     ["¡{0} cambia a su\n", "ARM POINT!"]),
    ("MEOWTH", "SNEASEL", "MONSTER", "chopper_monster", 80, 88, (200, 150, 110, 150, 150),
     ["¡{0} pierde el control!\n", "¡MONSTER POINT!"]),
    # Luffy de Pesadilla (Thriller Bark): sombras prestadas, desde el nivel 94
    ("CHARMELEON", "ZIGZAGOON", "PESADILLA", "luffy_pesadilla", 80, 94, (165, 145, 105, 140, 130),
     ["¡Cien sombras entran en\n", "{0}! ¡PESADILLA!"]),
    # las últimas formas de las láminas 40 y 41
    ("CHARMELEON", "LATIAS", "VAPOR", "luffy_vapor", 74, 95, (150, 120, 170, 150, 120),
     ["¡{0} echa humo de pura\n", "risa! ¡FORMA VAPOR!"]),
    ("CHARMELEON", "LATIOS", "NUBE", "luffy_nube", 78, 96, (170, 150, 140, 170, 150),
     ["¡{0} se vuelve ligero\n", "como una NUBE!"]),
    ("CHARMELEON", "KYOGRE", "SIMIO", "luffy_simio", 80, 98, (190, 150, 150, 160, 135),
     ["¡{0} ruge y le sale cola!\n", "¡FORMA SIMIO!"]),
)
# los niveles de arriba son los del recorrido viejo (hasta 98): se aprietan como los topes de las islas
ESTADOS = tuple(e[:5] + (banderas.nivel(e[5]),) + e[6:] for e in ESTADOS)


def crecidos(evoluciona):
    """Los que han evolucionado conservan los estados de antes."""
    global ESTADOS
    ESTADOS += tuple((evoluciona[e[0]],) + e[1:] for e in ESTADOS if e[0] in evoluciona)


def especies(tabla):
    """Cada estado es el mismo personaje (mismas técnicas) con otro dibujo."""
    for base, hueco, nombre, dibujo, alto, *_ in ESTADOS:
        tabla[hueco] = dict(tabla[base], nombre=nombre, sprite=(dibujo, "base"), alto=alto, icono=None)


def _cambia(ruta, pares):
    s = open(ruta).read()
    if "OpPulsera" in s:
        return
    for viejo, nuevo in pares:
        assert s.count(viejo) == 1, (ruta, viejo)
        s = s.replace(viejo, nuevo)
    open(ruta, "w").write(s)


def _mensajes(phg, numero, cambios=None, nuevos=()):
    """Cambia o añade mensajes; devuelve los identificadores de los añadidos."""
    ruta = os.path.join(phg, "files", "msgdata", "msg", "msg_%s.json" % numero)
    d = json.load(open(ruta))
    for i, texto in (cambios or {}).items():
        d["messages"][i]["en_US"] = texto
    ids = []
    for texto in nuevos:
        ids.append("msg_%s_%05d" % (numero, len(d["messages"])))
        d["messages"].append({"id": ids[-1], "en_US": texto})
    json.dump(d, open(ruta, "w"), ensure_ascii=False, indent=2)
    return ids


def instalar(phg):
    apagada, *textos = _mensajes(phg, "0197", nuevos=(
        "VOLVER   SELECT: PULSERA",
        *["VOLVER   PULSERA: %s" % estado[2] for estado in ESTADOS],
        *[[t.replace("{0}", "{STRVAR_1 1, 0, 0}") for t in estado[-1]] for estado in ESTADOS]))
    rotulos, avisos = textos[:len(ESTADOS)], textos[len(ESTADOS):]

    tabla = "static const OpEstado sOpEstados[] = {\n%s};\n" % "".join(
        "    { SPECIES_%s, SPECIES_%s, %d, { %d, %d, %d, %d, %d }, %s },\n" % (e[0], e[1], e[5], *e[6], rotulo)
        for e, rotulo in zip(ESTADOS, rotulos))
    tipo = ("\ntypedef struct OpEstado {\n    u16 base, especie;\n    u8 nivel;\n"
            "    u8 fuerza[5];\n    int rotulo;\n} OpEstado;\n")
    motor = open(MOTOR).read()
    cabecera = "".join('#include "%s"\n' % h for h in (
        "bag.h", "filesystem_files_def.h", "pokemon.h", "battle/battle.h", "battle/battle_controller.h",
        "battle/overlay_12_0224E4FC.h", "constants/battle.h", "constants/battle_subscript.h",
        "constants/items.h", "constants/sndseq.h", "constants/species.h"))
    previo = ("\n// One-Piecemon: la PULSERA (el código, al final del archivo)\n" + cabecera
              + "static int OpPulsera_Rotulo(BattleInput *battleInput);\n"
                "static void OpPulsera_Alternar(BattleInput *battleInput);\n"
                "static void OpPulsera_Cancelar(BattleInput *battleInput);\n"
                "void OpPulsera_Reiniciar(void);\n"
                "BOOL OpPulsera_Activar(BattleSystem *battleSystem, BattleContext *ctx);\n")

    ruta = os.path.join(phg, "src", "battle", "battle_input.c")
    _cambia(ruta, (
        ('#include "unk_0208805C.h"\n', '#include "unk_0208805C.h"\n' + previo),
        ("    GF_ASSERT(battleInput->curMenuId != BATTLE_MENU_NONE);\n\n",
         "    GF_ASSERT(battleInput->curMenuId != BATTLE_MENU_NONE);\n\n"
         "    if (battleInput->curMenuId == BATTLE_MENU_FIGHT && (gSystem.newKeys & PAD_BUTTON_SELECT)) {\n"
         "        OpPulsera_Alternar(battleInput); // One-Piecemon\n"
         "    }\n\n"),
        ("    case BATTLE_INPUT_CANCEL:\n        offsets = sFightMenuButtonsScreenOffsets[4];\n",
         "    case BATTLE_INPUT_CANCEL:\n        OpPulsera_Cancelar(battleInput); // One-Piecemon\n"
         "        offsets = sFightMenuButtonsScreenOffsets[4];\n"),
        ("NewString_ReadMsgData(msgLoader, msg_0197_00929); // CANCEL",
         "NewString_ReadMsgData(msgLoader, OpPulsera_Rotulo(battleInput)); // VOLVER (One-Piecemon)"),
    ))
    with open(ruta) as f:
        c = f.read()
    if "sOpEstados" not in c:
        with open(ruta, "w") as f:
            f.write(c + "\n#define OP_MSG_APAGADA %s\n" % apagada + tipo + tabla + motor)

    ruta = os.path.join(phg, "src", "battle", "battle_controller_player.c")
    declara = ("\n// One-Piecemon: la PULSERA (battle_input.c)\n"
               "void OpPulsera_Reiniciar(void);\n"
               "BOOL OpPulsera_Activar(BattleSystem *battleSystem, BattleContext *ctx);\n")
    s = open(ruta).read()
    if "OpPulsera" not in s:
        ini = s.rindex("\n#include ")
        fin = s.index("\n", ini + 1)
        s = s[:fin + 1] + declara + s[fin + 1:]
        for firma, dentro in (
                ("static void BattleControllerPlayer_StartEncounter(BattleSystem *battleSystem, BattleContext *ctx) {\n",
                 "    OpPulsera_Reiniciar(); // One-Piecemon\n"),
                ("    int maxBattlers = BattleSystem_GetMaxBattlers(battleSystem);\n\n    do {\n        switch (ctx->stateBeforeTurn) {\n",
                 None)):
            assert s.count(firma) == 1, firma
            if dentro:
                s = s.replace(firma, firma + dentro)
            else:
                s = s.replace(firma, firma.replace(
                    "\n\n    do {\n",
                    "\n\n    if (OpPulsera_Activar(battleSystem, ctx)) { // One-Piecemon\n        return;\n    }\n\n    do {\n"))
        open(ruta, "w").write(s)

    ruta = os.path.join(phg, "files", "battledata", "script", "subscript", "subscript_0262_FormChange.s")
    s = open(ruta).read()
    viejo = "    PrintMessage msg_0197_00721, TAG_NICKNAME, BATTLER_CATEGORY_MSG_TEMP\n"
    if viejo in s:        # un aviso distinto según el estado
        # los evolucionados repiten los estados de antes: cada dibujo va una sola vez, que el guion tiene que
        # caber en la memoria del combate (400 palabras) y al pasarse pisaría los datos de los luchadores
        unicos = [(e[1], a) for k, (e, a) in enumerate(zip(ESTADOS, avisos)) if e[1] not in [o[1] for o in ESTADOS[:k]]]
        assert 12 * len(unicos) + 60 < 400, ("no cabe el guion de la pulsera", len(unicos))
        elige = "".join("    CompareMonDataToValue OPCODE_EQU, BATTLER_CATEGORY_MSG_TEMP, BMON_DATA_SPECIES, "
                        "SPECIES_%s, _op%d\n" % (especie, k) for k, (especie, _) in enumerate(unicos))
        ramas = "".join("_op%d:\n    PrintMessage %s, TAG_NICKNAME, BATTLER_CATEGORY_MSG_TEMP\n    GoTo _opfin\n\n"
                        % (k, aviso) for k, (_, aviso) in enumerate(unicos))
        s = s.replace(viejo, elige + "    GoTo _opfin\n\n" + ramas + "_opfin:\n")
        open(ruta, "w").write(s)

    _mensajes(phg, "0221", {NUMERO: ["Un brazalete de navegante.\n", "En LUCHAR, pulsa SELECT para\n",
                                     "cambiar de estado."]})
    _mensajes(phg, "0222", {NUMERO: "PULSERA"})
    _mensajes(phg, "0223", {NUMERO: "una {COLOR 255}PULSERA{COLOR 0}"})
    _mensajes(phg, "0224", {NUMERO: "PULSERAS"})

    ruta = os.path.join(phg, "src", "item.c")
    s = open(ruta).read()
    linea = re.search(r"\[%s\] = \{[^}]*\}" % OBJETO, s)
    brazal = "NARC_item_icon_item_icon_254_NCGR, NARC_item_icon_item_icon_255_NCLR"
    nueva = re.sub(r"NARC_item_icon_item_icon_\d+_NCGR, NARC_item_icon_item_icon_\d+_NCLR", brazal, linea[0])
    open(ruta, "w").write(s.replace(linea[0], nueva))
    print("pulsera: %d estados" % len(ESTADOS))
