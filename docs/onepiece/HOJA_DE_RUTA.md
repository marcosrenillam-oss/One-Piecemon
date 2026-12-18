# Hoja de ruta

## Fase 0: base ✅

- [x] Base pokeemerald-expansion 1.18.0 compilando desde el código fuente
- [x] Grabador de vídeo automático (`op_tools/recorder`)
- [x] Menú principal en español (Nueva partida / Continuar / Opciones; Recompensas / Carteles)
- [x] Nueva partida directa como "LUFFY" (temporal, hasta tener el prólogo)
- [x] Sprite de mapa de Luffy v0 (andar y correr)
- [x] Documentos de diseño, hoja de ruta y guía de sprites

## Fase 1: Villa Foosha (prólogo) ✅

- [x] Pantalla de título "ONE-PIECE MON · EDICIÓN PIRATA" (logo v0)
- [x] Villa Foosha: exterior con puerto y playa, bar de Makino y 4 casas con interior
  (alcalde, casa de Luffy, aldeano y pescador)
- [x] Personajes con sprite propio v0: Shanks, Makino, Higuma, bandido, Benn Beckman,
  Lucky Roux, Yasopp, Luffy niño (sin sombrero) y Luffy con el sombrero de paja
- [x] Escenas: la Gran Era de los Piratas, Luffy pide ir con Shanks, la Fruta Goma Goma,
  Higuma en el bar, Higuma en el pueblo (Shanks, Benn y Makino), el Señor de la Costa,
  el brazo de Shanks, la promesa y el sombrero, "Diez años después…"
- [x] Luffy como primer miembro de la tripulación: sprites de combate (frente, espalda, icono),
  estadísticas y ataques: Pistola Goma, Globo Goma, Metralleta Goma, Látigo Goma,
  Bazooka Goma, Hacha Goma
- [x] Salida en el bote y combate contra el Señor de la Costa
- [x] Textos de combate principales, menú START, Sí/No y subida de nivel en español
- [x] La partida empieza directamente en el bar (sin la secuencia del camión de Esmeralda)
- [x] Sin tinte de noche en el mapa (siempre de día por ahora)

Pendiente para más adelante: el alcalde Woop Slap con sprite propio, tipos propios de
One Piece (Goma, Espadachín…), traducir el resto de menús (Mochila, Equipo, Opciones…).

## Fase 2: Shells Town

- Isla de Alvida (Coby) y Shells Town (base marine, Zoro atado, Helmeppo, Capitán Morgan)
- Primer reclutamiento: Zoro
- Navegación por mar entre islas

## Fases siguientes (East Blue)

3. Orange Town: Buggy, se une Nami
4. Villa Syrup: Kuro, se une Usopp, se consigue el Going Merry
5. Baratie: Don Krieg y Mihawk, se une Sanji
6. Arlong Park: Arlong, Nami de vuelta
7. Loguetown: Smoker y la entrada a la Grand Line

Luego vendrán la Grand Line (Reverse Mountain, Whisky Peak, Little Garden, Drum, Alabasta…) y así sucesivamente.

## Notas técnicas pendientes

- La ROM base ocupa el 80 % de los 32 MB por los más de 1000 Pokémon de la expansión.
  Al sustituirlos por personajes se liberará mucho espacio.
- Traducir progresivamente los textos genéricos del sistema (bolsa, equipo, opciones, Pokédex…).
- Luffy y el Señor de la Costa reutilizan las especies de Mankey y Gyarados
  (`SPECIES_OP_LUFFY`, `SPECIES_OP_SENOR_COSTA` en `include/constants/species.h`).
- Las esquinas de la barra del Centro Pokémon (metatiles 584/592/600) se ven mal en el bar;
  allí se usa suelo. Revisar si pasa en otros interiores.
- Generar el parche `.bps` en cada versión jugable.
