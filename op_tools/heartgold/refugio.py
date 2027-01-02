"""El final del juego: fichar rivales, la isla donde se pasean y las rondas del Corro.

Con la última bandera ganada, cualquier rival vencido acepta la revancha; si pierde, se une a la banda (o
espera a bordo, si ya sois seis). En la Isla Sobremesa (arcos/a48.py) se pasean hasta catorce de los fichados,
elegidos al azar cada vez que se llega, y el juez del Corro monta rondas de cuatro combates seguidos.

gente.py usa `Guiones`; `instalar`, después de relevo.py, mete el código en el juego (orden OpRival)."""
import os
import re

import banderas

ISLA, JUEZ, MARCA = "sobremesa", "pirata_b", 77
ULTIMA = "FLAG_OP_%03d" % (200 + len(banderas.NOMBRES) - 1)     # gente.bandera_de_paso del último jefe
TRAMOS = [("EAST BLUE", 7, 12000, ("RARE_CANDY", 1)),      # nombre, jefe que la abre, berries, objeto
          ("GRAND LINE", 30, 30000, ("RARE_CANDY", 2)),
          ("NUEVO MUNDO", 44, 60000, ("PP_MAX", 1))]
CHARLAS = ["Aquí se duerme de maravilla.", "¿Quién friega hoy? Yo no.", "He visto un pez con bigote. Lo juro.",
           "Estoy entrenando. Con la mirada.", "El cocinero me debe un postre.", "¿Echamos una siesta estratégica?",
           "Hoy el mar huele a aventura.", "Me he perdido dos veces en esta plaza.",
           "Si hay cena, avisa. Si hay pelea, no.", "Este banco es mío. Lo pone debajo."]


def fichables():
    """[(especie, muñeco, tramo, es jefe)]: todos los rivales con nombre propio del mapa."""
    import gente
    out = {}
    fuera = {u[1] for u in gente.UNE.values()}
    for clave, m in gente.MAPAS.items():
        for quien, c in m.get("combates", {}).items():
            if c[0] in out or c[0] in fuera or quien not in gente.MUNECO:
                continue
            k = gente.NUMERO_DE_JEFE.get(quien)
            nivel = banderas.TOPES[k] if k is not None else c[1]
            tramo = 0 if nivel <= banderas.TOPES[7] else 1 if nivel <= 71 else 2
            out[c[0]] = (c[0], gente.MUNECO[quien], tramo, int(k is not None), int(quien in _gigantes()))
    return list(out.values())


def _gigantes():
    import munecos
    return munecos.GIGANTES


