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

### Villa Foosha v2 (rediseño como en el anime) ✅

Mapas: [`sprites/foosha_mapas_v1.png`](sprites/foosha_mapas_v1.png) · vídeo:
[`videos/fase1_prologo.mp4`](videos/fase1_prologo.mp4)

- [x] Exterior nuevo de 40×34: molinos y campos arriba, el camino al Monte Colubo,
  el PARTYS BAR en el centro con cartel y plaza, casas a los lados, acantilado con
  escalera, playa y muelle de madera con barriles y cajas
- [x] El Red Force (barco de Shanks, sprite grande de 128×64) atracado en el muelle;
  al final del prólogo la cámara baja al puerto y se le ve zarpar
- [x] Interior del PARTYS BAR como taberna pirata: barra larga con jarras y cofre,
  botelleros, carteles de SE BUSCA, bandera del Pelirrojo, mesas redondas, barriles
  y taburetes; Makino atiende y cura desde detrás de la barra
- [x] Casas con interior de madera; la de Luffy con su cama
- [x] Sprites de personajes rehechos sobre bases de Esmeralda más parecidas
  (Shanks con capa negra, Makino con delantal, Benn con pelo canoso y cigarro…)

### Arranque One Piece y retoques de Foosha ✅

Láminas: [`sprites/arranque_v1.png`](sprites/arranque_v1.png),
[`sprites/marcos_v1.png`](sprites/marcos_v1.png), [`sprites/marcos_ingame_v1.png`](sprites/marcos_ingame_v1.png),
[`sprites/foosha_exterior_v2.png`](sprites/foosha_exterior_v2.png), [`sprites/foosha_bar_v2.png`](sprites/foosha_bar_v2.png),
[`sprites/npcs_v2.png`](sprites/npcs_v2.png)

- [x] Arranque sin nada de Pokémon Esmeralda: aviso de juego fan, amanecer en el mar con
  el bote de Luffy, bandera pirata con «¡La Gran Era de los Piratas!» y título nuevo
  (Merry, isla, olas animadas y «PULSA START» parpadeando)
- [x] Menú principal sobre un mapa del tesoro del East Blue, con ventanas de pergamino
- [x] Marcos de texto piratas: cuadro de diálogo de madera con remaches dorados,
  cartel de madera para los letreros y 20 marcos a elegir en Opciones
  (tabla, banda, cuerda, hierro y pergamino, en 4 colores)
- [x] Exterior: tejados de colores, pozo, tendedero, bote varado y redes de pesca
- [x] Bar: barriles con grifo detrás de la barra
- [x] Escena de la cicatriz: Luffy se clava el cuchillo bajo el ojo para demostrar que es valiente
- [x] Alcalde Woop Slap con sprite propio; Luffy con el chaleco abierto (brazos al aire)

### Ronda 2: combate, música, menús y vecinos ✅

Láminas: [`sprites/rey_marino_v1.png`](sprites/rey_marino_v1.png),
[`sprites/combate_ui_v1.png`](sprites/combate_ui_v1.png), [`sprites/luffy_combate_v2.png`](sprites/luffy_combate_v2.png),
[`sprites/red_force_v2.png`](sprites/red_force_v2.png), [`sprites/menus_v1.png`](sprites/menus_v1.png),
[`sprites/tipos_v1.png`](sprites/tipos_v1.png), [`sprites/foosha_vecinos_v1.png`](sprites/foosha_vecinos_v1.png).
Vídeos: [`videos/fase1_prologo.mp4`](videos/fase1_prologo.mp4) (partida) y
[`videos/fase1_menus.mp4`](videos/fase1_menus.mp4) (recorrido por los menús).

- [x] El Señor de la Costa ya no es Gyarados: rey marino inventado (anguila gigante con
  aletas rojas, colmillos y bigotes), en combate, en el mapa y en el icono
- [x] Paleta de colores propia de Foosha (hierba más cálida, mar más turquesa, arena dorada)
  sin tocar las demás zonas: cada lugar puede tener la suya (`op_tools/maps/paletas_lugar.py`)
- [x] Interfaz de combate pirata: fondo de playa con la isla y el molino, plataforma de
  espuma y arena, cuadro de mensajes de madera con remaches dorados
- [x] Música propia: «Mar del East Blue» (navegar y despedida), «Villa Foosha» (vals),
  «Taberna» (giga en el bar) y «¡Al abordaje!» (combate)
- [x] Luffy en combate: cicatriz, bajo del pantalón y golpe con el brazo estirado
- [x] Red Force con tablones, friso dorado, velas con costuras y bandera; en la despedida
  se despiden Benn, Lucky Roux y Yasopp y la cámara sigue al barco
