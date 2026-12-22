// ONE PIECE: animaciones de ataque propias.
//
// Idea: un "controlador" (el puño, el pie, la cabeza o la palma de Luffy) se mueve
// según un modo (recto, barrido, hacha, metralleta, campana) y deja su posición en
// sPunta[slot]. Los tramos de goma (OP_AnimTramo) se colocan cada fotograma en línea
// entre el hombro del atacante y esa punta: así el brazo se estira y se recoge.
// Todos los tramos de un brazo (y el puño) comparten una matriz afín que se gira hacia
// donde apunta el brazo, así se ve un brazo continuo en vez de una cadena de bolas.
// Hay dos ranuras para poder estirar dos brazos a la vez (Bazooka Goma).
//
// También hay un proyectil lineal genérico (bala, fusil, navaja, saco, anillos y
// mandíbulas del rey marino, insignia de la Marina).

#include "global.h"
#include "battle_anim.h"
#include "random.h"
#include "sprite.h"
#include "op_battle_anims.h"
#include "constants/battle_anim.h"

// ---------------------------------------------------------------- gráficos
const u32 gBattleAnimSpriteGfx_OP_Puno[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/puno.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Puno[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/puno.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Goma[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/goma.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Goma[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/goma.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Pie[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/pie.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Pie[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/pie.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Cabeza[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/cabeza.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Cabeza[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/cabeza.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Palma[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/palma.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Palma[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/palma.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Anillo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/anillo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Anillo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/anillo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Mandibula[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/mandibula.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Mandibula[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/mandibula.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Bala[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bala.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Bala[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bala.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Fusil[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/fusil.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Fusil[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/fusil.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Navaja[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/navaja.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Navaja[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/navaja.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Saco[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/saco.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Saco[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/saco.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Insignia[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/insignia.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Insignia[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/insignia.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Botella[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/botella.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Botella[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/botella.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Periodico[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/periodico.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Periodico[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/periodico.pal", ".gbapal");
// efectos de las técnicas de Luffy (dibujos del usuario)
const u32 gBattleAnimSpriteGfx_OP_Fuego[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/fuego.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Fuego[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/fuego.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Estrella[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/estrella.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Estrella[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/estrella.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Humo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/humo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Humo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/humo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Torbellino[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/torbellino.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Torbellino[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/torbellino.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Rocas[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/rocas.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Rocas[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/rocas.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Estela[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/estela.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Estela[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/estela.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Aura[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/aura.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Aura[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/aura.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Haki[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/haki.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Haki[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/haki.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Nube[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/nube.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Nube[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/nube.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_Gigante[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/gigante.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_Gigante[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/gigante.pal", ".gbapal");
// efectos de las técnicas de Shanks (dibujos del usuario)
const u32 gBattleAnimSpriteGfx_OP_ShCorte[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sh_corte.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ShCorte[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sh_corte.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ShCorteRojo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sh_corte_rojo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ShCorteRojo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sh_corte_rojo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ShConquistador[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sh_conquistador.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ShConquistador[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sh_conquistador.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ShPulso[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sh_pulso.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ShPulso[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sh_pulso.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ShAura[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sh_aura.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ShAura[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sh_aura.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ShRayo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sh_rayo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ShRayo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sh_rayo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ShChoque[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sh_choque.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ShChoque[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sh_choque.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ShRafaga[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sh_rafaga.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ShRafaga[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sh_rafaga.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ShOnda[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sh_onda.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ShOnda[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sh_onda.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ShVelocidad[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sh_velocidad.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ShVelocidad[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sh_velocidad.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ShDestello[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sh_destello.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ShDestello[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sh_destello.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ShBarco[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sh_barco.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ShBarco[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sh_barco.pal", ".gbapal");
// ONE PIECE TRIPULACION GFX BEGIN (op_tools/sprites/efectos_tripulacion.py)
const u32 gBattleAnimSpriteGfx_OP_LkDisparo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/lk_disparo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_LkDisparo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/lk_disparo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_LkEscopeta[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/lk_escopeta.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_LkEscopeta[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/lk_escopeta.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_LkImpacto[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/lk_impacto.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_LkImpacto[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/lk_impacto.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_LkHumo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/lk_humo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_LkHumo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/lk_humo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_LkOnda[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/lk_onda.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_LkOnda[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/lk_onda.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_LkCarga[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/lk_carga.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_LkCarga[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/lk_carga.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_LkChoque[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/lk_choque.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_LkChoque[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/lk_choque.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_LkRafaga[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/lk_rafaga.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_LkRafaga[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/lk_rafaga.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_LkPolvo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/lk_polvo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_LkPolvo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/lk_polvo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_LkDerribo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/lk_derribo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_LkDerribo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/lk_derribo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_LkMira[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/lk_mira.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_LkMira[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/lk_mira.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_LkExplosion[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/lk_explosion.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_LkExplosion[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/lk_explosion.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_LkCura[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/lk_cura.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_LkCura[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/lk_cura.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_LkFuego[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/lk_fuego.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_LkFuego[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/lk_fuego.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_LkCarne[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/lk_carne.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_LkCarne[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/lk_carne.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BnDisparo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bn_disparo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BnDisparo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bn_disparo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BnPrecision[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bn_precision.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BnPrecision[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bn_precision.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BnObservacion[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bn_observacion.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BnObservacion[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bn_observacion.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BnConquistador[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bn_conquistador.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BnConquistador[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bn_conquistador.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BnPresion[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bn_presion.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BnPresion[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bn_presion.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BnViento[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bn_viento.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BnViento[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bn_viento.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BnImpacto[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bn_impacto.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BnImpacto[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bn_impacto.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BnDestello[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bn_destello.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BnDestello[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bn_destello.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BnAura[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bn_aura.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BnAura[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bn_aura.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BnHumo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bn_humo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BnHumo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bn_humo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_YaFogonazo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/ya_fogonazo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_YaFogonazo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/ya_fogonazo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_YaImpacto[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/ya_impacto.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_YaImpacto[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/ya_impacto.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_YaBala[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/ya_bala.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_YaBala[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/ya_bala.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_YaEstela[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/ya_estela.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_YaEstela[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/ya_estela.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_YaMira[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/ya_mira.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_YaMira[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/ya_mira.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_YaOjo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/ya_ojo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_YaOjo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/ya_ojo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_YaFoco[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/ya_foco.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_YaFoco[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/ya_foco.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_YaOndas[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/ya_ondas.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_YaOndas[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/ya_ondas.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_YaEstelar[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/ya_estelar.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_YaEstelar[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/ya_estelar.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BkImpacto[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bk_impacto.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BkImpacto[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bk_impacto.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BkGolpe[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bk_golpe.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BkGolpe[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bk_golpe.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BkEstela[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bk_estela.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BkEstela[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bk_estela.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BkOndas[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bk_ondas.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BkOndas[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bk_ondas.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BkPolvo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bk_polvo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BkPolvo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bk_polvo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BkEscombros[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bk_escombros.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BkEscombros[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bk_escombros.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BkRoca[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bk_roca.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BkRoca[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bk_roca.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BkEstallido[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bk_estallido.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BkEstallido[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bk_estallido.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_BkRojo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/bk_rojo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_BkRojo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/bk_rojo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_MoChispa[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/mo_chispa.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_MoChispa[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/mo_chispa.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_MoImpacto[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/mo_impacto.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_MoImpacto[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/mo_impacto.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_MoGolpe[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/mo_golpe.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_MoGolpe[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/mo_golpe.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_MoEstela[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/mo_estela.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_MoEstela[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/mo_estela.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_MoTajo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/mo_tajo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_MoTajo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/mo_tajo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_MoHuella[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/mo_huella.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_MoHuella[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/mo_huella.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_MoEspiral[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/mo_espiral.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_MoEspiral[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/mo_espiral.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_MoNube[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/mo_nube.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_MoNube[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/mo_nube.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_MoSalto[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/mo_salto.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_MoSalto[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/mo_salto.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ScGota[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sc_gota.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ScGota[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sc_gota.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ScSalpica[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sc_salpica.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ScSalpica[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sc_salpica.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ScFauces[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sc_fauces.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ScFauces[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sc_fauces.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ScCierra[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sc_cierra.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ScCierra[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sc_cierra.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ScOla[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sc_ola.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ScOla[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sc_ola.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_ScOleaje[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/sc_oleaje.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_ScOleaje[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/sc_oleaje.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_HgTajito[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/hg_tajito.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_HgTajito[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/hg_tajito.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_HgTajo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/hg_tajo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_HgTajo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/hg_tajo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_HgRafaga[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/hg_rafaga.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_HgRafaga[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/hg_rafaga.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_HgCarrera[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/hg_carrera.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_HgCarrera[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/hg_carrera.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_HgMedia[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/hg_media.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_HgMedia[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/hg_media.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_HgDestello[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/hg_destello.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_HgDestello[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/hg_destello.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_HgCorte[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/hg_corte.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_HgCorte[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/hg_corte.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_HgPolvo[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/hg_polvo.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_HgPolvo[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/hg_polvo.pal", ".gbapal");
const u32 gBattleAnimSpriteGfx_OP_HgViento[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/hg_viento.png", ".4bpp.smol");
const u16 gBattleAnimSpritePal_OP_HgViento[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/hg_viento.pal", ".gbapal");
// ONE PIECE TRIPULACION GFX END

// ---------------------------------------------------------------- estado compartido
struct PuntaGoma
{
    s16 x, y;      // punta (puño, pie...)
    s16 ox, oy;    // hombro del atacante
    s16 tx, ty;    // objetivo
    s16 px, py;    // punto intermedio (barrido, hacha, campana)
    s16 modo, ida, espera, t;
    bool8 activa;
    u8 matriz;     // matriz afín compartida por los tramos (y el puño): gira el brazo
};

static EWRAM_DATA struct PuntaGoma sPunta[2] = {0};

static void OP_AnimControlador(struct Sprite *sprite);
static void OP_AnimTramo(struct Sprite *sprite);
static void OP_AnimLineal(struct Sprite *sprite);

// ---------------------------------------------------------------- plantillas
static const union AnimCmd sAnim_Frame0[] = { ANIMCMD_FRAME(0, 1), ANIMCMD_END };
static const union AnimCmd sAnim_Frame1_16x16[] = { ANIMCMD_FRAME(4, 1), ANIMCMD_END };
static const union AnimCmd sAnim_Frame1_64x32[] = { ANIMCMD_FRAME(32, 1), ANIMCMD_END };
static const union AnimCmd *const sAnims_Frame0[] = { sAnim_Frame0 };
static const union AnimCmd *const sAnims_Fogonazo[] = { sAnim_Frame1_16x16 };
static const union AnimCmd *const sAnims_MandibulaAbajo[] = { sAnim_Frame1_64x32 };

#define PLANTILLA(nombre, tag, tam, cb) \
const struct SpriteTemplate nombre = \
{ \
    .tileTag = tag, \
    .paletteTag = tag, \
    .oam = &gOamData_AffineOff_ObjNormal_##tam, \
    .anims = sAnims_Frame0, \
    .images = NULL, \
    .affineAnims = gDummySpriteAffineAnimTable, \
    .callback = cb, \
}

PLANTILLA(gOPPunoSpriteTemplate, ANIM_TAG_OP_PUNO, 32x32, OP_AnimControlador);
PLANTILLA(gOPPieSpriteTemplate, ANIM_TAG_OP_PIE, 32x32, OP_AnimControlador);
PLANTILLA(gOPCabezaSpriteTemplate, ANIM_TAG_OP_CABEZA, 32x32, OP_AnimControlador);
PLANTILLA(gOPPalmaSpriteTemplate, ANIM_TAG_OP_PALMA, 32x32, OP_AnimControlador);
PLANTILLA(gOPTramoSpriteTemplate, ANIM_TAG_OP_GOMA, 16x16, OP_AnimTramo);
PLANTILLA(gOPPunoLinealSpriteTemplate, ANIM_TAG_OP_PUNO, 32x32, OP_AnimLineal);
PLANTILLA(gOPAnilloSpriteTemplate, ANIM_TAG_OP_ANILLO, 64x32, OP_AnimLineal);
PLANTILLA(gOPMandibulaArribaSpriteTemplate, ANIM_TAG_OP_MANDIBULA, 64x32, OP_AnimLineal);
PLANTILLA(gOPBalaSpriteTemplate, ANIM_TAG_OP_BALA, 16x16, OP_AnimLineal);
PLANTILLA(gOPFusilSpriteTemplate, ANIM_TAG_OP_FUSIL, 32x32, OP_AnimLineal);
PLANTILLA(gOPNavajaSpriteTemplate, ANIM_TAG_OP_NAVAJA, 32x32, OP_AnimLineal);
PLANTILLA(gOPSacoSpriteTemplate, ANIM_TAG_OP_SACO, 32x32, OP_AnimLineal);
PLANTILLA(gOPInsigniaSpriteTemplate, ANIM_TAG_OP_INSIGNIA, 16x16, OP_AnimLineal);
PLANTILLA(gOPBotellaSpriteTemplate, ANIM_TAG_OP_BOTELLA, 32x32, OP_AnimLineal);
PLANTILLA(gOPPeriodicoSpriteTemplate, ANIM_TAG_OP_PERIODICO, 32x32, OP_AnimLineal);
PLANTILLA(gOPFuegoSpriteTemplate, ANIM_TAG_OP_FUEGO, 32x16, OP_AnimLineal);
PLANTILLA(gOPEstrellaSpriteTemplate, ANIM_TAG_OP_ESTRELLA, 32x32, OP_AnimLineal);
PLANTILLA(gOPHumoSpriteTemplate, ANIM_TAG_OP_HUMO, 32x32, OP_AnimLineal);
PLANTILLA(gOPTorbellinoSpriteTemplate, ANIM_TAG_OP_TORBELLINO, 32x32, OP_AnimLineal);
PLANTILLA(gOPRocasSpriteTemplate, ANIM_TAG_OP_ROCAS, 32x32, OP_AnimLineal);
PLANTILLA(gOPEstelaSpriteTemplate, ANIM_TAG_OP_ESTELA, 64x32, OP_AnimLineal);
PLANTILLA(gOPAuraSpriteTemplate, ANIM_TAG_OP_AURA, 32x32, OP_AnimLineal);
PLANTILLA(gOPHakiSpriteTemplate, ANIM_TAG_OP_HAKI, 64x64, OP_AnimLineal);
PLANTILLA(gOPNubeSpriteTemplate, ANIM_TAG_OP_NUBE, 64x64, OP_AnimLineal);
PLANTILLA(gOPGiganteSpriteTemplate, ANIM_TAG_OP_GIGANTE, 64x32, OP_AnimLineal);
PLANTILLA(gOPShCorteSpriteTemplate, ANIM_TAG_OP_SH_CORTE, 32x32, OP_AnimLineal);
PLANTILLA(gOPShCorteRojoSpriteTemplate, ANIM_TAG_OP_SH_CORTE_ROJO, 32x32, OP_AnimLineal);
PLANTILLA(gOPShConquistadorSpriteTemplate, ANIM_TAG_OP_SH_CONQUISTADOR, 64x64, OP_AnimLineal);
PLANTILLA(gOPShPulsoSpriteTemplate, ANIM_TAG_OP_SH_PULSO, 64x32, OP_AnimLineal);
PLANTILLA(gOPShAuraSpriteTemplate, ANIM_TAG_OP_SH_AURA, 32x32, OP_AnimLineal);
PLANTILLA(gOPShRayoSpriteTemplate, ANIM_TAG_OP_SH_RAYO, 64x32, OP_AnimLineal);
PLANTILLA(gOPShChoqueSpriteTemplate, ANIM_TAG_OP_SH_CHOQUE, 32x32, OP_AnimLineal);
PLANTILLA(gOPShRafagaSpriteTemplate, ANIM_TAG_OP_SH_RAFAGA, 32x32, OP_AnimLineal);
PLANTILLA(gOPShOndaSpriteTemplate, ANIM_TAG_OP_SH_ONDA, 64x32, OP_AnimLineal);
PLANTILLA(gOPShVelocidadSpriteTemplate, ANIM_TAG_OP_SH_VELOCIDAD, 32x32, OP_AnimLineal);
PLANTILLA(gOPShDestelloSpriteTemplate, ANIM_TAG_OP_SH_DESTELLO, 32x32, OP_AnimLineal);
PLANTILLA(gOPShBarcoSpriteTemplate, ANIM_TAG_OP_SH_BARCO, 64x32, OP_AnimLineal);
// ONE PIECE TRIPULACION PLANTILLAS BEGIN
PLANTILLA(gOPLkDisparoSpriteTemplate, ANIM_TAG_OP_LK_DISPARO, 32x32, OP_AnimLineal);
PLANTILLA(gOPLkEscopetaSpriteTemplate, ANIM_TAG_OP_LK_ESCOPETA, 64x32, OP_AnimLineal);
PLANTILLA(gOPLkImpactoSpriteTemplate, ANIM_TAG_OP_LK_IMPACTO, 32x32, OP_AnimLineal);
PLANTILLA(gOPLkHumoSpriteTemplate, ANIM_TAG_OP_LK_HUMO, 32x32, OP_AnimLineal);
PLANTILLA(gOPLkOndaSpriteTemplate, ANIM_TAG_OP_LK_ONDA, 32x32, OP_AnimLineal);
PLANTILLA(gOPLkCargaSpriteTemplate, ANIM_TAG_OP_LK_CARGA, 64x32, OP_AnimLineal);
PLANTILLA(gOPLkChoqueSpriteTemplate, ANIM_TAG_OP_LK_CHOQUE, 32x32, OP_AnimLineal);
PLANTILLA(gOPLkRafagaSpriteTemplate, ANIM_TAG_OP_LK_RAFAGA, 32x32, OP_AnimLineal);
PLANTILLA(gOPLkPolvoSpriteTemplate, ANIM_TAG_OP_LK_POLVO, 32x32, OP_AnimLineal);
PLANTILLA(gOPLkDerriboSpriteTemplate, ANIM_TAG_OP_LK_DERRIBO, 32x32, OP_AnimLineal);
PLANTILLA(gOPLkMiraSpriteTemplate, ANIM_TAG_OP_LK_MIRA, 32x32, OP_AnimLineal);
PLANTILLA(gOPLkExplosionSpriteTemplate, ANIM_TAG_OP_LK_EXPLOSION, 32x32, OP_AnimLineal);
PLANTILLA(gOPLkCuraSpriteTemplate, ANIM_TAG_OP_LK_CURA, 32x32, OP_AnimLineal);
PLANTILLA(gOPLkFuegoSpriteTemplate, ANIM_TAG_OP_LK_FUEGO, 32x32, OP_AnimLineal);
PLANTILLA(gOPLkCarneSpriteTemplate, ANIM_TAG_OP_LK_CARNE, 32x32, OP_AnimLineal);
PLANTILLA(gOPBnDisparoSpriteTemplate, ANIM_TAG_OP_BN_DISPARO, 32x32, OP_AnimLineal);
PLANTILLA(gOPBnPrecisionSpriteTemplate, ANIM_TAG_OP_BN_PRECISION, 64x32, OP_AnimLineal);
PLANTILLA(gOPBnObservacionSpriteTemplate, ANIM_TAG_OP_BN_OBSERVACION, 32x32, OP_AnimLineal);
PLANTILLA(gOPBnConquistadorSpriteTemplate, ANIM_TAG_OP_BN_CONQUISTADOR, 32x32, OP_AnimLineal);
PLANTILLA(gOPBnPresionSpriteTemplate, ANIM_TAG_OP_BN_PRESION, 32x32, OP_AnimLineal);
PLANTILLA(gOPBnVientoSpriteTemplate, ANIM_TAG_OP_BN_VIENTO, 64x32, OP_AnimLineal);
PLANTILLA(gOPBnImpactoSpriteTemplate, ANIM_TAG_OP_BN_IMPACTO, 32x32, OP_AnimLineal);
PLANTILLA(gOPBnDestelloSpriteTemplate, ANIM_TAG_OP_BN_DESTELLO, 32x32, OP_AnimLineal);
PLANTILLA(gOPBnAuraSpriteTemplate, ANIM_TAG_OP_BN_AURA, 32x32, OP_AnimLineal);
PLANTILLA(gOPBnHumoSpriteTemplate, ANIM_TAG_OP_BN_HUMO, 32x32, OP_AnimLineal);
PLANTILLA(gOPYaFogonazoSpriteTemplate, ANIM_TAG_OP_YA_FOGONAZO, 32x32, OP_AnimLineal);
PLANTILLA(gOPYaImpactoSpriteTemplate, ANIM_TAG_OP_YA_IMPACTO, 32x32, OP_AnimLineal);
PLANTILLA(gOPYaBalaSpriteTemplate, ANIM_TAG_OP_YA_BALA, 64x32, OP_AnimLineal);
PLANTILLA(gOPYaEstelaSpriteTemplate, ANIM_TAG_OP_YA_ESTELA, 64x32, OP_AnimLineal);
PLANTILLA(gOPYaMiraSpriteTemplate, ANIM_TAG_OP_YA_MIRA, 32x32, OP_AnimLineal);
PLANTILLA(gOPYaOjoSpriteTemplate, ANIM_TAG_OP_YA_OJO, 64x32, OP_AnimLineal);
PLANTILLA(gOPYaFocoSpriteTemplate, ANIM_TAG_OP_YA_FOCO, 32x32, OP_AnimLineal);
PLANTILLA(gOPYaOndasSpriteTemplate, ANIM_TAG_OP_YA_ONDAS, 64x32, OP_AnimLineal);
PLANTILLA(gOPYaEstelarSpriteTemplate, ANIM_TAG_OP_YA_ESTELAR, 64x32, OP_AnimLineal);
PLANTILLA(gOPBkImpactoSpriteTemplate, ANIM_TAG_OP_BK_IMPACTO, 32x32, OP_AnimLineal);
PLANTILLA(gOPBkGolpeSpriteTemplate, ANIM_TAG_OP_BK_GOLPE, 64x32, OP_AnimLineal);
PLANTILLA(gOPBkEstelaSpriteTemplate, ANIM_TAG_OP_BK_ESTELA, 64x32, OP_AnimLineal);
PLANTILLA(gOPBkOndasSpriteTemplate, ANIM_TAG_OP_BK_ONDAS, 64x32, OP_AnimLineal);
PLANTILLA(gOPBkPolvoSpriteTemplate, ANIM_TAG_OP_BK_POLVO, 64x32, OP_AnimLineal);
PLANTILLA(gOPBkEscombrosSpriteTemplate, ANIM_TAG_OP_BK_ESCOMBROS, 64x32, OP_AnimLineal);
PLANTILLA(gOPBkRocaSpriteTemplate, ANIM_TAG_OP_BK_ROCA, 32x32, OP_AnimLineal);
PLANTILLA(gOPBkEstallidoSpriteTemplate, ANIM_TAG_OP_BK_ESTALLIDO, 64x32, OP_AnimLineal);
PLANTILLA(gOPBkRojoSpriteTemplate, ANIM_TAG_OP_BK_ROJO, 64x32, OP_AnimLineal);
PLANTILLA(gOPMoChispaSpriteTemplate, ANIM_TAG_OP_MO_CHISPA, 32x32, OP_AnimLineal);
PLANTILLA(gOPMoImpactoSpriteTemplate, ANIM_TAG_OP_MO_IMPACTO, 32x32, OP_AnimLineal);
PLANTILLA(gOPMoGolpeSpriteTemplate, ANIM_TAG_OP_MO_GOLPE, 64x32, OP_AnimLineal);
PLANTILLA(gOPMoEstelaSpriteTemplate, ANIM_TAG_OP_MO_ESTELA, 64x32, OP_AnimLineal);
PLANTILLA(gOPMoTajoSpriteTemplate, ANIM_TAG_OP_MO_TAJO, 32x32, OP_AnimLineal);
PLANTILLA(gOPMoHuellaSpriteTemplate, ANIM_TAG_OP_MO_HUELLA, 32x32, OP_AnimLineal);
PLANTILLA(gOPMoEspiralSpriteTemplate, ANIM_TAG_OP_MO_ESPIRAL, 32x32, OP_AnimLineal);
PLANTILLA(gOPMoNubeSpriteTemplate, ANIM_TAG_OP_MO_NUBE, 32x32, OP_AnimLineal);
PLANTILLA(gOPMoSaltoSpriteTemplate, ANIM_TAG_OP_MO_SALTO, 64x32, OP_AnimLineal);
PLANTILLA(gOPScGotaSpriteTemplate, ANIM_TAG_OP_SC_GOTA, 32x32, OP_AnimLineal);
PLANTILLA(gOPScSalpicaSpriteTemplate, ANIM_TAG_OP_SC_SALPICA, 32x32, OP_AnimLineal);
PLANTILLA(gOPScFaucesSpriteTemplate, ANIM_TAG_OP_SC_FAUCES, 64x64, OP_AnimLineal);
PLANTILLA(gOPScCierraSpriteTemplate, ANIM_TAG_OP_SC_CIERRA, 64x64, OP_AnimLineal);
PLANTILLA(gOPScOlaSpriteTemplate, ANIM_TAG_OP_SC_OLA, 64x32, OP_AnimLineal);
PLANTILLA(gOPScOleajeSpriteTemplate, ANIM_TAG_OP_SC_OLEAJE, 64x32, OP_AnimLineal);
PLANTILLA(gOPHgTajitoSpriteTemplate, ANIM_TAG_OP_HG_TAJITO, 32x32, OP_AnimLineal);
PLANTILLA(gOPHgTajoSpriteTemplate, ANIM_TAG_OP_HG_TAJO, 32x32, OP_AnimLineal);
PLANTILLA(gOPHgRafagaSpriteTemplate, ANIM_TAG_OP_HG_RAFAGA, 32x32, OP_AnimLineal);
PLANTILLA(gOPHgCarreraSpriteTemplate, ANIM_TAG_OP_HG_CARRERA, 32x32, OP_AnimLineal);
PLANTILLA(gOPHgMediaSpriteTemplate, ANIM_TAG_OP_HG_MEDIA, 64x32, OP_AnimLineal);
PLANTILLA(gOPHgDestelloSpriteTemplate, ANIM_TAG_OP_HG_DESTELLO, 32x32, OP_AnimLineal);
PLANTILLA(gOPHgCorteSpriteTemplate, ANIM_TAG_OP_HG_CORTE, 64x32, OP_AnimLineal);
PLANTILLA(gOPHgPolvoSpriteTemplate, ANIM_TAG_OP_HG_POLVO, 64x32, OP_AnimLineal);
PLANTILLA(gOPHgVientoSpriteTemplate, ANIM_TAG_OP_HG_VIENTO, 64x32, OP_AnimLineal);
// ONE PIECE TRIPULACION PLANTILLAS END

const struct SpriteTemplate gOPMandibulaAbajoSpriteTemplate =
{
    .tileTag = ANIM_TAG_OP_MANDIBULA,
    .paletteTag = ANIM_TAG_OP_MANDIBULA,
    .oam = &gOamData_AffineOff_ObjNormal_64x32,
    .anims = sAnims_MandibulaAbajo,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = OP_AnimLineal,
};

const struct SpriteTemplate gOPFogonazoSpriteTemplate =
{
    .tileTag = ANIM_TAG_OP_BALA,
    .paletteTag = ANIM_TAG_OP_BALA,
    .oam = &gOamData_AffineOff_ObjNormal_16x16,
    .anims = sAnims_Fogonazo,
    .images = NULL,
    .affineAnims = gDummySpriteAffineAnimTable,
    .callback = OP_AnimLineal,
};

// ---------------------------------------------------------------- utilidades
static bool8 AtacanteEsRival(void)
{
    return GetBattlerSide(gBattleAnimAttacker) == B_SIDE_OPPONENT;
}

// Dirección "hacia el rival": +1 si el atacante es nuestro (abajo a la izquierda).
static s16 Sentido(void)
{
    return AtacanteEsRival() ? -1 : 1;
}

// El puño y la palma giran con el brazo; el pie y la cabeza no.
static bool8 GiraConElBrazo(struct Sprite *sprite)
{
    return sprite->template == &gOPPunoSpriteTemplate || sprite->template == &gOPPalmaSpriteTemplate;
}

// Usa la matriz compartida del brazo sin que el motor de sprites la toque.
static void UsarMatriz(struct Sprite *sprite, u8 matriz)
{
    sprite->oam.affineMode = ST_OAM_AFFINE_NORMAL;
    sprite->oam.matrixNum = matriz;
    sprite->affineAnimPaused = TRUE;
}

// Antes de destruir: que DestroyAnimSprite no libere la matriz compartida.
static void SoltarMatriz(struct Sprite *sprite)
{
    sprite->oam.affineMode = ST_OAM_AFFINE_OFF;
    sprite->oam.matrixNum = 0;
}

static s16 Interp(s16 a, s16 b, s32 t, s32 total)
{
    if (total <= 0)
        return b;
    return a + (s16)(((s32)(b - a) * t) / total);
}

// ---------------------------------------------------------------- controlador
// arg0 modo, arg1 ranura, arg2 fotogramas de ida, arg3 fotogramas de espera,
// arg4/arg5 desplazamiento sobre el objetivo (x se invierte si ataca el rival).
enum
{
    MODO_RECTO,
    MODO_BARRIDO,
    MODO_HACHA,
    MODO_METRALLETA,
    MODO_CAMPANA,
};

static void OP_AnimControlador(struct Sprite *sprite)
{
    struct PuntaGoma *p;
    s16 sentido = Sentido();
    s16 t, ida, espera, fin;

    if (sprite->data[7] == 0)
    {
        sprite->data[7] = 1;
        sprite->data[0] = gBattleAnimArgs[1] & 1;
        p = &sPunta[sprite->data[0]];
        p->modo = gBattleAnimArgs[0];
        p->ida = gBattleAnimArgs[2] > 0 ? gBattleAnimArgs[2] : 1;
        p->espera = gBattleAnimArgs[3];
        p->t = 0;
        p->tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2) + gBattleAnimArgs[4] * sentido;
        p->ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[5];
        p->ox = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) + 10 * sentido;
        p->oy = GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) - 4 * sentido;
        if (sprite->data[0] == 1)
            p->oy += 10;
        p->x = p->ox;
        p->y = p->oy;
        p->activa = TRUE;
        p->matriz = AllocOamMatrix();
        if (p->matriz != 0xFF && GiraConElBrazo(sprite))
            UsarMatriz(sprite, p->matriz);
        else if (AtacanteEsRival())
            sprite->oam.matrixNum |= ST_OAM_HFLIP;
        switch (p->modo)
        {
        case MODO_BARRIDO:
            p->px = p->tx - 30 * sentido;
            p->py = p->ty + 18;
            break;
        case MODO_HACHA:
            p->px = p->tx;
            p->py = p->ty - 60;
            break;
        case MODO_CAMPANA:
            p->px = p->ox - 22 * sentido;
            p->py = p->oy + 10;
            break;
        default:
            p->px = p->tx;
            p->py = p->ty;
            break;
        }
    }

    p = &sPunta[sprite->data[0]];
    t = p->t;
    ida = p->ida;
    espera = p->espera;
    switch (p->modo)
    {
    case MODO_RECTO:
    default:
        fin = ida * 2 + espera;
        if (t < ida)
            p->x = Interp(p->ox, p->tx, t, ida), p->y = Interp(p->oy, p->ty, t, ida);
        else if (t < ida + espera)
            p->x = p->tx, p->y = p->ty;
        else
            p->x = Interp(p->tx, p->ox, t - ida - espera, ida), p->y = Interp(p->ty, p->oy, t - ida - espera, ida);
        break;
    case MODO_BARRIDO:
    {
        // ida hasta un lado del objetivo, barrido de lado a lado y vuelta
        s16 qx = p->tx + 30 * sentido, qy = p->ty - 10;
        fin = ida * 2 + espera;
        if (t < ida)
            p->x = Interp(p->ox, p->px, t, ida), p->y = Interp(p->oy, p->py, t, ida);
        else if (t < ida + espera)
            p->x = Interp(p->px, qx, t - ida, espera), p->y = Interp(p->py, qy, t - ida, espera);
        else
            p->x = Interp(qx, p->ox, t - ida - espera, ida), p->y = Interp(qy, p->oy, t - ida - espera, ida);
        break;
    }
    case MODO_HACHA:
        // sube muy alto, cae de golpe sobre el objetivo, espera y vuelve
        fin = ida + 6 + espera + ida;
        if (t < ida)
            p->x = Interp(p->ox, p->px, t, ida), p->y = Interp(p->oy, p->py, t, ida);
        else if (t < ida + 6)
            p->x = p->tx, p->y = Interp(p->py, p->ty, t - ida, 6);
        else if (t < ida + 6 + espera)
            p->x = p->tx, p->y = p->ty;
        else
            p->x = Interp(p->tx, p->ox, t - ida - 6 - espera, ida), p->y = Interp(p->ty, p->oy, t - ida - 6 - espera, ida);
        break;
    case MODO_METRALLETA:
        // puñetazos a sitios distintos del objetivo, uno cada 2 fotogramas
        fin = espera;
        if ((t & 1) == 0)
        {
            p->x = p->tx + (s16)(Random() % 41) - 20;
            p->y = p->ty + (s16)(Random() % 37) - 20;
        }
        break;
    case MODO_CAMPANA:
        // la cabeza se va hacia atrás (se estira el cuello) y sale disparada
        fin = ida * 3 + espera;
        if (t < ida)
            p->x = Interp(p->ox, p->px, t, ida), p->y = Interp(p->oy - 6, p->py, t, ida);
        else if (t < ida * 2)
            p->x = Interp(p->px, p->tx, t - ida, ida), p->y = Interp(p->py, p->ty, t - ida, ida);
        else if (t < ida * 2 + espera)
            p->x = p->tx, p->y = p->ty;
        else
            p->x = Interp(p->tx, p->ox, t - ida * 2 - espera, ida), p->y = Interp(p->ty, p->oy, t - ida * 2 - espera, ida);
        break;
    }

    sprite->x = p->x;
    sprite->y = p->y;
    sprite->x2 = sprite->y2 = 0;
    if (p->matriz != 0xFF)
    {
        s16 dx = p->x - p->ox, dy = p->y - p->oy;
        if (dx != 0 || dy != 0)
            SetOamMatrixRotationScaling(p->matriz, 0x100, 0x100, ArcTan2Neg(dx, dy));
    }
    if (++p->t > fin)
    {
        p->activa = FALSE;
        if (p->matriz != 0xFF)
        {
            if (GiraConElBrazo(sprite))
                SoltarMatriz(sprite);
            FreeOamMatrix(p->matriz);
            p->matriz = 0xFF;
        }
        DestroyAnimSprite(sprite);
    }
}

// ---------------------------------------------------------------- tramo de goma
// arg0 ranura, arg1 índice i, arg2 total n.  Se coloca en la recta hombro-punta.
static void OP_AnimTramo(struct Sprite *sprite)
{
    struct PuntaGoma *p;

    if (sprite->data[7] == 0)
    {
        sprite->data[7] = 1;
        sprite->data[0] = gBattleAnimArgs[0] & 1;
        sprite->data[1] = gBattleAnimArgs[1];
        sprite->data[2] = gBattleAnimArgs[2] > 0 ? gBattleAnimArgs[2] : 1;
    }
    p = &sPunta[sprite->data[0]];
    if (!p->activa)
    {
        SoltarMatriz(sprite);
        sprite->invisible = TRUE;
        DestroyAnimSprite(sprite);
        return;
    }
    if (p->matriz != 0xFF && sprite->oam.affineMode == ST_OAM_AFFINE_OFF)
        UsarMatriz(sprite, p->matriz);
    sprite->x = Interp(p->ox, p->x, sprite->data[1], sprite->data[2]);
    sprite->y = Interp(p->oy, p->y, sprite->data[1], sprite->data[2]);
    // si el brazo está recogido, los tramos se esconden
    {
        s32 dx = p->x - p->ox, dy = p->y - p->oy;
        sprite->invisible = (dx * dx + dy * dy) < 64;
    }
}

// ---------------------------------------------------------------- proyectil lineal
// arg0 desde (ANIM_ATTACKER/ANIM_TARGET), arg1 x, arg2 y,
// arg3 hasta (ANIM_ATTACKER/ANIM_TARGET), arg4 x, arg5 y,
// arg6 fotogramas del viaje, arg7 fotogramas de espera al llegar.
// Las x se invierten si ataca el rival. Coordenadas sobre el centro del dibujo.
static void OP_AnimLineal(struct Sprite *sprite)
{
    if (sprite->data[7] == 0)
    {
        s16 sentido = Sentido();
        u8 desde = gBattleAnimArgs[0] == ANIM_ATTACKER ? gBattleAnimAttacker : gBattleAnimTarget;
        u8 hasta = gBattleAnimArgs[3] == ANIM_ATTACKER ? gBattleAnimAttacker : gBattleAnimTarget;

        sprite->data[7] = 1;
        sprite->data[0] = GetBattlerSpriteCoord(desde, BATTLER_COORD_X_2) + gBattleAnimArgs[1] * sentido;
        sprite->data[1] = GetBattlerSpriteCoord(desde, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[2];
        sprite->data[2] = GetBattlerSpriteCoord(hasta, BATTLER_COORD_X_2) + gBattleAnimArgs[4] * sentido;
        sprite->data[3] = GetBattlerSpriteCoord(hasta, BATTLER_COORD_Y_PIC_OFFSET) + gBattleAnimArgs[5];
        sprite->data[4] = gBattleAnimArgs[6] > 0 ? gBattleAnimArgs[6] : 1;
        sprite->data[5] = gBattleAnimArgs[7];
        sprite->data[6] = 0;
        if (AtacanteEsRival())
            sprite->oam.matrixNum |= ST_OAM_HFLIP;
    }
    {
        s16 t = sprite->data[6];
        s16 n = sprite->data[4];

        if (t > n)
            t = n;
        sprite->x = Interp(sprite->data[0], sprite->data[2], t, n);
        sprite->y = Interp(sprite->data[1], sprite->data[3], t, n);
        if (++sprite->data[6] > n + sprite->data[5])
            DestroyAnimSprite(sprite);
    }
}
