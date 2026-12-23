ShellsTown_Casa3_MapScripts::
	.byte 0

ShellsTown_Casa3_EventScript_Marine::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_Casa3_EventScript_MarineFin
	msgbox ShellsTown_Casa3_Text_Marine, MSGBOX_DEFAULT
	release
	end

ShellsTown_Casa3_EventScript_MarineFin::
	msgbox ShellsTown_Casa3_Text_MarineFin, MSGBOX_DEFAULT
	release
	end

ShellsTown_Casa3_EventScript_Madre::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_Casa3_EventScript_MadreFin
	msgbox ShellsTown_Casa3_Text_Madre, MSGBOX_DEFAULT
	release
	end

ShellsTown_Casa3_EventScript_MadreFin::
	msgbox ShellsTown_Casa3_Text_MadreFin, MSGBOX_DEFAULT
	release
	end

ShellsTown_Casa3_Text_Marine:
	.string "MARINE: Estoy de permiso... pero\n"
	.string "no digas que me has visto.\p"
	.string "Si el capitán se entera de que\n"
	.string "visito a mi madre, me castiga.$"

ShellsTown_Casa3_Text_MarineFin:
	.string "MARINE: ¡RIPPER dice que ahora\n"
	.string "podemos visitar a la familia!$"

ShellsTown_Casa3_Text_Madre:
	.string "MADRE: Mi hijo es marine. Antes\n"
	.string "estaba orgulloso de serlo...\p"
	.string "Ojalá llegue alguien que nos\n"
	.string "libre de ese capitán.$"

ShellsTown_Casa3_Text_MadreFin:
	.string "MADRE: Mi hijo vuelve a llevar\n"
	.string "el uniforme con orgullo.$"