- [x] Menús traducidos: NAKAMAS (equipo), MOCHILA, FICHA PIRATA, tienda, opciones,
  guardar, caracteres (naturalezas) y la habilidad «Cuerpo Goma»
- [x] Menú START pirata: CARTELES (recompensas, aún sin activar), NAKAMAS, MOCHILA,
  el nombre del jugador, GUARDAR, OPCIONES, SALIR. La tarjeta pasa a ser el cartel «SE BUSCA»
- [x] Tipos One Piece (conservan la tabla de eficacias): LUCHA, CIELO, VENENO, TIERRA,
  ROCA, BICHO, ALMA, ESPADA, FUEGO, MAR, PLANTA, RAYO, HAKI, HIELO, DRAGÓN, SOMBRA y
  FRUTA (Fruta del Diablo). Luffy es LUCHA/FRUTA y Pistola Goma es de tipo LUCHA
- [x] Más vecinos: la molinera, dos niños que juegan a piratas, un marinero retirado,
  el nieto del alcalde, la hija del aldeano y la mujer del pescador

### Ronda 3 de retoques (hecha)

- [x] Hierba alta en los huertos de Foosha: salen MARINES y BANDIDOS (nivel 2-5), solo dan
  experiencia. Tienen dibujo propio de combate, tipo, habilidad y técnicas
- [x] Fruta débil al MAR: el tipo MAR hace el doble a FRUTA; la goma aguanta el RAYO
- [x] Técnicas de Luffy por nivel: Pistola Goma, Malicioso, Globo (3), Metralleta (6),
  Látigo (9), Campana (12), Bazooka (16) y Hacha (21)
- [x] Animaciones propias: el brazo, la pierna o el cuello se estiran de verdad con trozos de
  goma; Metralleta lanza muchos puños. También el rey marino (Constricción con anillos,
  Mordisco con mandíbulas), el marine (Culatazo, Disparo con fusil y fogonazo, ¡Firmes!) y el
  bandido (Navajazo, Robo con navaja voladora, Arena)
- [x] Rey marino redibujado como los del anime (cabeza de pez, aletas, sin cresta) y con un
  sprite propio y distinto en el mapa
- [x] Balsa de Luffy en vez del barco de Pokémon (con vela en el muelle, plana al navegar)
- [x] Retratos en los diálogos (se probaron y se quitaron en la ronda 4: mejor sin caras)
- [x] Escena de la Fruta Goma Goma con dibujo de la fruta y de Luffy estirándose la mejilla
- [x] Mochila pirata de cuero con calavera y pantalla con fondo de madera
- [x] Combate en español: aprender técnicas, estados, eficacia, obediencia, berries, «un
  pirata no huye» y la vuelta al bar tras perder
- [x] Los nakamas propios siempre obedecen (aunque suban mucho de nivel)

### Ronda 4 de retoques (hecha)

- [x] Sin retratos en los diálogos
- [x] Rey marino con aspecto de Pokémon serpiente y su sprite de acompañante en el agua
- [x] Ataques con acabado de sprite (brazo de goma continuo y girado, puños con volumen);
  botella y periódico nuevos
- [x] Luffy sale al combate de un salto, sin Pokéball; «VER ESTADO» e «INFO. ATAQUE» en español
- [x] Ficha pirata: pergamino y madera, sin página de concursos
- [x] Transición al combate con la bandera del Sombrero de Paja ondeando
- [x] Enemigos nuevos: PERRO, GAVIOTA y PIRATA borracho, con técnicas propias (Colmillazo,
  Periodicazo, Botellazo, Trago de ron, Puño ebrio…)
- [x] Más escenas: viñeta del cuchillo en la cicatriz, el mordisco del rey marino y el sombrero
- [x] MAR DEL ESTE al sur de Foosha (estilo Pokémon Odyssey): al terminar el prólogo Luffy zarpa
  en la balsa; un remolino de corrientes rodea los islotes y la corriente del East Blue no deja
  pasar todavía. Desde la orilla se puede volver a zarpar
- [x] Título animado: el Going Merry llega navegando y se mece, el sombrero vuela con el viento
  y hay gaviotas

Vídeos: [`videos/fase1_prologo.mp4`](videos/fase1_prologo.mp4) (partida entera con el mar) y
[`videos/ronda4_enemigos.mp4`](videos/ronda4_enemigos.mp4) (perro, gaviota y pirata).

Pendiente: una pantalla propia para las transformaciones (Gears) cuando lleguen.

## Dibujos del usuario (tras la ronda 4)

- Señor de la Costa sacado de la lámina del usuario: combate (frente y espalda), icono, sprite del mapa
  en el agua (de frente al asomarse) y viñeta del mordisco.
