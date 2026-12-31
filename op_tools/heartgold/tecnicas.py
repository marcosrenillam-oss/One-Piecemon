"""Las 21 técnicas (una cada 5 niveles) de cada personaje para HeartGold. Las de Buggy, Kuro,
Krieg, Arlong, Smoker, Nami, Usopp y Sanji salen de las tablas de sus láminas; las de Zoro,
Higuma, Morgan y Alvida son las ya definidas para Esmeralda.

PERSONAJES[clave] = [(nivel, nombre, tipo, clase, potencia, precisión, pp, extra, descripción,
                      animación)]
animación: corte, golpe, patada, carrera, lanza, cielo, humo, final, yo, rival, o el nombre de
un movimiento cuya animación se copia tal cual."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "combate"))
import fase2_tecnicas as F2
import tripulacion_tecnicas as TT

NIVELES = [1] + list(range(5, 101, 5))
F, S, E = "FISICO", "ESPECIAL", "ESTADO"

# nombres largos acortados para que quepan en el botón (16 letras)
CORTOS = dict(F2.CORTOS)
CORTOS.update({"Enbima Yonezu Oni Giri": "Yonezu Oni Giri", "Ippyakusanjo Hiryu Jigoku": "Hiryu Jigoku"})


def _de_esmeralda(lista, i_nombre):
    """Las listas de Esmeralda: (nivel, [hueco,] nombre, verbo, tipo, clase, pot, prec, pp,
    prioridad, extras, ..., descripción[, animación])."""
    tipos = {"TYPE_NORMAL": "normal", "TYPE_FIGHTING": "lucha", "TYPE_STEEL": "acero", "TYPE_PSYCHIC": "haki",
             "TYPE_FIRE": "fuego", "TYPE_ICE": "hielo", "TYPE_ELECTRIC": "rayo", "TYPE_FLYING": "cielo",
             "TYPE_WATER": "mar", "TYPE_DARK": "sombra", "TYPE_GROUND": "tierra"}
    clases = {F2.F: F, F2.ES: S, F2.E: E}
    out = []
    for t in lista:
        nombre = t[i_nombre]
        _, tipo, clase, pot, prec, pp, prio, extra = t[i_nombre + 1:i_nombre + 9]
        extra = dict(extra)
        if prio:
            extra["prio"] = prio
        if i_nombre == 1:                       # Zoro, Morgan, Alvida: descripción y animación
            desc, anim = t[10], t[11]
        else:                                   # Higuma: hueco, ..., símbolo y descripción
            desc, anim = t[12], "corte" if "corte" in extra else "yo" if clase == F2.E else "golpe"
            if clase == F2.E and "baja" in extra:
                anim = "rival"
        nombre = CORTOS.get(nombre, nombre)
        out.append((t[0], nombre, tipos[tipo], clases[clase], pot, prec, pp, extra, desc.replace("\n", " "), anim))
    return out


def _nueva(lista):
    assert len(lista) == 21, len(lista)
    return [(n,) + t for n, t in zip(NIVELES, lista)]


BUGGY = _nueva([
    ("Cuchillada", "acero", F, 40, 100, 35, {"crit": 1}, "Un tajo con sus cuchillos.", "CUT"),
    ("Esquiva dividida", "normal", E, 0, 0, 20, {"sube": "evasion"}, "Parte el cuerpo y esquiva.", "DOUBLE_TEAM"),
    ("Patada", "lucha", F, 50, 100, 30, {}, "Una patada suelta.", "patada"),
    ("Puñetazo volador", "lucha", F, 55, 100, 25, {"prio": 1}, "El puño sale volando.", "BULLET_PUNCH"),
    ("Bara Bara Ho", "normal", S, 60, 100, 20, {}, "Dispara la mano como un cañón.", "lanza"),
    ("Guardia", "normal", E, 0, 0, 30, {"sube": "defensa"}, "Se pone en guardia.", "yo"),
    ("Giro cuchillas", "acero", F, 65, 100, 20, {"crit": 1}, "Cuchillos que giran.", "X_SCISSOR"),
    ("Huida Bara Bara", "normal", E, 0, 0, 10, {"sube": "evasion"}, "Escapa hecho pedazos.", "DOUBLE_TEAM"),
    ("Mano furtiva", "sombra", F, 70, 100, 15, {}, "Una mano por la espalda.", "PURSUIT"),
    ("Bombardeo", "fuego", S, 75, 95, 15, {"quemar": 10}, "Lanza bombas. Puede quemar.", "EGG_BOMB"),
    ("Bara Bara Senbei", "normal", F, 75, 100, 15, {}, "Gira plano como una galleta.", "RAPID_SPIN"),
    ("Bara Festival", "normal", F, 25, 100, 15, {"multi": 1}, "Trozos por todas partes: de 2 a 5 golpes.", "BARRAGE"),
    ("Cuchillas en aro", "acero", F, 85, 100, 15, {}, "Un aro de filos.", "AIR_SLASH"),
    ("Dispersión", "normal", E, 0, 0, 10, {"sube": "evasion"}, "Se dispersa y se aparta.", "MINIMIZE"),
    ("Reensamblaje", "normal", E, 0, 0, 10, {"sube": "defensa2"}, "Junta sus partes. Sube mucho su Defensa.", "RECOVER"),
    ("Buggy Ball", "fuego", S, 100, 90, 10, {}, "Su bala de cañón roja.", "FIRE_BLAST"),
    ("Corte múltiple", "acero", F, 30, 100, 10, {"multi": 1}, "Varios cortes seguidos.", "FURY_CUTTER"),
    ("Muggy Ball", "fuego", S, 110, 90, 5, {}, "Una bala aún mayor.", "OVERHEAT"),
    ("Torm. fragmentos", "normal", S, 115, 90, 5, {}, "Una tormenta de pedazos.", "ROCK_SLIDE"),
    ("Bomb. circense", "fuego", S, 130, 85, 5, {}, "Bombas de circo sin parar.", "ERUPTION"),
    ("Gran Festival", "normal", F, 150, 90, 5, {"flinch": 30}, "Su gran número final.", "final"),
])
KURO = _nueva([
    ("Zarpazo", "acero", F, 40, 100, 35, {}, "Un golpe con las garras.", "SCRATCH"),
    ("Guardia", "normal", E, 0, 0, 30, {"sube": "defensa"}, "Se pone en guardia.", "yo"),
    ("Paso sigiloso", "sombra", E, 0, 0, 20, {"sube": "evasion"}, "Se mueve sin ruido.", "DOUBLE_TEAM"),
    ("Corte veloz", "acero", F, 55, 100, 25, {"prio": 1}, "Ataca antes que nadie.", "SLASH"),
    ("Doble garra", "acero", F, 30, 100, 20, {"doble": 1}, "Dos cortes seguidos.", "DOUBLE_HIT"),
    ("Finta", "normal", E, 0, 100, 20, {"baja": "punteria"}, "Engaña al rival.", "SAND_ATTACK"),
    ("Tajo cruzado", "acero", F, 70, 100, 20, {"crit": 1}, "Dos cortes en cruz.", "X_SCISSOR"),
    ("Desplazamiento", "normal", E, 0, 0, 20, {"sube": "velocidad"}, "Cambia de sitio a toda prisa.", "AGILITY"),
    ("Contraataque", "sombra", F, 75, 100, 15, {"flinch": 20}, "Responde con un corte.", "NIGHT_SLASH"),
    ("Corte giratorio", "acero", F, 80, 100, 15, {}, "Gira con las garras.", "AIR_SLASH"),
    ("Nuki Ashi", "sombra", E, 0, 0, 10, {"sube": "velocidad"}, "Se desliza sin ruido.", "AGILITY"),
    ("Garra rasante", "acero", F, 85, 100, 15, {"defmenos": 30}, "Corte bajo. Puede bajar la Defensa.", "METAL_CLAW"),
    ("Cortes en serie", "acero", F, 30, 100, 15, {"multi": 1}, "Varios cortes rápidos.", "FURY_SWIPES"),
    ("Ataque sorpresa", "sombra", F, 90, 100, 10, {"crit": 1}, "Ataca desde el sigilo.", "SUCKER_PUNCH"),
    ("Ráfaga de garras", "acero", F, 35, 95, 10, {"multi": 1}, "Una lluvia de filos.", "FURY_CUTTER"),
    ("Paso silencioso", "sombra", E, 0, 0, 10, {"sube": "evasion"}, "No se le oye llegar.", "MINIMIZE"),
    ("Cien cortes", "acero", F, 110, 95, 5, {}, "Cortes sin fin.", "CROSS_POISON"),
    ("Sombra veloz", "sombra", E, 0, 0, 10, {"sube": "velocidad"}, "Es solo una sombra.", "DOUBLE_TEAM"),
    ("Shakushi", "sombra", F, 100, 100, 5, {"prio": 1}, "Velocidad extrema.", "EXTREME_SPEED"),
    ("Torm. de garras", "acero", F, 120, 90, 5, {}, "Un torbellino de filos.", "LEAF_STORM"),
    ("Shakushi final", "sombra", F, 150, 90, 5, {"crit": 1}, "Su técnica definitiva.", "final"),
])
KRIEG = _nueva([
    ("Embestida", "normal", F, 40, 100, 35, {}, "Embiste con su armadura.", "TACKLE"),
    ("Golpe de escudo", "acero", F, 45, 100, 30, {"flinch": 20}, "Golpea con el escudo.", "SKULL_BASH"),
    ("Guardia", "normal", E, 0, 0, 30, {"sube": "defensa"}, "Se pone en guardia.", "yo"),
    ("Puño acorazado", "acero", F, 60, 100, 25, {}, "Un puñetazo de metal.", "METAL_CLAW"),
    ("Carga", "normal", F, 65, 100, 20, {}, "Avanza con todo su peso.", "carrera"),
    ("Bloqueo", "normal", E, 0, 0, 10, {"proteger": 1}, "Para el golpe.", "PROTECT"),
    ("Contraataque", "lucha", F, 70, 100, 15, {"flinch": 20}, "Devuelve el golpe.", "REVENGE"),
    ("Escudo circular", "acero", F, 75, 100, 15, {}, "Gira el escudo.", "MIRROR_SHOT"),
    ("Impacto pesado", "tierra", F, 80, 100, 10, {"flinch": 20}, "Golpe desde arriba.", "ROCK_SMASH"),
    ("Nube violeta", "veneno", S, 65, 100, 20, {"veneno": 40}, "Gas que puede envenenar.", "SMOG"),
    ("Barrera de acero", "acero", E, 0, 0, 10, {"sube": "defensa2"}, "Sube mucho su Defensa.", "IRON_DEFENSE"),
    ("Golpe doble", "acero", F, 45, 100, 15, {"doble": 1}, "Dos golpes seguidos.", "DOUBLE_HIT"),
    ("Gran escudo", "normal", E, 0, 0, 10, {"proteger": 1}, "Un escudo enorme.", "BARRIER"),
    ("Lanza explosiva", "fuego", S, 100, 90, 10, {}, "Una lanza que estalla.", "FIRE_BLAST"),
    ("Onda de impacto", "normal", S, 90, 100, 10, {}, "Una onda de choque.", "SHOCK_WAVE"),
    ("Coraza veloz", "acero", E, 0, 0, 10, {"sube": "velocidad"}, "Se mueve más deprisa.", "AGILITY"),
    ("Bombardeo morado", "veneno", S, 110, 90, 5, {"veneno": 30}, "Bombas con gas.", "SLUDGE_BOMB"),
    ("Escudo reforzado", "acero", E, 0, 0, 10, {"sube": "defensa2"}, "Refuerza el escudo.", "IRON_DEFENSE"),
    ("Estallido dorado", "fuego", S, 120, 90, 5, {}, "Su armadura estalla.", "ERUPTION"),
    ("Asalto armada", "normal", S, 125, 85, 5, {}, "Ataca toda su flota.", "HYPER_BEAM"),
    ("Lanza de guerra", "acero", F, 150, 90, 5, {}, "Una lanza gigante.", "GIGA_IMPACT"),
])
ARLONG = _nueva([
    ("Mordida feroz", "sombra", F, 45, 100, 30, {}, "Muerde con gran fuerza.", "BITE"),
    ("Ola de ataque", "mar", F, 50, 100, 25, {}, "Embiste envuelto en agua.", "AQUA_JET"),
    ("Tajo Kiribachi", "acero", F, 55, 100, 25, {"crit": 1}, "Corte con su serrucho.", "SLASH"),
    ("Cañón de agua", "mar", S, 65, 100, 20, {}, "Un chorro a presión.", "WATER_GUN"),
    ("Shark on Darts", "mar", F, 80, 100, 15, {}, "Sale como un dardo.", "WATERFALL"),
    ("Sierra ascenso", "acero", F, 75, 95, 15, {"flinch": 30}, "Tajo hacia arriba.", "NIGHT_SLASH"),
    ("Tiburón acecha", "sombra", F, 75, 100, 15, {"crit": 1}, "Ataca desde el agua.", "CRUNCH"),
    ("Remolino", "mar", S, 75, 95, 15, {}, "Un remolino de agua.", "WHIRLPOOL"),
    ("Shark on Tooth", "mar", F, 85, 95, 10, {}, "Embiste mordiendo.", "DIVE"),
    ("Doble Kiribachi", "acero", F, 50, 100, 15, {"doble": 1}, "Dos cortes seguidos.", "DOUBLE_HIT"),
    ("Muro de agua", "mar", E, 0, 0, 10, {"sube": "defensa2"}, "Una pared de agua.", "WITHDRAW"),
    ("Shark on Gear", "mar", F, 90, 100, 10, {}, "Gira como un engranaje.", "AQUA_TAIL"),
    ("Sierra en cruz", "acero", F, 95, 95, 10, {"defmenos": 30}, "Puede bajar la Defensa.", "X_SCISSOR"),
    ("Lluvia de agua", "mar", S, 30, 100, 10, {"multi": 1}, "Láminas de agua.", "BUBBLE_BEAM"),
    ("Trituradora", "sombra", F, 100, 100, 10, {}, "Una mordida tremenda.", "HYPER_FANG"),
    ("Furia gyojin", "normal", E, 0, 0, 10, {"sube": "ataque2"}, "Sube mucho su Ataque.", "SWORDS_DANCE"),
    ("Oleada", "mar", S, 110, 95, 5, {}, "Una gran ola.", "SURF"),
    ("Torbellino", "acero", F, 115, 90, 5, {}, "Gira con el serrucho.", "LEAF_BLADE"),
    ("Shark on Break", "mar", F, 120, 90, 5, {"flinch": 30}, "Estrella al rival contra el suelo.", "CRABHAMMER"),
    ("Prisión acuática", "mar", S, 120, 90, 5, {}, "Un torrente lo encierra.", "HYDRO_PUMP"),
    ("Gran Kiribachi", "acero", F, 150, 90, 5, {}, "Su tajo más poderoso.", "final"),
])
SMOKER = _nueva([
    ("Nube de humo", "veneno", E, 0, 0, 20, {"sube": "defensa"}, "Se vuelve humo.", "SMOKE_SCREEN"),
    ("Golpe de Jitte", "normal", F, 40, 100, 35, {}, "Ataca con su bastón.", "POUND"),
    ("White Blow", "veneno", S, 60, 100, 25, {"precmenos": 20}, "Una ráfaga de humo.", "SMOG"),
    ("White Snake", "veneno", S, 65, 100, 20, {"flinch": 20}, "Humo como una serpiente.", "GUST"),
    ("Lazo de humo", "normal", E, 0, 100, 20, {"baja": "velocidad"}, "Atrapa al rival.", "STRING_SHOT"),
    ("White Launcher", "veneno", S, 75, 100, 15, {"flinch": 20}, "Lanza al rival con humo.", "SLUDGE"),
    ("Cortina de humo", "normal", E, 0, 100, 15, {"baja": "punteria"}, "Cubre el campo.", "SMOKE_SCREEN"),
    ("White Vine", "veneno", S, 80, 100, 15, {}, "Lianas de humo.", "VINE_WHIP"),
    ("Arresto de humo", "normal", E, 0, 100, 10, {"baja": "velocidad"}, "Encierra al rival.", "HAZE"),
    ("Impulso de humo", "veneno", E, 0, 0, 10, {"sube": "evasion"}, "Se desliza como humo.", "DOUBLE_TEAM"),
    ("White Spark", "veneno", S, 85, 100, 10, {"precmenos": 30}, "Un estallido de humo.", "EXPLOSION"),
    ("Cuerpo de humo", "veneno", E, 0, 0, 5, {"proteger": 1}, "Los golpes lo atraviesan.", "PROTECT"),
    ("Jitte castigador", "acero", F, 95, 95, 10, {}, "Un golpe muy pesado.", "BONE_CLUB"),
    ("Niebla asfixiante", "veneno", S, 100, 95, 5, {"veneno": 30}, "Una nube muy densa.", "POISON_GAS"),
    ("Campo de humo", "normal", E, 0, 100, 10, {"baja": "ataque"}, "Baja el Ataque rival.", "MIST"),
    ("Persecución", "veneno", F, 110, 95, 5, {"prio": 1}, "Embiste hecho humo.", "EXTREME_SPEED"),
    ("Vórtice de humo", "veneno", S, 115, 90, 5, {}, "Un torbellino de humo.", "TWISTER"),
    ("Cárcel de humo", "normal", E, 0, 100, 5, {"baja": "velocidad"}, "Humo espeso.", "HAZE"),
    ("White Out", "veneno", S, 130, 90, 5, {"precmenos": 30}, "Una explosión blanca.", "BLIZZARD"),
    ("Evasión de humo", "veneno", E, 0, 0, 5, {"sube": "evasion"}, "Se desintegra y esquiva.", "MINIMIZE"),
    ("Juicio marino", "mar", S, 150, 90, 5, {}, "Su técnica suprema.", "HYPER_BEAM"),
])
# los nombres de más de 16 letras de la lámina
SMOKER = [(t[0], "Niebla asfixia" if t[1] == "Niebla asfixiante" else t[1]) + t[2:] for t in SMOKER]

NAMI = _nueva([
    ("Golpe de bastón", "normal", F, 40, 100, 35, {}, "Golpea con su bastón.", "POUND"),
    ("Ráfaga de brisa", "cielo", S, 45, 100, 30, {"precmenos": 20}, "Una ráfaga de viento.", "GUST"),
    ("Tempo Espejismo", "normal", E, 0, 0, 20, {"sube": "evasion"}, "Crea imágenes falsas.", "DOUBLE_TEAM"),
    ("Bola Fría", "hielo", S, 55, 100, 25, {"congelar": 10}, "Una bola de aire frío.", "POWDER_SNOW"),
    ("Bola Calor", "fuego", S, 60, 100, 25, {"quemar": 10}, "Una bola de aire caliente.", "EMBER"),
    ("Bola Trueno", "rayo", S, 65, 100, 20, {"paralizar": 20}, "Una bola eléctrica.", "THUNDER_SHOCK"),
    ("Tempo Trueno", "rayo", S, 80, 100, 15, {}, "Un rayo de sus nubes.", "THUNDERBOLT"),
    ("Tempo Ciclón", "cielo", S, 75, 95, 15, {}, "Un torbellino.", "TWISTER"),
    ("Fata Morgana", "haki", E, 0, 90, 15, {"baja": "punteria"}, "Un gran espejismo.", "CONFUSE_RAY"),
    ("Bola Negra", "sombra", S, 85, 100, 10, {}, "Una nube de presión.", "SHADOW_BALL"),
    ("Raza de trueno", "rayo", S, 30, 100, 10, {"multi": 1}, "Varios rayos seguidos.", "DISCHARGE"),
    ("Huevo del clima", "normal", E, 0, 0, 10, {"sube": "especial"}, "Sube mucho su At. Esp.", "NASTY_PLOT"),
    ("Espada ráfaga", "cielo", F, 90, 100, 10, {}, "Una hoja de viento.", "AIR_SLASH"),
    ("Lanza de trueno", "rayo", S, 100, 95, 10, {}, "Un rayo como lanza.", "ZAP_CANNON"),
    ("Nubes de lluvia", "mar", E, 0, 0, 10, {"lluvia": 1}, "Hace llover.", "RAIN_DANCE"),
    ("Sol brillante", "fuego", E, 0, 0, 10, {"sol": 1}, "Sube la temperatura.", "SUNNY_DAY"),
    ("Gran ciclón", "cielo", S, 110, 90, 5, {}, "Un ciclón enorme.", "AEROBLAST"),
    ("Oasis falso", "haki", E, 0, 90, 10, {"baja": "punteria"}, "Un oasis que engaña.", "HYPNOSIS"),
    ("Tormenta marina", "mar", S, 115, 90, 5, {}, "Lluvia y viento a la vez.", "BRINE"),
    ("Clima extremo", "rayo", S, 120, 90, 5, {"paralizar": 30}, "El clima se desata.", "CHARGE_BEAM"),
    ("Rayo de Zeus", "rayo", S, 150, 90, 5, {}, "Su rayo más poderoso.", "THUNDER"),
])
USOPP = _nueva([
    ("Bala de plomo", "normal", F, 40, 100, 35, {}, "Un tiro de tirachinas.", "ROCK_THROW"),
    ("Est. de pólvora", "fuego", F, 45, 100, 30, {}, "Explota al dar.", "EMBER"),
    ("Est. de humo", "normal", E, 0, 100, 20, {"baja": "punteria"}, "Ciega con humo.", "SMOKE_SCREEN"),
    ("Est. de huevo", "normal", F, 55, 100, 25, {}, "Un huevazo.", "EGG_BOMB"),
    ("Est. de pimienta", "normal", S, 60, 100, 20, {"flinch": 30}, "Pica tanto que frena.", "SWEET_SCENT"),
    ("Est. de fuego", "fuego", S, 65, 100, 20, {"quemar": 20}, "Puede quemar.", "FLAME_WHEEL"),
    ("Martillo Usopp", "normal", F, 75, 90, 15, {}, "Su martillazo.", "HAMMER_ARM"),
    ("Est. explosiva", "fuego", F, 80, 95, 15, {}, "Una gran explosión.", "EXPLOSION"),
    ("Est. pegajosa", "normal", E, 0, 95, 15, {"baja": "velocidad"}, "Frena al rival.", "STRING_SHOT"),
    ("Est. de hielo", "hielo", S, 75, 100, 15, {"congelar": 10}, "Puede congelar.", "ICE_SHARD"),
    ("Firebird Star", "fuego", S, 95, 90, 10, {"quemar": 20}, "Un pájaro de fuego.", "FIRE_BLAST"),
    ("Atlas Suisei", "tierra", F, 90, 95, 10, {}, "Una piedra meteoro.", "ROCK_BLAST"),
    ("Kabuto", "normal", F, 95, 100, 10, {"prio": 1}, "Un disparo veloz.", "BULLET_SEED"),
    ("Estrella de sal", "normal", S, 80, 100, 15, {}, "Sal en los ojos.", "SWIFT"),
    ("Green Devil", "planta", S, 90, 100, 10, {}, "Una planta que atrapa.", "LEECH_SEED"),
    ("Rafflesia", "planta", S, 100, 95, 10, {}, "Una flor gigante.", "PETAL_DANCE"),
    ("Bamboo Javelin", "planta", F, 105, 95, 10, {}, "Bambú como jabalinas.", "SEED_BOMB"),
    ("Impact Wolf", "planta", S, 115, 90, 5, {}, "Un lobo de hierba.", "LEAF_STORM"),
    ("Bombgrass", "planta", S, 125, 90, 5, {}, "Calaveras explosivas.", "ENERGY_BALL"),
    ("Observación", "haki", E, 0, 0, 10, {"punteria": 1}, "El siguiente tiro no falla.", "LOCK_ON"),
    ("Tiro supremo", "normal", F, 150, 100, 5, {"crit": 1}, "Nunca fue tan certero.", "HYPER_BEAM"),
])
SANJI = _nueva([
    ("Collier", "lucha", F, 40, 100, 35, {}, "Patada al cuello.", "DOUBLE_KICK"),
    ("Épaule", "lucha", F, 45, 100, 30, {"flinch": 10}, "Patada al hombro.", "LOW_KICK"),
    ("Côtelette", "lucha", F, 55, 100, 25, {}, "Patada al costado.", "ROLLING_KICK"),
    ("Selle", "lucha", F, 60, 100, 25, {}, "Patada descendente.", "STOMP"),
    ("Poitrine", "lucha", F, 65, 100, 20, {}, "Patada al pecho.", "MEGA_KICK"),
    ("Gigot", "lucha", F, 70, 100, 20, {}, "Patada giratoria.", "ROLLING_KICK"),
    ("Mouton Shot", "lucha", F, 75, 95, 15, {"flinch": 20}, "Patada en salto.", "JUMP_KICK"),
    ("Concassé", "lucha", F, 80, 100, 15, {}, "Cae con el talón.", "HI_JUMP_KICK"),
    ("Anti-Manner", "lucha", F, 25, 100, 15, {"multi": 1}, "Patadas sin modales.", "TRIPLE_KICK"),
    ("Deuxième Hachis", "lucha", F, 45, 100, 15, {"doble": 1}, "Dos cortes de pierna.", "DOUBLE_KICK"),
    ("Parage Shot", "lucha", F, 85, 100, 10, {"defmenos": 30}, "Barre girando.", "LOW_KICK"),
    ("Flambage Shot", "fuego", F, 90, 100, 10, {"quemar": 20}, "Patada en llamas.", "BLAZE_KICK"),
    ("Diable Jambe", "fuego", F, 100, 95, 10, {"quemar": 30}, "Su pierna al rojo.", "BLAZE_KICK"),
    ("Joue Shot", "lucha", F, 90, 100, 10, {"precmenos": 30}, "Patada a la cara.", "MEGA_KICK"),
    ("Hell Memories", "fuego", F, 110, 90, 5, {}, "Fuego y humo.", "FLARE_BLITZ"),
    ("Sky Walk", "cielo", E, 0, 0, 10, {"sube": "velocidad"}, "Pisa el aire.", "AGILITY"),
    ("Bien Cuit Shot", "fuego", F, 115, 90, 5, {"quemar": 40}, "Muy hecho.", "FIRE_PUNCH"),
    ("Spectre", "lucha", F, 35, 95, 10, {"multi": 1}, "Patadas fantasmales.", "CLOSE_COMBAT"),
    ("Ifrit Jambe", "fuego", F, 130, 90, 5, {"quemar": 40}, "Llamas más intensas.", "OVERHEAT"),
    ("Boeuf Burst", "lucha", F, 135, 90, 5, {}, "Una ráfaga de patadas.", "SUPERPOWER"),
    ("Menú All Blue", "fuego", F, 150, 100, 5, {"flinch": 30}, "Su combinación final.", "final"),
])

# ---------------- Grand Line: Whiskey Peak (nombres de las láminas) ----------------
def _corta(lista):
    """Repertorio abreviado (secundarios y fauna): pocas técnicas, en los primeros niveles."""
    niveles = (1, 1, 10, 20, 30, 40, 50)
    assert len(lista) <= len(niveles), len(lista)
    return [(n,) + t for n, t in zip(niveles, lista)]


def _t(nombre, tipo, clase, pot, extra, desc, prec=None, pp=None, anim=None):
    """Una técnica con la precisión, los PP y la animación de siempre según su fuerza."""
    if clase == E:
        prec, pp = 0 if prec is None else prec, pp or 20
        anim = anim or ("rival" if "baja" in extra else "yo")
    else:
        prec = prec or (100 if pot < 90 else 90 if pot < 120 else 85)
        pp = pp or (35 if pot <= 40 else 25 if pot <= 60 else 20 if pot <= 80 else 15 if pot <= 100 else 5)
        anim = anim or ("corte" if tipo == "acero" else "golpe" if clase == F else "lanza")
    assert len(nombre) <= 16, nombre
    return (nombre, tipo, clase, pot, prec, pp, extra, desc, anim)


DEF, DEF2, ATQ, ATQ2, VEL, EVA = ({"sube": "defensa"}, {"sube": "defensa2"}, {"sube": "ataque"},
                                  {"sube": "ataque2"}, {"sube": "velocidad"}, {"sube": "evasion"})
MENOS_PUNTERIA, MENOS_VEL, MENOS_ATQ = {"baja": "punteria"}, {"baja": "velocidad"}, {"baja": "ataque"}

IGARAM = _nueva([
    _t("Nota de apertura", "normal", S, 40, {}, "Un toque de su saxofón."),
    _t("Sonido punzante", "normal", S, 50, {"flinch": 20}, "Una nota muy aguda."),
    _t("Ráfaga de jazz", "normal", S, 25, {"multi": 1}, "Notas que golpean varias veces."),
    _t("Crescendo", "normal", E, 0, ATQ, "La música sube: más Ataque."),
    _t("Disparo oculto", "acero", F, 55, {"prio": 1}, "Saca un arma de los rizos."),
    _t("Látigo de rizo", "normal", F, 60, {"flinch": 20}, "Azota con un rizo."),
    _t("Cortina sonora", "normal", E, 0, MENOS_PUNTERIA, "Ruido que baja la puntería."),
    _t("Orden de escolta", "normal", E, 0, DEF, "Se cubre como un escolta."),
    _t("Saxo resonante", "normal", S, 75, {}, "Una nota larga y potente."),
    _t("Finta de alcalde", "normal", E, 0, EVA, "Un amago muy elegante."),
    _t("Arsenal capilar", "acero", F, 30, {"multi": 1}, "Dispara desde el pelo."),
    _t("Armonía grupal", "normal", E, 0, DEF, "Una melodía que protege."),
    _t("Paso protector", "normal", E, 0, {"proteger": 1}, "Se interpone y para el golpe."),
    _t("Tiro de escolta", "acero", F, 80, {"crit": 1}, "Un disparo muy preciso."),
    _t("Acorde confuso", "haki", S, 75, {"flinch": 20}, "Un acorde que aturde."),
    _t("Marcha del Peak", "normal", E, 0, ATQ2, "La marcha del pueblo anima."),
    _t("Tiro en cascada", "acero", F, 35, {"multi": 1}, "Disparos uno tras otro."),
    _t("Muralla escolta", "normal", E, 0, DEF2, "Sube mucho la Defensa."),
    _t("Solo de saxofón", "normal", S, 100, {}, "Un solo arrollador."),
    _t("Plan del alcalde", "normal", E, 0, VEL, "Un plan que da ventaja."),
    _t("Final de gala", "normal", S, 130, {"flinch": 20}, "El gran final del concierto."),
])

MISSMONDAY = _nueva([
    _t("Puño Recto", "lucha", F, 40, {}, "Un puñetazo directo."),
    _t("Golpe de Codo", "lucha", F, 50, {}, "Golpea con el codo."),
    _t("Ascendente", "lucha", F, 55, {"crit": 1}, "Un golpe de abajo arriba."),
    _t("Embiste hombro", "normal", F, 60, {}, "Carga con el hombro."),
    _t("Doble Puñetazo", "lucha", F, 35, {"doble": 1}, "Dos puñetazos seguidos."),
    _t("Llave de Brazo", "lucha", F, 65, {"flinch": 20}, "Retuerce el brazo rival."),
    _t("Golpe al Suelo", "tierra", F, 65, {}, "El suelo tiembla."),
    _t("Sujeción fuerte", "normal", E, 0, MENOS_VEL, "Sujeta y frena al rival."),
    _t("Torbellino puños", "lucha", F, 25, {"multi": 1}, "Puños que giran."),
    _t("Agarre Poderoso", "lucha", F, 70, {"defmenos": 30}, "Agarra y no suelta."),
    _t("Golpe de Costado", "lucha", F, 75, {}, "Un golpe lateral."),
    _t("Lanz. de fuerza", "normal", F, 80, {}, "Lanza al rival por los aires."),
    _t("Puño Martillo", "lucha", F, 85, {}, "Cae como un martillo."),
    _t("Aplastamiento", "normal", F, 85, {"flinch": 20}, "Se le echa encima."),
    _t("Presión corpórea", "normal", F, 90, {}, "Aplasta con todo el cuerpo."),
    _t("Golpe en Cadena", "lucha", F, 30, {"multi": 1}, "Golpes encadenados."),
    _t("Sujeta y golpea", "lucha", F, 95, {}, "Primero agarra, luego pega."),
    _t("Presa de fuerza", "normal", E, 0, DEF2, "Tensa todos los músculos."),
    _t("Barrida Potente", "lucha", F, 100, {}, "Barre las piernas."),
    _t("Gran impacto", "lucha", F, 110, {}, "Un golpe que estalla."),
    _t("Puño Colosal", "lucha", F, 130, {}, "Su puñetazo más grande."),
])

MR5 = _nueva([
    _t("Tiro explosivo", "fuego", S, 40, {}, "Dispara algo que explota."),
    _t("Bomba contacto", "fuego", F, 50, {}, "Explota al tocar."),
    _t("Detonación", "fuego", F, 60, {"quemar": 10}, "Todo su cuerpo estalla."),
    _t("Estallido lineal", "fuego", S, 55, {"prio": 1}, "Estallidos en línea recta."),
    _t("Aliento bomba", "fuego", S, 60, {"quemar": 10}, "Su aliento explota."),
    _t("Nube explosiva", "fuego", S, 65, {}, "Una nube que revienta."),
    _t("Puño bomba", "fuego", F, 70, {"quemar": 10}, "Un puñetazo con pólvora."),
    _t("Lluvia de bombas", "fuego", S, 25, {"multi": 1}, "Caen bombas sin parar."),
    _t("Mina explosiva", "fuego", F, 70, {}, "Una mina bajo los pies."),
    _t("Onda expansiva", "normal", S, 75, {}, "La onda del estallido."),
    _t("Multiexplosión", "fuego", S, 30, {"multi": 1}, "Varias explosiones."),
    _t("Pólvora residual", "normal", E, 0, MENOS_PUNTERIA, "Humo que ciega."),
    _t("Golpe explosivo", "fuego", F, 85, {"quemar": 10}, "Golpea y revienta."),
    _t("Campo minado", "fuego", S, 80, {}, "Siembra el suelo de minas."),
    _t("Balas explosivas", "fuego", S, 85, {"crit": 1}, "Disparos que estallan."),
    _t("Estallido cadena", "fuego", S, 90, {}, "Una explosión llama a otra."),
    _t("Granada", "fuego", S, 95, {}, "Lanza una granada."),
    _t("Barrera de humo", "normal", E, 0, EVA, "Se esconde en el humo."),
    _t("Bomba remota", "fuego", S, 100, {}, "La hace estallar a distancia."),
    _t("Llueven granadas", "fuego", S, 110, {}, "Granadas por todas partes."),
    _t("Gran explosión", "fuego", S, 140, {"quemar": 10}, "Lo vuela todo por los aires.", prec=85, pp=5),
])

VALENTINE = _nueva([
    _t("Sombrillazo", "normal", F, 40, {}, "Pega con la sombrilla."),
    _t("Levitación", "cielo", E, 0, EVA, "Se hace ligera y flota."),
    _t("Peso Pluma", "normal", E, 0, VEL, "Pesa casi nada: más rápida."),
    _t("Barrido Aéreo", "cielo", F, 55, {}, "Un sombrillazo en el aire."),
    _t("Más peso", "normal", E, 0, ATQ, "Pesa más: pega más."),
    _t("Caída Controlada", "cielo", F, 60, {}, "Cae sobre el rival."),
    _t("Sombrilla giro", "normal", F, 25, {"multi": 1}, "La sombrilla da vueltas."),
    _t("Peso Moderado", "normal", E, 0, DEF, "Se planta con firmeza."),
    _t("Impulso abajo", "cielo", F, 70, {}, "Se deja caer con fuerza."),
    _t("Paso ingrávido", "cielo", F, 60, {"prio": 1}, "Un paso que nadie ve."),
    _t("Guardia de Masa", "normal", E, 0, DEF2, "Densa como el plomo."),
    _t("Vuelo sombrilla", "cielo", F, 75, {}, "Vuela y se lanza."),
    _t("Golpe de Masa", "tierra", F, 80, {}, "Todo su peso en un golpe."),
    _t("Peso Cero", "normal", E, 0, EVA, "No pesa: difícil darle."),
    _t("Martillo de Peso", "tierra", F, 90, {"flinch": 20}, "Cae como un yunque."),
    _t("Espiral ligera", "cielo", S, 85, {}, "Un remolino de viento."),
    _t("Compresión", "tierra", F, 95, {}, "Aplasta contra el suelo."),
    _t("Rebote Ligero", "normal", F, 85, {"prio": 1}, "Rebota y vuelve a pegar."),
    _t("Gran torbellino", "cielo", S, 100, {}, "La sombrilla hace un ciclón."),
    _t("Presión Masiva", "tierra", F, 110, {}, "Una presión enorme."),
    _t("Máximo peso", "tierra", F, 140, {}, "Diez mil kilos de golpe.", prec=85, pp=5),
])

ROBIN = _nueva([
    _t("Brote de Mano", "normal", F, 40, {}, "Brota una mano y golpea."),
    _t("Palma de Empuje", "lucha", F, 50, {}, "Una palma que empuja."),
    _t("Agarre Floral", "planta", F, 55, {}, "Manos que sujetan."),
    _t("Barrido de Manos", "lucha", F, 55, {"prio": 1}, "Varias manos barren."),
    _t("Toma de Brazos", "lucha", F, 65, {}, "Atrapa con sus brazos."),
    _t("Muro de Manos", "normal", E, 0, DEF, "Un muro de manos."),
    _t("Multisujeción", "normal", E, 0, MENOS_VEL, "Sujeta por todas partes."),
    _t("Remolino manos", "lucha", F, 25, {"multi": 1}, "Manos que giran."),
    _t("Flor de Manos", "planta", S, 70, {}, "Una flor de manos estalla."),
    _t("Red de Brazos", "normal", E, 0, MENOS_PUNTERIA, "Una red que estorba."),
    _t("Cien manos", "lucha", F, 80, {}, "Cien manos a la vez."),
    _t("Pétalos", "planta", S, 75, {"flinch": 20}, "Un estallido de pétalos."),
    _t("Llave de Brazos", "lucha", F, 85, {"flinch": 20}, "Una llave que inmoviliza."),
    _t("Pilar de Manos", "lucha", F, 90, {}, "Una columna de manos."),
    _t("Agarre Gigante", "lucha", F, 95, {}, "Una mano gigantesca."),
    _t("Círculo de Manos", "normal", E, 0, MENOS_ATQ, "Rodea y quita Ataque."),
    _t("Prisión Floral", "planta", S, 90, {}, "Encierra al rival."),
    _t("Muro de pétalos", "normal", E, 0, DEF2, "Pétalos que protegen."),
    _t("Manos dispersas", "lucha", F, 100, {}, "Manos por todo el campo."),
    _t("Sujeción Total", "lucha", F, 110, {}, "No deja ni un hueco."),
    _t("Florecimiento", "lucha", F, 130, {}, "Su flor de manos mayor."),
])

# cazarrecompensas, Unluckies y Mr. 9: las acciones compartidas de su lámina y algo propio
_ATAQUE = _t("Ataque", "normal", F, 50, {}, "Un golpe sencillo.")
_TAJO = _t("Tajo", "acero", F, 65, {}, "Un corte de cerca.", anim="corte")
_DISPARO = _t("Disparo", "acero", S, 65, {}, "Un tiro a distancia.", anim="lanza")
_PASO = _t("Paso Rápido", "normal", E, 0, VEL, "Se coloca muy deprisa.")
_TRAMPA = _t("Trampa", "normal", E, 0, MENOS_VEL, "Una trampa que frena.")
_OCULTARSE = _t("Ocultarse", "normal", E, 0, EVA, "Cuesta más acertarle.")

RUSSELL = _corta([_ATAQUE, _PASO, _TAJO, _t("Doble tajo", "acero", F, 40, {"doble": 1}, "Con las dos espadas."),
                  _OCULTARSE, _t("Tajo cruzado", "acero", F, 85, {"crit": 1}, "Dos cortes en cruz.")])
MIRA = _corta([_ATAQUE, _PASO, _t("Patada", "lucha", F, 50, {}, "Una patada suelta."),
               _t("Doble Puñetazo", "lucha", F, 35, {"doble": 1}, "Dos puñetazos seguidos."),
               _t("Barrida Potente", "lucha", F, 100, {}, "Barre las piernas.")])
KATO = _corta([_ATAQUE, _DISPARO, _TRAMPA, _t("Tiro doble", "acero", F, 40, {"doble": 1}, "Dos disparos."),
               _OCULTARSE, _t("Tiro certero", "acero", S, 90, {"crit": 1}, "Apunta y no falla.")])
VELA = _corta([_PASO, _TAJO, _OCULTARSE, _TRAMPA, _t("Puñalada", "sombra", F, 80, {"crit": 1}, "Ataca sin avisar.")])
MR13 = _corta([_ATAQUE, _TRAMPA, _t("Lanzar bomba", "fuego", S, 70, {}, "Una bomba pequeña.", anim="EGG_BOMB"),
               _OCULTARSE])
FRIDAY = _corta([_ATAQUE, _t("Picotazo", "cielo", F, 60, {}, "Un picotazo seco.", anim="PECK"), _PASO,
                 _t("Vuelo rasante", "cielo", F, 80, {"prio": 1}, "Pasa rozando.", anim="AERIAL_ACE")])
MR9 = _corta([_ATAQUE, _t("Batazo", "acero", F, 60, {}, "Golpea con el bate.", anim="BONE_CLUB"),
              _t("Acrobacia", "normal", E, 0, EVA, "Voltereta real."),
              _t("Doble batazo", "acero", F, 40, {"doble": 1}, "Dos bates a la vez."),
              _t("Gran batazo", "acero", F, 90, {}, "Un batazo real.", anim="BONE_CLUB")])


# ---- Little Garden
DORRY = _nueva([
    _t("Tajo Gigante", "acero", F, 40, {}, "Un tajo con su espadón."),
    _t("Golpe de Escudo", "normal", F, 50, {"flinch": 20}, "Golpea con el escudo."),
    _t("Embiste Gigante", "normal", F, 60, {}, "Carga con todo su cuerpo."),
    _t("Tajo Ascendente", "acero", F, 60, {"crit": 1}, "Corta de abajo arriba."),
    _t("Presión Gigante", "haki", S, 60, {"flinch": 20}, "Su sola presencia pesa."),
    _t("Barrido Amplio", "acero", F, 70, {}, "Barre todo el frente."),
    _t("Bloqueo Sólido", "normal", E, 0, DEF, "Se cubre con el escudo."),
    _t("Contra Pesado", "lucha", F, 75, {}, "Aguanta y devuelve."),
    _t("Tajo Descendente", "acero", F, 80, {}, "Deja caer el espadón."),
    _t("Defensa Firme", "normal", E, 0, DEF2, "Nada lo mueve."),
    _t("Mazo Gigante", "tierra", F, 85, {}, "Golpea como un mazo."),
    _t("Lanzar Escudo", "acero", S, 80, {"crit": 1}, "Lanza el escudo girando."),
    _t("Tajo Doble", "acero", F, 45, {"doble": 1}, "Dos tajos seguidos."),
    _t("Rompe Guardia", "acero", F, 80, {"defmenos": 40}, "Quiebra la defensa."),
    _t("Pisotón Gigante", "tierra", F, 90, {"flinch": 20}, "La isla entera tiembla."),
    _t("Ímpetu Gigante", "normal", E, 0, ATQ2, "Se enciende la sangre."),
    _t("Choque Titanes", "lucha", F, 100, {}, "Un choque de gigantes."),
    _t("Muro de Escudo", "normal", E, 0, {"proteger": 1}, "Para el golpe entero."),
    _t("Derribo Gigante", "lucha", F, 110, {}, "Lo derriba de un golpe."),
    _t("Corte Colosal", "acero", F, 120, {"crit": 1}, "Parte el aire en dos."),
    _t("Hakoku", "haki", S, 140, {}, "El tajo de Elbaf.", prec=85, pp=5),
])

BROGY = _nueva([
    _t("Tajo Gigante", "acero", F, 40, {}, "Un tajo con su hacha."),
    _t("Golpe Colosal", "normal", F, 55, {}, "Un golpe de arriba abajo."),
    _t("Barrido Gigante", "acero", F, 55, {"flinch": 10}, "Barre con el hacha."),
    _t("Empujón Titánico", "normal", F, 60, {"flinch": 20}, "Empuja y descoloca."),
    _t("Defensa Gigante", "normal", E, 0, DEF, "Se cubre con el escudo."),
    _t("Contraataque", "lucha", F, 70, {}, "Aguanta y devuelve."),
    _t("Rompescudos", "acero", F, 70, {"defmenos": 40}, "Quiebra la defensa."),
    _t("Pisotón Gigante", "tierra", F, 75, {"flinch": 20}, "El suelo se sacude."),
    _t("Lanzar Rocas", "tierra", S, 80, {}, "Arranca y tira rocas."),
    _t("Embate Gigante", "normal", F, 80, {}, "Avanza arrollando."),
    _t("Muro de Elbaf", "normal", E, 0, DEF2, "La guardia de su tierra."),
    _t("Tajo Terrestre", "tierra", F, 90, {}, "Raja el suelo en línea."),
    _t("Ola de Choque", "haki", S, 85, {}, "Una onda que arrasa."),
    _t("Guardia Firme", "normal", E, 0, {"proteger": 1}, "Para el golpe entero."),
    _t("Tajo Devastador", "acero", F, 100, {"crit": 1}, "Un hachazo terrible."),
    _t("Impacto Gigante", "lucha", F, 95, {"flinch": 20}, "Hacha y escudo a la vez."),
    _t("Grito de Guerra", "normal", E, 0, ATQ2, "Un rugido que anima."),
    _t("Lluvia de Golpes", "acero", F, 35, {"multi": 1}, "Tajos sin descanso."),
    _t("Tormenta Gigante", "cielo", S, 110, {}, "Gira y arrasa la zona."),
    _t("Embate de Elbaf", "lucha", F, 120, {}, "Todo su peso en un golpe."),
    _t("Hakoku", "haki", S, 140, {}, "El tajo de Elbaf.", prec=85, pp=5),
])

MR3 = _nueva([
    _t("Disparo de Cera", "normal", S, 40, {}, "Dispara cera dura."),
    _t("Cera Extendida", "normal", S, 45, {"precmenos": 20}, "Se le pega encima."),
    _t("Muro de Cera", "normal", E, 0, DEF, "Levanta un muro de cera."),
    _t("Llave de Cera", "acero", F, 55, {}, "Golpea con una gran llave."),
    _t("Armadura de Cera", "normal", E, 0, DEF2, "Se cubre de cera dura."),
    _t("Trampa de Cera", "normal", E, 0, MENOS_VEL, "Cera pegajosa: más lento."),
    _t("Estatua de Cera", "normal", S, 65, {"flinch": 20}, "Lo deja hecho estatua."),
    _t("Filos de Cera", "acero", S, 25, {"multi": 1}, "Cuchillas una tras otra."),
    _t("Lanza de Cera", "acero", F, 80, {"crit": 1}, "Una lanza durísima."),
    _t("Jaula de Cera", "normal", E, 0, MENOS_PUNTERIA, "Lo encierra entre barrotes."),
    _t("Plataforma Cera", "normal", E, 0, EVA, "Se sube y cuesta darle."),
    _t("Agujas de Cera", "acero", S, 75, {}, "Agujas por todo el frente."),
    _t("Escudo de Cera", "normal", E, 0, DEF, "Un escudo que aguanta."),
    _t("Red de Cera", "normal", S, 70, {"paralizar": 30}, "Una red que atrapa."),
    _t("Pilar de Cera", "normal", S, 85, {"flinch": 20}, "Brota bajo sus pies."),
    _t("Barrera de Cera", "normal", E, 0, {"proteger": 1}, "Para el golpe entero."),
    _t("Oleada de Cera", "mar", S, 95, {}, "Una ola de cera líquida."),
    _t("Prisión de Cera", "normal", S, 90, {"precmenos": 40}, "Encierra al rival."),
    _t("Muchas Estatuas", "normal", S, 35, {"multi": 1}, "Estatuas que atacan."),
    _t("Cera Gigante", "normal", F, 120, {}, "Un puño de cera enorme."),
    _t("Gran Candelabro", "fuego", S, 130, {"quemar": 30}, "Fuego y cera caliente.", prec=85, pp=5),
])

GOLDENWEEK = _nueva([
    _t("Colors Trap", "normal", S, 40, {}, "Una mancha de pintura."),
    _t("Color Alegría", "normal", E, 0, ATQ, "Amarillo: más Ataque."),
    _t("Color Tristeza", "normal", E, 0, MENOS_ATQ, "Azul: baja el Ataque."),
    _t("Color Calma", "normal", E, 0, DEF, "Serena y protege."),
    _t("Color Ira", "haki", S, 60, {"defmenos": 40}, "Rojo: se enfurece."),
    _t("Color Confusión", "haki", E, 0, {"confundir": 1}, "Morado: no sabe qué hace."),
    _t("Color Sueño", "haki", E, 0, {"dormir": 1}, "Lo deja dormido.", prec=60, pp=10),
    _t("Color Pesadez", "normal", E, 0, MENOS_VEL, "Pintura espesa: más lento."),
    _t("Color Brío", "normal", E, 0, VEL, "Más Velocidad."),
    _t("Color Protección", "normal", E, 0, DEF2, "Sube mucho la Defensa."),
    _t("Color Distraer", "normal", E, 0, MENOS_PUNTERIA, "Baja su puntería."),
    _t("Color Aturdir", "normal", S, 70, {"flinch": 30}, "Un pegote que aturde."),
    _t("Color Afinidad", "normal", E, 0, {"curar": 1}, "Recupera salud."),
    _t("Color Desánimo", "haki", S, 75, {"defmenos": 30}, "Baja la moral."),
    _t("Color Ilusión", "normal", E, 0, EVA, "Figuras que engañan."),
    _t("Paleta Emociones", "normal", S, 80, {"confunde": 20}, "Manchas de todo ánimo."),
    _t("Inspiración", "normal", E, 0, ATQ2, "Le llega la inspiración."),
    _t("Color Melancolía", "haki", S, 90, {"precmenos": 30}, "Todo se vuelve gris."),
    _t("Galería Colores", "normal", S, 95, {"confunde": 20}, "Un campo de pintura."),
    _t("Trampa Colores", "haki", S, 110, {"confunde": 30}, "Atrapa en un arco iris."),
    _t("Mundo de Colores", "haki", S, 130, {"confunde": 40}, "Todo estalla en color.", prec=85, pp=5),
])

# la fauna: tres ataques cada una, los de su lámina
TREX = _corta([_t("Mordisco brutal", "normal", F, 75, {}, "Una dentellada enorme.", anim="CRUNCH"),
               _t("Zarpazo feroz", "normal", F, 70, {"crit": 1}, "Sus garras desgarran.", anim="SLASH"),
               _t("Rugido terrible", "normal", E, 0, MENOS_ATQ, "Encoge el ánimo.", anim="ROAR")])
TRICERA = _corta([_t("Embiste cornudo", "normal", F, 75, {}, "Carga con los cuernos.", anim="HORN_ATTACK"),
                  _t("Golpe de cuernos", "normal", F, 65, {"flinch": 30}, "Cabecea con fuerza.", anim="HEADBUTT"),
                  _t("Muro de placa", "normal", E, 0, DEF2, "Se cubre con su gola.")])
SAURO = _corta([_t("Pisotón sísmico", "tierra", F, 80, {}, "El suelo retumba.", anim="EARTHQUAKE"),
                _t("Coletazo masivo", "normal", F, 75, {}, "Barre con la cola.", anim="SLAM"),
                _t("Comilona", "normal", E, 0, {"curar": 1}, "Come y recupera salud.")])
PTERO = _corta([_t("Picado veloz", "cielo", F, 60, {"prio": 1}, "Cae desde el cielo.", anim="AERIAL_ACE"),
                _t("Ráfaga de alas", "cielo", S, 65, {}, "Levanta un vendaval.", anim="GUST"),
                _t("Planeo evasivo", "normal", E, 0, EVA, "Cuesta más acertarle.")])
SMILODON = _corta([_t("Dentellada sable", "normal", F, 80, {"crit": 1}, "Clava los colmillos.", anim="CRUNCH"),
                   _t("Garra desgarro", "normal", F, 70, {"defmenos": 30}, "Rasga la defensa.", anim="SLASH"),
                   _t("Salto depredador", "normal", F, 60, {"prio": 1}, "Salta sin avisar.", anim="PURSUIT")])
PEZ = _corta([_t("Devorar terreno", "mar", F, 85, {}, "Se lo traga todo.", anim="BITE"),
              _t("Vórtice insular", "mar", S, 80, {"precmenos": 30}, "Un remolino enorme.", anim="WHIRLPOOL"),
              _t("Ola cataclísmica", "mar", S, 95, {}, "Una ola descomunal.", anim="SURF")])

# ---- Isla de Drum ----
CURA = {"curar": 1}
CHOPPER = _nueva([
    _t("Cura Menor", "normal", E, 0, CURA, "Un vendaje rápido: recupera salud."),
    _t("Diagnosis", "normal", E, 0, {"baja": "defensa"}, "Encuentra el punto débil."),
    _t("Scope", "normal", E, 0, {"punteria": 1}, "El siguiente golpe no falla."),
    _t("Puño Heavy", "lucha", F, 60, {}, "Puñetazo en forma pesada."),
    _t("Guardia Peluda", "normal", E, 0, DEF, "El pelaje frena los golpes."),
    _t("Cornada", "normal", F, 65, {"flinch": 20}, "Embiste con los cuernos."),
    _t("Salto de Reno", "cielo", F, 70, {"flinch": 10}, "Salta y cae encima."),
    _t("Puñetazo Arm", "lucha", F, 75, {"crit": 1}, "Brazo enorme, golpe seco."),
    _t("Cura", "normal", E, 0, CURA, "Trata las heridas."),
    _t("Anti-veneno", "normal", E, 0, {"purificar": 1}, "Limpia el veneno."),
    _t("Cura Total", "normal", E, 0, CURA, "Su mejor botiquín."),
    _t("Diagnosis Total", "normal", E, 0, {"baja": "defensa2"}, "No se le escapa nada."),
    _t("Scope Avanzado", "normal", E, 0, ATQ2, "Apunta donde más duele."),
    _t("Heavy Smash", "lucha", F, 100, {"defmenos": 30}, "Un mazazo demoledor."),
    _t("Muro de Guardia", "normal", E, 0, DEF2, "Sube mucho la Defensa."),
    _t("Cornada Veloz", "normal", F, 75, {"prio": 1}, "Cornea antes que nadie."),
    _t("Súper Salto", "cielo", F, 95, {}, "Cae desde muy alto."),
    _t("Combo Arm", "lucha", F, 35, {"multi": 1}, "Puñetazos en cadena."),
    _t("Gran Cura", "normal", E, 0, CURA, "Cura a fondo."),
    _t("Recuperación", "normal", E, 0, CURA, "Como nuevo."),
    _t("Kokutei Roseo", "lucha", F, 130, {"flinch": 20}, "Pezuñas que florecen.", prec=90, pp=5),
])

WAPOL = _nueva([
    _t("Mordisco Real", "normal", F, 45, {}, "Una dentellada de hierro."),
    _t("Tragar Objeto", "normal", E, 0, CURA, "Se lo come y recupera."),
    _t("Slim Up", "normal", E, 0, VEL, "Adelgaza y se mueve más."),
    _t("Baku Baku", "normal", F, 60, {"drenar": 1}, "Muerde y se alimenta."),
    _t("Boca Cañón", "fuego", S, 60, {}, "Dispara por la boca."),
    _t("Escudo Chatarra", "acero", E, 0, DEF, "Piezas tragadas de coraza."),
    _t("Cañón de Lengua", "normal", F, 65, {}, "Lanza su lengua larga."),
    _t("Fusión Simple", "acero", E, 0, ATQ, "Une objetos a su cuerpo."),
    _t("Human Weapon", "acero", E, 0, ATQ2, "Su cuerpo se vuelve arma."),
    _t("Disparo Múltiple", "acero", S, 30, {"multi": 1}, "Proyectiles por doquier."),
    _t("Brazos Martillo", "lucha", F, 80, {"flinch": 20}, "Dos mazas de metal."),
    _t("Torso Blindado", "acero", E, 0, DEF2, "Metal sobre el pecho."),
    _t("Lanza Escombros", "tierra", S, 85, {}, "Escupe cascotes."),
    _t("Fusión Avanzada", "acero", E, 0, ATQ, "Un cuerpo más bruto."),
    _t("Wapol House", "normal", E, 0, CURA, "Se vuelve casa y descansa."),
    _t("Cañón de la Casa", "fuego", S, 100, {}, "Un cañonazo de gran calibre."),
    _t("Casa Blindada", "acero", E, 0, {"proteger": 1}, "Para el golpe entero."),
    _t("Expulsión", "normal", S, 100, {}, "Suelta todo lo tragado."),
    _t("Reorganización", "normal", E, 0, CURA, "Recoloca sus piezas."),
    _t("Baku Baku Máxima", "normal", F, 110, {}, "Devora cuanto hay."),
    _t("Fusión Absoluta", "acero", F, 140, {}, "Todo a la vez.", prec=85, pp=5),
])

DALTON = _nueva([
    _t("Corte Básico", "acero", F, 40, {}, "Un corte con su espada."),
    _t("Golpe Fuerte", "lucha", F, 50, {}, "Un golpe de cerca."),
    _t("Guardia Firme", "normal", E, 0, DEF, "Planta los pies."),
    _t("Carga Impetuosa", "normal", F, 60, {"flinch": 10}, "Se lanza de frente."),
    _t("Envite Cuernos", "normal", F, 65, {"flinch": 20}, "Empuja con los cuernos."),
    _t("Tajo Amplio", "acero", F, 65, {}, "Un arco de acero."),
    _t("Piel Dura", "normal", E, 0, DEF, "Curte el cuerpo."),
    _t("Fuerza Bruta", "lucha", E, 0, ATQ, "Más fuerza en cada golpe."),
    _t("Pisotón", "tierra", F, 75, {"flinch": 20}, "El suelo tiembla."),
    _t("Carga Salvaje", "normal", F, 80, {}, "Carga de bisonte."),
    _t("Muro de Defensa", "normal", E, 0, DEF2, "Una defensa de roca."),
    _t("Corte Ascendente", "acero", F, 80, {"crit": 1}, "De abajo arriba."),
    _t("Cuerno Giratorio", "normal", F, 80, {}, "Gira y cornea."),
    _t("Arremetida", "normal", F, 85, {}, "Una embestida larga."),
    _t("Vigor Bisonte", "normal", E, 0, CURA, "Recupera las fuerzas."),
    _t("Forma Híbrida", "normal", E, 0, ATQ2, "Medio hombre, medio bisonte."),
    _t("Forma de Bisonte", "normal", E, 0, DEF2, "Un bisonte entero."),
    _t("Embate Colosal", "normal", F, 100, {}, "Arrolla lo que pille."),
    _t("Voluntad Hierro", "normal", E, 0, DEF, "No hay quien lo mueva."),
    _t("Tajo del Capitán", "acero", F, 120, {"crit": 1}, "Todo su deber en un tajo."),
    _t("Gran Cornada", "normal", F, 135, {"flinch": 20}, "Los grandes cuernos.", prec=90, pp=5),
])

# los tres de Wapol: siete técnicas cada uno, las de su lámina
CHESS = _corta([
    _t("Disparo Preciso", "acero", S, 50, {}, "Una flecha certera."),
    _t("Lluvia Flechas", "acero", S, 25, {"multi": 1}, "Flechas desde arriba."),
    _t("Flecha de Cuerda", "normal", S, 40, {"paralizar": 30}, "Puede atarlo."),
    _t("Flecha Explosiva", "fuego", S, 75, {"quemar": 30}, "Estalla al clavarse."),
    _t("Flecha de Viento", "cielo", S, 70, {}, "Empuja con su estela."),
    _t("Ojo de Águila", "normal", E, 0, {"punteria": 1}, "No fallará la siguiente."),
    _t("Tiro de Ráfaga", "acero", S, 35, {"multi": 1}, "Tres flechas seguidas."),
])

KUROMARIMO = _corta([
    _t("Puño Directo", "lucha", F, 55, {}, "Un guantazo firme."),
    _t("Gancho Rastrero", "lucha", F, 60, {"flinch": 20}, "Barre por abajo."),
    _t("Remolino de Pelo", "normal", S, 70, {}, "Su pelo hace torbellino."),
    _t("Guantes Presión", "lucha", F, 80, {}, "Un golpe que revienta."),
    _t("Enredo Capilar", "normal", E, 0, MENOS_VEL, "Se enreda en el pelo."),
    _t("Ráfaga de Puños", "lucha", F, 30, {"multi": 1}, "Golpes muy rápidos."),
    _t("Furor Abordaje", "normal", E, 0, ATQ2, "Se enciende y se anima."),
])

CHESSMARIMO = _corta([
    _t("Flecha de Puño", "lucha", F, 70, {}, "Flecha empujada a golpes."),
    _t("Gancho Tensión", "normal", F, 70, {"flinch": 20}, "Tira de él y golpea."),
    _t("Tormenta Mixta", "normal", S, 35, {"multi": 1}, "Flechas y puños."),
    _t("Tiro y Embestida", "acero", F, 85, {"defmenos": 30}, "Avanza disparando."),
    _t("Lazo y Puño", "lucha", F, 75, {"paralizar": 30}, "Lo ata y le pega."),
    _t("Doble Cadencia", "lucha", F, 45, {"doble": 1}, "Disparo y golpe."),
    _t("Sinergia Final", "normal", S, 120, {}, "Arco y puños a una.", prec=85, pp=5),
])

# la fauna y la guardia de la isla: tres ataques cada una
LAPAHN = _corta([_t("Zarpazo", "normal", F, 70, {}, "Garras de conejo gigante.", anim="SLASH"),
                 _t("Brinco Embestida", "normal", F, 75, {"flinch": 20}, "Salta sobre la presa.", anim="TAKE_DOWN"),
                 _t("Pelaje Helado", "hielo", E, 0, DEF, "La nieve lo protege.", anim="HARDEN")])
BEAR = _corta([_t("Zarpazo Brutal", "normal", F, 80, {"crit": 1}, "Un manotazo de oso.", anim="SLASH"),
               _t("Empujón", "normal", F, 60, {"flinch": 20}, "Lo aparta de un golpe.", anim="POUND"),
               _t("Rugido Gélido", "hielo", E, 0, MENOS_ATQ, "Hiela la sangre.", anim="GROWL")])
WALKIE = _corta([_t("Mordisco", "normal", F, 65, {}, "Abre una boca enorme.", anim="BITE"),
                 _t("Embestida Veloz", "normal", F, 55, {"prio": 1}, "Corre sobre la nieve.", anim="QUICK_ATTACK"),
                 _t("Aullido Helado", "hielo", E, 0, MENOS_ATQ, "Encoge el ánimo.", anim="ROAR")])
RENO = _corta([_t("Cornada de Reno", "normal", F, 70, {}, "Carga con la cuerna.", anim="HORN_ATTACK"),
               _t("Carga en Nieve", "hielo", F, 60, {"flinch": 20}, "Levanta la nieve.", anim="TAKE_DOWN"),
               _t("Pateo Nevado", "normal", F, 40, {"doble": 1}, "Dos coces.", anim="DOUBLE_KICK")])
CABRA = _corta([_t("Cabezazo", "normal", F, 60, {"flinch": 20}, "Testarazo de cabra.", anim="HEADBUTT"),
                _t("Coz de Piedra", "tierra", S, 55, {}, "Lanza una piedra.", anim="ROCK_THROW"),
                _t("Sacudida Nieve", "hielo", E, 0, MENOS_PUNTERIA, "Le llena los ojos.", anim="MIST")])
SOLDADO = _corta([_t("Estocada", "acero", F, 60, {}, "Pincha con la lanza.", anim="HORN_ATTACK"),
                  _t("Bola de Nieve", "hielo", S, 50, {}, "Una bola bien apretada.", anim="ICY_WIND"),
                  _t("Formación", "normal", E, 0, DEF, "Cierra filas.", anim="HARDEN")])

# ---- Alabasta (nombres de las láminas) ----
def _ar(nombre, pot, extra, desc, clase=S, anim=None, **kw):
    return _t(nombre, "tierra", clase, pot, extra, desc, anim=anim, **kw)


def _fu(nombre, pot, extra, desc, clase=S, **kw):
    return _t(nombre, "fuego", clase, pot, extra, desc, **kw)


def _ac(nombre, pot, extra, desc, **kw):
    return _t(nombre, "acero", F, pot, extra, desc, **kw)


def _yo(nombre, extra, desc, tipo="normal"):
    return _t(nombre, tipo, E, 0, extra, desc)


CROCODILE = _nueva([
    _ar("Disparo de Arena", 40, {}, "Lanza arena comprimida."),
    _ar("Corte Arenoso", 55, {"crit": 1}, "Una lámina de arena corta.", F),
    _ar("Arenas Flotantes", 60, {"flinch": 20}, "La arena sube y golpea."),
    _ac("Gancho Arrastre", 70, {"flinch": 10}, "Lo atrae con el garfio."),
    _ar("Deshidratación", 60, {"drenar": 1}, "Le roba la humedad."),
    _yo("Muro de Arena", DEF2, "Levanta un muro de arena.", "tierra"),
    _ar("Sables de Arena", 25, {"multi": 1}, "Varios sables de arena.", F),
    _ar("Barján", 90, {}, "Una gran ola de arena."),
    _ar("Desierto Seco", 70, {"defmenos": 30}, "Reseca el suelo entero."),
    _ar("Arenas Tormenta", 80, {}, "Un remolino de arena."),
    _ar("Desert Spada", 100, {"crit": 1}, "Una espada de arena enorme.", F),
    _ar("Clavijas Arena", 80, {"flinch": 20}, "Púas de arena bajo los pies.", F),
    _ar("Arenas Dispersas", 50, {"precmenos": 100}, "Arena a los ojos."),
    _ar("Desert Encierro", 85, {"flinch": 30}, "Lo encierra en arena dura."),
    _ar("Absorción Árida", 80, {"drenar": 1}, "Drena y se recupera."),
    _yo("Barrera Secante", DEF, "Arena que reseca al que toca.", "tierra"),
    _ar("Tornado Desierto", 100, {}, "Un tornado de arena."),
    _ar("Estaca Arenosa", 105, {"crit": 1}, "Una estaca gigante.", F),
    _ar("Ground Death", 110, {"defmenos": 40}, "El suelo se vuelve mortal."),
    _ar("Lanza Arenosa", 120, {}, "Una lanza perforante."),
    _ar("Ciclón Desierto", 140, {}, "Todo el desierto de golpe.", prec=85, pp=5),
])
MR1 = _nueva([
    _ac("Tajo", 40, {}, "Corta con el brazo."),
    _ac("Corte Recto", 45, {"crit": 1}, "Un tajo largo y recto."),
    _ac("Corte Cruzado", 60, {"crit": 1}, "Dos cortes en cruz."),
    _ac("Ráfaga de Tajos", 25, {"multi": 1}, "Cortes rapidísimos."),
    _yo("Cuerpo Cuchilla", ATQ, "Su cuerpo se vuelve filo.", "acero"),
    _yo("Defensa Metálica", DEF2, "Dureza de acero.", "acero"),
    _ac("Corte Lateral", 75, {}, "Un barrido amplio."),
    _ac("Paso de Hoja", 65, {"prio": 1}, "Avanza cortando."),
    _ac("Corte Ascendente", 80, {"flinch": 20}, "Corta hacia arriba."),
    _ac("Corte Bajante", 90, {}, "Cae con todo el filo."),
    _ac("Spar Claw", 95, {"crit": 1}, "Los dedos son garras."),
    _ac("Corte Circular", 90, {}, "Gira cortando."),
    _ac("Corte en Línea", 90, {}, "Cortes en línea recta."),
    _ac("Corte de Área", 95, {}, "Filo por todas partes."),
    _ac("Filo Perseguidor", 90, {}, "Una cuchilla que no suelta."),
    _ac("Barrido Láminas", 100, {}, "Una oleada de láminas."),
    _ac("Corte Dividido", 100, {"defmenos": 30}, "Parte la guardia."),
    _yo("Cuerpo de Acero", DEF2, "Endurece todo el cuerpo.", "acero"),
    _ac("Corte Desgarro", 110, {}, "Un tajo muy profundo."),
    _ac("Lluvia de Cortes", 120, {}, "Cortes desde arriba."),
    _ac("Atomic Spurt", 150, {}, "La descarga definitiva.", prec=85, pp=5),
])
DOUBLEFINGER = _nueva([
    _ac("Stinger Finger", 40, {}, "Una púa desde el dedo.", anim="lanza"),
    _ac("Púa Dispersa", 25, {"multi": 1}, "Púas en abanico.", anim="lanza"),
    _ac("Stinger Step", 60, {"prio": 1}, "Un paso lleno de púas."),
    _ac("Púa Ascendente", 65, {}, "Púas desde el suelo."),
    _ac("Double Stinger", 40, {"doble": 1}, "Dos púas a la vez.", anim="lanza"),
    _ac("Lluvia de Púas", 25, {"multi": 1}, "Púas desde arriba."),
    _ac("Púa Lateral", 75, {"defmenos": 30}, "Un arco de espinas."),
    _ac("Paso Espinoso", 70, {"flinch": 20}, "Deja un rastro de púas."),
    _ac("Pinza de Púas", 85, {"crit": 1}, "Dos paredes que se cierran."),
    _ac("Púa Punzante", 90, {}, "Una púa larguísima.", anim="lanza"),
    _ac("Aro Espinoso", 80, {"flinch": 20}, "Un anillo de espinas."),
    _ac("Púa en Cruz", 85, {"crit": 1}, "Púas en cruz."),
    _yo("Muro de Púas", DEF2, "Una defensa que pincha.", "acero"),
    _ac("Estallido Espina", 95, {}, "Las púas estallan."),
    _ac("Tornado de Púas", 95, {}, "Gira llena de púas."),
    _ac("Agujas Rastreo", 85, {}, "Agujas que persiguen.", anim="lanza"),
    _ac("Camino Espinoso", 100, {}, "Una línea de espinas."),
    _ac("Ráfaga Espinosa", 30, {"multi": 1}, "Una ráfaga de púas.", anim="lanza"),
    _ac("Rejilla de Púas", 105, {"precmenos": 30}, "Una red de pinchos."),
    _ac("Doble Oleada", 65, {"doble": 1}, "Dos oleadas seguidas."),
    _ac("Púas Totales", 140, {}, "Púas por todo el cuerpo.", prec=85, pp=5),
])
BONCLAY = _nueva([
    _t("Paso de Ballet", "lucha", F, 40, {}, "Un golpe bailando.", anim="golpe"),
    _t("Patada Elegante", "lucha", F, 50, {"flinch": 20}, "Patada con gracia.", anim="patada"),
    _t("Giro Danzante", "lucha", F, 60, {"precmenos": 30}, "Gira y golpea."),
    _t("Barrido Ballet", "lucha", F, 60, {"flinch": 30}, "Le barre los pies.", anim="patada"),
    _yo("Finta Teatral", {"confundir": 1}, "Una mueca que confunde."),
    _yo("Pose con Gracia", VEL, "Una pose que le anima."),
    _t("Patada Gemela", "lucha", F, 40, {"doble": 1}, "Dos patadas seguidas.", anim="patada"),
    _t("Remolino Danza", "lucha", F, 75, {}, "Una estela elegante."),
    _t("Salto con Gracia", "lucha", F, 80, {"flinch": 20}, "Cae con una patada."),
    _t("Estocada Punta", "lucha", F, 85, {"defmenos": 30}, "Patada de punta.", anim="patada"),
    _yo("Danza Provoca", {"baja": "ataque"}, "Un baile que descoloca."),
    _t("Serie de Giros", "lucha", F, 25, {"multi": 1}, "Giros sin parar."),
    _yo("Teatro Sombras", {"baja": "punteria"}, "Siluetas que engañan."),
    _t("Patada en Arco", "lucha", F, 95, {}, "Una patada enorme.", anim="patada"),
    _yo("Pasos Ilusorios", EVA, "Pasos imposibles de seguir."),
    _yo("Danza del Cisne", CURA, "Un baile que repone."),
    _t("Patada Giratoria", "lucha", F, 100, {"flinch": 20}, "Gira pateando.", anim="patada"),
    _yo("Desplante", ATQ2, "Un gesto dramático."),
    _yo("Fantasía Ballet", CURA, "Carisma que cura."),
    _yo("Mane Mane", ATQ, "Imita a otro un instante."),
    _t("Gran Ballet", "lucha", F, 140, {"confunde": 40}, "Su número final.", prec=85, pp=5),
])
ACE_AL = _nueva([
    _fu("Puño Ígneo", 45, {"quemar": 10}, "Un puño en llamas.", F),
    _fu("Lanza de Fuego", 55, {}, "Una llamarada recta."),
    _fu("Onda Ígnea", 60, {"quemar": 20}, "Una onda de fuego."),
    _fu("Estallido Ígneo", 70, {}, "Una explosión de llamas."),
    _fu("Círculo de Fuego", 70, {"quemar": 20}, "Un aro ardiente."),
    _fu("Bala de Fuego", 80, {}, "Una esfera de fuego."),
    _fu("Lluvia Ígnea", 25, {"multi": 1}, "Llamas desde arriba."),
    _fu("Pilar de Fuego", 90, {}, "Una columna ardiendo."),
    _fu("Tormenta Brasas", 75, {"quemar": 40}, "Brasas por todas partes."),
    _yo("Muro de Fuego", DEF2, "Una barrera de llamas.", "fuego"),
    _fu("Hiken", 100, {}, "El gran puño de fuego."),
    _fu("Cruz Ígnea", 95, {"quemar": 20}, "Llamas en cruz."),
    _fu("Columnas Fuego", 100, {}, "Columnas que brotan."),
    _fu("Cadena Ígnea", 90, {"quemar": 40}, "Llamas que se enrollan."),
    _fu("Remolino Ígneo", 100, {}, "Un torbellino de fuego."),
    _fu("Hotarubi", 35, {"multi": 1}, "Luciérnagas que estallan."),
    _fu("Lluvia de Fuego", 105, {}, "Un aguacero de llamas."),
    _fu("Higan", 110, {"quemar": 30}, "Una onda descomunal."),
    _fu("Enkai", 120, {}, "Un mar en círculo."),
    _fu("Shinka Shiranui", 130, {}, "Lo envuelve en llamas."),
    _fu("Llama Suprema", 150, {"quemar": 30}, "Todo su fuego.", prec=85, pp=5),
])
VIVI = _nueva([
    _ac("Golpe de Bastón", 40, {}, "Un golpe con su bastón.", anim="golpe"),
    _ac("Lanzar Daga", 50, {"precmenos": 20}, "Una daga certera.", anim="lanza"),
    _yo("Bomba de Humo", {"baja": "punteria"}, "Una cortina de humo."),
    _yo("Danza Hipnótica", {"confundir": 1}, "Un abanico que marea."),
    _ac("Peacock Slasher", 80, {"crit": 1}, "Un abanico de plumas."),
    _yo("Auxilios", CURA, "Primeros auxilios."),
    _yo("Orden Táctica", EVA, "Instrucciones claras."),
    _t("Lazo Contención", "normal", F, 55, {"paralizar": 30}, "Lo ata con el lazo.", anim="lanza"),
    _yo("Señal Alabasta", {"punteria": 1}, "Marca el punto débil."),
    _yo("Provocar", {"baja": "ataque"}, "Palabras muy firmes."),
    _yo("Inspirar", ATQ, "Sube la moral."),
    _yo("Desvío Táctico", EVA, "Cambia de posición."),
    _ac("Ataque Decidido", 85, {"flinch": 20}, "Golpea sin dudar.", anim="golpe"),
    _yo("Motivación Real", {"purificar": 1}, "Se sacude el mal estado."),
    _ac("Lluvia de Dagas", 25, {"multi": 1}, "Dagas en ráfaga.", anim="lanza"),
    _yo("Danza Engaño", {"baja": "punteria"}, "Pasos que confunden."),
    _yo("Maniobra Agente", {"proteger": 1}, "Se esfuma un turno."),
    _yo("Apoyo Logístico", CURA, "Reparte provisiones."),
    _yo("Liderazgo Real", ATQ2, "Voz de princesa."),
    _t("Asalto Conjunto", "normal", F, 120, {}, "Un ataque de todos.", anim="carrera"),
    _t("Voluntad Real", "normal", S, 140, {}, "Por su pueblo.", prec=85, pp=5, anim="final"),
])

# secundarios y fauna de Alabasta: repertorio abreviado
MR4 = _corta([
    _ac("Bateazo Bruto", 70, {}, "Un batazo tremendo.", anim="golpe"),
    _t("Bola Explosiva", "fuego", S, 75, {}, "Una bola con mecha."),
    _t("Lluvia de Bolas", "fuego", S, 25, {"multi": 1}, "Muchas bolas seguidas."),
    _t("Pared Explosiva", "fuego", S, 90, {}, "Una fila de estallidos."),
    _t("Rebote Explosivo", "fuego", S, 85, {"flinch": 20}, "La bola rebota."),
    _ac("Bateazo Oleada", 90, {}, "El aire sale disparado."),
    _t("Gran Bomba 4", "fuego", S, 120, {}, "Su bola más gorda.", prec=85, pp=5),
])
MERRY = _corta([
    _ar("Excavación", 60, {}, "Sale de debajo.", F),
    _ar("Topo Invocado", 65, {}, "Un topo asoma y muerde.", F),
    _ar("Ráfaga Subsuelo", 70, {}, "La tierra se levanta."),
    _ar("Embestida Drophy", 80, {"flinch": 20}, "Carga convertida en topo.", F),
    _ar("Estampida Topos", 30, {"multi": 1}, "Topos por todas partes.", F),
    _yo("Presa Terrenal", {"baja": "velocidad"}, "Le hunde los pies.", "tierra"),
    _ar("Gran Excavación", 110, {}, "Revienta el suelo.", F),
])
LASSOO = _corta([
    _t("Lanzar Bola", "fuego", S, 60, {}, "Escupe una bola."),
    _t("Triple Bola", "fuego", S, 25, {"multi": 1}, "Tres disparos."),
    _t("Rebote de Bola", "fuego", S, 70, {}, "La bola bota hacia él."),
    _yo("Ladrido Fiero", {"baja": "ataque"}, "Un ladrido que asusta."),
    _t("Bola Pesada", "acero", S, 90, {}, "Una bola de hierro."),
    _t("Carrera y Bola", "normal", F, 80, {}, "Corre y dispara."),
    _t("Ladrido en Área", "normal", S, 85, {"flinch": 20}, "Ondas de ladridos."),
])
PELL = _corta([
    _t("Garra del Halcón", "cielo", F, 70, {"crit": 1}, "Un zarpazo veloz."),
    _t("Garra Ascendente", "cielo", F, 80, {"flinch": 20}, "Corta mientras sube."),
    _t("Ala Cortante", "cielo", F, 75, {}, "Barre con las alas."),
    _t("Plumas Afiladas", "cielo", S, 25, {"multi": 1}, "Plumas como flechas."),
    _t("Vuelo Rápido", "cielo", F, 70, {"prio": 1}, "Llega antes que nadie."),
    _t("Picado de Halcón", "cielo", F, 100, {}, "Cae en picado."),
    _yo("Cielo Protector", DEF2, "Se cubre con las alas.", "cielo"),
])
CHAKA = _corta([
    _ac("Tajo de Duna", 75, {}, "Un corte preciso."),
    _ac("Corte Veloz", 25, {"multi": 1}, "Tajos encadenados."),
    _ac("Estocada Rayo", 85, {"prio": 1}, "Embiste con la espada."),
    _t("Mordida Chacal", "sombra", F, 80, {"flinch": 20}, "Un mordisco feroz."),
    _yo("Paso del Chacal", VEL, "Se mueve como el viento."),
    _t("Forma del Chacal", "sombra", F, 95, {}, "Ataca como una fiera."),
    _yo("Aullido Desierto", {"baja": "defensa"}, "Un aullido que encoge."),
])
DUGONG = _corta([_t("Golpe Marcial", "lucha", F, 60, {}, "Un golpe de escuela.", anim="golpe"),
                 _t("Giro Acuático", "mar", S, 65, {}, "Un remolino de agua."),
                 _t("Chapoteo", "mar", S, 50, {"precmenos": 30}, "Salpica a los ojos.")])
CAMELLO = _corta([_t("Embestida Larga", "normal", F, 65, {"flinch": 20}, "Carga a zancadas."),
                  _t("Coz Trasera", "normal", F, 70, {}, "Una coz hacia atrás."),
                  _yo("Arenazo", {"baja": "punteria"}, "Levanta arena.", "tierra")])
PATO = _corta([_t("Aleteo Fuerte", "cielo", F, 60, {}, "Golpea con las alas."),
               _t("Picotazo Pato", "cielo", F, 65, {"flinch": 20}, "Un pico muy duro.", anim="golpe"),
               _t("Ráfaga Alada", "cielo", S, 75, {}, "Viento de sus alas.")])
BANANAWANI = _corta([_t("Dentellada", "mar", F, 85, {"flinch": 20}, "Una boca enorme.", anim="golpe"),
                     _t("Lanzar Plátano", "planta", S, 55, {}, "Escupe un plátano."),
                     _t("Golpe de Cola", "normal", F, 80, {}, "Barre con la cola.", anim="patada")])
SANDORA = _corta([_t("Mordida Brutal", "sombra", F, 90, {}, "Fauces del desierto.", anim="golpe"),
                  _t("Pedrada", "tierra", S, 75, {}, "Escupe una roca."),
                  _t("Garrazo Terrenal", "tierra", F, 85, {"flinch": 20}, "Araña el suelo.", anim="golpe")])
WARUSAGI = _corta([_t("Picotazo Ladrón", "cielo", F, 60, {}, "Picotea y escapa.", anim="golpe"),
                   _t("Vuelo Travieso", "cielo", F, 55, {"prio": 1}, "Pasa rozando.", anim="carrera"),
                   _yo("Graznido", {"baja": "defensa"}, "Un chillido molesto.", "cielo")])
SOLDADO_AL = _corta([_ac("Estocada", 65, {}, "Pincha con la lanza.", anim="golpe"),
                     _yo("Defensa Firme", DEF, "Levanta el escudo."),
                     _ac("Lanzar Lanza", 75, {}, "La lanza vuela.", anim="lanza")])
REBELDE = _corta([_ac("Tajo Rebelde", 65, {}, "Un sablazo."),
                  _t("Lanzar Piedra", "tierra", S, 55, {}, "Una piedra del camino."),
                  _yo("Cortina de Humo", {"baja": "punteria"}, "No se ve nada.")])
TASHIGI = _corta([_ac("Tajo Marino", 65, {}, "Corte reglamentario."),
                  _ac("Estocada Justa", 75, {"crit": 1}, "Busca el hueco."),
                  _yo("Guardia de Filo", DEF, "La hoja por delante.", "acero"),
                  _ac("Paso Veloz", 70, {"prio": 1}, "Avanza cortando."),
                  _ac("Corte Triple", 30, {"multi": 1}, "Tres tajos seguidos.")])
KOZA = _corta([_t("Golpe Rebelde", "lucha", F, 65, {}, "Un puñetazo firme.", anim="golpe"),
               _t("Patada de Arena", "tierra", F, 60, {"precmenos": 30}, "Arena y pie.", anim="patada"),
               _yo("Grito de Guerra", ATQ, "Se llena de rabia."),
               _t("Carga Decidida", "normal", F, 85, {"flinch": 20}, "Va de frente.", anim="carrera")])
KAROO = _corta([_yo("Ánimo Desierto", CURA, "Se da ánimos."),
                _yo("Galope Veloz", VEL, "Corre en círculos."),
                _yo("Estela de Arena", {"baja": "punteria"}, "Levanta una nube.", "tierra"),
                _t("Salto de Dunas", "normal", F, 70, {"flinch": 20}, "Cae desde una duna.")])

# ---------------- Jaya ----------------
# Bellamy, Sarquiss, Cricket, Augur y Doc Q usan los efectos de sus láminas; los de Masira, Shoujou,
# Teach y Burgess son dibujos del propio personaje, así que sus golpes usan animaciones del juego.
def _fi(nombre, pot, extra, desc, tipo="lucha", clase=F, **kw):
    return _t(nombre, tipo, clase, pot, extra, desc, **kw)


def _ag(nombre, pot, extra, desc, clase=S, **kw):
    return _t(nombre, "mar", clase, pot, extra, desc, **kw)


BELLAMY = _nueva([
    _fi("Puñetazo Duro", 40, {}, "Un puñetazo seco."),
    _fi("Patada Resorte", 45, {}, "La pierna es un muelle."),
    _yo("Salto Elástico", EVA, "Salta sobre resortes.", "lucha"),
    _fi("Golpe Rebote", 60, {}, "Pega al rebotar."),
    _fi("Patada Rebote", 65, {}, "Rebota y patea."),
    _fi("Lluvia de Puños", 18, {"multi": 1}, "Puñetazos sin parar."),
    _fi("Avance Elástico", 60, {"prio": 1}, "Sale disparado."),
    _fi("Rebote Lateral", 75, {}, "Ataca desde un lado."),
    _fi("Doble Resorte", 40, {"doble": 1}, "Dos patadas seguidas."),
    _fi("Puño Compresor", 85, {}, "Carga el brazo muelle."),
    _fi("Salto Aplastante", 90, {"flinch": 20}, "Cae con las dos piernas."),
    _fi("Rebote en Cadena", 18, {"multi": 1}, "Rebota una y otra vez."),
    _yo("Carrera Resorte", VEL, "Coge carrerilla."),
    _fi("Combo Elástico", 90, {}, "Golpes desde los muelles."),
    _fi("Giro Resorte", 95, {}, "Gira como un muelle."),
    _yo("Salto Extendido", ATQ2, "Comprime las piernas."),
    _fi("Rebote Múltiple", 100, {}, "Rebota por todo el campo."),
    _fi("Patada Voladora", 110, {}, "Una patada desde el aire."),
    _fi("Asalto Rebotante", 100, {"flinch": 20}, "No hay quien lo pare."),
    _fi("Tornado Muelle", 120, {}, "Un ciclón de resortes."),
    _fi("Spring Hopper", 150, {}, "Su salto definitivo.", prec=85, pp=5),
])

SARQUISS = _nueva([
    _ac("Corte Inicial", 40, {}, "Tajo veloz y preciso."),
    _yo("Desvío Ágil", DEF, "Para y se aparta.", "acero"),
    _yo("Finta Errante", EVA, "Engaña al moverse."),
    _ac("Tajo Ascendente", 55, {}, "Corte hacia arriba."),
    _ac("Tajo Descendente", 65, {}, "Corte desde arriba."),
    _ac("Corte en Aspa", 70, {"crit": 1}, "Dos tajos en X."),
    _ac("Remolino Breve", 70, {}, "Gira con la hoja."),
    _yo("Parada de Hoja", DEF2, "Bloquea con el filo.", "acero"),
    _ac("Finta Retirada", 60, {"prio": 1}, "Cede y contraataca."),
    _ac("Media Luna", 80, {}, "Un tajo muy amplio."),
    _ac("Danza de Cortes", 25, {"multi": 1}, "Tajos encadenados."),
    _ac("Paso Fantasma", 75, {"prio": 1}, "Cruza cortando."),
    _ac("Tajo Profundo", 90, {}, "Un corte horizontal."),
    _yo("Desvío y Contra", ATQ, "Para y se crece.", "acero"),
    _ac("Cortes Gemelos", 45, {"doble": 1}, "Dos arcos a la vez."),
    _ac("Sierra de Hoja", 95, {"defmenos": 30}, "Desgasta la guardia."),
    _yo("Giro Evasivo", EVA, "Esquiva girando."),
    _ac("Tajo del Vacío", 100, {"defmenos": 30}, "Abre la guardia."),
    _ac("Cadena Errante", 30, {"multi": 1}, "Cortes en serie."),
    _ac("Filo Perseguidor", 110, {}, "Sigue al rival."),
    _ac("Ciclón Final", 140, {}, "El giro definitivo.", prec=85, pp=5),
])

CRICKET = _nueva([
    _fi("Puño Buceador", 45, {}, "Golpe directo."),
    _ag("Tajo Corriente", 50, {}, "Una corriente cortante."),
    _ag("Golpe Burbuja", 55, {}, "Burbujas de impacto."),
    _ag("Carga Submarina", 60, {"prio": 1}, "Embiste como un pez.", clase=F),
    _fi("Guante Explosivo", 75, {}, "Explota al pegar."),
    _ag("Oleaje Alto", 75, {}, "Levanta con agua.", clase=F),
    _ag("Presión Abisal", 80, {"defmenos": 20}, "Aplasta con presión."),
    _fi("Codo de Arrecife", 80, {"crit": 1}, "Duro como el coral."),
    _ag("Mil Burbujas", 25, {"multi": 1}, "Burbujas explosivas."),
    _ag("Remolino Marino", 85, {}, "Arrastra al rival."),
    _ag("Martillo Hondo", 95, {}, "Cae con todo el mar.", clase=F),
    _fi("Doble Guantelete", 50, {"doble": 1}, "Los dos puños."),
    _fi("Ruptura de Coral", 90, {"defmenos": 30}, "Rompe la defensa."),
    _ag("Impulso de Aleta", 80, {"prio": 1}, "Barrido veloz.", clase=F),
    _ag("Bomba Profunda", 100, {}, "Estalla en un punto."),
    _fi("Vuelo Corriente", 100, {}, "Salta y cae girando."),
    _ag("Lanza de Agua", 100, {}, "Un chorro a presión."),
    _ag("Cápsula Presión", 95, {"precmenos": 30}, "Lo encierra en burbuja."),
    _ag("Ola de Impacto", 110, {}, "Una onda expansiva."),
    _ag("Cañón Submarino", 120, {}, "Agua comprimida."),
    _ag("Máxima Hondura", 150, {}, "Presión y marea.", prec=85, pp=5),
])


def _mo(nombre, pot, extra, desc, mov, tipo="lucha", clase=F, **kw):
    """Una técnica con la animación de un movimiento del juego."""
    return _t(nombre, tipo, clase, pot, extra, desc, anim=mov, **kw)


def _mo_yo(nombre, extra, desc, mov, tipo="normal"):
    return _t(nombre, tipo, E, 0, extra, desc, anim=mov)


MASIRA = _nueva([
    _mo("Puño de Simio", 45, {}, "Directo y potente.", "MEGA_PUNCH"),
    _mo("Agarre Rescate", 55, {}, "Lo estampa al suelo.", "SEISMIC_TOSS"),
    _mo("Brazos de Grúa", 60, {}, "Lo levanta y lo lanza.", "VITAL_THROW"),
    _mo("Impulso Acuático", 65, {}, "Embiste con el agua.", "AQUA_JET", tipo="mar"),
    _mo_yo("Cuerda Rescate", {"baja": "velocidad"}, "Ata al rival.", "BIND"),
    _mo("Golpe Astillero", 75, {}, "Sacude el terreno.", "HAMMER_ARM"),
    _mo("Nado Veloz", 70, {"prio": 1}, "Pega al pasar.", "AQUA_TAIL", tipo="mar"),
    _mo("Giro Náufrago", 80, {}, "Barre con los brazos.", "CROSS_CHOP"),
    _mo("Ancla Errante", 85, {}, "Lanza su ancla.", "IRON_TAIL", tipo="acero"),
    _mo_yo("Red Recuperadora", {"baja": "velocidad2"}, "Lo atrapa en la red.", "STRING_SHOT"),
    _mo("Presa Capitana", 85, {}, "Aplasta con fuerza.", "SUBMISSION"),
    _mo("Remolino Carga", 90, {}, "Embiste girando.", "WHIRLPOOL", tipo="mar", clase=S),
    _mo("Peso del Dique", 100, {"flinch": 20}, "Cae con todo su peso.", "BODY_SLAM"),
    _mo("Cabo Remolque", 90, {}, "Lo arrastra atado.", "POWER_WHIP"),
    _mo_yo("Despertar Marea", ATQ2, "La fuerza del mar.", "BULK_UP", tipo="mar"),
    _mo("Torre Salvamento", 100, {}, "Lanza escombros.", "ROCK_SLIDE", tipo="tierra"),
    _mo("Vórtice Rescate", 100, {}, "Un remolino enorme.", "SURF", tipo="mar", clase=S),
    _mo("Gancho Naufragio", 105, {}, "Lo trae y lo golpea.", "DYNAMIC_PUNCH"),
    _mo("Oleada Escombros", 110, {}, "Una ola con restos.", "MUDDY_WATER", tipo="mar", clase=S),
    _mo("Salvamento Total", 120, {}, "Golpes y lanzamientos.", "CLOSE_COMBAT"),
    _mo("Gran Capitán", 150, {}, "Un golpe de ancla.", "GIGA_IMPACT", prec=85, pp=5),
])


def _vo(nombre, pot, extra, desc, mov="HYPER_VOICE", **kw):
    return _t(nombre, "normal", S, pot, extra, desc, anim=mov, **kw)


SHOUJOU = _nueva([
    _vo("Voz Bravía", 40, {}, "Un grito que golpea.", "SNORE"),
    _vo("Alarido Pirata", 50, {}, "Chilla con fuerza.", "UPROAR"),
    _vo("Eco del Simio", 55, {}, "El grito vuelve.", "SNORE"),
    _mo_yo("Rugido Capitán", {"baja": "ataque"}, "Impone al rival.", "GROWL"),
    _vo("Onda de Voz", 65, {}, "Una onda sonora.", "SUPERSONIC"),
    _vo("Vibración Pecho", 70, {}, "Vibra todo el pecho.", "UPROAR"),
    _mo_yo("Grito Estremecer", {"baja": "defensa"}, "Estremece al oírlo.", "SCREECH"),
    _vo("Pulso Sónico", 75, {}, "Un pulso de sonido.", "BUG_BUZZ"),
    _vo("Resonancia", 80, {}, "El aire resuena.", "ASTONISH"),
    _vo("Gran Estruendo", 85, {"flinch": 20}, "Un estruendo enorme.", "HYPER_VOICE"),
    _vo("Cañón de Voz", 95, {}, "Un grito concentrado."),
    _mo_yo("Sonar Capitán", {"punteria": 1}, "Localiza al rival.", "LOCK_ON"),
    _vo("Temblor Sónico", 90, {}, "Tiembla el suelo.", "EARTH_POWER"),
    _vo("Eco Encadenado", 30, {"multi": 1}, "Gritos en cadena.", "UPROAR"),
    _mo_yo("Rugido de Banda", ATQ2, "Su banda lo anima.", "HOWL"),
    _vo("Pulso de Isla", 100, {}, "La isla entera vibra."),
    _mo_yo("Sonar Total", {"baja": "punteria"}, "Aturde los oídos.", "METAL_SOUND"),
    _vo("Terremoto de Voz", 110, {}, "Rompe la tierra.", "EARTHQUAKE"),
    _vo("Rugido Rey Simio", 110, {"flinch": 20}, "Nadie aguanta en pie.", "ROAR_OF_TIME"),
    _vo("Voz del Océano", 120, {}, "El mar responde.", "HYPER_VOICE"),
    _vo("Voz Imperial", 150, {}, "Su grito definitivo.", "HYPER_VOICE", prec=85, pp=5),
])

TEACH = _nueva([
    _mo("Puño Bruto", 45, {}, "Golpe contundente.", "MEGA_PUNCH"),
    _mo("Golpe al Vientre", 50, {"defmenos": 20}, "Quiebra la guardia.", "FORCE_PALM"),
    _mo("Gancho Pesado", 60, {}, "Un gancho amplio.", "SKY_UPPERCUT"),
    _mo("Doble Puñetazo", 40, {"doble": 1}, "Dos golpes seguidos.", "DOUBLE_HIT"),
    _mo("Patada Brutal", 70, {"flinch": 20}, "Hace tambalear.", "MEGA_KICK"),
    _mo("Pisotón Cruel", 75, {}, "Con todo su peso.", "STOMP"),
    _mo("Empellón Colosal", 80, {}, "Embiste para derribar.", "TAKE_DOWN"),
    _mo("Agarre Pirata", 80, {}, "Lo sacude con brutalidad.", "SUBMISSION"),
    _mo("Lanzar Forajido", 85, {}, "Lo arroja lejos.", "SEISMIC_TOSS"),
    _mo("Cabezazo Salvaje", 90, {"flinch": 20}, "Aturde al rival.", "HEADBUTT"),
    _mo_yo("Risa Intimidante", {"baja": "ataque"}, "Zehahaha...", "SWAGGER"),
    _mo_yo("Presión Capitán", {"baja": "defensa"}, "Se impone al rival.", "LEER"),
    _mo_yo("Guardia Relajada", DEF2, "Aguanta el castigo.", "DEFENSE_CURL"),
    _mo_yo("Vigor de Bestia", {"curar": 1}, "Su enorme vigor.", "BULK_UP"),
    _mo("Contra Salvaje", 100, {}, "Devuelve el golpe.", "REVENGE"),
    _mo("Barrido Gigante", 95, {"flinch": 20}, "Derriba las piernas.", "LOW_KICK"),
    _mo("Golpes de Motín", 30, {"multi": 1}, "Pelea de taberna.", "COMET_PUNCH"),
    _mo_yo("Rugido Pirata", {"baja": "ataque2"}, "Mina la moral.", "GROWL"),
    _mo("Embate Firme", 110, {}, "Nada lo frena.", "DOUBLE_EDGE"),
    _mo_yo("Dominio Combate", ATQ2, "Lleva él el ritmo.", "SWORDS_DANCE"),
    _mo("Golpe Final", 150, {}, "Toda su fuerza.", "FOCUS_PUNCH", prec=85, pp=5),
])

BURGESS = _nueva([
    _mo("Agarre Básico", 45, {}, "Sujeta y sacude.", "VITAL_THROW"),
    _mo("Lariat Bestial", 55, {}, "Un lazo de brazos.", "MACH_PUNCH"),
    _mo("Suplex de Jaya", 65, {}, "De espaldas al suelo.", "SEISMIC_TOSS"),
    _mo("Cuerpo a Cuerpo", 60, {"prio": 1}, "Embiste con su peso.", "TACKLE"),
    _mo("Prensa Campeón", 70, {}, "Lo inmoviliza.", "BODY_SLAM"),
    _mo("Giro Luchador", 75, {}, "Gira y lanza.", "VITAL_THROW"),
    _mo("Plancha Gigante", 85, {}, "Cae sobre el rival.", "BODY_SLAM"),
    _mo_yo("Llave de Campeón", {"baja": "velocidad2"}, "Una llave que ahoga.", "BIND"),
    _mo("Alzada Colosal", 85, {}, "Lo alza y lo arroja.", "STRENGTH"),
    _mo("Cañón de Hombro", 90, {}, "Un golpe de hombro.", "TAKE_DOWN"),
    _mo("Castigo Esquina", 30, {"multi": 1}, "Golpea sin parar.", "ARM_THRUST"),
    _mo("Lanzar al Ring", 90, {}, "Toma impulso y lanza.", "SUBMISSION"),
    _mo("Golpe de Aplauso", 95, {"flinch": 20}, "Una onda de palmas.", "WAKE_UP_SLAP"),
    _mo("Mazazo Doble", 100, {}, "Con los dos puños.", "HAMMER_ARM"),
    _mo("Sacudida Total", 95, {}, "Lo agita con ondas.", "SUPERPOWER"),
    _mo("Salto Campeón", 100, {}, "Cae en gran arco.", "JUMP_KICK"),
    _mo("Giro de Fuerza", 100, {}, "Barre alrededor.", "CROSS_CHOP"),
    _mo("Rompehuesos", 110, {"defmenos": 30}, "Alza y deja caer.", "BRICK_BREAK"),
    _mo("Impacto Campeón", 120, {}, "Un puñetazo total.", "FOCUS_PUNCH"),
    _mo("Súplex Ruina", 120, {}, "Desde muy alto.", "HI_JUMP_KICK"),
    _mo("Bomba Campeón", 150, {}, "La plancha definitiva.", "GIGA_IMPACT", prec=85, pp=5),
])


def _bala(nombre, pot, extra, desc, **kw):
    return _t(nombre, "normal", S, pot, extra, desc, anim="lanza", **kw)


AUGUR = _nueva([
    _bala("Disparo Preciso", 45, {}, "Un tiro certero."),
    _bala("Doble Disparo", 30, {"doble": 1}, "Dos tiros seguidos."),
    _yo("Bala de Señal", {"punteria": 1}, "Marca al objetivo."),
    _bala("Tiro de Rebote", 60, {}, "Rebota y alcanza."),
    _bala("Tiro Supresor", 65, {"flinch": 20}, "Obliga a cubrirse."),
    _yo("Paso Evasivo", EVA, "Busca mejor ángulo."),
    _bala("Tiro de Abertura", 75, {"crit": 1}, "Aprovecha el hueco."),
    _bala("Disparo Disperso", 25, {"multi": 1}, "Balas en abanico."),
    _bala("Tiro Aturdidor", 75, {"flinch": 30}, "Corta la acción."),
    _bala("Larga Vista", 90, {}, "Tiro de muy lejos.", prec=100),
    _yo("Falsa Apertura", {"baja": "defensa"}, "Un señuelo."),
    _bala("Tiro de Pinza", 45, {"doble": 1}, "Dos balas que cierran."),
    _bala("Tiro de Candado", 85, {"defmenos": 20}, "Fuego continuo."),
    _yo("Paso en Sombra", EVA, "Finta y se aparta."),
    _bala("Tiro de Acoso", 80, {"precmenos": 20}, "No lo deja moverse."),
    _bala("Balas Desgaste", 30, {"multi": 1}, "Impactos sumados."),
    _bala("Intercepción", 90, {"prio": 1}, "Dispara primero."),
    _yo("Tiro de Demora", {"baja": "velocidad2"}, "Lo frena."),
    _bala("Línea Perfecta", 100, {"crit": 1}, "Sin fallo posible."),
    _bala("Lluvia de Balas", 115, {}, "Llueven disparos."),
    _bala("Tiro Horizonte", 150, {}, "Su tiro definitivo.", prec=90, pp=5),
])


def _ve(nombre, pot, extra, desc, clase=S, anim="lanza", **kw):
    return _t(nombre, "veneno", clase, pot, extra, desc, anim=anim, **kw)


DOCQ = _nueva([
    _ve("Frasco Insalubre", 40, {"veneno": 30}, "Miasma en un frasco."),
    _fi("Manzana Dudosa", 55, {}, "Explota al momento.", tipo="fuego", clase=S, anim="lanza"),
    _yo("Medicina Casera", {"curar": 1}, "Recupera vida."),
    _ve("Estornudo Malo", 50, {}, "Esparce gérmenes."),
    _ve("Tos Contagiosa", 60, {"veneno": 30}, "Tose toxinas."),
    _yo("Polvo Irónico", {"confundir": 1}, "Marea al rival.", "veneno"),
    _yo("Jarabe de Sueño", {"dormir": 1}, "Da mucho sueño.", "veneno"),
    _yo("Trote Decaído", VEL, "Monta a Stronger."),
    _fi("Coz de Stronger", 70, {}, "Embestida torpe.", tipo="normal"),
    _yo("Tónico Flojo", {"baja": "ataque2"}, "Baja el ataque.", "veneno"),
    _yo("Ungüento Malo", {"baja": "defensa2"}, "Baja la defensa.", "veneno"),
    _ve("Fiebre Inducida", 75, {"quemar": 30}, "Sube la fiebre."),
    _ve("Vómito Tóxico", 85, {"veneno": 30}, "Sustancias nocivas."),
    _ve("Trampa Frascos", 90, {}, "Frascos que estallan."),
    _fi("Apple Lejana", 95, {}, "Manzana explosiva.", tipo="fuego", clase=S, anim="lanza"),
    _ve("Mezcla Asquerosa", 95, {"veneno": 50}, "Toxinas y miasmas."),
    _yo("Dosis Confusa", {"confundir": 1}, "Altera los sentidos.", "veneno"),
    _fi("Apoyo Stronger", 90, {"flinch": 30}, "El caballo derriba.", tipo="normal"),
    _yo("Brebaje Agotador", {"baja": "velocidad2"}, "Agota al rival.", "veneno"),
    _ve("Falsa Medicina", 120, {}, "Estalla en la cara."),
    _ve("Pandemia Doc Q", 140, {"veneno": 50}, "Una nube enorme.", prec=85, pp=5),
])

STRONGER = _corta([_t("Coz Cansada", "normal", F, 60, {}, "Una coz sin ganas.", anim="patada"),
                   _t("Embestida Coja", "normal", F, 75, {"flinch": 20}, "Carga como puede.", anim="carrera"),
                   _yo("Relincho Triste", {"baja": "ataque"}, "Da mucha pena.")])
JY_BRUTO = _corta([_t("Golpe Pesado", "lucha", F, 75, {}, "Con la porra.", anim="golpe"),
                   _t("Embiste", "normal", F, 70, {"flinch": 20}, "Carga de frente.", anim="carrera"),
                   _yo("Grito Amenazante", {"baja": "ataque"}, "Pone los pelos.")])
JY_ESPADA = _corta([_ac("Corte Veloz", 70, {}, "Un tajo rápido."),
                    _ac("Estocada Pirata", 75, {"crit": 1}, "Va al hueco.", anim="golpe"),
                    _ac("Tajo Creciente", 85, {}, "Un arco de filo.")])
JY_ARTILLERO = _corta([_bala("Pistoletazo", 65, {}, "Un tiro de pistola."),
                       _bala("Tiro Apuntado", 80, {"crit": 1}, "Apunta bien."),
                       _yo("Humo Cobertura", {"baja": "punteria"}, "Levanta polvo.")])
JY_GRUMETE = _corta([_ac("Tajo Torpe", 60, {}, "Con su cuchillo.", anim="golpe"),
                     _t("Botellazo", "normal", S, 65, {}, "Lanza una botella.", anim="lanza"),
                     _yo("Pedir Refuerzo", ATQ, "Se envalentona.")])
ESCARABAJO = _corta([_t("Cornada", "planta", F, 80, {"flinch": 20}, "Empuja con el cuerno.", anim="golpe"),
                     _t("Patas Afiladas", "acero", F, 70, {}, "Corta con las patas.", anim="corte"),
                     _yo("Caparazón Duro", DEF2, "Se encoge.")])
REPTIL = _corta([_t("Mordisco Selva", "sombra", F, 75, {"flinch": 20}, "Muerde fuerte.", anim="BITE"),
                 _t("Coletazo Verde", "normal", F, 80, {}, "Barre con la cola.", anim="patada"),
                 _t("Salto Salvaje", "normal", F, 85, {}, "Salta encima.", anim="golpe")])
SOUTHBIRD = _corta([_t("Picotazo Sur", "cielo", F, 65, {}, "Con su gran pico.", anim="PECK"),
                    _t("Aleteo Tropical", "cielo", S, 70, {}, "Viento de sus alas.", anim="GUST"),
                    _yo("Mirar al Sur", {"punteria": 1}, "Siempre sabe dónde.")])

# ---- Skypiea (nombres de las tablas de las láminas, acortados a 16 letras) ----
def _sk(filas, niveles=_nueva):
    """filas: (nombre, tipo, potencia, animación, descripción[, extra[, clase]])"""
    out = []
    for nombre, tipo, pot, anim, desc, *resto in filas:
        extra = resto[0] if resto else {}
        clase = resto[1] if len(resto) > 1 else E if not pot else F if tipo in ("lucha", "acero", "normal") else S
        out.append(_t(nombre, tipo, clase, pot, extra, desc, anim=anim))
    return niveles(out)


FL, MULTI, DOBLE, PRIO, CRIT = {"flinch": 20}, {"multi": 1}, {"doble": 1}, {"prio": 1}, {"crit": 1}
PUNT, PAR = {"baja": "punteria"}, {"paralizar": 20}

ENEL = _sk([
    ("Chispa Divina", "rayo", 40, "THUNDER_SHOCK", "Una chispa de dios."),
    ("Golpe del Bastón", "normal", 50, "BONE_CLUB", "Con su bastón de oro."),
    ("El Thor", "rayo", 60, "THUNDER", "Un rayo desde el cielo."),
    ("Sango", "rayo", 60, "CHARGE_BEAM", "Una esfera eléctrica."),
    ("Vari", "rayo", 65, "THUNDERBOLT", "Descarga a chorro.", PAR),
    ("Hino", "rayo", 70, "SPARK", "Un pájaro de rayo."),
    ("Kiten", "rayo", 70, "THUNDER_FANG", "Un lobo de rayo.", FL),
    ("Jambure", "rayo", 75, "DISCHARGE", "Un dragón de rayo."),
    ("Gloam Paddling", "rayo", 80, "THUNDER_PUNCH", "Tridente eléctrico."),
    ("Mamaragan", "rayo", 85, "THUNDER", "Lluvia de relámpagos.", {"paralizar": 30}),
    ("Raigo", "rayo", 95, "ZAP_CANNON", "Una esfera de tormenta."),
    ("Estaca de Oro", "acero", 85, "BONE_RUSH", "Clava el bastón."),
    ("Arco Voltaico", "rayo", 85, "SHOCK_WAVE", "Un arco que no falla."),
    ("Pilar Celeste", "rayo", 90, "THUNDERBOLT", "Columna de luz."),
    ("Danza del Trueno", "acero", 30, "DOUBLE_HIT", "Golpes en cadena.", MULTI),
    ("Red de Mantra", "rayo", 0, "THUNDER_WAVE", "Lo atrapa en chispas.", {"baja": "velocidad2"}),
    ("Reflejo Trueno", "rayo", 0, "AGILITY", "Se mueve como el rayo.", {"sube": "velocidad"}),
    ("Sentencia Dorada", "acero", 95, "IRON_HEAD", "El bastón cae.", CRIT),
    ("Tormenta Skypiea", "rayo", 110, "DISCHARGE", "Truenos sobre la isla."),
    ("Dios Relámpago", "rayo", 120, "VOLT_TACKLE", "Embiste hecho rayo."),
    ("Amaru", "rayo", 150, "ZAP_CANNON", "200 millones de voltios."),
])
_BOLA = [("Bola Sorpresa", 40, "Estalla de golpe.", FL, "p"), ("Bola Empujón", 45, "Empuja al rival.", {}, "p"),
         ("Bola Ceguera", 50, "La nube le ciega.", PUNT, "n"), ("Bola Torpeza", 50, "Enreda las piernas.", {"baja": "velocidad"}, "n"),
         ("Bola Engañosa", 60, "Estalla con retraso.", {}, "k"), ("Bola de Ruido", 60, "Truena y aturde.", FL, "o"),
         ("Bola de Rebote", 65, "Rebota en el rival.", {}, "p"), ("Bola Deslizante", 65, "Lo hace resbalar.", {}, "p"),
         ("Bola Reducción", 70, "Le quita agilidad.", {"baja": "velocidad"}, "n"),
         ("Bola Confusión", 70, "Gira y marea.", {"confunde": 30}, "r"), ("Impacto de Nube", 90, "Lleva un Impact Dial.", {}, "k"),
         ("Bola Distracción", 30, "Varias en cadena.", MULTI, "l"), ("Bola de Amarre", 75, "Lazos de nube.", {"baja": "velocidad"}, "n"),
         ("Bola Oscilación", 75, "Lo tambalea.", FL, "p"), ("Bola Eco Falso", 80, "Imita su silueta.", {}, "d"),
         ("Bola de Cambio", 80, "Le mueve de sitio.", {}, "p"), ("Bola de Peso", 85, "Pesa como plomo.", {}, "c"),
         ("Bola Reflejo", 30, "Muchos Satori.", MULTI, "l"), ("Bola Silencio", 90, "Apaga los ruidos.", {}, "n"),
         ("Anticipación", 95, "Lee el movimiento.", PRIO, "p"), ("Ordeal of Balls", 135, "Todas las bolas.", {}, "F")]
SATORI = _sk([(n, "haki" if i % 2 else "normal", pot, "lanza", d, x, S) for i, (n, pot, d, x, _) in enumerate(_BOLA)])
SHURA = _sk([
    ("Lanza del Cielo", "cielo", 40, "PECK", "Estocada desde arriba."),
    ("Hilo de Nube", "normal", 45, "STRING_SHOT", "Ata con hilos.", {"baja": "velocidad"}),
    ("Fuego del Dial", "fuego", 55, "FLAMETHROWER", "Dial de calor.", {"quemar": 10}),
    ("Mantra Esquiva", "normal", 0, "DOUBLE_TEAM", "Adivina el golpe.", {"sube": "evasion"}),
    ("Vuelo con Fuza", "cielo", 65, "FLY", "Cae montado en Fuza."),
    ("Red de Nube", "normal", 0, "SPIDER_WEB", "Red que inmoviliza.", {"baja": "velocidad2"}),
    ("Lanza Calcinante", "fuego", 75, "FIRE_PUNCH", "La lanza al rojo."),
    ("Garra de Fuza", "cielo", 75, "DRILL_PECK", "Fuza clava las garras."),
    ("Pilar de Nube", "cielo", 75, "TWISTER", "Lo lanza hacia arriba."),
    ("Lazo Ascendente", "normal", 80, "WRAP", "Lo ata y lo eleva."),
    ("Aliento de Fuza", "fuego", 85, "FIRE_BLAST", "Llamarada del ave."),
    ("Lluvia de Hilos", "normal", 25, "PIN_MISSILE", "Hilos por todas partes.", MULTI),
    ("Giro Celeste", "cielo", 85, "AERIAL_ACE", "Gira con la lanza."),
    ("Prisión de Nube", "cielo", 85, "MIST", "Lo encierra en nube.", PUNT, S),
    ("Estaca Ardiente", "fuego", 95, "FLAME_WHEEL", "Baja como una brasa.", {"quemar": 30}),
    ("Relevo Celestial", "cielo", 90, "WING_ATTACK", "Fuza sujeta, él remata.", CRIT),
    ("Nube Caliente", "fuego", 95, "FIRE_SPIN", "Torbellino de calor."),
    ("Ciclón de Fuza", "cielo", 100, "AIR_SLASH", "Las alas arrastran.", FL),
    ("Juicio del Cielo", "fuego", 110, "HEAT_WAVE", "Calor por los hilos."),
    ("Cadena de Calor", "fuego", 40, "DOUBLE_HIT", "Golpes al rojo.", MULTI),
    ("Ordeal Ardiente", "fuego", 140, "FLARE_BLITZ", "Fuza y Shura a la vez."),
])
_GED = [("Nube Enlodada", "normal", 40, {"baja": "velocidad"}, "Nube de pantano.", "n"),
        ("Propulsión Jet", "cielo", 0, {"sube": "velocidad"}, "Se impulsa con el Dial.", "v"),
        ("Puñetazo Jet", "lucha", 60, {}, "Puño con Dial Jet.", "g"),
        ("Mantra Presencia", "normal", 0, {"punteria": 1}, "Sabe dónde está.", "d"),
        ("Lodo Celeste", "normal", 55, {"baja": "velocidad"}, "Suelo pegajoso.", "n"),
        ("Salto Jet", "cielo", 65, {}, "Salta con el Dial.", "z"),
        ("Caída de Nubes", "cielo", 70, {}, "Nubes muy pesadas.", "c"),
        ("Humedad Densa", "normal", 0, {"baja": "velocidad2"}, "Nube viscosa.", "n"),
        ("Ráfaga Jet", "lucha", 25, MULTI, "Golpes a chorro.", "m"),
        ("Onda Pantanosa", "normal", 75, {}, "Ola de nube lodosa.", "o"),
        ("Columna de Nube", "cielo", 80, {}, "Golpea desde abajo.", "c"),
        ("Pantano Aéreo", "normal", 0, {"baja": "punteria"}, "Lo atrapa en el aire.", "n"),
        ("Impulso Inverso", "cielo", 75, FL, "Un estallido lo aleja.", "k"),
        ("Juicio Pantano", "normal", 85, {}, "El suelo lo hunde.", "n"),
        ("Lluvia Enlodada", "normal", 30, MULTI, "Llueve barro de nube.", "l"),
        ("Espejismo Mantra", "normal", 85, PRIO, "Contraataca al vuelo.", "d"),
        ("Lanza Nube Jet", "cielo", 95, CRIT, "Nube en punta.", "p"),
        ("Presión Celeste", "cielo", 100, {}, "Las nubes aplastan.", "c"),
        ("Torbellino Lodo", "normal", 105, {}, "Un vórtice.", "r"),
        ("Castigo Skypiea", "cielo", 120, {}, "Baja con el Dial Jet.", "z"),
        ("Ordalía Pantano", "cielo", 140, {}, "Un mar de nubes.", "F")]
GEDATSU = _sk([(n, t, pot, "golpe", d, x) for n, t, pot, x, d, _ in _GED])
_OHM = [("Corte de Hierro", "acero", 45, {}, "Con la Eisen Dial.", "t"),
        ("Nube Ferrosa", "acero", 50, {}, "Nube dura como hierro.", "n"),
        ("Cerca de Hierro", "acero", 0, {"sube": "defensa"}, "El Ordeal de Hierro.", "s"),
        ("Lanza de Nube", "acero", 60, {}, "Una lanza de nube.", "p"),
        ("Mantra", "normal", 0, {"punteria": 1}, "Oye su intención.", "d"),
        ("Muro Flexible", "acero", 0, {"sube": "defensa2"}, "Un muro que cede.", "s"),
        ("Látigo de Hierro", "acero", 70, FL, "La hoja serpentea.", "w"),
        ("Columnas Hierro", "acero", 75, {}, "Brotan del suelo.", "c"),
        ("Hoja de Nube", "acero", 80, CRIT, "Una hoja que se alarga.", "t"),
        ("Lazo de Hierro", "acero", 75, {"baja": "velocidad"}, "Lo ata.", "n"),
        ("Tormenta Hierro", "acero", 30, MULTI, "Hojas por todos lados.", "r"),
        ("Paso Silencioso", "sombra", 0, {"sube": "evasion"}, "Ni se le oye.", "v"),
        ("Red de Hierro", "acero", 0, {"baja": "velocidad2"}, "Una red de púas.", "n"),
        ("Afilado Eisen", "acero", 0, {"sube": "ataque2"}, "Afila la Eisen Dial.", "u"),
        ("Ataque con Holy", "lucha", 95, {}, "Holy entra con él.", "e"),
        ("Llave de Hierro", "lucha", 90, {}, "Lo inmoviliza.", "g"),
        ("Nube Pesada", "acero", 95, {}, "Un tajo que pesa.", "c"),
        ("Domo de Hierro", "acero", 0, {"sube": "defensa2"}, "Se cierra en una cúpula.", "s"),
        ("Puerta Ordeal", "acero", 110, {}, "Puertas que aplastan.", "c"),
        ("Juicio de Hierro", "acero", 120, CRIT, "Sentencia afilada.", "x"),
        ("Ejecución Hierro", "acero", 140, {}, "El Ordeal definitivo.", "F")]
OHM = _sk([(n, t, pot, "corte", d, x) for n, t, pot, x, d, _ in _OHM])
WYPER = _sk([
    ("Golpe Shandiano", "lucha", 45, "KARATE_CHOP", "Cuerpo a cuerpo."),
    ("Lanzar Lanza", "acero", 50, "POISON_STING", "La arroja."),
    ("Patada de Ala", "lucha", 55, "DOUBLE_KICK", "Patada con impulso."),
    ("Corte Espiral", "acero", 60, "FURY_CUTTER", "Gira cortando."),
    ("Bazuca Ardiente", "fuego", 70, "FIRE_BLAST", "La Burn Bazooka.", {"quemar": 20}),
    ("Impacto Rechazo", "lucha", 85, "FOCUS_PUNCH", "El Reject Dial."),
    ("Patín del Cielo", "cielo", 70, "QUICK_ATTACK", "Con los Skate Dials.", PRIO),
    ("Tajo Descendente", "acero", 75, "SLASH", "Corta de arriba abajo."),
    ("Ráfaga Tribal", "lucha", 25, "ARM_THRUST", "Golpes seguidos.", MULTI),
    ("Explosión Dial", "lucha", 80, "DYNAMIC_PUNCH", "Estalla muy cerca."),
    ("Estocada Árbol", "acero", 80, "HORN_ATTACK", "Lanza hasta el fondo.", CRIT),
    ("Salto del Cielo", "cielo", 85, "BOUNCE", "Salta y cae encima."),
    ("Rueda Rechazo", "lucha", 90, "ROLLING_KICK", "Gira con el Dial."),
    ("Desliz Ígneo", "fuego", 90, "FLAME_WHEEL", "Patina entre llamas."),
    ("Martillo Tribal", "lucha", 90, "HAMMER_ARM", "Golpe de martillo."),
    ("Lluvia Esquirlas", "acero", 35, "PIN_MISSILE", "Metralla.", MULTI),
    ("Bazuca Continua", "fuego", 100, "FLAMETHROWER", "No deja de disparar."),
    ("Rechazo Aéreo", "lucha", 105, "SKY_UPPERCUT", "Caza al que vuela."),
    ("Ciclón Skypiea", "cielo", 100, "AIR_SLASH", "Un vendaval.", FL),
    ("Embate Guerrero", "lucha", 120, "CLOSE_COMBAT", "Carga total."),
    ("Rechazo Total", "lucha", 150, "FOCUS_BLAST", "Todo el Reject Dial."),
])
GANFALL = _sk([
    ("Estocada Celeste", "acero", 45, "HORN_ATTACK", "Un lanzazo preciso."),
    ("Guardia Celeste", "acero", 0, "IRON_DEFENSE", "Se cubre.", {"sube": "defensa"}),
    ("Llamada a Pierre", "cielo", 55, "AERIAL_ACE", "Pierre baja en picado."),
    ("Arremetida Alada", "cielo", 65, "WING_ATTACK", "Carga a caballo alado."),
    ("Impacto del Dial", "lucha", 75, "FOCUS_PUNCH", "Una onda de impacto."),
    ("Aguja de Nube", "cielo", 70, "PECK", "Cae de un salto."),
    ("Muro de Skypiea", "acero", 0, "PROTECT", "Su armadura aguanta.", {"sube": "defensa2"}),
    ("Descenso Justo", "cielo", 80, "FLY", "Con la lanza delante."),
    ("Corte Corriente", "cielo", 75, "AIR_CUTTER", "Barre con viento.", CRIT),
    ("Lanza Perforante", "acero", 85, "DRILL_PECK", "Atraviesa la guardia.", CRIT),
    ("Refugio Pierre", "normal", 0, "DOUBLE_TEAM", "Pierre distrae.", {"sube": "evasion"}),
    ("Vuelo Explorador", "cielo", 0, "TAILWIND", "Gana ventaja.", {"sube": "velocidad"}),
    ("Choque Atronador", "lucha", 90, "TAKE_DOWN", "El caballo embiste."),
    ("Dial Repulsión", "normal", 85, "WHIRLWIND", "Empuja al enemigo.", FL, S),
    ("Lanza Tormenta", "cielo", 95, "GUST", "Envuelta en viento."),
    ("Guardia Firme", "acero", 0, "DETECT", "Defensa total.", {"sube": "defensa2"}),
    ("Descarga Impacto", "lucha", 110, "FOCUS_BLAST", "Devuelve el golpe."),
    ("Lluvia de Lanzas", "acero", 30, "SPIKE_CANNON", "Estocadas sin fin.", MULTI),
    ("Ciclón Celeste", "cielo", 100, "AIR_SLASH", "Un vórtice de lanza."),
    ("Carga Guardián", "cielo", 120, "BRAVE_BIRD", "Cielo y tierra a la vez."),
    ("Justicia Skypiea", "acero", 140, "GIGA_IMPACT", "Lanza, Pierre y Dial."),
])
KAMAKIRI = _sk([
    ("Corte Veloz", "acero", 45, "CUT", "Tajo rápido."),
    ("Desliz Aéreo", "cielo", 55, "QUICK_ATTACK", "Corta al pasar.", PRIO),
    ("Estocada Shandia", "acero", 60, "HORN_ATTACK", "Larga y recta."),
    ("Tajo Ascendente", "acero", 65, "SLASH", "Lo levanta."),
    ("Llama Burn Blade", "fuego", 70, "FIRE_PUNCH", "La hoja en llamas.", {"quemar": 10}),
    ("Carrera Rayo", "acero", 30, "FURY_CUTTER", "Zigzag de cortes.", DOBLE),
    ("Corte Giratorio", "acero", 70, "METAL_CLAW", "Gira cortando."),
    ("Ala Cortante", "cielo", 75, "AERIAL_ACE", "Salta y corta."),
    ("Patín de Choque", "lucha", 75, "TAKE_DOWN", "Derriba al rival."),
    ("Corte en Cruz", "acero", 40, "X_SCISSOR", "Dos tajos en X.", DOBLE),
    ("Lluvia de Cortes", "acero", 25, "FURY_SWIPES", "Muchos tajos.", MULTI),
    ("Llama en Carrera", "fuego", 85, "FLAME_WHEEL", "Deja una estela."),
    ("Corte con Rebote", "acero", 85, "NIGHT_SLASH", "Salta y remata.", CRIT),
    ("Espiral Ardiente", "fuego", 90, "FIRE_SPIN", "Sube girando."),
    ("Corte de Viento", "cielo", 90, "AIR_CUTTER", "Una ráfaga que corta."),
    ("Patín Circular", "cielo", 95, "AGILITY", "Lo rodea y corta.", FL),
    ("Corte en Picada", "acero", 100, "IRON_TAIL", "Baja a toda velocidad."),
    ("Tormenta Espadas", "acero", 35, "METAL_CLAW", "No para de cortar.", MULTI),
    ("Anillo Ardiente", "fuego", 105, "HEAT_WAVE", "Un círculo de fuego."),
    ("Persecución", "acero", 110, "NIGHT_SLASH", "No se escapa.", PRIO),
    ("Ráfaga Burn", "fuego", 140, "FLARE_BLITZ", "Su máxima técnica."),
])
BRAHAM = _sk([
    ("Disparo Centella", "rayo", 40, "THUNDER_SHOCK", "Un tiro de luz."),
    ("Paso Relámpago", "normal", 45, "QUICK_ATTACK", "Se adelanta.", PRIO),
    ("Ráfaga Gemela", "normal", 30, "SWIFT", "Las dos pistolas.", DOBLE),
    ("Evasión Fugaz", "normal", 0, "DOUBLE_TEAM", "Se esfuma en luz.", {"sube": "evasion"}),
    ("Corte de Luz", "rayo", 65, "SIGNAL_BEAM", "Un haz que corta."),
    ("Patinaje Aéreo", "normal", 0, "AGILITY", "Patina por el aire.", {"sube": "velocidad2"}),
    ("Carga de Flash", "rayo", 70, "CHARGE_BEAM", "Disparo cargado."),
    ("Rebote Luminoso", "rayo", 75, "MIRROR_SHOT", "La luz rebota."),
    ("Círculo de Luz", "normal", 0, "FLASH", "Deslumbra.", PUNT),
    ("Cruce Destellos", "rayo", 40, "SHOCK_WAVE", "Dos haces cruzados.", DOBLE),
    ("Espejismo de Luz", "normal", 0, "DOUBLE_TEAM", "Muchas siluetas.", {"sube": "evasion"}),
    ("Salto Celeste", "cielo", 80, "BOUNCE", "Cae disparando."),
    ("Tiro Conmoción", "normal", 85, "SWIFT", "Aturde.", {"flinch": 30}, S),
    ("Arco Fulgente", "rayo", 90, "FLASH_CANNON", "Un arco cegador."),
    ("Carrera Trueno", "rayo", 95, "SPARK", "Embiste con chispas.", PAR),
    ("Tormenta Flashes", "rayo", 30, "SHOCK_WAVE", "Destellos sin fin.", MULTI),
    ("Reflejo Rayo", "rayo", 100, "THUNDERBOLT", "Dispara al instante.", PRIO),
    ("Danza de Patines", "normal", 40, "SWIFT", "Dispara patinando.", MULTI, S),
    ("Tiro Perforante", "rayo", 110, "ZAP_CANNON", "No lo para nada."),
    ("Estallido Flash", "normal", 120, "HYPER_BEAM", "Todo de una vez.", {}, S),
    ("Luz del Cielo", "rayo", 140, "THUNDER", "Su luz definitiva."),
])
_GEN = [("Disparo de Nube", "normal", 45, {}, "Nube comprimida.", "p"),
        ("Cañonazo Pesado", "normal", 60, FL, "Empuja al rival.", "p"),
        ("Estallido Nube", "cielo", 65, {}, "Explota en área.", "k"),
        ("Cortina Aérea", "cielo", 0, {"sube": "defensa"}, "Muralla de nube.", "s"),
        ("Empuje Skypiea", "cielo", 70, {}, "Onda que derriba.", "o"),
        ("Nube de Encierro", "normal", 0, {"baja": "velocidad2"}, "Lo envuelve.", "n"),
        ("Carga Colosal", "lucha", 75, {}, "Con el hombro.", "e"),
        ("Cúpula de Guerra", "cielo", 0, {"sube": "defensa2"}, "Un domo de nube.", "s"),
        ("Disperso de Nube", "normal", 30, MULTI, "Muchos disparos.", "l"),
        ("Trueno Nebuloso", "rayo", 80, PAR, "Nube que truena.", "k"),
        ("Muro Resistente", "lucha", 0, {"sube": "defensa2"}, "Aguanta lo que venga.", "u"),
        ("Cañón Giratorio", "cielo", 85, {}, "Barre girando.", "r"),
        ("Ancla de Nube", "normal", 75, {"baja": "velocidad"}, "Lo clava al suelo.", "p"),
        ("Cañón de Presión", "fuego", 90, FL, "Puede aturdir.", "p"),
        ("Cobertura", "normal", 0, {"sube": "evasion"}, "Se oculta en nube.", "v"),
        ("Carga Continua", "normal", 35, MULTI, "No deja de disparar.", "l"),
        ("Marejada Celeste", "cielo", 100, {}, "Una oleada de nubes.", "o"),
        ("Fuerza Shandian", "lucha", 110, {}, "Todo su peso.", "g"),
        ("Baluarte Nube", "cielo", 0, {"sube": "defensa2"}, "Una gran barrera.", "s"),
        ("Cañón del Cielo", "fuego", 120, {}, "El disparo máximo.", "p"),
        ("Juicio de Nubes", "fuego", 140, {}, "Sacude el campo.", "F")]
GENBO = _sk([(n, t, pot, "lanza", d, x) for n, t, pot, x, d, _ in _GEN])
_RAK = [("Disparo Certero", "normal", 40, {}, "Un tiro preciso.", "p"),
        ("Salto Alado", "cielo", 45, PRIO, "Salta y dispara.", "z"),
        ("Dial de Viento", "cielo", 55, {}, "Una ráfaga.", "r"),
        ("Apoyo del Cielo", "normal", 50, PUNT, "Disparo que distrae.", "d"),
        ("Dial de Sonido", "normal", 60, FL, "Una onda que aturde.", "o"),
        ("Paso Fugaz", "normal", 0, {"sube": "evasion"}, "Deja una estela.", "v"),
        ("Marca del Tronco", "normal", 0, {"punteria": 1}, "Señala al rival.", "d"),
        ("Dial de Calor", "fuego", 70, {"quemar": 30}, "Quema.", "k"),
        ("Apoyo Curativo", "normal", 0, {"curar": 1}, "Un Dial que cura.", "u"),
        ("Lluvia Precisión", "normal", 25, MULTI, "Tiros sin respiro.", "l"),
        ("Dial de Rebote", "normal", 75, {}, "Tiro que se desvía.", "w"),
        ("Giro Alado", "cielo", 75, {}, "Dispara girando.", "r"),
        ("Dial de Nube", "cielo", 0, {"confundir": 1}, "Se oculta.", "n"),
        ("Vigía Skypiea", "normal", 0, {"punteria": 1}, "Agudiza la vista.", "u"),
        ("Dial de Rechazo", "lucha", 85, FL, "Abre distancia.", "o"),
        ("Tiro de Anclaje", "normal", 80, {"baja": "velocidad"}, "Lo entorpece.", "p"),
        ("Ascenso Trueno", "rayo", 95, PAR, "Electricidad del cielo.", "c"),
        ("Ráfaga Celeste", "cielo", 30, MULTI, "Dispara saltando.", "l"),
        ("Dial de Impacto", "lucha", 110, {}, "Rompe la guardia.", "k"),
        ("Sincronía Tribal", "normal", 115, {}, "Ataque a dúo.", "p"),
        ("Llamada Celeste", "cielo", 135, {}, "Su disparo final.", "F")]
RAKI = _sk([(n, t, pot, "lanza", d, x) for n, t, pot, x, d, _ in _RAK])
KALGARA = _sk([
    ("Estocada Shandia", "acero", 45, "HORN_ATTACK", "Lanzazo de guerrero."),
    ("Golpe de Cadena", "acero", 55, "IRON_TAIL", "Con la bola de hierro."),
    ("Barrera Tribal", "lucha", 0, "HARDEN", "Planta los pies.", {"sube": "defensa"}),
    ("Barrido Arbóreo", "acero", 65, "SLASH", "Un barrido enorme."),
    ("Lanzamiento", "acero", 70, "POISON_STING", "Arroja la lanza."),
    ("Cadenas", "acero", 0, "WRAP", "Lo sujeta.", {"baja": "velocidad2"}),
    ("Embate Gigante", "lucha", 75, "BODY_SLAM", "Todo su cuerpo."),
    ("Rugido de Guerra", "lucha", 0, "ROAR", "Impone respeto.", {"baja": "ataque2"}),
    ("Trampa Forestal", "planta", 70, "VINE_WHIP", "Usa la selva."),
    ("Rechazo Asalto", "lucha", 80, "REVENGE", "Devuelve el golpe."),
    ("Impacto Celeste", "cielo", 85, "SKY_UPPERCUT", "Hacia las nubes."),
    ("Vínculo Shandian", "normal", 0, "BULK_UP", "Piensa en los suyos.", {"sube": "ataque2"}),
    ("Furia Sostenida", "lucha", 90, "THRASH", "No se detiene."),
    ("Lluvia de Lanzas", "acero", 30, "SPIKE_CANNON", "Una tras otra.", MULTI),
    ("Rueda de Cadena", "acero", 95, "GYRO_BALL", "Gira la bola."),
    ("Muro Ancestral", "lucha", 0, "IRON_DEFENSE", "Como sus mayores.", {"sube": "defensa2"}),
    ("Persecución", "lucha", 100, "DOUBLE_EDGE", "No deja huir."),
    ("Dominio Terreno", "tierra", 100, "EARTH_POWER", "La isla es suya."),
    ("Ataque Cruzado", "acero", 50, "X_SCISSOR", "Lanza y cadena.", DOBLE),
    ("Castigo Guerrero", "lucha", 120, "CLOSE_COMBAT", "Sin piedad."),
    ("Voluntad Skypiea", "acero", 145, "GIGA_IMPACT", "Su orgullo entero."),
])
NOLAND = _sk([
    ("Golpe Explorador", "acero", 45, "CUT", "Tajo firme."),
    ("Carga Pionera", "lucha", 55, "TAKE_DOWN", "Embiste con decisión."),
    ("Tajo de Sondeo", "acero", 60, "SLASH", "Mide la guardia."),
    ("Bloqueo Resuelto", "normal", 0, "HARDEN", "Postura firme.", {"sube": "defensa"}),
    ("Corte de Ruinas", "acero", 70, "METAL_CLAW", "De arriba abajo."),
    ("Aguante Viajero", "normal", 0, "RECOVER", "Recupera fuerzas.", {"curar": 1}),
    ("Lanzar Equipo", "normal", 60, "VINE_WHIP", "Un garfio con cuerda.", {"baja": "velocidad"}),
    ("Mapa del Terreno", "normal", 0, "FORESIGHT", "Estudia el lugar.", {"punteria": 1}),
    ("Rugido Audaz", "lucha", 0, "BULK_UP", "Se da ánimos.", {"sube": "defensa2"}),
    ("Estocada de Ruta", "acero", 80, "HORN_ATTACK", "Perfora la defensa.", CRIT),
    ("Golpe Gran Viaje", "acero", 85, "NIGHT_SLASH", "Un arco amplio."),
    ("Usar el Entorno", "tierra", 85, "ROCK_THROW", "Con lo que haya.", {}, F),
    ("Cresta Viajera", "lucha", 90, "SKY_UPPERCUT", "Golpe ascendente."),
    ("Acometida", "acero", 45, "DOUBLE_HIT", "Dos tajos seguidos.", DOBLE),
    ("Corte Celestial", "cielo", 95, "AIR_SLASH", "El viento de la isla."),
    ("Vigía del Cielo", "normal", 0, "FORESIGHT", "Halla el punto débil.", {"baja": "defensa2"}),
    ("Embate de Nubes", "lucha", 100, "BOUNCE", "Salta y corta."),
    ("Determinación", "lucha", 0, "SWORDS_DANCE", "Voluntad de hierro.", {"sube": "ataque2"}),
    ("Ruta Inexplorada", "sombra", 100, "FAINT_ATTACK", "Ataca por el flanco.", {}, F),
    ("Conquista", "acero", 120, "IRON_HEAD", "Corte de explorador.", CRIT),
    ("Espada Leyenda", "acero", 145, "GIGA_IMPACT", "Toda una vida."),
])
YAMA = _sk([
    ("Embate del Juez", "lucha", 50, "POUND", "Un golpe de juez."),
    ("Aplaste Celeste", "lucha", 60, "BODY_SLAM", "Se tira encima.", FL),
    ("Rodada de Nube", "normal", 30, "ROLLOUT", "Rueda como una bola.", MULTI),
    ("Corte de Dial", "acero", 60, "AIR_CUTTER", "Un corte a distancia.", {}, S),
    ("Cuerpo de Trueno", "normal", 75, "TAKE_DOWN", "Embestida pesada."),
    ("Lluvia de Hachas", "acero", 25, "FURY_CUTTER", "Hachazos seguidos.", MULTI),
    ("Nube Densa", "cielo", 70, "MIST", "Aturde.", {"flinch": 30}),
    ("Presión Enforcer", "normal", 0, "SCARY_FACE", "Impone.", {"baja": "velocidad2"}),
    ("Giro de Juicio", "lucha", 80, "ROLLING_KICK", "Gira golpeando."),
    ("Dial Pesado", "lucha", 85, "HAMMER_ARM", "Un golpe de peso."),
    ("Rodada Torrente", "normal", 85, "ROLLOUT", "Barre el campo."),
    ("Corte Media Luna", "acero", 90, "SLASH", "Un corte amplio."),
    ("Derribo del Juez", "lucha", 90, "SEISMIC_TOSS", "Lo lanza y cae."),
    ("Tornado de Dial", "cielo", 90, "TWISTER", "Lo zarandea.", FL),
    ("Alud de Nube", "cielo", 95, "BLIZZARD", "Avanza arrasando."),
    ("Gran Sentencia", "lucha", 105, "DYNAMIC_PUNCH", "Golpe concentrado."),
    ("Rueda Divina", "normal", 100, "ROLLOUT", "Rueda sin parar."),
    ("Corte Balanza", "acero", 55, "X_SCISSOR", "Dos cortes medidos.", DOBLE),
    ("Cárcel de Nube", "cielo", 0, "SPIDER_WEB", "Lo encierra.", {"baja": "velocidad2"}),
    ("Ciclón Enforcer", "lucha", 120, "CLOSE_COMBAT", "Combinación total."),
    ("Juicio Skypiea", "lucha", 145, "GIGA_IMPACT", "La balanza cae."),
])
HOTORI = _sk([
    ("Impacto Rechazo", "lucha", 75, "FOCUS_PUNCH", "Con un Impact Dial."),
    ("Llama", "fuego", 60, "FLAMETHROWER", "Dial de llama.", {"quemar": 10}),
    ("Soplo Turbulento", "cielo", 60, "GUST", "Una ráfaga."),
    ("Almacenaje Dial", "normal", 0, "CHARGE", "Guarda energía.", {"sube": "ataque2"}),
    ("Contraimpacto", "lucha", 90, "REVENGE", "Lo devuelve."),
    ("Anillo Ígneo", "fuego", 85, "FIRE_SPIN", "Un aro de fuego."),
    ("Dúo Gemelo", "normal", 110, "DOUBLE_HIT", "Con Kotori.", {}, S),
], _corta)
KOTORI = _sk([
    ("Impacto Aéreo", "cielo", 65, "AERIAL_ACE", "Presión hacia arriba."),
    ("Llamarada Curva", "fuego", 65, "EMBER", "Llama en arco."),
    ("Soplo Rebotante", "cielo", 55, "GUST", "Ráfaga dispersa.", PUNT),
    ("Compresión Dial", "normal", 0, "CHARGE", "Comprime aire.", {"sube": "ataque2"}),
    ("Descarga Impacto", "lucha", 90, "FOCUS_BLAST", "Estallido frontal."),
    ("Viento Abrasador", "fuego", 85, "HEAT_WAVE", "Aire y fuego."),
    ("Sincronía Aérea", "cielo", 110, "AIR_SLASH", "Con Hotori."),
], _corta)
NOLA = _sk([("Enrosque Colosal", "normal", 75, "WRAP", "Aplasta enroscada."),
            ("Barrido de Cola", "normal", 80, "IRON_TAIL", "Barre el terreno.", FL),
            ("Mordida Leviatán", "sombra", 90, "CRUNCH", "Fauces enormes.", {}, F)], _corta)
FUZA = _sk([("Aliento Ígneo", "fuego", 80, "FLAMETHROWER", "Un torrente de fuego.", {"quemar": 10}),
            ("Picado Ardiente", "fuego", 90, "FLARE_BLITZ", "Cae envuelta en fuego."),
            ("Ala Ardiente", "cielo", 70, "HEAT_WAVE", "Una ola de calor.")], _corta)
HOLY = _sk([("Mordida Sagrada", "normal", 75, "BITE", "Muerde con fuerza.", FL),
            ("Puñetazo Canino", "lucha", 70, "MACH_PUNCH", "La pata como un puño."),
            ("Adiestramiento", "lucha", 0, "BULK_UP", "Se concentra.", {"sube": "ataque"})], _corta)
SU = _sk([("Esquiva Juguete", "normal", 0, "DOUBLE_TEAM", "Se ríe y esquiva.", {"sube": "evasion"}),
          ("Bola de Nube", "cielo", 50, "MIST", "Estorba.", PUNT),
          ("Juego de Nubes", "normal", 55, "QUICK_ATTACK", "Reaparece detrás.", PRIO)], _corta)
TIB_CIELO = _sk([("Mordida Aérea", "sombra", 75, "BITE", "Muerde al vuelo.", FL, F),
                 ("Impulso de Nube", "cielo", 65, "QUICK_ATTACK", "Sale disparado.", PRIO),
                 ("Aleta Cortante", "acero", 70, "SLASH", "Corta con la aleta.")], _corta)
PEZ_CIELO = _sk([("Salto Celeste", "cielo", 60, "BOUNCE", "Salta de la nube."),
                 ("Aletazo Viento", "cielo", 60, "GUST", "Levanta viento."),
                 ("Chapoteo de Nube", "mar", 55, "WATER_PULSE", "Salpica nube.", PUNT)], _corta)
CAMARON = _sk([("Embestida Rápida", "normal", 70, "QUICK_ATTACK", "Carga a toda prisa.", PRIO),
               ("Pinzas", "mar", 85, "CRABHAMMER", "Aprieta y aplasta.", CRIT),
               ("Salto Acuático", "mar", 90, "DIVE", "Cae con fuerza.")], _corta)
PIERRE = _sk([("Ráfaga Alada", "cielo", 60, "GUST", "Viento de sus alas."),
              ("Carga Celeste", "cielo", 75, "AERIAL_ACE", "En línea recta."),
              ("Apoyo Mensajero", "normal", 0, "TAILWIND", "Viento a favor.", {"sube": "velocidad"})], _corta)
EJECUTOR = _sk([("Lanzar Lanza", "acero", 65, "HORN_ATTACK", "Arroja la lanza."),
                ("Golpe de Dial", "lucha", 70, "FOCUS_PUNCH", "Un Impact Dial.", FL),
                ("Orden Divina", "normal", 0, "HARDEN", "Cierran filas.", {"sube": "defensa"})], _corta)
GUERRERO = _sk([("Estocada Tribal", "acero", 65, "HORN_ATTACK", "Lanzazo."),
                ("Tiro de Piedra", "tierra", 65, "ROCK_THROW", "Con su honda.", {}, F),
                ("Grito de Guerra", "lucha", 0, "BULK_UP", "Se envalentona.", {"sube": "ataque"})], _corta)

# ---- Bastión Cormorán (nombres de las tablas de las láminas, acortados a 16 letras) ----
JONATHAN = _sk([
    ("Convocar Guardia", "normal", 55, "DOUBLE_TEAM", "Sus marinos embisten.", {}, F),
    ("Ojo Preciso", "normal", 0, "FORESIGHT", "Lee la formación rival.", {"punteria": 1}),
    ("Línea de Fuego", "acero", 0, "HARDEN", "Ordena una fila firme.", {"sube": "defensa"}),
    ("Formación Cuña", "lucha", 0, "BULK_UP", "Avanzan en cuña.", {"sube": "ataque"}),
    ("Defensa Cerrada", "acero", 0, "IRON_DEFENSE", "Cierra el frente.", {"sube": "defensa2"}),
    ("Falsa Retirada", "sombra", 0, "SAND_ATTACK", "Retrocede y confunde.", {"baja": "punteria"}),
    ("Dominar Terreno", "tierra", 0, "DOUBLE_TEAM", "Usa el relieve.", {"sube": "evasion"}),
    ("Reforzar Flanco", "normal", 70, "DOUBLE_HIT", "Llegan por un lado.", {}, F),
    ("Ataque Conjunto", "lucha", 80, "BRICK_BREAK", "Todos a la vez."),
    ("Red Contención", "normal", 0, "STRING_SHOT", "Corta la huida.", {"baja": "velocidad2"}),
    ("Gran Rodeo", "normal", 80, "AERIAL_ACE", "Rodea al rival.", {}, F),
    ("Tambores", "normal", 0, "SWORDS_DANCE", "Sube el ánimo.", {"sube": "ataque"}),
    ("Vigía Avanzado", "cielo", 0, "FORESIGHT", "Nada se le escapa.", {"punteria": 1}),
    ("Despliegue Navío", "fuego", 90, "EGG_BOMB", "Un barco dispara.", {}, S),
    ("Baluarte Puerto", "acero", 0, "BARRIER", "Levanta un parapeto.", {"sube": "defensa2"}),
    ("Cambio de Filas", "normal", 0, "AGILITY", "Reorganiza sin pausa.", {"sube": "velocidad"}),
    ("Plan de Desgaste", "sombra", 75, "PURSUIT", "Presiona sin descanso.", {"baja": "defensa"}, F),
    ("Control del Mar", "mar", 95, "SURF", "La marea, de su lado."),
    ("Disciplina G-8", "acero", 0, "IRON_DEFENSE", "Orden ante todo.", {"sube": "especial"}),
    ("Refuerzos", "normal", 100, "FURY_SWIPES", "Llega otro pelotón.", {}, F),
    ("Estrategia Total", "haki", 130, "GIGA_IMPACT", "El plan completo.", {}, F),
])
DRAKE = _sk([
    ("Tajo de Cadete", "acero", 45, "SLASH", "Un corte de academia."),
    ("Paso de Guardia", "normal", 0, "HARDEN", "Se cubre al avanzar.", {"sube": "defensa"}),
    ("Estocada Oficial", "acero", 55, "HORN_ATTACK", "Estocada de manual."),
    ("Instrucción", "acero", 60, "CUT", "Corta como enseña."),
    ("Orden: Formación", "normal", 0, "BULK_UP", "Cuadra la fila.", {"sube": "ataque"}),
    ("Guardia Cerrada", "acero", 0, "IRON_DEFENSE", "No cede ni un paso.", {"sube": "defensa2"}),
    ("Rompelíneas", "lucha", 75, "BRICK_BREAK", "Abre brecha."),
    ("Impulso Oficial", "normal", 0, "AGILITY", "Toma la iniciativa.", {"sube": "velocidad"}),
    ("Carga Conjunta", "lucha", 80, "DOUBLE_HIT", "Carga con los suyos."),
    ("Temple de Acero", "acero", 0, "HARDEN", "Templa los nervios.", {"sube": "especial"}),
    ("Tajo Cobertura", "acero", 75, "SLASH", "Corta y se cubre.", {"sube": "defensa"}),
    ("Presión Avance", "lucha", 85, "ARM_THRUST", "Empuja sin parar."),
    ("Corte de Desarme", "acero", 70, "METAL_CLAW", "Golpea el arma.", {"baja": "ataque"}),
    ("Avance General", "normal", 85, "TAKE_DOWN", "Todos adelante."),
    ("Ráfaga de Filo", "acero", 35, "FURY_CUTTER", "Tajos en ráfaga.", {"multi": 1}),
    ("Fortaleza G-8", "acero", 0, "BARRIER", "Se planta como un muro.", {"sube": "defensa2"}),
    ("Corte Implacable", "acero", 95, "NIGHT_SLASH", "Sin segunda vuelta.", {"crit": 1}),
    ("Llamar Guardia", "normal", 90, "DOUBLE_TEAM", "La guardia responde.", {}, F),
    ("Cerco Total", "sombra", 90, "PURSUIT", "Cierra la salida.", {"baja": "velocidad"}, F),
    ("Asalto Táctico", "lucha", 105, "CROSS_CHOP", "Golpe bien medido."),
    ("Juicio Capitán", "haki", 125, "X_SCISSOR", "El último tajo.", {}, F),
])
SHEPHERD = _sk([
    ("Inspección", "normal", 0, "FORESIGHT", "Mira con lupa.", {"punteria": 1}),
    ("Revisar Equipo", "normal", 0, "HARDEN", "Nada fuera de sitio.", {"sube": "defensa"}),
    ("Amonestación", "sombra", 50, "DOUBLE_SLAP", "Una falta grave."),
    ("Postura Firme", "acero", 0, "IRON_DEFENSE", "Se cuadra.", {"sube": "defensa2"}),
    ("Orden: Atención", "normal", 0, "GROWL", "El rival se distrae.", {"baja": "ataque"}),
    ("Evasión Táctica", "normal", 0, "DOUBLE_TEAM", "Se hace a un lado.", {"sube": "evasion"}),
    ("Tajo Oficial", "acero", 70, "SLASH", "Según reglamento."),
    ("Tiro de Aviso", "fuego", 70, "EMBER", "Al aire... casi.", {}, S),
    ("Sello Inspector", "sombra", 75, "KNOCK_OFF", "¡Rechazado!", {}, F),
    ("Estandarte Naval", "normal", 0, "SWORDS_DANCE", "Alza la bandera.", {"sube": "ataque"}),
    ("Nota Minuciosa", "normal", 0, "FORESIGHT", "Apunta cada detalle.", {"punteria": 1}),
    ("Informe Urgente", "cielo", 75, "AIR_CUTTER", "Papeles volando."),
    ("Reordenamiento", "normal", 0, "AGILITY", "Todo en su sitio.", {"sube": "velocidad"}),
    ("Toque de Bandera", "acero", 85, "IRON_TAIL", "Golpea con el asta."),
    ("Disciplina", "acero", 0, "BULK_UP", "Da ejemplo.", {"sube": "especial"}),
    ("Avance Ordenado", "lucha", 90, "TAKE_DOWN", "Paso a paso."),
    ("Documentación", "normal", 0, "BARRIER", "Se cubre con papeles.", {"sube": "defensa2"}),
    ("Reprimenda", "sombra", 95, "DARK_PULSE", "Una bronca severa."),
    ("Maniobra Rutina", "lucha", 95, "ARM_THRUST", "Lo de siempre."),
    ("Auditoría Total", "sombra", 110, "NIGHT_SLASH", "No se libra nadie."),
    ("Inspec. Suprema", "haki", 125, "GIGA_IMPACT", "El veredicto final.", {}, F),
])
CENTINELA_NV = _sk([
    ("Ojo de Vigía", "normal", 0, "FORESIGHT", "Lo ve venir.", {"punteria": 1}),
    ("Lanza Precisa", "acero", 70, "HORN_ATTACK", "Apunta bien."),
    ("Lazo de Cuerda", "normal", 0, "STRING_SHOT", "Enreda los pies.", {"baja": "velocidad"}),
    ("Señal de Alerta", "normal", 0, "GROWL", "Grita la alarma.", {"baja": "ataque"}),
], _corta)
MARINO_NV = _sk([
    ("Corte Naval", "acero", 65, "CUT", "Con el sable."),
    ("Embestida Naval", "normal", 70, "TACKLE", "Empuja de lleno."),
    ("Barrido Cubierta", "lucha", 65, "LOW_KICK", "Barre los pies."),
    ("Golpe de Bota", "normal", 60, "STOMP", "Un pisotón.", {"flinch": 20}),
], _corta)
OFICIAL_NV = _sk([
    ("Orden de Avance", "normal", 0, "BULK_UP", "Da la orden.", {"sube": "ataque"}),
    ("Tajo de Mando", "acero", 75, "SLASH", "Sablazo de mando."),
    ("Directiva", "normal", 0, "AGILITY", "Mueve sus piezas.", {"sube": "velocidad"}),
    ("Reagrupación", "normal", 0, "HARDEN", "Cierran filas.", {"sube": "defensa"}),
], _corta)
MECANICO_NV = _sk([
    ("Ajuste Rápido", "acero", 60, "VICE_GRIP", "Aprieta de más."),
    ("Bomba de Taller", "fuego", 75, "EGG_BOMB", "Cuidado al suelo.", {}, S),
    ("Engranaje", "acero", 0, "AGILITY", "Coge revoluciones.", {"sube": "velocidad"}),
    ("Reparación", "normal", 0, "HARDEN", "Se apaña una coraza.", {"sube": "defensa"}),
], _corta)
# los que sacan los dibujos de su lámina: el movimiento de cada técnica (letras de anim_op.c)
PATRONES_SKY = {q: "".join(f[5] for f in tabla) for q, tabla in (("gedatsu", _GED), ("ohm", _OHM), ("genbo", _GEN),
                                                                 ("raki", _RAK))}
PATRONES_SKY["satori"] = "".join(f[4] for f in _BOLA)

# Praderas del Anillo: las técnicas de las tablas del paquete
FOXY = _sk([
    ("Jab Zorro", "lucha", 40, "MACH_PUNCH", "Un golpecito rápido.", PRIO),
    ("Paso Fingido", "normal", 0, "DOUBLE_TEAM", "Amaga y se escurre.", EVA),
    ("Noro Noro Beam", "normal", 45, "PSYBEAM", "Vuelve lento al rival.", {"paralizar": 40}),
    ("Derechazo Chulo", "lucha", 60, "MEGA_PUNCH", "Pega y posa."),
    ("Reflejo Engañoso", "normal", 0, "REFLECT", "Un espejo que confunde.", {"confundir": 1}),
    ("Zancada Zorra", "normal", 65, "QUICK_ATTACK", "Entra de lado.", PRIO),
    ("Noro Beam Sword", "normal", 65, "PSYCHO_CUT", "Un sablazo de rayo lento.", {"paralizar": 30}),
    ("Espejo Doble", "normal", 0, "LIGHT_SCREEN", "Dos espejos delante.", DEF2),
    ("Gancho Boxeador", "lucha", 75, "SKY_UPPERCUT", "Con su guante."),
    ("Finta con Espejo", "sombra", 70, "FAINT_ATTACK", "Pega por donde no miras."),
    ("Counter Fox Blow", "lucha", 80, "REVENGE", "Devuelve el golpe.", FL),
    ("Ráfaga Noro Noro", "normal", 70, "PSYBEAM", "Varios rayos seguidos.", {"paralizar": 30}),
    ("Foxy Fighter", "acero", 85, "GIGA_IMPACT", "Con su armadura de juguete."),
    ("Espejo Abatidor", "normal", 80, "MIRROR_SHOT", "Deslumbra con el espejo.", PUNT),
    ("Noro Martillo", "lucha", 95, "HAMMER_ARM", "Mazazo a cámara lenta.", {"paralizar": 20}),
    ("Tercer Reflejo", "normal", 90, "PSYCHIC", "Rebota en tres espejos."),
    ("Zorro Plateado", "lucha", 95, "CLOSE_COMBAT", "Puñetazos sin parar."),
    ("Espejo Disperso", "acero", 90, "FLASH_CANNON", "Luz por todas partes.", PUNT),
    ("Noro Dominante", "normal", 95, "EXTRASENSORY", "Todo se vuelve lento.", {"paralizar": 40}),
    ("Finta Suprema", "sombra", 100, "NIGHT_SLASH", "El truco más sucio.", CRIT),
    ("Noro Noro Finale", "normal", 115, "HYPER_BEAM", "El gran número final.", {"paralizar": 30}),
])
PORCHE = _sk([
    ("Pétalo Disparo", "planta", 40, "MAGICAL_LEAF", "Lanza un pétalo afilado."),
    ("Paso Ligero", "normal", 0, "AGILITY", "Casi no toca el suelo.", VEL),
    ("Lluvia Floral", "planta", 55, "PETAL_DANCE", "Caen pétalos."),
    ("¡Ánimo Marinero!", "normal", 0, "HELPING_HAND", "Se anima a sí misma.", ATQ),
    ("Giro de Tallo", "planta", 60, "VINE_WHIP", "Gira su bastón."),
    ("Salto Acrobático", "normal", 65, "BOUNCE", "Cae desde arriba."),
    ("Lazo Enredadera", "planta", 65, "WRAP", "Ata las piernas.", {"paralizar": 30}),
    ("Corte Elegante", "acero", 70, "SLASH", "Un tajo con la flor."),
    ("Batucada Floral", "normal", 70, "UPROAR", "Música de ánimo."),
    ("Pista de Flores", "planta", 0, "SWEET_SCENT", "El rival no ve bien.", PUNT),
    ("Flor Cegadora", "planta", 75, "MAGICAL_LEAF", "Flores que ciegan.", PUNT),
    ("Relevo Veloz", "normal", 75, "QUICK_ATTACK", "Sale disparada.", PRIO),
    ("Multiflor", "planta", 80, "BULLET_SEED", "Muchas flores seguidas."),
    ("Pose de Porrista", "normal", 0, "SWORDS_DANCE", "Se viene arriba.", ATQ2),
    ("Salto Trampolín", "lucha", 80, "HI_JUMP_KICK", "Patada en salto."),
    ("Torbellino Flor", "planta", 85, "LEAF_STORM", "Un remolino de pétalos."),
    ("Táctica Carrera", "normal", 0, "DOUBLE_TEAM", "Cambia de calle.", EVA),
    ("Finta Florida", "sombra", 85, "FAINT_ATTACK", "Tras el ramo, el golpe."),
    ("Gran Ovación", "normal", 90, "HYPER_VOICE", "Gritan todos a la vez."),
    ("Atajo Circuito", "normal", 95, "EXTREME_SPEED", "Ataja por dentro."),
    ("Sprint Floral", "planta", 110, "PETAL_DANCE", "La última vuelta."),
])
HAMBURG = _sk([
    ("A Cuatro Patas", "normal", 40, "TACKLE", "Arranca a lo gorila."),
    ("Agarre Groggy", "lucha", 50, "VITAL_THROW", "Agarra y no suelta."),
    ("Tiro de Muelles", "lucha", 55, "BOUNCE", "Sale como un muelle."),
    ("Placaje Marino", "mar", 60, "AQUA_TAIL", "Con olor a sal."),
    ("Derribo Cubierta", "lucha", 60, "SEISMIC_TOSS", "Contra las tablas."),
    ("Carga del Equipo", "normal", 65, "TAKE_DOWN", "Todos a una."),
    ("Sujeción Línea", "normal", 0, "BLOCK", "Cierra el paso.", DEF2),
    ("Volteo de Babor", "lucha", 70, "SUBMISSION", "Lo voltea."),
    ("Tacleada de Proa", "normal", 75, "DOUBLE_EDGE", "De cabeza.", FL),
    ("Manta Contención", "normal", 0, "HARDEN", "Aguanta lo que venga.", DEF),
    ("Giro de Estiba", "lucha", 75, "ROLLING_KICK", "Gira con todo."),
    ("Tiro de Carga", "lucha", 80, "STRENGTH", "Lanza como a un fardo."),
    ("Apoyo de Groggy", "normal", 0, "BULK_UP", "Los tres se animan.", ATQ),
    ("Rompe Filas", "lucha", 85, "BRICK_BREAK", "Abre un hueco."),
    ("Tirón de Ancla", "acero", 85, "IRON_TAIL", "Tira con fuerza."),
    ("Triple Cerco", "lucha", 90, "CROSS_CHOP", "Por tres lados.", CRIT),
    ("Alzar el Mástil", "lucha", 90, "VITAL_THROW", "Levanta lo que sea."),
    ("Bofetón Gigante", "lucha", 95, "ARM_THRUST", "Una mano enorme.", FL),
    ("Sello Cubierta", "tierra", 95, "STOMP", "Pisotón total."),
    ("Bomba de Equipo", "normal", 105, "GIGA_IMPACT", "Se tiran encima."),
    ("Monster Burger", "lucha", 120, "SUPERPOWER", "La jugada de los tres."),
])
PICKLES = _sk([
    ("Empellón Groggy", "normal", 40, "TACKLE", "Un empujón con la panza."),
    ("Manotazo Ancho", "normal", 50, "POUND", "Barre media pista."),
    ("Tacleo Hipo", "normal", 60, "TAKE_DOWN", "Carga de río."),
    ("Giro Pesado", "normal", 65, "ROLLOUT", "Rueda como un barril."),
    ("Bloqueo Groggy", "normal", 0, "BLOCK", "Nadie pasa.", DEF),
    ("Pase de Fuerza", "lucha", 60, "STRENGTH", "Pasa al rival."),
    ("Agarre Gigante", "lucha", 65, "VITAL_THROW", "Abrazo de oso."),
    ("Rodillo Costero", "tierra", 70, "ROLLOUT", "Aplasta la arena."),
    ("Muro Marítimo", "mar", 0, "IRON_DEFENSE", "Se planta en medio.", DEF2),
    ("Remolino Brazos", "normal", 75, "ARM_THRUST", "Aspas sin parar."),
    ("Cabezazo Colosal", "normal", 80, "HEADBUTT", "Con toda la cabeza.", FL),
    ("Pase en Cadena", "lucha", 75, "SEISMIC_TOSS", "Va de mano en mano."),
    ("Presión Panza", "normal", 80, "BODY_SLAM", "Se deja caer.", {"paralizar": 30}),
    ("Giro Ancla", "acero", 85, "IRON_TAIL", "Gira y suelta."),
    ("Cierre de Puerto", "normal", 0, "HARDEN", "No se mueve de ahí.", DEF),
    ("Impacto de Marea", "mar", 90, "WATERFALL", "Como una ola."),
    ("Carga de Orilla", "tierra", 90, "EARTH_POWER", "Levanta la playa."),
    ("Pase Estratégico", "normal", 0, "MEDITATE", "Piensa la jugada.", ATQ),
    ("Tornado Groggy", "normal", 95, "TWISTER", "Gira con los tres."),
    ("Muralla Viva", "normal", 0, "IRON_DEFENSE", "Una muralla.", DEF2),
    ("Tacleo Capitán", "normal", 120, "GIGA_IMPACT", "El placaje definitivo."),
])
BIGPAN = _sk([
    ("Brazada Pesada", "mar", 40, "WATER_GUN", "Salpica de un brazazo."),
    ("Barriga Grasa", "normal", 50, "TACKLE", "Resbala y embiste."),
    ("Agarre Abisal", "mar", 55, "CRABHAMMER", "Manos de las hondas."),
    ("Barrido de Aleta", "mar", 60, "AQUA_TAIL", "Barre a ras."),
    ("Escurridizo", "mar", 0, "ACID_ARMOR", "No hay quien lo coja.", EVA),
    ("Tiro de Marinero", "lucha", 65, "SEISMIC_TOSS", "Lanza a un compañero."),
    ("Ola de Espuma", "mar", 70, "BUBBLE_BEAM", "Todo resbala.", PUNT),
    ("Tacleada Gigante", "normal", 75, "TAKE_DOWN", "Se echa encima."),
    ("Bloqueo Marinero", "normal", 0, "BLOCK", "Tapa la meta.", DEF),
    ("Látigo de Brazo", "mar", 75, "AQUA_JET", "Un brazo que silba.", PRIO),
    ("Remolino Puerto", "mar", 80, "WHIRLPOOL", "Arrastra en círculo."),
    ("Presión Gigante", "normal", 80, "BODY_SLAM", "Aplasta.", {"paralizar": 30}),
    ("Red de Coral", "mar", 0, "STRING_SHOT", "Enreda las piernas.", MENOS_VEL),
    ("Oleada Resbalosa", "mar", 85, "SURF", "Barre la pista."),
    ("Tiro de Marea", "mar", 90, "WATERFALL", "Sube como la marea."),
    ("Anzuelo Gigante", "acero", 90, "IRON_TAIL", "Engancha y tira."),
    ("Muro de Aletas", "mar", 0, "IRON_DEFENSE", "Se cierra.", DEF2),
    ("Barrido de Popa", "mar", 95, "AQUA_TAIL", "De lado a lado."),
    ("Gran Torrente", "mar", 100, "MUDDY_WATER", "Una tromba."),
    ("Muelle Cerrado", "mar", 100, "CRABHAMMER", "El embarcadero es suyo."),
    ("Impacto Gran Pan", "mar", 120, "HYDRO_PUMP", "Todo su peso."),
])
CHIQI = _sk([
    ("Paso Felino", "normal", 40, "QUICK_ATTACK", "Entra sin ruido.", PRIO),
    ("Garra Veloz", "normal", 50, "SCRATCH", "Zarpazo rápido."),
    ("Cola Látigo", "normal", 55, "SLAM", "Un coletazo."),
    ("Zigzag", "normal", 0, "DOUBLE_TEAM", "No se está quieto.", EVA),
    ("Embestida Veloz", "normal", 60, "EXTREME_SPEED", "Antes de que mires.", PRIO),
    ("Garra Creciente", "normal", 65, "SLASH", "Un arco de zarpa.", CRIT),
    ("Barrido de Cola", "normal", 65, "IRON_TAIL", "A los tobillos."),
    ("Paso Sombra", "sombra", 70, "FAINT_ATTACK", "Desaparece y pega."),
    ("Corte Feral", "normal", 75, "FURY_SWIPES", "Zarpas sin parar."),
    ("Lazo de Cola", "normal", 70, "WRAP", "Atrapa con la cola.", {"paralizar": 30}),
    ("Sprint Salvaje", "normal", 0, "AGILITY", "A toda carrera.", VEL),
    ("Garra Cruceta", "sombra", 80, "NIGHT_SLASH", "Dos zarpas en cruz.", CRIT),
    ("Ráfaga de Garra", "normal", 80, "X_SCISSOR", "Cortes al vuelo."),
    ("Derribo Felino", "normal", 85, "TAKE_DOWN", "Lo tira al suelo."),
    ("Correr en Cuatro", "normal", 0, "AGILITY", "A cuatro patas.", VEL),
    ("Cacería Feroz", "sombra", 85, "PURSUIT", "No suelta la presa."),
    ("Salto Guepardo", "normal", 90, "BOUNCE", "Salta de golpe."),
    ("Cola Salvaje", "normal", 95, "IRON_TAIL", "Gira la cola."),
    ("Embate Troante", "rayo", 100, "VOLT_TACKLE", "Corre hasta echar chispas."),
    ("Carrera Huracán", "cielo", 100, "AIR_SLASH", "Corta el aire."),
    ("Sanbai Dash", "normal", 120, "GIGA_IMPACT", "Tres veces más rápido."),
])
CAPOTE = _sk([
    ("Estocada de Pico", "normal", 40, "PECK", "Pincha con la nariz."),
    ("Nado Veloz", "mar", 0, "AGILITY", "Se mueve como en el mar.", VEL),
    ("Tajada Marina", "mar", 55, "AQUA_TAIL", "Corta una ola."),
    ("Espada Directa", "acero", 60, "SLASH", "De frente."),
    ("Salto Acuático", "mar", 65, "AQUA_JET", "Sale del agua.", PRIO),
    ("Molino de Pico", "cielo", 65, "DRILL_PECK", "Gira la cabeza."),
    ("Corte de Estela", "mar", 70, "AIR_CUTTER", "Deja un surco."),
    ("Lanza de Agua", "mar", 70, "WATER_PULSE", "Un chorro afilado."),
    ("Perforación", "acero", 75, "HORN_DRILL", "Todo en línea recta."),
    ("Picotazos", "cielo", 75, "FURY_ATTACK", "Muchos seguidos."),
    ("Rompeolas", "mar", 80, "WATERFALL", "Parte el mar."),
    ("Senda Corriente", "mar", 0, "RAIN_DANCE", "Trae su terreno.", {"lluvia": 1}),
    ("Gran Estocada", "normal", 85, "HORN_ATTACK", "De abajo arriba."),
    ("Arpón Marino", "mar", 85, "BRINE", "Se clava hondo."),
    ("Giro Perforante", "acero", 85, "HORN_DRILL", "Como un taladro."),
    ("Filo de Marea", "mar", 90, "SURF", "Sube con la ola."),
    ("Pez Espada", "mar", 90, "AQUA_JET", "Carga a toda aleta.", PRIO),
    ("Estallido Marino", "mar", 95, "HYDRO_PUMP", "Revienta a presión."),
    ("Aguijón Océano", "mar", 95, "MEGAHORN", "La punta por delante.", FL),
    ("Filo Remolino", "mar", 100, "WHIRLPOOL", "Gira con el agua."),
    ("Gran Embestida", "mar", 120, "GIGA_IMPACT", "Su mejor carrera."),
])

# el caballito de los recuerdos (Isla Duermevela): las 21 de su lámina
TATSU = _sk([
    ("Eco Débil", "haki", 40, "SUPERSONIC", "Ondas que rebotan."),
    ("Burbuja", "mar", 45, "BUBBLE_BEAM", "Un chorro de burbujas."),
    ("Mirada Confusa", "haki", 0, "CONFUSE_RAY", "Ojos que dan vueltas.", {"confundir": 1}),
    ("Niebla Onírica", "normal", 0, "MIST", "Una niebla de sueños.", {"baja": "punteria"}),
    ("Robo de Recuerdo", "normal", 55, "THIEF", "Se queda un recuerdo.", {"drenar": 1}, "ESPECIAL"),
    ("Espejismo", "normal", 0, "DOUBLE_TEAM", "Siluetas que engañan.", EVA),
    ("Cola Espiral", "mar", 65, "AQUA_TAIL", "Barre con la cola."),
    ("Eco Perdido", "haki", 65, "PSYBEAM", "Un eco que aturde."),
    ("Sueño Breve", "haki", 0, "HYPNOSIS", "Una cabezada corta.", {"dormir": 1}),
    ("Ilusión Familiar", "normal", 0, "RECOVER", "Un buen recuerdo cura.", {"curar": 1}),
    ("Ilusión Hostil", "normal", 70, "SHADOW_BALL", "Una sombra enorme.", {}, "ESPECIAL"),
    ("Recuerdo Roto", "normal", 75, "PSYCHO_CUT", "Cristales de memoria.", {}, "ESPECIAL"),
    ("Absorción", "normal", 60, "GIGA_DRAIN", "Bebe fuerzas ajenas.", {"drenar": 1}, "ESPECIAL"),
    ("Cuerpo Inflado", "normal", 0, "BULK_UP", "Se hincha como un globo.", DEF2),
    ("Giro Flotante", "mar", 70, "WHIRLPOOL", "Gira en el aire.", FL),
    ("Nube de Sueño", "normal", 0, "SLEEP_POWDER", "Da mucho sueño.", {"dormir": 1}),
    ("Visión Enemiga", "normal", 0, "FORESIGHT", "Adivina al rival.", {"sube": "evasion"}),
    ("Olvido", "normal", 0, "AMNESIA", "Se te va de la cabeza.", {"baja": "ataque2"}),
    ("Marea Mental", "mar", 85, "SURF", "Una ola de recuerdos."),
    ("Memoria Total", "normal", 0, "HEAL_BELL", "Todo vuelve a su sitio.", {"curar": 1}),
    ("Sueño del Océano", "haki", 100, "EXTRASENSORY", "El mar entero sueña.", {}),
])
# Cala del Temporal: Kibagaeru, sus piratas, el cangrejo de Foxy y Kuzan
KIBA = _sk([
    ("Tajo Inicial", "acero", 40, "CUT", "Un tajo de aviso."),
    ("Guardia", "normal", 0, "HARDEN", "Cruza el sable.", DEF2),
    ("Finta de Sable", "normal", 0, "DOUBLE_TEAM", "Amaga con el acero.", EVA),
    ("Empuje", "normal", 55, "MEGA_PUNCH", "Con toda la tripa."),
    ("Reflejo de Acero", "normal", 0, "REFLECT", "La hoja brilla.", DEF2),
    ("Corte Cruzado", "acero", 65, "X_SCISSOR", "Dos tajos en aspa."),
    ("Salto Cubierta", "normal", 70, "BOUNCE", "Cae desde arriba."),
    ("Esquiva", "normal", 0, "AGILITY", "Más ágil de lo que es.", VEL),
    ("Estocada", "acero", 70, "FURY_CUTTER", "Directo al hueco.", CRIT),
    ("Golpe Conjunto", "normal", 75, "DOUBLE_EDGE", "Con sus muchachos."),
    ("Rompeguardia", "lucha", 75, "BRICK_BREAK", "Parte la defensa.", {"baja": "defensa"}),
    ("Círculo de Acero", "acero", 80, "SLASH", "Barre alrededor.", {"baja": "velocidad"}),
    ("Doble Tajo", "acero", 45, "SLASH", "Ida y vuelta.", DOBLE),
    ("Barrido", "lucha", 80, "LOW_KICK", "A ras de cubierta.", FL),
    ("Guardia de Banda", "normal", 0, "BARRIER", "Los suyos le cubren.", DEF2),
    ("Rebote de Luz", "acero", 85, "MIRROR_SHOT", "Deslumbra con la hoja.", PUNT),
    ("Carga de Capitán", "normal", 90, "TAKE_DOWN", "Embiste con todo."),
    ("Corte de Proa", "acero", 90, "NIGHT_SLASH", "Un tajo enorme.", CRIT),
    ("Motín", "sombra", 95, "BEAT_UP", "Toda la banda a la vez."),
    ("Contraataque", "lucha", 100, "REVENGE", "Devuelve lo recibido."),
    ("Último Desafío", "acero", 110, "GIGA_IMPACT", "Se lo juega todo."),
])
KUZAN = _sk([
    ("Brisa Helada", "hielo", 40, "POWDER_SNOW", "Un aliento frío.", {"baja": "velocidad"}),
    ("Paso de Hielo", "normal", 0, "AGILITY", "Se desliza.", EVA),
    ("Ice Saber", "hielo", 60, "ICE_SHARD", "Una espada de hielo.", CRIT),
    ("Esquirlas Frías", "hielo", 65, "ICICLE_SPEAR", "Fragmentos que cortan."),
    ("Ice Time", "hielo", 65, "ICE_PUNCH", "Congela al tocar.", {"congelar": 20}),
    ("Piso Congelante", "hielo", 65, "ICY_WIND", "El suelo se hiela.", {"baja": "velocidad"}),
    ("Muro de Hielo", "hielo", 0, "BARRIER", "Una pared helada.", DEF2),
    ("Lanza de Hielo", "hielo", 80, "ICICLE_SPEAR", "Una gran lanza."),
    ("Ice Ball", "hielo", 75, "ICE_BALL", "Lo encierra en hielo.", {"congelar": 10}),
    ("Ice Glove", "hielo", 80, "ICE_PUNCH", "El puño helado."),
    ("Ráfaga Gélida", "hielo", 75, "AURORA_BEAM", "Aire que muerde.", {"baja": "defensa"}),
    ("Clones de Hielo", "normal", 0, "DOUBLE_TEAM", "Copias que engañan.", EVA),
    ("Trampa de Hielo", "hielo", 80, "ICE_FANG", "Picos bajo los pies.", FL),
    ("Ice Time Capsule", "hielo", 85, "ICE_BEAM", "Hielo que viaja lejos.", {"congelar": 10}),
    ("Tormenta Helada", "hielo", 90, "BLIZZARD", "Nieve y granizo."),
    ("Río Congelado", "hielo", 85, "ICE_BEAM", "Un río de hielo.", {"baja": "velocidad"}),
    ("Block Partisan", "hielo", 90, "ICICLE_SPEAR", "Lanzas en ristra."),
    ("Pheasant Peck", "hielo", 95, "AURORA_BEAM", "Un faisán de hielo."),
    ("Mares Congelados", "hielo", 95, "AVALANCHE", "Hiela el mar entero."),
    ("Ice Age", "hielo", 105, "BLIZZARD", "Todo se vuelve hielo.", {"congelar": 10}),
    ("Cero Absoluto", "hielo", 120, "SHEER_COLD", "El frío definitivo.", {"congelar": 10}, "ESPECIAL"),
])
PIRATA_RF = _corta([_ac("Tajo", 50, {}, "Un sablazo."),
                    _yo("Guardia", DEF2, "Se cubre."),
                    _yo("Finta", EVA, "Amaga."),
                    _t("Empujón", "normal", F, 65, {}, "Con el hombro.", anim="carrera"),
                    _ac("Sablazo Doble", 40, {"doble": 1}, "Ida y vuelta."),
                    _ac("Tajo Largo", 80, {}, "Un tajo largo.")])
CANGREJO = _corta([_t("Pinza", "acero", F, 60, {}, "Aprieta con la pinza.", anim="CRABHAMMER"),
                   _t("Chorro", "mar", S, 65, {}, "Agua a presión.", anim="WATER_GUN"),
                   _t("Embestida", "normal", F, 75, {}, "Con todo el casco.", anim="carrera"),
                   _yo("Blindaje", DEF2, "Cierra las placas."),
                   _t("Burbujas", "mar", S, 70, {"baja": "velocidad"}, "Una nube de burbujas.", anim="BUBBLE_BEAM"),
                   _t("Pinzas Dobles", "acero", F, 50, {"doble": 1}, "Las dos a la vez.", anim="CRABHAMMER")])

# ---- Water Seven (nombres de las láminas) ----
def _g(nombre, anim="HARDEN", desc="Aguanta el golpe."):
    return (nombre, "normal", 0, anim, desc, DEF2)


def _e(nombre, anim="DOUBLE_TEAM", desc="Se aparta a tiempo."):
    return (nombre, "normal", 0, anim, desc, EVA)


_SORU = ("Soru", "normal", 0, "AGILITY", "Corre sin que le vean.", VEL)
_GEPPO = ("Geppo", "normal", 0, "DOUBLE_TEAM", "Camina por el aire.", EVA)
_TEKKAI = ("Tekkai", "normal", 0, "IRON_DEFENSE", "El cuerpo como hierro.", DEF2)
_KAMIE = ("Kami-e", "normal", 0, "DOUBLE_TEAM", "Se dobla como el papel.", EVA)
_SHIGAN = ("Shigan", "lucha", 80, "DRILL_PECK", "Un dedo como una bala.", CRIT)
_RANKYAKU = ("Rankyaku", "cielo", 85, "AIR_SLASH", "Una patada que corta.", {}, "FISICO")

FRANKY = _sk([
    ("Strong Right", "lucha", 45, "MACH_PUNCH", "Un derechazo de acero.", PRIO),
    ("Puño Mecánico", "acero", 55, "BULLET_PUNCH", "El brazo de metal."),
    _g("Guardia de Acero", "IRON_DEFENSE"),
    ("Weapons Left", "fuego", 60, "BULLET_SEED", "Disparos del brazo."),
    ("Carga de Cola", "normal", 0, "RECOVER", "Recarga con su bebida.", {"curar": 1}),
    ("Fresh Fire", "fuego", 65, "FLAMETHROWER", "Una llamarada.", {"quemar": 10}),
    ("Barrido", "lucha", 70, "LOW_KICK", "A ras de cubierta.", {"baja": "velocidad"}),
    ("Strong Hammer", "lucha", 75, "HAMMER_ARM", "Un martillazo de puño."),
    ("Disparo de Brazo", "acero", 75, "ROCK_BLAST", "El puño sale disparado."),
    _e("Escape de Aire", "SMOKE_SCREEN", "Un bufido y se aparta."),
    ("Coup de Vent", "cielo", 85, "GUST", "Un cañón de aire."),
    ("Contragolpe", "lucha", 80, "REVENGE", "Devuelve lo recibido."),
    _g("Brazos de Hierro"),
    ("Ráfaga de Cola", "fuego", 80, "HEAT_WAVE", "Aire ardiendo."),
    ("Tajo de Acero", "acero", 80, "SLASH", "Con la cuchilla oculta."),
    _g("Anclaje", "BLOCK", "Se clava al suelo."),
    ("Golpe de Pistón", "acero", 90, "IRON_HEAD", "Un pistonazo.", FL),
    _g("Escudo Mecánico", "BARRIER", "Placas que lo cubren."),
    ("Suelta Presión", "cielo", 90, "AIR_SLASH", "Suelta toda la presión."),
    ("Combo Cyborg", "lucha", 25, "COMET_PUNCH", "Golpes en cadena.", MULTI),
    ("Coup de Vent Max", "cielo", 120, "AEROBLAST", "El cañonazo de aire."),
])
PAULIE = _sk([
    ("Lazo Básico", "normal", 40, "WRAP", "Un lazo de prueba.", {"baja": "velocidad"}),
    ("Cuerda Rápida", "normal", 45, "VINE_WHIP", "Un latigazo de cabo.", PRIO),
    ("Round Turn", "normal", 0, "STRING_SHOT", "Vuelta y amarrado.", {"baja": "velocidad"}),
    _e("Finta de Cabo"),
    ("Bowline Knot", "normal", 0, "SPIDER_WEB", "Un nudo que no suelta.", {"baja": "velocidad"}),
    ("Amarre", "normal", 55, "BIND", "Lo ata en corto.", {"baja": "velocidad"}),
    ("Anzuelo y Plomo", "normal", 60, "CONSTRICT", "Engancha y arrastra.", FL),
    ("Tirón", "lucha", 70, "SUBMISSION", "Un tirón seco."),
    ("Vuelta Doble", "normal", 40, "DOUBLE_SLAP", "Ida y vuelta.", DOBLE),
    ("Trampa de Cuerda", "normal", 0, "STRING_SHOT", "Cabos por el suelo.", {"baja": "velocidad"}),
    _g("Bloqueo de Cabo"),
    ("Lanzamiento", "lucha", 75, "VITAL_THROW", "Lo lanza por el aire."),
    ("Nudo Cerrado", "normal", 70, "BIND", "Aprieta sin piedad.", {"baja": "velocidad"}),
    ("Barrido Jarcia", "lucha", 75, "LOW_KICK", "Le barre los pies.", {"baja": "velocidad"}),
    ("Red de Cubierta", "normal", 80, "WRAP", "Una red de cabos.", {"baja": "velocidad"}),
    _g("Muro de Cuerdas", "SPIDER_WEB", "Un muro de cabos."),
    ("Polea", "lucha", 85, "SEISMIC_TOSS", "Lo iza y lo suelta."),
    ("Amarre Maestro", "normal", 80, "CONSTRICT", "Del mejor amarrador.", FL),
    ("Ráfaga de Nudos", "normal", 25, "COMET_PUNCH", "Nudo tras nudo.", MULTI),
    _g("Rescate", "PROTECT", "Se cubre por los suyos."),
    ("Gran Lazo", "normal", 110, "GIGA_IMPACT", "El lazo del astillero."),
])
LUCCI = _sk([
    ("Golpe Rápido", "lucha", 45, "MACH_PUNCH", "Antes de que se vea.", PRIO),
    _SORU,
    _TEKKAI,
    _GEPPO,
    _SHIGAN,
    _RANKYAKU,
    _KAMIE,
    ("Corte Aéreo", "cielo", 75, "AERIAL_ACE", "Un corte desde arriba."),
    _e("Paso Fantasma", "FAINT_ATTACK", "Ya no está donde estaba."),
    _g("Guardia Férrea", "IRON_DEFENSE"),
    ("Leopard Hybrid", "normal", 0, "DRAGON_DANCE", "Despierta el leopardo.", {"sube": "ataque2"}),
    ("Garra Feral", "sombra", 35, "FURY_SWIPES", "Zarpazos en cadena.", MULTI),
    ("Embate Felino", "sombra", 85, "NIGHT_SLASH", "Salta sobre la presa.", FL),
    ("Cola Barrido", "lucha", 75, "IRON_TAIL", "Barre con la cola.", {"baja": "velocidad"}),
    ("Shigan Feral", "lucha", 90, "DRILL_PECK", "La garra que perfora.", CRIT),
    ("Geppo Feral", "normal", 0, "AGILITY", "Salta por el aire.", VEL),
    ("Corte de Viento", "cielo", 85, "AIR_SLASH", "El aire hecho filo."),
    ("Salto de Caza", "sombra", 90, "BOUNCE", "Cae sobre ti."),
    ("Frenesí", "sombra", 25, "FURY_SWIPES", "No para de atacar.", MULTI),
    ("Combo Rokushiki", "lucha", 100, "CLOSE_COMBAT", "Los seis estilos."),
    ("Cacería Final", "sombra", 115, "GIGA_IMPACT", "La caza termina.", FL),
])
KAKU = _sk([
    ("Patada Veloz", "lucha", 45, "DOUBLE_KICK", "Una patada seca.", PRIO),
    _SORU,
    ("Salto de Cornisa", "normal", 60, "BOUNCE", "De tejado en tejado."),
    ("Corte de Aire", "cielo", 60, "AIR_SLASH", "La pierna corta."),
    _GEPPO,
    _RANKYAKU,
    _SHIGAN,
    _e("Paso Carpintero"),
    _TEKKAI,
    _KAMIE,
    _e("Finta de Tejado", "FAINT_ATTACK"),
    ("Estocada Clara", "acero", 75, "METAL_CLAW", "Directo al hueco.", CRIT),
    ("Tajo Doble", "acero", 45, "SLASH", "Ida y vuelta.", DOBLE),
    ("Caída de Mástil", "lucha", 85, "HI_JUMP_KICK", "Cae desde lo alto."),
    ("Impulso Aéreo", "cielo", 85, "AERIAL_ACE", "Se lanza por el aire."),
    ("Corte Sesgado", "acero", 80, "NIGHT_SLASH", "Un tajo en diagonal."),
    ("Tajo de Cubierta", "acero", 85, "SLASH", "A lo largo del barco."),
    ("Contra Técnico", "lucha", 90, "REVENGE", "Espera y devuelve."),
    ("Ráfaga Aérea", "cielo", 25, "COMET_PUNCH", "Patadas en el aire.", MULTI),
    ("Combo Rokushiki", "lucha", 100, "CLOSE_COMBAT", "Los seis estilos."),
    ("Vendaval Altura", "cielo", 110, "AEROBLAST", "Un viento que arrasa."),
])
KALIFA = _sk([
    ("Latigazo", "normal", 45, "VINE_WHIP", "Un latigazo seco."),
    _e("Paso Rápido", "QUICK_ATTACK"),
    _SORU,
    ("Agarre de Látigo", "normal", 50, "WRAP", "Enrosca y retiene.", {"baja": "velocidad"}),
    _TEKKAI,
    _GEPPO,
    _SHIGAN,
    _RANKYAKU,
    _KAMIE,
    _e("Finta Elegante", "FAINT_ATTACK"),
    ("Giro de Látigo", "normal", 70, "POWER_WHIP", "Gira y golpea.", {"baja": "velocidad"}),
    ("Látigo Doble", "normal", 40, "DOUBLE_SLAP", "Dos veces seguidas.", DOBLE),
    ("Corte Preciso", "acero", 75, "METAL_CLAW", "Sin un error.", CRIT),
    ("Tirón de Látigo", "normal", 70, "BIND", "Tira y derriba.", {"baja": "velocidad"}),
    ("Evasión Aérea", "cielo", 70, "BOUNCE", "Salta y vuelve."),
    _g("Guardia Técnica"),
    ("Golpe de Tacón", "lucha", 80, "STOMP", "Con el tacón.", FL),
    ("Círculo Látigo", "normal", 80, "POWER_WHIP", "Barre a su alrededor.", {"baja": "velocidad"}),
    ("Ráfaga Precisa", "normal", 25, "COMET_PUNCH", "Golpes medidos.", MULTI),
    ("Combo Rokushiki", "lucha", 100, "CLOSE_COMBAT", "Los seis estilos."),
    ("Látigo Final", "normal", 110, "GIGA_IMPACT", "El último latigazo."),
])
BLUENO = _sk([
    ("Golpe Pesado", "lucha", 50, "MEGA_PUNCH", "Un puñetazo de buey."),
    _TEKKAI,
    _SORU,
    ("Puerta Mural", "normal", 0, "TELEPORT", "Abre la pared y pasa.", EVA),
    _SHIGAN,
    _GEPPO,
    _RANKYAKU,
    _KAMIE,
    _e("Paso Oculto", "FAINT_ATTACK"),
    ("Puerta Giratoria", "sombra", 65, "PURSUIT", "Sale por el otro lado."),
    ("Puerta de Aire", "normal", 0, "TELEPORT", "Una puerta en el aire.", EVA),
    _g("Defensa Férrea", "IRON_DEFENSE"),
    ("Golpe de Salida", "lucha", 80, "DYNAMIC_PUNCH", "Ataca al salir."),
    ("Cierre de Puerta", "sombra", 0, "MEAN_LOOK", "Te cierra el paso.", {"baja": "velocidad"}),
    ("Tránsito Aéreo", "sombra", 75, "SHADOW_SNEAK", "Aparece por detrás.", PRIO),
    ("Embate de Hierro", "acero", 90, "IRON_HEAD", "Embiste como un toro.", FL),
    ("Corte de Viento", "cielo", 85, "AIR_SLASH", "El aire hecho filo."),
    ("Contra Umbral", "lucha", 90, "REVENGE", "Espera tras la puerta."),
    ("Puerta de Escape", "normal", 0, "TELEPORT", "Se va por la puerta.", EVA),
    ("Cadena de Umbral", "sombra", 25, "COMET_PUNCH", "Puerta tras puerta.", MULTI),
    ("Embate Final", "lucha", 110, "GIGA_IMPACT", "Con todo su peso."),
])
WANZE = _sk([
    ("Jab de Cocina", "lucha", 45, "MACH_PUNCH", "Un golpe de cocinero.", PRIO),
    ("Fideo Disparo", "planta", 45, "BULLET_SEED", "Fideos como balas."),
    ("Ramen Kenpo", "lucha", 30, "COMET_PUNCH", "El arte del ramen.", MULTI),
    _e("Paso de Cocina", "QUICK_ATTACK"),
    ("Látigo de Ramen", "normal", 60, "VINE_WHIP", "Un fideo que azota."),
    _g("Traje de Fideos", "BARRIER", "Se envuelve en fideos."),
    ("Giro de Tazón", "normal", 70, "RAPID_SPIN", "Gira como un cuenco.", {"baja": "velocidad"}),
    ("Ráfaga de Ramen", "planta", 75, "PIN_MISSILE", "Fideos a presión."),
    ("Gancho de Fideos", "lucha", 75, "SKY_UPPERCUT", "Gancho con fideos."),
    ("Trampa de Fideos", "normal", 0, "STRING_SHOT", "El suelo se enreda.", {"baja": "velocidad"}),
    _g("Capa de Ramen", "ACID_ARMOR", "Una capa de fideos."),
    _e("Finta de Cocina", "FAINT_ATTACK"),
    ("Cuerda de Fideos", "normal", 70, "WRAP", "Ata con la masa.", {"baja": "velocidad"}),
    ("Puño con Ramen", "lucha", 80, "MEGA_PUNCH", "El puño envuelto."),
    ("Lluvia de Fideos", "planta", 80, "SEED_BOMB", "Cae la cena."),
    _g("Barrera de Pasta", "PROTECT", "Una pared de pasta."),
    ("Ramen de Choque", "lucha", 90, "DOUBLE_EDGE", "Embiste con la olla.", FL),
    ("Tornado Fideos", "planta", 85, "LEAF_STORM", "Un remolino de masa.", {"baja": "velocidad"}),
    ("Combo de Cocina", "lucha", 25, "COMET_PUNCH", "Tres platos seguidos.", MULTI),
    _g("Ramen Blindado", "IRON_DEFENSE", "La masa se endurece."),
    ("Gran Ramen Kenpo", "lucha", 110, "CLOSE_COMBAT", "La receta secreta."),
])
NERO = _sk([
    ("Golpe Fugaz", "lucha", 45, "MACH_PUNCH", "Rápido y corto.", PRIO),
    _SORU,
    ("Patada Lateral", "lucha", 55, "ROLLING_KICK", "De costado."),
    _GEPPO,
    _RANKYAKU,
    _KAMIE,
    ("Salto de Vagón", "normal", 60, "BOUNCE", "Salta entre vagones."),
    ("Corte de Presión", "cielo", 65, "AIR_SLASH", "Aire comprimido."),
    _e("Paso Furtivo", "FAINT_ATTACK"),
    _e("Finta del Tren"),
    ("Patada en Alza", "lucha", 75, "HI_JUMP_KICK", "De abajo arriba."),
    ("Tajo de Viento", "cielo", 75, "RAZOR_WIND", "Un filo invisible."),
    ("Doble Salto", "cielo", 40, "DOUBLE_KICK", "Dos saltos, dos golpes.", DOBLE),
    ("Patadas en Racha", "lucha", 25, "TRIPLE_KICK", "Patada tras patada.", MULTI),
    ("Corte Raso", "acero", 80, "SLASH", "A media altura."),
    _e("Paso de Sombra", "SHADOW_SNEAK"),
    ("Barrido Aéreo", "cielo", 80, "AERIAL_ACE", "Barre desde arriba.", {"baja": "velocidad"}),
    ("Caída Rápida", "lucha", 90, "JUMP_KICK", "Cae como una piedra."),
    ("Doble Rankyaku", "cielo", 55, "AIR_SLASH", "Dos cuchillas de aire.", DOBLE),
    ("Combo de Cuatro", "lucha", 100, "CLOSE_COMBAT", "Sus cuatro técnicas."),
    ("Vendaval Final", "cielo", 110, "AEROBLAST", "Todo lo que sabe."),
])
TBONE = _sk([
    ("Tajo", "acero", 45, "CUT", "Un sablazo."),
    _g("Guardia Espada"),
    ("Corte Recto", "acero", 55, "SLASH", "Sin adornos."),
    ("Estocada", "acero", 70, "FURY_CUTTER", "Directo al hueco.", CRIT),
    _g("Corte Protector", "PROTECT", "El sable lo cubre."),
    _e("Paso de Guardia", "QUICK_ATTACK"),
    ("Doble Corte", "acero", 45, "X_SCISSOR", "Dos cortes seguidos.", DOBLE),
    ("Tajo de Riel", "acero", 70, "METAL_CLAW", "Saltan chispas."),
    ("Corte Ascendente", "acero", 75, "SLASH", "De abajo arriba."),
    ("Corte Naval", "acero", 75, "NIGHT_SLASH", "Escuela de la Marina."),
    _g("Guardia Honor", "BARRIER", "No retrocede."),
    ("Tajo Cruzado", "acero", 80, "X_SCISSOR", "En forma de aspa."),
    ("Arco de Espada", "acero", 80, "SLASH", "Barre alrededor.", {"baja": "velocidad"}),
    ("Corte de Proa", "acero", 90, "NIGHT_SLASH", "Un tajo enorme.", CRIT),
    ("Contraataque", "lucha", 90, "REVENGE", "Devuelve lo recibido."),
    ("Estocada Deber", "acero", 85, "IRON_HEAD", "Por su deber.", CRIT),
    ("Corte Lejano", "cielo", 85, "AIR_SLASH", "El tajo vuela."),
    _g("Corte de Rescate", "PROTECT", "Protege a los suyos."),
    ("Combo Recto", "acero", 25, "FURY_CUTTER", "Tajos en línea.", MULTI),
    ("Tajo de Justicia", "acero", 100, "IRON_TAIL", "Cae con todo."),
    ("Corte Final", "acero", 110, "GIGA_IMPACT", "Su último tajo."),
])
JERRY = _sk([
    ("Jab", "lucha", 45, "MACH_PUNCH", "Un golpe corto.", PRIO),
    _g("Guardia Alta"),
    ("Gancho", "lucha", 60, "MEGA_PUNCH", "De lado."),
    _e("Paso de Ring", "QUICK_ATTACK"),
    ("Directo", "lucha", 65, "DYNAMIC_PUNCH", "Recto al mentón."),
    ("Doble Jab", "lucha", 35, "COMET_PUNCH", "Uno y dos.", DOBLE),
    _e("Esquiva Larga"),
    ("Uppercut", "lucha", 75, "SKY_UPPERCUT", "De abajo arriba."),
    _e("Finta de Boxeo", "FAINT_ATTACK"),
    ("Gancho Largo", "lucha", 75, "MEGA_PUNCH", "Con todo el brazo."),
    _g("Bloqueo", "PROTECT"),
    ("Golpe de Alcance", "lucha", 80, "DYNAMIC_PUNCH", "Llega más lejos."),
    ("Ráfaga de Jabs", "lucha", 25, "COMET_PUNCH", "Uno tras otro.", MULTI),
    ("Contraataque", "lucha", 90, "REVENGE", "Devuelve lo recibido."),
    _e("Paso Lateral"),
    ("Doble Gancho", "lucha", 50, "DOUBLE_SLAP", "Izquierda y derecha.", DOBLE),
    ("Golpe Bajante", "lucha", 90, "HAMMER_ARM", "De arriba abajo."),
    _g("Aguante", "BULK_UP", "No hay quien lo tumbe."),
    ("Tren de Puños", "lucha", 25, "COMET_PUNCH", "Como un tren.", MULTI),
    ("Combo de Boxeo", "lucha", 100, "CLOSE_COMBAT", "La serie entera."),
    ("Último Round", "lucha", 115, "FOCUS_PUNCH", "Se lo juega todo."),
])

JABRA = _sk([
    ("Patada Directa", "lucha", 45, "ROLLING_KICK", "Sin rodeos."),
    ("Garra Rasante", "normal", 45, "SCRATCH", "Zarpazo bajo."),
    _e("Finta del Lobo"),
    ("Patada Voladora", "lucha", 55, "JUMP_KICK", "Salta y golpea."),
    _TEKKAI,
    ("Garra de Viento", "cielo", 60, "AIR_CUTTER", "Corta a distancia."),
    _SORU,
    ("Patada Alta", "lucha", 65, "HI_JUMP_KICK", "De abajo arriba."),
    ("Colmillo Aéreo", "normal", 70, "BITE", "Muerde al pasar.", FL),
    ("Giro Lupino", "normal", 70, "RAPID_SPIN", "Gira como fiera."),
    ("Jusshigan", "acero", 35, "HORN_ATTACK", "Diez dedos a la vez.", DOBLE),
    _g("Tekkai Kenpo", "IRON_DEFENSE", "Duro y en movimiento."),
    _RANKYAKU,
    _e("Finta Feroz", "FAINT_ATTACK"),
    ("Asalto del Lobo", "lucha", 85, "HEADBUTT", "Embiste de cabeza."),
    ("Garras en Cruz", "normal", 45, "X_SCISSOR", "Dos zarpazos.", DOBLE),
    ("Patada Huracán", "lucha", 90, "ROLLING_KICK", "Gira en el aire."),
    ("Aullido", "sombra", 0, "ROAR", "Un aullido que encoge.", {"baja": "ataque"}),
    _g("Tekkai Total", "PROTECT", "Nada lo mueve."),
    ("Rankyaku Korou", "cielo", 100, "AIR_SLASH", "La onda del lobo."),
    ("Rey del Lobo", "lucha", 115, "GIGA_IMPACT", "Todo su salvajismo."),
])
# Post-Enies Lobby: Garp y sus aprendices (nombres de la tabla del pack 23)
GARP_V = _sk([
    ("Puño corto", "lucha", 45, "MACH_PUNCH", "Seco y sin aviso."),
    _g("Guardia firme", "HARDEN"),
    _e("Paso rápido", "AGILITY", "Se mueve deprisa."),
    ("Puño del Amor", "lucha", 65, "DIZZY_PUNCH", "Un puñetazo de abuelo.", FL),
    ("Proyectil", "tierra", 60, "ROCK_THROW", "Lo que tenga a mano."),
    ("Golpe de abajo", "lucha", 60, "SKY_UPPERCUT", "Sube desde abajo."),
    _g("Guardia del jefe", "BULK_UP"),
    _e("Gran zancada", "AGILITY", "Avanza de golpe."),
    ("Doble puño", "lucha", 35, "COMET_PUNCH", "Dos seguidos.", DOBLE),
    ("Puño de presión", "cielo", 70, "AIR_CUTTER", "Golpea el aire."),
    ("Tiro de cañón", "acero", 80, "EGG_BOMB", "La lanza con la mano."),
    ("Puño de acero", "acero", 80, "METEOR_MASH", "Duro como un ancla."),
    ("Ráfaga de puños", "lucha", 20, "COMET_PUNCH", "Uno tras otro.", MULTI),
    _e("Finta veterana", "DOUBLE_TEAM", "Ha visto de todo."),
    ("Golpe de suelo", "tierra", 85, "EARTHQUAKE", "Tiembla la cubierta."),
    ("Lluvia de balas", "acero", 25, "BARRAGE", "Cañonazos a mano.", MULTI),
    ("Puño de impulso", "lucha", 95, "FOCUS_PUNCH", "Toma carrerilla."),
    _g("Guardia heroica", "IRON_DEFENSE", "No pasa nadie."),
    ("Gran tiro", "tierra", 100, "ROCK_SLIDE", "Una roca entera."),
    ("Puño del héroe", "lucha", 110, "DYNAMIC_PUNCH", "Con toda la espalda."),
    ("Último puño", "lucha", 120, "GIGA_IMPACT", "Ya no se guarda nada."),
])
KOBY_V = _sk([
    ("Golpe de cadete", "normal", 40, "POUND", "Lo primero que aprendió."),
    _g("Guardia novata", "HARDEN"),
    _e("Paso corto", "AGILITY", "Un paso al lado."),
    _SORU,
    ("Puño veloz", "lucha", 50, "MACH_PUNCH", "Antes de que lo vean.", PRIO),
    _e("Esquiva", "DOUBLE_TEAM"),
    _e("Salto ligero", "DOUBLE_TEAM", "Salta fuera."),
    ("Puño subiendo", "lucha", 60, "SKY_UPPERCUT", "De abajo arriba."),
    _g("Bloqueo firme", "BULK_UP"),
    ("Doble puño", "lucha", 35, "COMET_PUNCH", "Dos seguidos.", DOBLE),
    _e("Finta rápida", "DOUBLE_TEAM"),
    ("Patada baja", "lucha", 65, "ROLLING_KICK", "A las piernas."),
    _e("Paso lateral", "AGILITY", "Cambia de lado."),
    ("Ráfaga de cadete", "lucha", 18, "COMET_PUNCH", "Muchos y rápidos.", MULTI),
    ("Contragolpe", "lucha", 80, "REVENGE", "Devuelve el golpe."),
    _g("Guardia recia", "IRON_DEFENSE", "Aguanta lo que venga."),
    ("Golpe centrado", "lucha", 90, "FOCUS_PUNCH", "Todo en un punto."),
    ("Doble impulso", "lucha", 50, "DOUBLE_HIT", "Dos con carrera.", DOBLE),
    _e("Paso relámpago", "AGILITY", "Ya no está ahí."),
    ("Ráfaga final", "lucha", 25, "ARM_THRUST", "No para de golpear.", MULTI),
    ("Puño decidido", "lucha", 110, "DYNAMIC_PUNCH", "Ya no tiene miedo."),
])
HELMEPPO_V = _sk([
    ("Corte de kukri", "acero", 45, "CUT", "Un corte curvo."),
    _g("Guardia doble", "HARDEN", "Cruza las hojas."),
    _e("Paso lateral", "AGILITY", "Cambia de lado."),
    ("Tajo de subida", "acero", 55, "SLASH", "De abajo arriba."),
    ("Doble kukri", "acero", 30, "FURY_CUTTER", "Las dos hojas.", DOBLE),
    _e("Paso veloz", "AGILITY", "Se desplaza."),
    ("Corte diagonal", "acero", 60, "SLASH", "De hombro a cadera."),
    _g("Guardia cruzada", "IRON_DEFENSE", "Las hojas en cruz."),
    ("Estocada corta", "acero", 65, "FURY_CUTTER", "Rápida y directa."),
    ("Doble corte", "acero", 40, "X_SCISSOR", "Dos cortes.", DOBLE),
    _e("Paso medido", "DOUBLE_TEAM"),
    ("Tajo giratorio", "acero", 70, "RAPID_SPIN", "Gira con las hojas."),
    ("Corte rasante", "acero", 70, "CUT", "A ras de suelo.", CRIT),
    _e("Finta de kukri", "DOUBLE_TEAM"),
    ("Cruce de hojas", "acero", 45, "CROSS_CHOP", "Una cruz.", DOBLE),
    ("Corte de avance", "acero", 85, "SLASH", "Entra cortando."),
    _g("Guardia alta", "BULK_UP"),
    ("Lluvia de kukri", "acero", 22, "FURY_CUTTER", "Cortes sin parar.", MULTI),
    ("Corte de aire", "cielo", 90, "AIR_SLASH", "Corta a distancia."),
    ("Doble tajo final", "acero", 55, "X_SCISSOR", "Con las dos hojas.", DOBLE),
    ("Remate de kukri", "acero", 110, "NIGHT_SLASH", "El golpe final.", CRIT),
])
BOGARD = _corta([_t("Corte de espada", "acero", F, 60, {}, "Un corte limpio.", anim="SLASH"),
                 _t("Guardia", "normal", E, 0, DEF2, "Cruza la espada.", anim="HARDEN"),
                 _t("Paso breve", "normal", E, 0, EVA, "Un paso justo.", anim="DOUBLE_TEAM"),
                 _t("Estocada", "acero", F, 85, {"crit": 1}, "Directa al hueco.", anim="FURY_CUTTER")])


# Ice Hunter: la familia Accino, el capitán del Fénix y el pingüino (nombres de la tabla del pack 24)
ACCINO = _sk([
    ("Golpe básico", "lucha", 45, "POUND", "Un golpe sin adornos."),
    _g("Guardia", "HARDEN"),
    _e("Paso caliente", "AGILITY", "El suelo echa vapor."),
    ("Puño térmico", "fuego", 60, "FIRE_PUNCH", "El puño arde."),
    _g("Calor corporal", "BULK_UP", "Sube su temperatura."),
    _e("Esquiva", "DOUBLE_TEAM"),
    ("Onda térmica", "fuego", 60, "EMBER", "Una ola de calor."),
    ("Atsuyaki Tamago", "fuego", 75, "FLAME_WHEEL", "Una bola que abrasa."),
    ("Impulso térmico", "fuego", 65, "FLAME_WHEEL", "El vapor lo empuja."),
    ("Puño ardiente", "fuego", 75, "FIRE_PUNCH", "Quema al tocar."),
    _g("Aura de calor", "BULK_UP", "El aire tiembla."),
    ("Doble bola", "fuego", 40, "EMBER", "Dos bolas seguidas.", DOBLE),
    ("Golpe de calor", "fuego", 80, "FIRE_PUNCH", "Con todo el brazo."),
    ("Ráfaga térmica", "fuego", 90, "FLAMETHROWER", "Un chorro de fuego."),
    _g("Calor reunido", "BULK_UP", "Guarda todo el calor."),
    ("Gatling térmica", "fuego", 25, "COMET_PUNCH", "Puños que queman.", MULTI),
    ("Onda expansiva", "fuego", 90, "HEAT_WAVE", "Barre la sala."),
    ("Fusión de hielo", "fuego", 95, "LAVA_PLUME", "Derrite la pista."),
    ("Tormenta térmica", "fuego", 100, "HEAT_WAVE", "Vapor por todas partes."),
    ("Calor extremo", "fuego", 110, "FIRE_BLAST", "Al rojo vivo."),
    ("Descarga final", "fuego", 120, "ERUPTION", "Suelta todo el calor."),
])
PUZZLE = _sk([
    ("Golpe corto", "lucha", 45, "MACH_PUNCH", "Seco y rápido."),
    _g("Guardia", "HARDEN"),
    ("Giro de cadena", "acero", 55, "RAPID_SPIN", "La cadena silba."),
    _e("Paso lateral", "AGILITY", "Cambia de lado."),
    ("Lazo de cadena", "acero", 55, "WRAP", "Atrapa al rival."),
    ("Tirón", "lucha", 55, "SEISMIC_TOSS", "Lo arrastra hacia sí."),
    ("Golpe con apoyo", "lucha", 60, "SKY_UPPERCUT", "Se impulsa y golpea."),
    ("Doble giro", "acero", 35, "FURY_SWIPES", "Dos vueltas.", DOBLE),
    ("Cadena que sube", "acero", 65, "VINE_WHIP", "De abajo arriba."),
    _e("Desplazamiento", "DOUBLE_TEAM", "Se mueve sin verse."),
    ("Barrido cadena", "acero", 75, "IRON_TAIL", "Barre los pies."),
    _g("Muro de cadena", "IRON_DEFENSE", "La cadena lo cubre."),
    _e("Finta de capitán", "DOUBLE_TEAM", "Engaña con la mano."),
    ("Cadena en arco", "acero", 85, "POWER_WHIP", "Un latigazo amplio."),
    ("Tirón doble", "lucha", 40, "SEISMIC_TOSS", "Dos tirones.", DOBLE),
    ("Ráfaga de cadena", "acero", 25, "FURY_SWIPES", "Golpe tras golpe.", MULTI),
    ("Avance del Fénix", "cielo", 90, "BRAVE_BIRD", "Carga con las alas."),
    ("Lazo circular", "acero", 85, "SLAM", "Gira y aprieta."),
    ("Giro fuerte", "acero", 95, "IRON_TAIL", "Con todo el peso."),
    ("Ráfaga de Puzzle", "acero", 30, "BARRAGE", "No deja respirar.", MULTI),
    ("Remate Fénix", "cielo", 120, "SKY_ATTACK", "El ave se lanza."),
])
_PATIN = _t("Patinaje", "normal", E, 0, VEL, "Coge velocidad.", anim="AGILITY")
_GUARDIA_P = _t("Guardia", "normal", E, 0, DEF2, "Se cubre.", anim="HARDEN")
CAMPACINO = _corta([_t("Deslizamiento", "hielo", F, 55, {}, "Se lanza por el hielo.", anim="ICE_SHARD"),
                    _t("Golpe", "lucha", F, 60, {}, "Un golpe directo.", anim="POUND"), _GUARDIA_P,
                    _t("Ataque gemelo", "lucha", F, 40, DOBLE, "Con su hermano.", anim="DOUBLE_KICK"),
                    _t("Cruce de gemelos", "lucha", F, 80, {}, "Se cruzan a la vez.", anim="TAKE_DOWN"),
                    _t("Embate", "lucha", F, 90, {}, "Carga con la barriga.", anim="SLAM")])
BRINDO = _corta([_t("Paso de hielo", "hielo", F, 55, {}, "Resbala y golpea.", anim="ICE_SHARD"),
                 _t("Golpe", "lucha", F, 60, {}, "Un golpe directo.", anim="POUND"), _GUARDIA_P,
                 _t("Ataque gemelo", "lucha", F, 40, DOBLE, "Con su hermano.", anim="DOUBLE_KICK"),
                 _t("Cruce de gemelos", "lucha", F, 80, {}, "Se cruzan a la vez.", anim="TAKE_DOWN"),
                 _t("Giro", "lucha", F, 85, {}, "Gira como un tonel.", anim="ROLLOUT")])
ARBELL = _corta([_PATIN, _t("Giro", "hielo", F, 60, {}, "Gira sobre el patín.", anim="RAPID_SPIN"),
                 _t("Doble giro", "hielo", F, 40, DOBLE, "Dos vueltas.", anim="FURY_SWIPES"), _GUARDIA_P,
                 _t("Danza en pareja", "hielo", S, 80, {}, "Levanta escarcha.", anim="ICY_WIND"),
                 _t("Cruce", "lucha", F, 85, {}, "Pasa rozando.", anim="TAKE_DOWN")])
SALCHOW = _corta([_t("Deslizamiento", "hielo", F, 55, {}, "Se lanza por el hielo.", anim="ICE_SHARD"),
                  _t("Patada de hielo", "hielo", F, 70, {}, "Con la cuchilla.", anim="ROLLING_KICK"),
                  _t("Giro coordinado", "hielo", F, 40, DOBLE, "Dos vueltas.", anim="FURY_SWIPES"), _GUARDIA_P,
                  _t("Doble patinada", "hielo", F, 40, DOBLE, "Va y vuelve.", anim="ICE_SHARD"),
                  _t("Danza en pareja", "hielo", S, 80, {}, "Levanta escarcha.", anim="ICY_WIND")])
HOCKERA = _corta([_t("Patinaje veloz", "normal", E, 0, VEL, "Coge velocidad.", anim="AGILITY"),
                  _t("Tiro de pista", "hielo", S, 60, {}, "Un disco de hielo.", anim="ICE_SHARD"),
                  _t("Golpe de hockey", "lucha", F, 75, {}, "Con el palo.", anim="SLAM"), _GUARDIA_P,
                  _t("Giro en hielo", "hielo", F, 70, {}, "Gira y barre.", anim="RAPID_SPIN"),
                  _t("Ráfaga de pista", "hielo", S, 25, MULTI, "Discos sin parar.", anim="ICICLE_SPEAR")])
DOMO = _corta([_t("Deslizamiento", "hielo", F, 50, {}, "Se lanza de tripa.", anim="TAKE_DOWN"),
               _t("Bola de nieve", "hielo", S, 55, {}, "Fría y redonda.", anim="POWDER_SNOW"),
               _t("Escudo de nieve", "normal", E, 0, DEF2, "Se cubre de nieve.", anim="HARDEN"),
               _t("Doble tripazo", "hielo", F, 40, DOBLE, "Dos pasadas.", anim="TAKE_DOWN")])


KUMADORI = _sk([
    _g("Pose de Teatro", "BULK_UP", "Entra en escena."),
    ("Golpe de Bastón", "lucha", 45, "BONE_CLUB", "Con el shakujo."),
    ("Látigo de Pelo", "normal", 45, "VINE_WHIP", "La melena azota."),
    _g("Coraza de Pelo", "IRON_DEFENSE", "El pelo lo envuelve."),
    _g("Tomar Mechón", "SWORDS_DANCE", "Se arma de pelo."),
    ("Patada Aérea", "lucha", 60, "JUMP_KICK", "Desde lo alto."),
    _GEPPO,
    ("Shishi Shigan", "lucha", 25, "COMET_PUNCH", "Dedos de león.", MULTI),
    ("Barrido Bastón", "normal", 70, "BONE_RUSH", "Barre el suelo."),
    ("Patada Molino", "lucha", 75, "ROLLING_KICK", "Gira y barre."),
    _SORU,
    ("Kami Shibari", "normal", 0, "WRAP", "Ata con la melena.", {"baja": "velocidad"}),
    ("Remolino Kabuki", "normal", 80, "TWISTER", "Un torbellino de pelo."),
    _g("Respirar Hondo", "REFRESH", "Recobra el aliento."),
    _RANKYAKU,
    ("Shigan Cue", "acero", 80, "HORN_ATTACK", "Con el bastón.", CRIT),
    ("Danza del Pelo", "normal", 30, "FURY_SWIPES", "Mechón tras mechón.", MULTI),
    ("Reflejo Escénico", "lucha", 90, "REVENGE", "Devuelve el golpe."),
    ("León de Pelo", "normal", 95, "HYPER_FANG", "Una fiera de melena.", FL),
    ("Tempestad Pelo", "normal", 100, "AIR_SLASH", "Vuela todo su pelo."),
    ("Gran Final", "lucha", 115, "GIGA_IMPACT", "Se cae el telón."),
])
FUKUROU = _sk([
    _g("Calentamiento", "BULK_UP", "Se prepara."),
    _SORU,
    _e("Evasiva Redonda"),
    _GEPPO,
    _TEKKAI,
    ("Puñetazo Seco", "lucha", 55, "MEGA_PUNCH", "Sin adornos."),
    ("Jugon", "lucha", 65, "DYNAMIC_PUNCH", "El puño de la bestia."),
    ("Hoja Aérea", "cielo", 65, "AIR_CUTTER", "Corta a distancia."),
    ("Medir Doriki", "normal", 0, "LOCK_ON", "Te toma la medida.", {"baja": "defensa"}),
    ("Giro Inicial", "normal", 60, "ROLLOUT", "Empieza a rodar."),
    ("Tekkai Dama", "acero", 80, "GYRO_BALL", "Una bola de hierro."),
    ("Giro Lanzado", "normal", 75, "ROLLOUT", "Rueda sin frenos."),
    ("Impacto al Suelo", "tierra", 80, "MAGNITUDE", "Tiembla el patio."),
    ("Hoja Elevada", "cielo", 85, "AIR_SLASH", "Desde el aire."),
    ("Ráfaga Doble", "lucha", 45, "DOUBLE_HIT", "Dos puños seguidos.", DOBLE),
    _e("Evasión Aérea", "DOUBLE_TEAM"),
    _g("Defensa Total", "PROTECT", "Se cierra del todo."),
    ("Combo de Puños", "lucha", 25, "COMET_PUNCH", "Uno tras otro.", MULTI),
    _g("Ojo Clínico", "FOCUS_ENERGY", "Calcula el golpe."),
    ("Súper Tekkai", "acero", 100, "GYRO_BALL", "La bola mayor."),
    ("Cierre de Agente", "lucha", 110, "GIGA_IMPACT", "Fin del informe."),
])
SPANDAM = _sk([
    _g("Orden de Guardia", "PROTECT", "Que lo cubran otros."),
    ("Señalar", "normal", 0, "LEER", "Señala y grita.", {"baja": "defensa"}),
    ("Sable Desatado", "acero", 45, "CUT", "Sale como puede."),
    ("Estocada Torpe", "acero", 45, "SLASH", "Sin mucho arte."),
    _e("Retroceder"),
    ("Orden Embestida", "normal", 60, "TAKE_DOWN", "Manda al elefante."),
    ("Bofetada", "normal", 40, "DOUBLE_SLAP", "Muy ofendida."),
    ("Grito de Mando", "sombra", 0, "GROWL", "Grita órdenes.", {"baja": "ataque"}),
    ("Sablazo", "acero", 65, "SLASH", "A lo loco."),
    _g("Abrigo de Jefe", "DEFENSE_CURL", "Se tapa con el abrigo."),
    ("Zancadilla", "lucha", 60, "LOW_KICK", "Por lo bajo."),
    _e("Huida Táctica", "QUICK_ATTACK"),
    ("Treta", "sombra", 70, "FAINT_ATTACK", "Golpe traicionero."),
    ("Sable Giratorio", "acero", 75, "X_SCISSOR", "El filo da vueltas."),
    ("Amenaza", "sombra", 0, "SCARY_FACE", "Pone cara de jefe.", {"baja": "velocidad"}),
    ("Carga del Sable", "acero", 80, "IRON_HEAD", "El sable manda."),
    ("Orden Urgente", "normal", 0, "SWORDS_DANCE", "Exige resultados.", {"sube": "ataque"}),
    ("Golpe Bajo", "sombra", 80, "SUCKER_PUNCH", "Sin honor."),
    ("Tajo Elefante", "acero", 90, "IRON_TAIL", "Cae el sable."),
    _g("Último Recurso", "PROTECT", "Se esconde detrás."),
    ("Berrinche", "normal", 110, "THRASH", "Pierde los papeles."),
])
FUNKFREED = _sk([
    _g("Enfundar", "DEFENSE_CURL", "Vuelve a ser sable."),
    ("Pisotón", "tierra", 50, "STOMP", "Cae la pata.", FL),
    ("Extender Sable", "acero", 50, "CUT", "La trompa se alarga."),
    ("Embestida", "normal", 60, "TAKE_DOWN", "A toda carga."),
    _g("Guardia Elefante", "IRON_DEFENSE", "Piel dura."),
    ("Ataque Conjunto", "acero", 65, "SLASH", "Elefante y sable."),
    ("Trompazo", "normal", 65, "SLAM", "Con la trompa."),
    ("Barritar", "sombra", 0, "ROAR", "Un barrito enorme.", {"baja": "ataque"}),
    ("Colmillo", "normal", 70, "HORN_ATTACK", "De marfil."),
    ("Rodillo", "normal", 70, "ROLLOUT", "Rueda por el patio."),
    ("Temblor", "tierra", 75, "MAGNITUDE", "Patea el suelo.", {"baja": "velocidad"}),
    _g("Aguante Gris", "BULK_UP", "Se planta."),
    ("Filo Barrido", "acero", 80, "X_SCISSOR", "Barre con la hoja."),
    ("Carga de Hierro", "acero", 85, "IRON_HEAD", "Baja la testuz.", FL),
    ("Doble Pisada", "tierra", 45, "DOUBLE_HIT", "Dos pisotones.", DOBLE),
    ("Gran Trompa", "normal", 90, "SLAM", "Barre de lado."),
    _g("Coraza Gris", "PROTECT", "No pasa nada."),
    ("Estampida", "normal", 95, "GIGA_IMPACT", "Sin frenos."),
    ("Sable Mayor", "acero", 95, "IRON_TAIL", "La hoja entera."),
    ("Terremoto Corto", "tierra", 100, "EARTHQUAKE", "Tiembla todo."),
    ("Embestida Final", "acero", 110, "GIGA_IMPACT", "Todo su peso."),
])

PERSONAJES = {
    "garp_v": GARP_V, "koby_v": KOBY_V, "helmeppo_v": HELMEPPO_V, "bogard": BOGARD,
    "accino": ACCINO, "accino_calor": ACCINO, "puzzle": PUZZLE, "campacino": CAMPACINO, "brindo": BRINDO,
    "arbell": ARBELL, "salchow": SALCHOW, "hockera": HOCKERA, "domo": DOMO,
    "jabra": JABRA, "jabra_lobo": JABRA, "kumadori": KUMADORI, "fukurou": FUKUROU, "spandam": SPANDAM,
    "funkfreed": FUNKFREED, "lucci_neg": LUCCI, "lucci_hib": LUCCI, "kaku_jirafa": KAKU,
    "franky": FRANKY, "paulie": PAULIE, "lucci": LUCCI, "lucci_leo": LUCCI, "kaku": KAKU,
    "kalifa": KALIFA, "blueno": BLUENO, "wanze": WANZE, "nero": NERO, "tbone": TBONE, "jerry": JERRY,
    "tatsu": TATSU, "kiba": KIBA, "kuzan": KUZAN, "cangrejo": CANGREJO, "pira": PIRATA_RF,
    "pirb": PIRATA_RF, "muja": PIRATA_RF, "mujb": PIRATA_RF,
    "foxy": FOXY, "porche": PORCHE, "hamburg": HAMBURG, "pickles": PICKLES, "bigpan": BIGPAN, "chiqi": CHIQI,
    "chiqi_animal": CHIQI, "capote": CAPOTE,
    "jonathan": JONATHAN, "drake": DRAKE, "shepherd": SHEPHERD, "centinela": CENTINELA_NV,
    "marino_nv": MARINO_NV, "oficial_nv": OFICIAL_NV, "mecanico": MECANICO_NV,
    "enel": ENEL, "satori": SATORI, "shura": SHURA, "gedatsu": GEDATSU, "ohm": OHM, "wyper": WYPER,
    "ganfall": GANFALL, "kamakiri": KAMAKIRI, "braham": BRAHAM, "genbo": GENBO, "raki": RAKI,
    "kalgara": KALGARA, "noland": NOLAND, "yama": YAMA, "hotori": HOTORI, "kotori": KOTORI, "nola": NOLA,
    "fuza": FUZA, "holy": HOLY, "su": SU, "tiburon_cielo": TIB_CIELO, "pez_cielo": PEZ_CIELO, "camaron": CAMARON,
    "pierre": PIERRE, "ejecutor": EJECUTOR, "ejecutora": EJECUTOR, "shandia_a": GUERRERO, "shandia_b": GUERRERO,
    "bellamy": BELLAMY, "sarquiss": SARQUISS, "cricket": CRICKET, "masira": MASIRA, "shoujou": SHOUJOU,
    "teach": TEACH, "burgess": BURGESS, "augur": AUGUR, "docq": DOCQ, "stronger": STRONGER,
    "jy_bruto": JY_BRUTO, "jy_espada": JY_ESPADA, "jy_artillero": JY_ARTILLERO, "jy_grumete": JY_GRUMETE,
    "escarabajo": ESCARABAJO, "reptil": REPTIL, "southbird": SOUTHBIRD,
    "chopper": CHOPPER, "wapol": WAPOL, "dalton": DALTON, "chess": CHESS, "kuromarimo": KUROMARIMO,
    "chessmarimo": CHESSMARIMO, "lapahn": LAPAHN, "bear": BEAR, "walkie": WALKIE, "reno": RENO, "cabra": CABRA,
    "soldado_dr": SOLDADO,
    "crocodile": CROCODILE, "mr1": MR1, "doublefinger": DOUBLEFINGER, "bonclay": BONCLAY, "ace_al": ACE_AL,
    "vivi": VIVI, "mr4": MR4, "merry": MERRY, "lassoo": LASSOO, "pell": PELL, "chaka": CHAKA, "dugong": DUGONG,
    "camello": CAMELLO, "pato": PATO, "bananawani": BANANAWANI, "sandora": SANDORA, "warusagi": WARUSAGI,
    "soldado_al": SOLDADO_AL, "rebelde": REBELDE, "tashigi": TASHIGI, "koza": KOZA, "karoo": KAROO,
    "dorry": DORRY, "brogy": BROGY, "mr3": MR3, "goldenweek": GOLDENWEEK, "trex": TREX, "tricera": TRICERA,
    "sauro": SAURO, "ptero": PTERO, "smilodon": SMILODON, "pez": PEZ,
    "igaram": IGARAM, "missmonday": MISSMONDAY, "mr5": MR5, "valentine": VALENTINE, "robin": ROBIN,
    "russell": RUSSELL, "mira": MIRA, "kato": KATO, "vela": VELA, "mr13": MR13, "friday": FRIDAY, "mr9": MR9,
    "buggy": BUGGY, "kuro": KURO, "krieg": KRIEG, "arlong": ARLONG, "smoker": SMOKER,
    "nami": NAMI, "usopp": USOPP, "sanji": SANJI,
    "zoro": _de_esmeralda(F2.ZORO, 1), "morgan": _de_esmeralda(F2.MORGAN, 1), "alvida": _de_esmeralda(F2.ALVIDA, 1),
    "higuma": _de_esmeralda(TT.HIGUMA, 2),
}
# los secundarios de la Grand Line llevan el repertorio abreviado (_corta)
CORTAS = ("cangrejo", "pira", "pirb", "muja", "mujb", "russell", "mira", "kato", "vela", "mr13", "friday", "mr9", "trex", "tricera", "sauro", "ptero", "smilodon", "pez",
          "chess", "kuromarimo", "chessmarimo", "lapahn", "bear", "walkie", "reno", "cabra", "soldado_dr",
          "mr4", "merry", "lassoo", "pell", "chaka", "dugong", "camello", "pato", "bananawani", "sandora",
          "warusagi", "soldado_al", "rebelde", "tashigi", "koza", "karoo",
          "stronger", "jy_bruto", "jy_espada", "jy_artillero", "jy_grumete", "escarabajo", "reptil", "southbird",
          "hotori", "kotori", "nola", "fuza", "holy", "su", "tiburon_cielo", "pez_cielo", "camaron", "pierre",
          "ejecutor", "ejecutora", "shandia_a", "shandia_b", "centinela", "marino_nv", "oficial_nv", "mecanico",
          "bogard", "campacino", "brindo", "arbell", "salchow", "hockera", "domo")
for _quien, _lista in PERSONAJES.items():
    _n = [t[0] for t in _lista]
    assert _n == sorted(_n) if _quien in CORTAS else _n == NIVELES, _quien
    for _t in _lista:
        assert len(_t[1]) <= 16, (_quien, _t[1])


# los enemigos salvajes solo llevan unas pocas; las que se llaman igual que otra comparten hueco
def _igual(nivel, lista, nombre):
    return (nivel,) + next(t[1:] for t in lista if t[1] == nombre)


_PUNO = ("Puñetazo", "normal", F, 40, 100, 35, {}, "Un puñetazo de recluta.", "golpe")
# los del Monte Colubo (sin lámina de técnicas: unas pocas, con golpes genéricos)
PERSONAJES["dadan"] = [(1,) + _PUNO, _igual(5, BUGGY, "Cuchillada"),
                       (9, "Sartenazo", "normal", F, 60, 95, 20, {}, "Con lo que tenga a mano.", "golpe"),
                       (14, "Grito de jefa", "normal", S, 55, 100, 20, {}, "Un grito que aturde.", "normal")]
PERSONAJES["garp"] = [(1,) + _PUNO, _igual(10, BUGGY, "Patada"),
                      (20, "Puño del abuelo", "lucha", F, 80, 95, 15, {}, "Un coscorrón enorme.", "golpe"),
                      (28, "Bala a mano", "tierra", F, 90, 90, 10, {}, "Lanza una bala enorme.", "tierra")]
PERSONAJES["ace"] = [(1,) + _PUNO, _igual(4, BUGGY, "Patada"),
                     (7, "Tubería", "acero", F, 50, 100, 25, {}, "Golpe con un tubo.", "golpe")]
PERSONAJES["sabo"] = [(1,) + _PUNO, _igual(4, BUGGY, "Patada"),
                      (7, "Bastonazo", "acero", F, 50, 100, 25, {}, "Golpe con la barra.", "golpe")]
PERSONAJES["marine"] = [(1,) + _PUNO, _igual(12, BUGGY, "Guardia"), _igual(20, BUGGY, "Patada"),
                        (28, "Culatazo", "acero", F, 65, 95, 20, {}, "Golpea con la culata.", "golpe")]
PERSONAJES["pirata"] = [(1,) + _PUNO, _igual(12, BUGGY, "Cuchillada"), _igual(22, BUGGY, "Giro cuchillas")]
PERSONAJES["bandido"] = [_igual(1, BUGGY, "Patada"), _igual(14, BUGGY, "Cuchillada"),
                         _igual(24, BUGGY, "Mano furtiva")]
PERSONAJES["gaviota"] = [
    (1, "Picotazo", "cielo", F, 35, 100, 35, {}, "Un picotazo rápido.", "golpe"),
    (12, "Aletazo", "cielo", S, 50, 100, 25, {}, "Levanta una ráfaga.", "cielo"),
    (24, "En picado", "cielo", F, 70, 95, 15, {}, "Se lanza desde arriba.", "carrera"),
]
