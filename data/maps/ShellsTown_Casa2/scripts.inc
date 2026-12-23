ShellsTown_Casa2_MapScripts::
	.byte 0

ShellsTown_Casa2_EventScript_Hombre::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_Casa2_EventScript_HombreFin
	msgbox ShellsTown_Casa2_Text_Hombre, MSGBOX_DEFAULT
	release
	end

ShellsTown_Casa2_EventScript_HombreFin::
	msgbox ShellsTown_Casa2_Text_HombreFin, MSGBOX_DEFAULT
	release
	end

ShellsTown_Casa2_EventScript_Mujer::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_Casa2_EventScript_MujerFin
	msgbox ShellsTown_Casa2_Text_Mujer, MSGBOX_DEFAULT
	release
	end

ShellsTown_Casa2_EventScript_MujerFin::
	msgbox ShellsTown_Casa2_Text_MujerFin, MSGBOX_DEFAULT
	release
	end

ShellsTown_Casa2_Text_Hombre:
	.string "HOMBRE: Ayer el capitán MORGAN\n"
	.string "subió los impuestos otra vez.\p"
	.string "Dice que es para pagar su\n"
	.string "estatua. ¡Menuda vergüenza!$"

ShellsTown_Casa2_Text_HombreFin:
	.string "HOMBRE: ¡Hemos tirado la estatua\n"
	.string "de MORGAN al mar! ¡Plaf!$"

ShellsTown_Casa2_Text_Mujer:
	.string "MUJER: ¿Eres nuevo en el pueblo?\n"
	.string "No mires mal a los marines...\p"
	.string "Aquí cualquiera puede acabar\n"
	.string "atado en ese patio.$"

ShellsTown_Casa2_Text_MujerFin:
	.string "MUJER: ZORO no era un demonio...\n"
	.string "Era un buen chico, ¿verdad?$"