- Red Force sacado del dibujo del usuario, con vistas de frente, popa y lado.
- Vídeo: `docs/onepiece/videos/rey_marino_red_force.mp4`.

## LUFFY completo desde los dibujos del usuario ✅

- Luffy en el mapa con sus 5 formas (base, Gear 2, 3, 4 y 5): la forma que se ve es la más alta del equipo.
- La balsa para navegar desde el principio; navegando solo se ve el barco.
- Las Gears son **evoluciones permanentes**, como Charmander → Charmeleon → Charizard: Nv. 20
  Gear Second, 35 Gear Third, 50 Gear Fourth y 65 Gear Fifth (repartidos para que se vean todas
  dentro del tope actual, 80; se pueden subir cuando haya más islas).
  La pantalla de evolución dice "se está transformando" y "ha alcanzado una nueva forma".
- 21 técnicas, una cada 5 niveles del 1 al 100: Pistol, Gatling, Bazooka, Whip, Cannon, Stamp,
  Hammer, Rocket, Bell, Jet Pistol, Jet Gatling, Jet Bazooka, Jet Cannon, Gigant Pistol,
  Gigant Stamp, Gigant Axe, Elephant Gun, King Kong Gun, Leo Bazooka, Dawn Rocket y Bajrang Gun.
  Ninguna es "activar Gear": eso es la evolución.
- En el mapa, LUFFY es un muñeco de Esmeralda de verdad (del tamaño de los demás, anda y corre con
  B igual) y cada Gear es ese muñeco con su pelo, puños y vapor. Lámina:
  [`sprites/luffy_mapa_munecos_v1.png`](sprites/luffy_mapa_munecos_v1.png); vídeos solo de lo nuevo:
  [`videos/luffy_munecos_y_ataques.mp4`](videos/luffy_munecos_y_ataques.mp4) y
  [`videos/luffy_munecos_v2.mp4`](videos/luffy_munecos_v2.mp4).
- Bici, pesca, usar una técnica en el mapa, regar y decorar: también LUFFY con su sombrero
  (`op_tools/sprites/luffy_posturas.py`, lámina [`sprites/luffy_posturas_v1.png`](sprites/luffy_posturas_v1.png)).
- La espalda en combate ya no queda tapada por el cuadro de texto: se ve entera, del sombrero a
  los hombros ([`sprites/espalda_combate_antes_despues_v1.png`](sprites/espalda_combate_antes_despues_v1.png)).
- Vitrina de pruebas (`include/config/op_vitrina.h`, a 0 en el juego): muestra todas las técnicas y la
  transformación. Vídeo: [`videos/luffy_tecnicas_formas.mp4`](videos/luffy_tecnicas_formas.mp4).
- Espaldas de las Gears enteras como en la lámina (con alas a los lados del recuadro de 64x64).
  Vídeo solo de lo nuevo: [`videos/luffy_gears_espaldas.mp4`](videos/luffy_gears_espaldas.mp4).
- Tamaño en el mapa decidido: Luffy pequeño como los demás (opción B de
  [`sprites/tamanos_opciones_v1.png`](sprites/tamanos_opciones_v1.png)).
- Arreglado el tajo del pelo de lado en todas las Gears (también en Gear 5) y G4/G5 enteros en combate.

## SHANKS completo desde los dibujos del usuario ✅

- Shanks en el mapa con 4 formas (base, Haki, Haki Avanzado y Emperador): muñeco de Esmeralda del
  tamaño de los demás, con su aura en 32x32. El Shanks de Villa Foosha usa la forma base.
- Las formas son **evoluciones permanentes**: Nv. 50 Haki, 70 Haki Avanzado y 85 Emperador.
  Tipo ESPADA/HAKI, habilidad Espadachín (sus cortes son más fuertes).
- 21 técnicas, una cada 5 niveles del 1 al 100: Corte, Tajo, Espadazo, Desarme, Agilidad,
  Golpe Preciso, Provocación, Intimidar, Embestida, Amago, Haki de Observación, Haki de Armadura,
  Corte Rojo, Tajo de Presión, Haki de Emisión, Ruptura Interna, Onda de Haki, Kamusari,
  Haki del Conquistador, Red Force y Fin del Combate, cada una con su animación sacada de la
  lámina de efectos.
- Láminas: [`sprites/shanks_mapa_v1.png`](sprites/shanks_mapa_v1.png),
  [`sprites/shanks_combate_v1.png`](sprites/shanks_combate_v1.png),
  [`sprites/shanks_efectos_v1.png`](sprites/shanks_efectos_v1.png) y
  [`sprites/shanks_capturas_v1.png`](sprites/shanks_capturas_v1.png).
  Vídeo solo de lo nuevo: [`videos/shanks_formas_y_tecnicas.mp4`](videos/shanks_formas_y_tecnicas.mp4).
