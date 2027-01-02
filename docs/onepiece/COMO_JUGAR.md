# Cómo jugar One-Piecemon (versión HeartGold: todo el viaje, del East Blue al Nuevo Mundo)

El juego se reparte como **parche**: un archivo que solo contiene los cambios. La ROM no
se publica nunca.

## Qué necesitas

- Tu propia copia de **Pokémon HeartGold en inglés (EE. UU.)**, volcada de tu cartucho.
  Huella SHA-1: `4fcded0e2713dc03929845de631d0932ea2b5a37`. Con otra versión (la española,
  la europea o una ya modificada) el parche no se aplica.
- El archivo `one-piecemon.xdelta`.

## Aplicar el parche

Con una aplicación gráfica de parches xdelta (por ejemplo, Delta Patcher): se elige la ROM
original, el archivo `.xdelta` y se pulsa el botón de aplicar.

Por línea de órdenes:

```bash
xdelta3 -d -s HeartGold.nds one-piecemon.xdelta one-piecemon.nds
```

## Al jugar

- Empieza una **partida nueva**. Las partidas guardadas de versiones anteriores no sirven.
- Se ha probado en el emulador DeSmuME. En melonDS y en 3DS (por ejemplo, con TWiLight
  Menu++) no está probado.
- Se navega como en Pokémon: en el muelle, mirando al agua, pulsa A sobre tu balsa y
  responde SÍ. El barco lo mueves tú con la cruceta (mientras navegas solo se ve el barco) y
  desembarcas avanzando contra un muelle.
- Tras ganar la bandera de Villa Syrup, tu barco pasa a ser el Going Merry.
- **Todo el mar es un solo mapa abierto**: no hay pantallas de viaje. Sales del muelle y llegas
  navegando a cualquier isla, por la ruta que quieras. Mantén **B** para ir a toda vela.
- La carta está en `docs/onepiece/carta.png`: arriba el East Blue, en medio la Grand Line y abajo el Nuevo Mundo.
  Las separan dos murallas de roca roja: la primera se cruza por el canal del **Monte Remolino** y la
  segunda por el paso que hay en su punta este, pasados los Muelles Pompa.
- Los arrecifes parten el mar en zonas. En cada paso hay una **patrulla** que no te deja cruzar
  hasta que ganas la bandera que toca (te dice cuál). Al ganarla, la patrulla se va.
- En alta mar hay **barcos pirata** (te preguntan si quieres abordarlos; dan dinero y
  experiencia), **mercantes** que curan a la banda, pescadores con consejos y **náufragos** en los
  islotes, que regalan pociones. Se puede bajar en cualquier playa.
- A **Skypiea** se sube por el remolino que hay al oeste de Jaya, con la bandera de Bellamy, y se
  baja por otro al oeste de las nubes.
- A los jefes se les desafía hablando con ellos.

## Tiendas, cofres, misiones y recompensa

- **En todas las islas hay una tienda** cerca del muelle. Vende provisiones y mejoras según las banderas
  que tengas, y te compra lo que te sobra. Se paga en berries: los dan los combates, las misiones y los barcos pirata.
- **En todas hay alguien que cura en tierra.**
- **Cada isla esconde tres cofres**: dos de madera y uno **azul**, que está en el sitio más apartado y
  guarda lo mejor. Entre ellos hay un objeto propio para cada tripulante: solo mejora a su dueño.
- **Hay 27 misiones** de los vecinos: llevar un encargo a otra isla, traer algo, encontrar un cofre azul
  o quitarles de encima a alguien.
- El cartel del muelle dice la **recompensa** que ofrecen por Luffy. Sube con cada bandera.

## Los combates

- Los rivales llevan a su gente: pelean **banda contra banda**, y el capitán sale el último.
- Los jefes eligen el ataque que más daño hace, se curan cuando van mal y guardan lo fuerte para el final.
- Si caes, te curan y puedes volver a intentarlo.

## Cuando acabas la historia

Al ganar a Loki empieza lo siguiente:

- **Recluta rivales.** Habla otra vez con cualquiera al que ya hayas vencido y te ofrece la revancha, a tu nivel. Si
  le ganas, se une a la banda. Se pueden reclutar 322 personajes, jefes incluidos. Algunos que huyen al
  perder solo salen como «rival sorpresa».
