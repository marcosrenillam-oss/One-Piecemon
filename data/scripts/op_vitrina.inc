@ ONE PIECE: vitrina de pruebas (include/config/op_vitrina.h). Solo se usa con OP_VITRINA a 1.
#if OP_VITRINA
OP_Vitrina_EventScript::
	lockall
	special OP_SetPlayerMale
	setflag FLAG_SYS_POKEMON_GET
	setvar VAR_0x8004, OP_VITRINA_DESDE
#if OP_VITRINA_PASEO
OP_Vitrina_Paseo:
	special OP_VitrinaEquipo
	delay 40
	special OP_VitrinaRefrescarJugador
	delay 30
	applymovement OBJ_EVENT_ID_PLAYER, OP_Vitrina_Movimiento_Andar
	waitmovement 0
	delay 20
#if OP_VITRINA_NPC
	applymovement OBJ_EVENT_ID_PLAYER, OP_Vitrina_Movimiento_Rapido
#else
	applymovement OBJ_EVENT_ID_PLAYER, OP_Vitrina_Movimiento_Correr
#endif
	waitmovement 0
	delay 30
	addvar VAR_0x8004, 1
#if OP_VITRINA_NPC
	goto_if_lt VAR_0x8004, 3, OP_Vitrina_Paseo_SaltaShanks
#endif
	goto_if_eq VAR_0x8004, 1, OP_Vitrina_Paseo_Salta
	goto_if_lt VAR_0x8004, 6, OP_Vitrina_Paseo
	setvar VAR_OP_PROLOGO, 1
	releaseall
	end
OP_Vitrina_Paseo_Salta:
	setvar VAR_0x8004, 2
	goto OP_Vitrina_Paseo
OP_Vitrina_Paseo_SaltaShanks:
	setvar VAR_0x8004, 3
	goto OP_Vitrina_Paseo

@ SHANKS (y LUCKY y BENN) no usan las zapatillas de Brendan: anda deprisa con su andar de NPC
OP_Vitrina_Movimiento_Rapido:
	walk_fast_down
	walk_fast_down
	walk_fast_down
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_left
	walk_fast_left
	walk_fast_left
	face_down
	step_end

OP_Vitrina_Movimiento_Andar:
	walk_down
	walk_down
	walk_down
	walk_right
	walk_right
	walk_right
	walk_up
	walk_up
	walk_up
	walk_left
	walk_left
	walk_left
	face_down
	step_end

OP_Vitrina_Movimiento_Correr:
	player_run_down
	player_run_down
	player_run_down
	player_run_right
	player_run_right
	player_run_right
	player_run_up
	player_run_up
	player_run_up
	player_run_left
	player_run_left
	player_run_left
	face_down
	step_end
#endif
OP_Vitrina_Ronda:
	special OP_VitrinaEquipo
	setwildbattle SPECIES_OP_SENOR_COSTA, 50
	special OP_VitrinaRival
	dowildbattle
	addvar VAR_0x8004, 1
	goto_if_lt VAR_0x8004, 6, OP_Vitrina_Ronda
	special OP_VitrinaEquipo
	setwildbattle SPECIES_OP_MARINE, 3
	dowildbattle
	setvar VAR_OP_PROLOGO, 1
	releaseall
	end
#endif
