ShellsTown_Casa1_MapScripts::
	.byte 0

ShellsTown_Casa1_EventScript_Abuela::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_Casa1_EventScript_AbuelaFin
	msgbox ShellsTown_Casa1_Text_Abuela, MSGBOX_DEFAULT
	release
	end

ShellsTown_Casa1_EventScript_AbuelaFin::
	msgbox ShellsTown_Casa1_Text_AbuelaFin, MSGBOX_DEFAULT
	release
	end

ShellsTown_Casa1_EventScript_Nina::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_Casa1_EventScript_NinaFin
	msgbox ShellsTown_Casa1_Text_Nina, MSGBOX_DEFAULT
	release
	end

ShellsTown_Casa1_EventScript_NinaFin::
	msgbox ShellsTown_Casa1_Text_NinaFin, MSGBOX_DEFAULT
	release
	end

ShellsTown_Casa1_Text_Abuela:
	.string "ABUELA: Coso para el pueblo desde\n"
	.string "hace cincuenta años.\p"
	.string "Antes los marines nos protegían.\n"
	.string "Ahora nos dan miedo...$"

ShellsTown_Casa1_Text_AbuelaFin:
	.string "ABUELA: ¡Qué alegría! Por fin los\n"
	.string "marines vuelven a sonreír.$"

ShellsTown_Casa1_Text_Nina:
	.string "NIÑA: ¡Shhh! Mamá dice que no\n"
	.string "salgamos a jugar al patio.\p"
	.string "Si nos ve HELMEPPO, se chiva\n"
	.string "al capitán MORGAN.$"

ShellsTown_Casa1_Text_NinaFin:
	.string "NIÑA: ¡Ya podemos jugar fuera!\n"
	.string "¡Viva el sombrero de paja!$"
