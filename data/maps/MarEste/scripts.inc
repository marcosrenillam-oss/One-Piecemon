MarEste_MapScripts::
	.byte 0

@ La corriente del East Blue no deja pasar todavía (se abrirá en la Fase 2)
MarEste_EventScript_CorrienteFuerte::
	lockall
	setvar VAR_TEMP_1, 1
	msgbox MarEste_Text_CorrienteFuerte, MSGBOX_DEFAULT
	closemessage
	releaseall
	end

MarEste_Text_CorrienteFuerte:
	.string "¡La corriente del EAST BLUE empuja\n"
	.string "la balsa hacia atrás!\p"
	.string "LUFFY: ¡Uf! Con esta balsa no paso...\n"
	.string "Primero, ¡a buscar tripulación!$"
