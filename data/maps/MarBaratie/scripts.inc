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
