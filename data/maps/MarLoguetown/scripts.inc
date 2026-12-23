MarLoguetown_MapScripts::
	.byte 0

@ Fase 7: al este, la entrada a la Grand Line. Hay que pasar antes por Loguetown.
MarLoguetown_EventScript_PasoCerrado::
	lockall
	msgbox MarLoguetown_Text_AntesLoguetown, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, MarLoguetown_Movement_Retroceder
	waitmovement 0
	releaseall
	end

MarLoguetown_EventScript_PasoGrandLine::
	lockall
	setvar VAR_OP_FASE7, 3
	msgbox MarLoguetown_Text_Tormenta, MSGBOX_DEFAULT
	releaseall
	end

MarLoguetown_Movement_Retroceder:
	walk_left
	walk_left
	step_end

MarLoguetown_Text_AntesLoguetown:
	.string "Una corriente muy fuerte empuja\n"
	.string "la balsa hacia atrás...\p"
	.string "LUFFY: ¡Antes quiero ver LOGUETOWN!\n"
	.string "¡Está justo ahí arriba!$"

MarLoguetown_Text_Tormenta:
	.string "El cielo se pone negro de golpe...\p"
	.string "NAMI: ¡Se acerca una tormenta muy\n"
	.string "fuerte! ¡Es el mejor momento!\p"
	.string "NAMI: El viento sopla hacia la\n"
	.string "GRAND LINE. ¡Sigamos la luz del faro!$"
