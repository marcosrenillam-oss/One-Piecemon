# Cómo jugar One-Piecemon (versión HeartGold: East Blue y Grand Line hasta la Cala del Temporal)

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
- Para salir del East Blue, navega hacia el norte hasta el Monte Remolino y déjate llevar por
  la corriente: llegas al Cabo del Farero.
- En el Cabo del Farero empieza la Grand Line: navega hacia el este hasta que el juego
  pregunte «¿Poner rumbo a Whiskey Peak?». Para volver, navega hacia el oeste.
- Desde Whiskey Peak, con la bandera de Mr. 5, navega otra vez hacia el este para ir a Little
  Garden. Se desembarca en la cala del sur.
- Desde Little Garden, con la bandera de Mr. 3, navega hacia el este para ir a la Isla de
  Drum. Se desembarca en el muelle del sur.
- Desde la Isla de Drum, con la bandera de Wapol, navega hacia el este para ir a Alabasta. Se
  desembarca en el puerto de Nanohana, al sur.
- Desde Alabasta, con la bandera de Crocodile, navega hacia el este para ir a Jaya. Se
  desembarca en los muelles de Mock Town, al oeste.
- Desde Jaya, con la bandera de Bellamy, navega hacia el este para ir a Skypiea, la isla del
  cielo. Se desembarca en la Puerta del Cielo, al sur.
- Desde Skypiea, con la bandera de Enel, navega hacia el este para ir al Bastión Cormorán. Se
  desembarca en la dársena, dentro de la herradura de roca.
- Desde el Bastión Cormorán, con la bandera de Jonathan, navega hacia el este para ir a las
  Praderas del Anillo. Se desembarca al oeste.
- Desde las Praderas del Anillo, con la bandera de Foxy, navega hacia el este para ir a la Isla
  Duermevela. Se desembarca en el muelle del sur.
- Desde la Isla Duermevela, con la bandera de Tatsu, navega hacia el este para ir a la Cala del
  Temporal. Se desembarca en el muelle del oeste.
- A los jefes se les desafía hablando con ellos.

## Jefes, banderas y niveles

Cada jefe entrega una **bandera pirata**, que hace de medalla: sin ella la balsa no zarpa
hacia la isla siguiente. Las banderas se ven en la ficha del capitán. La banda no puede
pasar del nivel máximo de la isla (lo avisan el cartel del puerto y la llegada por mar):

| Isla | Jefe (y su nivel) | Nivel máximo | Al ganar su bandera |
|---|---|---|---|
| Villa Foosha | Higuma, 9 | 9 | 13 |
| Barco de Alvida | Alvida, 13 | 13 | 18 |
| Shells Town | Morgan, 18 | 18 | 22 |
| Orange Town | Buggy, 22 | 22 | 26 |
| Villa Syrup | Kuro, 26 | 26 | 30 |
| El Cucharón Dorado | Don Krieg, 30 | 30 | 34 |
| Isla Conomi | Arlong, 34 | 34 | 37 |
| Loguetown | Smoker, 37 | 37 | 45 |
| Whiskey Peak | Mr. 5, 45 | 45 | 52 |
| Little Garden | Mr. 3, 52 (dos fases) | 52 | 60 |
| Isla de Drum | Wapol, 60 (tres formas) | 60 | 70 |
| Alabasta | Crocodile, 70 (dos fases) | 70 | 72 |
| Jaya | Bellamy, 72 (dos fases) | 72 | 74 |
| Skypiea | Enel, 74 (dos fases) | 74 | 76 |
| Bastión Cormorán | Jonathan, 76 | 76 | 78 |
| Praderas del Anillo | Foxy, 78 | 78 | 80 |
| Isla Duermevela | Tatsu, 80 (dos fases) | 80 | 82 |
| Cala del Temporal (barco) | Kibagaeru, 82 | 84 | 84 |
| Cala del Temporal (cabo) | Kuzan, 84 | 84 | 86 |

- Un jefe vencido deja que su experiencia llegue hasta el nivel siguiente.
- Los tripulantes que no pelean reciben la mitad de la experiencia.
- Tras cada bandera hay un recuerdo en sepia: se pasa con A o B.
- A partir de la novena bandera, la ficha del capitán añade una segunda fila.
- Luffy cambia de forma en los niveles 20, 35, 50 y 65, así que las cinco se ven con lo que hay
  hecho (el tope actual es 86). Su muñeco del mapa cambia con él.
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
| Luffy | GEAR 2 (20), GEAR 3 (35), GEAR 4 (50), GEAR 5 (65) | — | Invierno, desierto |
| Zoro | — | ASURA, REY DEL INFIERNO | Invierno, desierto |
| Nami | — | CLIMA-TACT | Invierno, desierto |
| Usopp | — | SOGEKING, KABUTO | Invierno, desierto |
| Sanji | — | DIABLE JAMBE, IFRIT JAMBE, RAID SUIT | Invierno, desierto |
| Chopper | — | WALK, JUMPING, HEAVY, GUARD, HORN, ARM | Desierto |
| Robin | — | — | — |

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

