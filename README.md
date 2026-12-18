# One-Piecemon

Hack ROM de **Pokémon Esmeralda** convertido en un juego de **One Piece**, en español.
Juegas como Luffy desde Villa Foosha y sigues la historia del anime arco a arco. Navegas
entre islas con tu barco, reclutas a la tripulación (máximo 6 en el equipo) y "evolucionas"
a los personajes con sus Gears y formas.

> Proyecto fan sin ánimo de lucro. One Piece pertenece a Eiichiro Oda / Shueisha / Toei.
> Pokémon pertenece a Nintendo / Game Freak / The Pokémon Company.
> **Este repositorio nunca contiene ROMs**: solo código fuente.

## Base técnica

- Decompilación de Esmeralda con motor ampliado: [pokeemerald-expansion](https://github.com/rh-hideout/pokeemerald-expansion) **1.18.0**
  (el README original está en [`README_EXPANSION.md`](README_EXPANSION.md)).
- El juego se compila desde el código fuente: **no hace falta ninguna ROM para compilar**.
- La versión final se distribuirá como parche `.bps` para aplicar sobre una ROM limpia de
  **Pokémon Esmeralda (USA)**.

## Documentación del proyecto

| Documento | Contenido |
|---|---|
| [`docs/onepiece/DISENO.md`](docs/onepiece/DISENO.md) | Diseño del juego: equivalencias Pokémon → One Piece, tipos, reclutamiento, Gears |
| [`docs/onepiece/HOJA_DE_RUTA.md`](docs/onepiece/HOJA_DE_RUTA.md) | Fases y arcos, estado actual |
| [`docs/onepiece/GUIA_SPRITES.md`](docs/onepiece/GUIA_SPRITES.md) | Cómo editar y mejorar sprites |
| [`docs/onepiece/videos/`](docs/onepiece/videos/) | Vídeos de demostración de cada fase |

## Compilar (Linux / WSL)

```bash
sudo apt install build-essential binutils-arm-none-eabi gcc-arm-none-eabi libnewlib-arm-none-eabi libpng-dev python3
make -j$(nproc)
```

Resultado: `pokeemerald.gba` (no se sube al repositorio).

Si la primera compilación falla con `data/mining_minigame/enums.h: No such file`, es una
carrera de la compilación en paralelo. Ejecuta:

```bash
rm -f build/emerald/src/mining_minigame.d && make -j$(nproc)
```

## Grabar vídeos de prueba

`op_tools/recorder/` contiene un grabador sin pantalla basado en libmgba. Ejecuta un guion
de botones y genera un MP4:

```bash
sudo apt install libmgba-dev ffmpeg
op_tools/recorder/record.sh pokeemerald.gba op_tools/recorder/scripts/fase0.txt demo.mp4
```
