// ONE PIECE: ataques que aprende cada personaje al subir de nivel.
// Los nombres en pantalla de estos ataques están en src/data/moves_info.h
// (por ejemplo MOVE_MACH_PUNCH se muestra como "PISTOLA GOMA").

static const struct LevelUpMove sOP_LuffyLevelUpLearnset[] = {
    LEVEL_UP_MOVE( 1, MOVE_MACH_PUNCH),    // Pistola Goma Goma
    LEVEL_UP_MOVE( 1, MOVE_LEER),          // Mirada desafiante
    LEVEL_UP_MOVE( 4, MOVE_DEFENSE_CURL),  // Globo Goma Goma
    LEVEL_UP_MOVE( 7, MOVE_COMET_PUNCH),   // Metralleta Goma Goma
    LEVEL_UP_MOVE(10, MOVE_LOW_KICK),      // Látigo Goma Goma
    LEVEL_UP_MOVE(15, MOVE_MEGA_PUNCH),    // Bazooka Goma Goma
    LEVEL_UP_MOVE(21, MOVE_AXE_KICK),      // Hacha Goma Goma
    LEVEL_UP_END
};

static const struct LevelUpMove sOP_SenorCostaLevelUpLearnset[] = {
    LEVEL_UP_MOVE( 1, MOVE_WRAP),
    LEVEL_UP_MOVE( 1, MOVE_LEER),
    LEVEL_UP_MOVE( 5, MOVE_BITE),
    LEVEL_UP_MOVE(12, MOVE_WATER_PULSE),
    LEVEL_UP_END
};
