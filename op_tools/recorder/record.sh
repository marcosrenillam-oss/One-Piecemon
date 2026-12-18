#!/bin/bash
# record.sh ROM SCRIPT OUT.mp4 [SHOTDIR]
set -e
DIR=$(cd "$(dirname "$0")" && pwd)
[ -x "$DIR/recorder" ] || gcc -O2 -o "$DIR/recorder" "$DIR/recorder.c" -lmgba
TMP=$(mktemp -d)
cp "$1" "$TMP/game.gba"
"$DIR/recorder" "$TMP/game.gba" "$2" "$TMP/v.raw" "$TMP/a.raw" "${4:-$TMP}"
ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb0 -s 240x160 -framerate 59.7275 -i "$TMP/v.raw" \
  -f s16le -ar 32768 -ac 2 -i "$TMP/a.raw" \
  -vf "scale=960:640:flags=neighbor" -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac -b:a 128k -shortest "$3"
rm -rf "$TMP"
