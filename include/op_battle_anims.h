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
// efectos de las técnicas de Luffy (dibujos del usuario)
OP_PIEZA(Fuego)
OP_PIEZA(Estrella)
OP_PIEZA(Humo)
OP_PIEZA(Torbellino)
OP_PIEZA(Rocas)
OP_PIEZA(Estela)
OP_PIEZA(Aura)
OP_PIEZA(Haki)
OP_PIEZA(Nube)
OP_PIEZA(Gigante)
// efectos de las técnicas de Shanks (dibujos del usuario)
OP_PIEZA(ShCorte)
OP_PIEZA(ShCorteRojo)
OP_PIEZA(ShConquistador)
OP_PIEZA(ShPulso)
OP_PIEZA(ShAura)
OP_PIEZA(ShRayo)
OP_PIEZA(ShChoque)
OP_PIEZA(ShRafaga)
OP_PIEZA(ShOnda)
OP_PIEZA(ShVelocidad)
OP_PIEZA(ShDestello)
OP_PIEZA(ShBarco)

#undef OP_PIEZA

#endif // GUARD_OP_BATTLE_ANIMS_H
