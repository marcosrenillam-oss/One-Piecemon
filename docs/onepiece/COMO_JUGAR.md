# Cómo jugar One-Piecemon (versión HeartGold: East Blue y Grand Line hasta Alabasta)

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
| Alabasta | Crocodile, 70 (dos fases) | 70 | 80 |

- Un jefe vencido deja que su experiencia llegue hasta el nivel siguiente.
- Los tripulantes que no pelean reciben la mitad de la experiencia.
- Tras cada bandera hay un recuerdo en sepia: se pasa con A o B.
- A partir de la novena bandera, la ficha del capitán añade una segunda fila.
- Luffy cambia de forma en los niveles 20, 35, 50 y 65, así que las cinco se ven con lo que hay
  hecho (el tope actual es 80). Su muñeco del mapa cambia con él.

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
