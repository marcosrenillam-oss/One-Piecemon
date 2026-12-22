# Guía de sprites

Cómo ver, editar y mejorar los sprites que voy haciendo, para devolvérmelos.

## Programa recomendado

- **LibreSprite** (gratis, Windows/Mac/Linux) o **Aseprite** (de pago). Son los mejores para pixel art con paleta.
- Alternativa en el navegador: **Piskel** (piskelapp.com) o **Pixilart**.
- En móvil: **Pixel Studio** (Android/iOS).

## Reglas obligatorias de la GBA

1. **PNG en modo indexado** con una **paleta de 16 colores** como máximo.
2. **El color 0 es el transparente** (en los sprites de mapa es el verde agua `115,197,164`). No lo uses para dibujar.
3. **No cambies el tamaño** de la imagen ni la posición de los fotogramas.
4. Todos los sprites de mapa de Luffy comparten la paleta. Si cambias un color, cambia en todos sus fotogramas (por ejemplo, en la bici o el surf).
5. Puedes **cambiar los colores de la paleta** (por ejemplo, un rojo más bonito para el chaleco) siempre que siga habiendo 16.

## Formatos

| Tipo | Tamaño | Detalle |
|---|---|---|
| Sprite de mapa (andar/correr) | 144×32 | 9 fotogramas de 16×32: abajo, arriba, lado, abajo-paso1, abajo-paso2, arriba-paso1, arriba-paso2, lado-paso1, lado-paso2. El lado mira a la **izquierda** (la derecha se genera volteando). |
| Sprite de combate de frente | 64×64 | 1 imagen, 16 colores |
| Sprite de combate de espalda | 64×64 (o 64×256 con 4 fotogramas para el protagonista) | |

## Sprites actuales

Láminas: [`sprites/fase1_sprites_v1.png`](sprites/fase1_sprites_v1.png) (personajes de Foosha y el
Red Force) y [`sprites/fase1_sprites_v0.png`](sprites/fase1_sprites_v0.png) (Luffy, combate y logo).
Mapas: [`sprites/foosha_mapas_v1.png`](sprites/foosha_mapas_v1.png),
[`sprites/foosha_exterior_v2.png`](sprites/foosha_exterior_v2.png) y [`sprites/foosha_bar_v2.png`](sprites/foosha_bar_v2.png).
Dibujos del usuario: [`sprites/dibujos_usuario_v1.png`](sprites/dibujos_usuario_v1.png).

Ronda 4: [`sprites/rey_marino_v2.png`](sprites/rey_marino_v2.png), [`sprites/ataques_piezas_v2.png`](sprites/ataques_piezas_v2.png),
[`sprites/enemigos_v2.png`](sprites/enemigos_v2.png), [`sprites/escenas_v1.png`](sprites/escenas_v1.png),
[`sprites/titulo_animado_v1.png`](sprites/titulo_animado_v1.png), [`sprites/mar_este_v1.png`](sprites/mar_este_v1.png).
Arranque y marcos: [`sprites/arranque_v1.png`](sprites/arranque_v1.png), [`sprites/marcos_v1.png`](sprites/marcos_v1.png).

Todos son v0, hechos a partir de los sprites de Esmeralda (mismo estilo) con scripts
que recolorean y dibujan encima. Los archivos reales que usa el juego son:

| Qué | Archivo | Lo genera |
|---|---|---|
| Luffy en el mapa (con sombrero) | `graphics/object_events/pics/people/brendan/walking.png` y `running.png` | `op_tools/sprites/luffy_overworld.py` |
| Luffy niño en el mapa | `graphics/object_events/pics/people/may/walking.png` y `running.png` | `op_tools/sprites/luffy_overworld.py` |
| Shanks, Benn, Lucky Roux, Yasopp | `graphics/object_events/pics/onepiece/*.png` (paletas en `graphics/object_events/palettes/onepiece/`) | `op_tools/sprites/npcs.py` |
| Makino, Woop Slap, Higuma, aldeanos, bandidos y piratas de Shanks (20) | `graphics/object_events/pics/onepiece/*.png` | `op_tools/sprites/aldeanos.py` (dibujo) + `npcs.py` (registro) |
| Red Force (barco de Shanks, 128×64; frente, popa y lado, **dibujo del usuario**) | `graphics/object_events/pics/onepiece/red_force.png` | `op_tools/sprites/red_force_usuario.py` |
| Luffy en combate (frente, espalda, icono) | `graphics/pokemon/onepiece/luffy/` | `op_tools/sprites/luffy_combate.py` |
| Luffy en la tarjeta y al lanzar en combate | `graphics/trainers/onepiece/` | `op_tools/sprites/luffy_combate.py` |
| Señor de la Costa (combate, espalda, icono, mapa y viñeta del mordisco, **dibujo del usuario**) | `graphics/pokemon/onepiece/senor_costa/` | `op_tools/sprites/rey_marino_usuario.py` |
| Logo del título (antiguo, ya no se usa) | `graphics/title_screen/pokemon_logo.png` y `emerald_version.png` | `op_tools/sprites/titulo.py` |
| Arranque: aviso, amanecer, bandera, título y mapa del tesoro del menú | `graphics/intro/copyright.png`, `graphics/onepiece/arranque/*.png` | `op_tools/sprites/arranque.py` (código en `src/op_intro.c`) |
| Marcos de texto, cartel y paletas de menús | `graphics/text_window/*.png`, `graphics/interface/*.pal` | `op_tools/sprites/marcos.py` |
| Combate: fondo de playa y cuadro de mensajes de madera | `graphics/battle_environment/sand/*`, `graphics/battle_interface/textbox*` | `op_tools/sprites/combate_ui.py` |
| Rótulos de la ficha del personaje (PERFIL, HABILIDAD, BITÁCORA…) | `graphics/summary_screen/tiles.png` | `op_tools/sprites/etiquetas_ficha.py` |
| Etiquetas de tipo One Piece | `graphics/types/*.png` y nombres en `src/data/types_info.h` | `op_tools/sprites/tipos.py` |
| Cartel «SE BUSCA» de la tarjeta del jugador | `graphics/trainer_card/tiles.png` | `op_tools/sprites/tarjeta.py` |
| Utilidades de pixel art (texto con la fuente del juego, degradados, guardado 4bpp/8bpp) | — | `op_tools/sprites/pixel.py` |
| Enemigos de la hierba: MARINE y BANDIDO (frente, espalda, icono) | `graphics/pokemon/onepiece/marine/`, `bandido/` | `op_tools/sprites/salvajes.py` |
| Piezas de las animaciones de ataque (puño, palma, pie, cabeza, brazo de goma, anillos, mandíbulas, bala, fusil, navaja, saco, insignia) | `graphics/battle_anims/sprites/onepiece/` | `op_tools/sprites/ataques.py` |
| Balsa de Luffy (con vela en el muelle, sin mástil al navegar) | `graphics/object_events/pics/misc/mr_brineys_boat.png`, `graphics/field_effects/pics/surf_blob.png` | `op_tools/sprites/balsa.py` |
| Escena de la Fruta Goma Goma (la fruta y Luffy estirándose) | `graphics/pokemon/onepiece/fruta_goma/`, `luffy_goma/` | `op_tools/sprites/fruta_goma.py` |
| Mochila pirata (cuero y calavera) y fondo de madera de la pantalla MOCHILA | `graphics/bag/` | `op_tools/sprites/mochila.py`, `mochila_fondo.py` |
| Enemigos PERRO, GAVIOTA y PIRATA (frente, espalda, icono) | `graphics/pokemon/onepiece/perro/`, `gaviota/`, `pirata/` | `op_tools/sprites/salvajes2.py` |
| Viñetas de escenas (cuchillo, mordisco del rey marino, sombrero) | `graphics/pokemon/onepiece/navaja_escena/`, `mordisco/`, `sombrero/` | `op_tools/sprites/escenas.py` |
| Bandera de la transición al combate | `graphics/battle_transitions/team_aqua.*`, `evil_team.pal` | `op_tools/sprites/transicion.py` |
| Ficha pirata (pergamino y madera) | `graphics/summary_screen/tiles.png` | `op_tools/sprites/ficha_pirata.py` |
| Título animado: capa del barco, sombrero y gaviota | `graphics/onepiece/arranque/titulo*.png/.bin` | `op_tools/sprites/arranque.py` |

Los sprites de personajes del mapa son de 16×32: 9 fotogramas en una tira de 144×32.

### Mapas y tilesets

Los mapas de Villa Foosha se generan con scripts que reutilizan baldosas de Esmeralda
(y de Rojo Fuego/Verde Hoja como fuente de píxeles) más piezas dibujadas a mano:

| Qué | Lo genera |
|---|---|
| Piezas dibujadas (molino, cartel PARTYS BAR, barra, jarras, botellero, SE BUSCA, bandera…) | `op_tools/maps/arte_foosha.py` |
| Exterior de Villa Foosha + tileset `foosha` | `op_tools/maps/build_foosha.py` |
| Interior del PARTYS BAR + tileset `foosha_bar` | `op_tools/maps/build_bar.py` |
| Interiores de las casas | `op_tools/maps/build_casas.py` |
| Compilador de tilesets (paletas, baldosas, metatiles) | `op_tools/maps/compilador.py` |
| Paleta de colores propia de cada lugar (Foosha) | `op_tools/maps/paletas_lugar.py` |
| MAR DEL ESTE (corrientes con flechas, islotes) + tileset `mar_este` | `op_tools/maps/build_mar.py` |

### Si editas uno a mano

Cada script tiene una lista `EDITADOS` al principio. Añade ahí el nombre del PNG que hayas
retocado (por ejemplo `"shanks.png"` en `npcs.py`) y el script ya no lo sobrescribirá.
Si me pasas el PNG, lo hago yo.

## Cómo devolvérmelos

1. Abre el PNG en LibreSprite o Aseprite (respeta el modo indexado).
2. Edita y guarda como PNG con el mismo nombre añadiendo tu versión, por ejemplo `luffy_mapa_andar_v1.png`.
3. Pásamelo por el chat o súbelo a `docs/onepiece/sprites/`.
4. Lo integro en el juego y te devuelvo un vídeo.

Si te es más fácil, dibuja libremente (aunque no cumpla las reglas). Yo lo adapto a 16 colores y al tamaño correcto.

### Música y textos

| Qué | Lo genera |
|---|---|
| Canciones propias (MIDI + voicegroup `onepiece`) | `op_tools/musica/componer.py` |
| Traducción de menús, tienda, opciones, guardar, caracteres y mensajes de combate | `op_tools/textos/traducir.py` |
| Más mensajes de combate (aprender técnicas, estados, obediencia, berries, huir…) | `op_tools/textos/combate_es.py` |

### Combate

| Qué | Lo genera |
|---|---|
| Guiones de animación de las técnicas (`data/op_battle_anim_scripts.inc`) | `op_tools/combate/anims.py` |
| Fichas de MARINE y BANDIDO (tipo, habilidad, técnicas) | `op_tools/combate/salvajes_especies.py` |

Las animaciones usan código propio en `src/op_battle_anims.c`: un «controlador» mueve la
punta del brazo (o de la pierna o del cuello) y una cadena de 15 tramos de goma la une al
hombro de Luffy. Así Pistola Goma estira el brazo, Metralleta lanza dos brazos que golpean
en sitios distintos cada pocos fotogramas, Látigo barre con la pierna, Hacha la levanta y la
deja caer y Campana estira el cuello.

## Dibujos del usuario

Cuando el usuario manda una lámina dibujada, **manda su dibujo**: se guarda en
`op_tools/sprites/referencias/` y se convierte con `op_tools/sprites/desde_lamina.py`
(recorta cada dibujo, quita el fondo, reduce a GBA y saca una paleta de 15 colores).
Los scripts antiguos que dibujaban por código (`rey_marino.py`, `red_force.py`) quedan
solo como referencia; no hay que volver a ejecutarlos.

### LUFFY desde los dibujos del usuario

| Qué | Lámina | Script | Sale en |
|---|---|---|---|
| 5 formas en el mapa (base y Gears): muñeco de Esmeralda | `luffy_mapa_4_formas.webp`, `luffy_mapa_5_formas.webp` | `luffy_monigote.py` | `graphics/object_events/pics/onepiece/luffy_*.png` |
| La balsa | `luffy_mapa_balsa.webp`, `balsa_mapa.webp` | `luffy_mapa_usuario.py` | `graphics/object_events/pics/onepiece/` |
| 5 formas en combate: frente, espalda e icono | `luffy_formas_combate.webp` | `luffy_combate_usuario.py` | `graphics/pokemon/onepiece/luffy*/` |
| Efectos de las técnicas (fuego, humo, Haki, nubes de Nika...) | `luffy_formas_combate.webp` (panel de efectos) | `efectos_luffy.py` | `graphics/battle_anims/sprites/onepiece/` |

