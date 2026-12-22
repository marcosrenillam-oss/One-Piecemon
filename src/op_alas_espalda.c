// ONE PIECE: espalda ancha de las Gears de LUFFY en combate.
//
// La espalda de un luchador en la GBA mide 64x64, pero las Gears del dibujo del usuario son
// más anchas (vapor de Gear Second, brazo gigante de Gear Third, puños de Haki de Gear Fourth,
// nubes de Nika de Gear Fifth). El centro va en back.png como siempre y los lados en
// back_lados.png (32x128: arriba el lado izquierdo, abajo el derecho). Aquí se ponen dos
// sprites de 32x64 a los lados del luchador, que lo siguen en todo: posición, temblores,
// parpadeo al recibir daño, transparencias y tintes de color (comparten su paleta).
// Se llama una vez por fotograma desde BattleMainCB2 (battle_main.c).
#include "global.h"
#include "battle.h"
#include "battle_anim.h"
#include "sprite.h"
#include "constants/battle.h"
#include "constants/species.h"
#include "op_alas_espalda.h"

#define TAG_ALAS 0x5A40          // +2*posición +lado
#define TILES_LADO (32 * 64 / 2) // bytes de un lado: 32x64 a 4 bits

static const u32 sLados_G2[] = INCGFX_U32("graphics/pokemon/onepiece/luffy_g2/back_lados.png", ".4bpp");
static const u32 sLados_G3[] = INCGFX_U32("graphics/pokemon/onepiece/luffy_g3/back_lados.png", ".4bpp");
static const u32 sLados_G4[] = INCGFX_U32("graphics/pokemon/onepiece/luffy_g4/back_lados.png", ".4bpp");
static const u32 sLados_G5[] = INCGFX_U32("graphics/pokemon/onepiece/luffy_g5/back_lados.png", ".4bpp");

static const u8 *DibujoLados(u16 species)
{
    switch (species)
    {
    case SPECIES_OP_LUFFY_G2: return (const u8 *)sLados_G2;
    case SPECIES_OP_LUFFY_G3: return (const u8 *)sLados_G3;
    case SPECIES_OP_LUFFY_G4: return (const u8 *)sLados_G4;
    case SPECIES_OP_LUFFY_G5: return (const u8 *)sLados_G5;
    default:                  return NULL;
    }
}

static const struct OamData sOamLado =
{
    .affineMode = ST_OAM_AFFINE_OFF,
    .objMode = ST_OAM_OBJ_NORMAL,
    .shape = SPRITE_SHAPE(32x64),
    .size = SPRITE_SIZE(32x64),
    .priority = 2,
};

static void SpriteCB_OPLado(struct Sprite *sprite)
{
}

#define sMarca   data[0]
#define sPos     data[1]
#define sLado    data[2]
#define sEspecie data[3]
#define MARCA    0x4C41  // "LA"

static EWRAM_DATA u8 sSpriteLado[2][2];   // [posición del jugador][izquierda, derecha]

static bool32 EsNuestro(u8 id, u32 pos, u32 lado)
{
    return id < MAX_SPRITES && gSprites[id].inUse && gSprites[id].callback == SpriteCB_OPLado
        && gSprites[id].sMarca == MARCA && gSprites[id].sPos == pos && gSprites[id].sLado == lado;
}

static u8 CrearLado(u32 pos, u32 lado)
{
    struct SpriteTemplate t = {0};
    u16 tag = TAG_ALAS + pos * 2 + lado;
    u8 id;

    if (GetSpriteTileStartByTag(tag) == 0xFFFF)
    {
        struct SpriteSheet hoja = {sLados_G2, TILES_LADO, tag};   // se sobrescribe al usarlo
        if (LoadSpriteSheet(&hoja) == 0)
            return MAX_SPRITES;
    }
    t.tileTag = tag;
    t.paletteTag = TAG_NONE;
    t.oam = &sOamLado;
    t.anims = gDummySpriteAnimTable;
    t.affineAnims = gDummySpriteAffineAnimTable;
    t.callback = SpriteCB_OPLado;
    id = CreateSprite(&t, 0, 0, 0);
    if (id == MAX_SPRITES)
        return MAX_SPRITES;
    gSprites[id].sMarca = MARCA;
    gSprites[id].sPos = pos;
    gSprites[id].sLado = lado;
    gSprites[id].sEspecie = SPECIES_NONE;
    gSprites[id].invisible = TRUE;
    return id;
}

static bool32 SinEscalar(struct Sprite *s)
{
    struct OamMatrix *m;
    if (s->oam.affineMode == ST_OAM_AFFINE_OFF || s->oam.affineMode == ST_OAM_AFFINE_ERASE)
        return TRUE;
    m = &gOamMatrices[s->oam.matrixNum];
    return m->a == 0x100 && m->d == 0x100 && m->b == 0 && m->c == 0;
}

void OP_AlasEspaldaActualizar(void)
{
    u32 pos, lado;

    if (gBattleTypeFlags & BATTLE_TYPE_SAFARI)
        return;
    for (pos = 0; pos < 2; pos++)
    {
        enum BattlerId battler = GetBattlerAtPosition(pos == 0 ? B_POSITION_PLAYER_LEFT : B_POSITION_PLAYER_RIGHT);
        struct Sprite *luch = NULL;
        const u8 *dibujo = NULL;
        u16 especie = SPECIES_NONE;

        if (battler < gBattlersCount && gBattlerSpriteIds[battler] < MAX_SPRITES)
        {
            luch = &gSprites[gBattlerSpriteIds[battler]];
            if (luch->inUse)
            {
                especie = luch->data[2];   // la especie que dibuja (ver battle_controllers.c)
                dibujo = DibujoLados(especie);
            }
        }
        for (lado = 0; lado < 2; lado++)
        {
            struct Sprite *s;
            if (!EsNuestro(sSpriteLado[pos][lado], pos, lado))
            {
                if (dibujo == NULL)
                    continue;      // no hace falta crearlo
                sSpriteLado[pos][lado] = CrearLado(pos, lado);
                if (sSpriteLado[pos][lado] == MAX_SPRITES)
                    continue;
            }
            s = &gSprites[sSpriteLado[pos][lado]];
            if (dibujo == NULL || luch == NULL || luch->invisible || !SinEscalar(luch))
            {
                s->invisible = TRUE;
                continue;
            }
            if (s->sEspecie != especie)
            {
                CpuCopy32(dibujo + lado * TILES_LADO, (void *)(OBJ_VRAM0 + s->oam.tileNum * TILE_SIZE_4BPP), TILES_LADO);
                s->sEspecie = especie;
            }
            // el luchador es de 64x64 con el centro en (x, y): cada lado, a 48 píxeles
            s->x = luch->x + luch->x2 + (lado == 0 ? -48 : 48);
            s->y = luch->y + luch->y2;
            s->x2 = s->y2 = 0;
            s->oam.paletteNum = luch->oam.paletteNum;
            s->oam.priority = luch->oam.priority;
            s->oam.objMode = luch->oam.objMode;
            s->oam.mosaic = luch->oam.mosaic;
            s->subpriority = luch->subpriority;
            s->invisible = FALSE;
        }
    }
}
