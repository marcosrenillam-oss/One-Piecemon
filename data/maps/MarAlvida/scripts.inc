MarAlvida_MapScripts::
	.byte 0

@ Fase 3: al este está el tramo de Orange Town. Antes de terminar en Shells Town, una
@ corriente muy fuerte devuelve la balsa al oeste.
MarAlvida_EventScript_PasoOrange::
	lockall
	goto_if_ge VAR_OP_FASE2, 9, MarAlvida_EventScript_PasoOrangeAbierto
	msgbox MarAlvida_Text_CorrienteFuerte, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, MarAlvida_Movement_Retroceder
	waitmovement 0
	releaseall
	end

MarAlvida_EventScript_PasoOrangeAbierto::
	setvar VAR_OP_FASE3, 1
	msgbox MarAlvida_Text_RumboOrange, MSGBOX_DEFAULT
	releaseall
	end

MarAlvida_Movement_Retroceder:
	walk_left
	walk_left
	step_end

MarAlvida_Text_CorrienteFuerte:
	.string "Una corriente muy fuerte empuja\n"
	.string "la balsa hacia atrás...\p"
	.string "LUFFY: ¡Primero tengo que buscar a\n"
	.string "mi primer nakama en SHELLS TOWN!$"

MarAlvida_Text_RumboOrange:
	.string "LUFFY: ¡Rumbo al este, ZORO!\p"
	.string "ZORO: ¿Y adónde vamos?\p"
	.string "LUFFY: ¡Ni idea! ¡Shishishi!$"
