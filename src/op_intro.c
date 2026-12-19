// =====================================================================
// ONE-PIECEMON: intro (amanecer en el East Blue + bandera del Sombrero de
// Paja) y pantalla de título. Sustituye a la intro y al título de Esmeralda.
// Gráficos: op_tools/sprites/arranque.py
// =====================================================================
#include "global.h"
#include "bg.h"
#include "berry_fix_program.h"
#include "clear_save_data_menu.h"
#include "gpu_regs.h"
#include "event_data.h"
#include "intro.h"
#include "m4a.h"
#include "gba/m4a_internal.h"
#include "main.h"
#include "main_menu.h"
#include "palette.h"
#include "reset_rtc_screen.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "task.h"
#include "op_arranque.h"
#include "constants/rgb.h"
#include "constants/songs.h"

static const u32 sAmanecer_Gfx[] = INCGFX_U32("graphics/onepiece/arranque/amanecer.png", ".8bpp");
static const u16 sAmanecer_Pal[] = INCGFX_U16("graphics/onepiece/arranque/amanecer.png", ".gbapal");
static const u16 sAmanecer_Map[] = INCBIN_U16("graphics/onepiece/arranque/amanecer.bin");
static const u32 sBandera_Gfx[] = INCGFX_U32("graphics/onepiece/arranque/bandera.png", ".8bpp");
static const u16 sBandera_Pal[] = INCGFX_U16("graphics/onepiece/arranque/bandera.png", ".gbapal");
static const u16 sBandera_Map[] = INCBIN_U16("graphics/onepiece/arranque/bandera.bin");
static const u32 sTitulo_Gfx[] = INCGFX_U32("graphics/onepiece/arranque/titulo.png", ".8bpp");
static const u16 sTitulo_Pal[] = INCGFX_U16("graphics/onepiece/arranque/titulo.png", ".gbapal");
static const u16 sTitulo_Map[] = INCBIN_U16("graphics/onepiece/arranque/titulo.bin");

#define CLEAR_SAVE_COMBO   (B_BUTTON | SELECT_BUTTON | DPAD_UP)
#define RESET_RTC_COMBO    (B_BUTTON | SELECT_BUTTON | DPAD_LEFT)
#define BERRY_UPDATE_COMBO (B_BUTTON | SELECT_BUTTON)

#define AMANECER_PAN     64      // píxeles que baja la cámara en el amanecer
#define TITULO_ESPERA    (60 * 50)

// Colores de "PULSA START" cuando está apagado (el mar de debajo)
#define START_APAGADO RGB(7, 13, 22)

static void CB2_OP(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}

static void VBlankCB_OP(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static void OP_PrepararPantalla(void)
{
    SetVBlankCallback(NULL);
    SetGpuReg(REG_OFFSET_DISPCNT, 0);
    SetGpuReg(REG_OFFSET_BLDCNT, 0);
    SetGpuReg(REG_OFFSET_BLDALPHA, 0);
    SetGpuReg(REG_OFFSET_BLDY, 0);
    SetGpuReg(REG_OFFSET_BG0HOFS, 0);
    SetGpuReg(REG_OFFSET_BG0VOFS, 0);
    DmaFill16(3, 0, (void *)VRAM, VRAM_SIZE);
    DmaFill32(3, 0, (void *)OAM, OAM_SIZE);
    DmaFill16(3, 0, (void *)PLTT, PLTT_SIZE);
    ScanlineEffect_Stop();
    ResetTasks();
    ResetSpriteData();
    ResetPaletteFade();
    FreeAllSpritePalettes();
    SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(31)
                               | BGCNT_256COLOR | BGCNT_TXT256x256);
}

static void OP_CargarFondo(const u32 *gfx, u32 gfxSize, const u16 *map, const u16 *pal)
{
    DmaCopy32(3, gfx, (void *)BG_CHAR_ADDR(0), gfxSize);
    DmaCopy16(3, map, (void *)BG_SCREEN_ADDR(31), BG_SCREEN_SIZE);
    LoadPalette(pal, BG_PLTT_ID(0), PLTT_SIZE_8BPP);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG0_ON);
}

