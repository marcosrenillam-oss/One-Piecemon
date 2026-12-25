#!/usr/bin/env python3
"""Pantalla de título propia: arriba el mar, la balsa y el rótulo ONE-PIECEMON; abajo «Pulsa
START». Sustituye al título y a la intro originales.

Dibujos propios (rótulo, isla y timón) y la balsa del dibujo del usuario. Va después de viaje.py.

    python3 titulo.py CARPETA_DE_POKEHEARTGOLD     # la instala
    python3 titulo.py vista SALIDA.png             # solo la vista previa
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fondos
import nsbmd
import viaje

FUENTE = viaje.FUENTE
MADERA, VETA, CANTO = (150, 96, 56), (124, 76, 44), (72, 44, 24)
ORO, LUZ, TINTA = (248, 196, 64), (252, 232, 152), (56, 32, 20)


def _texto(d, xy, texto, f, color, borde, grosor=1):
    x, y = xy
    for dx in range(-grosor, grosor + 1):
        for dy in range(-grosor, grosor + 1):
            d.text((x + dx, y + dy), texto, font=f, fill=borde)
    d.text((x, y), texto, font=f, fill=color)


def rotulo():
    """Un tablón de madera con el nombre, y a lo lejos una isla con molinos."""
    im = Image.new("RGBA", (256, 256))
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    # la isla, pequeña, en el horizonte
    d.pieslice((182, 102, 250, 134), 180, 360, fill=(96, 168, 88), outline=(64, 128, 72))
    d.line((176, 118, 254, 118), fill=(236, 214, 150), width=2)
    fondos.molino(d, 200, 101, 12, 0.4)
    fondos.molino(d, 228, 99, 14, 1.1)
    for x in (188, 212, 236):
        fondos.casa(d, x, 117, 9, 6, (240, 226, 196), (200, 84, 56), (160, 64, 40))
    # el tablón, colgado de dos cabos
    for x in (36, 219):
        d.line((x, 0, x, 14), fill=CANTO, width=2)
    d.rounded_rectangle((8, 10, 247, 52), 6, fill=MADERA, outline=CANTO, width=3)
    for y in (22, 34, 43):
        d.line((12, y, 243, y), fill=VETA)
    for x, y in ((16, 18), (239, 18), (16, 44), (239, 44)):
        d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=LUZ, outline=CANTO)
    f = ImageFont.truetype(FUENTE, 24)
    nombre = "ONE-PIECEMON"
    ancho = int(d.textlength(nombre, font=f))
    assert ancho <= 232, "el rótulo no cabe: %d" % ancho
    _texto(d, (128 - ancho // 2, 17), nombre, f, ORO, TINTA, 2)
    f = ImageFont.truetype(FUENTE, 10)
    sub = "El Mar del Este"
    ancho = int(d.textlength(sub, font=f))
    d.rectangle((128 - ancho // 2 - 8, 52, 128 + ancho // 2 + 8, 66), fill=(56, 148, 140), outline=CANTO)
    d.text((128 - ancho // 2, 53), sub, font=f, fill=(250, 248, 236))
    return im


def pergamino():
    """El fondo de abajo: un pergamino con un timón."""
    im = Image.new("RGB", (256, 192), (236, 214, 160))
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    d.rectangle((2, 2, 253, 189), outline=(120, 84, 48), width=3)
    d.rectangle((7, 7, 248, 184), outline=(176, 136, 88))
    cx, cy = 128, 76
    for k in range(8):
        a = k * math.pi / 4
        x, y = cx + math.cos(a) * 54, cy + math.sin(a) * 54
        d.line((cx, cy, x, y), fill=(120, 76, 44), width=7)
        d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(150, 96, 56), outline=(84, 64, 40))
    d.ellipse((cx - 38, cy - 38, cx + 38, cy + 38), outline=(84, 64, 40), width=11)
    d.ellipse((cx - 36, cy - 36, cx + 36, cy + 36), outline=(150, 96, 56), width=7)
    d.ellipse((cx - 11, cy - 11, cx + 11, cy + 11), fill=(248, 196, 64), outline=(84, 64, 40), width=2)
    f = ImageFont.truetype(FUENTE, 9)
    aviso = "Proyecto de aficionados, no oficial"
    d.text((128 - int(d.textlength(aviso, font=f)) // 2, 170), aviso, font=f, fill=(120, 84, 48))
    return im.convert("RGBA")


def pulsa():
    """«Pulsa START», en su capa para que parpadee."""
    im = Image.new("RGBA", (256, 256))
    d = ImageDraw.Draw(im)
    d.fontmode = "1"
    f = ImageFont.truetype(FUENTE, 14)
    texto = "PULSA START"
    ancho = int(d.textlength(texto, font=f))
    d.rounded_rectangle((128 - ancho // 2 - 12, 140, 128 + ancho // 2 + 12, 162), 5, fill=(120, 76, 44), outline=CANTO,
                        width=2)
    d.text((128 - ancho // 2, 143), texto, font=f, fill=LUZ)
    return im


def capas():
    """En el orden que espera el juego: cielo, rótulo, balsa, olas, pergamino, «Pulsa START»."""
    return [viaje.capa(viaje.cielo(), 0), viaje.capa(rotulo(), 1), viaje.capa(viaje.barco(), 2, 512),
            viaje.capa(viaje.olas(), 3), viaje.capa(pergamino(), 0), viaje.capa(pulsa(), 1)]


CODIGO = r"""// One-Piecemon: pantalla de título propia (la escribe op_tools/heartgold/titulo.py).
#include "title_screen.h"