- Vitrina de pruebas: `OP_VITRINA_SHANKS` en `include/config/op_vitrina.h` (a 0 en el juego).
- Formas del mapa más distintas andando (pelo de punta, capa al viento, hombreras de Yonkō,
  melena): [`sprites/shanks_mapa_v2.png`](sprites/shanks_mapa_v2.png) y
  [`videos/shanks_mapa_formas_v2.mp4`](videos/shanks_mapa_formas_v2.mp4).
- Textos del combate que quedaban en inglés: «Sí/No» al aprender una técnica, «Y…» y «¡tachán!».
- Combate sin recuadro: el frente cabe entero en su recuadro (aura incluida) y la espalda solo se
  corta por abajo, como en Esmeralda; la capa cae en curva y el aura que sale por los lados se
  pinta aparte (`back_lados.png`, igual que las Gears de Luffy):
  [`sprites/shanks_combate_v2.png`](sprites/shanks_combate_v2.png) y
  [`sprites/shanks_espaldas_juego.png`](sprites/shanks_espaldas_juego.png).

## LUCKY ROUX y BENN BECKMAN desde los dibujos del usuario ✅

- LUCKY ROUX: Base → Combate (Nv. 50) → Máximo (Nv. 70). Tipo FUEGO/NORMAL, habilidades Sebo,
  Gula y Encadenado. 21 técnicas: Disparo de Pistola, Placaje, Embestida, Disparo Disperso,
  Intimidación, Golpe de Cuerpo, Recuperación, Apoyo, Cañonazo Cercano, Disparo Preciso, Ráfaga de
  Tiros, Refuerzo, Comida Rápida, Provocación, Disparo Cargado, Tiro Implacable, Fuego de
  Cobertura, Defensa de la Tripulación, Precisión Total, Carne Gigante y Comandante.
- BENN BECKMAN: Base → Haki (Nv. 50) → Haki Avanzado (Nv. 70). Tipo FUEGO/HAKI, habilidades
  Francotirador, Vista Lince y Presión. 21 técnicas: Disparo, Apuntar, Tiro Rápido, Corte de Tiro,
  Intimidación, Disparo Preciso, Supresión, Haki de Observación, Doble Disparo, Marcado, Disparo
  Cargado, Contraataque, Precisión Total, Ráfaga de Haki, Haki del Conquistador, Tiro Implacable,
  Tiro de Larga Distancia, Presión Constante, Estratega, Interrupción y Dominio del Haki.
- Muñecos de Esmeralda en el mapa (los de Villa Foosha usan la forma base):
  [`sprites/lucky_mapa.png`](sprites/lucky_mapa.png), [`sprites/benn_mapa.png`](sprites/benn_mapa.png).
  Combate (sin recortes) y efectos: [`sprites/lucky_benn_combate.png`](sprites/lucky_benn_combate.png),
  [`sprites/lucky_benn_efectos.png`](sprites/lucky_benn_efectos.png); capturas:
  [`sprites/lucky_juego.png`](sprites/lucky_juego.png), [`sprites/benn_juego.png`](sprites/benn_juego.png).
- Vídeo solo de lo nuevo: [`videos/lucky_benn_y_espaldas_shanks.mp4`](videos/lucky_benn_y_espaldas_shanks.mp4).
- Combate rehecho (v2): todas las formas desde el sprite de combate de la lámina, el mismo
  tamaño en cada forma y Shanks con la capa bien caída y sin el brazo raro:
  [`sprites/combate_tripulacion_v2.png`](sprites/combate_tripulacion_v2.png),
  [`videos/combate_shanks_lucky_benn_v2.mp4`](videos/combate_shanks_lucky_benn_v2.mp4).
- Lucky (v4): su sprite de combate de la lámina tal cual, de frente y de espaldas; la forma se
  nota en el aura: [`sprites/lucky_combate_v4.png`](sprites/lucky_combate_v4.png),
  [`videos/lucky_combate_v4.mp4`](videos/lucky_combate_v4.mp4).
- Formas más distintas: el aura de Lucky y Benn crece con la forma (nivel 2 y nivel 3):
  [`sprites/lucky_benn_auras.png`](sprites/lucky_benn_auras.png).
- Vitrina de pruebas: `OP_VITRINA_TRIPULACION` (1 Lucky, 2 Benn, 3 Yasopp, 4 Bonk, 5 Monster) en
  `include/config/op_vitrina.h`.

## YASOPP, BONK PUNCH y MONSTER desde los dibujos del usuario ✅