// Rota los 4 tonos de ola: el brillo avanza por las rayitas del mar
static void OP_RotarOlas(void)
{
    u32 i;
    u16 ultimo = gPlttBufferUnfaded[OP_PAL_OLAS + 3];
    for (i = 3; i > 0; i--)
        gPlttBufferUnfaded[OP_PAL_OLAS + i] = gPlttBufferUnfaded[OP_PAL_OLAS + i - 1];
    gPlttBufferUnfaded[OP_PAL_OLAS] = ultimo;
    if (!gPaletteFade.active)
        CpuCopy16(&gPlttBufferUnfaded[OP_PAL_OLAS], &gPlttBufferFaded[OP_PAL_OLAS], 4 * sizeof(u16));
}

// ------------------------------------------------------------------ intro
enum {
    INTRO_AMANECER,
    INTRO_AMANECER_ENTRA,
    INTRO_PANORAMICA,
    INTRO_AMANECER_PAUSA,
    INTRO_AMANECER_SALE,
    INTRO_BANDERA,
    INTRO_BANDERA_PAUSA,
    INTRO_BANDERA_SALE,
    INTRO_SALTAR,
};

#define tEstado  data[0]
#define tTimer   data[1]
#define tScroll  data[2]

static void Task_OP_Intro(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    if (tEstado < INTRO_SALTAR && tEstado > INTRO_AMANECER
     && (JOY_NEW(A_BUTTON) || JOY_NEW(START_BUTTON) || JOY_NEW(B_BUTTON)))
    {
        BeginNormalPaletteFade(PALETTES_ALL, 0, gPaletteFade.y, 16, RGB_BLACK);
        tEstado = INTRO_SALTAR;
        return;
    }
    if (tEstado <= INTRO_AMANECER_SALE && (++tTimer % 8) == 0)
        OP_RotarOlas();

    switch (tEstado)
    {
    case INTRO_AMANECER:
        OP_CargarFondo(sAmanecer_Gfx, sizeof(sAmanecer_Gfx), sAmanecer_Map, sAmanecer_Pal);
        BeginNormalPaletteFade(PALETTES_ALL, 2, 16, 0, RGB_BLACK);
        PlayBGM(MUS_SAILING);
        tEstado++;
        break;
    case INTRO_AMANECER_ENTRA:
        if (!gPaletteFade.active)
            tEstado++;
        break;
    case INTRO_PANORAMICA:
        if ((tTimer & 1) == 0 && tScroll < AMANECER_PAN)
        {
            tScroll++;
            SetGpuReg(REG_OFFSET_BG0VOFS, tScroll);
        }
        if (tScroll >= AMANECER_PAN)
        {
            tTimer = 0;
            tEstado++;
        }
        break;
    case INTRO_AMANECER_PAUSA:
        if (tTimer > 90)
        {
            BeginNormalPaletteFade(PALETTES_ALL, 1, 0, 16, RGB_WHITE);
            tEstado++;
        }
        break;
    case INTRO_AMANECER_SALE:
        if (!gPaletteFade.active)
        {
            SetGpuReg(REG_OFFSET_BG0VOFS, 0);
            OP_CargarFondo(sBandera_Gfx, sizeof(sBandera_Gfx), sBandera_Map, sBandera_Pal);
            BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_WHITE);
            tTimer = 0;
            tEstado++;
        }
        break;
    case INTRO_BANDERA:
        if (!gPaletteFade.active)
            tEstado++;
        break;
    case INTRO_BANDERA_PAUSA:
        if (++tTimer > 150)
        {
            BeginNormalPaletteFade(PALETTES_ALL, 2, 0, 16, RGB_BLACK);
            tEstado++;
        }
        break;
    case INTRO_BANDERA_SALE:
    case INTRO_SALTAR:
        if (!gPaletteFade.active)
        {
            DestroyTask(taskId);
            SetMainCallback2(CB2_OP_InitTitleScreen);
        }
        break;
    }
}

void CB2_OP_Intro(void)
{
    OP_PrepararPantalla();
    CreateTask(Task_OP_Intro, 0);
    EnableInterrupts(INTR_FLAG_VBLANK);
    SetVBlankCallback(VBlankCB_OP);
    SetMainCallback2(CB2_OP);
}

