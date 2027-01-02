"""Los duelos con nombre: cada rival pelea con la cabeza del juego (elige el ataque que más duele, se cura,
se guarda lo fuerte para el final) y los jefes salen con los suyos. Usa los combates «de entrenador» de
HeartGold, sin el dibujo del entrenador ni bolas: quien planta cara es el propio luchador.

gente.py pide cada combate con `pelea` y deja la lista en trainers.json (`escribir_lista`); después, como
programa aparte (usa lo que musica.py ya ha cambiado), `construir` retoca el motor."""
import json
import os
import re

JEFE, NORMAL = "TRAINERCLASS_VETERAN", "TRAINERCLASS_SAILOR"          # solo por el botín: 20 y 8 por nivel
IA_NORMAL, IA_JEFE = 1 | 2, 1 | 2 | 4 | 256

# jefe -> quién sale antes que él (especie, niveles por debajo). Los dos primeros duelos son con Luffy solo.
BANDA = {
    "alvida": [("SPEAROW", 4)], "morgan": [("RATTATA", 4)], "buggy": [("FEAROW", 4)],
    "klahadore": [("SPEAROW", 4), ("FEAROW", 3)], "krieg": [("SPEAROW", 4), ("FEAROW", 3)], "arlong": [("NINJASK", 3)],
    "smoker": [("RATICATE", 3), ("DODRIO", 3)], "mr5": [("NIDORAN_M", 3)], "mr3": [("VILEPLUME", 2)],
    "wapol": [("PRIMEAPE", 3), ("GROWLITHE", 3)], "crocodile": [("WEEPINBELL", 3), ("MACHAMP", 2)],
    "bellamy": [("GOLDEEN", 2)], "enel": [("FLAREON", 3), ("OMASTAR", 2)],
    "jonathan": [("LEDIAN", 2), ("SPINARAK", 2)], "foxy": [("SMOOCHUM", 2), ("CLEFFA", 2)],
    "kiba": [("WYNAUT", 2), ("CHINGLING", 2)], "lucci": [("JUMPLUFF", 2), ("SKIPLOOM", 2)], "jabra": [("REMORAID", 2)],
    "lucci_el": [("AIPOM", 2), ("CORSOLA", 2)], "garp_v": [("HOUNDOUR", 3), ("PHANPY", 3)],
    "puzzle": [("TREECKO", 2), ("LARVITAR", 2)], "accino": [("SCEPTILE", 2), ("TORCHIC", 2)],
    "perona": [("TAILLOW", 2), ("SEEDOT", 2)], "moria": [("CASCOON", 2), ("DUSTOX", 2)], "duval": [("WHISMUR", 2)],
    "kizaru": [("SLAKING", 2), ("VIGOROTH", 2)],
    "hancock": [("KANGASKHAN", 2), ("AMPHAROS", 2)], "magellan": [("MANTINE", 3), ("PILOSWINE", 2)],
    "sengoku": [("TYRANITAR", 2), ("PUPITAR", 2)], "caribou": [("FEAROW", 3)],
    "hody": [("ILLUMISE", 3), ("VOLBEAT", 3), ("MINUN", 2)], "caesar": [("CACNEA", 3), ("TORKOAL", 2)],
    "doflamingo_35": [("BARBOACH", 3), ("WHISCASH", 2), ("CORPHISH", 2)], "jack": [("SALAMENCE", 3), ("BAGON", 2)],
    "bigmom": [("JIRACHI", 3), ("GROTLE", 2), ("REGICE", 2)], "lucci_0": [("KRICKETOT", 2)],
    "kaido": [("DRIFLOON", 3), ("VESPIQUEN", 2), ("SHIELDON", 2)], "saturn": [("SPIRITOMB", 3), ("GIBLE", 2)],
    "loki": [("RHYPERIOR", 3)],
    "barco_pirata": [("SPEAROW", 1)], "barco_marina": [("RATTATA", 1)],
}

