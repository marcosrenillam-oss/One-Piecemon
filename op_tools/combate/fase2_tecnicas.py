#!/usr/bin/env python3
"""Las 21 técnicas de ZORO, NAMI, KOBY, HELMEPPO, MORGAN y ALVIDA (Fase 2), una cada 5 niveles,
con los nombres de la tabla de movimientos de sus láminas
(op_tools/sprites/referencias/<nombre>_completo.webp). Cada técnica usa el efecto dibujado en su
fila (op_tools/sprites/fase2_efectos.py) y su animación la escribe guiones() para anims.py.

tripulacion_tecnicas.py las añade a sus listas: entradas de moves_info.h, sOP_<X>LevelUpLearnset
y mensajes de combate. Los huecos son movimientos vanilla que el juego no usa.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shanks_tecnicas as ST

F, ES, E = ST.F, ST.ES, ST.E
NORMAL, LUCHA, ESPADA, HAKI = "TYPE_NORMAL", "TYPE_FIGHTING", "TYPE_STEEL", "TYPE_PSYCHIC"
FUEGO, HIELO, RAYO, CIELO = "TYPE_FIRE", "TYPE_ICE", "TYPE_ELECTRIC", "TYPE_FLYING"
MAR, SOMBRA, TIERRA = "TYPE_WATER", "TYPE_DARK", "TYPE_GROUND"

HUECOS = (
    "KARATE_CHOP", "DOUBLE_SLAP", "VISE_GRIP", "RAZOR_WIND", "WING_ATTACK", "WHIRLWIND", "SLAM",
    "VINE_WHIP", "DOUBLE_KICK", "JUMP_KICK", "ROLLING_KICK", "HORN_ATTACK", "TAKE_DOWN", "THRASH",
    "TWINEEDLE", "PIN_MISSILE", "LEER", "ACID", "WATER_GUN", "PSYBEAM", "AURORA_BEAM",
    "SUBMISSION", "ABSORB", "MEGA_DRAIN", "SLEEP_POWDER", "PETAL_DANCE", "DRAGON_RAGE", "ROCK_THROW",
    "AGILITY", "RAGE", "NIGHT_SHADE", "MINIMIZE", "SMOKESCREEN", "HAZE", "EGG_BOMB",
    "LICK", "SMOG", "SLUDGE", "BONE_CLUB", "SKULL_BASH", "SPIKE_CANNON", "CONSTRICT",
    "KINESIS", "HIGH_JUMP_KICK", "POISON_GAS", "BARRAGE", "LEECH_LIFE", "LOVELY_KISS", "SKY_ATTACK",
    "CRABHAMMER", "FURY_SWIPES", "BONEMERANG", "SHARPEN", "SUPER_FANG", "SLASH", "MIND_READER",
    "NIGHTMARE", "FLAME_WHEEL", "AEROBLAST", "COTTON_SPORE", "SPITE", "POWDER_SNOW", "SWEET_KISS",
    "OCTAZOOKA", "SPIKES", "ZAP_CANNON", "FORESIGHT", "BONE_RUSH", "LOCK_ON", "OUTRAGE",
    "CHARM", "ROLLOUT", "FALSE_SWIPE", "SPARK", "FURY_CUTTER", "HEAL_BELL", "SACRED_FIRE",
    "DYNAMIC_PUNCH", "DRAGON_BREATH", "PURSUIT", "RAPID_SPIN", "VITAL_THROW", "MORNING_SUN", "SYNTHESIS",
    "MOONLIGHT", "CROSS_CHOP", "TWISTER", "RAIN_DANCE", "SUNNY_DAY", "BEAT_UP", "UPROAR",
    "STOCKPILE", "SPIT_UP", "SWALLOW", "HAIL", "TORMENT", "FLATTER", "MEMENTO",
    "SMELLING_SALTS", "FOLLOW_ME", "CHARGE", "HELPING_HAND", "TRICK", "ROLE_PLAY", "RECYCLE",
    "KNOCK_OFF", "SKILL_SWAP", "IMPRISON", "REFRESH", "GRUDGE", "CAMOUFLAGE", "TAIL_GLOW",
    "LUSTER_PURGE", "MIST_BALL", "FEATHER_DANCE", "TEETER_DANCE", "BLAZE_KICK", "MUD_SPORT", "ICE_BALL",
    "NEEDLE_ARM", "SLACK_OFF", "HYPER_VOICE", "CRUSH_CLAW", "ASTONISH", "FAKE_TEARS", "AIR_CUTTER",
)

# (nivel, nombre de la lámina, verbo, tipo, clase, potencia, precisión, pp, prioridad, {extras},
#  descripción, animación). Animaciones: corte, golpe, lanza (el efecto viaja al rival),
#  carrera (se lanza contra el rival), cielo (cae sobre el rival), rival (estado sobre el rival),
#  yo (estado sobre sí mismo), final (la técnica definitiva).
ZORO = [
    (1, "Onigiri", "usó", ESPADA, F, 40, 100, 35, 0, {"corte": 1}, "Corte veloz en diagonal\ncon las tres espadas.", "corte"),
    (5, "Tora Gari", "usó", ESPADA, F, 45, 100, 30, 0, {"corte": 1}, "Corte descendente feroz,\ncomo la zarpa de un tigre.", "corte"),
    (10, "Sanzen Sekai", "usó", ESPADA, F, 55, 100, 25, 0, {"corte": 1, "crit": 1}, "Triple corte en rápida\nsucesión. Busca el hueco.", "corte"),
    (15, "Tatsumaki", "usó", ESPADA, ES, 55, 95, 20, 0, {"ambos": 1}, "Tajo giratorio que lanza\nun tornado a los rivales.", "lanza"),
    (20, "Yaki Oni Giri", "usó", FUEGO, F, 65, 100, 20, 0, {"corte": 1}, "Corte ardiente de gran\npotencia.", "corte"),
    (25, "Shishi Sonson", "usó", ESPADA, F, 70, 0, 20, 0, {"corte": 1, "crit": 1}, "Estocada recta de alta\nprecisión. Nunca falla.", "carrera"),
    (30, "36 Pound Ho", "lanzó", ESPADA, ES, 70, 100, 15, 0, {}, "Corte de aire pesado que\nvuela hasta el rival.", "lanza"),
    (35, "72 Pound Ho", "lanzó", ESPADA, ES, 80, 100, 15, 0, {}, "Dos cortes de aire pesados\nconsecutivos.", "lanza"),
    (40, "108 Pound Ho", "lanzó", ESPADA, ES, 90, 95, 10, 0, {}, "Tres cortes de aire\ndevastadores.", "lanza"),
    (45, "Rashomon", "usó", ESPADA, F, 85, 100, 10, 0, {"corte": 1, "defmenos": 30}, "Corte cruzado que rompe\ndefensas.", "corte"),
    (50, "Enbima Yonezu Oni Giri", "usó", ESPADA, F, 90, 100, 10, 0, {"corte": 1}, "Embestida con múltiples\ncortes.", "carrera"),
    (55, "Asura", "invocó a", HAKI, ES, 95, 100, 10, 0, {"flinch": 20}, "Manifiesta a Asura y ataca\ncon nueve espadas.", "final"),
    (60, "Ichibugin", "usó", ESPADA, F, 100, 95, 10, 0, {"corte": 1}, "Corte concentrado de gran\nalcance.", "carrera"),
    (65, "Daishinkan", "usó", ESPADA, F, 100, 100, 10, 0, {"corte": 1, "crit": 1}, "Tajo amplio de una sola\nhoja.", "corte"),
    (70, "Kokujo O Tatsumaki", "usó", ESPADA, ES, 105, 90, 10, 0, {"ambos": 1}, "Un gran tornado de cortes\ncontra los rivales.", "lanza"),
    (75, "1080 Pound Ho", "lanzó", ESPADA, ES, 110, 95, 5, 0, {}, "Serie masiva de cortes de\naltísimo impacto.", "lanza"),
    (80, "Purgatory Oni Giri", "usó", FUEGO, F, 115, 95, 5, 0, {"corte": 1}, "Corte infernal que\nconsume al rival.", "corte"),
    (85, "Enma", "desenvainó", HAKI, F, 120, 95, 5, 0, {"corte": 1}, "Corte potenciado con la\nfuerza de Enma.", "lanza"),
    (90, "Asura Bakkei", "usó", HAKI, ES, 120, 90, 5, 0, {"flinch": 30}, "Asura en un corte de gran\nalcance.", "final"),
    (95, "Rey del Infierno", "desató al", HAKI, E, 0, 0, 5, 0, {"sube": {"attack": 2, "speed": 1}}, "Desata el estilo del Rey\ndel Infierno. Sube Ataque.", "yo"),
    (100, "Ippyakusanjo Hiryu Jigoku", "usó", HAKI, ES, 150, 100, 5, 0, {"flinch": 30}, "Corte final que baja como\nun dragón infernal.", "final"),
]
NAMI = [
    (1, "Bastonazo", "dio un", NORMAL, F, 40, 100, 35, 0, {}, "Golpe con el bastón.\nLo primero que aprende.", "golpe"),
    (5, "Esquiva", "usó", NORMAL, E, 0, 0, 20, 0, {"sube": {"evasion": 1}}, "Esquiva un ataque. Sube\nsu Evasión.", "yo"),
    (10, "Golpe rápido", "dio un", NORMAL, F, 40, 100, 30, 1, {}, "Dos golpes rápidos con el\nbastón. Va primero.", "golpe"),
    (15, "Hurto", "intentó un", SOMBRA, F, 55, 100, 25, 0, {}, "Intenta robar objetos o\nberries al rival.", "rival"),
    (20, "Guardia", "se puso en", NORMAL, E, 0, 0, 30, 0, {"sube": {"defense": 1}}, "Se pone en guardia. Sube\nsu Defensa.", "yo"),
    (25, "Barrido", "dio un", NORMAL, F, 55, 100, 20, 0, {"flinch": 20}, "Ataque bajo que puede\nhacer caer al rival.", "golpe"),
    (30, "Cool Ball", "lanzó una", HIELO, ES, 60, 100, 20, 0, {}, "Lanza una bola de aire\nfrío.", "lanza"),
    (35, "Heat Ball", "lanzó una", FUEGO, ES, 65, 100, 20, 0, {}, "Lanza una bola de aire\ncaliente.", "lanza"),
    (40, "Thunder Ball", "lanzó una", RAYO, ES, 70, 100, 15, 0, {}, "Lanza una bola con carga\neléctrica.", "lanza"),
    (45, "Mirage Tempo", "usó", NORMAL, E, 0, 100, 15, 0, {"baja": {"accuracy": 1}}, "Crea imágenes falsas que\nconfunden al rival.", "rival"),
    (50, "Cyclone Tempo", "usó", CIELO, ES, 75, 95, 15, 0, {"ambos": 1}, "Genera un pequeño ciclón\nque daña a los rivales.", "rival"),
    (55, "Thunderbolt Tempo", "usó", RAYO, ES, 90, 100, 10, 0, {}, "Invoca un rayo sobre el\nrival. Daño eléctrico.", "cielo"),
    (60, "Rain Tempo", "usó", MAR, ES, 80, 100, 10, 0, {}, "Hace llover con fuerza\nsobre el rival.", "cielo"),
    (65, "Fog Tempo", "usó", NORMAL, E, 0, 100, 10, 0, {"baja": {"accuracy": 2}}, "Una densa niebla. Baja\nmucho la Precisión.", "rival"),
    (70, "Thunder Lance Tempo", "usó", RAYO, ES, 100, 95, 10, 0, {}, "Concentra un rayo en forma\nde lanza.", "lanza"),
    (75, "Gust Sword", "usó", CIELO, ES, 95, 100, 10, 0, {}, "Corta al rival con una\nhoja de viento.", "lanza"),
    (80, "Black Ball", "lanzó una", SOMBRA, ES, 90, 100, 10, 0, {"ambos": 1}, "Nubes de tormenta que se\nexpanden y oscurecen.", "cielo"),
    (85, "Thunder Breed Tempo", "usó", RAYO, ES, 110, 90, 5, 0, {"ambos": 1}, "Desata una gran descarga\neléctrica en área.", "cielo"),
    (90, "Weather Egg", "usó", NORMAL, E, 0, 0, 5, 0, {"sube": {"spAtk": 2}}, "Un huevo del clima. Sube\nmucho su At. Especial.", "yo"),
    (95, "Zeus Breeze Tempo", "usó", RAYO, ES, 120, 95, 5, 0, {}, "Manipula nubes de tormenta\ncon el Clima-Tact.", "cielo"),
    (100, "Raitei", "invocó a", RAYO, ES, 150, 100, 5, 0, {"flinch": 30}, "Su técnica final. Un rayo\ncolosal del cielo.", "final"),
]
KOBY = [
    (1, "Empujón", "dio un", NORMAL, F, 40, 100, 35, 0, {}, "Aparta al rival de un\nempujón.", "golpe"),
    (5, "Guardia", "se puso en", NORMAL, E, 0, 0, 30, 0, {"sube": {"defense": 1}}, "Se cubre con los brazos.\nSube su Defensa.", "yo"),
    (10, "Esquiva", "usó", NORMAL, E, 0, 0, 20, 0, {"sube": {"evasion": 1}}, "Se aparta del golpe. Sube\nsu Evasión.", "yo"),
    (15, "Puñetazo", "dio un", LUCHA, F, 50, 100, 30, 0, {}, "Un puñetazo con todas sus\nganas.", "golpe"),
    (20, "Paso rápido", "dio un", NORMAL, E, 0, 0, 20, 0, {"sube": {"speed": 2}}, "Se mueve muy rápido. Sube\nmucho su Velocidad.", "yo"),
    (25, "Entrenamiento", "recordó su", LUCHA, E, 0, 0, 20, 0, {"sube": {"attack": 1}}, "Lo aprendido con Garp.\nSube su Ataque.", "yo"),
    (30, "Golpe firme", "dio un", LUCHA, F, 65, 100, 20, 0, {}, "Un golpe seco y bien\nplantado.", "golpe"),
    (35, "Patada", "dio una", LUCHA, F, 70, 100, 20, 0, {"flinch": 10}, "Una patada alta.\nPuede amedrentar.", "carrera"),
    (40, "Defensa", "usó", NORMAL, E, 0, 0, 20, 0, {"sube": {"defense": 2}}, "Postura defensiva. Sube\nmucho su Defensa.", "yo"),
    (45, "Contraataque", "usó", LUCHA, F, 75, 100, 15, 0, {"flinch": 20}, "Desvía el golpe y\nresponde. Amedrenta.", "golpe"),
    (50, "Soru", "usó", NORMAL, F, 70, 100, 15, 1, {}, "Se mueve tan rápido que\ndesaparece. Va primero.", "carrera"),
    (55, "Golpe veloz", "dio un", LUCHA, F, 80, 100, 15, 0, {"crit": 1}, "Golpe rapidísimo. Suele\ndar en el punto débil.", "carrera"),
    (60, "Desplazamiento", "usó", NORMAL, E, 0, 0, 15, 0, {"sube": {"speed": 2}}, "Cambia de sitio sin que\nse note. Sube su Velocidad.", "yo"),
    (65, "Observación", "usó el Haki de", HAKI, E, 0, 0, 10, 0, {"sube": {"evasion": 2}}, "Haki de Observación. Sube\nmucho su Evasión.", "yo"),
    (70, "Evasión", "usó", NORMAL, E, 0, 0, 10, 0, {"sube": {"evasion": 1, "speed": 1}}, "Esquiva y se recoloca.\nSube Evasión y Velocidad.", "yo"),
    (75, "Determinación", "mostró su", HAKI, E, 0, 0, 10, 0, {"sube": {"attack": 2}}, "Nunca se rinde. Sube\nmucho su Ataque.", "yo"),
    (80, "Impacto", "usó", LUCHA, F, 100, 100, 10, 0, {"flinch": 20}, "Un impacto que hace temblar\nal rival.", "golpe"),
    (85, "Golpe concentrado", "dio un", LUCHA, F, 110, 95, 5, 0, {"crit": 1}, "Concentra toda su fuerza\nen un solo puño.", "golpe"),
    (90, "Defensa de aliados", "usó", HAKI, E, 0, 0, 5, 4, {"proteger": 1}, "Protege a todos ese turno\ncon su Haki.", "yo"),
    (95, "Puño de justicia", "dio un", LUCHA, F, 120, 100, 5, 0, {"flinch": 30}, "El puño de un marine de\nverdad.", "golpe"),
    (100, "Honesty Impact", "usó", HAKI, F, 150, 100, 5, 0, {"flinch": 30}, "Su técnica final. Un golpe\nde pura voluntad.", "final"),
]
HELMEPPO = [
    (1, "Empujón", "dio un", NORMAL, F, 40, 100, 35, 0, {}, "Empuja al rival y puede\ndesestabilizarlo.", "golpe"),
    (5, "Guardia", "se puso en", NORMAL, E, 0, 0, 30, 0, {"sube": {"defense": 1}}, "Reduce el daño recibido.\nSube su Defensa.", "yo"),
    (10, "Esquiva", "usó", NORMAL, E, 0, 0, 20, 0, {"sube": {"evasion": 1}}, "Evita un ataque. Sube su\nEvasión.", "yo"),
    (15, "Golpe torpe", "dio un", NORMAL, F, 60, 85, 25, 0, {}, "Golpe descoordinado que\npuede fallar.", "golpe"),
    (20, "Patada", "dio una", LUCHA, F, 55, 100, 25, 0, {}, "Patada frontal que inflige\ndaño.", "golpe"),
    (25, "Amenaza", "soltó una", SOMBRA, E, 0, 100, 25, 0, {"baja": {"attack": 1}}, "Intimida al rival. Baja\nsu Ataque.", "rival"),
    (30, "Tajo", "dio un", ESPADA, F, 60, 100, 20, 0, {"corte": 1}, "Corte con kukri que\ninflige daño.", "corte"),
    (35, "Corte rápido", "dio un", ESPADA, F, 50, 100, 20, 1, {"corte": 1}, "Corte veloz con el kukri.\nVa primero.", "corte"),
    (40, "Paso lateral", "dio un", NORMAL, E, 0, 0, 20, 0, {"sube": {"speed": 1, "evasion": 1}}, "Se desplaza a un lado.\nSube Velocidad y Evasión.", "yo"),
    (45, "Parada", "hizo una", ESPADA, E, 0, 0, 10, 4, {"proteger": 1}, "Desvía el ataque enemigo\nese turno.", "yo"),
    (50, "Doble corte", "dio un", ESPADA, F, 80, 100, 15, 0, {"corte": 1}, "Dos tajos consecutivos con\nambos kukris.", "corte"),
    (55, "Kukri giratorio", "lanzó su", ESPADA, F, 85, 95, 15, 0, {"corte": 1, "ambos": 1}, "Giro con los kukris que\ndaña a los rivales.", "lanza"),
    (60, "Contraataque", "usó", ESPADA, F, 85, 100, 10, 0, {"corte": 1, "flinch": 20}, "Responde al ataque con un\ncorte. Amedrenta.", "corte"),
    (65, "Embestida", "usó", NORMAL, F, 90, 100, 10, 0, {}, "Carga y golpea al rival\ncon todo el cuerpo.", "carrera"),
    (70, "Corte cruzado", "dio un", ESPADA, F, 95, 100, 10, 0, {"corte": 1, "crit": 1}, "Tajo en X. Suele dar en\nel punto débil.", "corte"),
    (75, "Barrido doble", "dio un", ESPADA, F, 90, 95, 10, 0, {"corte": 1, "ambos": 1}, "Corte rasante a las\npiernas de los rivales.", "corte"),
    (80, "Agilidad", "usó", NORMAL, E, 0, 0, 15, 0, {"sube": {"speed": 2}}, "Se vuelve muy ágil. Sube\nmucho su Velocidad.", "yo"),
    (85, "Ráfaga de cortes", "lanzó una", ESPADA, F, 110, 95, 5, 0, {"corte": 1}, "Serie de cortes muy\nrápidos.", "corte"),
    (90, "Intercepción", "hizo una", NORMAL, F, 80, 100, 10, 1, {}, "Se adelanta al rival y\nataca primero.", "carrera"),
    (95, "Defensa marina", "adoptó la", NORMAL, E, 0, 0, 10, 0, {"sube": {"defense": 2}}, "Postura de la Marine. Sube\nmucho su Defensa.", "yo"),
    (100, "Doble kukri final", "usó", ESPADA, F, 150, 100, 5, 0, {"corte": 1, "flinch": 30}, "Su técnica definitiva: un\ndoble corte con los kukri.", "final"),
]
MORGAN = [
    (1, "Tajo", "dio un", ESPADA, F, 40, 100, 35, 0, {"corte": 1}, "Un tajo con su hacha.\nLo primero que aprende.", "corte"),
    (5, "Empujón", "dio un", NORMAL, F, 45, 100, 35, 0, {}, "Aparta al rival con su\ncorpachón.", "golpe"),
    (10, "Guardia", "se puso en", NORMAL, E, 0, 0, 30, 0, {"sube": {"defense": 1}}, "Pone el hacha delante.\nSube su Defensa.", "yo"),
    (15, "Hachazo", "dio un", ESPADA, F, 60, 100, 25, 0, {"corte": 1}, "Un golpe seco con la mano\nde hacha.", "corte"),
    (20, "Barrido", "dio un", NORMAL, F, 60, 100, 20, 0, {"ambos": 1}, "Barre el suelo con el\nhacha a los rivales.", "golpe"),
    (25, "Golpe fuerte", "dio un", LUCHA, F, 70, 100, 20, 0, {}, "Un puñetazo de capitán con\ntodo su peso.", "golpe"),
    (30, "Intimidación", "usó", SOMBRA, E, 0, 100, 20, 0, {"baja": {"attack": 1}}, "Mirada de capitán. Baja\nel Ataque del rival.", "rival"),
    (35, "Orden", "dio una", NORMAL, E, 0, 0, 20, 0, {"sube": {"attack": 1}}, "Da una orden a gritos.\nSube su Ataque.", "yo"),
    (40, "Carga", "usó", NORMAL, F, 80, 100, 15, 0, {}, "Carga contra el rival\ncon todo su peso.", "carrera"),
    (45, "Hacha giratoria", "lanzó su", ESPADA, F, 85, 95, 15, 0, {"corte": 1, "ambos": 1}, "Gira el hacha y barre a\nlos rivales.", "lanza"),
    (50, "Corte vertical", "dio un", ESPADA, F, 90, 100, 10, 0, {"corte": 1}, "Baja el hacha de arriba\nabajo.", "corte"),
    (55, "Contraataque", "usó", ESPADA, F, 90, 100, 10, 0, {"corte": 1, "flinch": 20}, "Para el golpe y responde.\nAmedrenta.", "corte"),
    (60, "Pisotón", "dio un", TIERRA, F, 95, 100, 10, 0, {"flinch": 20}, "Pisa con fuerza. Puede\namedrentar.", "golpe"),
    (65, "Ruptura", "usó", NORMAL, F, 95, 100, 10, 0, {"defmenos": 30}, "Rompe la guardia. Puede\nbajar la Defensa.", "golpe"),
    (70, "Doble tajo", "dio un", ESPADA, F, 100, 95, 10, 0, {"corte": 1}, "Dos hachazos seguidos,\nida y vuelta.", "corte"),
    (75, "Furia", "entró en", SOMBRA, E, 0, 0, 10, 0, {"sube": {"attack": 2}}, "Se enfurece. Sube mucho\nsu Ataque.", "yo"),
    (80, "Golpe brutal", "dio un", LUCHA, F, 110, 95, 5, 0, {"flinch": 20}, "Un golpe salvaje que\nhace temblar el suelo.", "golpe"),
    (85, "Corte de justicia", "dio un", ESPADA, F, 115, 100, 5, 0, {"corte": 1, "crit": 1}, "Su justicia hecha corte.\nSuele dar en lo débil.", "lanza"),
    (90, "Gran hachazo", "dio un", ESPADA, F, 120, 95, 5, 0, {"corte": 1}, "Un hachazo enorme con\ntodo el brazo.", "corte"),
    (95, "Ejecución", "ordenó la", SOMBRA, F, 120, 90, 5, 0, {"corte": 1, "crit": 1}, "Su sentencia. Busca el\npunto débil.", "corte"),
    (100, "Hacha colosal", "usó", ESPADA, F, 150, 100, 5, 0, {"corte": 1, "flinch": 30}, "El golpe del capitán Mano\nde Hacha. Su golpe final.", "final"),
]
ALVIDA = [
    (1, "Mazazo", "dio un", NORMAL, F, 40, 100, 35, 0, {}, "Golpea con la maza al\nrival.", "golpe"),
    (5, "Empujón", "dio un", NORMAL, F, 45, 100, 35, 0, {}, "Empuja al rival y puede\ndesestabilizarlo.", "golpe"),
    (10, "Barrido", "dio un", NORMAL, F, 55, 100, 25, 0, {}, "Barrido horizontal con la\nmaza.", "corte"),
    (15, "Golpe pesado", "dio un", NORMAL, F, 70, 90, 20, 0, {}, "Un golpe muy potente que\npuede fallar.", "golpe"),
    (20, "Intimidación", "usó", SOMBRA, E, 0, 100, 20, 0, {"baja": {"attack": 1}}, "Intimida al rival. Baja\nsu Ataque.", "rival"),
    (25, "Guardia", "se puso en", NORMAL, E, 0, 0, 30, 0, {"sube": {"defense": 1}}, "Se pone en guardia. Sube\nsu Defensa.", "yo"),
    (30, "Carga", "usó", NORMAL, F, 70, 100, 20, 0, {}, "Se lanza contra el rival\ny lo golpea.", "carrera"),
    (35, "Impacto doble", "dio un", NORMAL, F, 75, 100, 15, 0, {}, "Dos golpes seguidos con\nla maza.", "golpe"),
    (40, "Pisotón", "dio un", TIERRA, F, 80, 100, 15, 0, {"flinch": 20}, "Pisotón que daña y puede\ndesestabilizar.", "golpe"),
    (45, "Martillazo", "dio un", NORMAL, F, 85, 100, 15, 0, {}, "Un mazazo descendente de\ngran fuerza.", "golpe"),
    (50, "Deslizamiento", "usó", NORMAL, F, 70, 100, 15, 1, {}, "Se desliza rápido hacia\nel rival. Va primero.", "carrera"),
    (55, "Esquiva resbaladiza", "usó", NORMAL, E, 0, 0, 10, 0, {"sube": {"evasion": 2}}, "Los golpes le resbalan.\nSube mucho su Evasión.", "yo"),
    (60, "Golpe de retorno", "dio un", NORMAL, F, 90, 100, 10, 0, {"flinch": 20}, "Contraataca tras esquivar.\nAmedrenta.", "golpe"),
    (65, "Patinaje", "usó", NORMAL, F, 90, 100, 10, 0, {}, "Se desliza y golpea al\npasar.", "carrera"),
    (70, "Giro deslizante", "usó", NORMAL, F, 95, 95, 10, 0, {"ambos": 1}, "Gira la maza deslizándose\ny da a los rivales.", "lanza"),
    (75, "Contraataque", "usó", LUCHA, F, 95, 100, 10, 0, {"flinch": 20}, "Devuelve el daño con un\nfuerte golpe.", "golpe"),
    (80, "Maza veloz", "usó", NORMAL, F, 85, 100, 10, 1, {}, "Un golpe muy rápido y\ndifícil de anticipar.", "carrera"),
    (85, "Avalancha", "desató una", NORMAL, F, 110, 90, 5, 0, {}, "Una serie de golpes que\narrolla al rival.", "golpe"),
    (90, "Impacto rasante", "usó", NORMAL, F, 110, 95, 5, 0, {"flinch": 20}, "Ataque a ras del suelo\nque puede derribar.", "carrera"),
    (95, "Colisión", "usó", NORMAL, F, 120, 95, 5, 0, {}, "Embestida poderosa que\ncausa gran daño.", "golpe"),
    (100, "Gran mazazo", "dio un", NORMAL, F, 150, 100, 5, 0, {"flinch": 30}, "Su golpe más devastador\ncon la maza.", "final"),
]
# prefijo del efecto/animación, nombre, learnset, lista
DATOS = [("zo", "Zo", "ZORO", "sOP_ZoroLevelUpLearnset", ZORO),
         ("na", "Na", "NAMI", "sOP_NamiLevelUpLearnset", NAMI),
         ("kb", "Kb", "KOBY", "sOP_KobyLevelUpLearnset", KOBY),
         ("he", "He", "HELMEPPO", "sOP_HelmeppoLevelUpLearnset", HELMEPPO),
         ("mg", "Mg", "MORGAN", "sOP_MorganLevelUpLearnset", MORGAN),
         ("av", "Av", "ALVIDA", "sOP_AlvidaLevelUpLearnset", ALVIDA)]
CORTOS = {"Enbima Yonezu Oni Giri": "Yonezu Oni Giri", "Kokujo O Tatsumaki": "Kokujo Tatsumaki",
          "Purgatory Oni Giri": "Purgatory Oni", "Ippyakusanjo Hiryu Jigoku": "Hiryu Jigoku",
          "Thunderbolt Tempo": "Thunderbolt", "Thunder Lance Tempo": "Thunder Lance",
          "Thunder Breed Tempo": "Thunder Breed", "Zeus Breeze Tempo": "Zeus Breeze",
          "Golpe concentrado": "Golpe concentr.", "Defensa de aliados": "Def. de aliados",
          "Corte de justicia": "C. de justicia", "Doble kukri final": "D. kukri final",
          "Esquiva resbaladiza": "Esq. resbaladiza"}

PERSONAJES, TODAS, LARGO, ANIMS = [], [], {}, []
_k = 0
for _pref, _sim, _quien, _learn, _lista in DATOS:
    assert len(_lista) == 21 and [t[0] for t in _lista] == [1] + list(range(5, 101, 5)), _quien
    tecs = []
    for _n, (niv, nom, verbo, tipo, clase, pot, prec, pp, prio, ex, desc, anim) in enumerate(_lista, 1):
        hueco = HUECOS[_k]
        _k += 1
        corto = CORTOS.get(nom, nom)
        if corto != nom:
            LARGO[hueco] = nom
        nombre_anim = "OP_%s%02d" % (_sim, _n)
        tecs.append((niv, hueco, corto, verbo, tipo, clase, pot, prec, pp, prio, ex, nombre_anim, desc))
        ANIMS.append((nombre_anim, "%s_%02d" % (_pref, _n), anim, clase, ex))
    PERSONAJES.append((_quien, _learn, tecs))
    TODAS += tecs

COLOR_FINAL = {"Zo": ("RGB(4, 10, 2)", "RGB(6, 28, 6)"), "Na": ("RGB(4, 2, 10)", "RGB(31, 28, 4)"),
               "Kb": ("RGB(2, 6, 14)", "RGB(10, 20, 31)"), "He": ("RGB(2, 4, 12)", "RGB(14, 20, 31)"),
               "Mg": ("RGB(4, 4, 10)", "RGB(20, 22, 28)"), "Av": ("RGB(10, 2, 8)", "RGB(31, 20, 4)")}


def guiones(h):
    """Guiones de animación. 'h' trae las piezas de anims.py (guion, fijo, lineal, golpe, embiste,
    suena, fondo, aura, sin_tinte)."""
    guion, fijo, lineal, golpe, embiste, suena, fondo, aura, sin_tinte = (
        h[k] for k in ("guion", "fijo", "lineal", "golpe", "embiste", "suena", "fondo", "aura", "sin_tinte"))
    ATQ, RIV = "ANIM_ATTACKER", "ANIM_TARGET"
    g = []
    for nombre, efecto, tipo, clase, ex in ANIMS:
        pl = "gOP%sSpriteTemplate" % "".join(p.capitalize() for p in efecto.split("_"))
        sim = nombre[3:5]
        corte = ex.get("corte")
        se_golpe = "SE_M_CUT" if corte else "SE_M_COMET_PUNCH"
        anim_golpe = 2 if corte else 0
        if tipo == "corte":
            c = (suena("SE_M_RAZOR_WIND" if corte else "SE_M_SWAGGER") + embiste(10, 5) + ["\tdelay 3"]
                 + fijo(pl, RIV, 0, 0, 14) + golpe(0, 0, anim=anim_golpe, sonido=se_golpe, sacudida=(5, 0, 8, 1)))
        elif tipo == "golpe":
            c = (suena("SE_M_TAKE_DOWN") + embiste(12, 5) + ["\tdelay 5"] + fijo(pl, RIV, 0, 0, 14)
                 + golpe(0, 0, anim=0, sonido="SE_M_MEGA_KICK" if ex.get("flinch") else "SE_M_COMET_PUNCH", sacudida=(6, 0, 8, 1)))
        elif tipo == "lanza":
            c = (suena("SE_M_RAZOR_WIND" if corte or clase == ES else "SE_M_SWAGGER") + embiste(6, 4)
                 + lineal(pl, ATQ, 16, -4, RIV, 0, 0, 10, 0) + ["\tdelay 10"] + fijo(pl, RIV, 0, 0, 8)
                 + golpe(0, 0, anim=anim_golpe, sonido=se_golpe, sacudida=(6, 0, 10, 1)))
        elif tipo == "carrera":
            c = (suena("SE_M_DOUBLE_TEAM") + lineal(pl, ATQ, -10, 0, RIV, -14, 0, 6, 0) + embiste(18, 6) + ["\tdelay 6"]
                 + fijo(pl, RIV, 0, 0, 10) + golpe(0, 0, anim=anim_golpe, sonido=se_golpe, sacudida=(7, 0, 10, 1)))
        elif tipo == "cielo":
            c = (suena("SE_M_THUNDER_WAVE" if clase == ES else "SE_M_GUST") + fondo("RGB(4, 4, 10)", 6)
                 + lineal(pl, RIV, 0, -40, RIV, 0, -2, 8, 0) + ["\tdelay 8"] + fijo(pl, RIV, 0, 0, 14)
                 + suena("SE_M_THUNDERBOLT2", "SOUND_PAN_TARGET")
                 + golpe(0, 0, anim=1, sonido=None, sacudida=(6, 0, 12, 1)) + ["\tdelay 6"]
                 + fondo("RGB(4, 4, 10)", 6, vuelta=True))
        elif tipo == "rival":
            if clase == E:
                c = (suena("SE_M_LEER") + fijo(pl, RIV, 0, -8, 18)
                     + ["\tcreatevisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 2, 0, 10, 1", "\tdelay 18"])
            else:
                c = (suena("SE_M_GUST") + fijo(pl, RIV, 0, 0, 16) + ["\tdelay 6"]
                     + golpe(0, 0, anim=1, sonido="SE_M_COMET_PUNCH", sacudida=(5, 0, 10, 1)))
        elif tipo == "yo":
            color = "RGB(31, 31, 31)" if "proteger" not in ex else "RGB(10, 20, 31)"
            c = (suena("SE_M_REFLECT" if "proteger" in ex else "SE_M_SWORDS_DANCE") + fijo(pl, ATQ, 0, -6, 18)
                 + aura(ATQ, color, 6) + ["\tdelay 18"] + sin_tinte(ATQ, color, 6))
        else:                                                  # final
            osc, col = COLOR_FINAL[sim]
            c = (fondo(osc, 12) + suena("SE_M_LEER") + aura(ATQ, col, 8) + fijo(pl, ATQ, 0, -10, 16) + ["\tdelay 16"]
                 + suena("SE_M_SELF_DESTRUCT" if clase == F else "SE_M_HYPER_BEAM") + embiste(14, 5)
                 + lineal(pl, ATQ, 16, -4, RIV, 0, 0, 10, 0) + ["\tdelay 10"] + fijo(pl, RIV, 0, 0, 16)
                 + ["\tcreatevisualtask AnimTask_ShakeBattlePlatforms, 2, 10, 0, 18, 1"]
                 + golpe(0, 0, anim=2 if corte else 0, sonido="SE_M_EXPLOSION", sacudida=(12, 0, 16, 1)) + ["\tdelay 8"]
                 + sin_tinte(ATQ, col, 8) + fondo(osc, 12, vuelta=True))
        g += guion(nombre, c)
    return g


NOMBRES = [a[0] for a in ANIMS]
