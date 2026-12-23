#!/usr/bin/env bash
# Prepara el código de One-Piecemon (HeartGold): descarga pret/pokeheartgold en el commit
# fijado en BASE_COMMIT, copia encima nuestros cambios (overlay/) y regenera los gráficos
# que salen de las láminas. No hace falta la ROM original: el juego se compila desde el código.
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
python3 "$AQUI/../op_tools/heartgold/munecos.py" "$DEST"
echo "Listo en $DEST"
