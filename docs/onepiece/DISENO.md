# Documento de diseño: One-Piecemon

Documento vivo: se irá ajustando en cada fase.

## Idea

Un Pokémon Esmeralda donde todo es One Piece. Tiene los gráficos y la jugabilidad de Esmeralda,
y el mundo, la historia, los personajes y el texto de One Piece, todo en español. La historia sigue el
anime arco a arco. Al terminarla hay un *postgame* de mundo libre.

## Equivalencias Pokémon → One Piece

| Pokémon Esmeralda | One-Piecemon |
|---|---|
| Entrenador protagonista | **Luffy** (es a la vez el jugador y el primer miembro del equipo) |
| Pokémon | **Personajes** de One Piece (Luffy, Zoro, Nami, Usopp, Sanji…) |
| Equipo de 6 | **Tripulación activa** de máximo 6 |
| PC de Pokémon | **Bodega del barco**: los reclutados que no están en el equipo |
| Pokédex | **Libro de recompensas** (carteles de *Se busca* de personajes vistos y reclutados) |
| Medallas | **Carteles de recompensa** al derrotar al gran jefe de cada arco |
| Gimnasios | **Jefes de arco** (Morgan, Buggy, Kuro, Don Krieg, Arlong…) |
| Capturar con Poké Ball | **Reclutar**: tras vencer al personaje, completar una mini misión |
| Evolución | **Gears y formas** (Gear 2, 3, 4, 5, transformaciones, *Haki* despertado…) |
| Surf | **Navegar** en el barco (Bote → Going Merry → Thousand Sunny) |
| MO (Corte, Fuerza…) | Habilidades de la tripulación (Zoro corta, Luffy empuja rocas, Nami navega en tormentas…) |
| Pokémon salvajes | **Combates aleatorios** contra marines rasos, piratas de poca monta y bestias marinas, solo para ganar experiencia (no se reclutan) |
| Centro Pokémon | Taberna o restaurante (Makino, Baratie…) |
| Tienda | Tiendas de la isla |

## Combate

- Motor de combate de pokeemerald-expansion: ataques físicos y especiales separados, habilidades, objetos y estados modernos.
- **Tipos propuestos** (provisional, con su tabla de ventajas):
  - Goma, Espadachín, Combate, Fuego, Hielo, Electricidad, Humo/Logia, Zoan, Hombre-pez, Disparo/Francotirador, Haki, Marine
  - Las Logias son inmunes a golpes normales salvo con Haki, como en la serie.
- **Ataques propios** de cada personaje, reutilizando y adaptando las animaciones de Esmeralda:
  - Luffy: Pistola Goma Goma, Metralleta Goma Goma, Bazooka, Látigo…
  - Zoro: Oni Giri, Tatsu Maki, Santoryu…
- **Gears con desventajas** para que no ganes siempre:
  - Gear 2: más velocidad, pero pierde PS cada turno.
  - Gear 4: gran poder, pero queda agotado unos turnos al terminar.
  - Gear 5: muy fuerte, pero dura poco.
  - Se activan como cambio de forma en combate (estilo megaevolución) o con objetos de historia.

## Mundo

- Mapa dividido en **East Blue, West Blue, North Blue, South Blue, Grand Line (Paraíso y Nuevo Mundo)**, más Red Line, Calm Belt, etc.
- Cada isla tiene un mapa exterior y sus interiores (casas, tabernas, bases marines…), con los tilesets de Esmeralda adaptados.
- Entre islas se navega por el mar. Las rutas que no tocan todavía están bloqueadas por la historia (corrientes, Calm Belt, tormentas, marines…).
- **Postgame**: se quitan los bloqueos y se puede explorar libremente.

## Historia

Sigue el anime en orden. Cada arco es una "fase" de desarrollo (ver [HOJA_DE_RUTA.md](HOJA_DE_RUTA.md)).
Las escenas clave se cuentan con secuencias de eventos en el mapa, como en Pokémon (movimientos de
personajes, diálogos, fundidos, música), y textos propios en español.

## Arte

- Se usan los **gráficos de Esmeralda** (tilesets, interfaz, animaciones).
- Los sprites de personajes se hacen a partir de sprites de Esmeralda (mismo estilo y paleta) y se mejoran a mano.
  Ver [GUIA_SPRITES.md](GUIA_SPRITES.md).

## Plataformas

- Archivo `.gba`, distribuido como parche `.bps` sobre Esmeralda (USA).
- Jugable en emuladores (mGBA, VBA-M, RetroArch, móviles) y en 3DS (inyectando como Virtual Console o en forwarder `.cia`).
