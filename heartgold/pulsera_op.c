
// ---------------- One-Piecemon: la PULSERA ----------------
// En el menú de LUCHAR, SELECT va pasando por los estados que el personaje ya puede usar a su nivel:
// antes de atacar entra en el elegido (otro dibujo y más fuerza) hasta que sale del combate. Se puede
// ir directamente al más alto o cambiar de estado más tarde. En cada combate la usa solo uno.
// Se escribe al final de battle_input.c (pulsera.py, que también pone la tabla sEstados).

static u8 sOpElegido[4]; // estado elegido por cada luchador: su puesto en sOpEstados más uno
static u8 sOpQuien;      // hueco del equipo que ya la ha usado en este combate, más uno

void OpPulsera_Reiniciar(void) {
    MI_CpuClear8(sOpElegido, sizeof(sOpElegido));
    sOpQuien = 0;
}

// el siguiente estado disponible a partir del puesto "desde" (más uno); 0 si no hay más
static int OpPulsera_Siguiente(BattleContext *ctx, int battlerId, int desde) {
    int especie = ctx->battleMons[battlerId].species;
    int base = especie;

    for (int i = 0; i < (int)NELEMS(sOpEstados); i++) {
        if (sOpEstados[i].especie == especie) {
            base = sOpEstados[i].base;
        }
    }
    for (int i = desde; i < (int)NELEMS(sOpEstados); i++) {
        if (sOpEstados[i].base == base && sOpEstados[i].especie != especie
            && ctx->battleMons[battlerId].level >= sOpEstados[i].nivel) {
            return i + 1;
        }
    }
    return 0;
}

static BOOL OpPulsera_Puede(BattleSystem *battleSystem, int battlerId) {
    BattleContext *ctx = BattleSystem_GetBattleContext(battleSystem);

    if ((BattleSystem_GetBattleType(battleSystem) & BATTLE_TYPE_LINK) || BattleSystem_GetBattlerSide(battleSystem, battlerId) != 0) {
        return FALSE;
    }
    if (ctx->battleMons[battlerId].hp == 0 || OpPulsera_Siguiente(ctx, battlerId, 0) == 0) {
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

// el rótulo de VOLVER avisa de que la pulsera está disponible o dice el estado elegido
static int OpPulsera_Rotulo(BattleInput *battleInput) {
    int battlerId = OpPulsera_Luchador(battleInput);

    if (!OpPulsera_Puede(battleInput->battleSystem, battlerId)) {
        return msg_0197_00929; // VOLVER
    }
    return sOpElegido[battlerId] ? sOpEstados[sOpElegido[battlerId] - 1].rotulo : OP_MSG_APAGADA;
}

static void OpPulsera_Alternar(BattleInput *battleInput) {
    int battlerId = OpPulsera_Luchador(battleInput);
    BattleInputTextObject *texto = &battleInput->textObj[MENUTXT_CANCEL];
    BattleContext *ctx = BattleSystem_GetBattleContext(battleInput->battleSystem);

    if (texto->textObj == NULL || !OpPulsera_Puede(battleInput->battleSystem, battlerId)) {
        return;
    }
    sOpElegido[battlerId] = OpPulsera_Siguiente(ctx, battlerId, sOpElegido[battlerId]);
    PlaySE(sOpElegido[battlerId] ? SEQ_SE_DP_W100 : SEQ_SE_DP_SELECT);

    FontOAM_Delete(texto->textObj);
    sub_02021B5C(&texto->unk4);
    texto->textObj = NULL;

    String *str = NewString_ReadMsgData(BattleSystem_GetMessageLoader(battleInput->battleSystem), OpPulsera_Rotulo(battleInput));
    BattleInput_CreateTextObject(battleInput, texto, str, FONT_UNK_4, MAKE_TEXT_COLOR(10, 11, 12), 2, 20023, 128, 175, 1, NULL);
    String_Delete(str);
}

static void OpPulsera_Cancelar(BattleInput *battleInput) {
    sOpElegido[OpPulsera_Luchador(battleInput)] = 0;
}

// al empezar el turno, antes de los ataques: cambia de estado quien lo haya elegido
BOOL OpPulsera_Activar(BattleSystem *battleSystem, BattleContext *ctx) {
    for (int battlerId = 0; battlerId < BattleSystem_GetMaxBattlers(battleSystem); battlerId++) {
        if (!sOpElegido[battlerId]) {
            continue;
        }
        const OpEstado *estado = &sOpEstados[sOpElegido[battlerId] - 1];
        sOpElegido[battlerId] = 0;
        if (ctx->playerActions[battlerId].command != CONTROLLER_COMMAND_FIGHT_INPUT || !OpPulsera_Puede(battleSystem, battlerId)) {
            continue;
        }

        // la fuerza sale siempre de las del personaje sin transformar: cambiar de estado no acumula
        BattleMon *mon = &ctx->battleMons[battlerId];
        Pokemon *propio = BattleSystem_GetPartyMon(battleSystem, battlerId, ctx->selectedMonIndex[battlerId]);
        mon->species = estado->especie;
        mon->atk = GetMonData(propio, MON_DATA_ATK, NULL) * estado->fuerza[0] / 100;
        mon->def = GetMonData(propio, MON_DATA_DEF, NULL) * estado->fuerza[1] / 100;
        mon->speed = GetMonData(propio, MON_DATA_SPEED, NULL) * estado->fuerza[2] / 100;
        mon->spAtk = GetMonData(propio, MON_DATA_SP_ATK, NULL) * estado->fuerza[3] / 100;
        mon->spDef = GetMonData(propio, MON_DATA_SP_DEF, NULL) * estado->fuerza[4] / 100;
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