- **Isla Sobremesa**, al este de la segunda franja de la Grand Line (pasada la Cala del Temporal), es la
  isla de la banda: por ella pasean los que has reclutado. Háblales para charlar, subirlos al barco a
  cambio de otro o echar un combate de práctica.
- **El Corro**, en la misma isla: el Juez prepara rondas de cuatro combates seguidos sin curarse, con un jefe al
  final (EAST BLUE, GRAND LINE y NUEVO MUNDO), y busca un **rival sorpresa** que aún no tengas. Las rondas se
  abren con la bandera de Smoker, la de Kizaru y la de Loki.

## Jefes, banderas y niveles

Cada jefe entrega una **bandera pirata**, que hace de medalla: sin ella las patrullas no
abren el paso a la zona siguiente. Las banderas se ven en la ficha del capitán. La banda no puede
pasar del nivel máximo de la isla (lo avisa el cartel del puerto):

| Isla | Jefe (y su nivel) | Bandera | Nivel máximo después |
|---|---|---|---|
| Villa Foosha | Higuma, 9 | la Montaña | 13 |
| Barco de Alvida | Alvida, 13 | la Maza de Hierro | 18 |
| Shells Town | Morgan, 18 | el Hacha | 22 |
| Orange Town | Buggy, 22 | la Función | 26 |
| Villa Syrup | Kuro, 26 | la Noche | 30 |
| El Cucharón Dorado | Don Krieg, 30 | la Armadura | 34 |
| Isla Conomi | Arlong, 34 | el Canal | 37 |
| Loguetown | Smoker, 37 | el Humo | 45 |
| Whiskey Peak | Mr. 5, 45 | la Pólvora | 49 |
| Little Garden | Mr. 3, 49 (dos fases) | la Cera | 53 |
| Isla de Drum | Wapol, 53 (tres formas) | el Invierno | 58 |
| Alabasta | Crocodile, 58 (dos fases) | la Arena | 59 |
| Jaya | Bellamy, 59 (dos fases) | el Resorte | 60 |
| Skypiea | Enel, 60 (dos fases) | el Trueno | 61 |
| Bastión Cormorán | Jonathan, 61 | el Baluarte | 62 |
| Praderas del Anillo | Foxy, 62 | la Pradera | 63 |
| Isla Duermevela | Tatsu, 63 (dos fases) | la Bruma | 64 |
| Cala del Temporal | Kibagaeru, 64 | la Tormenta | 65 |
| Cala del Temporal | Kuzan, 65 | la Escarcha | 66 |
| Puerto Azud | Franky, 66 | el Astillero | 66 |
| Puerto Azud | Lucci, 66 | la Paloma | 67 |
| Cabo Sentencia | Jabra, 67 (dos fases) | el Lobo | 67 |
| Cabo Sentencia | Lucci, 67 | el Fallo | 68 |
| Cabo Sentencia | Garp, 68 | el Abuelo | 68 |
| Isla Carámbano | Puzzle, 68 | el Fénix | 69 |
| Isla Carámbano | Accino, 69 (dos fases) | el Cazador | 69 |
| Isla Penumbra | Perona, 69 | la Aparición | 70 |
| Isla Penumbra | Moria, 70 (dos fases) | la Sombra | 70 |
| Balneario Coral | Doran, 70 | la Gema | 71 |
| Manglares Pompa | Duval, 71 | la Máscara | 71 |
| Manglares Pompa | Kizaru, 71 | el Destello | 72 |
| Isla Nenúfar | Hancock, 72 | Hancock | 74 |
| Bastión Cerrojo | Magellan, 74 (tres fases) | Magellan | 76 |
| Puerto Medialuna | Sengoku, 76 (dos fases) | Sengoku | 78 |
| Isla Dosvientos | Rayleigh, 78 | Rayleigh | 80 |
| Muelles Pompa | Caribou, 80 | Caribou | 82 |
| Arrecife Nácar | Hody, 82 (dos fases) | Hody | 84 |
| Isla Dosfilos | Caesar, 84 | Caesar | 86 |
| Isla Castañuela | Doflamingo, 86 | Doflamingo | 88 |
| Isla Lomoverde | Jack, 88 (dos fases) | Jack | 90 |
| Isla Merengue | Big Mom, 90 | Big Mom | 92 |
| Isla Concordia | Lucci, 92 | Lucci | 94 |
| Isla Farolillo | Kaido, 94 (dos fases) | Kaido | 96 |
| Isla Probeta | Saturn, 96 (dos fases) | Saturn | 98 |
| Isla Robledal | Loki, 98 (dos fases) | Loki | 100 |

