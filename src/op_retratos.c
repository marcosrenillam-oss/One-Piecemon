// ONE PIECE: retratos en los diálogos.
//
// Si un texto del mapa empieza por "NOMBRE:" (por ejemplo "SHANKS: ¡Ja, ja!") y hay
// retrato para ese nombre, se enseña encima del cuadro de diálogo, a la izquierda.
// Se quita al cerrar el cuadro o cuando el siguiente texto no lleva retrato.
// Los dibujos salen de op_tools/sprites/retratos.py.

#include "global.h"
#include "sprite.h"
#include "op_retratos.h"
#include "constants/characters.h"

#define TAG_RETRATO   0x7A10
#define RETRATO_X     40
#define RETRATO_Y     78

struct Retrato
{
    const u8 *nombre;
    const u32 *gfx;
    const u16 *pal;
};

static const u32 sGfx_Luffy[] = INCGFX_U32("graphics/onepiece/retratos/luffy.png", ".4bpp");
static const u16 sPal_Luffy[] = INCGFX_U16("graphics/onepiece/retratos/luffy.pal", ".gbapal");
static const u8 sNombre_Luffy[] = _("LUFFY");
static const u32 sGfx_Shanks[] = INCGFX_U32("graphics/onepiece/retratos/shanks.png", ".4bpp");
static const u16 sPal_Shanks[] = INCGFX_U16("graphics/onepiece/retratos/shanks.pal", ".gbapal");
static const u8 sNombre_Shanks[] = _("SHANKS");
static const u32 sGfx_Makino[] = INCGFX_U32("graphics/onepiece/retratos/makino.png", ".4bpp");
static const u16 sPal_Makino[] = INCGFX_U16("graphics/onepiece/retratos/makino.pal", ".gbapal");
static const u8 sNombre_Makino[] = _("MAKINO");
static const u32 sGfx_Higuma[] = INCGFX_U32("graphics/onepiece/retratos/higuma.png", ".4bpp");
static const u16 sPal_Higuma[] = INCGFX_U16("graphics/onepiece/retratos/higuma.pal", ".gbapal");
static const u8 sNombre_Higuma[] = _("HIGUMA");
static const u32 sGfx_Benn[] = INCGFX_U32("graphics/onepiece/retratos/benn.png", ".4bpp");
static const u16 sPal_Benn[] = INCGFX_U16("graphics/onepiece/retratos/benn.pal", ".gbapal");
static const u8 sNombre_Benn[] = _("BENN BECKMAN");
static const u32 sGfx_Roux[] = INCGFX_U32("graphics/onepiece/retratos/roux.png", ".4bpp");
static const u16 sPal_Roux[] = INCGFX_U16("graphics/onepiece/retratos/roux.pal", ".gbapal");
static const u8 sNombre_Roux[] = _("LUCKY ROUX");
static const u32 sGfx_Yasopp[] = INCGFX_U32("graphics/onepiece/retratos/yasopp.png", ".4bpp");
static const u16 sPal_Yasopp[] = INCGFX_U16("graphics/onepiece/retratos/yasopp.pal", ".gbapal");
static const u8 sNombre_Yasopp[] = _("YASOPP");
static const u32 sGfx_Alcalde[] = INCGFX_U32("graphics/onepiece/retratos/alcalde.png", ".4bpp");
static const u16 sPal_Alcalde[] = INCGFX_U16("graphics/onepiece/retratos/alcalde.pal", ".gbapal");
static const u8 sNombre_Alcalde[] = _("ALCALDE");

static const struct Retrato sRetratos[] =
{
    {sNombre_Luffy, sGfx_Luffy, sPal_Luffy},
    {sNombre_Shanks, sGfx_Shanks, sPal_Shanks},
    {sNombre_Makino, sGfx_Makino, sPal_Makino},
    {sNombre_Higuma, sGfx_Higuma, sPal_Higuma},
    {sNombre_Benn, sGfx_Benn, sPal_Benn},
    {sNombre_Roux, sGfx_Roux, sPal_Roux},
    {sNombre_Yasopp, sGfx_Yasopp, sPal_Yasopp},
    {sNombre_Alcalde, sGfx_Alcalde, sPal_Alcalde},
};

static const struct OamData sOam_Retrato =
{
    .affineMode = ST_OAM_AFFINE_OFF,
    .objMode = ST_OAM_OBJ_NORMAL,
    .shape = SPRITE_SHAPE(64x64),
    .size = SPRITE_SIZE(64x64),
    .priority = 0,
};

static const struct SpriteTemplate sTemplate_Retrato =
{
    .tileTag = TAG_RETRATO,
    .paletteTag = TAG_RETRATO,
    .oam = &sOam_Retrato,
    .anims = gDummySpriteAnimTable,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = SpriteCallbackDummy,
};

static EWRAM_DATA u8 sSpriteRetrato = 0;
static EWRAM_DATA bool8 sHayRetrato = FALSE;
static EWRAM_DATA const struct Retrato *sRetratoActual = NULL;

static const struct Retrato *BuscarRetrato(const u8 *texto)
{
    u32 i, j;

    for (i = 0; i < ARRAY_COUNT(sRetratos); i++)
    {
        const u8 *n = sRetratos[i].nombre;
        for (j = 0; n[j] != EOS && texto[j] == n[j]; j++)
            ;
        if (n[j] == EOS && texto[j] == CHAR_COLON)
            return &sRetratos[i];
    }
    return NULL;
}

static bool32 RetratoVisible(void)
{
    // Al entrar en combate se borran todos los sprites: comprobamos que sigue siendo el nuestro.
    return sHayRetrato
        && sSpriteRetrato < MAX_SPRITES
        && gSprites[sSpriteRetrato].inUse
        && gSprites[sSpriteRetrato].template == &sTemplate_Retrato;
}

void OP_Retrato_Ocultar(void)
{
    if (RetratoVisible())
        DestroySprite(&gSprites[sSpriteRetrato]);
    if (sHayRetrato)
    {
        FreeSpriteTilesByTag(TAG_RETRATO);
        FreeSpritePaletteByTag(TAG_RETRATO);
    }
    sHayRetrato = FALSE;
    sRetratoActual = NULL;
}

void OP_Retrato_DesdeTexto(const u8 *texto)
{
    const struct Retrato *r = BuscarRetrato(texto);
    struct SpriteSheet hoja;
    struct SpritePalette paleta;

    if (r == NULL)
    {
        // Texto de narración: quitamos el retrato anterior
        OP_Retrato_Ocultar();
        return;
    }
    if (r == sRetratoActual && RetratoVisible())
        return;

    OP_Retrato_Ocultar();
    hoja.data = r->gfx;
    hoja.size = 64 * 64 / 2;
    hoja.tag = TAG_RETRATO;
    paleta.data = r->pal;
    paleta.tag = TAG_RETRATO;
    LoadSpriteSheet(&hoja);
    LoadSpritePalette(&paleta);
    sSpriteRetrato = CreateSprite(&sTemplate_Retrato, RETRATO_X, RETRATO_Y, 0);
    sHayRetrato = TRUE;
    if (sSpriteRetrato < MAX_SPRITES)
        sRetratoActual = r;
}
