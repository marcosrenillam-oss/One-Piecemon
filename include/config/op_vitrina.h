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
// Con 1 (y OP_VITRINA a 1) la vitrina es de LUCKY ROUX, 2 BENN BECKMAN, 3 YASOPP, 4 BONK PUNCH
// 5 MONSTER, 6 SEÑOR DE LA COSTA y 7 HIGUMA: sus formas y sus 21 técnicas (empiezan a media vida para que se vean las curas), y al final suben del
// Nv. 49 al 50 y cambian de forma. Con OP_VITRINA_PASEO pasean ellos.
#define OP_VITRINA_TRIPULACION 0
// Con 1 no salen enemigos salvajes al andar ni al navegar: solo para grabar los vídeos de
// los mapas sin que una gaviota corte el paseo. En el juego normal tiene que estar a 0.
#define OP_GRABAR_SIN_SALVAJES 0
// la vitrina la protagoniza un NPC (anda con su andar de NPC, sin las zapatillas de Brendan)
#define OP_VITRINA_NPC (OP_VITRINA_SHANKS || OP_VITRINA_TRIPULACION)

#endif // GUARD_CONFIG_OP_VITRINA_H