class Guiones:
    def __init__(self, p):
        self.p = p                                            # puerto.Guiones: di, da, nuevo, fuente…

    def pregunta(self, texto, no):
        return ("\tNPCMsg %s\n\tYesNo VAR_SPECIAL_RESULT\n\tCloseMsg\n\tCompare VAR_SPECIAL_RESULT, 1\n\tGoToIfEq %s\n"
                % (self.p.mensaje(texto if isinstance(texto, list) else [texto]), no))

    def lucha(self, pierde):
        import duelos
        return ("\tPlayBGM SEQ_GS_EYE_ROCKET\n" + duelos.libre() + "\tCheckBattleWon VAR_SPECIAL_RESULT\n"
                "\tCompare VAR_SPECIAL_RESULT, 0\n\tGoToIfEq %s\n" % pierde)

    def une(self, etiqueta):
        """El último rival preparado (su especie, en VAR_SPECIAL_x8005) entra en la banda."""
        return ("\tOpRival 5, VAR_SPECIAL_x8005, 0, VAR_SPECIAL_x8006\n"
                "\tGetPartyCount VAR_TEMP_x4001\n"
                "\tGiveMon VAR_SPECIAL_x8005, VAR_SPECIAL_x8006, 0, 0, 0, VAR_SPECIAL_RESULT\n"
                "\tOpRival 5, VAR_SPECIAL_x8005, 0, VAR_SPECIAL_x8006\n"
                "\tPlayFanfare SEQ_ME_POKEGET\n\tNPCMsg %s\n\tWaitFanfare\n\tWaitButton\n\tCloseMsg\n"
                "\tCompare VAR_TEMP_x4001, 6\n\tGoToIfLt %s\n" % (self.p.mensaje(["¡{STRVAR_1 1, 0, 0} se une a la banda!"]), etiqueta)
                + self.p.di(["Como ya sois seis, esperará a", "bordo y en la Isla Sobremesa."]))

    def revancha(self, nombre, especie, pierde):
        """Detrás del saludo de un rival ya vencido. Acaba el guion."""
        fin = "%s_ya_vale" % nombre
        return ("\tGoToIfUnset %s, %s\n" % (ULTIMA, fin) + self.pregunta("¿Echamos la revancha?", fin)
                + "\tSetVar VAR_SPECIAL_x8005, SPECIES_%s\n\tOpRival 0, VAR_SPECIAL_x8005, 10, VAR_SPECIAL_RESULT\n" % especie
                + self.lucha(nombre + "_pierde") + "\tHealParty\n"
                + "\tOpRival 1, VAR_SPECIAL_x8005, 0, VAR_SPECIAL_RESULT\n\tCompare VAR_SPECIAL_RESULT, 1\n\tGoToIfEq %s\n" % fin
                + self.une(fin) + "%s:\n" % fin + self.p.FIN)

    def paseante(self):
        """Quien ya es de la banda, en la isla: charla, subir al barco o un combate de práctica."""
        n = self.p.nuevo()
        s = ("%s:\n\tPlaySE SEQ_SE_DP_SELECT\n\tLockAll\n\tFacePlayer\n\tOpRival 2, 0, 0, VAR_SPECIAL_x8005\n"
             "\tRandom VAR_SPECIAL_RESULT, %d\n" % (n, len(CHARLAS)))
        for k in range(1, len(CHARLAS)):
            s += "\tCompare VAR_SPECIAL_RESULT, %d\n\tGoToIfEq %s_c%d\n" % (k, n, k)
        for k, c in enumerate(CHARLAS):
            s += ("%s_c%d:\n" % (n, k) if k else "") + self.p.di(["{STRVAR_1 1, 0, 0}:", c]) + "\tGoTo %s_sigue\n" % n
        s += ("%s_sigue:\n\tOpRival 3, VAR_SPECIAL_x8005, 0, VAR_SPECIAL_RESULT\n\tCompare VAR_SPECIAL_RESULT, 0\n"
              "\tGoToIfEq %s_pelea\n" % (n, n) + self.pregunta(["¿Entra {STRVAR_1 1, 0, 0}", "en la banda?"], n + "_pelea")
              + self.p.di("¿Quién se queda en la isla?")
              + "\tFadeScreen 6, 1, 0, RGB_BLACK\n\tWaitFade\n\tPartySelectUI\n\tGetPartySelection VAR_SPECIAL_x8001\n"
                "\tRestoreOverworld\n\tFadeScreen 6, 1, 1, RGB_BLACK\n\tWaitFade\n\tCompare VAR_SPECIAL_x8001, 255\n"
                "\tGoToIfEq %s_fin\n\tOpRelevo 1, VAR_SPECIAL_x8001, VAR_SPECIAL_RESULT\n\tCompare VAR_SPECIAL_RESULT, 2\n"
                "\tGoToIfEq %s_capitan\n" % (n, n) + self.p.di("¡Hecho! Banda renovada.") + "%s_fin:\n" % n + self.p.FIN
              + "%s_capitan:\n" % n + self.p.di("¡El capitán no se queda en tierra!") + self.p.FIN
              + "%s_pelea:\n" % n + self.pregunta("¿Un combate de práctica?", n + "_fin")
              + "\tOpRival 0, VAR_SPECIAL_x8005, 10, VAR_SPECIAL_RESULT\n" + self.lucha(n + "_pierde")
              + "\tHealParty\n" + self.p.di("¡Buen combate!") + self.p.FIN
              + "%s_pierde:\n\tHealParty\n" % n + self.p.di("Otro día sale mejor.") + self.p.FIN)
        self.p.fuente.append(s)
        return n

    def juez(self):
        """Las rondas del Corro: cuatro combates sin curarse, el último contra un jefe."""
        p, n = self.p, self.p.nuevo()
        opciones = [t[0] for t in TRAMOS] + ["RIVAL SORPRESA", "NADA"]
        s = ("%s:\n\tPlaySE SEQ_SE_DP_SELECT\n\tLockAll\n\tFacePlayer\n\tNPCMsg %s\n\tTouchscreenMenuHide\n"
             "\tMenuInit 1, 1, 0, 1, VAR_SPECIAL_RESULT\n" % (n, p.mensaje(["Juez: Bienvenidos al Corro.", "¿Qué os preparo?"]))
             + "".join("\tMenuItemAdd %s, 255, %d\n" % (p.mensaje([t]), k) for k, t in enumerate(opciones))
             + "\tMenuExec\n\tTouchscreenMenuShow\n\tCloseMsg\n"
             + "".join("\tCompare VAR_SPECIAL_RESULT, %d\n\tGoToIfEq %s_r%d\n" % (k, n, k) for k in range(4))
             + p.di("Juez: Aquí estaremos.") + p.FIN)
        for k, (titulo, jefe, berries, objeto) in enumerate(TRAMOS):
            s += ("\n%s_r%d:\n\tGoToIfUnset FLAG_OP_%03d, %s_luego\n" % (n, k, 200 + jefe, n)
                  + p.di("Juez: Cuatro seguidos y sin curaros. ¡Al centro!"))
            for paso in range(4):
                s += ("\tOpRival 4, %d, %d, VAR_SPECIAL_x8005\n" % (k, paso)
                      + p.di(["Juez: Combate %d de 4." % (paso + 1), "¡Sale {STRVAR_1 1, 0, 0}!"]) + self.lucha(n + "_pierde"))
            s += "\tHealParty\n" + p.di("Juez: ¡Ronda ganada! Esto es vuestro.") + p.da(berries) + p.da(*objeto) + p.FIN
        s += ("\n%s_r3:\n\tGoToIfUnset %s, %s_luego\n" % (n, ULTIMA, n)
              + "\tOpRival 4, 4, 0, VAR_SPECIAL_x8005\n\tCompare VAR_SPECIAL_x8005, 0\n\tGoToIfEq %s_todos\n" % n
              + p.di(["Juez: Alguien os busca.", "¡Es {STRVAR_1 1, 0, 0}!"]) + self.lucha(n + "_pierde") + "\tHealParty\n"
              + self.une(n + "_fin") + "%s_fin:\n" % n + p.FIN
              + "\n%s_todos:\n" % n + p.di("Juez: No queda nadie. ¡Están todos contigo!") + p.FIN
              + "\n%s_luego:\n" % n + p.di("Juez: Todavía no. Vuelve con más banderas.") + p.FIN
              + "\n%s_pierde:\n\tHealParty\n" % n + p.di("Juez: ¡Hasta aquí! Os hemos curado. Otra vez será.") + p.FIN)
        p.fuente.append(s)