Está en la MOCHILA, en el bolsillo de objetos clave. Úsalo y elige **NORMAL**, **INVIERNO** o
**DESIERTO**: la banda se cambia al momento, en combate y en el mapa (en el mapa se ve a Luffy).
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
| Zoro | ASURA (40), REY DEL INFIERNO (65) |
| Sanji | DIABLE JAMBE (40), IFRIT JAMBE (58), RAID SUIT (72) |
| Usopp | SOGEKING (40), KABUTO (62) |
| Nami | CLIMA-TACT con Zeus (40) |
| Chopper | WALK, JUMPING (desde que se une), HEAVY (58), GUARD (60), HORN (64), ARM (68) |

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
  a la banda** en el nivel 58.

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
- La banda lleva como máximo seis: si ya van seis, el nuevo espera en el barco. En el puerto,
  Usopp hace los relevos: se elige quién se queda a bordo (el capitán no puede).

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
  Baluarte) el tope sube a 78.

## Praderas del Anillo

Islotes de pasto en anillo alrededor de una laguna. El plano es propio, hecho con piezas del juego;
los personajes, sus muñecos y los iconos de sus técnicas salen de tus láminas.

- Al norte están la cabaña de Tonjit y Shelly y el cercado de los animales de patas largas.
- En la cancha del este se puede retar a **Hamburg**, **Pickles**, **Big Pan** y **Capote**.
- En la pista del sur, a **Porche** y a **Chiqi** (dos fases).
- El jefe es **Foxy**, en el camarote de su barco: se sube por la pasarela de la laguna. El barco es
  el barco grande del propio juego. Con su bandera (la Pradera) el tope sube a 80.

## Isla Duermevela

Una isla con niebla donde la gente sueña cosas raras. El plano es propio, hecho con piezas del
juego; los personajes, sus muñecos y los iconos de sus técnicas salen de tus láminas.

- Al sur, el pueblo con la plaza y la fuente, la posada de Lira (cura) y el telar de la tejedora.
- Chopper también cura, en la plaza.
- Al norte, una senda cruza el bosque hasta el palacio. Drim anda perdido por el camino.
- El jefe es **Tatsu**, el caballito que guarda recuerdos, en el santuario del palacio. Pelea en dos
  fases. Con su bandera (la Bruma) el tope sube a 82.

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

Desde la Cala del Temporal, sal por levante con el barco. El mar lleva a **Puerto Azud**, una ciudad de
canales y puentes (nivel máximo 87).

- En el taller del sur espera **Franky** (bandera el Astillero, nivel 86; después, tope 87).
- En el despacho de la casa del astillero espera **Lucci** (bandera la Paloma, nivel 87, con segunda
  fase; después, tope 88). Cuidado con su Rankyaku.
- Más combates: Paulie y Kaku en el astillero, Kalifa en la puerta de la casa grande, Blueno en la
  taberna, y Wanze, Nero, T Bone y Jerry a lo largo del andén del tren.
- Chopper, junto al muelle, cura a la banda.


## Cabo Sentencia (Enies Lobby)

Desde Puerto Azud, sal por levante con el barco (rodea el andén del tren). El mar lleva a **Cabo
Sentencia**, el patio de justicia de la Marina (nivel máximo 89).

- Ante el tribunal, pasado el puente del foso, espera **Jabra** (bandera el Lobo, nivel 88, con
  segunda forma; después, tope 89).
- En la pasarela del faro, al este, espera **Lucci** (bandera el Fallo, nivel 89, con forma híbrida;
  después, tope 90). Es el combate más duro hasta ahora: lleva a la banda completa.
- Más combates: Blueno y Fukurou en el patio, Kaku junto a la torre, Spandam en la sala de juicios,
  Kumadori en el cuartel y Kalifa en el archivo de la torre.
- Chopper, junto a la pasarela, cura a la banda.
- Del cuartel se sale por la escalera: camina hacia la derecha.
- Con la PULSERA, Chopper tiene un estado nuevo desde el nivel 80: **Monster Point**.


## La visita a Puerto Azud (después de Enies Lobby)

Cuando hayas ganado a Lucci en Cabo Sentencia, vuelve con el barco a **Puerto Azud**. En la plaza
junto al muelle está la Marina de permiso:

- **Garp** (bandera el Abuelo, nivel 90; después, tope 91). Sin esta bandera el mar no deja seguir
  más allá de Cabo Sentencia.
