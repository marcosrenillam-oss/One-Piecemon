Loguetown_MapScripts::
	.byte 0

@ Fase 7: al subir al malecón por primera vez (VAR_OP_FASE7 = 1)
Loguetown_EventScript_Llegada::
	lockall
	msgbox Loguetown_Text_Llegada, MSGBOX_DEFAULT
	setvar VAR_OP_FASE7, 2
	releaseall
	end

Loguetown_EventScript_Patibulo::
	msgbox Loguetown_Text_Patibulo, MSGBOX_SIGN
	end

Loguetown_EventScript_Cartel::
	msgbox Loguetown_Text_Cartel, MSGBOX_SIGN
	end

Loguetown_EventScript_CasaCerrada::
	msgbox Loguetown_Text_CasaCerrada, MSGBOX_SIGN
	end

Loguetown_Text_Llegada:
	.string "LUFFY: ¡LOGUETOWN! ¡La ciudad donde\n"
	.string "nació y murió GOLD ROGER!\p"
	.string "ZORO: Dicen que aquí venden buenas\n"
	.string "espadas...\p"
	.string "NAMI: Y la Marina tiene una base.\n"
	.string "No arméis jaleo, ¿eh?$"

Loguetown_Text_Patibulo:
	.string "El patíbulo donde ejecutaron a\n"
	.string "GOLD ROGER, el REY DE LOS PIRATAS.\p"
	.string "“¿Mi tesoro? Si lo queréis, os lo\n"
	.string "doy. ¡Buscadlo!\p"
	.string "¡Lo dejé todo en ese lugar!”$"

Loguetown_Text_Cartel:
	.string "LOGUETOWN\n"
	.string "La ciudad del principio y del fin.$"

Loguetown_Text_CasaCerrada:
	.string "La puerta está cerrada.$"