- YASOPP: Base → Combate (Nv. 50) → Haki (Nv. 70) → Máximo (Nv. 85). Tipo FUEGO/HAKI,
  habilidades Francotirador, Vista Lince y Indefenso. Combate con correas y mosquete; Haki con la
  capa negra de estrellas y aura dorada; Máximo con el borde dorado y el aura más grande.
- BONK PUNCH: Base → Combate (Nv. 50) → Máximo (Nv. 70). Tipo LUCHA/NORMAL, habilidades Puño
  Férreo, Agallas y Foco Interno. Combate con chaleco y vendas; Máximo con el abrigo de la
  calavera.
- MONSTER: Base → Combate (Nv. 50) → Máximo (Nv. 70). Tipo NORMAL/LUCHA, habilidades Experto,
  Recogida y Encadenado. Combate con cinta roja; Máximo con cinta azul y muñequeras de oro.
- 21 técnicas cada uno con sus nombres de la lámina, efectos dibujados desde la lámina y
  animación propia. Combate: el sprite de la lámina tal cual, sin recortes, la espalda grande y
  cortada por el cuadro de texto; el aura crece en cada forma.
- Mapa: muñecos de Esmeralda repintados (`yasopp_monigote.py` sobre el hombre, `bonk_monigote.py`
  sobre el karateka y `monster_monigote.py` sobre el mono que acompaña al jugador), con la ropa
  de cada forma; se dan de alta con `registrar_formas_mapa.py`.
- Láminas: [`sprites/tripulacion3_combate.png`](sprites/tripulacion3_combate.png),
  [`sprites/tripulacion3_mapa.png`](sprites/tripulacion3_mapa.png), capturas
  [`sprites/tripulacion3_juego.png`](sprites/tripulacion3_juego.png); vídeo solo de lo nuevo:
  [`videos/yasopp_bonk_monster.mp4`](videos/yasopp_bonk_monster.mp4).
- Pendiente: el resto de personajes cuando lleguen los dibujos.

## Villa Foosha llena: aldeanos, piratas, bandidos, SEÑOR DE LA COSTA e HIGUMA ✅

- 20 muñecos de Esmeralda repintados desde las láminas de habitantes (`op_tools/sprites/aldeanos.py`):
  Makino, Woop Slap, Gyoru, Chicken, Minatomo, niño, niña, 2 hombres, 2 mujeres, los 4 bandidos
  de Higuma, los 4 piratas de Shanks (marinero, vigía, artillero y grumete) e Higuma. Cada uno es
  el personaje de Esmeralda que más se le parece con los colores de la lámina y, si lo lleva,
  su sombrero o pañuelo.
- El pueblo los usa: Woop Slap, Gyoru (pescador), Minatomo (marinero viejo), Chicken, niños,
  hombres y mujeres por la plaza, la playa y las casas, con diálogos nuevos; en la fiesta del bar
  están los 4 piratas de Shanks, y con Higuma vienen bandidos distintos.
- SEÑOR DE LA COSTA (`op_tools/sprites/senor_costa_v2.py`, lámina corregida): frente, espalda
  grande cortada por el cuadro de texto, icono, y en el mar a 64x64 en las 4 direcciones como los
  Pokémon grandes. Nombre en combate: SEÑOR COSTA. 21 técnicas (Mordisco … Furia del mar) con los
  efectos de salpicadura, mordisco y onda de agua de su lámina.
- HIGUMA: especie nueva de forma única (Normal/Espada; hueco de Jynx), frente, espalda e icono de
  su lámina, 21 técnicas (Tajo … Corte del Bandido) con sus cortes, carrera y efectos.
- Vitrina de pruebas: `OP_VITRINA_TRIPULACION` 6 (Señor de la Costa) y 7 (Higuma).
- Láminas: [`sprites/aldeanos_mapa.png`](sprites/aldeanos_mapa.png),
  [`sprites/senor_costa_higuma_combate.png`](sprites/senor_costa_higuma_combate.png),
  [`sprites/senor_costa_higuma_efectos.png`](sprites/senor_costa_higuma_efectos.png); vídeo solo
  de lo nuevo: [`videos/aldeanos_senor_costa_higuma.mp4`](videos/aldeanos_senor_costa_higuma.mp4).

## Navegación (idea para la Fase 2)

- Mar abierto como en Pokémon Odyssey (primer tramo hecho: MAR DEL ESTE): se navega con el
  barco por un mar grande con corrientes que empujan, y las islas aparecen por el camino
- El barco cambia con la historia: balsa → bote de Coby → Going Merry → Thousand Sunny
- El acceso al mar se abre por tramos según avanza la historia

## Fase 2: Isla de Alvida y Shells Town (mapas) ✅

Los mapas de la Fase 2, todavía sin personajes nuevos (Coby, Alvida, Zoro, Helmeppo, Morgan y los
marines llegarán con los dibujos del usuario).

