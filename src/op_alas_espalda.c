// ONE PIECE: espalda ancha de las Gears de LUFFY (y del aura de SHANKS...) en combate.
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
// SHANKS: la capa que cae por los lados y el aura de Haki que sale del recuadro
static const u32 sLados_Shanks[] = INCGFX_U32("graphics/pokemon/onepiece/shanks/back_lados.png", ".4bpp");
static const u32 sLados_ShanksEmperador[] = INCGFX_U32("graphics/pokemon/onepiece/shanks_emperador/back_lados.png", ".4bpp");
static const u32 sLados_ShanksHaki[] = INCGFX_U32("graphics/pokemon/onepiece/shanks_haki/back_lados.png", ".4bpp");
static const u32 sLados_ShanksHakiAv[] = INCGFX_U32("graphics/pokemon/onepiece/shanks_haki_av/back_lados.png", ".4bpp");
// LUCKY ROUX y BENN: la capa y el abrigo, más anchos que el recuadro
static const u32 sLados_Lucky[] = INCGFX_U32("graphics/pokemon/onepiece/luckyroux/back_lados.png", ".4bpp");
static const u32 sLados_LuckyCombate[] = INCGFX_U32("graphics/pokemon/onepiece/luckyroux_combate/back_lados.png", ".4bpp");
static const u32 sLados_LuckyMaximo[] = INCGFX_U32("graphics/pokemon/onepiece/luckyroux_maximo/back_lados.png", ".4bpp");
static const u32 sLados_Benn[] = INCGFX_U32("graphics/pokemon/onepiece/benn/back_lados.png", ".4bpp");
static const u32 sLados_BennHaki[] = INCGFX_U32("graphics/pokemon/onepiece/benn_haki/back_lados.png", ".4bpp");
static const u32 sLados_BennHakiAv[] = INCGFX_U32("graphics/pokemon/onepiece/benn_haki_av/back_lados.png", ".4bpp");
static const u32 sLados_Bonk[] = INCGFX_U32("graphics/pokemon/onepiece/bonk/back_lados.png", ".4bpp");
static const u32 sLados_BonkCombate[] = INCGFX_U32("graphics/pokemon/onepiece/bonk_combate/back_lados.png", ".4bpp");
static const u32 sLados_BonkMaximo[] = INCGFX_U32("graphics/pokemon/onepiece/bonk_maximo/back_lados.png", ".4bpp");
static const u32 sLados_Monster[] = INCGFX_U32("graphics/pokemon/onepiece/monster/back_lados.png", ".4bpp");
static const u32 sLados_MonsterCombate[] = INCGFX_U32("graphics/pokemon/onepiece/monster_combate/back_lados.png", ".4bpp");
static const u32 sLados_MonsterMaximo[] = INCGFX_U32("graphics/pokemon/onepiece/monster_maximo/back_lados.png", ".4bpp");
static const u32 sLados_SenorCosta[] = INCGFX_U32("graphics/pokemon/onepiece/senor_costa/back_lados.png", ".4bpp");

