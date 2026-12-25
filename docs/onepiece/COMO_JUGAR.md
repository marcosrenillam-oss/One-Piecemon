# Cómo jugar One-Piecemon (versión HeartGold, East Blue)

El juego se reparte como **parche**: un archivo que solo contiene los cambios. La ROM no
se publica nunca.

## Qué necesitas

- Tu propia copia de **Pokémon HeartGold en inglés (EE. UU.)**, volcada de tu cartucho.
  Huella SHA-1: `4fcded0e2713dc03929845de631d0932ea2b5a37`. Con otra versión (la española,
  la europea o una ya modificada) el parche no se aplica.
- El archivo `one-piecemon-eastblue.xdelta`.

## Aplicar el parche

Con una aplicación gráfica de parches xdelta (por ejemplo, Delta Patcher): se elige la ROM
original, el archivo `.xdelta` y se pulsa el botón de aplicar.

Por línea de órdenes:

```bash
xdelta3 -d -s HeartGold.nds one-piecemon-eastblue.xdelta one-piecemon.nds
```

## Al jugar

- Empieza una **partida nueva**. Las partidas guardadas de versiones anteriores no sirven.
- Se ha probado en el emulador DeSmuME. En melonDS y en 3DS (por ejemplo, con TWiLight
  Menu++) no está probado.
- Se viaja con la balsa amarrada en cada puerto.
- A los jefes se les desafía hablando con ellos.