#include "global.h"

#include "constants/sndseq.h"

#include "application/check_savedata.h"
#include "application/delete_savedata.h"

#include "bg_window.h"
#include "filesystem.h"
#include "gf_gfx_planes.h"
#include "main.h"
#include "overlay_manager.h"
#include "screen_fade.h"
#include "sound.h"
#include "sound_02004A44.h"
#include "system.h"
#include "unk_02005D10.h"

#define OP_TITULO_PRIMERO %(primero)d
#define CLEAR_SAVE_KEY_COMBO (PAD_BUTTON_B | PAD_BUTTON_SELECT | PAD_KEY_UP)

typedef struct OpTituloWork {
    BgConfig *bg;
    int t;
    BOOL borrar;
} OpTituloWork;

static const GraphicsBanks sOpTituloBanks = {
    .bg = GX_VRAM_BG_128_A,
    .bgextpltt = GX_VRAM_BGEXTPLTT_NONE,
    .subbg = GX_VRAM_SUB_BG_128_C,
    .subbgextpltt = GX_VRAM_SUB_BGEXTPLTT_NONE,
    .obj = GX_VRAM_OBJ_NONE,
    .objextpltt = GX_VRAM_OBJEXTPLTT_NONE,
    .subobj = GX_VRAM_SUB_OBJ_NONE,
    .subobjextpltt = GX_VRAM_SUB_OBJEXTPLTT_NONE,
    .tex = GX_VRAM_TEX_NONE,
    .texpltt = GX_VRAM_TEXPLTT_NONE,
};

static const struct GraphicsModes sOpTituloModes = {
    .dispMode = GX_DISPMODE_GRAPHICS,
    .bgMode = GX_BGMODE_0,
    .subMode = GX_BGMODE_0,
    ._2d3dMode = GX_BG0_AS_2D,
};

#define OP_CAPA(ancho, tam, pantalla, casillas, prio)                                                        \
    {                                                                                                        \
        .x = 0, .y = 0, .bufferSize = ancho, .baseTile = 0, .size = tam, .colorMode = GX_BG_COLORMODE_16,    \
        .screenBase = pantalla, .charBase = casillas, .bgExtPltt = GX_BG_EXTPLTT_01, .priority = prio,       \
        .areaOver = GX_BG_AREAOVER_XLU, .dummy = 0, .mosaic = FALSE,                                         \
    }

