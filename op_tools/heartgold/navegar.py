#!/usr/bin/env python3
"""Navegar de isla a isla como con el Surf, viendo solo la balsa.

La balsa es el dibujo del usuario (graphics/field_effects/pics/onepiece/balsa.png) metido como
muñeco de 64x64 en el sitio del jugador surfeando; la montura azul del juego se deja sin dibujar.
Se sube pulsando A frente al agua y se baja solo al llegar a tierra.

    python3 navegar.py CARPETA_DE_POKEHEARTGOLD
"""
import json
import os
import sys

import numpy as np
from PIL import Image

from munecos import guardar16

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")


def cambiar(ruta, viejo, nuevo, veces=1):
    """Sustituye un trozo de un archivo del juego; si ya está hecho, no toca nada."""
    with open(ruta) as f:
        s = f.read()
    if viejo not in s and (not nuevo or nuevo in s):
        return
    if nuevo and viejo in nuevo and nuevo in s:
        return
    assert s.count(viejo) == veces, "no encuentro en %s: %r" % (ruta, viejo[:60])
    with open(ruta, "w") as f:
        f.write(s.replace(viejo, nuevo))


def encoger(cuadro, k, fondo):
    """Reduce un cuadro de 64x64 sin mezclar colores (en cada píxel gana el color que más ocupa,
    y el contorno oscuro no se pierde), sin mover la base ni el centro."""
    mapa, paleta = cuadro
    n = 4
    grande = np.repeat(np.repeat(mapa, n, 0), n, 1)
    ys, xs = np.nonzero(mapa != fondo)
    base, centro = (ys.max() + 1) * n, 32 * n
    fuera = np.full_like(mapa, fondo)
    oscuro = {c for c in np.unique(mapa) if c != fondo and sum(paleta[3 * int(c):3 * int(c) + 3]) < 240}
    paso = n / k
    for y in range(64):
        for x in range(64):
            y0 = base - (ys.max() + 1 - y) * paso
            x0 = centro + (x - 32) * paso
            trozo = grande[max(0, int(round(y0))):max(0, int(round(y0 + paso))),
                           max(0, int(round(x0))):max(0, int(round(x0 + paso)))]
            if not trozo.size:
                continue
            colores, veces = np.unique(trozo, return_counts=True)
            parte = dict(zip(colores.tolist(), (veces / trozo.size).tolist()))
            if 1 - parte.get(int(fondo), 0) < 0.5:
                continue
            negro = sum(parte.get(int(c), 0) for c in oscuro)
            candidatos = [c for c in parte if c != int(fondo) and (negro < 0.34 or c in oscuro)]
            fuera[y, x] = max(candidatos, key=parte.get)
    return fuera


def hoja_de_barco(dibujo, ruta, escala):
    """El formato de los muñecos grandes: 8 cuadros de 64x64 (arriba, abajo, izquierda, derecha;
    dos de cada). En el dibujo van: abajo 0-2, arriba 3-5, izquierda 6-8, derecha 9-11."""
    origen = Image.open(os.path.join(RAIZ, "graphics", "field_effects", "pics", "onepiece", dibujo + ".png"))
    im, paleta = np.array(origen), origen.getpalette()
    fondo = im[0, 0]
    cuadros = [encoger((im[64 * f:64 * f + 64], paleta), escala, fondo) for f in (3, 5, 0, 2, 6, 8, 9, 11)]
    hoja = np.concatenate(cuadros)
    usados = [c for c in np.unique(hoja) if c != fondo]
    assert len(usados) <= 15, "%s tiene demasiados colores: %d" % (dibujo, len(usados))
    idx = np.zeros(hoja.shape, np.uint8)
    for n, c in enumerate(usados):
        idx[hoja == c] = n + 1
    guardar16(idx, [tuple(paleta[3 * c:3 * c + 3]) for c in usados], ruta)