CODIGO = """
// One-Piecemon: los rivales del final del juego (op_tools/heartgold/refugio.py)
typedef struct OpFicha {
    u16 especie, muneco;
    u8 tramo, jefe, grande;
} OpFicha;

static const OpFicha sOpFichas[] = {
%(fichas)s};

#define OP_PASEANTES 14

static u16 sOpRivalEspecie;
static u8 sOpRivalNivel;
static u16 sOpRivalUltimos[3];

// la gente que se pasea por la isla: el mapa trae los sitios (marcados) y aquí se pone a quién
void OpRefugio_Gente(FieldSystem *fieldSystem, ObjectEvent *gente, u32 *cuantos) {
    u16 libres[NELEMS(sOpFichas)];
    u32 i, n = 0, grandes = 0;
    Pokedex *dex = Save_Pokedex_Get(fieldSystem->saveData);

    for (i = 0; i < NELEMS(sOpFichas); i++) {
        if (Pokedex_CheckMonCaughtFlag(dex, sOpFichas[i].especie)) {
            libres[n++] = i;
        }
    }
    for (i = 0; i < *cuantos;) {
        if (gente[i].param[2] != %(marca)d) {
            i++;
            continue;
        }
        while (n) {
            u32 k = LCRandom() %% n;
            u32 cual = libres[k];
            libres[k] = libres[--n];
            if (sOpFichas[cual].grande && grandes++) { // los enormes, de uno en uno
                continue;
            }
            gente[i].spriteId = sOpFichas[cual].muneco;
            gente[i].param[2] = 0;
            break;
        }
        if (gente[i].param[2] == %(marca)d) {
            gente[i] = gente[--*cuantos];
        } else {
            i++;
        }
    }
}

// el equipo del rival preparado con OpRival, en lugar del que diga la lista de combates
BOOL OpRival_Monta(Party *party, enum HeapID heapID) {
    Pokemon *mon;

    if (sOpRivalEspecie == 0) {
        return FALSE;
    }
    mon = AllocMonZeroed(heapID);
    CreateMon(mon, sOpRivalEspecie, sOpRivalNivel, 22, FALSE, 0, OT_ID_RANDOM_NO_SHINY, 0);
    Party_AddMon(party, mon);
    Heap_Free(mon);
    sOpRivalEspecie = 0;
    return TRUE;
}

static u32 OpRival_Nivel(FieldSystem *fsys, int extra) {
    Party *party = SaveArray_Party_Get(fsys->saveData);
    int i, nivel, mayor = 5;

    for (i = 0; i < Party_GetCount(party); i++) {
        nivel = GetMonData(Party_GetMonByIndex(party, i), MON_DATA_LEVEL, NULL);
        mayor = nivel > mayor ? nivel : mayor;
    }
    mayor += extra;
    return mayor > 100 ? 100 : mayor < 5 ? 5 : mayor;
}

static u32 OpRival_Busca(FieldSystem *fsys, u32 tramo, u32 paso) {
    Pokedex *dex = Save_Pokedex_Get(fsys->saveData);
    u16 libres[NELEMS(sOpFichas)];
    u32 i, n = 0;

    for (i = 0; i < NELEMS(sOpFichas); i++) {
        const OpFicha *f = &sOpFichas[i];
        if (tramo == 4 ? !Pokedex_CheckMonCaughtFlag(dex, f->especie)
                       : f->tramo == tramo && f->jefe == (paso == 3) && f->especie != sOpRivalUltimos[0]
                    && f->especie != sOpRivalUltimos[1] && f->especie != sOpRivalUltimos[2]) {
            libres[n++] = f->especie;
        }
    }
    if (n == 0) {
        return 0;
    }
    i = libres[LCRandom() %% n];
    sOpRivalUltimos[paso %% 3] = i;
    return i;
}

static void OpRival_Nombra(FieldSystem *fsys, u32 especie) {
    MessageFormat **texto = FieldSysGetAttrAddr(fsys, SCRIPTENV_MESSAGE_FORMAT);
    BufferSpeciesName(*texto, 0, especie);
}

static BOOL OpRival_EnLaCaja(PCStorage *pc, u32 especie) {
    u32 b, s;

    for (b = 0; b < NUM_BOXES; b++) {
        for (s = 0; s < MONS_PER_BOX; s++) {
            if (PCStorage_GetMonDataByIndexPair(pc, b, s, MON_DATA_SPECIES, NULL) == especie) {
                sOpRelevoCaja = b;
                sOpRelevoSitio = s;
                return TRUE;
            }
        }
    }
    return FALSE;
}

BOOL ScrCmd_OpRival(ScriptContext *ctx) {
    static const s8 sExtra[] = { -3, -2, -1, 2 };
    FieldSystem *fsys = ctx->fieldSystem;
    u16 modo = ScriptGetVar(ctx);
    u16 a = ScriptGetVar(ctx);
    u16 b = ScriptGetVar(ctx);
    u16 *resultado = ScriptGetVarPointer(ctx);
    u32 i;

    switch (modo) {
    case 0: // prepara el combate con la especie a, b - 10 niveles por encima del mayor de los tuyos
        sOpRivalEspecie = a;
        *resultado = sOpRivalNivel = OpRival_Nivel(fsys, b - 10);
        break;
    case 1: // ¿es ya de la banda?
        *resultado = Pokedex_CheckMonCaughtFlag(Save_Pokedex_Get(fsys->saveData), a);
        break;
    case 2: { // ¿quién es este?
        LocalMapObject **quien = FieldSysGetAttrAddr(fsys, SCRIPTENV_LAST_INTERACTED);
        u32 muneco = MapObject_GetSpriteID(*quien);
        *resultado = 0;
        for (i = 0; i < NELEMS(sOpFichas); i++) {
            if (sOpFichas[i].muneco == muneco && (*resultado == 0 || Pokedex_CheckMonCaughtFlag(Save_Pokedex_Get(fsys->saveData), sOpFichas[i].especie))) {
                *resultado = sOpFichas[i].especie;
            }
        }
        OpRival_Nombra(fsys, *resultado);
        break;
    }
    case 3: // ¿espera a bordo?
        *resultado = OpRival_EnLaCaja(SaveArray_PCStorage_Get(fsys->saveData), a);
        break;
    case 4: // uno al azar del tramo a (4: cualquiera que no sea de la banda) para el combate b
        *resultado = OpRival_Busca(fsys, a, b);
        if (*resultado) {
            sOpRivalEspecie = *resultado;
            sOpRivalNivel = OpRival_Nivel(fsys, a == 4 ? 0 : sExtra[b]);
            OpRival_Nombra(fsys, *resultado);
        }
        break;
    case 5: // su nombre y el nivel con el que entra
        OpRival_Nombra(fsys, a);
        *resultado = OpRival_Nivel(fsys, -3);
        break;
    }
    return FALSE;
}
"""
INCLUDES = ["map_events_internal.h", "map_object.h", "math_util.h", "party.h", "pokedex.h", "pokemon.h", "save_arrays.h",
            "constants/species.h", "constants/sprites.h"]


