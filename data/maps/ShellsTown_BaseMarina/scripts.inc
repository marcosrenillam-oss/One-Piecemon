@ =====================================================================
@ Base de la MARINA (vestíbulo) - Fase 2
@ VAR_OP_FASE2 = 5: dos marines cierran el paso a la escalera
@ =====================================================================

ShellsTown_BaseMarina_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, ShellsTown_BaseMarina_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, ShellsTown_BaseMarina_OnFrame
	.byte 0

ShellsTown_BaseMarina_OnTransition:
	setflag FLAG_OP_HIDE_BASE_GUARDIAS
	call_if_eq VAR_OP_FASE2, 5, ShellsTown_BaseMarina_EventScript_MostrarGuardias
	call_if_ge VAR_OP_FASE2, 8, ShellsTown_BaseMarina_EventScript_MostrarGuardias
	end

ShellsTown_BaseMarina_EventScript_MostrarGuardias::
	clearflag FLAG_OP_HIDE_BASE_GUARDIAS
	return

ShellsTown_BaseMarina_OnFrame:
	map_script_2 VAR_OP_FASE2, 5, ShellsTown_BaseMarina_EventScript_Guardias
	.2byte 0

ShellsTown_BaseMarina_EventScript_Guardias::
	lockall
	playse SE_PIN
	applymovement LOCALID_BASE_MARINE_B, Common_Movement_ExclamationMark
	applymovement LOCALID_BASE_MARINE_C, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox ShellsTown_BaseMarina_Text_Alarma, MSGBOX_DEFAULT
	closemessage
	playbgm MUS_ENCOUNTER_AQUA, FALSE
	applymovement LOCALID_BASE_MARINE_B, ShellsTown_BaseMarina_Movement_MarineB
	applymovement LOCALID_BASE_MARINE_C, ShellsTown_BaseMarina_Movement_MarineC
	waitmovement LOCALID_BASE_MARINE_C
	waitmovement LOCALID_BASE_MARINE_B
	msgbox ShellsTown_BaseMarina_Text_MarineB, MSGBOX_DEFAULT
	closemessage
	op_combate SPECIES_OP_MARINE_B, 7
	msgbox ShellsTown_BaseMarina_Text_MarineC, MSGBOX_DEFAULT
	closemessage
	op_combate SPECIES_OP_MARINE_C, 8
	msgbox ShellsTown_BaseMarina_Text_Retirada, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_BASE_MARINE_B, ShellsTown_BaseMarina_Movement_Huye
	applymovement LOCALID_BASE_MARINE_C, ShellsTown_BaseMarina_Movement_Huye
	waitmovement LOCALID_BASE_MARINE_B
	removeobject LOCALID_BASE_MARINE_B
	removeobject LOCALID_BASE_MARINE_C
	fadedefaultbgm
	msgbox ShellsTown_BaseMarina_Text_Luffy, MSGBOX_DEFAULT
	closemessage
	setvar VAR_OP_FASE2, 6
	releaseall
	end

ShellsTown_BaseMarina_Movement_MarineB:
	walk_down
	walk_down
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	face_down
	step_end

ShellsTown_BaseMarina_Movement_MarineC:
	walk_down
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	face_down
	step_end

ShellsTown_BaseMarina_Movement_Huye:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	set_invisible
	step_end

ShellsTown_BaseMarina_EventScript_MarineB::
	msgbox ShellsTown_BaseMarina_Text_FiestaB, MSGBOX_NPC
	end

ShellsTown_BaseMarina_EventScript_MarineC::
	msgbox ShellsTown_BaseMarina_Text_FiestaC, MSGBOX_NPC
	end

ShellsTown_BaseMarina_EventScript_Mostrador::
	msgbox ShellsTown_BaseMarina_Text_Mostrador, MSGBOX_SIGN
	end

ShellsTown_BaseMarina_Text_Alarma:
	.string "MARINE: ¡Es el del sombrero de\n"
	.string "paja! ¡El que pegó a HELMEPPO!$"

ShellsTown_BaseMarina_Text_MarineB:
	.string "MARINE: ¡Órdenes del capitán!\n"
	.string "¡Nadie sube por esa escalera!$"

ShellsTown_BaseMarina_Text_MarineC:
	.string "MARINE: ¡Ahora vas a ver lo que\n"
	.string "es un marine de verdad!$"

ShellsTown_BaseMarina_Text_Retirada:
	.string "MARINES: ¡¡Retirada!!\n"
	.string "¡Avisad al capitán MORGAN!$"

ShellsTown_BaseMarina_Text_Luffy:
	.string "LUFFY: ¡Las espadas de ZORO deben\n"
	.string "de estar arriba!$"

ShellsTown_BaseMarina_Text_FiestaB:
	.string "MARINE: Sin MORGAN, la base es\n"
	.string "otra. ¡Ahora manda RIPPER!$"

ShellsTown_BaseMarina_Text_FiestaC:
	.string "MARINE: ¿Ese chico de las gafas,\n"
	.string "KOBY? ¡Trabaja más que nadie!$"

ShellsTown_BaseMarina_Text_Mostrador:
	.string "153.ª BASE DE LA MARINA\n"
	.string "Comandante: capitán MORGAN.\p"
	.string "Los civiles no pueden pasar\n"
	.string "sin permiso.$"
