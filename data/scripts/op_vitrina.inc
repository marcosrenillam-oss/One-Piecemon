@ ONE PIECE: vitrina de pruebas (include/config/op_vitrina.h). Solo se usa con OP_VITRINA a 1.
#if OP_VITRINA
OP_Vitrina_EventScript::
	lockall
	special OP_SetPlayerMale
	setflag FLAG_SYS_POKEMON_GET
	setvar VAR_0x8004, OP_VITRINA_DESDE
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
