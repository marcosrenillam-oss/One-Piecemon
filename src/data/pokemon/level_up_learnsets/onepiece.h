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
    LEVEL_UP_MOVE(  1, MOVE_WAVE_CRASH),            // Mordisco
    LEVEL_UP_MOVE(  5, MOVE_CHLOROBLAST),           // Coletazo
    LEVEL_UP_MOVE( 10, MOVE_MOUNTAIN_GALE),         // Salpicadura
    LEVEL_UP_MOVE( 15, MOVE_VICTORY_DANCE),         // Gruñido
    LEVEL_UP_MOVE( 20, MOVE_HEADLONG_RUSH),         // Embestida
    LEVEL_UP_MOVE( 25, MOVE_BARB_BARRAGE),          // Oleaje
    LEVEL_UP_MOVE( 30, MOVE_SHELTER),               // Sumergirse
    LEVEL_UP_MOVE( 35, MOVE_CEASELESS_EDGE),        // Golpe de cola
    LEVEL_UP_MOVE( 40, MOVE_BLEAKWIND_STORM),       // Dentellada
    LEVEL_UP_MOVE( 45, MOVE_WILDBOLT_STORM),        // Carga acuática
    LEVEL_UP_MOVE( 50, MOVE_SANDSEAR_STORM),        // Remolino
    LEVEL_UP_MOVE( 55, MOVE_LUNAR_BLESSING),        // Oleada
    LEVEL_UP_MOVE( 60, MOVE_SILK_TRAP),             // Agitación
    LEVEL_UP_MOVE( 65, MOVE_LUMINA_CRASH),          // Acecho
    LEVEL_UP_MOVE( 70, MOVE_SPICY_EXTRACT),         // Mordida feroz
    LEVEL_UP_MOVE( 75, MOVE_SPIN_OUT),              // Barrido
    LEVEL_UP_MOVE( 80, MOVE_POPULATION_BOMB),       // Tifón
    LEVEL_UP_MOVE( 85, MOVE_GLAIVE_RUSH),           // Embestida marina
    LEVEL_UP_MOVE( 90, MOVE_TRIPLE_DIVE),           // Oleaje gigante
    LEVEL_UP_MOVE( 95, MOVE_MORTAL_SPIN),           // Fauces
    LEVEL_UP_MOVE(100, MOVE_FILLET_AWAY),           // Furia del mar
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

// ONE PIECE: LUCKY ROUX (op_tools/combate/tripulacion_tecnicas.py)
static const struct LevelUpMove sOP_LuckyRouxLevelUpLearnset[] = {
    LEVEL_UP_MOVE(  1, MOVE_SNIPE_SHOT),            // Disparo de Pistola
    LEVEL_UP_MOVE(  5, MOVE_BOLT_BEAK),             // Placaje
    LEVEL_UP_MOVE( 10, MOVE_FISHIOUS_REND),         // Embestida
    LEVEL_UP_MOVE( 15, MOVE_PYRO_BALL),             // Disparo Disperso
    LEVEL_UP_MOVE( 20, MOVE_TAR_SHOT),              // Intimidación
    LEVEL_UP_MOVE( 25, MOVE_BREAKING_SWIPE),        // Golpe de Cuerpo
    LEVEL_UP_MOVE( 30, MOVE_LIFE_DEW),              // Recuperación
    LEVEL_UP_MOVE( 35, MOVE_DECORATE),              // Apoyo
    LEVEL_UP_MOVE( 40, MOVE_OVERDRIVE),             // Cañonazo Cercano
    LEVEL_UP_MOVE( 45, MOVE_DRUM_BEATING),          // Disparo Preciso
    LEVEL_UP_MOVE( 50, MOVE_SKITTER_SMACK),         // Ráfaga de Tiros
    LEVEL_UP_MOVE( 55, MOVE_NO_RETREAT),            // Refuerzo
    LEVEL_UP_MOVE( 60, MOVE_JUNGLE_HEALING),        // Comida Rápida
    LEVEL_UP_MOVE( 65, MOVE_TEATIME),               // Provocación
    LEVEL_UP_MOVE( 70, MOVE_SCORCHING_SANDS),       // Disparo Cargado
    LEVEL_UP_MOVE( 75, MOVE_LASH_OUT),              // Tiro Implacable
    LEVEL_UP_MOVE( 80, MOVE_FIERY_WRATH),           // Fuego de Cobertura
    LEVEL_UP_MOVE( 85, MOVE_MAGIC_POWDER),          // Defensa de la Tripulación
    LEVEL_UP_MOVE( 90, MOVE_COACHING),              // Precisión Total
    LEVEL_UP_MOVE( 95, MOVE_STUFF_CHEEKS),          // Carne Gigante
    LEVEL_UP_MOVE(100, MOVE_BURNING_JEALOUSY),      // Comandante
    LEVEL_UP_END
};

