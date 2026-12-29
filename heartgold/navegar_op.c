
// ---- One-Piecemon: subir a la balsa (lo añade op_tools/heartgold/navegar.py) ----
// Como el Surf del juego, pero sin Pokémon ni escena: Luffy salta al agua y aparece la balsa.
typedef struct OpZarpar {
    int estado;
    int dir;
    u32 balsa;
    PlayerAvatar *avatar;
    LocalMapObject *obj;
} OpZarpar;

extern void ov01_021FE9F4(u32 efecto, int sigue);
void OpZarpar_Empezar(FieldSystem *fieldSystem, TaskManager *taskman);

// El dibujo del barco es más ancho que una casilla. Junto a un muelle, la playa, las rocas o los
// árboles se aparta hacia el agua para que no se les monte encima: se mueve solo el dibujo, la
// casilla (y con ella las colisiones y el bajar a tierra) es la misma.
#define OP_APARTA_LADO  (10 * FX32_ONE)
#define OP_APARTA_ATRAS (5 * FX32_ONE)
#define OP_APARTA_AGUA  (42 * FX32_ONE) // con tierra detrás, el casco baja hacia el agua libre
#define OP_APARTA_POCO  (18 * FX32_ONE) // lo mismo en un canal estrecho, con tierra también delante
#define OP_APARTA_PASO  (2 * FX32_ONE)

extern u8 GetMetatileBehavior(FieldSystem *fieldSystem, int x, int z);
void OpBarco_Desplaza(LocalMapObject *obj, VecFx32 *v);

static fx32 sOpApartaX, sOpApartaZ;

static fx32 OpAcercar(fx32 ahora, fx32 meta) {
    if (ahora + OP_APARTA_PASO < meta) {
        return ahora + OP_APARTA_PASO;
    }
    if (ahora - OP_APARTA_PASO > meta) {
        return ahora - OP_APARTA_PASO;
    }
    return meta;
}

static BOOL OpEsTierra(FieldSystem *fieldSystem, int x, int z) {
    return !MetatileBehavior_IsSurfableWater(GetMetatileBehavior(fieldSystem, x, z));
}

void OpBarco_Desplaza(LocalMapObject *obj, VecFx32 *v) {
    FieldSystem *fieldSystem = MapObject_GetFieldSystem(obj);
    int x = MapObject_GetXCoord(obj);
    int z = MapObject_GetZCoord(obj);
    BOOL oeste = OpEsTierra(fieldSystem, x - 1, z) || OpEsTierra(fieldSystem, x - 1, z - 1);
    BOOL este = OpEsTierra(fieldSystem, x + 1, z) || OpEsTierra(fieldSystem, x + 1, z - 1);
    fx32 metaX = 0;
    fx32 metaZ = 0;

    if (oeste != este) {
        metaX = oeste ? OP_APARTA_LADO : -OP_APARTA_LADO;
    }
    if (OpEsTierra(fieldSystem, x, z + 1)) {
        metaZ = -OP_APARTA_ATRAS;
    } else if (OpEsTierra(fieldSystem, x, z - 1) || OpEsTierra(fieldSystem, x - 1, z - 1) || OpEsTierra(fieldSystem, x + 1, z - 1)) {
        metaZ = OpEsTierra(fieldSystem, x, z + 2) || OpEsTierra(fieldSystem, x, z + 3) ? OP_APARTA_POCO : OP_APARTA_AGUA;
    } else if (!OpEsTierra(fieldSystem, x, z + 2) && (OpEsTierra(fieldSystem, x, z - 2) || OpEsTierra(fieldSystem, x - 1, z - 2) || OpEsTierra(fieldSystem, x + 1, z - 2))) {
        metaZ = OP_APARTA_POCO; // la vela es alta: también se ve encima de lo que está dos casillas más arriba
    }
    sOpApartaX = OpAcercar(sOpApartaX, metaX);
    sOpApartaZ = OpAcercar(sOpApartaZ, metaZ);
    v->x += sOpApartaX;
    v->z += sOpApartaZ;
    sub_0205F9A0(obj, v);
}

static BOOL Task_OpZarpar(TaskManager *taskman) {
    FieldSystem *fieldSystem = TaskManager_GetFieldSystem(taskman);
    OpZarpar *w = TaskManager_GetEnvironment(taskman);

    switch (w->estado) {
    case 0: {
        u32 x = PlayerAvatar_GetXCoord(w->avatar) + GetDeltaXByFacingDirection(w->dir);
        u32 z = PlayerAvatar_GetZCoord(w->avatar) + GetDeltaZByFacingDirection(w->dir);
        sOpApartaX = 0;
        sOpApartaZ = 0;
        FieldBGM_SetOverride(fieldSystem, 0);
        FieldBGM_TryFadeOut(fieldSystem, SEQ_GS_NAMINORI, 1);
        // el juego sigue esperando aquí su "montura" de Surf: se crea, pero ya no se dibuja
        w->balsa = ov01_021FE7DC(w->obj, x, z, w->dir, 0);
        PlayerAvatar_SetUnk34(w->avatar, w->balsa);
        PlayerAvatar_SetState(w->avatar, PLAYER_STATE_SURFING);
        w->estado++;
        break;
    }
    case 1:
        if (MapObject_AreBitsSetForMovementScriptInit(w->obj) == TRUE) {
            LocalMapObject_SetAnimationCode(w->obj, MovementCommand_TurnCommandTowardsDirection(w->dir, 0x34)); // salto
            w->estado++;
        }
        break;
    case 2:
        if (MapObject_IsMovementPaused(w->obj)) {
            MapObject_ClearHeldMovementIfActive(w->obj);
            ov01_021FE9F4(w->balsa, 1);
            ov01_021FA930(w->obj, PlayerAvatar_GetSpriteByStateAndGender(PLAYER_STATE_SURFING, PlayerAvatar_GetGender(w->avatar)));
            FieldSystem_ProcessSoundplate(fieldSystem, 0);
            Heap_Free(w);
            return TRUE;
        }
        break;
    }
    return FALSE;
}

void OpZarpar_Empezar(FieldSystem *fieldSystem, TaskManager *taskman) {
    OpZarpar *w = Heap_Alloc(HEAP_ID_FIELD2, sizeof(OpZarpar));

    w->estado = 0;
    w->avatar = fieldSystem->playerAvatar;
    w->obj = PlayerAvatar_GetMapObject(fieldSystem->playerAvatar);
    w->dir = PlayerAvatar_GetFacingDirection(fieldSystem->playerAvatar);
    TaskManager_Call(taskman, Task_OpZarpar, w);
}

// el chapoteo del juego (el de los vados) también acompaña a lo que flota: así el barco deja agua
BOOL OpHayChapoteo(u8 casilla);
BOOL OpHayChapoteo(u8 casilla) {
    return MetatileBehavior_IsShallowWater(casilla) || MetatileBehavior_IsSurfableWater(casilla);
}