def _edita(ruta, *cambios):
    with open(ruta) as f:
        s = f.read()
    for viejo, nuevo in cambios:
        assert s.count(viejo) == 1, (ruta, viejo[:70], s.count(viejo))
        s = s.replace(viejo, nuevo)
    with open(ruta, "w") as f:
        f.write(s)


def orden_nueva(phg, nombre, *parametros):
    """Añade una orden de guion al final de la tabla del juego, con su macro."""
    ruta = os.path.join(phg, "src", "data", "fieldmap", "script_cmd_table.h")
    with open(ruta) as f:
        t = f.read()
    ini = t.index("gScriptCmdTable[] = {")
    fin = t.index("\n};", ini)
    cuerpo = re.sub(r"//[^\n]*|/\*.*?\*/", "", t[t.index("{", ini) + 1:fin], flags=re.S)
    opcode = sum(1 for x in cuerpo.split(",") if x.strip())
    t = t[:fin] + "\n    ScrCmd_%s," % nombre + t[fin:]
    ini = t.index("const ScrCmdFunc gScriptCmdTable[]")
    with open(ruta, "w") as f:
        f.write(t[:ini] + "BOOL ScrCmd_%s(ScriptContext *ctx);\n\n" % nombre + t[ini:])
    ruta = os.path.join(phg, "asm", "macros", "script.inc")
    with open(ruta) as f:
        t = f.read()
    marca = "\t.endif // ASM_SCRIPT_INC" if "\t.endif // ASM_SCRIPT_INC" in t else ".endif"
    fin = t.rindex(marca)
    macro = "\t.macro %s %s\n\t.short %d\n%s\t.endm\n\n" % (
        nombre, ", ".join(parametros), opcode, "".join("\t.short \\%s\n" % p for p in parametros))
    with open(ruta, "w") as f:
        f.write(t[:fin] + macro + t[fin:])