- **Koby**, **Helmeppo** y **Bogard** también quieren pelear.
- Al ganar a Garp, Franky tiene listo tu barco nuevo: el **Thousand Sunny**. Sal al agua desde el
  muelle y lo verás, también en la travesía entre islas.
- En ese momento **Franky se une a la banda** (nivel 89). Si en tu partida ya habías ganado a Garp
  antes de este parche, no llega solo.


## Isla Carámbano (Ice Hunter)

Desde Cabo Sentencia (ya con la bandera de Garp), sal por levante con el barco. El mar lleva a
**Isla Carámbano**: nieve, canales helados y un palacio al fondo (nivel máximo 92). Es una isla con
nombre y trazado propios.

- Junto al muelle está el barco del Fénix. Allí espera **Puzzle** (bandera el Fénix, nivel 91;
  después, tope 92). Se puede entrar en su camarote.
- Cruza el puente de hielo y el laberinto de canales hasta el palacio.
- La primera sala es una **pista de hielo**: al pisarlo resbalas hasta chocar con algo. Usa a los
  patinadores como tope para llegar a la puerta del fondo.
- En el salón de las banderas espera **Don Accino** (bandera el Cazador, nivel 92, con una segunda
  fase al rojo; después, tope 93). Solo pelea si ya has ganado a Puzzle.
- Más combates: Campacino, Brindo y el pingüino Domo en el exterior; Arbell, Salchow y Hockera en
  la pista.
- Chopper, junto al muelle, cura a la banda.


## Isla Penumbra (Thriller Bark)

Sal de Isla Carámbano por levante. El mar lleva a **Isla Penumbra**, un barco tan grande que carga
con su propio bosque, cementerio, jardín y mansión, siempre en penumbra (nivel máximo 94). El
nombre y el trazado son propios.

- Se atraca por la popa. La banda espera junto al muelle y Chopper cura.
- En el bosque y el cementerio hay muertos con ganas de pelea: el espadachín, el capitán, el general
  de la señora, el perro de tres cabezas, el soldado y, leyendo aparte, **Kuma** (solo después de
  Moria).
- La **enfermería** del doctor, al sur del camino (Cindry).
- El **vestíbulo** de la mansión (Absalom y el samurái).
- El **cuarto de la dama**, la casa del jardín: **Perona** (bandera la Aparición, nivel 93; después,
  tope 94).
- La **azotea**, por la puerta de la torre: el gigante **Oars** y **Moria** (bandera la Sombra,
  nivel 94, con una segunda ronda; después, tope 95). Solo pelean si ya has ganado a Perona.
- Al ganar a Moria, **Brook se une a la banda**.
- Luffy gana un estado nuevo para la pulsera: **Luffy de Pesadilla** (desde el nivel 94).

## Balneario Coral (Spa Island)

Sal de Isla Penumbra por levante. El mar lleva al **Balneario Coral**, un recinto flotante con sus
piscinas, jardines y atracciones (nivel máximo 95). El nombre y el trazado son propios.

- Se atraca por el muelle de poniente. La banda espera junto al muelle y Chopper cura; en la
  **recepción** también curan.
- **Porche** y **Hamburg** hacen de monitores en las piscinas y en la pista (nivel 93).
- El **taller** de la cúpula: allí trabaja Sayo.
- La **carpa de los espejos**, al sur de la torre: **Foxy** (nivel 94).
- La **plataforma de actos**, por la puerta de la torre: **Doran** (bandera la Gema, nivel 95;
  después, tope 96).

## Manglares Pompa (Sabaody)

Sal del Balneario Coral por levante. El mar lleva a **Manglares Pompa**: islotes con arboleda
unidos por pasarelas. El nombre y el trazado son propios. Es la última isla por ahora.

- Se atraca por la pasarela de poniente. La banda espera en el primer islote y Chopper cura; al sur,
  en el **refugio**, también se descansa.
- **Cantina** (islote del centro): Shakky, **Rayleigh** y **Bonney**.
- **Casa de pujas** (noroeste): **Law**, **Bepo** y **Bege**.
- **Puesto de la Marina** (noreste).
- En las pasarelas buscan pelea **Kid**, **Killer**, **Urouge**, **Apoo**, **Hawkins**, **Drake**,
  **Sentomaru**, un **Pacifista**, **Hatchan** y **Motobaro** (niveles 95 y 96). Son combates sueltos, no hacen falta para seguir.
- Banderas: **Duval**, en el taller del sureste (la Máscara; después, tope 97), y **Kizaru**, en la
  plaza de levante (el Destello; después, tope 98). Kizaru no pelea hasta que caiga Duval.