- Un jefe vencido deja que su experiencia llegue hasta el nivel siguiente.
- Los tripulantes que no pelean reciben la mitad de la experiencia.
- Tras cada bandera hay un recuerdo en sepia: se pasa con A o B.
- A partir de la novena bandera, la ficha del capitán añade una segunda fila.
- Luffy cambia de forma en los niveles 20, 35, 50 y 65. Su muñeco del mapa cambia con él.
- El resto de la banda **evoluciona en el Nuevo Mundo**, entre los niveles 74 y 76.
- Luffy es de goma: los ataques de rayo no le hacen nada, en ninguna de sus formas.

## Ambiente de las islas

| Isla | Tiempo |
|---|---|
| Isla de Drum | Nieva |
| Alabasta | Viento con arena |
| Loguetown | Llueve |
| Las demás | Despejado |

El tiempo es solo decorado: no hace daño ni cambia nada en los combates. Además, en la calle los
vecinos pasean, los soldados patrullan, el mar se mueve y los barcos amarrados levantan espuma. Las farolas se
encienden de noche y el agua gira en el Monte Remolino (son adornos del propio juego).

## Los barcos amarrados

Cada puerto tiene el barco de su banda. Son modelos 3D con la forma de tus diseños: el casco, la
cubierta, los mástiles y las velas salen de la vista de lado de tus láminas. La barca de pesca es la
del juego. Se miran pulsando A desde el muelle o desde tu barca:

| Puerto | Barcos |
|---|---|
| Villa Foosha | Red Force (Shanks) y una barca de pesca |
| Shells Town y Loguetown | Buque de la Marina |
| Villa Syrup | Bezan Black (Kuro) |
| Baratie | Dreadnaught Sabre (Don Krieg), Sabagashira I, la barca de Mihawk y el barco de Fullbody |
| Isla Conomi | Shark Superb (Arlong) |
| Alabasta | Buque de la Marina |
| Jaya | Dos barcas de Mock Town |
| Orange Town y Whiskey Peak | Barca de pesca (provisional) |

**Me faltan láminas** del barco de Buggy, de Wapol, de Baroque Works (Crocodile) y del de Dorry y Brogy.
Si me las pasas, van a su puerto.

## Los fondos de combate

Donde tus láminas traen escenas de combate, el fondo sale de ellas (quitando personajes y marcadores):

| Sitio | Lámina |
|---|---|
| Villa Syrup | Usopp |
| Baratie | Sanji |
| Barco de Alvida | Zoro |
| Isla Conomi (Arlong Park) | Nami |
| Loguetown | Smoker |
| Alabasta | Fauna de Alabasta |
| Jaya (fuera) | Fauna de Jaya |
| Skypiea (fuera) | Escena del cielo de tu lámina de personajes |

En los demás sitios se ve el fondo original del juego (pradera, ciudad, montaña, bosque, nieve o
interior). Si me pasas escenas de esos sitios, las pongo.

## Evoluciones, estados y trajes

Cada cambio de aspecto es de una de estas tres clases:

| Clase | Cómo se consigue | Cuánto dura | ¿Da fuerza? |
|---|---|---|---|
| **Evolución** | Sola, al subir de nivel | Para siempre | Sí |
| **Estado** | Con la PULSERA, en mitad del combate | Hasta salir del combate | Sí |
| **Traje** | Con el BAÚL, cuando quieras | Hasta que lo cambies | No |

