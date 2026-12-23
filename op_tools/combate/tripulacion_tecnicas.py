#!/usr/bin/env python3
"""Las 21 técnicas de LUCKY ROUX, BENN BECKMAN, YASOPP, BONK PUNCH y MONSTER: una cada 5 niveles
del 1 al 100, con los nombres de las láminas del usuario ("Lista de movimientos / aprendizaje" de
op_tools/sprites/referencias/<nombre>_completo.webp).

Escribe, como shanks_tecnicas.py:
  - las entradas de src/data/moves_info.h de los huecos que se reutilizan,
  - sOP_<Personaje>LevelUpLearnset
    (src/data/pokemon/level_up_learnsets/onepiece.h),
  - src/data/op_mensajes_movimientos.h (todos los mensajes largos, con los de Luffy y Shanks).
Las animaciones (gBattleAnimMove_OP_Lk* / OP_Bn*) están en op_tools/combate/anims.py.
Se puede volver a ejecutar.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shanks_tecnicas as ST

FUEGO, HAKI, NORMAL = "TYPE_FIRE", "TYPE_PSYCHIC", "TYPE_NORMAL"
LUCHA, TIERRA, CIELO = "TYPE_FIGHTING", "TYPE_GROUND", "TYPE_FLYING"
F, ES, E = ST.F, ST.ES, ST.E

# como en shanks_tecnicas.py; extras nuevos:
#   lejos (un tiro: no hay contacto), cura N (recupera 1/N de los PS), proteger (se protege ese
#   turno), efecto "EFFECT_X" (el efecto tal cual: Mofa, Fijar blanco), menos {stat: n} + prob
#   (al dañar puede bajar esa característica del rival).
LUCKY = [
    (1, "SNIPE_SHOT", "Disparo Pistola", "usó", FUEGO, F, 40, 100, 35, 0, {"lejos": 1},
     "OP_LkDisparo", "Un tiro con su pistola. Lo\nprimero que aprende."),
    (5, "BOLT_BEAK", "Placaje", "usó", NORMAL, F, 45, 100, 35, 0, {},
     "OP_LkPlacaje", "Se lanza con todo su peso\ncontra el rival."),
    (10, "FISHIOUS_REND", "Embestida", "usó", NORMAL, F, 60, 100, 20, 1, {},
     "OP_LkEmbestida", "Carga como un barril antes\nde que el rival se mueva."),
    (15, "PYRO_BALL", "Disparo Disperso", "usó", FUEGO, F, 55, 90, 20, 0, {"lejos": 1, "ambos": 1},
     "OP_LkDisperso", "Tiros en abanico que dan a\nlos dos rivales."),
    (20, "TAR_SHOT", "Intimidación", "usó", NORMAL, E, 0, 100, 30, 0, {"baja": {"attack": 1}},
     "OP_LkIntimidacion", "Su tamaño asusta al rival.\nLe baja el Ataque."),
    (25, "BREAKING_SWIPE", "Golpe de Cuerpo", "usó", NORMAL, F, 85, 100, 15, 0, {"flinch": 30},
     "OP_LkGolpeCuerpo", "Cae encima con su peso.\nPuede amedrentar."),
    (30, "LIFE_DEW", "Recuperación", "usó", NORMAL, E, 0, 0, 10, 0, {"cura": 2},
     "OP_LkRecuperacion", "Se come un buen trozo de\ncarne. Recupera PS."),
    (35, "DECORATE", "Apoyo", "dio", NORMAL, E, 0, 0, 20, 0, {"sube": {"defense": 1, "spDef": 1}},
     "OP_LkApoyo", "Cubre a la tripulación. Sube\nsu Defensa y su Def. Esp."),
    (40, "OVERDRIVE", "Cañonazo Cercano", "usó", FUEGO, F, 90, 100, 10, 0, {"lejos": 1},
     "OP_LkCanonazo", "Dispara a bocajarro con\ntodo el cañón."),
    (45, "DRUM_BEATING", "Disparo Preciso", "usó", FUEGO, F, 75, 0, 15, 0, {"lejos": 1, "crit": 1},
     "OP_LkPreciso", "Apunta con calma. Nunca\nfalla y busca el punto débil."),
    (50, "SKITTER_SMACK", "Ráfaga de Tiros", "usó", FUEGO, F, 90, 95, 10, 0, {"lejos": 1},
     "OP_LkRafaga", "Vacía el cargador sobre el\nrival en un instante."),
    (55, "NO_RETREAT", "Refuerzo", "usó", NORMAL, E, 0, 0, 20, 0, {"sube": {"attack": 1, "defense": 1}},
     "OP_LkRefuerzo", "Saca músculo. Sube su\nAtaque y su Defensa."),
    (60, "JUNGLE_HEALING", "Comida Rápida", "usó", NORMAL, E, 0, 0, 10, 1, {"cura": 3},
     "OP_LkComida", "Engulle algo antes que\nnadie. Recupera PS."),
    (65, "TEATIME", "Provocación", "usó", NORMAL, E, 0, 100, 20, 0, {"efecto": "EFFECT_TAUNT"},
     "OP_LkProvocacion", "Se ríe del rival, que solo\npiensa en atacarle."),
    (70, "SCORCHING_SANDS", "Disparo Cargado", "usó", FUEGO, F, 110, 90, 10, 0, {"lejos": 1},
     "OP_LkCargado", "Carga el arma hasta arriba\ny suelta un tiro enorme."),
    (75, "LASH_OUT", "Tiro Implacable", "usó", FUEGO, F, 100, 100, 10, 0, {"lejos": 1, "defmenos": 30},
     "OP_LkImplacable", "Tiros sin parar. Puede\nbajar la Defensa."),
    (80, "FIERY_WRATH", "Fuego Cobertura", "abrió", FUEGO, F, 95, 100, 10, 0, {"lejos": 1, "ambos": 1, "flinch": 20},
     "OP_LkCobertura", "Fuego de cobertura contra\nlos dos rivales."),
    (85, "MAGIC_POWDER", "Defensa Grupal", "usó", NORMAL, E, 0, 0, 10, 4, {"proteger": 1},
     "OP_LkDefensa", "Se pone delante y lo para\ntodo ese turno."),
    (90, "COACHING", "Precisión Total", "usó", NORMAL, E, 0, 0, 15, 0, {"sube": {"accuracy": 2, "attack": 1}},
     "OP_LkPrecision", "Afina la puntería. Sube\nmucho Precisión y el Ataque."),
    (95, "STUFF_CHEEKS", "Carne Gigante", "se comió una", NORMAL, E, 0, 0, 5, 0, {"cura": 1},
     "OP_LkCarne", "Una pata de carne enorme.\nRecupera todos sus PS."),
    (100, "BURNING_JEALOUSY", "Comandante", "usó", FUEGO, F, 150, 100, 5, 0, {"lejos": 1, "crit": 1},
     "OP_LkComandante", "Toda la artillería a la vez.\nNo deja nada en pie."),
]
BENN = [
    (1, "TRAILBLAZE", "Disparo", "usó", FUEGO, F, 40, 100, 35, 0, {"lejos": 1},
     "OP_BnDisparo", "Un tiro seco con la\nescopeta."),
    (5, "TAKE_HEART", "Apuntar", "empezó a", NORMAL, E, 0, 0, 20, 0, {"efecto": "EFFECT_LOCK_ON"},
     "OP_BnApuntar", "Fija el blanco. El próximo\nataque no fallará."),
    (10, "ICE_SPINNER", "Tiro Rápido", "usó", FUEGO, F, 40, 100, 30, 1, {"lejos": 1},
     "OP_BnRapido", "Desenfunda y dispara antes\nque nadie."),
    (15, "AQUA_CUTTER", "Corte de Tiro", "usó", FUEGO, F, 60, 100, 25, 0, {"lejos": 1, "crit": 1},
     "OP_BnCorteTiro", "Una bala que corta el aire.\nSuele dar en el punto débil."),
    (20, "CHILLING_WATER", "Intimidación", "usó", HAKI, E, 0, 100, 30, 0, {"baja": {"attack": 1}},
     "OP_BnIntimidacion", "Una mirada fría. Baja el\nAtaque del rival."),
    (25, "PSYBLADE", "Disparo Preciso", "usó", FUEGO, F, 75, 0, 15, 0, {"lejos": 1, "crit": 1},
     "OP_BnPreciso", "Un tiro que nunca falla y\nbusca el punto débil."),
    (30, "ESPER_WING", "Supresión", "usó", FUEGO, F, 70, 100, 15, 0, {"lejos": 1, "menos": ({"speed": 1}, 50)},
     "OP_BnSupresion", "Fuego de supresión. Puede\nbajar la Velocidad."),
    (35, "TRIPLE_ARROWS", "Haki Observación", "activó", HAKI, E, 0, 0, 15, 0, {"sube": {"accuracy": 1, "evasion": 1}},
     "OP_BnObservacion", "Lee al rival. Sube su\nPrecisión y su Evasión."),
    (40, "POUNCE", "Doble Disparo", "usó", FUEGO, F, 80, 90, 15, 0, {"lejos": 1},
     "OP_BnDoble", "Dos tiros seguidos al mismo\npunto."),
    (45, "MATCHA_GOTCHA", "Marcado", "usó", HAKI, E, 0, 100, 20, 0, {"baja": {"evasion": 2}},
     "OP_BnMarcado", "Marca al rival con su Haki.\nBaja mucho su Evasión."),
    (50, "ARMOR_CANNON", "Disparo Cargado", "usó", FUEGO, F, 100, 90, 10, 0, {"lejos": 1},
     "OP_BnCargado", "Carga el disparo de Haki y\nlo suelta de golpe."),
    (55, "THUNDERCLAP", "Contraataque", "usó", HAKI, F, 85, 100, 10, 0, {"flinch": 20},
     "OP_BnContra", "Para el golpe y devuelve la\njugada. Puede amedrentar."),
    (60, "HARD_PRESS", "Precisión Total", "usó", NORMAL, E, 0, 0, 15, 0, {"sube": {"accuracy": 2, "attack": 1}},
     "OP_BnPrecision", "Afina la puntería. Sube\nmucho Precisión y el Ataque."),
    (65, "TEMPER_FLARE", "Ráfaga de Haki", "desató una", HAKI, ES, 95, 100, 10, 0, {"flinch": 20},
     "OP_BnRafagaHaki", "Haki que estalla alrededor.\nPuede amedrentar."),
    (70, "SUPERCELL_SLAM", "Haki del Rey", "liberó", HAKI, ES, 110, 100, 5, 0, {"flinch": 30, "ambos": 1},
     "OP_BnConquistador", "La voluntad del rey: tumba\na los rivales. Amedrenta."),
    (75, "PSYCHIC_NOISE", "Tiro Implacable", "ejecutó", FUEGO, F, 100, 100, 10, 0, {"lejos": 1, "defmenos": 30},
     "OP_BnImplacable", "Tiros sin parar. Puede\nbajar la Defensa."),
    (80, "ALLURING_VOICE", "Tiro Lejano", "usó", FUEGO, F, 110, 95, 10, 0, {"lejos": 1, "crit": 1},
     "OP_BnLejano", "Desde muy lejos y sin\nfallar el punto débil."),
    (85, "DIRE_CLAW", "Presión Continua", "ejerció", HAKI, E, 0, 100, 10, 0, {"baja": {"attack": 1, "spAtk": 1, "speed": 1}},
     "OP_BnPresion", "Su Haki aplasta al rival.\nBaja Ataque, At. Esp. y Vel."),
    (90, "GRAV_APPLE", "Estratega", "pensó como un", NORMAL, E, 0, 0, 10, 0, {"sube": {"attack": 1, "defense": 1, "speed": 1}},
     "OP_BnEstratega", "Planea cada paso. Sube\nAtaque, Defensa y Vel."),
    (95, "APPLE_ACID", "Interrupción", "usó", HAKI, F, 80, 100, 10, 1, {"lejos": 1},
     "OP_BnInterrupcion", "Corta el ataque del rival\nantes de que empiece."),
    (100, "STRANGE_STEAM", "Dominio del Haki", "mostró su", HAKI, ES, 150, 100, 5, 0, {"flinch": 20},
     "OP_BnDominio", "Todo su Haki de golpe. El\nrival no puede ni moverse."),
]
YASOPP = [
    (1, "TROP_KICK", "Disparo Rápido", "usó", FUEGO, F, 40, 100, 30, 1, {"lejos": 1},
     "OP_YaDisparo", "Un tiro antes de que el\nrival parpadee."),
    (5, "INSTRUCT", "Puntería", "afinó su", NORMAL, E, 0, 0, 30, 0, {"sube": {"accuracy": 1}},
     "OP_YaPunteria", "Afina la mira. Sube su\nPrecisión."),
    (10, "BEAK_BLAST", "Tiro Doble", "usó", FUEGO, F, 70, 95, 20, 0, {"lejos": 1},
     "OP_YaDoble", "Dos balas seguidas al\nmismo punto."),
    (15, "DRAGON_HAMMER", "Paso Lateral", "dio un", NORMAL, E, 0, 0, 20, 0, {"sube": {"evasion": 1}},
     "OP_YaPaso", "Se aparta de un salto. Sube\nsu Evasión."),
    (20, "SHELL_TRAP", "Impacto", "usó", FUEGO, F, 65, 100, 20, 0, {"lejos": 1, "flinch": 20},
     "OP_YaImpacto", "Una bala que golpea seco.\nPuede amedrentar."),
    (25, "FLEUR_CANNON", "Tiro Lejano", "usó", FUEGO, F, 80, 0, 15, 0, {"lejos": 1},
     "OP_YaLejano", "Desde muy lejos y sin\nfallar nunca."),
    (30, "PSYCHIC_FANGS", "Mira Firme", "fijó su", HAKI, E, 0, 0, 10, 0, {"efecto": "EFFECT_LOCK_ON"},
     "OP_YaMira", "Fija al rival. El próximo\nataque no fallará."),
    (35, "SHADOW_BONE", "Rebote", "usó", FUEGO, F, 75, 100, 15, 0, {"lejos": 1, "crit": 1},
     "OP_YaRebote", "La bala rebota y da donde\nno se espera."),
    (40, "LIQUIDATION", "Cobertura", "buscó", NORMAL, E, 0, 0, 10, 4, {"proteger": 1},
     "OP_YaCobertura", "Se cubre tras lo que haya.\nLo para todo ese turno."),
    (45, "PRISMATIC_LASER", "Ráfaga", "usó", FUEGO, F, 85, 90, 10, 0, {"lejos": 1, "ambos": 1},
     "OP_YaRafaga", "Varios tiros que dan a\nlos dos rivales."),
    (50, "TEARFUL_LOOK", "Ojo de Halcón", "abrió su", HAKI, E, 0, 0, 15, 0, {"sube": {"attack": 2}},
     "OP_YaOjo", "Su vista de halcón. Sube\nmucho su Ataque."),
    (55, "ZING_ZAP", "Tiro Preciso", "usó", FUEGO, F, 90, 100, 10, 0, {"lejos": 1, "crit": 1},
     "OP_YaPreciso", "Al punto débil. Suele ser\ngolpe crítico."),
    (60, "MIND_BLOWN", "Esquiva", "usó", NORMAL, E, 0, 0, 10, 0, {"sube": {"evasion": 2}},
     "OP_YaEsquiva", "Lee el ataque y lo esquiva.\nSube mucho su Evasión."),
    (65, "PLASMA_FISTS", "Marca", "puso su", HAKI, E, 0, 100, 20, 0, {"baja": {"evasion": 2, "defense": 1}},
     "OP_YaMarca", "Marca al rival. Baja su\nEvasión y su Defensa."),
    (70, "ZIPPY_ZAP", "Concentración", "usó", HAKI, E, 0, 0, 10, 0, {"sube": {"attack": 1, "accuracy": 1, "speed": 1}},
     "OP_YaConcentracion", "Respira y apunta. Sube\nAtaque, Precisión y Vel."),
    (75, "SPLISHY_SPLASH", "Percepción", "usó", HAKI, ES, 90, 100, 10, 0, {"flinch": 20},
     "OP_YaPercepcion", "El Haki ve el hueco y\nataca por ahí."),
    (80, "FLOATY_FALL", "Salva", "disparó una", FUEGO, F, 100, 90, 10, 0, {"lejos": 1, "ambos": 1, "flinch": 20},
     "OP_YaSalva", "Una salva de tiros contra\nlos dos rivales."),
    (85, "PIKA_PAPOW", "Tiro Estelar", "usó", FUEGO, F, 110, 95, 10, 0, {"lejos": 1, "crit": 1},
     "OP_YaEstelar", "Una bala que cruza el\ncielo como una estrella."),
    (90, "BOUNCY_BUBBLE", "Predicción", "usó", HAKI, E, 0, 0, 10, 0, {"sube": {"speed": 2, "evasion": 1}},
     "OP_YaPrediccion", "Ve lo que va a pasar. Sube\nmucho su Vel. y su Evasión."),
    (95, "BUZZY_BUZZ", "Impacto Estelar", "usó", FUEGO, F, 120, 90, 5, 0, {"lejos": 1, "defmenos": 30},
     "OP_YaImpactoEstelar", "Estalla como una estrella.\nPuede bajar la Defensa."),
    (100, "SIZZLY_SLIDE", "Último Disparo", "hizo su", FUEGO, F, 150, 100, 5, 0, {"lejos": 1, "crit": 1},
     "OP_YaUltimo", "Su mejor tiro. No hay\nnada que lo pare."),
]
BONK = [
    (1, "GLITZY_GLOW", "Puñetazo", "dio un", LUCHA, F, 40, 100, 35, 0, {},
     "OP_BkPunetazo", "Un puñetazo directo a la\ncara."),
    (5, "BADDY_BAD", "Guardia", "se puso en", NORMAL, E, 0, 0, 30, 0, {"sube": {"defense": 1}},
     "OP_BkGuardia", "Levanta los puños. Sube\nsu Defensa."),
    (10, "SAPPY_SEED", "Gancho", "dio un", LUCHA, F, 55, 100, 25, 0, {"crit": 1},
     "OP_BkGancho", "Gancho de lado. Suele dar\nen un punto débil."),
    (15, "FREEZY_FROST", "Empuje", "dio un", NORMAL, F, 60, 100, 20, 0, {"flinch": 30},
     "OP_BkEmpuje", "Empuja con todo el cuerpo.\nPuede amedrentar."),
    (20, "SPARKLY_SWIRL", "Paso Firme", "dio un", NORMAL, E, 0, 0, 20, 0, {"sube": {"attack": 1, "defense": 1}},
     "OP_BkPasoFirme", "Planta los pies. Sube su\nAtaque y su Defensa."),
    (25, "VEEVEE_VOLLEY", "Directo", "lanzó un", LUCHA, F, 70, 100, 20, 1, {},
     "OP_BkDirecto", "Golpe recto antes de que\nel rival se mueva."),
    (30, "JAW_LOCK", "Bloqueo", "hizo un", NORMAL, E, 0, 0, 10, 4, {"proteger": 1},
     "OP_BkBloqueo", "Cruza los brazos y lo\npara todo ese turno."),
    (35, "DRAGON_DARTS", "Doble Golpe", "dio un", LUCHA, F, 80, 95, 15, 0, {},
     "OP_BkDoble", "Dos golpes seguidos, uno\ncon cada puño."),
    (40, "OCTOLOCK", "Uppercut", "lanzó un", LUCHA, F, 85, 95, 15, 0, {"flinch": 30},
     "OP_BkUppercut", "De abajo arriba a la\nbarbilla. Amedrenta."),
    (45, "COURT_CHANGE", "Onda de Impacto", "lanzó una", LUCHA, ES, 80, 100, 15, 0, {"ambos": 1},
     "OP_BkOnda", "El golpe suelta una onda\nque da a los dos rivales."),
    (50, "BODY_PRESS", "Carga", "usó", NORMAL, E, 0, 0, 20, 0, {"sube": {"attack": 2}},
     "OP_BkCarga", "Carga el puño. Sube\nmucho su Ataque."),
    (55, "AURA_WHEEL", "Contraataque", "usó", LUCHA, F, 85, 100, 10, 0, {"flinch": 20},
     "OP_BkContra", "Para el golpe y responde.\nPuede amedrentar."),
    (60, "BRANCH_POKE", "Golpe de Suelo", "dio un", TIERRA, F, 90, 100, 10, 0, {"ambos": 1},
     "OP_BkSuelo", "Golpea el suelo y todo\ntiembla a su alrededor."),
    (65, "OBSTRUCT", "Finta Pesada", "hizo una", NORMAL, F, 80, 0, 15, 0, {},
     "OP_BkFinta", "Amaga y golpea de lleno.\nNunca falla."),
    (70, "FALSE_SURRENDER", "Puño Reforzado", "usó", LUCHA, F, 100, 100, 10, 0, {"defmenos": 30},
     "OP_BkReforzado", "Un puño de hierro. Puede\nbajar la Defensa."),
    (75, "METEOR_ASSAULT", "Golpe Sísmico", "dio un", TIERRA, F, 110, 90, 10, 0, {"ambos": 1, "flinch": 20},
     "OP_BkSismico", "Hace temblar la tierra.\nDa a los dos rivales."),
    (80, "STEEL_BEAM", "Doble Gancho", "dio un", LUCHA, F, 105, 95, 10, 0, {"crit": 1},
     "OP_BkDobleGancho", "Dos ganchos a la vez. Suele\ndar en el punto débil."),
    (85, "EXPANDING_FORCE", "Ruptura", "usó", LUCHA, F, 100, 100, 10, 0, {"menos": ({"defense": 1}, 100)},
     "OP_BkRuptura", "Rompe la guardia del\nrival. Baja su Defensa."),
    (90, "STEEL_ROLLER", "Impacto Colosal", "dio un", LUCHA, F, 120, 90, 5, 0, {"flinch": 30},
     "OP_BkColosal", "Un golpe enorme. Puede\namedrentar."),
    (95, "SCALE_SHOT", "Combo Final", "hizo su", LUCHA, F, 130, 95, 5, 0, {"crit": 1},
     "OP_BkCombo", "Todos sus golpes seguidos\nsin respirar."),
    (100, "METEOR_BEAM", "Bonk Supremo", "lanzó su", LUCHA, F, 150, 100, 5, 0, {"flinch": 30},
     "OP_BkSupremo", "Su puño definitivo. Nada\nqueda en pie."),
]
MONSTER = [
    (1, "MISTY_EXPLOSION", "Arañazo", "dio un", NORMAL, F, 40, 100, 35, 0, {},
     "OP_MoAranazo", "Araña al rival con sus\nuñas afiladas."),
    (5, "GRASSY_GLIDE", "Salto", "dio un", CIELO, F, 45, 100, 30, 0, {},
     "OP_MoSalto", "Salta muy alto y cae\nsobre el rival."),
    (10, "RISING_VOLTAGE", "Mordisco", "dio un", NORMAL, F, 60, 100, 25, 0, {"flinch": 30},
     "OP_MoMordisco", "Muerde con fuerza. Puede\namedrentar."),
    (15, "TERRAIN_PULSE", "Coletazo", "dio un", NORMAL, E, 0, 100, 30, 0, {"baja": {"defense": 1}},
     "OP_MoColetazo", "Le da con la cola. Baja\nla Defensa del rival."),
    (20, "POLTERGEIST", "Agilidad", "usó", NORMAL, E, 0, 0, 30, 0, {"sube": {"speed": 2}},
     "OP_MoAgilidad", "Se mueve como un rayo.\nSube mucho su Velocidad."),
    (25, "CORROSIVE_GAS", "Voltereta", "dio una", CIELO, F, 50, 100, 20, 1, {},
     "OP_MoVoltereta", "Da una voltereta y golpea\nantes que nadie."),
    (30, "FLIP_TURN", "Grito", "soltó un", NORMAL, E, 0, 100, 30, 0, {"baja": {"attack": 1}},
     "OP_MoGrito", "Chilla muy fuerte. Baja\nel Ataque del rival."),
    (35, "WICKED_BLOW", "Zarpazo", "dio un", NORMAL, F, 75, 100, 15, 0, {"crit": 1},
     "OP_MoZarpazo", "Zarpazo rápido. Suele dar\nen el punto débil."),
    (40, "SURGING_STRIKES", "Finta", "hizo una", NORMAL, F, 60, 0, 20, 0, {},
     "OP_MoFinta", "Amaga y ataca por el otro\nlado. Nunca falla."),
    (45, "DRAGON_ENERGY", "Rebote", "usó", CIELO, F, 80, 95, 15, 0, {},
     "OP_MoRebote", "Rebota por todas partes y\ncae sobre el rival."),
    (50, "FREEZING_GLARE", "Golpe Veloz", "dio un", NORMAL, F, 70, 100, 15, 1, {},
     "OP_MoVeloz", "Tan rápido que no se ve.\nAtaca primero."),
    (55, "THUNDEROUS_KICK", "Patada Aérea", "dio una", CIELO, F, 85, 95, 15, 0, {"flinch": 20},
     "OP_MoPatada", "Patada desde el aire.\nPuede amedrentar."),
    (60, "GLACIAL_LANCE", "Acrobacia", "hizo una", CIELO, F, 90, 100, 15, 0, {},
     "OP_MoAcrobacia", "Piruetas por todo el campo\nantes de golpear."),
    (65, "ASTRAL_BARRAGE", "Distracción", "usó", NORMAL, E, 0, 100, 20, 0, {"efecto": "EFFECT_TAUNT"},
     "OP_MoDistraccion", "Hace monerías y el rival\nsolo piensa en atacarle."),
    (70, "EERIE_SPELL", "Puño Feroz", "dio un", LUCHA, F, 100, 100, 10, 0, {"defmenos": 30},
     "OP_MoPuno", "Puñetazo de mono furioso.\nPuede bajar la Defensa."),
    (75, "PSYSHIELD_BASH", "Salto Doble", "dio un", CIELO, F, 95, 95, 10, 0, {"ambos": 1},
     "OP_MoSaltoDoble", "Salta dos veces y cae\nsobre los dos rivales."),
    (80, "POWER_SHIFT", "Golpe Giratorio", "dio un", LUCHA, F, 100, 95, 10, 0, {"crit": 1},
     "OP_MoGiro", "Gira como una peonza.\nSuele dar en el punto débil."),
    (85, "STONE_AXE", "Carrera Salvaje", "hizo una", NORMAL, F, 110, 90, 10, 0, {"flinch": 20},
     "OP_MoCarrera", "Corre a cuatro patas y\narrolla al rival."),
    (90, "SPRINGTIDE_STORM", "Combo Simio", "hizo su", LUCHA, F, 110, 95, 10, 0, {"crit": 1},
     "OP_MoCombo", "Golpes, mordiscos y\narañazos sin parar."),
    (95, "MYSTICAL_POWER", "Embestida", "usó", NORMAL, F, 120, 100, 5, 0, {},
     "OP_MoEmbestida", "Se lanza con todo su\npeso contra el rival."),
    (100, "RAGING_FURY", "Furia de Monster", "desató su", LUCHA, F, 150, 100, 5, 0, {"flinch": 30},
     "OP_MoFuria", "Toda la furia del mono.\nNo deja nada en pie."),
]
MAR, ESPADA = "TYPE_WATER", "TYPE_STEEL"
# SEÑOR DE LA COSTA (op_tools/sprites/referencias/senor_costa_completo.webp)
SENOR_COSTA = [
    (1, "WAVE_CRASH", "Mordisco", "dio un", NORMAL, F, 40, 100, 35, 0, {"flinch": 10},
     "OP_ScMordisco", "Abre las fauces y muerde.\nPuede amedrentar."),
    (5, "CHLOROBLAST", "Coletazo", "dio un", NORMAL, E, 0, 100, 30, 0, {"baja": {"defense": 1}},
     "OP_ScColetazo", "Agita la cola en el agua.\nBaja la Defensa del rival."),
    (10, "MOUNTAIN_GALE", "Salpicadura", "lanzó una", MAR, ES, 40, 100, 30, 0, {"lejos": 1},
     "OP_ScSalpicadura", "Levanta agua de golpe\ncontra el rival."),
    (15, "VICTORY_DANCE", "Gruñido", "soltó un", NORMAL, E, 0, 100, 30, 0, {"baja": {"attack": 1}},
     "OP_ScGrunido", "Ruge desde el fondo. Baja\nel Ataque del rival."),
    (20, "HEADLONG_RUSH", "Embestida", "usó", NORMAL, F, 65, 100, 25, 0, {},
     "OP_ScEmbestida", "Se lanza con todo el\ncuerpo contra el rival."),
    (25, "BARB_BARRAGE", "Oleaje", "levantó un", MAR, ES, 65, 100, 20, 0, {"ambos": 1},
     "OP_ScOleaje", "Una ola que barre a los\ndos rivales."),
    (30, "SHELTER", "Sumergirse", "decidió", MAR, E, 0, 0, 10, 4, {"proteger": 1},
     "OP_ScSumergirse", "Se hunde bajo el agua y\nesquiva todo ese turno."),
    (35, "CEASELESS_EDGE", "Golpe de cola", "dio un", NORMAL, F, 75, 100, 15, 0, {"flinch": 20},
     "OP_ScGolpeCola", "Un latigazo con la cola.\nPuede amedrentar."),
    (40, "BLEAKWIND_STORM", "Dentellada", "dio una", NORMAL, F, 80, 100, 15, 0, {"crit": 1},
     "OP_ScDentellada", "Muerde donde más duele.\nSuele dar un golpe crítico."),
    (45, "WILDBOLT_STORM", "Carga acuática", "hizo una", MAR, F, 80, 100, 15, 1, {},
     "OP_ScCargaAcuatica", "Nada a toda velocidad y\ngolpea antes que nadie."),
    (50, "SANDSEAR_STORM", "Remolino", "formó un", MAR, ES, 75, 100, 15, 0, {"lejos": 1, "menos": ({"speed": 1}, 100)},
     "OP_ScRemolino", "Un remolino que atrapa al\nrival. Baja su Velocidad."),
    (55, "LUNAR_BLESSING", "Oleada", "levantó una", MAR, ES, 90, 100, 10, 0, {"ambos": 1},
     "OP_ScOleada", "Una oleada enorme contra\nlos dos rivales."),
    (60, "SILK_TRAP", "Agitación", "entró en", MAR, E, 0, 0, 20, 0, {"sube": {"attack": 1, "speed": 1}},
     "OP_ScAgitacion", "Se agita en el mar. Sube\nsu Ataque y su Velocidad."),
    (65, "LUMINA_CRASH", "Acecho", "empezó su", NORMAL, E, 0, 0, 20, 0, {"efecto": "EFFECT_LOCK_ON"},
     "OP_ScAcecho", "Fija la mirada en su\npresa. No fallará."),
    (70, "SPICY_EXTRACT", "Mordida feroz", "dio una", NORMAL, F, 100, 95, 10, 0, {"flinch": 30},
     "OP_ScMordidaFeroz", "Cierra las fauces con\ntoda su fuerza."),
    (75, "SPIN_OUT", "Barrido", "hizo un", NORMAL, F, 95, 100, 10, 0, {"ambos": 1},
     "OP_ScBarrido", "Barre la superficie con\nel cuerpo entero."),
    (80, "POPULATION_BOMB", "Tifón", "desató un", MAR, ES, 110, 80, 5, 0, {"ambos": 1},
     "OP_ScTifon", "Viento y agua giran sobre\nlos dos rivales."),
    (85, "GLAIVE_RUSH", "Embestida marina", "usó", MAR, F, 120, 90, 5, 0, {"flinch": 20},
     "OP_ScEmbestidaMarina", "Sale del agua y arrolla\nal rival."),
    (90, "TRIPLE_DIVE", "Oleaje gigante", "levantó un", MAR, ES, 120, 90, 5, 0, {"ambos": 1},
     "OP_ScOleajeGigante", "Una ola gigante que lo\ncubre todo."),
    (95, "MORTAL_SPIN", "Fauces", "abrió sus", NORMAL, F, 130, 95, 5, 0, {"crit": 1},
     "OP_ScFauces", "Unas fauces enormes que se\ntragan al rival."),
    (100, "FILLET_AWAY", "Furia del mar", "desató la", MAR, ES, 150, 100, 5, 0, {"flinch": 30},
     "OP_ScFuria", "Todo el mar contra el\nrival. Su golpe final."),
]
# HIGUMA (op_tools/sprites/referencias/higuma_completo.webp)
HIGUMA = [
    (1, "FLOWER_TRICK", "Tajo", "dio un", ESPADA, F, 40, 100, 35, 0, {"corte": 1},
     "OP_HgTajo", "Un tajo con su sable.\nLo primero que aprende."),
    (5, "TORCH_SONG", "Empujón", "dio un", NORMAL, F, 45, 100, 35, 0, {},
     "OP_HgEmpujon", "Aparta al rival de un\nempujón."),
    (10, "AQUA_STEP", "Intimidar", "quiso", NORMAL, E, 0, 100, 30, 0, {"baja": {"attack": 1}},
     "OP_HgIntimidar", "Se ríe con desprecio. Baja\nel Ataque del rival."),
    (15, "RAGING_BULL", "Guardia", "se puso en", NORMAL, E, 0, 0, 30, 0, {"sube": {"defense": 1}},
     "OP_HgGuardia", "Pone el sable delante.\nSube su Defensa."),
    (20, "MAKE_IT_RAIN", "Golpe bajo", "dio un", NORMAL, F, 55, 100, 20, 1, {},
     "OP_HgGolpeBajo", "Un golpe a traición antes\nde que el rival se mueva."),
    (25, "RUINATION", "Estocada", "lanzó una", ESPADA, F, 65, 100, 20, 0, {"corte": 1, "crit": 1},
     "OP_HgEstocada", "Pincha con la punta. Suele\ndar en el punto débil."),
    (30, "ELECTRO_DRIFT", "Finta", "hizo una", NORMAL, F, 60, 0, 20, 0, {},
     "OP_HgFinta", "Amaga por un lado y ataca\npor el otro. Nunca falla."),
    (35, "SHED_TAIL", "Corte lateral", "dio un", ESPADA, F, 75, 100, 15, 0, {"corte": 1},
     "OP_HgCorteLateral", "Un sablazo de lado con\ntodo el brazo."),
    (40, "CHILLY_RECEPTION", "Patada", "dio una", LUCHA, F, 80, 100, 15, 0, {"flinch": 20},
     "OP_HgPatada", "Una patada sucia al\nestómago. Amedrenta."),
    (45, "TIDY_UP", "Desarme", "intentó un", NORMAL, E, 0, 100, 20, 0, {"baja": {"attack": 2}},
     "OP_HgDesarme", "Le quita el arma al rival.\nBaja mucho su Ataque."),
    (50, "SNOWSCAPE", "Corte doble", "dio un", ESPADA, F, 85, 95, 15, 0, {"corte": 1},
     "OP_HgCorteDoble", "Dos sablazos seguidos, ida\ny vuelta."),
    (55, "HYPER_DRILL", "Embestida", "usó", NORMAL, F, 90, 100, 10, 0, {},
     "OP_HgEmbestida", "Carga con todo su cuerpo\ncontra el rival."),
    (60, "TWIN_BEAM", "Parada", "hizo una", ESPADA, E, 0, 0, 10, 4, {"proteger": 1},
     "OP_HgParada", "Para todos los golpes con\nel sable ese turno."),
    (65, "RAGE_FIST", "Contraataque", "usó", NORMAL, F, 85, 100, 10, 0, {"flinch": 20},
     "OP_HgContra", "Desvía el golpe y\nresponde. Amedrenta."),
    (70, "BITTER_BLADE", "Tajo fuerte", "dio un", ESPADA, F, 100, 95, 10, 0, {"corte": 1, "defmenos": 30},
     "OP_HgTajoFuerte", "Un tajo con todo. Puede\nbajar la Defensa."),
    (75, "DOUBLE_SHOCK", "Paso rápido", "dio un", NORMAL, E, 0, 0, 20, 0, {"sube": {"speed": 2}},
     "OP_HgPasoRapido", "Se mueve como una sombra.\nSube mucho su Velocidad."),
    (80, "COMEUPPANCE", "Golpe de pomo", "dio un", NORMAL, F, 95, 100, 10, 0, {"flinch": 30},
     "OP_HgPomo", "Golpea con la empuñadura.\nPuede amedrentar."),
    (85, "HYDRO_STEAM", "Corte cruzado", "dio un", ESPADA, F, 110, 95, 10, 0, {"corte": 1, "crit": 1},
     "OP_HgCorteCruzado", "Dos tajos en cruz. Suele\ndar en el punto débil."),
    (90, "BLOOD_MOON", "Ataque sorpresa", "lanzó un", NORMAL, F, 90, 100, 10, 1, {"flinch": 20},
     "OP_HgSorpresa", "Ataca a traición antes de\nque nadie se mueva."),
    (95, "IVY_CUDGEL", "Tajo certero", "dio un", ESPADA, F, 120, 0, 5, 0, {"corte": 1, "crit": 1},
     "OP_HgCertero", "Un tajo que nunca falla y\nbusca el punto débil."),
    (100, "FICKLE_BEAM", "Corte Bandido", "lanzó su", ESPADA, F, 150, 100, 5, 0, {"corte": 1, "flinch": 30},
     "OP_HgBandido", "El sablazo del jefe de los\nbandidos. Su golpe final."),
]
LARGO = {"SNIPE_SHOT": "Disparo de Pistola", "MAGIC_POWDER": "Defensa de la Tripulación",
         "FIERY_WRATH": "Fuego de Cobertura",
         "TRIPLE_ARROWS": "Haki de Observación", "SUPERCELL_SLAM": "Haki del Conquistador",
         "ALLURING_VOICE": "Tiro de Larga Distancia", "DIRE_CLAW": "Presión Constante",
         "TAKE_HEART": "apuntar", "GRAV_APPLE": "estratega", "STUFF_CHEEKS": "Carne Gigante",
         "FICKLE_BEAM": "Corte del Bandido"}
PERSONAJES = [("LUCKY ROUX", "sOP_LuckyRouxLevelUpLearnset", LUCKY), ("BENN BECKMAN", "sOP_BennLevelUpLearnset", BENN),
              ("YASOPP", "sOP_YasoppLevelUpLearnset", YASOPP), ("BONK PUNCH", "sOP_BonkLevelUpLearnset", BONK),
              ("MONSTER", "sOP_MonsterLevelUpLearnset", MONSTER),
              ("SEÑOR DE LA COSTA", "sOP_SenorCostaLevelUpLearnset", SENOR_COSTA),
              ("HIGUMA", "sOP_HigumaLevelUpLearnset", HIGUMA)]
TODAS = LUCKY + BENN + YASOPP + BONK + MONSTER + SENOR_COSTA + HIGUMA
# Fase 2: ZORO, NAMI, KOBY, HELMEPPO, MORGAN y ALVIDA (op_tools/combate/fase2_tecnicas.py)
import fase2_tecnicas as F2
PERSONAJES += F2.PERSONAJES
TODAS += F2.TODAS


def entrada(t):
    nivel, hueco, nombre, verbo, tipo, clase, pot, prec, pp, prio, ex, anim, desc = t
    if not ({"lejos", "cura", "proteger", "efecto", "menos"} & set(ex)):
        return ST.entrada(t)
    if "efecto" in ex:                                   # Mofa, Fijar blanco: el efecto tal cual
        ex2 = dict(ex)
        del ex2["efecto"]
        e = ST.entrada((nivel, hueco, nombre, verbo, tipo, clase, pot, prec, pp, prio, ex2, anim, desc))
        return e.replace("        .effect = EFFECT_STAT_CHANGE,", "        .effect = %s," % ex["efecto"])
    if "lejos" in ex and not ({"menos"} & set(ex)):
        ex2 = {k: v for k, v in ex.items() if k != "lejos"}
        e = ST.entrada((nivel, hueco, nombre, verbo, tipo, clase, pot, prec, pp, prio, ex2, anim, desc))
        return e.replace("        .makesContact = TRUE,\n", "")
    if "menos" in ex:
        stats, prob = ex["menos"]
        ex2 = {k: v for k, v in ex.items() if k not in ("menos", "lejos")}
        e = ST.entrada((nivel, hueco, nombre, verbo, tipo, clase, pot, prec, pp, prio, ex2, anim, desc))
        if "lejos" in ex:
            e = e.replace("        .makesContact = TRUE,\n", "")
        efecto = ("        .additionalEffects = ADDITIONAL_EFFECTS({\n            .moveEffect = MOVE_EFFECT_STAT_MINUS,\n"
                  + "".join("            .%s = %d,\n" % kv for kv in stats.items())
                  + "            .chance = %d,\n        }),\n" % prob)
        return e.replace("        .contestEffect", efecto + "        .contestEffect", 1)
    # cura y proteger: estado sobre sí mismo
    l1, l2 = desc.split("\n")
    o = ["    [MOVE_%s] =" % hueco, "    {",
         '        .name = COMPOUND_STRING("%s"),' % nombre,
         "        .description = COMPOUND_STRING(",
         '            "%s\\n"' % l1, '            "%s"),' % l2]
    if "cura" in ex:
        o += ["        .effect = EFFECT_RESTORE_HP,"]
    else:
        o += ["        .effect = EFFECT_PROTECT,"]
    o += ["        .power = 0,", "        .type = %s," % tipo, "        .accuracy = 0,", "        .pp = %d," % pp,
          "        .target = TARGET_USER,", "        .priority = %d," % prio,
          "        .category = DAMAGE_CATEGORY_STATUS,"]
    if "cura" in ex:
        o += ["        .ignoresProtect = TRUE,", "        .mirrorMoveBanned = TRUE,", "        .healingMove = TRUE,",
              "        .snatchAffected = TRUE,",
              "        .additionalEffects = ADDITIONAL_EFFECTS({",
              "            .moveEffect = MOVE_EFFECT_RESTORE_HP,",
              "            .argument.maxHpFraction = %d," % ex["cura"], "        }),"]
    else:
        o += ["        .argument = { .protectMethod = PROTECT_NORMAL },",
              "        .ignoresProtect = TRUE,", "        .mirrorMoveBanned = TRUE,", "        .metronomeBanned = TRUE,",
              "        .copycatBanned = TRUE,", "        .assistBanned = TRUE,",
              "        .additionalEffects = ADDITIONAL_EFFECTS({",
              "            .moveEffect = MOVE_EFFECT_PROTECT,", "        }),"]
    o += ["        .contestEffect = CONTEST_EFFECT_HIGHLY_APPEALING,",
          "        .contestCategory = CONTEST_CATEGORY_TOUGH,",
          "        .contestComboStarterId = 0,",
          "        .contestComboMoves = {0},",
          "        .battleAnimScript = gBattleAnimMove_%s," % anim,
          "    },", ""]
    return "\n".join(o) + "\n"


def mensaje(tec):
    """El mensaje de uso: '¡LUCKY ROUX usó\\nDisparo de Pistola!'."""
    LARGO.update(F2.LARGO)
    return "%s\\n%s" % (tec[3], LARGO.get(tec[1], tec[2]))


def main():
    LARGO.update(F2.LARGO)
    t = open(ST.MOVES).read()
    for quien, _, lista in PERSONAJES:
        for tec in lista:
            assert len(tec[2]) <= 16, tec[2]
            hueco = tec[1]
            i = t.index("    [MOVE_%s] =\n    {\n" % hueco)
            j = t.index("\n    },\n", i) + len("\n    },\n")
            while t[j] == "\n":
                j += 1
            com = "    // ONE PIECE: técnica de %s (Nv. %d)\n" % (quien, tec[0])
            k = t.rfind("\n", 0, i - 1) + 1
            if t[k:i].startswith("    // ONE PIECE: técnica de"):
                i = k
            t = t[:i] + com + entrada(tec) + "\n" + t[j:]
    open(ST.MOVES, "w").write(t)

    l = open(ST.LEARN).read()
    for quien, simb, lista in PERSONAJES:
        cab = "static const struct LevelUpMove %s[] = {" % simb
        cuerpo = cab + "\n"
        for tec in lista:
            cuerpo += "    LEVEL_UP_MOVE(%3d, MOVE_%s),%s// %s\n" % (
                tec[0], tec[1], " " * max(1, 22 - len(tec[1])), LARGO.get(tec[1], tec[2]))
        cuerpo += "    LEVEL_UP_END\n};\n"
        if cab in l:
            i = l.index(cab)
            j = l.index("};\n", i) + 3
            l = l[:i] + cuerpo + l[j:]
        else:
            l = l.rstrip("\n") + "\n\n// ONE PIECE: %s (op_tools/combate/tripulacion_tecnicas.py)\n" % quien + cuerpo
    open(ST.LEARN, "w").write(l)
    ST.escribir_mensajes()
    print("tripulación: %d técnicas" % len(TODAS))


if __name__ == "__main__":
    main()