- En el mapa LUFFY es un **muñeco de Esmeralda**: el cuerpo de Brendan pasado a Luffy
  (`people/brendan/walking.png` y `running.png`, 9 + 9 fotogramas, la misma altura que los demás)
  y cada Gear es ese muñeco con lo de la lámina: sin sombrero y pelo de punta, vapor rosa (G2),
  puños gigantes (G3), puños de Haki y vapor lila (G4), pelo de nube y ropa blanca (G5). Va en
  lienzos de 32x32 para que el vapor y los puños quepan enteros, y usa las animaciones de Brendan,
  así que anda y corre con B igual que en Esmeralda. Lámina: `sprites/luffy_mapa_munecos_v1.png`.
- Al navegar **solo se ve el barco**: los fotogramas de la balsa con Luffy encima están vacíos.
- Las espaldas de las Gears van a la misma escala que la base y enteras, como en la lámina (vapor,
  brazo gigante, puños de Haki, nubes de Nika). Como son más anchas que los 64x64 de la GBA, el
  centro va en `back.png` y los lados en `back_lados.png` (32x128); `src/op_alas_espalda.c` los
  pinta a los lados de LUFFY en combate y los mueve, hace parpadear y tiñe con él.
- Datos de combate: `op_tools/combate/luffy_formas.py` (formas, estadísticas y niveles de
  evolución: 45, 65, 75 y 85) y `op_tools/combate/luffy_tecnicas.py` (las 21 técnicas,
  sus textos y la tabla de aprendizaje).
- Comparación: [`sprites/luffy_espaldas_gears_v2.png`](sprites/luffy_espaldas_gears_v2.png),
  [`sprites/luffy_formas_usuario_v1.png`](sprites/luffy_formas_usuario_v1.png) y
  [`sprites/luffy_usuario_v1.png`](sprites/luffy_usuario_v1.png).

### SHANKS desde los dibujos del usuario

| Qué | Lámina | Script | Sale en |
|---|---|---|---|
| 4 formas en el mapa (base, Haki, Haki Avanzado, Emperador): muñeco de Esmeralda | `shanks_mapa_animaciones.webp`, `shanks_mapa_variantes.webp` | `shanks_monigote.py` | `graphics/object_events/pics/onepiece/shanks*.png` |
| 4 formas en combate: frente, espalda e icono | `shanks_combate_formas.webp` | `shanks_combate.py` | `graphics/pokemon/onepiece/shanks*/` |
| Efectos de las técnicas (cortes, Haki, rayos, ondas, el Red Force...) | `shanks_vfx.webp`, `shanks_combate_formas.webp` | `efectos_shanks.py` | `graphics/battle_anims/sprites/onepiece/sh_*.png` |

- En el mapa SHANKS es un **muñeco de Esmeralda** hecho sobre los 9 fotogramas de Steven
  (`people/steven.png`): pelo rojo, cicatriz, capa negra, camisa blanca y sandalias. Cada forma
  cambia la silueta para que se note al andar (ideas de `shanks_mapa_variantes.webp`): Haki con el
  pelo levantado en puntas y estelas rojas; Haki Avanzado con puntas más altas, pelo brillante,
  capa al viento y llamas; Emperador con abrigo de Yonkō (hombreras doradas), melena larga y capa
  hasta el suelo. Va en lienzos de 32x32 para que todo quepa entero. Láminas:
  [`sprites/shanks_mapa_v2.png`](sprites/shanks_mapa_v2.png) (antes: `shanks_mapa_v1.png`).
- En combate nada queda en un recuadro: el frente cabe entero en 64x64 sin tocar el borde (aura
  incluida) y la espalda se monta en 128x64; el centro va a `back.png` y lo que sale por los lados
  a `back_lados.png`, que `src/op_alas_espalda.c` pinta junto al luchador. Abajo sí se corta, como
  cualquier espalda de Esmeralda, y la capa del busto se redondea en curva (`cerrar_capa`).
  Lámina: [`sprites/shanks_combate_v2.png`](sprites/shanks_combate_v2.png).
- Efectos: [`sprites/shanks_efectos_v1.png`](sprites/shanks_efectos_v1.png). Los cortes blancos
  llevan contorno oscuro para que se vean sobre el cielo claro del combate.
- Datos de combate: `op_tools/combate/shanks_formas.py` (formas, estadísticas y niveles de
  evolución: 50, 70 y 85) y `op_tools/combate/shanks_tecnicas.py` (las 21 técnicas, sus textos y
  la tabla de aprendizaje). Las animaciones están en `op_tools/combate/anims.py`.
