#!/usr/bin/env python3
"""El BAÚL: la ropa de invierno (Drum), de desierto (Alabasta) y del Nuevo Mundo que hay en las láminas del usuario.

Se usa desde la mochila (se recibe solo, también en partidas ya guardadas: munecos.py). El traje elegido cambia el dibujo de combate de la banda y el muñeco de Luffy.
Hay tres cosas distintas y cada una funciona a su manera:
  - evolución (Gear de Luffy): sube sola por nivel y no vuelve atrás;
  - estado (pulsera, pulsera.py): se activa en un combate y se quita al acabar;
  - traje (este archivo): se pone y se quita cuando se quiera, sin cambiar la fuerza.
"""
import json
import os
import re
import sys

import numpy as np
from PIL import Image

import combate_sprites as CS
from combate import _narc, EVOLUCIONA

# el objeto ocupa el hueco de un objeto clave que aquí no existe, con el dibujo del estuche de moda
OBJETO, NUMERO = "ITEM_AZURE_FLUTE", 455
VAR = "VAR_UNK_4160"
TRAJES = ("NORMAL", "INVIERNO", "DESIERTO", "NUEVO MUNDO")

# (traje, hueco del dibujo, personajes que lo usan, clave del recorte)
# Los huecos no pueden ser especies con formas propias (como la 201): el juego no miraría ahí.
ROPA = (
    (1, 202, ("BULBASAUR", "IVYSAUR", "VENUSAUR", "CHARMANDER", "CHARMELEON"), "luffy_inv"),
    (1, 203, ("BEEDRILL",), "zoro_inv"),
    (1, 204, ("PIDGEY",), "nami_inv"),
    (1, 205, ("PIDGEOTTO",), "usopp_inv"),
    (1, 206, ("PIDGEOT",), "sanji_inv"),
    (2, 207, ("BULBASAUR", "IVYSAUR", "VENUSAUR", "CHARMANDER", "CHARMELEON"), "luffy_des"),
    (2, 208, ("BEEDRILL",), "zoro_des"),
    (2, 209, ("PIDGEY",), "nami_des"),
    (2, 210, ("PIDGEOTTO",), "usopp_des"),
    (2, 211, ("PIDGEOT",), "sanji_des"),
    (2, 212, ("MEOWTH",), "chopper_des"),
    # el del Nuevo Mundo es solo de Luffy: los demás cambian de aspecto al evolucionar (combate.NUEVO_MUNDO)
    (3, 491, ("BULBASAUR", "IVYSAUR", "VENUSAUR", "CHARMANDER", "CHARMELEON"), "luffy_32"),
)
ROPA = tuple((t, n, q + tuple(EVOLUCIONA[e] for e in q if e in EVOLUCIONA), c) for t, n, q, c in ROPA)


def dibujos(phg):
    """Los dibujos de combate de cada traje, en huecos de especies que aquí no salen."""
    ruta, alturas, fnt = _narc(phg, "files/poketool/pokegra/height.narc")
    for _, n, _, clave in ROPA:
        CS.guardar(phg, n, clave, "base", 72)
        carpeta = os.path.join(phg, "files", "poketool", "pokegra", "pokegra", "%04d" % n, "male")
        abajo = {}
        for cara in ("front", "back"):
            a = np.array(Image.open(os.path.join(carpeta, cara + ".png")))[:, :CS.LADO]
            abajo[cara] = CS.LADO - 1 - int(np.nonzero((a != 0).any(1))[0].max())
        for k, cara in enumerate(("back", "back", "front", "front")):
            alturas[4 * n + k] = bytes([abajo[cara]])
    open(ruta, "wb").write(__import__("nsbmd").narc_escribir(alturas, fnt))


def _cambia(ruta, viejo, nuevo):
    s = open(ruta).read()
    if nuevo in s:
        return
    assert s.count(viejo) == 1, (ruta, viejo)
    open(ruta, "w").write(s.replace(viejo, nuevo))