- **Mar de Alvida** (64x36): la corriente del Mar del Este que antes cortaba el paso ahora lleva
  al este. Corrientes hacia el puerto de Shells Town (arriba) y hacia la Isla de Alvida (abajo),
  rocas y remolinos. Enemigos del mar 3 niveles más fuertes que en el Mar del Este.
- **Isla de Alvida** (44x26): isla de arena con un bosque en el centro, cartel de "prohibido el
  paso", el bote a medio construir de Coby escondido en un claro y el muelle de la cala del este,
  donde fondeará el barco de Alvida.
- **Shells Town** (44x46): base de la Marina en lo alto de la meseta (cartel MARINE y gaviotas),
  el patio de Zoro con su poste, el cuartel cerrado, el pueblo con el restaurante FOOD FOOD y el
  puerto con su muelle y veleros.
- **Interiores**: vestíbulo de la base y despacho de Morgan (con los planos de su estatua),
  restaurante FOOD FOOD (nuevo, con el cartel) y tres casas.
- **Zarpar desde cualquier orilla**: después del prólogo, A mirando al agua → "¿Zarpar en la
  balsa de LUFFY?" y LUFFY salta a su balsa (navegar sustituye a Surf). Se atraca en las playas
  y en la punta de los muelles.
- Arreglo del motor: al cruzar a un mapa con otro tileset secundario se redibuja la pantalla
  (antes se veían cuadros grises en lo que ya estaba a la vista). Aun así, junto a los bordes de
  conexión solo hay metatiles del tileset primario (por eso Shells Town tiene 6 filas de mar).
- Herramientas: `op_tools/maps/build_mar_alvida.py`, `build_alvida.py`, `build_shells.py`,
  `build_shells_interiores.py`, `arte_shells.py` y `fase2_maps.py` (registro de mapas). El
  grabador acepta `savestate`/`loadstate`, `pos`, `grid` y `oam`, y `OP_GRABAR_SIN_SALVAJES`
  quita los enemigos salvajes solo para grabar.
- Lámina: [`sprites/fase2_mapas.png`](sprites/fase2_mapas.png) y
  [`sprites/fase2_en_juego.png`](sprites/fase2_en_juego.png); vídeo solo de lo nuevo:
  [`videos/fase2_shells_alvida.mp4`](videos/fase2_shells_alvida.mp4).

## Fase 2: personajes e historia ✅

Con las 16 láminas del usuario (Zoro, Nami, Koby, Helmeppo, Morgan, Alvida, Soro, la banda de
Alvida, los marines de Shells Town y los vecinos):

- **Especies** (`op_tools/combate/fase2_especies.py`): ZORO (Base → Asura Nv. 50 → Rey del
  Infierno Nv. 70), NAMI (East Blue → Clima-Tact Nv. 50), KOBY y HELMEPPO (Civil → Recluta
  Nv. 25 → Capitán/Oficial Nv. 60), ALVIDA (→ Sube Sube Nv. 40), MORGAN, SORO, HEPPOKO, PEPPOKO,
  POPPOKO, piratas A-D, RIPPER, ROKKAKU, UKKARI y soldados A-D. Cada uno con sus 21 técnicas (una
  cada 5 niveles) y sus efectos sacados de las láminas.
- **Sprites de combate** de frente y de espaldas desde las láminas, sin recortes
  (`tripulacion_combate.py`), y **35 muñecos de mapa** de Esmeralda repintados
  (`op_tools/sprites/fase2_monigotes.py`), con los vecinos de Shells Town (Rika, Ririka,
  pescador, carpintero, vendedora, costurera…).
- **Historia** (`VAR_OP_FASE2`, guiones en `data/maps/IslaAlvida` y `data/maps/ShellsTown*`):
  1. Isla de Alvida: al desembarcar, KOBY cuenta su historia; combates contra HEPPOKO, PEPPOKO y
     POPPOKO; llega ALVIDA ("¿quién es esta vieja gorda?") y LUFFY la manda volando. Su banda
     huye y KOBY se va con LUFFY.
  2. Shells Town: KOBY baja al muelle; en el patio, ZORO atado, RIKA y su bola de arroz,
     HELMEPPO y RIPPER. RIKA sale volando por encima del muro y ZORO se come la bola de arroz.
  3. Restaurante FOOD FOOD: HELMEPPO presume, combate contra SORO y contra HELMEPPO, RIRIKA cura.
  4. Base de la Marina: soldados B y C. Despacho: ROKKAKU y HELMEPPO; LUFFY recupera las tres
     espadas.
  5. Patio: MORGAN va a ejecutar a ZORO; LUFFY le da las espadas y **ZORO se une a la
     tripulación** (Nv. 8). Soldados A y D, LUFFY y ZORO recuperan el aliento y combate contra
     MORGAN. ZORO para a HELMEPPO, banquete en el restaurante.
  6. Despedida en el muelle: KOBY se queda para ser marine, los marines saludan, RIKA dice adiós
     y LUFFY y ZORO zarpan. "Próximamente: ORANGE TOWN".