| Personaje | Evoluciones | Estados | Trajes |
|---|---|---|---|
| Luffy | GEAR 2 (20), GEAR 3 (35), GEAR 4 (50), GEAR 5 (65) | PESADILLA, VAPOR, NUBE, SIMIO | Invierno, desierto, Nuevo Mundo |
| Zoro | Nuevo Mundo (74) | ASURA, REY DEL INFIERNO | Invierno, desierto |
| Nami | Nuevo Mundo (75) | CLIMA-TACT | Invierno, desierto |
| Usopp | Nuevo Mundo (75) | SOGEKING, KABUTO | Invierno, desierto |
| Sanji | Nuevo Mundo (74) | DIABLE JAMBE, IFRIT JAMBE, RAID SUIT | Invierno, desierto |
| Chopper | Nuevo Mundo (75) | WALK, JUMPING, HEAVY, GUARD, HORN, ARM, MONSTER | Desierto |
| Robin, Franky, Brook | Nuevo Mundo (76) | — | — |

Los jefes que cambian de estado lo hacen solos, a mitad de su pelea:

| Jefe | Estados |
|---|---|
| Buggy | Normal, Bara Bara Festival, Mini Buggy |
| Smoker | Normal, humo en las piernas, cuerpo de humo |
| Mr. 3 | Normal, armadura de cera |
| Mr. 1, Ms. Doublefinger, Ms. Merry | Normal y su forma de fruta |
| Lassoo, Pell, Chaka | Normal y su otra forma |
| Bon Clay, Crocodile | Dos fases |
| Chess, Wapol | Chessmarimo y las formas de Wapol |

Kuro (mayordomo, garras, capitán), Don Krieg (armadura, náufrago) y Arlong (con la Kiribachi) tienen
en sus láminas atuendos o armas, no estados: en combate salen con su aspecto de pelea.

## El BAÚL (trajes)

Está en la MOCHILA, en el bolsillo de objetos clave. Úsalo y elige **NORMAL**, **INVIERNO**,
**DESIERTO** o **NUEVO MUNDO** (este solo cambia a Luffy): la banda se cambia al momento, en combate y en el mapa (en el mapa se ve a Luffy).
El traje de abrigo y el del desierto tapan el aspecto de los Gear; con NORMAL vuelven a verse.
Los estados de la PULSERA se ven siempre.

## La PULSERA (estados en combate)

Los personajes que no evolucionan pero tienen otros estados pueden activarlos en mitad del combate.

- La da Crocus, el farero de los Cabos Gemelos (la entrada a la Grand Line). Si ya habías pasado,
  vuelve a hablar con él.
- En el menú de LUCHAR pulsa **SELECT** varias veces: el botón VOLVER va diciendo el estado elegido
  (por ejemplo «PULSERA: ASURA»). Después elige el ataque.
- Solo salen los estados que el personaje ya puede usar a su nivel. Se puede ir directamente al más
  alto, o entrar en uno y cambiar a otro en un turno posterior.
- Antes de atacar cambia de dibujo y gana fuerza hasta que sale del combate. En cada combate la
  usa un solo personaje.

| Personaje | Estados y nivel desde el que se pueden usar |
|---|---|
| Zoro | ASURA (40), REY DEL INFIERNO (55) |
| Sanji | DIABLE JAMBE (40), IFRIT JAMBE (52), RAID SUIT (59) |
| Usopp | SOGEKING (40), KABUTO (54) |
| Nami | CLIMA-TACT con Zeus (40) |
| Chopper | WALK, JUMPING (desde que se une), HEAVY (52), GUARD (53), HORN (55), ARM (57), MONSTER (67) |
| Luffy | PESADILLA (70), VAPOR (95), NUBE (96), SIMIO (98) |

Cada estado sube unas cosas más que otras: GUARD aguanta, ARM pega, WALK es rápido.

## Little Garden

- Dorry y Brogy, los dos gigantes, acampan a los lados de la isla: se les puede retar, igual
  que a Miss Goldenweek, Mr. 5 y Miss Valentine. No son obligatorios.
- Los dinosaurios y demás fauna grande se ven en el mapa: háblales para combatir. En la
  hierba alta hay además combates al azar.
- El jefe es Mr. 3, junto al pedestal de cera. Al vencerlo se pone una armadura de cera y
  hay que ganarle otra vez.

## Isla de Drum

