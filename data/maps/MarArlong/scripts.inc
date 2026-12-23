MarArlong_MapScripts::
	.byte 0

@ Fase 7: al este, el mar de Loguetown. Se abre al llegar a la Isla Konomi.
MarArlong_EventScript_PasoLoguetown::
	lockall
	goto_if_ge VAR_OP_FASE6, 2, MarArlong_EventScript_PasoLoguetownAbierto
	msgbox MarArlong_Text_CorrienteFuerte, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, MarArlong_Movement_Retroceder
	waitmovement 0
	releaseall
	end

MarArlong_EventScript_PasoLoguetownAbierto::
	setvar VAR_OP_FASE7, 1
	msgbox MarArlong_Text_RumboLoguetown, MSGBOX_DEFAULT
	releaseall
	end

MarArlong_Movement_Retroceder:
	walk_left
	walk_left
	step_end

MarArlong_Text_CorrienteFuerte:
	.string "Una corriente muy fuerte empuja\n"
	.string "la balsa hacia atrás...\p"
	.string "LUFFY: ¡No nos vamos sin NAMI!$"

MarArlong_Text_RumboLoguetown:
	.string "NAMI: Antes de la GRAND LINE hay una\n"
	.string "última ciudad: LOGUETOWN.\p"
	.string "NAMI: Allí nació y allí ejecutaron\n"
	.string "a GOLD ROGER, el Rey de los Piratas.\p"
	.string "LUFFY: ¡Quiero ver dónde murió!\n"
	.string "¡Rumbo a LOGUETOWN!$"
