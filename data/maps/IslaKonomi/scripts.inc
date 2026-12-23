IslaKonomi_MapScripts::
	.byte 0

@ Fase 6: al pisar la playa por primera vez (VAR_OP_FASE6 = 1)
IslaKonomi_EventScript_Llegada::
	lockall
	msgbox IslaKonomi_Text_Llegada, MSGBOX_DEFAULT
	setvar VAR_OP_FASE6, 2
	releaseall
	end

IslaKonomi_EventScript_Cartel::
	msgbox IslaKonomi_Text_Cartel, MSGBOX_SIGN
	end

IslaKonomi_EventScript_Mandarinar::
	msgbox IslaKonomi_Text_Mandarinar, MSGBOX_SIGN
	end

IslaKonomi_EventScript_Tumba::
	msgbox IslaKonomi_Text_Tumba, MSGBOX_SIGN
	end

IslaKonomi_EventScript_ArlongPark::
	msgbox IslaKonomi_Text_ArlongPark, MSGBOX_SIGN
	end

IslaKonomi_EventScript_Aviso::
	msgbox IslaKonomi_Text_Aviso, MSGBOX_SIGN
	end

IslaKonomi_EventScript_CasaCerrada::
	msgbox IslaKonomi_Text_CasaCerrada, MSGBOX_SIGN
	end

IslaKonomi_Text_Llegada:
	.string "LUFFY: ¡Esta es la isla de NAMI!\p"
	.string "ZORO: Está todo muy callado...\n"
	.string "La gente no se atreve ni a hablar.\p"
	.string "USOPP: D-dicen que aquí los gyojin\n"
	.string "cobran por vivir... ¡Por respirar!$"

IslaKonomi_Text_Cartel:
	.string "PUEBLO COCOYASHI\n"
	.string "Isla Konomi$"

IslaKonomi_Text_Mandarinar:
	.string "El mandarinar de BELLEMERE.\p"
	.string "Aquí viven NAMI y su hermana\n"
	.string "NOJIKO.$"

IslaKonomi_Text_Tumba:
	.string "Una tumba mirando al mar.\p"
	.string "“BELLEMERE”\p"
	.string "Alguien ha dejado mandarinas y\n"
	.string "flores frescas.$"

IslaKonomi_Text_ArlongPark:
	.string "ARLONG PARK\p"
	.string "Territorio de los Piratas de Arlong.\n"
	.string "Prohibida la entrada a los humanos.$"

IslaKonomi_Text_Aviso:
	.string "“Impuesto de ARLONG: 100.000 berries\n"
	.string "por adulto y 50.000 por niño.\p"
	.string "Quien no pague... desaparecerá.”$"

IslaKonomi_Text_CasaCerrada:
	.string "La puerta está cerrada.\n"
	.string "Desde dentro, alguien susurra:\l"
	.string "“¡Vete, o los gyojin nos verán!”$"
