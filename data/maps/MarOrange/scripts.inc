MarOrange_MapScripts::
	.byte 0

@ Fase 4: al sur está el tramo de Syrup. Hasta llegar a Orange Town, la corriente devuelve
@ la balsa al norte. (Cuando esté la historia de Orange Town, el paso se abrirá al acabarla.)
MarOrange_EventScript_PasoSyrup::
	lockall
	goto_if_ge VAR_OP_FASE3, 2, MarOrange_EventScript_PasoSyrupAbierto
	msgbox MarOrange_Text_CorrienteFuerte, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, MarOrange_Movement_Retroceder
	waitmovement 0
	releaseall
	end

MarOrange_EventScript_PasoSyrupAbierto::
	setvar VAR_OP_FASE4, 1
	msgbox MarOrange_Text_RumboSyrup, MSGBOX_DEFAULT
	releaseall
	end

MarOrange_Movement_Retroceder:
	walk_up
	walk_up
	step_end

MarOrange_Text_CorrienteFuerte:
	.string "Una corriente muy fuerte empuja\n"
	.string "la balsa hacia atrás...\p"
	.string "LUFFY: ¡Antes quiero ver ese pueblo\n"
	.string "de ahí arriba!$"

MarOrange_Text_RumboSyrup:
	.string "NAMI: Si seguimos al sur llegaremos\n"
	.string "a las ISLAS GECKO.\p"
	.string "NAMI: Allí está VILLA SYRUP. Quizá\n"
	.string "encontremos un barco de verdad.\p"
	.string "LUFFY: ¡Y carne! ¡Rumbo al sur!$"