// delante las olas, luego la balsa, el rótulo y al fondo el cielo
static const BgTemplate sOpTituloCapas[4] = {
    OP_CAPA(0x800, GF_BG_SCR_SIZE_256x256, GX_BG_SCRBASE_0x0000, GX_BG_CHARBASE_0x04000, 0),
    OP_CAPA(0x1000, GF_BG_SCR_SIZE_512x256, GX_BG_SCRBASE_0x0800, GX_BG_CHARBASE_0x0c000, 1),
    OP_CAPA(0x800, GF_BG_SCR_SIZE_256x256, GX_BG_SCRBASE_0x1800, GX_BG_CHARBASE_0x14000, 2),
    OP_CAPA(0x800, GF_BG_SCR_SIZE_256x256, GX_BG_SCRBASE_0x2800, GX_BG_CHARBASE_0x1c000, 3),
};

static const BgTemplate sOpTituloAbajo[2] = {
    OP_CAPA(0x800, GF_BG_SCR_SIZE_256x256, GX_BG_SCRBASE_0x0000, GX_BG_CHARBASE_0x04000, 0),
    OP_CAPA(0x800, GF_BG_SCR_SIZE_256x256, GX_BG_SCRBASE_0x0800, GX_BG_CHARBASE_0x0c000, 1),
};

static BOOL OpTitulo_Init(OverlayManager *man, int *state);
static BOOL OpTitulo_Main(OverlayManager *man, int *state);
static BOOL OpTitulo_Exit(OverlayManager *man, int *state);

const OverlayManagerTemplate gApplication_TitleScreen = { OpTitulo_Init, OpTitulo_Main, OpTitulo_Exit, FS_OVERLAY_ID_NONE };

static void OpTitulo_VBlank(void *p) {
    DoScheduledBgGpuUpdates(((OpTituloWork *)p)->bg);
    OS_SetIrqCheckFlag(OS_IE_V_BLANK);
}

static void OpTitulo_Cargar(BgConfig *bg, NARC *narc, int miembro, u8 capaBg, int paleta) {
    u32 tam = NARC_GetMemberSize(narc, miembro);
    u32 *d = NARC_AllocAndReadWholeMember(narc, miembro, HEAP_ID_TITLE_SCREEN);
    u8 *casillas = (u8 *)&d[2] + 32;

    DC_FlushRange(d, tam);
    BG_LoadPlttData(capaBg < GF_BG_LYR_SUB_0 ? GF_PAL_LOCATION_MAIN_BG : GF_PAL_LOCATION_SUB_BG, &d[2], 32, paleta * 32);
    BG_LoadCharTilesData(bg, capaBg, casillas, d[0], 0);
    BG_LoadScreenTilemapData(bg, capaBg, casillas + d[0], d[1]);
    BgCommitTilemapBufferToVram(bg, capaBg);
    Heap_Free(d);
}

static void OpTitulo_Mover(OpTituloWork *work) {
    static const s8 vaiven[8] = { 0, 0, 1, 2, 2, 2, 1, 0 };
    int t = work->t;

    ScheduleSetBgPosText(work->bg, GF_BG_LYR_MAIN_0, BG_POS_OP_SET_X, (t / 2) & 255);
    ScheduleSetBgPosText(work->bg, GF_BG_LYR_MAIN_1, BG_POS_OP_SET_X, ((t / 24) & 1) * 256 - 60);
    ScheduleSetBgPosText(work->bg, GF_BG_LYR_MAIN_1, BG_POS_OP_SET_Y, vaiven[(t / 12) & 7]);
    GfGfx_EngineBTogglePlanes(GX_PLANEMASK_BG0, (t / 32) %% 4 == 3 ? GF_PLANE_TOGGLE_OFF : GF_PLANE_TOGGLE_ON);
}