# quien no pelea solo: los dos a la vez contra dos de los tuyos (especie de su pareja)
PAREJAS = {"valentine": "NIDOKING", "chess": "GROWLITHE", "kuromarimo": "PRIMEAPE", "hotori": "MEW", "kotori": "MEWTWO",
           "porche": "CLEFFA", "hamburg": "IGGLYBUFF", "pira": "WYNAUT", "muja": "BONSLY", "sandersonia": "AMPHAROS",
           "marigold": "KANGASKHAN", "inuarashi": "CLAMPERL", "nekomamushi": "WALREIN", "zeo": "ILLUMISE",
           "jozu": "COMBUSKEN", "vista": "CELEBI", "mr4": "GRAVELER", "merry": "GEODUDE", "ivankov": "DONPHAN",
           "pacifista": "VIGOROTH", "brindo": "LARVITAR", "salchow": "TORCHIC", "scotch": "CACNEA", "mars": "SPIRITOMB",
           "warcury": "GIBLE", "morley": "LUXIO", "ulti": "BUNEARY", "s_snake": "LUCARIO", "s_bear": "HIPPOWDON"}

LISTA, _VISTOS = [], {}


def _cura(nivel, jefe):
    if not jefe:
        return []
    if nivel < 14:
        return ["ITEM_POTION"]
    if nivel < 40:
        return ["ITEM_SUPER_POTION"]
    if nivel < 72:
        return ["ITEM_HYPER_POTION"]
    return ["ITEM_FULL_RESTORE"] + (["ITEM_HYPER_POTION"] if nivel >= 86 else [])


def _nuevo(equipo, jefe):
    clave = (tuple(equipo), jefe)
    if clave not in _VISTOS:
        LISTA.append({"type": "TRTYPE_MON", "class": JEFE if jefe else NORMAL, "name": "{TRNAME}Rival",
                      "items": _cura(equipo[-1][1], jefe), "ai_flags": IA_JEFE if jefe else IA_NORMAL, "double": 0,
                      "party": [{"difficulty": 180 if jefe else 110, "genderOverride": "TRPOKE_GENDER_OVERRIDE_OFF",
                                 "abilityOverride": "TRPOKE_ABILITY_OVERRIDE_OFF", "level": n, "species": "SPECIES_" + e,
                                 "capsule": 0} for e, n in equipo], "messages": []})
        _VISTOS[clave] = len(LISTA)
    return _VISTOS[clave]


def equipo(quien, especie, nivel, jefe=False):
    """Quién sale, en orden: los suyos y, el último, él."""
    return [(e, max(nivel - menos, 2)) for e, menos in BANDA.get(quien, ())] + [(especie, nivel)]


def iv(jefe):
    """Lo fuerte que nace (0 a 31), como lo calcula el juego a partir de la dificultad."""
    return (180 if jefe else 110) * 31 // 255


def pelea(especie, nivel, jefe=False, quien=None):
    """Las órdenes de guion que abren el combate. Perder no echa de la partida: se vuelve al guion."""
    nivel = max(nivel, 2)
    if quien in PAREJAS:                                     # dos contra dos si hay dos de los tuyos en pie
        uno = _nuevo([(especie, nivel)], jefe)
        dos = _nuevo([(especie, nivel), (PAREJAS[quien], nivel)], jefe)
        et = "pareja_%d_%d" % (dos, len(_USOS))
        _USOS.append(et)
        return ("\tGetPartyCount VAR_TEMP_x4001\n\tCompare VAR_TEMP_x4001, 2\n\tGoToIfLt %s_solo\n"
                "\tTrainerBattle %d, %d, 1, 0\n\tGoTo %s_fin\n%s_solo:\n\tTrainerBattle %d, 0, 1, 0\n%s_fin:\n"
                % (et, dos, dos, et, et, uno, et))
    return "\tTrainerBattle %d, 0, 1, 0\n" % _nuevo(equipo(quien, especie, nivel), jefe)


_USOS = []


def libre():
    """El combate contra quien haya preparado OpRival (refugio.py): uno solo, con la cabeza de un jefe."""
    return "\tTrainerBattle %d, 0, 1, 0\n" % _nuevo([("BULBASAUR", 80)], True)


