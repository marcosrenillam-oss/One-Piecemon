VillaSyrup_MapScripts::
	.byte 0

@ Fase 4: al pisar la playa por primera vez (VAR_OP_FASE4 = 1)
VillaSyrup_EventScript_Llegada::
	lockall
	msgbox VillaSyrup_Text_Llegada, MSGBOX_DEFAULT
	setvar VAR_OP_FASE4, 2
	releaseall
	end

VillaSyrup_EventScript_Cartel::
	msgbox VillaSyrup_Text_Cartel, MSGBOX_SIGN
	end

VillaSyrup_EventScript_Cuesta::
	msgbox VillaSyrup_Text_Cuesta, MSGBOX_SIGN
	end

VillaSyrup_EventScript_CartelUsopp::
	msgbox VillaSyrup_Text_CartelUsopp, MSGBOX_SIGN
	end

VillaSyrup_EventScript_Costa::
	msgbox VillaSyrup_Text_Costa, MSGBOX_SIGN
	end

VillaSyrup_EventScript_Verja::
	msgbox VillaSyrup_Text_Verja, MSGBOX_SIGN
	end

VillaSyrup_EventScript_CasaCerrada::
	msgbox VillaSyrup_Text_CasaCerrada, MSGBOX_SIGN
	end

VillaSyrup_Text_Llegada:
	.string "LUFFY: ¡Tierra! ¡Una isla!\p"
	.string "ZORO: Una isla tranquila, con un\n"
	.string "pueblo ahí arriba.\p"
	.string "LUFFY: ¡A lo mejor tienen un barco!\n"
	.string "¡Y carne! ¡Vamos!$"

VillaSyrup_Text_Cartel:
	.string "VILLA SYRUP\n"
	.string "Islas Gecko$"

VillaSyrup_Text_Cuesta:
	.string "LA CUESTA\p"
	.string "El único camino entre la costa y el\n"
	.string "pueblo. Es estrecho y empinado.$"

VillaSyrup_Text_CartelUsopp:
	.string "Alguien ha escrito con tiza:\p"
	.string "“¡LOS PIRATAS DE USOPP!\n"
	.string "Capitán: el gran USOPP.”$"

VillaSyrup_Text_Costa:
	.string "Costa de VILLA SYRUP.\p"
	.string "Desde aquí, LA CUESTA sube hasta\n"
	.string "el pueblo.$"

VillaSyrup_Text_Verja:
	.string "Una verja de hierro muy elegante.\p"
	.string "Aquí vive la señorita KAYA, la hija de\n"
	.string "la familia más rica del pueblo.$"

VillaSyrup_Text_CasaCerrada:
	.string "La puerta está cerrada.\n"
	.string "No contesta nadie.$"