def codigo(phg):
    """El juego busca los dibujos de un personaje en el hueco de su traje."""
    ruta = os.path.join(phg, "src", "pokemon.c")
    s = open(ruta).read()
    if "OpTraje_Dibujo" not in s:
        ramas = ""
        for traje in (1, 2, 3):
            casos = "".join("".join("        case SPECIES_%s:\n" % e for e in quien) + "            return %d;\n" % n
                            for t, n, quien, _ in ROPA if t == traje)
            ramas += "    if (*traje == %d) {\n        switch (species) {\n%s        }\n    }\n" % (traje, casos)
        funcion = ("\n// One-Piecemon: el traje elegido en el BAÚL (vestuario.py)\n"
                   "u16 OpTraje_Dibujo(u16 species);\n"
                   "u16 OpTraje_Dibujo(u16 species) {\n"
                   "    u16 *traje = Save_VarsFlags_GetVarAddr(Save_VarsFlags_Get(SaveData_Get()), %s);\n" % VAR
                   + ramas + "    return species;\n}\n")
        firmas = (
            "void GetMonSpriteCharAndPlttNarcIdsEx(PokepicTemplate *pokepicTemplate, u16 species, u8 gender, "
            "u8 whichFacing, u8 shiny, u8 form, u32 personality) {\n",
            "u8 GetMonPicHeightBySpeciesGenderForm(u16 species, u8 gender, u8 whichFacing, u8 form, u32 pid) {\n"
            "#pragma unused(pid)\n    NarcId narcId;\n    s32 fileId;\n    u8 ret;\n",
        )
        for firma in firmas:
            assert s.count(firma) == 1, firma
            s = s.replace(firma, firma + "\n    species = OpTraje_Dibujo(species);\n")
        i = s.index(firmas[0])
        s = s[:i] + funcion.lstrip("\n") + "\n" + s[i:]
        cabeceras = "".join('#include "%s"\n' % h for h in ("save.h", "save_vars_flags.h", "constants/vars.h")
                            if '#include "%s"' % h not in s)
        i = s.index("\n#include ") + 1
        s = s[:i] + cabeceras + s[i:]
        open(ruta, "w").write(s)


def _mensajes(phg, numero, cambios=None, nuevos=()):
    ruta = os.path.join(phg, "files", "msgdata", "msg", "msg_%s.json" % numero)
    d = json.load(open(ruta))
    for i, texto in (cambios or {}).items():
        d["messages"][i]["en_US"] = texto
    ids = []
    for texto in nuevos:
        ids.append("msg_%s_%05d" % (numero, len(d["messages"])))
        d["messages"].append({"id": ids[-1], "en_US": texto})
    json.dump(d, open(ruta, "w"), ensure_ascii=False, indent=2)
    return ids


def guion(phg):
    """El menú del baúl, como un guion más de los comunes (banco 0003). Devuelve su número."""
    ruta = os.path.join(phg, "files", "fielddata", "script", "scr_seq", "scr_seq_0003.s")
    s = open(ruta).read()
    numero = len(re.findall(r"^\s*ScrDef ", s, re.M))
    if "_baul" in s:
        return 2000 + numero - 1
    pregunta, = _mensajes(phg, "0040", nuevos=("¿Qué ropa os ponéis?",))
    opciones = _mensajes(phg, "0191", nuevos=TRAJES)
    etiqueta = "scr_seq_0003_%03d" % numero
    s = s.replace("\tScrDefEnd", "\tScrDef %s\n\tScrDefEnd" % etiqueta, 1)
    cuerpo = ["", etiqueta + ":", "\tPlaySE SEQ_SE_DP_SELECT", "\tLockAll", "\tNPCMsg %s" % pregunta,
              "\tTouchscreenMenuHide", "\tMenuInitStdGmm 1, 1, 0, 1, VAR_SPECIAL_RESULT"]
    cuerpo += ["\tMenuItemAdd %s, 255, %d" % (m, k) for k, m in enumerate(opciones)]
    cuerpo += ["\tMenuExec", "\tTouchscreenMenuShow", "\tCloseMsg", "\tSwitch VAR_SPECIAL_RESULT"]
    cuerpo += ["\tCase %d, _baul%d" % (k, k) for k in range(len(TRAJES))]
    cuerpo += ["\tGoTo _baulfin", ""]
    for k in range(len(TRAJES)):
        cuerpo += ["_baul%d:" % k, "\tSetVar %s, %d" % (VAR, k), "\tGoTo _baulponte", ""]
    # navegando o en bici no se toca el muñeco: cambiará al volver a andar
    cuerpo += ["_baulponte:", "\tPlaySE SEQ_SE_DP_KIRAKIRA",
               "\tGetPlayerState VAR_SPECIAL_x8004",
               "\tCompare VAR_SPECIAL_x8004, 0", "\tGoToIfNe _baulfin",
               "\tSetAvatarBits PLAYER_TRANSITION_WALKING", "\tUpdateAvatarState", "",
               "_baulfin:", "\tReleaseAll", "\tEnd", "", ""]
    fin = s.rindex("\t.balign")
    s = s[:fin] + "\n".join(cuerpo) + s[fin:]
    open(ruta, "w").write(s)
    return 2000 + numero


