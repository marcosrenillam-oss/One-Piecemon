"""El relevo del barco: con la banda llena, quien se une espera en el barco (la caja del PC) y un
vigía del puerto deja cambiarlo por cualquiera de los que van contigo, menos Luffy.

    python3 relevo.py RUTA_DE_POKEHEARTGOLD
"""
import os
import re
import sys

LUFFY = ("BULBASAUR", "IVYSAUR", "VENUSAUR", "CHARMANDER", "CHARMELEON")

CODIGO = """
// One-Piecemon: el relevo del barco. modo 0: ¿hay alguien esperando en el puesto "hueco"? (y su nombre,
// en el hueco 0 de texto); modo 1: el último ofrecido entra por el de la banda en "hueco".
static u32 sOpRelevoCaja, sOpRelevoSitio;

static BOOL OpRelevo_Busca(PCStorage *pc, u32 puesto) {
    u32 b, s;

    for (b = 0; b < NUM_BOXES; b++) {
        for (s = 0; s < MONS_PER_BOX; s++) {
            if (PCStorage_GetMonDataByIndexPair(pc, b, s, MON_DATA_SPECIES_EXISTS, NULL) && puesto-- == 0) {
                sOpRelevoCaja = b;
                sOpRelevoSitio = s;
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
    u32 nivel, exp;

    *resultado = 0;
    if (modo == 0) {
        if (OpRelevo_Busca(pc, hueco)) {
            MessageFormat **texto = FieldSysGetAttrAddr(fsys, SCRIPTENV_MESSAGE_FORMAT);
            BufferBoxMonNickname(*texto, 0, PCStorage_GetMonByIndexPair(pc, sOpRelevoCaja, sOpRelevoSitio));
            *resultado = 1;
        }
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
    CopyBoxPokemonToPokemon(PCStorage_GetMonByIndexPair(pc, sOpRelevoCaja, sOpRelevoSitio), entra);
    // a bordo también se entrena: entra, como poco, con el nivel de quien se queda
    nivel = GetMonData(Party_GetMonByIndex(party, hueco), MON_DATA_LEVEL, NULL);
    if (GetMonData(entra, MON_DATA_LEVEL, NULL) < nivel) {
        exp = GetMonExpBySpeciesAndLevel(GetMonData(entra, MON_DATA_SPECIES, NULL), nivel);
        SetMonData(entra, MON_DATA_EXPERIENCE, &exp);
        CalcMonLevelAndStats(entra);
        InitBoxMonMoveset(Mon_GetBoxMon(entra));
    }
    PCStorage_DeleteBoxMonByIndexPair(pc, sOpRelevoCaja, sOpRelevoSitio);
    PCStorage_PlaceMonInBoxByIndexPair(pc, sOpRelevoCaja, sOpRelevoSitio, Mon_GetBoxMon(Party_GetMonByIndex(party, hueco)));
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