def instalar(phg):
    """Después de relevo.py, que trae las variables de quién espera a bordo."""
    import arcos
    fichas = fichables()
    orden_nueva(phg, "OpRival", "modo", "a", "b", "resultado")
    ruta = os.path.join(phg, "src", "scrcmd_c.c")
    with open(ruta) as f:
        t = f.read()
    assert "sOpRelevoCaja" in t
    primera = t.index("#include ")
    t = t[:primera] + "".join('#include "%s"\n' % h for h in INCLUDES if '#include "%s"' % h not in t) + t[primera:]
    protos = ("void OpRefugio_Gente(FieldSystem *fieldSystem, ObjectEvent *gente, u32 *cuantos);\n"
              "BOOL OpRival_Monta(Party *party, enum HeapID heapID);\nBOOL ScrCmd_OpRival(ScriptContext *ctx);\n")
    t += "\n" + protos + CODIGO % dict(marca=MARCA, fichas="".join("    { SPECIES_%s, %s, %d, %d, %d },\n" % f for f in fichas))
    with open(ruta, "w") as f:
        f.write(t)
    _edita(os.path.join(phg, "src", "map_events.c"),
           ("static void MapEvents_ReadFromNarc(MapEvents *events, u32 mapno);\n",
            "static void MapEvents_ReadFromNarc(MapEvents *events, u32 mapno);\n"
            "void OpRefugio_Gente(FieldSystem *fieldSystem, ObjectEvent *gente, u32 *cuantos);\n"),
           ("    MapEvents_ComputeRamHeader(work->mapEvents);\n",
            "    MapEvents_ComputeRamHeader(work->mapEvents);\n    if (mapno == %s) { // One-Piecemon\n"
            "        OpRefugio_Gente(work, work->mapEvents->object_events, &work->mapEvents->num_object_events);\n    }\n"
            % arcos.POR_CLAVE[ISLA].hueco["mapa"]))
    _edita(os.path.join(phg, "src", "map_events.c"),
           ('#include "map_object.h"\n', '#include "map_object.h"\n#include "constants/maps.h"\n'))
    _edita(os.path.join(phg, "src", "trainer_data.c"),
           ("void CreateNPCTrainerParty(BattleSetup *enemies, int partyIndex, enum HeapID heapID) {\n",
            "BOOL OpRival_Monta(Party *party, enum HeapID heapID);\n\n"
            "void CreateNPCTrainerParty(BattleSetup *enemies, int partyIndex, enum HeapID heapID) {\n"),
           ("    Party_InitWithMaxSize(enemies->party[partyIndex], PARTY_SIZE);\n",
            "    Party_InitWithMaxSize(enemies->party[partyIndex], PARTY_SIZE);\n"
            "    if (OpRival_Monta(enemies->party[partyIndex], heapID)) { // One-Piecemon\n        return;\n    }\n"))
    print("refugio: %d rivales que se pueden fichar" % len(fichas))


if __name__ == "__main__":
    import sys
    instalar(sys.argv[1])