- Junto al muelle está Vivi, que cura a la banda. En el castillo, la Doctora Kureha también.
- Las aldeas son Bighorn (al oeste) y Cocoa Weed (al este del río helado). Se entra en la casa
  de Dalton, en la cabaña de Hiriluk y en la clínica del castillo.
- Dalton, los lapahn, el oso y el resto de animales y guardias se ven en el mapa: háblales
  para combatir. En la hierba nevada hay además combates al azar.
- Subiendo al castillo esperan Chess y Kuromarimo, que acaban fusionándose.
- El jefe es Wapol, en lo alto. Pelea en tres formas seguidas. Al vencerlo, **Chopper se une
  a la banda** en el nivel 52.

## Alabasta

- El recorrido va de abajo arriba: Nanohana (el puerto), el desierto, las ruinas de Erumalu,
  el puente sobre el río Sandora y Alubarna, la capital, con el palacio.
- Junto al puerto está Vivi, que cura a la banda.
- Se entra en la taberna de Nanohana (Ace), en el café del desierto (Bon Clay), en el casino
  Rain Dinners y en el salón del trono.
- Smoker, Ace, Bon Clay, los agentes de Baroque Works, Pell, Chaka y la fauna del desierto se
  ven en el mapa: háblales para combatir. En las manchas de matojos secos hay además combates
  al azar.
- El jefe es Crocodile, en el casino. Pelea en dos fases. Al vencerlo, **Robin se une a la
  banda**.
- La banda lleva como máximo seis: si ya van seis, el nuevo espera en el barco. Desde aquí, **Usopp
  hace los relevos** en cada isla donde está: pregunta uno a uno por quienes esperan y se elige quién se
  queda a bordo (el capitán no puede). Donde no está Usopp, lo ofrece quien os cura.
- A bordo también se entrena: quien entra llega, como poco, al nivel de quien se queda.

## Jaya

- Se desembarca en **Mock Town**, al oeste: el pub Pub and Pies (Teach), el bar Wild Cherry
  (Sarquiss y Bellamy) y el Hotel Tropical, donde curan a la banda. En el puerto, Chopper también
  cura y Usopp hace los relevos.
- Al este, en la costa, está la casa de Cricket, con Masira y Shoujou en la orilla.
- En medio queda la selva, con el pájaro del sur, un escarabajo enorme y reptiles. En las manchas
  de hierba alta hay combates al azar.
- El jefe es Bellamy, en el Wild Cherry. Pelea en dos fases.

## Skypiea

- **Angel Island**, al oeste: la plaza, la casa de Conis y Pagaya y los puestos. Chopper cura,
  Usopp hace los relevos y Nami os espera junto al puerto.
- Al norte, cruzando el puente de nubes, está la **aldea shandian**, con la choza del jefe.
- Al este está el **Upper Yard**: las cuatro pruebas (Satori y sus hermanos, Shura, Gedatsu y
  Ohm), Shandora, la ciudad de oro, y el Mirador de las Nubes.
- En las manchas de hierba alta salen al azar un camarón, un pez y un tiburón del cielo.
- El jefe es Enel, en el santuario de lo alto. Pelea en dos fases. Sus golpes con el bastón sí
  duelen a Luffy; sus rayos, no.

## Bastión Cormorán

La base de la Marina. Su plano es propio: una herradura de roca con la bocana al oeste, hecha con
piezas del juego. Los personajes, sus muñecos y los iconos de sus técnicas salen de tus láminas.

- En la dársena se desembarca. Al norte, subiendo la escalera, está el edificio de mando; alrededor,
  el taller de carpintería, el almacén del oro, el comedor, la enfermería, las literas y el calabozo.
- Chopper cura en la enfermería.
- Puedes retar a **Drake** y a **Shepherd** en la terraza, a los marinos de guardia y a los
  mecánicos.
- El jefe es el comandante de la base, **Jonathan**, en el edificio de mando. Con su bandera (el
  Baluarte) el tope sube a 62.

## Praderas del Anillo

Islotes de pasto en anillo alrededor de una laguna. El plano es propio, hecho con piezas del juego;
los personajes, sus muñecos y los iconos de sus técnicas salen de tus láminas.

