// ONE PIECE: vitrina de pruebas (include/config/op_vitrina.h).
// Prepara el equipo de cada ronda (VAR_0x8004) y deja al rival sin hacer daño,
// con muchos PS y lento (para poder huir siempre). Con OP_VITRINA a 0 no hace nada.
#include "global.h"
#include "event_data.h"
#include "pokemon.h"
#include "random.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "constants/event_objects.h"
#include "config/op_vitrina.h"
#include "constants/battle.h"
#include "constants/moves.h"
#include "constants/species.h"

void OP_VitrinaEquipo(void);
void OP_VitrinaRival(void);
void OP_VitrinaRefrescarJugador(void);

#if OP_VITRINA
static const u16 sRondas[][5] = {
    // forma, y las 4 técnicas que enseña en esa ronda
    {SPECIES_OP_LUFFY,    MOVE_MACH_PUNCH, MOVE_COMET_PUNCH, MOVE_MEGA_PUNCH, MOVE_LOW_KICK},
    {SPECIES_OP_LUFFY,    MOVE_DOUBLE_IRON_BASH, MOVE_STOMPING_TANTRUM, MOVE_AXE_KICK, MOVE_JET_PUNCH},
    {SPECIES_OP_LUFFY_G2, MOVE_SHIFT_GEAR, MOVE_BULLET_PUNCH, MOVE_ARM_THRUST, MOVE_METEOR_MASH},
    {SPECIES_OP_LUFFY_G3, MOVE_COIL, MOVE_HAMMER_ARM, MOVE_HEAVY_SLAM, MOVE_HEADBUTT},
    {SPECIES_OP_LUFFY_G4, MOVE_BULK_UP, MOVE_AUTOTOMIZE, MOVE_GIGATON_HAMMER, MOVE_DRAIN_PUNCH},
    {SPECIES_OP_LUFFY_G5, MOVE_CLANGOROUS_SOUL, MOVE_DRAIN_PUNCH, MOVE_GIGATON_HAMMER, MOVE_ARM_THRUST},
};

static void Ensena(struct Pokemon *mon, const u16 *moves)
{
    u32 i;
    for (i = 0; i < MAX_MON_MOVES; i++)
        SetMonMoveSlot(mon, moves[i], i);
}
#endif

void OP_VitrinaEquipo(void)
{
#if OP_VITRINA
    u16 ronda = VarGet(VAR_0x8004);
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][0];

    ZeroPlayerPartyMons();
    if (ronda < ARRAY_COUNT(sRondas))
    {
        CreateMon(mon, sRondas[ronda][0], 50, Random32(), OTID_STRUCT_PLAYER_ID);
        Ensena(mon, &sRondas[ronda][1]);
    }
    else
    {
        // última ronda: LUFFY Nv. 44 a un punto de subir; al ganar despierta el Gear Second
        static const u16 sBase[] = {MOVE_MACH_PUNCH, MOVE_COMET_PUNCH, MOVE_MEGA_PUNCH, MOVE_NONE};
        u32 exp;
        CreateMon(mon, SPECIES_OP_LUFFY, 44, Random32(), OTID_STRUCT_PLAYER_ID);
        Ensena(mon, sBase);
        exp = gExperienceTables[gSpeciesInfo[SPECIES_OP_LUFFY].growthRate][45] - 1;
        SetMonData(mon, MON_DATA_EXP, &exp);
    }
    CalculateMonStats(mon);
    CalculatePlayerPartyCount();
#endif
}

void OP_VitrinaRival(void)
{
#if OP_VITRINA
    struct Pokemon *mon = &gParties[B_TRAINER_OPPONENT_A][0];
    u16 ps = 999, vel = 1;
    u32 i;

    SetMonMoveSlot(mon, MOVE_SPLASH, 0);
    for (i = 1; i < MAX_MON_MOVES; i++)
        SetMonMoveSlot(mon, MOVE_NONE, i);
    SetMonData(mon, MON_DATA_MAX_HP, &ps);
    SetMonData(mon, MON_DATA_HP, &ps);
    SetMonData(mon, MON_DATA_SPEED, &vel);
#endif
}

// Vuelve a dibujar al jugador con la forma de LUFFY que haya ahora en el equipo
void OP_VitrinaRefrescarJugador(void)
{
#if OP_VITRINA
    ObjectEventSetGraphicsId(&gObjectEvents[gPlayerAvatar.objectEventId], OBJ_EVENT_GFX_BRENDAN_NORMAL);
#endif
}