static const u8 *DibujoLados(u16 species)
{
    switch (species)
    {
    case SPECIES_OP_LUFFY_G2: return (const u8 *)sLados_G2;
    case SPECIES_OP_LUFFY_G3: return (const u8 *)sLados_G3;
    case SPECIES_OP_LUFFY_G4: return (const u8 *)sLados_G4;
    case SPECIES_OP_LUFFY_G5: return (const u8 *)sLados_G5;
    case SPECIES_OP_SHANKS:         return (const u8 *)sLados_Shanks;
    case SPECIES_OP_SHANKS_EMPERADOR: return (const u8 *)sLados_ShanksEmperador;
    case SPECIES_OP_LUCKY_ROUX:     return (const u8 *)sLados_Lucky;
    case SPECIES_OP_SHANKS_HAKI:    return (const u8 *)sLados_ShanksHaki;
    case SPECIES_OP_SHANKS_HAKI_AV: return (const u8 *)sLados_ShanksHakiAv;
    case SPECIES_OP_LUCKY_ROUX_COMBATE: return (const u8 *)sLados_LuckyCombate;
    case SPECIES_OP_LUCKY_ROUX_MAXIMO: return (const u8 *)sLados_LuckyMaximo;
    case SPECIES_OP_BENN: return (const u8 *)sLados_Benn;
    case SPECIES_OP_BENN_HAKI: return (const u8 *)sLados_BennHaki;
    case SPECIES_OP_BENN_HAKI_AV: return (const u8 *)sLados_BennHakiAv;
    case SPECIES_OP_BONK: return (const u8 *)sLados_Bonk;
    case SPECIES_OP_BONK_COMBATE: return (const u8 *)sLados_BonkCombate;
    case SPECIES_OP_BONK_MAXIMO: return (const u8 *)sLados_BonkMaximo;
    case SPECIES_OP_MONSTER: return (const u8 *)sLados_Monster;
    case SPECIES_OP_MONSTER_COMBATE: return (const u8 *)sLados_MonsterCombate;
    case SPECIES_OP_MONSTER_MAXIMO: return (const u8 *)sLados_MonsterMaximo;
    case SPECIES_OP_SENOR_COSTA:    return (const u8 *)sLados_SenorCosta;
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
#define sMatriz  data[4]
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
    gSprites[id].sMatriz = 0xFF;
    gSprites[id].affineAnimBeginning = FALSE;
    gSprites[id].affineAnimPaused = TRUE;   // su matriz la pone OP_AlasEspaldaActualizar
    gSprites[id].invisible = TRUE;
    return id;
}

// Copia al lado la escala o el giro del luchador (cuando se hincha al activar una Gear,
// encoge, etc.) con una matriz propia, para que el lado crezca con él y no se vea el recorte.
static void SeguirAfin(struct Sprite *s, struct Sprite *luch, s32 tx, s16 *dx, s16 *dy)
{
    struct OamMatrix *m;
    s32 det;
    u8 modo = luch->oam.affineMode;

    if (modo == ST_OAM_AFFINE_ERASE)
        modo = ST_OAM_AFFINE_OFF;
    if (modo != ST_OAM_AFFINE_OFF && s->sMatriz == 0xFF)
    {
        u8 mat = AllocOamMatrix();
        if (mat == 0xFF)
            modo = ST_OAM_AFFINE_OFF;
        else
            s->sMatriz = mat;
    }
    if (s->oam.affineMode != modo)
    {
        s->oam.affineMode = modo;
        CalcCenterToCornerVec(s, SPRITE_SHAPE(32x64), SPRITE_SIZE(32x64), modo);
    }
    *dx = tx;
    *dy = 0;
    if (modo == ST_OAM_AFFINE_OFF)
        return;
    m = &gOamMatrices[luch->oam.matrixNum];
    gOamMatrices[s->sMatriz] = *m;
    s->oam.matrixNum = s->sMatriz;
    // la matriz pasa de pantalla a dibujo: el centro del lado está en la inversa
    det = m->a * m->d - m->b * m->c;
    if (det != 0)
    {
        *dx = (m->d * tx * 256) / det;
        *dy = (-m->c * tx * 256) / det;
    }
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
            if (dibujo == NULL || luch == NULL || luch->invisible)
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
            {
                s16 dx, dy;
                SeguirAfin(s, luch, lado == 0 ? -48 : 48, &dx, &dy);
                s->x = luch->x + luch->x2 + dx;
                s->y = luch->y + luch->y2 + dy;
            }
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

// ¿El luchador lleva una Gear con lados? (battle_anim_status_effects.c: la animación de subir
// o bajar características copia solo el recuadro de 64x64 al fondo y se vería el corte)
bool32 OP_AlasEsGear(u32 battler)
{
    if (battler >= gBattlersCount || gBattlerSpriteIds[battler] >= MAX_SPRITES || !gSprites[gBattlerSpriteIds[battler]].inUse)
        return FALSE;
    if (GetBattlerSide(battler) != B_SIDE_PLAYER)
        return FALSE;
    return DibujoLados(gSprites[gBattlerSpriteIds[battler]].data[2]) != NULL;
}