def objeto(phg, numero_guion):
    ruta = os.path.join(phg, "src", "field_use_item.c")
    s = open(ruta).read()
    if "OpBaul" not in s:
        decl = "static void ItemMenuUseFunc_OpBaul(struct ItemMenuUseData *data, const struct ItemCheckUseData *dat2);\n"
        tabla = "static const struct ItemUseFuncDat sItemFieldUseFuncs[] = {\n"
        assert s.count(tabla) == 1
        s = s.replace(tabla, decl + "\n" + tabla)
        i = s.index(tabla)
        j = s.index("\n};\n", i)
        cuantas = len(re.findall(r"^    \{ ", s[i:j], re.M))
        s = s[:j] + "\n    { ItemMenuUseFunc_OpBaul,      NULL,                         NULL                        }," + s[j:]
        despues = "static void ItemMenuUseFunc_HealingItem(struct ItemMenuUseData *data, const struct ItemCheckUseData *dat2) {"
        assert s.count(despues) >= 1
        k = s.rindex(despues)
        s = s[:k] + ("// One-Piecemon: el BAÚL abre su menú de trajes (vestuario.py)\n" + decl.rstrip(";\n") + " {\n"
                     "#pragma unused(dat2)\n"
                     "    ExitMenuAndJumpToAlphChamberReaction(data, dat2, %d);\n}\n\n" % numero_guion) + s[k:]
        open(ruta, "w").write(s)
    else:
        cuantas = None

    ruta = os.path.join(phg, "files", "itemtool", "itemdata", "item_data.csv")
    lineas = open(ruta).read().split("\n")
    cabecera = lineas[0].split(",")
    for i, linea in enumerate(lineas):
        if linea.startswith(OBJETO + ","):
            campos = linea.split(",")
            campos[cabecera.index("prevent_toss")] = "true"
            campos[cabecera.index("selectable")] = "false"
            campos[cabecera.index("fieldPocket")] = "POCKET_KEY_ITEMS"
            if cuantas is not None:
                campos[cabecera.index("fieldUseFunc")] = str(cuantas)
            lineas[i] = ",".join(campos)
    open(ruta, "w").write("\n".join(lineas))

    _mensajes(phg, "0221", {NUMERO: ["El baúl de la ropa del barco.\n", "Úsalo para cambiar de traje:\n",
                                     "invierno, desierto o Nuevo Mundo."]})
    _mensajes(phg, "0222", {NUMERO: "BAÚL"})
    _mensajes(phg, "0223", {NUMERO: "un {COLOR 255}BAÚL{COLOR 0}"})
    _mensajes(phg, "0224", {NUMERO: "BAÚLES"})

    ruta = os.path.join(phg, "src", "item.c")
    s = open(ruta).read()
    linea = re.search(r"\[%s\] = \{[^}]*\}" % OBJETO, s)
    estuche = "NARC_item_icon_item_icon_675_NCGR, NARC_item_icon_item_icon_676_NCLR"
    nueva = re.sub(r"NARC_item_icon_item_icon_\d+_NCGR, NARC_item_icon_item_icon_\d+_NCLR", estuche, linea[0])
    open(ruta, "w").write(s.replace(linea[0], nueva))


def main(phg):
    dibujos(phg)
    codigo(phg)
    objeto(phg, guion(phg))
    print("baúl: %d dibujos de traje" % len(ROPA))


if __name__ == "__main__":
    main(sys.argv[1])