// ONE PIECE: BENN BECKMAN (op_tools/combate/tripulacion_tecnicas.py)
static const struct LevelUpMove sOP_BennLevelUpLearnset[] = {
    LEVEL_UP_MOVE(  1, MOVE_TRAILBLAZE),            // Disparo
    LEVEL_UP_MOVE(  5, MOVE_TAKE_HEART),            // apuntar
    LEVEL_UP_MOVE( 10, MOVE_ICE_SPINNER),           // Tiro Rápido
    LEVEL_UP_MOVE( 15, MOVE_AQUA_CUTTER),           // Corte de Tiro
    LEVEL_UP_MOVE( 20, MOVE_CHILLING_WATER),        // Intimidación
    LEVEL_UP_MOVE( 25, MOVE_PSYBLADE),              // Disparo Preciso
    LEVEL_UP_MOVE( 30, MOVE_ESPER_WING),            // Supresión
    LEVEL_UP_MOVE( 35, MOVE_TRIPLE_ARROWS),         // Haki de Observación
    LEVEL_UP_MOVE( 40, MOVE_POUNCE),                // Doble Disparo
    LEVEL_UP_MOVE( 45, MOVE_MATCHA_GOTCHA),         // Marcado
    LEVEL_UP_MOVE( 50, MOVE_ARMOR_CANNON),          // Disparo Cargado
    LEVEL_UP_MOVE( 55, MOVE_THUNDERCLAP),           // Contraataque
    LEVEL_UP_MOVE( 60, MOVE_HARD_PRESS),            // Precisión Total
    LEVEL_UP_MOVE( 65, MOVE_TEMPER_FLARE),          // Ráfaga de Haki
    LEVEL_UP_MOVE( 70, MOVE_SUPERCELL_SLAM),        // Haki del Conquistador
    LEVEL_UP_MOVE( 75, MOVE_PSYCHIC_NOISE),         // Tiro Implacable
    LEVEL_UP_MOVE( 80, MOVE_ALLURING_VOICE),        // Tiro de Larga Distancia
    LEVEL_UP_MOVE( 85, MOVE_DIRE_CLAW),             // Presión Constante
    LEVEL_UP_MOVE( 90, MOVE_GRAV_APPLE),            // estratega
    LEVEL_UP_MOVE( 95, MOVE_APPLE_ACID),            // Interrupción
    LEVEL_UP_MOVE(100, MOVE_STRANGE_STEAM),         // Dominio del Haki
    LEVEL_UP_END
};

// ONE PIECE: YASOPP (op_tools/combate/tripulacion_tecnicas.py)
static const struct LevelUpMove sOP_YasoppLevelUpLearnset[] = {
    LEVEL_UP_MOVE(  1, MOVE_TROP_KICK),             // Disparo Rápido
    LEVEL_UP_MOVE(  5, MOVE_INSTRUCT),              // Puntería
    LEVEL_UP_MOVE( 10, MOVE_BEAK_BLAST),            // Tiro Doble
    LEVEL_UP_MOVE( 15, MOVE_DRAGON_HAMMER),         // Paso Lateral
    LEVEL_UP_MOVE( 20, MOVE_SHELL_TRAP),            // Impacto
    LEVEL_UP_MOVE( 25, MOVE_FLEUR_CANNON),          // Tiro Lejano
    LEVEL_UP_MOVE( 30, MOVE_PSYCHIC_FANGS),         // Mira Firme
    LEVEL_UP_MOVE( 35, MOVE_SHADOW_BONE),           // Rebote
    LEVEL_UP_MOVE( 40, MOVE_LIQUIDATION),           // Cobertura
    LEVEL_UP_MOVE( 45, MOVE_PRISMATIC_LASER),       // Ráfaga
    LEVEL_UP_MOVE( 50, MOVE_TEARFUL_LOOK),          // Ojo de Halcón
    LEVEL_UP_MOVE( 55, MOVE_ZING_ZAP),              // Tiro Preciso
    LEVEL_UP_MOVE( 60, MOVE_MIND_BLOWN),            // Esquiva
    LEVEL_UP_MOVE( 65, MOVE_PLASMA_FISTS),          // Marca
    LEVEL_UP_MOVE( 70, MOVE_ZIPPY_ZAP),             // Concentración
    LEVEL_UP_MOVE( 75, MOVE_SPLISHY_SPLASH),        // Percepción
    LEVEL_UP_MOVE( 80, MOVE_FLOATY_FALL),           // Salva
    LEVEL_UP_MOVE( 85, MOVE_PIKA_PAPOW),            // Tiro Estelar
    LEVEL_UP_MOVE( 90, MOVE_BOUNCY_BUBBLE),         // Predicción
    LEVEL_UP_MOVE( 95, MOVE_BUZZY_BUZZ),            // Impacto Estelar
    LEVEL_UP_MOVE(100, MOVE_SIZZLY_SLIDE),          // Último Disparo
    LEVEL_UP_END
};

