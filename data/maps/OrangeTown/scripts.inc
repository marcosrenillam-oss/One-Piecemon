OrangeTown_MapScripts::
	.byte 0

@ Fase 3: al pisar el puerto por primera vez (VAR_OP_FASE3 = 1)
OrangeTown_EventScript_Llegada::
	lockall
	msgbox OrangeTown_Text_Llegada, MSGBOX_DEFAULT
	setvar VAR_OP_FASE3, 2
	releaseall
	end

OrangeTown_EventScript_Cartel::
	msgbox OrangeTown_Text_Cartel, MSGBOX_SIGN
	end

OrangeTown_EventScript_CartelTienda::
	msgbox OrangeTown_Text_CartelTienda, MSGBOX_SIGN
	end

OrangeTown_EventScript_CartelEscombros::
	msgbox OrangeTown_Text_CartelEscombros, MSGBOX_SIGN
	end

OrangeTown_EventScript_CasaCerrada::
	msgbox OrangeTown_Text_CasaCerrada, MSGBOX_SIGN
	end

OrangeTown_Text_Llegada:
	.string "...\p"
	.string "No se oye a nadie. Las calles están\n"
	.string "vacías y las ventanas, cerradas.\p"
	.string "LUFFY: ¡Qué raro! ¿Dónde se ha\n"
	.string "metido todo el mundo?\p"
	.string "ZORO: Huele a pólvora...\n"
	.string "Aquí ha pasado algo.$"

OrangeTown_Text_Cartel:
	.string "ORANGE TOWN\n"
	.string "El pueblo que levantaron 40 años\l"
	.string "de trabajo.$"

OrangeTown_Text_CartelTienda:
	.string "PET FOOD - Comida para mascotas\p"
	.string "Debajo, escrito a mano: “Volvemos\n"
	.string "enseguida”. El papel está amarillo.$"

OrangeTown_Text_CartelEscombros:
	.string "Aquí había una calle entera de casas.\p"
	.string "Ahora solo quedan tablones, tejas\n"
	.string "rotas y un agujero enorme...$"

OrangeTown_Text_CasaCerrada:
	.string "La puerta está atrancada por dentro.\n"
	.string "Aquí no hay nadie.$"
