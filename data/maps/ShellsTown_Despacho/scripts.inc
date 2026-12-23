@ =====================================================================
@ Despacho del capitán MORGAN - Fase 2
@ VAR_OP_FASE2 = 6: HELMEPPO guarda las tres espadas de ZORO
@ =====================================================================

ShellsTown_Despacho_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, ShellsTown_Despacho_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, ShellsTown_Despacho_OnFrame
	.byte 0

ShellsTown_Despacho_OnTransition:
	setflag FLAG_OP_HIDE_DESPACHO
	call_if_eq VAR_OP_FASE2, 6, ShellsTown_Despacho_EventScript_Mostrar
	end

ShellsTown_Despacho_EventScript_Mostrar::
	clearflag FLAG_OP_HIDE_DESPACHO
	return

ShellsTown_Despacho_OnFrame:
	map_script_2 VAR_OP_FASE2, 6, ShellsTown_Despacho_EventScript_Espadas
	.2byte 0

ShellsTown_Despacho_EventScript_Espadas::
	lockall
	applymovement LOCALID_PLAYER, ShellsTown_Despacho_Movement_Entra
	waitmovement 0
	playse SE_PIN
	applymovement LOCALID_DESPACHO_HELMEPPO, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox ShellsTown_Despacho_Text_Helmeppo1, MSGBOX_DEFAULT
	msgbox ShellsTown_Despacho_Text_Rokkaku1, MSGBOX_DEFAULT
	closemessage
	playbgm MUS_ENCOUNTER_AQUA, FALSE
	op_combate SPECIES_OP_ROKKAKU, 8
	msgbox ShellsTown_Despacho_Text_Helmeppo2, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_DESPACHO_ROKKAKU, Common_Movement_WalkUp
	waitmovement 0
	applymovement LOCALID_DESPACHO_HELMEPPO, ShellsTown_Despacho_Movement_Helmeppo
	waitmovement 0
	op_combate SPECIES_OP_HELMEPPO, 9
	msgbox ShellsTown_Despacho_Text_Helmeppo3, MSGBOX_DEFAULT
	closemessage
	playfanfare MUS_OBTAIN_BADGE
	msgbox ShellsTown_Despacho_Text_Espadas, MSGBOX_DEFAULT
	waitfanfare
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_DESPACHO_HELMEPPO
	removeobject LOCALID_DESPACHO_ROKKAKU
	fadescreen FADE_FROM_BLACK
	fadedefaultbgm
	msgbox ShellsTown_Despacho_Text_Luffy, MSGBOX_DEFAULT
	closemessage
	setvar VAR_OP_FASE2, 7
	releaseall
	end

ShellsTown_Despacho_Movement_Entra:
	walk_down
	walk_down
	face_right
	step_end

ShellsTown_Despacho_Movement_Helmeppo:
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

ShellsTown_Despacho_EventScript_Mesa::
	msgbox ShellsTown_Despacho_Text_Mesa, MSGBOX_SIGN
	end

ShellsTown_Despacho_Text_Helmeppo1:
	.string "HELMEPPO: ¡¿Tú?! ¿Cómo has llegado\n"
	.string "hasta el despacho de mi padre?\p"
	.string "¡Vienes a por estas espadas! Son\n"
	.string "de ZORO... ¡y ahora son mías!$"

ShellsTown_Despacho_Text_Rokkaku1:
	.string "ROKKAKU: ¡Yo me encargo, señor\n"
	.string "HELMEPPO! ¡Atrás, pirata!$"

ShellsTown_Despacho_Text_Helmeppo2:
	.string "HELMEPPO: ¡¿ROKKAKU?! ¡Inútil!\n"
	.string "¡Apártate, lo haré yo!$"

ShellsTown_Despacho_Text_Helmeppo3:
	.string "HELMEPPO: ¡Vale, vale! ¡Quédatelas!\n"
	.string "¡No me pegues más! ¡¡PAPÁÁÁ!!$"

ShellsTown_Despacho_Text_Espadas:
	.string "¡LUFFY recupera las tres espadas\n"
	.string "de ZORO!$"

ShellsTown_Despacho_Text_Luffy:
	.string "LUFFY: ¡Pesan un montón!\n"
	.string "¿Cuál será la de ZORO?\p"
	.string "¡Da igual! ¡Al patio, deprisa!$"

ShellsTown_Despacho_Text_Mesa:
	.string "El despacho del capitán MORGAN.\p"
	.string "Encima de la mesa hay planos de\n"
	.string "una estatua gigante... ¡de él!$"