// ONE PIECE: BONK PUNCH (op_tools/combate/tripulacion_tecnicas.py)
static const struct LevelUpMove sOP_BonkLevelUpLearnset[] = {
    LEVEL_UP_MOVE(  1, MOVE_GLITZY_GLOW),           // Puñetazo
    LEVEL_UP_MOVE(  5, MOVE_BADDY_BAD),             // Guardia
    LEVEL_UP_MOVE( 10, MOVE_SAPPY_SEED),            // Gancho
    LEVEL_UP_MOVE( 15, MOVE_FREEZY_FROST),          // Empuje
    LEVEL_UP_MOVE( 20, MOVE_SPARKLY_SWIRL),         // Paso Firme
    LEVEL_UP_MOVE( 25, MOVE_VEEVEE_VOLLEY),         // Directo
    LEVEL_UP_MOVE( 30, MOVE_JAW_LOCK),              // Bloqueo
    LEVEL_UP_MOVE( 35, MOVE_DRAGON_DARTS),          // Doble Golpe
    LEVEL_UP_MOVE( 40, MOVE_OCTOLOCK),              // Uppercut
    LEVEL_UP_MOVE( 45, MOVE_COURT_CHANGE),          // Onda de Impacto
    LEVEL_UP_MOVE( 50, MOVE_BODY_PRESS),            // Carga
    LEVEL_UP_MOVE( 55, MOVE_AURA_WHEEL),            // Contraataque
    LEVEL_UP_MOVE( 60, MOVE_BRANCH_POKE),           // Golpe de Suelo
    LEVEL_UP_MOVE( 65, MOVE_OBSTRUCT),              // Finta Pesada
    LEVEL_UP_MOVE( 70, MOVE_FALSE_SURRENDER),       // Puño Reforzado
    LEVEL_UP_MOVE( 75, MOVE_METEOR_ASSAULT),        // Golpe Sísmico
    LEVEL_UP_MOVE( 80, MOVE_STEEL_BEAM),            // Doble Gancho
    LEVEL_UP_MOVE( 85, MOVE_EXPANDING_FORCE),       // Ruptura
    LEVEL_UP_MOVE( 90, MOVE_STEEL_ROLLER),          // Impacto Colosal
    LEVEL_UP_MOVE( 95, MOVE_SCALE_SHOT),            // Combo Final
    LEVEL_UP_MOVE(100, MOVE_METEOR_BEAM),           // Bonk Supremo
    LEVEL_UP_END
};

