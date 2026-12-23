MarSyrup_MapScripts::
	.byte 0

@ Fase 5: al este está el mar del Baratie. Se abre al llegar a Villa Syrup.
MarSyrup_EventScript_PasoBaratie::
	lockall
	goto_if_ge VAR_OP_FASE4, 2, MarSyrup_EventScript_PasoBaratieAbierto
	msgbox MarSyrup_Text_CorrienteFuerte, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, MarSyrup_Movement_Retroceder
	waitmovement 0
	releaseall
	end

MarSyrup_EventScript_PasoBaratieAbierto::
	setvar VAR_OP_FASE5, 1
	msgbox MarSyrup_Text_RumboBaratie, MSGBOX_DEFAULT
	releaseall
	end

MarSyrup_Movement_Retroceder:
	walk_left
	walk_left
	step_end

MarSyrup_Text_CorrienteFuerte:
	.string "Una corriente muy fuerte empuja\n"
	.string "la balsa hacia atrás...\p"
	.string "LUFFY: ¡Antes quiero ver esa isla\n"
	.string "de ahí!$"

MarSyrup_Text_RumboBaratie:
	.string "ZORO: ¿Y ahora adónde?\p"
	.string "LUFFY: ¡Necesitamos un cocinero!\n"
	.string "¡Un pirata necesita un cocinero!\p"
	.string "NAMI: Al este hay un restaurante\n"
	.string "en medio del mar: el BARATIE.$"
