MarBaratie_MapScripts::
	.byte 0

@ Fase 5: al subir por la pasarela por primera vez (VAR_OP_FASE5 = 1)
MarBaratie_EventScript_Llegada::
	lockall
	msgbox MarBaratie_Text_Llegada, MSGBOX_DEFAULT
	setvar VAR_OP_FASE5, 2
	releaseall
	end

MarBaratie_EventScript_Carta::
	msgbox MarBaratie_Text_Carta, MSGBOX_SIGN
	end

MarBaratie_Text_Llegada:
	.string "LUFFY: ¡Un barco con forma de pez!\n"
	.string "¡Y huele de maravilla!\p"
	.string "NAMI: El restaurante flotante BARATIE.\n"
	.string "Aquí comen piratas y marines.\p"
	.string "ZORO: Pues a ver si hay sitio para\n"
	.string "uno más en la tripulación...$"

MarBaratie_Text_Carta:
	.string "RESTAURANTE FLOTANTE BARATIE\p"
	.string "Chef: ZEFF “Pata Roja”.\n"
	.string "Aquí se da de comer a quien tenga\l"
	.string "hambre. Sin excepciones.$"

@ Fase 6: al este, el mar de Arlong. Se abre al llegar al Baratie.
MarBaratie_EventScript_PasoArlong::
	lockall
	goto_if_ge VAR_OP_FASE5, 2, MarBaratie_EventScript_PasoArlongAbierto
	msgbox MarBaratie_Text_CorrienteFuerte, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, MarBaratie_Movement_Retroceder
	waitmovement 0
	releaseall
	end

MarBaratie_EventScript_PasoArlongAbierto::
	setvar VAR_OP_FASE6, 1
	msgbox MarBaratie_Text_RumboArlong, MSGBOX_DEFAULT
	releaseall
	end

MarBaratie_Movement_Retroceder:
	walk_left
	walk_left
	step_end

MarBaratie_Text_CorrienteFuerte:
	.string "Una corriente muy fuerte empuja\n"
	.string "la balsa hacia atrás...\p"
	.string "LUFFY: ¡Primero, a comer a ese\n"
	.string "restaurante!$"

MarBaratie_Text_RumboArlong:
	.string "USOPP: NAMI se ha ido sola hacia\n"
	.string "el este... ¡con el barco!\p"
	.string "ZORO: Dicen que allí manda un pirata\n"
	.string "gyojin: ARLONG.\p"
	.string "LUFFY: ¡Pues vamos a por NAMI!$"