static BOOL OpTitulo_Init(OverlayManager *man, int *state) {
    OpTituloWork *work;
    NARC *narc;
    int i;

    sub_0200FBF4(PM_LCD_TOP, RGB_BLACK);
    sub_0200FBF4(PM_LCD_BOTTOM, RGB_BLACK);
    Main_SetVBlankIntrCB(NULL, NULL);
    Main_SetHBlankIntrCB(NULL, NULL);
    GfGfx_DisableEngineAPlanes();
    GfGfx_DisableEngineBPlanes();
    GX_SetVisiblePlane(0);
    GXS_SetVisiblePlane(0);

    Heap_Create(HEAP_ID_3, HEAP_ID_TITLE_SCREEN, 0x40000);
    work = OverlayManager_CreateAndGetData(man, sizeof(OpTituloWork), HEAP_ID_TITLE_SCREEN);
    work->t = 0;
    work->borrar = FALSE;

    gSystem.screensFlipped = FALSE;
    GfGfx_SwapDisplay();
    G2_BlendNone();
    G2S_BlendNone();
    GX_SetVisibleWnd(GX_WNDMASK_NONE);
    GXS_SetVisibleWnd(0);
    GfGfx_SetBanks(&sOpTituloBanks);
    work->bg = BgConfig_Alloc(HEAP_ID_TITLE_SCREEN);
    SetBothScreensModesAndDisable(&sOpTituloModes);
    for (i = 0; i < 4; i++) {
        InitBgFromTemplate(work->bg, GF_BG_LYR_MAIN_0 + i, &sOpTituloCapas[i], GF_BG_TYPE_TEXT);
    }
    for (i = 0; i < 2; i++) {
        InitBgFromTemplate(work->bg, GF_BG_LYR_SUB_0 + i, &sOpTituloAbajo[i], GF_BG_TYPE_TEXT);
    }

    narc = NARC_New(NARC_a_0_0_7, HEAP_ID_TITLE_SCREEN);
    OpTitulo_Cargar(work->bg, narc, OP_TITULO_PRIMERO + 0, GF_BG_LYR_MAIN_3, 0);
    OpTitulo_Cargar(work->bg, narc, OP_TITULO_PRIMERO + 1, GF_BG_LYR_MAIN_2, 1);
    OpTitulo_Cargar(work->bg, narc, OP_TITULO_PRIMERO + 2, GF_BG_LYR_MAIN_1, 2);
    OpTitulo_Cargar(work->bg, narc, OP_TITULO_PRIMERO + 3, GF_BG_LYR_MAIN_0, 3);
    OpTitulo_Cargar(work->bg, narc, OP_TITULO_PRIMERO + 4, GF_BG_LYR_SUB_1, 0);
    OpTitulo_Cargar(work->bg, narc, OP_TITULO_PRIMERO + 5, GF_BG_LYR_SUB_0, 1);
    NARC_Delete(narc);

    OpTitulo_Mover(work);
    DoScheduledBgGpuUpdates(work->bg);
    Main_SetVBlankIntrCB(OpTitulo_VBlank, work);
    GfGfx_BothDispOn();
    SetMasterBrightnessNeutral(PM_LCD_TOP);
    SetMasterBrightnessNeutral(PM_LCD_BOTTOM);
    Sound_SetScene(SOUND_SCENE_NONE);
    Sound_SetSceneAndPlayBGM(1, SEQ_GS_POKEMON_THEME, 1);
    BeginNormalPaletteFade(FADE_BOTH_SCREENS, FADE_TYPE_BRIGHTNESS_IN, FADE_TYPE_BRIGHTNESS_IN, RGB_BLACK, 16, 1, HEAP_ID_TITLE_SCREEN);
    return TRUE;
}

