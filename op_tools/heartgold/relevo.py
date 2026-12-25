"""El relevo del barco: con la banda llena, quien se une espera en el barco (la caja del PC) y un
vigía del puerto deja cambiarlo por cualquiera de los que van contigo, menos Luffy.

    python3 relevo.py RUTA_DE_POKEHEARTGOLD
"""
import os
import re
import sys

LUFFY = ("BULBASAUR", "IVYSAUR", "VENUSAUR", "CHARMANDER", "CHARMELEON")

CODIGO = """
// One-Piecemon: el relevo del barco. modo 0: cuántos esperan (y el nombre del primero en el hueco 1
// de texto); modo 1: cambia el de la banda en "hueco" por el primero que espera.
static BOOL OpRelevo_Busca(PCStorage *pc, u32 *caja, u32 *sitio) {
    u32 b, s;

    for (b = 0; b < NUM_BOXES; b++) {
        for (s = 0; s < MONS_PER_BOX; s++) {
            if (PCStorage_GetMonDataByIndexPair(pc, b, s, MON_DATA_SPECIES_EXISTS, NULL)) {
                *caja = b;
                *sitio = s;
                return TRUE;
            }
        }
    }
    return FALSE;
}

BOOL ScrCmd_OpRelevo(ScriptContext *ctx) {
    FieldSystem *fsys = ctx->fieldSystem;
    u16 modo = ScriptGetVar(ctx);
    u16 hueco = ScriptGetVar(ctx);
    u16 *resultado = ScriptGetVarPointer(ctx);
    Party *party = SaveArray_Party_Get(fsys->saveData);
    PCStorage *pc = SaveArray_PCStorage_Get(fsys->saveData);
    Pokemon *entra;
    u32 caja, sitio;

    *resultado = 0;
    if (!OpRelevo_Busca(pc, &caja, &sitio)) {
        return FALSE;
    }
    if (modo == 0) {
        *resultado = 1;
        return FALSE;
    }
    if (hueco >= Party_GetCount(party)) {
        return FALSE;
    }
    switch (GetMonData(Party_GetMonByIndex(party, hueco), MON_DATA_SPECIES, NULL)) {
%(casos)s        *resultado = 2; // el capitán no se queda en tierra
        return FALSE;
    }
    entra = AllocMonZeroed(HEAP_ID_FIELD3);
    CopyBoxPokemonToPokemon(PCStorage_GetMonByIndexPair(pc, caja, sitio), entra);
    PCStorage_DeleteBoxMonByIndexPair(pc, caja, sitio);
    PCStorage_PlaceMonInBoxByIndexPair(pc, caja, sitio, Mon_GetBoxMon(Party_GetMonByIndex(party, hueco)));
    Party_SafeCopyMonToSlot_ResetAprijuiceModifiers(party, hueco, entra);
    Heap_Free(entra);
    *resultado = 1;
    return FALSE;
}
"""
INCLUDES = ["party.h", "pokemon.h", "pokemon_storage_system.h", "save_arrays.h", "constants/species.h"]


def _leer(*p):
    with open(os.path.join(*p)) as f:
        return f.read()


def _escribir(texto, *p):
    with open(os.path.join(*p), "w") as f:
        f.write(texto)


def instalar(phg):
    # quien se une con la banda llena va a la caja del PC en vez de perderse
    ruta = ("src", "script_pokemon_util.c")
    t = _leer(phg, *ruta)
    viejo = "        result = Party_AddMon(party, mon);\n        if (result) {"
    assert viejo in t
    t = t.replace(viejo, "        result = Party_AddMon(party, mon);\n"
                         "        if (!result) { // One-Piecemon: espera en el barco\n"
                         "            result = PCStorage_PlaceMonInFirstEmptySlotInAnyBox("
                         "SaveArray_PCStorage_Get(saveData), Mon_GetBoxMon(mon));\n"
                         "        }\n        if (result) {", 1)
    t = t.replace('#include "party.h"\n', '#include "party.h"\n#include "pokemon.h"\n'
                  '#include "pokemon_storage_system.h"\n#include "save_arrays.h"\n', 1)
    _escribir(t, phg, *ruta)

    ruta = ("src", "data", "fieldmap", "script_cmd_table.h")
    t = _leer(phg, *ruta)
    ini = t.index("gScriptCmdTable[] = {")
    fin = t.index("\n};", ini)
    cuerpo = re.sub(r"//[^\n]*|/\*.*?\*/", "", t[t.index("{", ini) + 1:fin], flags=re.S)
    opcode = sum(1 for x in cuerpo.split(",") if x.strip())
    t = t[:fin] + "\n    ScrCmd_OpRelevo," + t[fin:]
    ini = t.index("const ScrCmdFunc gScriptCmdTable[]")
    t = t[:ini] + "BOOL ScrCmd_OpRelevo(ScriptContext *ctx);\n\n" + t[ini:]
    _escribir(t, phg, *ruta)

    ruta = ("asm", "macros", "script.inc")
    t = _leer(phg, *ruta)
    fin = t.rindex("\t.endif // ASM_SCRIPT_INC") if "\t.endif // ASM_SCRIPT_INC" in t else t.rindex(".endif")
    macro = ("\t.macro OpRelevo modo, hueco, resultado\n\t.short %d\n\t.short \\modo\n\t.short \\hueco\n"
             "\t.short \\resultado\n\t.endm\n\n" % opcode)
    _escribir(t[:fin] + macro + t[fin:], phg, *ruta)

    ruta = ("src", "scrcmd_c.c")
    t = _leer(phg, *ruta)
    faltan = "".join('#include "%s"\n' % h for h in INCLUDES if '#include "%s"' % h not in t)
    primera = t.index("#include ")
    t = t[:primera] + faltan + t[primera:]
    t += CODIGO % dict(casos="".join("    case SPECIES_%s:\n" % e for e in LUFFY))
    _escribir(t, phg, *ruta)


if __name__ == "__main__":
    instalar(sys.argv[1])
    print("relevo del barco instalado")
