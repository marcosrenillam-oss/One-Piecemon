#ifndef GUARD_CONFIG_OP_VITRINA_H
#define GUARD_CONFIG_OP_VITRINA_H

// ONE PIECE: vitrina de pruebas. Con 1, al empezar partida no hay prólogo: salen las
// 5 formas de LUFFY una tras otra contra el Señor de la Costa y usan sus 21 técnicas,
// y al final un LUFFY de Nv. 44 sube al 45 y despierta el Gear Second.
// Solo para grabar vídeos de prueba (op_tools/recorder/scripts/gen_vitrina.py).
// En el juego normal tiene que estar a 0.
#define OP_VITRINA 0
// Primera ronda de la vitrina: 0 empieza por la forma base; 2 va directo a las Gears.
#define OP_VITRINA_DESDE 0
// Con 1 (y OP_VITRINA a 1) no hay combates: LUFFY pasea por el bar con cada forma, andando
// y corriendo, para ver cómo se mueve en el mapa.
#define OP_VITRINA_PASEO 0
// Con 1 (y OP_VITRINA a 1) la vitrina es de SHANKS: sus 4 formas y sus 21 técnicas, y al
// final un SHANKS de Nv. 49 sube al 50 y despierta el Haki. Con OP_VITRINA_PASEO pasea él.
#define OP_VITRINA_SHANKS 0

#endif // GUARD_CONFIG_OP_VITRINA_H
