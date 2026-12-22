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
#include "trig.h"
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
static const u16 sTituloBarco_Map[] = INCBIN_U16("graphics/onepiece/arranque/titulo_barco.bin");
static const u32 sSombrero_Gfx[] = INCGFX_U32("graphics/onepiece/arranque/titulo_sombrero.png", ".4bpp");
static const u16 sSombrero_Pal[] = INCGFX_U16("graphics/onepiece/arranque/titulo_sombrero.png", ".gbapal");
static const u32 sGaviota_Gfx[] = INCGFX_U32("graphics/onepiece/arranque/titulo_gaviota.png", ".4bpp");
static const u16 sGaviota_Pal[] = INCGFX_U16("graphics/onepiece/arranque/titulo_gaviota.png", ".gbapal");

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

// ---- animación del título: el Going Merry (capa BG1), el sombrero y las gaviotas
#define TAG_SOMBRERO 0x5100
#define TAG_GAVIOTA  0x5101
#define BARCO_ENTRA  140        // píxeles a la derecha desde los que llega el barco

static const struct OamData sOam_Sombrero =
{
    .affineMode = ST_OAM_AFFINE_DOUBLE,
    .shape = SPRITE_SHAPE(32x32),
    .size = SPRITE_SIZE(32x32),
    .priority = 0,
};

static const struct OamData sOam_Gaviota =
{
    .shape = SPRITE_SHAPE(16x16),
    .size = SPRITE_SIZE(16x16),
    .priority = 1,              // por delante del cielo y por detrás del barco
};

static const union AnimCmd sAnim_Gaviota[] =
{
    ANIMCMD_FRAME(0, 12),
    ANIMCMD_FRAME(4, 12),
    ANIMCMD_JUMP(0),
};
static const union AnimCmd *const sAnims_Gaviota[] = { sAnim_Gaviota };

// el sombrero da vueltas mientras el viento se lo lleva
static const union AffineAnimCmd sAffine_Sombrero[] =
{
    AFFINEANIMCMD_FRAME(0x100, 0x100, 0, 0),
    AFFINEANIMCMD_FRAME(0, 0, 1, 1),
    AFFINEANIMCMD_JUMP(1),
};
static const union AffineAnimCmd *const sAffines_Sombrero[] = { sAffine_Sombrero };

static void SpriteCB_Sombrero(struct Sprite *sprite);
static void SpriteCB_Gaviota(struct Sprite *sprite);

static const struct SpriteTemplate sTemplate_Sombrero =
{
    .tileTag = TAG_SOMBRERO,
    .paletteTag = TAG_SOMBRERO,
    .oam = &sOam_Sombrero,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = sAffines_Sombrero,
    .callback = SpriteCB_Sombrero,
};

static const struct SpriteTemplate sTemplate_Gaviota =
{
    .tileTag = TAG_GAVIOTA,
    .paletteTag = TAG_GAVIOTA,
    .oam = &sOam_Gaviota,
    .anims = sAnims_Gaviota,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCB_Gaviota,
};

#define sTiempo data[0]

// Cruza la pantalla de izquierda a derecha, subiendo y bajando con el viento;
// luego desaparece un rato y vuelve a empezar.
static void SpriteCB_Sombrero(struct Sprite *sprite)
{
    s16 t = ++sprite->sTiempo;

    if (t < 0 || t >= 600)
    {
        sprite->invisible = TRUE;
        if (t >= 780)
            sprite->sTiempo = 0;
        return;
    }
    sprite->invisible = FALSE;
    sprite->x = -24 + t / 2;
    sprite->y = 86 + Sin((t * 2) & 0xFF, 12) - t / 30;
}

#define sX16    data[1]     // posición x en 1/16 de píxel
#define sVel    data[2]
#define sAltura data[3]

static void SpriteCB_Gaviota(struct Sprite *sprite)
{
    sprite->sTiempo++;
    sprite->sX16 -= sprite->sVel;
    if (sprite->sX16 < -16 * 16)
        sprite->sX16 = 256 * 16;
    sprite->x = sprite->sX16 / 16;
    sprite->y = sprite->sAltura + Sin((sprite->sTiempo * 3) & 0xFF, 3);
}