- Al norte están la cabaña de Tonjit y Shelly y el cercado de los animales de patas largas.
- En la cancha del este se puede retar a **Hamburg**, **Pickles**, **Big Pan** y **Capote**.
- En la pista del sur, a **Porche** y a **Chiqi** (dos fases).
- El jefe es **Foxy**, en el camarote de su barco: se sube por la pasarela de la laguna. El barco es
  el barco grande del propio juego. Con su bandera (la Pradera) el tope sube a 63.

## Isla Duermevela

Una isla con niebla donde la gente sueña cosas raras. El plano es propio, hecho con piezas del
juego; los personajes, sus muñecos y los iconos de sus técnicas salen de tus láminas.

- Al sur, el pueblo con la plaza y la fuente, la posada de Lira (cura) y el telar de la tejedora.
- Chopper también cura, en la plaza.
- Al norte, una senda cruza el bosque hasta el palacio. Drim anda perdido por el camino.
- El jefe es **Tatsu**, el caballito que guarda recuerdos, en el santuario del palacio. Pelea en dos
  fases. Con su bandera (la Bruma) el tope sube a 64.

## Cala del Temporal

Una ensenada bajo la lluvia, de diseño propio y hecha con piezas del juego. Los personajes, sus
muñecos, sus sprites de combate y los nombres de sus técnicas salen de tus láminas.

- Junto al muelle están la banda (Chopper cura) y Porche, que pide ayuda.
- El barco de Foxy (el barco grande del propio juego) está tomado: en la pasarela hay una pirata,
  en la orilla otro puesto, y dentro de la cabina pelea **Kibagaeru** (bandera la Tormenta).
- En la gruta del farallón, al oeste, Foxy recibe a su manera: con su cangrejo de hierro.
- Al noreste, por el paso nevado, está el Cabo de la Escarcha: allí espera **Kuzan** (bandera la
  Escarcha). Es el combate más duro hasta ahora: pega fuerte con hielo, así que lleva a la banda
  curada.

## Puerto Azud (Water Seven)

Desde la Cala del Temporal, cruza el paso del este y baja por el hueco del arrecife sur: allí está **Puerto Azud**, una ciudad de
canales y puentes (nivel máximo 66).

- En el taller del sur espera **Franky** (bandera el Astillero, nivel 66; después, tope 66).
- En el despacho de la casa del astillero espera **Lucci** (bandera la Paloma, nivel 66, con segunda
  fase; después, tope 67). Cuidado con su Rankyaku.
- Más combates: Paulie y Kaku en el astillero, Kalifa en la puerta de la casa grande, Blueno en la
  taberna, y Wanze, Nero, T Bone y Jerry a lo largo del andén del tren.
- Chopper, junto al muelle, cura a la banda.


## Cabo Sentencia (Enies Lobby)

Desde Puerto Azud, navega hacia el oeste hasta **Cabo
Sentencia**, el patio de justicia de la Marina (nivel máximo 67).

- Ante el tribunal, pasado el puente del foso, espera **Jabra** (bandera el Lobo, nivel 67, con
  segunda forma; después, tope 67).
- En la pasarela del faro, al este, espera **Lucci** (bandera el Fallo, nivel 67, con forma híbrida;
  después, tope 68). Es el combate más duro hasta ahora: lleva a la banda completa.
- Más combates: Blueno y Fukurou en el patio, Kaku junto a la torre, Spandam en la sala de juicios,
  Kumadori en el cuartel y Kalifa en el archivo de la torre.
- Chopper, junto a la pasarela, cura a la banda.
- Del cuartel se sale por la escalera: camina hacia la derecha.
- Con la PULSERA, Chopper tiene un estado nuevo desde el nivel 63: **Monster Point**.


## La visita a Puerto Azud (después de Enies Lobby)

Cuando hayas ganado a Lucci en Cabo Sentencia, vuelve con el barco a **Puerto Azud**. En la plaza
junto al muelle está la Marina de permiso:

- **Garp** (bandera el Abuelo, nivel 68; después, tope 68). Sin esta bandera el mar no deja seguir
  más allá de Cabo Sentencia.
- **Koby**, **Helmeppo** y **Bogard** también quieren pelear.
- Al ganar a Garp, Franky tiene listo tu barco nuevo: el **Thousand Sunny**. Sal al agua desde el
  muelle y lo verás, también en la travesía entre islas.
