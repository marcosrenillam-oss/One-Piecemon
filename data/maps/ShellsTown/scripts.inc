ShellsTown_MapScripts::
	.byte 0

ShellsTown_EventScript_Cartel::
	msgbox ShellsTown_Text_Cartel, MSGBOX_SIGN
	end

ShellsTown_EventScript_CartelRestaurante::
	msgbox ShellsTown_Text_CartelRestaurante, MSGBOX_SIGN
	end

ShellsTown_EventScript_Cuartel::
	msgbox ShellsTown_Text_Cuartel, MSGBOX_SIGN
	end

ShellsTown_EventScript_CasaCerrada::
	msgbox ShellsTown_Text_CasaCerrada, MSGBOX_SIGN
	end

ShellsTown_EventScript_Patio::
	msgbox ShellsTown_Text_Patio, MSGBOX_SIGN
	end

ShellsTown_Text_Cartel:
	.string "SHELLS TOWN\n"
	.string "Sede de la 153.ª base de la MARINA.\p"
	.string "Por orden del capitán MORGAN:\n"
	.string "¡quien desobedezca será ejecutado!$"

ShellsTown_Text_CartelRestaurante:
	.string "Restaurante FOOD FOOD\n"
	.string "¡Comida casera para todo el puerto!$"

ShellsTown_Text_Cuartel:
	.string "Cuartel de la MARINA.\n"
	.string "La puerta está cerrada con llave.$"

ShellsTown_Text_CasaCerrada:
	.string "Las ventanas están cerradas.\n"
	.string "Nadie quiere líos con la MARINA...$"

ShellsTown_Text_Patio:
	.string "Por encima del muro se ve un\n"
	.string "patio de tierra...\p"
	.string "En medio hay un poste de madera\n"
	.string "clavado en el suelo.$"