def _edita(ruta, *cambios):
    with open(ruta) as f:
        s = f.read()
    for viejo, nuevo in cambios:
        assert s.count(viejo) == 1, (ruta, viejo[:80], s.count(viejo))
        s = s.replace(viejo, nuevo)
    with open(ruta, "w") as f:
        f.write(s)


def escribir_lista(phg):
    ruta = os.path.join(phg, "files", "poketool", "trainer", "trainers.json")
    with open(ruta) as f:
        d = json.load(f)
    assert len(LISTA) < len(d["trainers"]), "no caben los duelos: %d" % len(LISTA)
    d["trainers"][1:1 + len(LISTA)] = LISTA
    with open(ruta, "w") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    print("duelos: %d combates, %d con banda, %d de dos contra dos"
          % (len(LISTA), sum(len(t["party"]) > 1 for t in LISTA), len(_USOS)))


def construir(phg):
    sub = os.path.join(phg, "files", "battledata", "script", "subscript")
    # empieza como cualquier pelea: el rival ya está ahí
    _edita(os.path.join(sub, "subscript_0000_StartEncounter.s"),
           ("_118:\n    CompareVar", """_118:
    SetPokemonEncounter BATTLER_CATEGORY_ENEMY
    SetTrainerEncounter BATTLER_CATEGORY_PLAYER
    PlayEncounterAnimation 
    WaitTime 122
    HealthbarSlideInDelay BATTLER_CATEGORY_ENEMY
    Wait 
    CompareVarToValue OPCODE_FLAG_SET, BSCRIPT_VAR_BATTLE_TYPE, BATTLE_TYPE_DOUBLES, _OP_DOS
    PrintGlobalMessage msg_0197_00965, TAG_NICKNAME, BATTLER_CATEGORY_ENEMY
    GoTo _084

_OP_DOS:
    PrintGlobalMessage msg_0197_00967, TAG_NICKNAME_NICKNAME, BATTLER_CATEGORY_ENEMY_SLOT_1, BATTLER_CATEGORY_ENEMY_SLOT_2
    Wait 
    WaitButtonABTime 30
    PrintFirstSendOutMessage BATTLER_CATEGORY_PLAYER
    GoTo _100

_OP_LINK:
    CompareVar"""))
    # al ganar, el botín; al perder, al guion
    _edita(os.path.join(sub, "subscript_0004_BattleWin.s"),
           ("    CompareVarToValue OPCODE_EQU, BSCRIPT_VAR_BATTLE_TYPE, BATTLE_TYPE_TRAINER|BATTLE_TYPE_DOUBLES|BATTLE_TYPE_LINK",
            "    CompareVarToValue OPCODE_FLAG_NOT, BSCRIPT_VAR_BATTLE_TYPE, BATTLE_TYPE_LINK, _AFTER_LOSE_MSG\n"
            "    CompareVarToValue OPCODE_EQU, BSCRIPT_VAR_BATTLE_TYPE, BATTLE_TYPE_TRAINER|BATTLE_TYPE_DOUBLES|BATTLE_TYPE_LINK"))
    _edita(os.path.join(sub, "subscript_0005_BattleLose.s"),
           ("    WaitButtonABTime 30\n    COMMAND_DE 10, 20\n",
            "    WaitButtonABTime 30\n    CompareVarToValue OPCODE_FLAG_SET, BSCRIPT_VAR_BATTLE_TYPE, BATTLE_TYPE_CAN_LOSE, _102\n"
            "    COMMAND_DE 10, 20\n"))
    # como el rival ya está en pie, tampoco se le prepara la bola: nadie la quitaría y, acabado el combate,
    # seguiría escribiendo en memoria que ya es del mapa (pantalla en negro al volver)
    _edita(os.path.join(phg, "asm", "overlay_12_02258800.s"),
           ("\tbl BattleSystem_GetBattleType\n\tmov r1, #1\n\ttst r0, r1\n\tbeq _02258E48\n",
            "\tbl BattleSystem_GetBattleType\n\tmov r1, #4\n\ttst r0, r1\n\tbeq _02258E48\n"))
    # los relevos del rival, sin la fila de bolas
    for f in ("subscript_0009_SwitchMon.s", "subscript_0010_ShowParty.s", "subscript_0231_ReplaceFainted.s"):
        p = os.path.join(sub, f)
        with open(p) as g:
            s = g.read()
        s = re.sub(r"    (LoadPartyGaugeGraphics|FreePartyGaugeGraphics|ShowPartyGauge \w+|HidePartyGauge \w+) *\n(    Wait *\n)?", "", s)
        with open(p, "w") as g:
            g.write(s)

    src = os.path.join(phg, "src")
    _edita(os.path.join(src, "battle", "overlay_12_0224E4FC.c"),
           ("    int trainerIndex;\n\n    if (state & (BATTLE_TYPE_FRONTIER | BATTLE_TYPE_LINK)) {\n",
            "    int trainerIndex;\n\n    if (state) { // One-Piecemon: los rivales hablan en el mapa\n        return FALSE;\n    }\n\n"
            "    if (state & (BATTLE_TYPE_FRONTIER | BATTLE_TYPE_LINK)) {\n"))
    # los jefes se reservan el ataque grande hasta la mitad de la vida y entonces lo sueltan
    _edita(os.path.join(src, "battle", "trainer_ai.c"),
           ("    ctx->trainerAIData.scriptStackSize = 0;\n\n    if (battleSystem->battleType & BATTLE_TYPE_ROAMER) {",
            """    ctx->trainerAIData.scriptStackSize = 0;

    if (!(battleSystem->battleType & BATTLE_TYPE_ROAMER) && battleSystem->trainers[battlerID].data.items[0]) { // One-Piecemon
        for (i = 0; i < MAX_MON_MOVES; i++) {
            u16 move = ctx->battleMons[battlerID].moves[i];
            if (ctx->trainerAIData.moveScore[i] && move && ctx->trainerAIData.moveData[move].power >= 120) {
                ctx->trainerAIData.moveScore[i] += ctx->battleMons[battlerID].hp * 2 > ctx->battleMons[battlerID].maxHp ? -3 : 3;
            }
        }
    }

    if (battleSystem->battleType & BATTLE_TYPE_ROAMER) {"""),
           # la cura es para el jefe, no para el primero que salga
           ("            aliveMons++;\n        }\n    }\n\n    for (i = 0; i < MAX_TRAINER_ITEMS; i++) {",
            "            aliveMons++;\n        }\n    }\n\n"
            "    if (aliveMons > 1 && !(battleSystem->battleType & BATTLE_TYPE_DOUBLES)) { // One-Piecemon\n"
            "        return result;\n    }\n\n    for (i = 0; i < MAX_TRAINER_ITEMS; i++) {"))
    # la transición y la música, las de siempre (la música, la del que manda: el último en salir)
    _edita(os.path.join(src, "encounter.c"),
           ("""    CallTask_StartEncounter(taskManager, setup, BattleSetup_GetWildTransitionEffect(setup), OnePiece_MusicaDelRival(setup, BattleSetup_GetWildBattleMusic(setup)), winFlag);
}

void CallTask_020508B8""", """    { // One-Piecemon
        s32 efecto, musica;
        u32 tipo = setup->battleType;
        setup->battleType = BATTLE_TYPE_NONE;
        efecto = BattleSetup_GetWildTransitionEffect(setup);
        musica = OnePiece_MusicaDelRival(setup, BattleSetup_GetWildBattleMusic(setup));
        setup->battleType = tipo;
        CallTask_StartEncounter(taskManager, setup, efecto, musica, winFlag);
    }
}

void CallTask_020508B8"""),
           ("Party_GetMonByIndex(setup->party[BATTLER_ENEMY], 0), MON_DATA_SPECIES, NULL)) {\n    case",
            "Party_GetMonByIndex(setup->party[BATTLER_ENEMY], Party_GetCount(setup->party[BATTLER_ENEMY]) - 1), MON_DATA_SPECIES, NULL)) {\n    case"))


if __name__ == "__main__":
    import sys
    construir(sys.argv[1])
