// ONE PIECE: ataques que aprende cada personaje al subir de nivel.
// Los nombres en pantalla de estos ataques están en src/data/moves_info.h
// (por ejemplo MOVE_MACH_PUNCH se muestra como "PISTOLA GOMA").

static const struct LevelUpMove sOP_LuffyLevelUpLearnset[] = {
    LEVEL_UP_MOVE(  1, MOVE_MACH_PUNCH),            // Goma-Goma no Pistol
    LEVEL_UP_MOVE(  5, MOVE_COMET_PUNCH),           // Goma-Goma no Gatling
    LEVEL_UP_MOVE( 10, MOVE_MEGA_PUNCH),            // Goma-Goma no Bazooka
    LEVEL_UP_MOVE( 15, MOVE_LOW_KICK),              // Goma-Goma no Whip
    LEVEL_UP_MOVE( 20, MOVE_DOUBLE_IRON_BASH),      // Goma-Goma no Cannon
    LEVEL_UP_MOVE( 25, MOVE_STOMPING_TANTRUM),      // Goma-Goma no Stamp
    LEVEL_UP_MOVE( 30, MOVE_AXE_KICK),              // Goma-Goma no Hammer
    LEVEL_UP_MOVE( 35, MOVE_JET_PUNCH),             // Goma-Goma no Rocket
    LEVEL_UP_MOVE( 40, MOVE_HEADBUTT),              // Goma-Goma no Bell
    LEVEL_UP_MOVE( 45, MOVE_BULLET_PUNCH),          // Goma-Goma no Jet Pistol
    LEVEL_UP_MOVE( 50, MOVE_ARM_THRUST),            // Goma-Goma no Jet Gatling
    LEVEL_UP_MOVE( 55, MOVE_SHIFT_GEAR),            // Goma-Goma no Jet Bazooka
    LEVEL_UP_MOVE( 60, MOVE_METEOR_MASH),           // Goma-Goma no Jet Cannon
    LEVEL_UP_MOVE( 65, MOVE_HAMMER_ARM),            // Goma-Goma no Gigant Pistol
    LEVEL_UP_MOVE( 70, MOVE_HEAVY_SLAM),            // Goma-Goma no Gigant Stamp
    LEVEL_UP_MOVE( 75, MOVE_COIL),                  // Goma-Goma no Gigant Axe
    LEVEL_UP_MOVE( 80, MOVE_BULK_UP),               // Goma-Goma no Elephant Gun
    LEVEL_UP_MOVE( 85, MOVE_GIGATON_HAMMER),        // Goma-Goma no King Kong Gun
    LEVEL_UP_MOVE( 90, MOVE_AUTOTOMIZE),            // Goma-Goma no Leo Bazooka
    LEVEL_UP_MOVE( 95, MOVE_DRAIN_PUNCH),           // Goma-Goma no Dawn Rocket
    LEVEL_UP_MOVE(100, MOVE_CLANGOROUS_SOUL),       // Goma-Goma no Bajrang Gun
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

// ONE PIECE: SHANKS (op_tools/combate/shanks_tecnicas.py)
static const struct LevelUpMove sOP_ShanksLevelUpLearnset[] = {
    LEVEL_UP_MOVE(  1, MOVE_X_SCISSOR),             // Corte
    LEVEL_UP_MOVE(  5, MOVE_NIGHT_SLASH),           // Tajo
    LEVEL_UP_MOVE( 10, MOVE_LEAF_BLADE),            // Espadazo
    LEVEL_UP_MOVE( 15, MOVE_TICKLE),                // Desarme
    LEVEL_UP_MOVE( 20, MOVE_ROCK_POLISH),           // Agilidad
    LEVEL_UP_MOVE( 25, MOVE_SMART_STRIKE),          // Golpe Preciso
    LEVEL_UP_MOVE( 30, MOVE_TAUNT),                 // Provocación
    LEVEL_UP_MOVE( 35, MOVE_NOBLE_ROAR),            // Intimidar
    LEVEL_UP_MOVE( 40, MOVE_ACCELEROCK),            // Embestida
    LEVEL_UP_MOVE( 45, MOVE_SHADOW_CLAW),           // Amago
    LEVEL_UP_MOVE( 50, MOVE_HONE_CLAWS),            // Haki de Observación
    LEVEL_UP_MOVE( 55, MOVE_ACID_ARMOR),            // Haki de Armadura
    LEVEL_UP_MOVE( 60, MOVE_SACRED_SWORD),          // Corte Rojo
    LEVEL_UP_MOVE( 65, MOVE_PSYCHO_CUT),            // Tajo de Presión
    LEVEL_UP_MOVE( 70, MOVE_BARRIER),               // Haki de Emisión
    LEVEL_UP_MOVE( 75, MOVE_SPIRIT_BREAK),          // Ruptura Interna
    LEVEL_UP_MOVE( 80, MOVE_AURA_SPHERE),           // Onda de Haki
    LEVEL_UP_MOVE( 85, MOVE_KOWTOW_CLEAVE),         // Kamusari
    LEVEL_UP_MOVE( 90, MOVE_EXTRASENSORY),          // Haki del Conquistador
    LEVEL_UP_MOVE( 95, MOVE_ORIGIN_PULSE),          // Red Force
    LEVEL_UP_MOVE(100, MOVE_ATTACK_ORDER),          // Fin del Combate
    LEVEL_UP_END
};
