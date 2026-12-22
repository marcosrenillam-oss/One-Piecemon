#ifndef GUARD_OP_BATTLE_ANIMS_H
#define GUARD_OP_BATTLE_ANIMS_H

// ONE PIECE: piezas de las animaciones de ataque propias (src/op_battle_anims.c)
#define OP_PIEZA(n) \
    extern const u32 gBattleAnimSpriteGfx_OP_##n[]; \
    extern const u16 gBattleAnimSpritePal_OP_##n[];

OP_PIEZA(Puno)
OP_PIEZA(Goma)
OP_PIEZA(Pie)
OP_PIEZA(Cabeza)
OP_PIEZA(Palma)
OP_PIEZA(Anillo)
OP_PIEZA(Mandibula)
OP_PIEZA(Bala)
OP_PIEZA(Fusil)
OP_PIEZA(Navaja)
OP_PIEZA(Saco)
OP_PIEZA(Insignia)
OP_PIEZA(Botella)
OP_PIEZA(Periodico)

#undef OP_PIEZA

#endif // GUARD_OP_BATTLE_ANIMS_H
