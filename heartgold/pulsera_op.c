
// ---------------- One-Piecemon: la PULSERA ----------------
// En el menú de LUCHAR, SELECT la enciende: antes de atacar, el personaje entra en su estado
// (otro dibujo y más fuerza) hasta que sale del combate. En cada combate la usa solo uno.
// Se escribe al final de battle_input.c (pulsera.py, que también pone la tabla sEstados).

static u8 sOpArmado;     // un bit por cada luchador con la pulsera encendida
static u8 sOpQuien;      // hueco del equipo que ya la ha usado en este combate, más uno

void OpPulsera_Reiniciar(void) {
    sOpArmado = 0;
    sOpQuien = 0;
}

static int OpPulsera_Estado(int especie) {
    for (int i = 0; i < (int)NELEMS(sOpEstados); i++) {
        if (sOpEstados[i][0] == especie) {
            return sOpEstados[i][1];
        }
    }
    return SPECIES_NONE;
}

static BOOL OpPulsera_Puede(BattleSystem *battleSystem, int battlerId) {
    BattleContext *ctx = BattleSystem_GetBattleContext(battleSystem);

    if ((BattleSystem_GetBattleType(battleSystem) & BATTLE_TYPE_LINK) || BattleSystem_GetBattlerSide(battleSystem, battlerId) != 0) {
        return FALSE;
    }
    if (ctx->battleMons[battlerId].hp == 0 || OpPulsera_Estado(ctx->battleMons[battlerId].species) == SPECIES_NONE) {
        return FALSE;
    }
    if (sOpQuien != 0 && sOpQuien != ctx->selectedMonIndex[battlerId] + 1) {
        return FALSE;
    }
    return Bag_HasItem(BattleSystem_GetBag(battleSystem), ITEM_SUITE_KEY, 1, HEAP_ID_BATTLE);
}

// el menú de LUCHAR es del primer luchador propio, salvo en los dobles, que también del segundo
static int OpPulsera_Luchador(BattleInput *battleInput) {
    return battleInput->menu.fight.battlerType == 4 ? 2 : 0;
}

// el rótulo de VOLVER avisa de que la pulsera está disponible o ya encendida
static int OpPulsera_Rotulo(BattleInput *battleInput) {
    int battlerId = OpPulsera_Luchador(battleInput);

    if (!OpPulsera_Puede(battleInput->battleSystem, battlerId)) {
        return msg_0197_00929; // VOLVER
    }
    return (sOpArmado & (1 << battlerId)) ? OP_MSG_ENCENDIDA : OP_MSG_APAGADA;
}

static void OpPulsera_Alternar(BattleInput *battleInput) {
    int battlerId = OpPulsera_Luchador(battleInput);
    BattleInputTextObject *texto = &battleInput->textObj[MENUTXT_CANCEL];

    if (texto->textObj == NULL || !OpPulsera_Puede(battleInput->battleSystem, battlerId)) {
        return;
    }
    sOpArmado ^= 1 << battlerId;
    PlaySE((sOpArmado & (1 << battlerId)) ? SEQ_SE_DP_W100 : SEQ_SE_DP_SELECT);

    FontOAM_Delete(texto->textObj);
    sub_02021B5C(&texto->unk4);
    texto->textObj = NULL;

    String *str = NewString_ReadMsgData(BattleSystem_GetMessageLoader(battleInput->battleSystem), OpPulsera_Rotulo(battleInput));
    BattleInput_CreateTextObject(battleInput, texto, str, FONT_UNK_4, MAKE_TEXT_COLOR(10, 11, 12), 2, 20023, 128, 175, 1, NULL);
    String_Delete(str);
}

static void OpPulsera_Cancelar(BattleInput *battleInput) {
    sOpArmado &= ~(1 << OpPulsera_Luchador(battleInput));
}

// al empezar el turno, antes de los ataques: cambia de estado quien la haya encendido
BOOL OpPulsera_Activar(BattleSystem *battleSystem, BattleContext *ctx) {
    for (int battlerId = 0; battlerId < BattleSystem_GetMaxBattlers(battleSystem); battlerId++) {
        if (!(sOpArmado & (1 << battlerId))) {
            continue;
        }
        sOpArmado &= ~(1 << battlerId);
        if (ctx->playerActions[battlerId].command != CONTROLLER_COMMAND_FIGHT_INPUT || !OpPulsera_Puede(battleSystem, battlerId)) {
            continue;
        }

        BattleMon *mon = &ctx->battleMons[battlerId];
        mon->species = OpPulsera_Estado(mon->species);
        mon->atk = mon->atk * 13 / 10;
        mon->spAtk = mon->spAtk * 13 / 10;
        mon->def = mon->def * 12 / 10;
        mon->spDef = mon->spDef * 12 / 10;
        mon->speed = mon->speed * 12 / 10;
        sOpQuien = ctx->selectedMonIndex[battlerId] + 1;

        ctx->battlerIdTemp = battlerId;
        BattleController_EmitClearMessageBox(battleSystem);
        ReadBattleScriptFromNarc(ctx, NARC_a_0_0_1, BATTLE_SUBSCRIPT_FORM_CHANGE);
        ctx->commandNext = ctx->command;
        ctx->command = CONTROLLER_COMMAND_RUN_SCRIPT;
        return TRUE;
    }
    return FALSE;
}