// ------------------------------------------------------------------ título
static void CB2_OP_IrAlMenu(void)
{
    if (!UpdatePaletteFade())
        SetMainCallback2(CB2_InitMainMenu);
}

static void CB2_OP_IrAlAviso(void)
{
    if (!UpdatePaletteFade())
        SetMainCallback2(CB2_InitCopyrightScreenAfterTitleScreen);
}

static void CB2_OP_IrABorrar(void)
{
    if (!UpdatePaletteFade())
        SetMainCallback2(CB2_InitClearSaveDataScreen);
}

static void CB2_OP_IrAReloj(void)
{
    if (!UpdatePaletteFade())
        SetMainCallback2(CB2_InitResetRtcScreen);
}

static void CB2_OP_IrABayas(void)
{
    if (!UpdatePaletteFade())
    {
        m4aMPlayAllStop();
        SetMainCallback2(CB2_InitBerryFixProgram);
    }
}

static EWRAM_DATA u16 sStartColores[2] = {0};

static void OP_PonerStart(bool32 encendido)
{
    u16 tinta = encendido ? sStartColores[0] : START_APAGADO;
    u16 sombra = encendido ? sStartColores[1] : START_APAGADO;
    gPlttBufferUnfaded[OP_PAL_START_TINTA] = tinta;
    gPlttBufferUnfaded[OP_PAL_START_SOMBRA] = sombra;
    if (!gPaletteFade.active)
    {
        gPlttBufferFaded[OP_PAL_START_TINTA] = tinta;
        gPlttBufferFaded[OP_PAL_START_SOMBRA] = sombra;
    }
}

static void Task_OP_Titulo(u8 taskId)
{
    s16 *data = gTasks[taskId].data;

    tTimer++;
    if ((tTimer % 10) == 0)
        OP_RotarOlas();

    if (tEstado == 0)
    {
        if (!gPaletteFade.active)
            tEstado = 1;
        return;
    }
    if (tEstado == 2)
        return;

    OP_PonerStart((tTimer & 0x20) == 0);

    if (JOY_NEW(A_BUTTON) || JOY_NEW(START_BUTTON))
    {
        OP_PonerStart(TRUE);
        PlaySE(SE_SELECT);
        FadeOutBGM(4);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_WHITEALPHA);
        SetMainCallback2(CB2_OP_IrAlMenu);
        tEstado = 2;
    }
    else if (JOY_HELD(CLEAR_SAVE_COMBO) == CLEAR_SAVE_COMBO)
    {
        SetMainCallback2(CB2_OP_IrABorrar);
        tEstado = 2;
    }
    else if (JOY_HELD(RESET_RTC_COMBO) == RESET_RTC_COMBO && CanResetRTC() == TRUE)
    {
        FadeOutBGM(4);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        SetMainCallback2(CB2_OP_IrAReloj);
        tEstado = 2;
    }
    else if (JOY_HELD(BERRY_UPDATE_COMBO) == BERRY_UPDATE_COMBO)
    {
        FadeOutBGM(4);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        SetMainCallback2(CB2_OP_IrABayas);
        tEstado = 2;
    }
    else if (tTimer > TITULO_ESPERA)
    {
        FadeOutBGM(4);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        SetMainCallback2(CB2_OP_IrAlAviso);
        tEstado = 2;
    }
}

void CB2_OP_InitTitleScreen(void)
{
    OP_PrepararPantalla();
    OP_CargarFondo(sTitulo_Gfx, sizeof(sTitulo_Gfx), sTitulo_Map, sTitulo_Pal);
    // Colores originales de PULSA START, para el parpadeo
    sStartColores[0] = gPlttBufferUnfaded[OP_PAL_START_TINTA];
    sStartColores[1] = gPlttBufferUnfaded[OP_PAL_START_SOMBRA];
    BeginNormalPaletteFade(PALETTES_ALL, 1, 16, 0, RGB_WHITEALPHA);
    CreateTask(Task_OP_Titulo, 0);
    if (gMPlayInfo_BGM.songHeader != gSongTable[MUS_SAILING].header)
        PlayBGM(MUS_SAILING);
    EnableInterrupts(INTR_FLAG_VBLANK);
    SetVBlankCallback(VBlankCB_OP);
    SetMainCallback2(CB2_OP);
}
