// ONE PIECE: ataques que aprende cada personaje al subir de nivel.
// Los nombres en pantalla de estos ataques están en src/data/moves_info.h
// (por ejemplo MOVE_MACH_PUNCH se muestra como "PISTOLA GOMA").

static const struct LevelUpMove sOP_LuffyLevelUpLearnset[] = {
    LEVEL_UP_MOVE( 1, MOVE_MACH_PUNCH),    // Pistola Goma Goma
    LEVEL_UP_MOVE( 1, MOVE_LEER),          // Mirada desafiante
    LEVEL_UP_MOVE( 3, MOVE_DEFENSE_CURL),  // Globo Goma Goma
    LEVEL_UP_MOVE( 6, MOVE_COMET_PUNCH),   // Metralleta Goma Goma
    LEVEL_UP_MOVE( 9, MOVE_LOW_KICK),      // Látigo Goma Goma
    LEVEL_UP_MOVE(12, MOVE_HEADBUTT),      // Campana Goma Goma
    LEVEL_UP_MOVE(16, MOVE_MEGA_PUNCH),    // Bazooka Goma Goma
    LEVEL_UP_MOVE(21, MOVE_AXE_KICK),      // Hacha Goma Goma
    LEVEL_UP_END
};

// Marines y bandidos de la hierba (solo dan experiencia)
static const struct LevelUpMove sOP_MarineLevelUpLearnset[] = {
    LEVEL_UP_MOVE( 1, MOVE_TACKLE),        // Culatazo
    LEVEL_UP_MOVE( 1, MOVE_FOCUS_ENERGY),  // ¡Firmes!
    LEVEL_UP_MOVE( 4, MOVE_SONIC_BOOM),    // Disparo
    LEVEL_UP_END
};

static const struct LevelUpMove sOP_BandidoLevelUpLearnset[] = {
    LEVEL_UP_MOVE( 1, MOVE_SCRATCH),       // Navajazo
    LEVEL_UP_MOVE( 1, MOVE_SAND_ATTACK),   // Arena a los ojos
    LEVEL_UP_MOVE( 4, MOVE_THIEF),         // Robo
    LEVEL_UP_END
};

// Perro callejero, gaviota mensajera y pirata borracho (ronda 4)
static const struct LevelUpMove sOP_PerroLevelUpLearnset[] = {
    LEVEL_UP_MOVE( 1, MOVE_QUICK_ATTACK),  // Embestida
    LEVEL_UP_MOVE( 1, MOVE_GROWL),         // Ladrido
    LEVEL_UP_MOVE( 4, MOVE_HYPER_FANG),    // Colmillazo
    LEVEL_UP_END
};

static const struct LevelUpMove sOP_GaviotaLevelUpLearnset[] = {
    LEVEL_UP_MOVE( 1, MOVE_PECK),          // Picotazo
    LEVEL_UP_MOVE( 1, MOVE_SUPERSONIC),    // Graznido
    LEVEL_UP_MOVE( 3, MOVE_PAY_DAY),       // Periodicazo
    LEVEL_UP_END
};

static const struct LevelUpMove sOP_PirataLevelUpLearnset[] = {
    LEVEL_UP_MOVE( 1, MOVE_POUND),         // Botellazo
    LEVEL_UP_MOVE( 1, MOVE_HOWL),          // Trago de ron
    LEVEL_UP_MOVE( 4, MOVE_DIZZY_PUNCH),   // Puño ebrio
    LEVEL_UP_END
};

static const struct LevelUpMove sOP_SenorCostaLevelUpLearnset[] = {
    LEVEL_UP_MOVE( 1, MOVE_WRAP),
    LEVEL_UP_MOVE( 1, MOVE_LEER),
    LEVEL_UP_MOVE( 5, MOVE_BITE),
    LEVEL_UP_MOVE(12, MOVE_WATER_PULSE),
    LEVEL_UP_END
};
