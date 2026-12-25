#!/usr/bin/env python3
"""La PULSERA: los personajes que no evolucionan pero tienen otro estado pueden activarlo en mitad del
combate. En el menú de LUCHAR se pulsa SELECT y, antes de atacar, cambian de dibujo y ganan fuerza hasta
que salen del combate (uno por combate). La da Crocus en los Cabos Gemelos (gente.py)."""
import json
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))
MOTOR = os.path.join(AQUI, "..", "..", "heartgold", "pulsera_op.c")

# el objeto ocupa el hueco de un objeto clave que aquí no existe, con el dibujo de un brazalete
OBJETO, NUMERO = "ITEM_SUITE_KEY", 451

# hueco del personaje, hueco donde va el dibujo del estado, nombre del estado, (dibujo, forma), alto,
# y el aviso al entrar ({0} = su nombre)
ESTADOS = (
    ("BEEDRILL", "HYPNO", "ASURA", ("zoro", "asura"), 74,
     ["¡{0} entra en modo\n", "ASURA!"]),
    ("PIDGEOT", "KRABBY", "DIABLE", ("sanji_diable", "base"), 68,
     ["¡La pierna de {0} arde!\n", "¡DIABLE JAMBE!"]),
    ("MEOWTH", "KINGLER", "HEAVY", ("chopper_heavy", "base"), 76,
     ["¡{0} cambia a su\n", "HEAVY POINT!"]),
    ("PIDGEOTTO", "VOLTORB", "SOGEKING", ("sogeking", "base"), 76,
     ["¡{0} se pone la máscara!\n", "¡Llega SOGEKING!"]),
    ("PIDGEY", "ELECTRODE", "CLIMATACT", ("nami_clima", "base"), 72,
     ["¡{0} empuña el\n", "CLIMA-TACT!"]),
)


def especies(tabla):
    """Cada estado es el mismo personaje (mismas técnicas) con otro dibujo."""
    for base, hueco, nombre, dibujo, alto, _ in ESTADOS:
        tabla[hueco] = dict(tabla[base], nombre=nombre, sprite=dibujo, alto=alto, icono=None)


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
    apagada, encendida, *avisos = _mensajes(phg, "0197", nuevos=(
        "VOLVER   SELECT: PULSERA", "VOLVER   ¡PULSERA LISTA!",
        *[[t.replace("{0}", "{STRVAR_1 1, 0, 0}") for t in estado[-1]] for estado in ESTADOS]))

    tabla = "static const u16 sOpEstados[][2] = {\n%s};\n" % "".join(
        "    { SPECIES_%s, SPECIES_%s },\n" % (base, hueco) for base, hueco, *_ in ESTADOS)
    motor = open(MOTOR).read()
    cabecera = "".join('#include "%s"\n' % h for h in (
        "bag.h", "filesystem_files_def.h", "battle/battle.h", "battle/battle_controller.h",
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
            f.write(c + "\n#define OP_MSG_APAGADA %s\n#define OP_MSG_ENCENDIDA %s\n" % (apagada, encendida)
                    + tabla + motor)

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
        elige = "".join("    CompareMonDataToValue OPCODE_EQU, BATTLER_CATEGORY_MSG_TEMP, BMON_DATA_SPECIES, "
                        "SPECIES_%s, _op%d\n" % (estado[1], k) for k, estado in enumerate(ESTADOS))
        ramas = "".join("_op%d:\n    PrintMessage %s, TAG_NICKNAME, BATTLER_CATEGORY_MSG_TEMP\n    GoTo _opfin\n\n"
                        % (k, aviso) for k, aviso in enumerate(avisos))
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
