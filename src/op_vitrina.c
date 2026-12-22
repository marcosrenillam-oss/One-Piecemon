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

// SHANKS: forma, y las 4 técnicas de cada ronda (sus 21 en 6 rondas)
static const u16 sRondasShanks[][5] = {
    {SPECIES_OP_SHANKS,           MOVE_X_SCISSOR, MOVE_NIGHT_SLASH, MOVE_LEAF_BLADE, MOVE_TICKLE},
    {SPECIES_OP_SHANKS,           MOVE_ROCK_POLISH, MOVE_SMART_STRIKE, MOVE_TAUNT, MOVE_NOBLE_ROAR},
    {SPECIES_OP_SHANKS,           MOVE_ACCELEROCK, MOVE_SHADOW_CLAW, MOVE_X_SCISSOR, MOVE_LEAF_BLADE},
    {SPECIES_OP_SHANKS_HAKI,      MOVE_HONE_CLAWS, MOVE_ACID_ARMOR, MOVE_SACRED_SWORD, MOVE_PSYCHO_CUT},
    {SPECIES_OP_SHANKS_HAKI_AV,   MOVE_BARRIER, MOVE_SPIRIT_BREAK, MOVE_AURA_SPHERE, MOVE_SACRED_SWORD},
    {SPECIES_OP_SHANKS_EMPERADOR, MOVE_KOWTOW_CLEAVE, MOVE_EXTRASENSORY, MOVE_ORIGIN_PULSE, MOVE_ATTACK_ORDER},
};