def instalar(phg):
    sprites = os.path.join(phg, "files", "fielddata", "field_sprites")
    meson = os.path.join(sprites, "meson.build")
    # la balsa ocupa el muñeco del jugador en barca; el Going Merry, el de la jugadora (que no se usa)
    # (a su tamaño de dibujo tapaban muelles y árboles: la balsa queda de dos casillas y el
    # Merry un poco más grande)
    # y el Thousand Sunny, el de la jugadora en bici (tampoco se usa)
    for dibujo, png, base, sprite, escala, antes in (
            ("balsa", "player_m_surf", "swimhero", "SWIMHERO", 0.82, "0x0E0 | (9 << 10)"),
            ("merry", "player_f_surf", "swimheroine", "SWIMHEROINE", 0.76, "0x0E0 | (9 << 10)"),
            ("sunny", "player_f_bike", "cycleheroine", "CYCLEHEROINE", 0.9, "0x081 | (6 << 10)")):
        hoja_de_barco(dibujo, os.path.join(sprites, "player", png + ".png"), escala)
        linea = "    { 'file' : 'player/%s.png', 'basename' : '%s' },\n" % (png, base)
        cambiar(meson, linea, "")
        cambiar(meson, "field_sprites_textures_64_px_single_palette = [\n",
                "field_sprites_textures_64_px_single_palette = [\n" + linea)
        # pasa a ser de los muñecos grandes (como los Pokémon gigantes)
        cambiar(os.path.join(phg, "asm", "overlay_01_sprite_data.s"),
                "SPRITE_%s, MMODEL_%s, %s" % (sprite, sprite, antes),
                "SPRITE_%s, MMODEL_%s, 0x208 | (20 << 10)" % (sprite, sprite))

    # la montura del Surf no se dibuja, y la balsa flota a ras de agua
    montura = os.path.join(phg, "asm", "overlay_01_021FE780.s")
    cambiar(montura, "\tadd r3, r1, #0\n\tadd r6, r0, #0\n\tldr r0, [r3]\n",
            "\tadd r3, r1, #0\n\tadd r6, r0, #0\n\tb _021FE9E6\n\tldr r0, [r3]\n")
    cambiar(montura, "\tlsl r0, r0, #0xe\n\tadd r1, r1, r0\n\tstr r1, [sp, #0x10]\n",
            "\tlsl r0, r0, #0xe\n\tstr r1, [sp, #0x10]\n")
    # y junto a tierra el dibujo se aparta hacia el agua (heartgold/navegar_op.c)
    cambiar(montura, "\tadd r1, sp, #0xc\n\tbl sub_0205F9A0\n", "\tadd r1, sp, #0xc\n\tbl OpBarco_Desplaza\n")
    cambiar(os.path.join(phg, "asm", "include", "overlay_01_021FE780.inc"),
            "#pragma once\n", "#pragma once\n.public OpBarco_Desplaza\n")

    # el barco corre con B, como el capitán en tierra
    cambiar(os.path.join(phg, "src", "player_move.c"),
            "MapObject_GetMetatileBehavior(playerMapObject), MOVEMENT_WALK_FAST_UP);",
            "MapObject_GetMetatileBehavior(playerMapObject), PlayerAvatar_IsRunButtonHeld(playerAvatar, newKeys) == TRUE ? MOVEMENT_WALK_FASTER_UP : MOVEMENT_WALK_FAST_UP);")

    # pulsar A frente al agua: sin medalla ni técnica
    cambiar(os.path.join(phg, "src", "field", "field_control.c"),
            "if (Field_PlayerCanSurfOnTile(fieldSystem->playerAvatar, standingTile, metatileBehavior) && PlayerProfile_TestBadgeFlag(profile, BADGE_FOG) && GetIdxOfFirstPartyMonWithMove(SaveArray_Party_Get(fieldSystem->saveData), MOVE_SURF) != 0xFF) {",
            "(void)profile; // One-Piecemon: para navegar no hace falta medalla ni técnica\n        if (Field_PlayerCanSurfOnTile(fieldSystem->playerAvatar, standingTile, metatileBehavior)) {")
    guion = os.path.join(phg, "files", "fielddata", "script", "scr_seq", "scr_seq_0146.s")
    cambiar(guion, "\tGetPartySlotWithMove VAR_SPECIAL_RESULT, MOVE_SURF\n\tCopyVar VAR_SPECIAL_x8004, VAR_SPECIAL_RESULT\n"
                   "\tBufferPartyMonNick 0, VAR_SPECIAL_RESULT\n\tNPCMsg msg_0211_00015\n\tCloseMsg\n\tSurf VAR_SPECIAL_x8004\n",
            "\tCloseMsg\n\tSurf VAR_SPECIAL_x8004\n")
    ruta = os.path.join(phg, "files", "msgdata", "msg", "msg_0211.json")
    with open(ruta) as f:
        d = json.load(f)
    m = d["messages"][14]
    assert m["id"] == "msg_0211_00014"
    for idioma in [k for k in m if k != "id"]:
        m[idioma] = ["El barco está listo.\n", "¿Zarpar? {YESNO 0}"]
    with open(ruta, "w") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)

    ruta = os.path.join(phg, "files", "msgdata", "msg", "msg_0191.json")
    with open(ruta) as f:
        d = json.load(f)
    for n, texto in ((46, "SÍ"), (47, "NO")):          # los botones de sí y no de la pantalla táctil
        d["messages"][n]["en_US"] = "{ALN_CENTER}" + texto
    with open(ruta, "w") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)

    scrcmd = os.path.join(phg, "src", "scrcmd_c.c")
    cambiar(scrcmd, "BOOL ScrCmd_Surf(ScriptContext *ctx) {\n    u16 partySlot = ScriptGetVar(ctx);\n"
                    "    int playerDirection = PlayerAvatar_GetFacingDirection(ctx->fieldSystem->playerAvatar);\n"
                    "    CallFieldTask_Surf(ctx->taskman, playerDirection, partySlot);\n",
            "void OpZarpar_Empezar(FieldSystem *fieldSystem, TaskManager *taskman);\n\n"
            "BOOL ScrCmd_Surf(ScriptContext *ctx) {\n    ScriptGetVar(ctx);\n"
            "    OpZarpar_Empezar(ctx->fieldSystem, ctx->taskman); // One-Piecemon: la balsa\n")

    # el agua que salpica al vadear sigue también al barco mientras está sobre el mar
    pasos = os.path.join(phg, "asm", "unk_0205FD20.s")
    cambiar(pasos, "\tadd r0, r1, #0\n\tbl MetatileBehavior_IsShallowWater\n\tcmp r0, #1\n\tbne _020603C6\n",
            "\tadd r0, r1, #0\n\tbl OpHayChapoteo\n\tcmp r0, #1\n\tbne _020603C6\n")
    cambiar(pasos, '\t.include "global.inc"\n', '\t.include "global.inc"\n\t.public OpHayChapoteo\n')

    avatar = os.path.join(phg, "src", "player_avatar.c")
    # con la bandera de Villa Syrup (la quinta) la balsa deja paso al Going Merry
    cambiar(avatar, "        case PLAYER_STATE_SURFING:\n            return SPRITE_SWIMHERO;\n",
            "        case PLAYER_STATE_SURFING:\n"
            "            if (Save_VarsFlags_CheckFlagInArray(Save_VarsFlags_Get(SaveData_Get()), 0x907)) {\n"
            "                return SPRITE_CYCLEHEROINE; // el Thousand Sunny, tras Post-Enies\n"
            "            }\n"
            "            return PlayerProfile_TestBadgeFlag(Save_PlayerData_GetProfile(SaveData_Get()), 4)\n"
            "                ? SPRITE_SWIMHEROINE : SPRITE_SWIMHERO;\n")
    with open(avatar) as f:
        s = f.read()
    if "OpZarpar" not in s:
        with open(os.path.join(RAIZ, "heartgold", "navegar_op.c")) as f:
            codigo = f.read()
        cabeceras = ['"save.h"', '"save_vars_flags.h"', '"constants/sndseq.h"', '"field/field_control.h"', '"field_bgm.h"', '"field_system.h"',
                     '"metatile_behavior.h"',
                     '"overlay_01_021F944C.h"', '"task.h"', '"unk_02062108.h"']
        s = s.replace('#include "unk_0205FD20.h"\n',
                      '#include "unk_0205FD20.h"\n' + "".join("#include %s\n" % c for c in cabeceras
                                                              if "#include %s\n" % c not in s))
        with open(avatar, "w") as f:
            f.write(s + codigo)
    print("balsa: se navega de isla a isla")


if __name__ == "__main__":
    instalar(sys.argv[1])
