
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

static BOOL Task_OpZarpar(TaskManager *taskman) {
    FieldSystem *fieldSystem = TaskManager_GetFieldSystem(taskman);
    OpZarpar *w = TaskManager_GetEnvironment(taskman);

    switch (w->estado) {
    case 0: {
        u32 x = PlayerAvatar_GetXCoord(w->avatar) + GetDeltaXByFacingDirection(w->dir);
        u32 z = PlayerAvatar_GetZCoord(w->avatar) + GetDeltaZByFacingDirection(w->dir);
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
