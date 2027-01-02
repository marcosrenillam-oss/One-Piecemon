#!/usr/bin/env bash
# Prepara el código de One-Piecemon (HeartGold): descarga pret/pokeheartgold en el commit
# fijado en BASE_COMMIT, copia encima nuestros cambios (overlay/) y genera los muñecos,
# los mapas y la gente. No hace falta la ROM original: el juego se compila desde el código.
#   heartgold/preparar.sh CARPETA        (por defecto ../pokeheartgold-op junto al repositorio)
#   cd CARPETA && make rom               (deja build/heartgold.us/pokeheartgold.us.nds)
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
DEST="${1:-$AQUI/../../pokeheartgold-op}"
BASE="$(cat "$AQUI/BASE_COMMIT")"
if [ ! -d "$DEST/.git" ]; then
    git init -q "$DEST"
    git -C "$DEST" remote add origin https://github.com/pret/pokeheartgold
fi
git -C "$DEST" fetch -q --depth 1 origin "$BASE"
git -C "$DEST" checkout -q -f "$BASE"
cp -r "$AQUI/overlay/." "$DEST/"
TOOLS="$AQUI/../op_tools/heartgold"
python3 "$TOOLS/munecos.py" "$DEST"
python3 "$TOOLS/mapas.py" "$DEST"
python3 "$TOOLS/gente.py" "$DEST"
python3 "$TOOLS/clima.py" "$DEST"
python3 "$TOOLS/navegar.py" "$DEST"
python3 "$TOOLS/combate.py" "$DEST"
python3 "$TOOLS/vestuario.py" "$DEST"
python3 "$TOOLS/pantalla.py" "$DEST"
python3 "$TOOLS/fondos.py" "$DEST"
python3 "$TOOLS/musica.py" "$DEST"
python3 "$TOOLS/duelos.py" "$DEST"
python3 "$TOOLS/viaje.py" "$DEST"
python3 "$TOOLS/relevo.py" "$DEST"
python3 "$TOOLS/refugio.py" "$DEST"
python3 "$TOOLS/objetos.py" "$DEST"
python3 "$TOOLS/restos.py" "$DEST"
python3 "$TOOLS/recuerdos.py" "$DEST"
python3 "$TOOLS/titulo.py" "$DEST"
python3 "$TOOLS/aligerar.py" "$DEST"
python3 "$TOOLS/motor.py" "$DEST"
echo "Listo en $DEST"