- **Combates de historia** (`op_combate` y `op_rival` en `asm/macros/event.inc`): si pierdes, la
  tripulación descansa, se cura y vuelves a intentarlo (no hay "has perdido" ni vuelta al
  centro). Durante estos combates no se puede huir. Piratas opcionales en la isla y UKKARI en el
  pueblo se pueden retar una vez.
- Vecinos con frases distintas antes y después de derrotar a MORGAN, y tres casas con dos
  vecinos cada una.
- Arreglos: al zarpar desde la arena ya no se cuelga el juego (huellas de la balsa); más textos de
  combate en español ("¡Es eficacísimo!", "¡Golpe crítico a…!", "¿Sacar a otro nakama?",
  "¡… no puede seguir luchando!").
- Láminas: [`sprites/fase2_combate.png`](sprites/fase2_combate.png),
  [`sprites/fase2_munecos.png`](sprites/fase2_munecos.png) y
  [`sprites/fase2_historia.png`](sprites/fase2_historia.png); vídeo de la historia jugada:
  [`videos/fase2_historia.mp4`](videos/fase2_historia.mp4).
- NAMI ya tiene sus sprites, técnicas y muñeco, pero entra en la historia en la Fase 3 (Orange
  Town).
- Pendiente: el bote de Coby como barco nuevo.

## Fase 3: Orange Town (mapas) ✅

Los mapas de la Fase 3, todavía sin personajes nuevos. Lo que falta por dibujar (Buggy, Mohji y
Richie, Cabaji, el alcalde Boodle, Chouchou, los piratas de Buggy y los objetos) está en
[`SPRITES_FASE3.md`](SPRITES_FASE3.md).

- **Paso al este**: en el borde derecho del Mar de Alvida, una corriente muy fuerte devuelve la
  balsa hasta terminar la Fase 2. Después, LUFFY y ZORO ponen rumbo al este (`VAR_OP_FASE3`).
- **Mar de Orange** (64x36): la corriente del Mar de Alvida sigue hacia el este, otra sube hacia
  el puerto de Orange Town y otra baja hacia el sur (las islas que vendrán), con más rocas y
  remolinos. Enemigos del mar 3 niveles más fuertes que en el Mar de Alvida.
- **Orange Town** (44x44): pueblo de tejados naranjas (casas de Malvalona repintadas), vacío. Arriba,
  la plaza y el BAR que Buggy ha tomado (el Casino de Malvalona en naranja con la bandera de la
  calavera de nariz roja y banderines por la plaza). En medio, la casa del alcalde, la tienda PET
  FOOD de Chouchou y las casas. A la izquierda, la calle arrasada por la Bala Buggy (montones de
  tablones, tejas y piedras). Abajo, el puerto con su muelle y veleros.
- **Llegada**: al pisar el puerto, el pueblo está en silencio y ZORO huele a pólvora.
- **Interiores**: el bar de Buggy (la casa de playa de la Ruta 109 con la bandera, carteles de SE
  BUSCA a BUGGY y barriles), la tienda de Chouchou (herboristería de Lavacalda), la casa del
  alcalde y dos casas.
- Herramientas: `op_tools/maps/build_mar_orange.py`, `build_orange.py`,
  `build_orange_interiores.py`, `arte_orange.py` (repintar en naranja, bandera de Buggy,
  escombros) y `fase3_maps.py`. El grabador acepta `peek` y `record.sh` puede empezar desde una
  partida guardada (`OPSAV=`) y guardarla al acabar (`OPSAVOUT=`).
- Láminas: [`sprites/fase3_mapas.png`](sprites/fase3_mapas.png) y
  [`sprites/fase3_juego.png`](sprites/fase3_juego.png); vídeo solo de lo nuevo:
  [`videos/fase3_orange_mapas.mp4`](videos/fase3_orange_mapas.mp4).
- Pendiente: personajes e historia de Orange Town en cuanto lleguen los dibujos.

## Fase 4: Villa Syrup (mapas) ✅

East Blue hecho mapa a mapa, de momento sin personajes nuevos (llegarán con sus láminas).

- **Mar de Syrup** (64x36): al sur del Mar de Orange. Su corriente sur gira al oeste hacia la
  playa de Villa Syrup; otra corriente al este llevará al mar del Baratie (Fase 5).
  - El paso desde Orange solo se abre tras llegar a Orange Town (`VAR_OP_FASE4`); NAMI anuncia las Islas Gecko.
