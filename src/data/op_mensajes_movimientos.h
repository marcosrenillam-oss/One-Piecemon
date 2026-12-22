// ONE PIECE: generado por op_tools/combate/luffy_tecnicas.py
// Mensaje de combate de las técnicas de LUFFY con su nombre completo.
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
    default: return NULL;
    }
}