static void OP_CrearGaviota(s16 x, s16 y, s16 vel, s16 fase)
{
    u8 id = CreateSprite(&sTemplate_Gaviota, x, y, 2);
    gSprites[id].sX16 = x * 16;
    gSprites[id].sVel = vel;
    gSprites[id].sAltura = y;
    gSprites[id].sTiempo = fase;
    StartSpriteAnim(&gSprites[id], 0);
    gSprites[id].animDelayCounter = fase % 12;
}

static void OP_CargarTitulo(void)
{
    static const struct SpriteSheet hojas[] =
    {
        {sSombrero_Gfx, sizeof(sSombrero_Gfx), TAG_SOMBRERO},
        {sGaviota_Gfx, sizeof(sGaviota_Gfx), TAG_GAVIOTA},
        {},
    };
    static const struct SpritePalette paletas[] =
    {
        {sSombrero_Pal, TAG_SOMBRERO},
        {sGaviota_Pal, TAG_GAVIOTA},
        {},
    };
    u8 id;

    // BG0 (fondo) y BG1 (barco) comparten baldosas de 8bpp y paleta
    DmaCopy32(3, sTitulo_Gfx, (void *)BG_CHAR_ADDR(0), sizeof(sTitulo_Gfx));
    DmaCopy16(3, sTitulo_Map, (void *)BG_SCREEN_ADDR(31), BG_SCREEN_SIZE);
    DmaCopy16(3, sTituloBarco_Map, (void *)BG_SCREEN_ADDR(29), 2 * BG_SCREEN_SIZE);
    LoadPalette(sTitulo_Pal, BG_PLTT_ID(0), PLTT_SIZE_8BPP);
    SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(1) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(31)
                               | BGCNT_256COLOR | BGCNT_TXT256x256);
    SetGpuReg(REG_OFFSET_BG1CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(29)
                               | BGCNT_256COLOR | BGCNT_TXT512x256);
    SetGpuReg(REG_OFFSET_BG1HOFS, (u16)(-BARCO_ENTRA));
    SetGpuReg(REG_OFFSET_BG1VOFS, 0);
    SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG0_ON
                                | DISPCNT_BG1_ON | DISPCNT_OBJ_ON);

    LoadSpriteSheets(hojas);
    LoadSpritePalettes(paletas);
    id = CreateSprite(&sTemplate_Sombrero, -32, 86, 0);
    gSprites[id].sTiempo = -150;     // sale volando cuando el barco ya ha llegado
    gSprites[id].invisible = TRUE;
    OP_CrearGaviota(70, 76, 6, 0);
    OP_CrearGaviota(150, 92, 9, 7);
    OP_CrearGaviota(215, 70, 5, 3);
}

#undef sTiempo
#undef sX16
#undef sVel
#undef sAltura

#define tBarco data[3]      // desplazamiento del barco en 1/128 de píxel

// El Going Merry llega navegando desde la derecha y luego se mece con las olas
static void OP_MoverBarco(s16 *data)
{
    s32 desp = tBarco;
    if (desp > 0)
    {
        desp -= desp / 48 + 16;
        if (desp < 0)
            desp = 0;
        tBarco = desp;
    }
    SetGpuReg(REG_OFFSET_BG1HOFS, (u16)(-(desp >> 7) + Sin((tTimer * 1) & 0xFF, 1)));
    SetGpuReg(REG_OFFSET_BG1VOFS, (u16)Sin((tTimer * 3) & 0xFF, 2));
}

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
    OP_MoverBarco(data);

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
    u8 taskId;

    OP_PrepararPantalla();
    OP_CargarTitulo();
    // Colores originales de PULSA START, para el parpadeo
    sStartColores[0] = gPlttBufferUnfaded[OP_PAL_START_TINTA];
    sStartColores[1] = gPlttBufferUnfaded[OP_PAL_START_SOMBRA];
    BeginNormalPaletteFade(PALETTES_ALL, 1, 16, 0, RGB_WHITEALPHA);
    taskId = CreateTask(Task_OP_Titulo, 0);
    gTasks[taskId].tBarco = BARCO_ENTRA << 7;
    if (gMPlayInfo_BGM.songHeader != gSongTable[MUS_SAILING].header)
        PlayBGM(MUS_SAILING);
    EnableInterrupts(INTR_FLAG_VBLANK);
    SetVBlankCallback(VBlankCB_OP);
    SetMainCallback2(CB2_OP);
}
