
// ---- One-Piecemon: un solo océano (lo añade op_tools/heartgold/motor.py) ----
// Todas las islas están en el mismo mapa, pero cada una tiene sus texturas y sus edificios y en la
// memoria de vídeo no caben todas a la vez. Al pasar en alta mar a las aguas de otra isla se
// cambian las unas por las otras sin parar el juego: a esa distancia solo se ve mar, rocas e
// islotes, cuyas texturas van las primeras en todos los juegos (oceano.COMUNES) y por eso caen
// siempre en el mismo sitio de la memoria de vídeo.
static u8 sOpArea;
static u32 sOpSuelo; // lo que ocupa el suelo de ahora
static NNSGfdTexKey sOpTex[3];
static NNSGfdPlttKey sOpPal[3];

static BOOL OpOceano_EsMar(u32 area) {
    for (u32 i = 0; i < NELEMS(sOpAreas); i++) {
        if (sOpAreas[i] == area) {
            return TRUE;
        }
    }
    return FALSE;
}

// Como GF3dRender_AllocAndLoadTexResources, pero en el océano se reserva una vez sitio para el
// juego de texturas más grande (suelo y edificios seguidos) y los demás se cargan encima.
static BOOL OpOceano_Texturas(NNSG3dResTex *tex, int n) {
    if (!OpOceano_EsMar(sOpArea)) {
        return GF3dRender_AllocAndLoadTexResources(tex);
    }
    if (n == 0) {
        sOpSuelo = NNS_G3dTexGetRequiredSize(tex);
    }
    if (n == 1 && sOpPal[1] != 0) { // los edificios, a continuación del suelo en el mismo sitio
        OS_WaitIrq(TRUE, OS_IE_V_BLANK);
    } else if (n == 1) {
        sOpPal[1] = NNS_GfdAllocPlttVram(sOpReserva[1][1], FALSE, 0);
        if (sOpPal[1] == 0) {
            return FALSE;
        }
    } else if (sOpTex[n] == 0) {
        sOpTex[n] = NNS_GfdAllocTexVram(n == 2 ? NNS_G3dTexGetRequiredSize(tex) : sOpReserva[n][0], FALSE, 0);
        sOpPal[n] = NNS_GfdAllocPlttVram(n == 2 ? NNS_G3dPlttGetRequiredSize(tex) : sOpReserva[n][1], FALSE, 0);
        if (sOpTex[n] == 0 || sOpPal[n] == 0) {
            return FALSE;
        }
    } else {
        OS_WaitIrq(TRUE, OS_IE_V_BLANK); // con la pantalla sin dibujar
    }
    if (n == 1) {
        sOpTex[1] = NNS_GfdMakeTexKey(NNS_GfdGetTexKeyAddr(sOpTex[0]) + sOpSuelo, NNS_G3dTexGetRequiredSize(tex), FALSE);
    }
    tex->texInfo.vramKey = 0;
    NNS_G3dTexSetTexKey(tex, sOpTex[n], 0);
    NNS_G3dPlttSetPlttKey(tex, sOpPal[n]);
    DC_FlushRange(tex, tex->header.size);
    GF3dRender_LoadTexture(tex, TRUE);
    GF3dRender_LoadPalette(tex, TRUE);
    return TRUE;
}

BOOL OpOceano_Suelo(NNSG3dResTex *tex) {
    return OpOceano_Texturas(tex, 0);
}

BOOL OpOceano_Casas(NNSG3dResTex *tex) {
    return OpOceano_Texturas(tex, 1);
}

BOOL OpOceano_Cero(NNSG3dResTex *tex) {
    return OpOceano_Texturas(tex, 2);
}

static void OpOceano_Empezar(FieldSystem *fieldSystem) {
    sOpArea = MapHeader_GetAreaDataBank(fieldSystem->location->mapId);
    for (int i = 0; i < 3; i++) {
        sOpTex[i] = 0;
        sOpPal[i] = 0;
    }
}

static void OpOceano_Vigilar(FieldSystem *fieldSystem) {
    u32 area = MapHeader_GetAreaDataBank(fieldSystem->location->mapId);
    u8 *cargador = (u8 *)fieldSystem->mapLoadManager;

    if (area == sOpArea || !OpOceano_EsMar(area) || !OpOceano_EsMar(sOpArea)) {
        return;
    }
    if (cargador[0xA0] != 0) { // se está cargando un trozo de mapa: en cuanto acabe
        return;
    }

    MapPropAnimationManager *animaciones = fieldSystem->mapPropAnimationManager;
    for (int i = 0; i < MAP_PROP_ANIMATION_MANAGER_MAX_ANIMATIONS; i++) {
        MapPropAnimationData *a = &animaciones->animations[i];
        if (a->loaded && a->animation != NULL) {
            ov01_02204500(animaciones->unk138, a->animation);
            ov01_0220431C(animaciones->unk138, a->animation);
        }
        a->animation = NULL;
        a->loaded = FALSE;
        a->animArchiveID = 0;
        a->unkC = 0;
    }
    for (int i = 0; i < MAP_PROP_ANIMATION_MANAGER_MAX_BICYCLE_SLOPE_ANIMATIONS; i++) {
        animaciones->bicycleSlopeAnimations[i].loaded = FALSE;
    }
    MI_CpuClearFast((u32 *)fieldSystem->unk104, sizeof(FieldSystemUnkSub104));
    fieldSystem->unk104->timeOfDay = GF_RTC_GetTimeOfDay();
    FieldTextureManager_FreeAllSlots(fieldSystem->unk4->textureManager);
    FieldTextureManager_Destroy(fieldSystem->unk4->textureManager);

    AreaDataManager_Free(&fieldSystem->areaDataManager);
    sOpArea = area;
    AreaDataManager *nueva = AreaDataManager_Alloc(area);
    fieldSystem->areaDataManager = nueva;
    *(u16 *)((u8 *)nueva + 0x8B4) = 0xFFFF; // el movimiento del agua sigue siendo el mismo
    animaciones->animListNARC = ov01_021FB904(nueva);

    Field3dRenderObjManager *modelos = fieldSystem->renderObjManager;
    modelos->numObjects = 0;
    modelos->resFileHeaders = AreaDataManager_GetMapPropModelFile(nueva);
    for (int i = 0; i < modelos->indexMax; i++) {
        modelos->modelNumToLoadedSlot[i] = 0xFF;
    }
    MI_CpuClearFast((u32 *)modelos->objectHeap, modelos->objectMax * sizeof(Field3dRenderObj));
    for (int i = 0; i < modelos->objectMax; i++) {
        modelos->objects[i] = &modelos->objectHeap[i];
    }

    AreaDataManager_Load(nueva, modelos, animaciones, fieldSystem->unkCC, fieldSystem->unk104);
    *(AreaDataManager **)(cargador + 0xB8) = nueva;
    fieldSystem->unk4->textureManager = FieldTextureManager_Init();
    FieldTextureManager_LoadTexture(fieldSystem->unk4->textureManager, AreaDataManager_GetMapTexture(nueva));
}
