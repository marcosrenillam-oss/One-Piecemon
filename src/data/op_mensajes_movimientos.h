// ONE PIECE: generado por op_tools/combate/shanks_tecnicas.py (y luffy_tecnicas.py)
// Mensaje de combate de las técnicas de LUFFY y SHANKS con su nombre completo.
static const u8 *OP_MensajeUsoMovimiento(u32 move)
{
    switch (move)
    {
    case MOVE_MACH_PUNCH: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Pistol!");
    case MOVE_COMET_PUNCH: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Gatling!");
    case MOVE_MEGA_PUNCH: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Bazooka!");
    case MOVE_LOW_KICK: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Whip!");
    case MOVE_DOUBLE_IRON_BASH: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Cannon!");
    case MOVE_STOMPING_TANTRUM: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Stamp!");
    case MOVE_AXE_KICK: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Hammer!");
    case MOVE_JET_PUNCH: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Rocket!");
    case MOVE_HEADBUTT: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Bell!");
    case MOVE_BULLET_PUNCH: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Jet Pistol!");
    case MOVE_ARM_THRUST: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Jet Gatling!");
    case MOVE_SHIFT_GEAR: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Jet Bazooka!");
    case MOVE_METEOR_MASH: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Jet Cannon!");
    case MOVE_HAMMER_ARM: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Gigant Pistol!");
    case MOVE_HEAVY_SLAM: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Gigant Stamp!");
    case MOVE_COIL: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Gigant Axe!");
    case MOVE_BULK_UP: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Elephant Gun!");
    case MOVE_GIGATON_HAMMER: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no King Kong Gun!");
    case MOVE_AUTOTOMIZE: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Leo Bazooka!");
    case MOVE_DRAIN_PUNCH: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Dawn Rocket!");
    case MOVE_CLANGOROUS_SOUL: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGoma-Goma no Bajrang Gun!");
    case MOVE_X_SCISSOR: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nCorte!");
    case MOVE_NIGHT_SLASH: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nTajo!");
    case MOVE_LEAF_BLADE: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nEspadazo!");
    case MOVE_TICKLE: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nDesarme!");
    case MOVE_ROCK_POLISH: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nAgilidad!");
    case MOVE_SMART_STRIKE: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nGolpe Preciso!");
    case MOVE_TAUNT: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nProvocación!");
    case MOVE_NOBLE_ROAR: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nIntimidar!");
    case MOVE_ACCELEROCK: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nEmbestida!");
    case MOVE_SHADOW_CLAW: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nAmago!");
    case MOVE_HONE_CLAWS: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} activó\nHaki de Observación!");
    case MOVE_ACID_ARMOR: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} activó\nHaki de Armadura!");
    case MOVE_SACRED_SWORD: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nCorte Rojo!");
    case MOVE_PSYCHO_CUT: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nTajo de Presión!");
    case MOVE_BARRIER: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} activó\nHaki de Emisión!");
    case MOVE_SPIRIT_BREAK: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nRuptura Interna!");
    case MOVE_AURA_SPHERE: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} lanzó\nOnda de Haki!");
    case MOVE_KOWTOW_CLEAVE: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nKamusari!");
    case MOVE_EXTRASENSORY: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} liberó\nHaki del Conquistador!");
    case MOVE_ORIGIN_PULSE: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} llamó al\nRed Force!");
    case MOVE_ATTACK_ORDER: return COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} usó\nFin del Combate!");
    default: return NULL;
    }
}