- **Villa Syrup** (50x46), con piezas de Esmeralda:
  - Arriba, la **mansión de KAYA** (edificio de Férrica sin el emblema de Devon) con verja de hierro y farolas.
  - El pueblo con tejados rojos: casa de **USOPP** (cartel de tiza), restaurante **MESHI** y casas de vecinos.
  - **La Cuesta**: el camino que baja entre dos acantilados con escaleras.
  - Costa con playa y muelle.
- Interiores: mansión (salón del club de fans de Portual), casa de Usopp, MESHI (club de fans de
  Calagua) y tres casas.
- Al pisar la playa: mensaje de llegada.
- Encuentros del Mar de Syrup: los del Mar de Orange con +3 niveles.
- Herramientas comunes nuevas:
  - `op_tools/maps/base_mapa.py`: mapa por plano de letras.
  - `op_tools/maps/base_mar.py`: mares con corrientes.
  - `op_tools/maps/registro.py`: registro de mapas.
- Vídeo: `docs/onepiece/videos/fase4_syrup_mapas.mp4`.
- Láminas: `docs/onepiece/sprites/fase4_mapas.png`, `fase4_juego.png`.

## Fases 5, 6 y 7: Baratie, Arlong Park, Loguetown y la entrada a la Grand Line (mapas) ✅

Todo el East Blue está hecho en mapas, de Foosha a la Red Line. Los personajes nuevos llegarán con sus láminas.

**Fase 5: Baratie**
- **Mar del Baratie** (64x40): al este del Mar de Syrup. En el centro está el restaurante flotante con forma de pez:
  - cabeza y cola de pez, aletas, cubierta de madera y casco;
  - el edificio del restaurante con el cartel BARATIE;
  - una pasarela para atracar y una escotilla a la bodega.
- El paso desde Syrup se abre al llegar a Villa Syrup (`VAR_OP_FASE5`).
- Interiores: el **restaurante** (barra y cocina, sala de concursos de Calagua) y la **bodega** (bodega del S.S. Marea).

**Fase 6: Isla Konomi y Arlong Park**
- **Mar de Arlong**: con corrientes que llevan a la isla.
- **Isla Konomi** (64x56), con **Villa Cocoyashi**:
  - casas de GENZO, NAKO y NAMI, más otras casas;
  - el **mandarinar de Bellmere** y su tumba mirando al mar;
  - el muelle.
- **Arlong Park**: murallas, banderas del sol de Arlong, palacio de tejados verdeazules y la piscina abierta al mar.
- Interiores:
  - casas de Cocoyashi;
  - el salón de Arlong Park;
  - el cuarto de los mapas de Nami.
- El paso se abre al llegar al Baratie (`VAR_OP_FASE6`).

**Fase 7: Loguetown y la Red Line**
- **Mar de Loguetown**: el paso desde el Mar de Arlong se abre tras llegar a Konomi (`VAR_OP_FASE7`).
- **Loguetown** (56x48), la ciudad del principio y del fin:
  - la plaza empedrada con el **patíbulo de Gold Roger**;
  - la **base de la Marina** con la gaviota;
  - la **armería**, la tienda de **ropa** y la **taberna**;
  - casas de ladrillo, el malecón y el muelle.
- Interiores: Marina, armería, ropa, taberna y tres casas.
- **Mar de la Red Line**: con tormenta.
  - El faro de rayas que señala la entrada.
  - El **juramento del barril**: Rey de los Piratas, mejor espadachín, All Blue, mapa del mundo y valiente guerrero del mar.
  - La **RED LINE** de roca roja con el canal de la **REVERSE MOUNTAIN**: allí sale «FIN DEL EAST BLUE (continuará)».
- Estados de `VAR_OP_FASE7`:
  - 1: rumbo a Loguetown;
  - 2: en Loguetown;
  - 3: rumbo a la Grand Line;
  - 4: barril;
  - 5: fin visto.

**Comunes**
- Scripts: `op_tools/maps/build_*.py`, `arte_baratie.py`, `arte_konomi.py`, `arte_loguetown.py`, `fase5_maps.py`, `fase6_maps.py`, `fase7_maps.py`.
- El registro ya no cambia el orden de los mapas del grupo, así que las partidas guardadas siguen valiendo.
- Vídeo: `docs/onepiece/videos/fase5a7_east_blue.mp4`.
- Láminas: `docs/onepiece/sprites/fase5a7_mapas.png`, `fase5a7_juego.png`.

## Fases siguientes (East Blue)

Mapas de todo el East Blue: hechos. Falta poner en cada isla sus personajes e historia:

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