- En ese momento **Franky se une a la banda** (nivel 67). Si en tu partida ya habías ganado a Garp
  antes de este parche, no llega solo.


## Isla Carámbano (Ice Hunter)

Desde Cabo Sentencia (ya con la bandera de Garp), sigue hacia el oeste hasta
**Isla Carámbano**: nieve, canales helados y un palacio al fondo (nivel máximo 69). Es una isla con
nombre y trazado propios.

- Junto al muelle está el barco del Fénix. Allí espera **Puzzle** (bandera el Fénix, nivel 68;
  después, tope 69). Se puede entrar en su camarote.
- Cruza el puente de hielo y el laberinto de canales hasta el palacio.
- La primera sala es una **pista de hielo**: al pisarlo resbalas hasta chocar con algo. Usa a los
  patinadores como tope para llegar a la puerta del fondo.
- En el salón de las banderas espera **Don Accino** (bandera el Cazador, nivel 69, con una segunda
  fase al rojo; después, tope 69). Solo pelea si ya has ganado a Puzzle.
- Más combates: Campacino, Brindo y el pingüino Domo en el exterior; Arbell, Salchow y Hockera en
  la pista.
- Chopper, junto al muelle, cura a la banda.


## Isla Penumbra (Thriller Bark)

Sigue al oeste de Isla Carámbano hasta **Isla Penumbra**, un barco tan grande que carga
con su propio bosque, cementerio, jardín y mansión, siempre en penumbra (nivel máximo 70). El
nombre y el trazado son propios.

- Se atraca por la popa. La banda espera junto al muelle y Chopper cura.
- En el bosque y el cementerio hay muertos con ganas de pelea: el espadachín, el capitán, el general
  de la señora, el perro de tres cabezas, el soldado y, leyendo aparte, **Kuma** (solo después de
  Moria).
- La **enfermería** del doctor, al sur del camino (Cindry).
- El **vestíbulo** de la mansión (Absalom y el samurái).
- El **cuarto de la dama**, la casa del jardín: **Perona** (bandera la Aparición, nivel 69; después,
  tope 70).
- La **azotea**, por la puerta de la torre: el gigante **Oars** y **Moria** (bandera la Sombra,
  nivel 70, con una segunda ronda; después, tope 70). Solo pelean si ya has ganado a Perona.
- Al ganar a Moria, **Brook se une a la banda**.
- Luffy gana un estado nuevo para la pulsera: **Luffy de Pesadilla** (desde el nivel 70).

## Balneario Coral (Spa Island)

Sigue al oeste de Isla Penumbra hasta el **Balneario Coral**, un recinto flotante con sus
piscinas, jardines y atracciones (nivel máximo 70). El nombre y el trazado son propios.

- Se atraca por el muelle de poniente. La banda espera junto al muelle y Chopper cura; en la
  **recepción** también curan.
- **Porche** y **Hamburg** hacen de monitores en las piscinas y en la pista (nivel 69).
- El **taller** de la cúpula: allí trabaja Sayo.
- La **carpa de los espejos**, al sur de la torre: **Foxy** (nivel 70).
- La **plataforma de actos**, por la puerta de la torre: **Doran** (bandera la Gema, nivel 70;
  después, tope 71).

## Manglares Pompa (Sabaody)

Sigue al oeste del Balneario Coral hasta **Manglares Pompa**: islotes con arboleda
unidos por pasarelas. El nombre y el trazado son propios.

- Se atraca por la pasarela de poniente. La banda espera en el primer islote y Chopper cura; al sur,
  en el **refugio**, también se descansa.
- **Cantina** (islote del centro): Shakky, **Rayleigh** y **Bonney**.
- **Casa de pujas** (noroeste): **Law**, **Bepo** y **Bege**.
- **Puesto de la Marina** (noreste).
- En las pasarelas buscan pelea **Kid**, **Killer**, **Urouge**, **Apoo**, **Hawkins**, **Drake**,
  **Sentomaru**, un **Pacifista**, **Hatchan** y **Motobaro** (niveles 70 y 71). Son combates sueltos, no hacen falta para seguir.