// LUCKY ROUX y BENN BECKMAN: forma, y las 4 técnicas de cada ronda (sus 21 en 6 rondas;
// las que repiten no se usan: gen_vitrina.py elige cuáles)
static const u16 sRondasLucky[][5] = {
    {SPECIES_OP_LUCKY_ROUX,         MOVE_SNIPE_SHOT, MOVE_BOLT_BEAK, MOVE_FISHIOUS_REND, MOVE_PYRO_BALL},
    {SPECIES_OP_LUCKY_ROUX,         MOVE_TAR_SHOT, MOVE_BREAKING_SWIPE, MOVE_LIFE_DEW, MOVE_DECORATE},
    {SPECIES_OP_LUCKY_ROUX,         MOVE_OVERDRIVE, MOVE_DRUM_BEATING, MOVE_SNIPE_SHOT, MOVE_PYRO_BALL},
    {SPECIES_OP_LUCKY_ROUX_COMBATE, MOVE_SKITTER_SMACK, MOVE_NO_RETREAT, MOVE_JUNGLE_HEALING, MOVE_TEATIME},
    {SPECIES_OP_LUCKY_ROUX_MAXIMO,  MOVE_SCORCHING_SANDS, MOVE_LASH_OUT, MOVE_FIERY_WRATH, MOVE_MAGIC_POWDER},
    {SPECIES_OP_LUCKY_ROUX_MAXIMO,  MOVE_COACHING, MOVE_STUFF_CHEEKS, MOVE_BURNING_JEALOUSY, MOVE_LASH_OUT},
};
static const u16 sRondasBenn[][5] = {
    {SPECIES_OP_BENN,         MOVE_TRAILBLAZE, MOVE_TAKE_HEART, MOVE_ICE_SPINNER, MOVE_AQUA_CUTTER},
    {SPECIES_OP_BENN,         MOVE_CHILLING_WATER, MOVE_PSYBLADE, MOVE_ESPER_WING, MOVE_TRIPLE_ARROWS},
    {SPECIES_OP_BENN,         MOVE_POUNCE, MOVE_MATCHA_GOTCHA, MOVE_TRAILBLAZE, MOVE_ICE_SPINNER},
    {SPECIES_OP_BENN_HAKI,    MOVE_ARMOR_CANNON, MOVE_THUNDERCLAP, MOVE_HARD_PRESS, MOVE_TEMPER_FLARE},
    {SPECIES_OP_BENN_HAKI_AV, MOVE_SUPERCELL_SLAM, MOVE_PSYCHIC_NOISE, MOVE_ALLURING_VOICE, MOVE_DIRE_CLAW},
    {SPECIES_OP_BENN_HAKI_AV, MOVE_GRAV_APPLE, MOVE_APPLE_ACID, MOVE_STRANGE_STEAM, MOVE_SUPERCELL_SLAM},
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
#if OP_VITRINA_TRIPULACION
    const u16 (*rondas)[5] = (OP_VITRINA_TRIPULACION == 1) ? sRondasLucky : sRondasBenn;
    if (ronda < ARRAY_COUNT(sRondasLucky))
    {
        u16 ps;
        CreateMon(mon, rondas[ronda][0], 50, Random32(), OTID_STRUCT_PLAYER_ID);
        Ensena(mon, &rondas[ronda][1]);
        CalculateMonStats(mon);
        ps = GetMonData(mon, MON_DATA_MAX_HP) / 2;      // a media vida: así se ven las curas
        SetMonData(mon, MON_DATA_HP, &ps);
        CalculatePlayerPartyCount();
        return;
    }
    else
    {
        // última ronda: la forma base Nv. 49 a un punto de subir; al ganar cambia de forma
        u16 base = rondas[0][0];
        u32 exp;
        CreateMon(mon, base, 49, Random32(), OTID_STRUCT_PLAYER_ID);
        Ensena(mon, &rondas[0][1]);
        exp = gExperienceTables[gSpeciesInfo[base].growthRate][50] - 1;
        SetMonData(mon, MON_DATA_EXP, &exp);
    }
#elif OP_VITRINA_SHANKS
    if (ronda < ARRAY_COUNT(sRondasShanks))
    {
        CreateMon(mon, sRondasShanks[ronda][0], 50, Random32(), OTID_STRUCT_PLAYER_ID);
        Ensena(mon, &sRondasShanks[ronda][1]);
    }
    else
    {
        // última ronda: SHANKS Nv. 49 a un punto de subir; al ganar despierta el Haki
        static const u16 sBase[] = {MOVE_X_SCISSOR, MOVE_NIGHT_SLASH, MOVE_LEAF_BLADE, MOVE_NONE};
        u32 exp;
        CreateMon(mon, SPECIES_OP_SHANKS, 49, Random32(), OTID_STRUCT_PLAYER_ID);
        Ensena(mon, sBase);
        exp = gExperienceTables[gSpeciesInfo[SPECIES_OP_SHANKS].growthRate][50] - 1;
        SetMonData(mon, MON_DATA_EXP, &exp);
    }
#else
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
#endif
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
#if OP_VITRINA && OP_VITRINA_TRIPULACION
    // LUCKY o BENN pasean con el muñeco de la forma de esta ronda
    static const u16 sMunecos[2][6] = {
        {OBJ_EVENT_GFX_OP_LUCKY_ROUX, OBJ_EVENT_GFX_OP_LUCKY_ROUX, OBJ_EVENT_GFX_OP_LUCKY_ROUX,
         OBJ_EVENT_GFX_OP_LUCKYROUX_COMBATE, OBJ_EVENT_GFX_OP_LUCKYROUX_MAXIMO, OBJ_EVENT_GFX_OP_LUCKYROUX_MAXIMO},
        {OBJ_EVENT_GFX_OP_BENN, OBJ_EVENT_GFX_OP_BENN, OBJ_EVENT_GFX_OP_BENN,
         OBJ_EVENT_GFX_OP_BENN_HAKI, OBJ_EVENT_GFX_OP_BENN_HAKI_AV, OBJ_EVENT_GFX_OP_BENN_HAKI_AV}};
    u16 ronda = VarGet(VAR_0x8004);
    ObjectEventSetGraphicsId(&gObjectEvents[gPlayerAvatar.objectEventId],
                             sMunecos[OP_VITRINA_TRIPULACION - 1][ronda < 6 ? ronda : 0]);
#elif OP_VITRINA && OP_VITRINA_SHANKS
    // SHANKS pasea con el muñeco de la forma de esta ronda
    static const u16 sMunecos[] = {OBJ_EVENT_GFX_OP_SHANKS, OBJ_EVENT_GFX_OP_SHANKS, OBJ_EVENT_GFX_OP_SHANKS,
        OBJ_EVENT_GFX_OP_SHANKS_HAKI, OBJ_EVENT_GFX_OP_SHANKS_HAKI_AV, OBJ_EVENT_GFX_OP_SHANKS_EMPERADOR};
    u16 ronda = VarGet(VAR_0x8004);
    ObjectEventSetGraphicsId(&gObjectEvents[gPlayerAvatar.objectEventId], sMunecos[ronda < ARRAY_COUNT(sMunecos) ? ronda : 0]);
#elif OP_VITRINA
    ObjectEventSetGraphicsId(&gObjectEvents[gPlayerAvatar.objectEventId], OBJ_EVENT_GFX_BRENDAN_NORMAL);
#endif
}
