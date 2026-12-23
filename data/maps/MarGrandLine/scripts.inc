MarGrandLine_MapScripts::
	.byte 0

@ Fase 7: en plena tormenta, el juramento del barril (VAR_OP_FASE7 = 3)
MarGrandLine_EventScript_Barril::
	lockall
	msgbox MarGrandLine_Text_Barril, MSGBOX_DEFAULT
	setvar VAR_OP_FASE7, 4
	releaseall
	end

@ El canal de la Reverse Mountain: aquí se acaba el East Blue (de momento)
MarGrandLine_EventScript_Fin::
	lockall
	msgbox MarGrandLine_Text_Fin, MSGBOX_DEFAULT
	setvar VAR_OP_FASE7, 5
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, MarGrandLine_Movement_Retroceder
	waitmovement 0
	releaseall
	end

MarGrandLine_EventScript_FinOtra::
	lockall
	msgbox MarGrandLine_Text_FinOtra, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, MarGrandLine_Movement_Retroceder
	waitmovement 0
	releaseall
	end

MarGrandLine_Movement_Retroceder:
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

MarGrandLine_Text_Barril:
	.string "LUFFY: ¡Mirad! ¡La luz del faro señala\n"
	.string "la entrada a la GRAND LINE!\p"
	.string "Ponen un barril en la cubierta.\p"
	.string "LUFFY: ¡Yo voy a ser el\n"
	.string "REY DE LOS PIRATAS!\p"
	.string "ZORO: Yo, el mejor espadachín\n"
	.string "del mundo.\p"
	.string "SANJI: Yo encontraré el ALL BLUE.\p"
	.string "NAMI: Yo dibujaré un mapa del mundo\n"
	.string "entero.\p"
	.string "USOPP: ¡Y-yo seré un valiente\n"
	.string "guerrero del mar!\p"
	.string "¡¡¡RUMBO A LA GRAND LINE!!!\p"
	.string "¡CRAC! El barril salta en pedazos.$"

MarGrandLine_Text_Fin:
	.string "Delante se alza la RED LINE, la\n"
	.string "muralla que da la vuelta al mundo.\p"
	.string "¡El mar sube por la montaña!\n"
	.string "Es la REVERSE MOUNTAIN.\p"
	.string "Al otro lado empieza la GRAND LINE.\p"
	.string "- FIN DEL EAST BLUE -\p"
	.string "La aventura continuará...$"

MarGrandLine_Text_FinOtra:
	.string "La corriente de la REVERSE MOUNTAIN\n"
	.string "es demasiado fuerte.\p"
	.string "La GRAND LINE tendrá que esperar...\n"
	.string "(continuará)$"