static BOOL OpTitulo_Main(OverlayManager *man, int *state) {
    OpTituloWork *work = OverlayManager_GetData(man);

    work->t++;
    OpTitulo_Mover(work);
    switch (*state) {
    case 0:
        if (!IsPaletteFadeFinished()) {
            break;
        }
        if ((gSystem.newKeys & (PAD_BUTTON_A | PAD_BUTTON_START)) || gSystem.touchNew) {
            PlaySE(SEQ_SE_DP_SELECT);
        } else if ((gSystem.heldKeys & CLEAR_SAVE_KEY_COMBO) == CLEAR_SAVE_KEY_COMBO) {
            work->borrar = TRUE;
        } else {
            break;
        }
        GF_SndStartFadeOutBGM(SEQ_NONE, 40);
        BeginNormalPaletteFade(FADE_BOTH_SCREENS, FADE_TYPE_BRIGHTNESS_OUT, FADE_TYPE_BRIGHTNESS_OUT, RGB_BLACK, 16, 1, HEAP_ID_TITLE_SCREEN);
        *state = 1;
        break;
    default:
        if (IsPaletteFadeFinished() && GF_SndGetFadeTimer() == 0) {
            StopBGM(SEQ_GS_POKEMON_THEME, 0);
            return TRUE;
        }
        break;
    }
    return FALSE;
}

static BOOL OpTitulo_Exit(OverlayManager *man, int *state) {
    OpTituloWork *work = OverlayManager_GetData(man);
    BOOL borrar = work->borrar;
    int i;

    Main_SetVBlankIntrCB(NULL, NULL);
    GfGfx_DisableEngineAPlanes();
    GfGfx_DisableEngineBPlanes();
    for (i = 0; i < 4; i++) {
        FreeBgTilemapBuffer(work->bg, GF_BG_LYR_MAIN_0 + i);
    }
    for (i = 0; i < 2; i++) {
        FreeBgTilemapBuffer(work->bg, GF_BG_LYR_SUB_0 + i);
    }
    Heap_Free(work->bg);
    OverlayManager_FreeData(man);
    Heap_Destroy(HEAP_ID_TITLE_SCREEN);
    RegisterMainOverlay(FS_OVERLAY_ID_NONE, borrar ? &gApplication_DeleteSave : &gApplication_CheckSave);
    return TRUE;
}
"""


def instalar(phg):
    ruta = os.path.join(phg, "files", "a", "0", "0", "7")
    miembros, fnt = nsbmd.narc_leer(open(ruta, "rb").read())
    miembros = [bytes(x) for x in miembros]
    primero = len(miembros)
    miembros += capas()
    open(ruta, "wb").write(nsbmd.narc_escribir(miembros, fnt))

    with open(os.path.join(phg, "src", "title_screen.c"), "w") as f:
        f.write(CODIGO % dict(primero=primero))

    # sin la intro original: al encender se va directo al título
    ruta = os.path.join(phg, "src", "main.c")
    with open(ruta) as f:
        t = f.read()
    viejo = "RegisterMainOverlay(FS_OVERLAY_ID(intro_title), &gApplication_IntroMovie);"
    assert t.count(viejo) == 1 or "&gApplication_TitleScreen);" in t, "main.c ha cambiado"
    t = t.replace(viejo, "RegisterMainOverlay(FS_OVERLAY_ID(intro_title), &gApplication_TitleScreen);")
    if '#include "title_screen.h"' not in t:
        primera = t.index('#include "')
        t = t[:primera] + '#include "title_screen.h"\n' + t[primera:]
    with open(ruta, "w") as f:
        f.write(t)
    print("pantalla de título propia")


if __name__ == "__main__":
    if sys.argv[1] == "vista":
        im = viaje.cielo()
        im.alpha_composite(rotulo().crop((0, 0, 256, 192)))
        im.alpha_composite(viaje.barco().crop((0, 0, 256, 192)).transform((256, 192), Image.AFFINE, (1, 0, -60, 0, 1, 0)))
        im.alpha_composite(viaje.olas().crop((0, 0, 256, 192)))
        abajo = pergamino()
        abajo.alpha_composite(pulsa().crop((0, 0, 256, 192)))
        hoja = Image.new("RGB", (256, 386), "black")
        hoja.paste(im, (0, 0))
        hoja.paste(abajo, (0, 194))
        hoja.resize((512, 772), Image.NEAREST).save(sys.argv[2])
    else:
        instalar(sys.argv[1])