- Banderas: **Duval**, en el taller del sureste (la Máscara; después, tope 71), y **Kizaru**, en la
  plaza de levante (el Destello; después, tope 72). Kizaru no pelea hasta que caiga Duval.

## El viaje hasta la segunda muralla

Después de los Manglares Pompa, baja por el paso del oeste del arrecife sur. Todas estas islas tienen
nombre y trazado propios, hechos con piezas del juego; los personajes, sus muñecos, sus sprites de combate
y los nombres de sus técnicas salen de tus láminas. En todas hay una casa donde descansar.

- **Isla Nenúfar** (nivel 72): el jefe es **Hancock**. También pelean Sandersonia, Marigold, Marguerite, Kikyo, Bacura, Momonga.
- **Bastión Cerrojo** (nivel 74): el jefe es **Magellan**. También pelean Saldeath, Minotaurus, Sadi, Hannyabal, Shiryu, Jinbe, Ivankov, Inazuma.
- **Puerto Medialuna** (nivel 76): el jefe es **Sengoku**. También pelean Oars Jr., Vista, Jozu, Marco, Aokiji, Akainu, Mihawk, Doflamingo, Barbablanca.
- **Isla Dosvientos** (nivel 78): el jefe es **Rayleigh**. También pelean Bluejam, Porchemy, Dadan, Gorila, Gran León, Elefante.
- **Muelles Pompa** (nivel 80): el jefe es **Caribou**. También pelean Demalo.

## El Nuevo Mundo

Al este de los Muelles Pompa se abre la segunda muralla. El recorrido va primero hacia el oeste y, tras el
paso del extremo oeste, vuelve hacia el este por la franja de abajo.

- **Arrecife Nácar** (nivel 82): el jefe es **Hody**. También pelean Decken, Hyouzou, Zeo, Dosun, Daruma, Ikaros, Fukaboshi, Guardia, Surume, Neptune.
- **Isla Dosfilos** (nivel 84): el jefe es **Caesar**. También pelean Vergo, Monet, Smoker, Tashigi, Law, Kinemon, Brownbeard, Rock, Scotch, Smiley, Dragón, Breed.
- **Isla Castañuela** (nivel 86): el jefe es **Doflamingo**. También pelean Diamante, Pica, Lao G, Señor Pink, Machvise, Dellinger, Fujitora, Sabo, Cavendish, Bartolomeo, Chinjao, Hajrudin.
- **Isla Lomoverde** (nivel 88): el jefe es **Jack**. También pelean Inuarashi, Nekomamushi, Carrot, Pedro, Raizo, Sheepshead, Ginrummy, Shishilian.
- **Isla Merengue** (nivel 90): el jefe es **Big Mom**. También pelean Katakuri, Cracker, Smoothie, Perospero, Oven, Daifuku, Tamago, Judge, Reiju, Ichiji, Bege.
- **Isla Concordia** (nivel 92): el jefe es **Lucci**. También pelean Kaku, Karasu, Morley, Lindbergh, Belo Betty.
- **Isla Farolillo** (nivel 94): el jefe es **Kaido**. También pelean King, Queen, Who’s-Who, Black Maria, Ulti, Page One, Sasaki, Yamato, Marco, Kid, Denjiro.
- **Isla Probeta** (nivel 96): el jefe es **Saturn**. También pelean Mars, Warcury, Nusjuro, Ju Peter, S-Snake, S-Hawk, S-Bear, S-Shark, Kizaru, Bonney, Lucci.
- **Isla Robledal** (nivel 98): el jefe es **Loki**. También pelean Shamrock, Gunko, Killingham, Sommers, Gaban, Hajrudin, Ragnir.

## Islas de paso

No tienen bandera ni hacen falta para seguir: son aventuras sueltas.

- **Isla Escamas** (nivel 37): pelean Ryu, Eric, Nelson.
- **Isla Tresoficios** (nivel 57): pelean Dick.
- **Isla Cencerro** (nivel 58): pelean Moore.
- **Isla Engranaje** (nivel 59): pelean Wetton, Lake, Calabaza.
- **Isla Cascabullo** (nivel 97): pelean Jefe, Largo.
- **Isla Arcón** (nivel 42): pelean Gaimon, Richie, Buggy, Bogard.