- `npcs.py` ya sabe que Shanks es de 32x32 (`MUNECOS_32`): no dibuja su PNG, solo lo registra.
  Las formas de Luffy, la balsa y las de Shanks van en los bloques `ONE PIECE FORMAS`, fuera de
  las regiones de `npcs.py`, así que volver a ejecutarlo no las borra.

### LUCKY ROUX y BENN BECKMAN desde los dibujos del usuario

| Qué | Lámina | Script | Sale en |
|---|---|---|---|
| 3 formas en el mapa: muñeco de Esmeralda | `lucky_roux_mapa.webp`, `benn_mapa.webp` | `lucky_monigote.py`, `benn_monigote.py` (con `monigote_comun.py`) | `graphics/object_events/pics/onepiece/luckyroux*.png`, `benn*.png` |
| 3 formas en combate: frente, espalda (con lados) e icono | `lucky_roux_completo.webp`, `benn_completo.webp` | `tripulacion_combate.py lucky\|benn` | `graphics/pokemon/onepiece/luckyroux*/`, `benn*/` |
| Efectos de las técnicas (tiros, humo, mira, carne, Haki...) | panel "VFX de combate" de las mismas láminas | `efectos_tripulacion.py` | `graphics/battle_anims/sprites/onepiece/lk_*.png`, `bn_*.png` |

- LUCKY va sobre el gordo de Esmeralda (`people/fat_man.png`): pañuelo y camiseta de rayas verdes,
  gafas redondas doradas. Combate: capa negra, charreteras doradas y puro. Máximo: capa teñida y
  llamas rojas. BENN va sobre `people/man_4.png`: pelo gris hacia atrás, camisa azul marino y
  cigarro. Haki: abrigo largo con dibujos morados. Haki Avanzado: abrigo al viento y llamas moradas.
- En combate se siguen las mismas reglas que Shanks (nada cortado en recto). Donde la lámina no
  trae espalda con aura, se le pinta el aura alrededor (`con_aura`).
- Datos: `op_tools/combate/tripulacion_formas.py` (formas, estadísticas, Nv. 50 y 70) y
  `op_tools/combate/tripulacion_tecnicas.py` (42 técnicas, textos y aprendizaje). Animaciones en
  `op_tools/combate/anims.py` (`OP_Lk*`, `OP_Bn*`).
- **Combate v2** (`retoque_combate.py`): todas las formas salen del sprite de combate grande de
  la lámina, nunca del muñeco del mapa ampliado. LUCKY: Base con su carne con hueso, Combate con
  la pistola, Máximo con capa negra y charreteras; su espalda sin capa (Base y Combate) se dibuja
  con la camiseta de rayas, y la de Combate lleva bandolera y pistola. BENN: las tres formas son
  el Benn de la lámina, y el Haki se ve en el aura morada. Cada personaje tiene el mismo tamaño en
  todas sus formas; el aura se pinta ya reducida, en lenguas finas, y la figura lleva su contorno.
  SHANKS: misma escala en las 4 formas; la espalda tapa el brazo con la capa, que cae en diagonal
  por los dos lados (`espalda_limpia`). Lámina: [`sprites/combate_tripulacion_v2.png`](sprites/combate_tripulacion_v2.png).
- **LUCKY v4**: el frente (con su pistola) y la espalda (con su capa) son los de la lámina tal
  cual, en las tres formas, igual que Benn; la forma solo se nota en el aura roja (Combate poca,
  Máximo más). De espaldas sale grande y cortado por abajo con el cuadro de texto, como Benn:
  no se le ven los pies. Lámina: [`sprites/lucky_combate_v4.png`](sprites/lucky_combate_v4.png).
- **YASOPP, BONK PUNCH y MONSTER**: igual que Lucky, el frente y la espalda de cada forma salen
  de su lámina tal cual (`PERSONAJES` en `tripulacion_combate.py`, una caja por forma). La sombra
  del suelo se borra mirando las últimas 45 filas (`filas_sombra`), así no queda el hueco claro
  entre las piernas. El aura crece con la forma (nivel 2 y nivel 3) para que se note el cambio.
  En el mapa son muñecos de Esmeralda repintados: Yasopp sobre `man_4` con su melena de rastas,
  Bonk sobre `black_belt` y Monster sobre el mono que acompaña al jugador, de marrón, con la cola
  enroscada. Lámina: [`sprites/tripulacion3_mapa.png`](sprites/tripulacion3_mapa.png).