// ONE PIECE: MONSTER (op_tools/combate/tripulacion_tecnicas.py)
static const struct LevelUpMove sOP_MonsterLevelUpLearnset[] = {
    LEVEL_UP_MOVE(  1, MOVE_MISTY_EXPLOSION),       // Arañazo
    LEVEL_UP_MOVE(  5, MOVE_GRASSY_GLIDE),          // Salto
    LEVEL_UP_MOVE( 10, MOVE_RISING_VOLTAGE),        // Mordisco
    LEVEL_UP_MOVE( 15, MOVE_TERRAIN_PULSE),         // Coletazo
    LEVEL_UP_MOVE( 20, MOVE_POLTERGEIST),           // Agilidad
    LEVEL_UP_MOVE( 25, MOVE_CORROSIVE_GAS),         // Voltereta
    LEVEL_UP_MOVE( 30, MOVE_FLIP_TURN),             // Grito
    LEVEL_UP_MOVE( 35, MOVE_WICKED_BLOW),           // Zarpazo
    LEVEL_UP_MOVE( 40, MOVE_SURGING_STRIKES),       // Finta
    LEVEL_UP_MOVE( 45, MOVE_DRAGON_ENERGY),         // Rebote
    LEVEL_UP_MOVE( 50, MOVE_FREEZING_GLARE),        // Golpe Veloz
    LEVEL_UP_MOVE( 55, MOVE_THUNDEROUS_KICK),       // Patada Aérea
    LEVEL_UP_MOVE( 60, MOVE_GLACIAL_LANCE),         // Acrobacia
    LEVEL_UP_MOVE( 65, MOVE_ASTRAL_BARRAGE),        // Distracción
    LEVEL_UP_MOVE( 70, MOVE_EERIE_SPELL),           // Puño Feroz
    LEVEL_UP_MOVE( 75, MOVE_PSYSHIELD_BASH),        // Salto Doble
    LEVEL_UP_MOVE( 80, MOVE_POWER_SHIFT),           // Golpe Giratorio
    LEVEL_UP_MOVE( 85, MOVE_STONE_AXE),             // Carrera Salvaje
    LEVEL_UP_MOVE( 90, MOVE_SPRINGTIDE_STORM),      // Combo Simio
    LEVEL_UP_MOVE( 95, MOVE_MYSTICAL_POWER),        // Embestida
    LEVEL_UP_MOVE(100, MOVE_RAGING_FURY),           // Furia de Monster
    LEVEL_UP_END
};

// ONE PIECE: HIGUMA (op_tools/combate/tripulacion_tecnicas.py)
static const struct LevelUpMove sOP_HigumaLevelUpLearnset[] = {
    LEVEL_UP_MOVE(  1, MOVE_FLOWER_TRICK),          // Tajo
    LEVEL_UP_MOVE(  5, MOVE_TORCH_SONG),            // Empujón
    LEVEL_UP_MOVE( 10, MOVE_AQUA_STEP),             // Intimidar
    LEVEL_UP_MOVE( 15, MOVE_RAGING_BULL),           // Guardia
    LEVEL_UP_MOVE( 20, MOVE_MAKE_IT_RAIN),          // Golpe bajo
    LEVEL_UP_MOVE( 25, MOVE_RUINATION),             // Estocada
    LEVEL_UP_MOVE( 30, MOVE_ELECTRO_DRIFT),         // Finta
    LEVEL_UP_MOVE( 35, MOVE_SHED_TAIL),             // Corte lateral
    LEVEL_UP_MOVE( 40, MOVE_CHILLY_RECEPTION),      // Patada
    LEVEL_UP_MOVE( 45, MOVE_TIDY_UP),               // Desarme
    LEVEL_UP_MOVE( 50, MOVE_SNOWSCAPE),             // Corte doble
    LEVEL_UP_MOVE( 55, MOVE_HYPER_DRILL),           // Embestida
    LEVEL_UP_MOVE( 60, MOVE_TWIN_BEAM),             // Parada
    LEVEL_UP_MOVE( 65, MOVE_RAGE_FIST),             // Contraataque
    LEVEL_UP_MOVE( 70, MOVE_BITTER_BLADE),          // Tajo fuerte
    LEVEL_UP_MOVE( 75, MOVE_DOUBLE_SHOCK),          // Paso rápido
    LEVEL_UP_MOVE( 80, MOVE_COMEUPPANCE),           // Golpe de pomo
    LEVEL_UP_MOVE( 85, MOVE_HYDRO_STEAM),           // Corte cruzado
    LEVEL_UP_MOVE( 90, MOVE_BLOOD_MOON),            // Ataque sorpresa
    LEVEL_UP_MOVE( 95, MOVE_IVY_CUDGEL),            // Tajo certero
    LEVEL_UP_MOVE(100, MOVE_FICKLE_BEAM),           // Corte del Bandido
    LEVEL_UP_END
};
