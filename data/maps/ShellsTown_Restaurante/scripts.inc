@ =====================================================================
@ Restaurante FOOD FOOD - Fase 2
@ VAR_OP_FASE2 = 4: HELMEPPO y su perro SORO se burlan de ZORO
@ =====================================================================

ShellsTown_Restaurante_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, ShellsTown_Restaurante_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, ShellsTown_Restaurante_OnFrame
	.byte 0

ShellsTown_Restaurante_OnTransition:
	setflag FLAG_OP_HIDE_REST_RIKA
	setflag FLAG_OP_HIDE_REST_KOBY
	setflag FLAG_OP_HIDE_REST_HELMEPPO
	call_if_ge VAR_OP_FASE2, 4, ShellsTown_Restaurante_EventScript_MostrarRika
	call_if_eq VAR_OP_FASE2, 4, ShellsTown_Restaurante_EventScript_MostrarHelmeppo
	call_if_ge VAR_OP_FASE2, 4, ShellsTown_Restaurante_EventScript_MostrarKoby
	end

ShellsTown_Restaurante_EventScript_MostrarRika::
	clearflag FLAG_OP_HIDE_REST_RIKA
	return

ShellsTown_Restaurante_EventScript_MostrarHelmeppo::
	clearflag FLAG_OP_HIDE_REST_HELMEPPO
	return

ShellsTown_Restaurante_EventScript_MostrarKoby::
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_Restaurante_EventScript_Volver
	clearflag FLAG_OP_HIDE_REST_KOBY
ShellsTown_Restaurante_EventScript_Volver::
	return

ShellsTown_Restaurante_OnFrame:
	map_script_2 VAR_OP_FASE2, 4, ShellsTown_Restaurante_EventScript_Helmeppo
	.2byte 0

ShellsTown_Restaurante_EventScript_Helmeppo::
	lockall
	applymovement LOCALID_PLAYER, ShellsTown_Restaurante_Movement_Entra
	waitmovement 0
	msgbox ShellsTown_Restaurante_Text_Helmeppo1, MSGBOX_DEFAULT
	msgbox ShellsTown_Restaurante_Text_Luffy1, MSGBOX_DEFAULT
	msgbox ShellsTown_Restaurante_Text_Helmeppo2, MSGBOX_DEFAULT
	closemessage
	playse SE_PIN
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox ShellsTown_Restaurante_Text_Luffy2, MSGBOX_DEFAULT
	msgbox ShellsTown_Restaurante_Text_Helmeppo3, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_OP_SORO, CRY_MODE_ENCOUNTER
	applymovement LOCALID_REST_SORO, ShellsTown_Restaurante_Movement_SoroAtaca
	waitmovement 0
	waitmoncry
	op_combate SPECIES_OP_SORO, 6
	msgbox ShellsTown_Restaurante_Text_Helmeppo4, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_REST_HELMEPPO, Common_Movement_WalkDown
	waitmovement 0
	op_combate SPECIES_OP_HELMEPPO, 7
	playse SE_M_COMET_PUNCH
	applymovement LOCALID_REST_HELMEPPO, ShellsTown_Restaurante_Movement_Golpe
	waitmovement 0
	msgbox ShellsTown_Restaurante_Text_Helmeppo5, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_REST_HELMEPPO
	removeobject LOCALID_REST_SORO
	removeobject LOCALID_REST_MARINE
	fadescreen FADE_FROM_BLACK
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	msgbox ShellsTown_Restaurante_Text_Koby1, MSGBOX_DEFAULT
	msgbox ShellsTown_Restaurante_Text_Luffy3, MSGBOX_DEFAULT
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement 0
	msgbox ShellsTown_Restaurante_Text_Ririka1, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	special HealPlayerParty
	playfanfare MUS_HEAL
	waitfanfare
	fadescreen FADE_FROM_BLACK
	msgbox OP_Text_TripulacionDescansa, MSGBOX_DEFAULT
	closemessage
	setvar VAR_OP_FASE2, 5
	releaseall
	end

ShellsTown_Restaurante_Movement_Entra:
	walk_up
	walk_up
	face_up
	step_end

ShellsTown_Restaurante_Movement_SoroAtaca:
	jump_in_place_down
	walk_down
	step_end

ShellsTown_Restaurante_Movement_Golpe:
	jump_in_place_down
	jump_in_place_down
	step_end

@ ------------------- Personajes -------------------

ShellsTown_Restaurante_EventScript_Ririka::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_Restaurante_EventScript_RirikaFin
	goto_if_ge VAR_OP_FASE2, 4, ShellsTown_Restaurante_EventScript_RirikaGracias
	msgbox ShellsTown_Restaurante_Text_RirikaBusca, MSGBOX_DEFAULT
	release
	end

ShellsTown_Restaurante_EventScript_RirikaGracias::
	msgbox ShellsTown_Restaurante_Text_RirikaGracias, MSGBOX_DEFAULT
	release
	end

ShellsTown_Restaurante_EventScript_RirikaFin::
	msgbox ShellsTown_Restaurante_Text_RirikaFin, MSGBOX_DEFAULT
	release
	end

ShellsTown_Restaurante_EventScript_Rika::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_Restaurante_EventScript_RikaFin
	msgbox ShellsTown_Restaurante_Text_Rika, MSGBOX_DEFAULT
	release
	end

ShellsTown_Restaurante_EventScript_RikaFin::
	msgbox ShellsTown_Restaurante_Text_RikaFin, MSGBOX_DEFAULT
	release
	end

ShellsTown_Restaurante_EventScript_Koby::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 7, ShellsTown_Restaurante_EventScript_KobyEspadas
	goto_if_ge VAR_OP_FASE2, 5, ShellsTown_Restaurante_EventScript_KobyBase
	msgbox ShellsTown_Restaurante_Text_KobyCome, MSGBOX_DEFAULT
	release
	end

ShellsTown_Restaurante_EventScript_KobyBase::
	msgbox ShellsTown_Restaurante_Text_KobyBase, MSGBOX_DEFAULT
	release
	end

ShellsTown_Restaurante_EventScript_KobyEspadas::
	msgbox ShellsTown_Restaurante_Text_KobyEspadas, MSGBOX_DEFAULT
	release
	end

ShellsTown_Restaurante_EventScript_Barra::
	msgbox ShellsTown_Restaurante_Text_Barra, MSGBOX_SIGN
	end

@ ------------------- Textos -------------------

ShellsTown_Restaurante_Text_Helmeppo1:
	.string "HELMEPPO: ¡Jajaja! ¡Comida gratis\n"
	.string "para el hijo del capitán MORGAN!\p"
	.string "Por cierto... a ese tal ZORO lo\n"
	.string "vamos a ejecutar dentro de 3 días.$"

ShellsTown_Restaurante_Text_Luffy1:
	.string "LUFFY: ¿Cómo? ¡Le prometiste que\n"
	.string "lo soltarías si aguantaba un mes!$"

ShellsTown_Restaurante_Text_Helmeppo2:
	.string "HELMEPPO: ¿Y tú quién eres?\n"
	.string "¡Era una broma, idiota!\p"
	.string "¡Solo un imbécil se creería algo\n"
	.string "así! ¡Jajajaja!$"

ShellsTown_Restaurante_Text_Luffy2:
	.string "LUFFY: ...\n"
	.string "Tú eres basura.$"

ShellsTown_Restaurante_Text_Helmeppo3:
	.string "HELMEPPO: ¡¿Cómo te atreves?!\n"
	.string "¡SORO! ¡Muérdele!$"

ShellsTown_Restaurante_Text_Helmeppo4:
	.string "HELMEPPO: ¡SORO! ¡Levántate, perro\n"
	.string "inútil!\p"
	.string "¡Pues lo haré yo! ¡Mi padre me\n"
	.string "enseñó a pelear... un poco!$"

ShellsTown_Restaurante_Text_Helmeppo5:
	.string "HELMEPPO: ¡Me ha pegado! ¡Ni mi\n"
	.string "padre me ha pegado nunca!\p"
	.string "¡Se lo voy a contar al capitán\n"
	.string "MORGAN! ¡Estás muerto!$"

ShellsTown_Restaurante_Text_Koby1:
	.string "KOBY: ¡LUFFY! ¡Ahora toda la\n"
	.string "MARINA irá a por ti!$"

ShellsTown_Restaurante_Text_Luffy3:
	.string "LUFFY: Me da igual. He decidido\n"
	.string "que ZORO será mi compañero.\p"
	.string "HELMEPPO tiene sus tres espadas\n"
	.string "en la base. ¡Voy a por ellas!$"

ShellsTown_Restaurante_Text_Ririka1:
	.string "RIRIKA: ¡Gracias por salvar a mi\n"
	.string "RIKA! Soy su madre, RIRIKA.\p"
	.string "¡Siéntate y come, que estás en\n"
	.string "los huesos! ¡Invita la casa!$"

ShellsTown_Restaurante_Text_RirikaBusca:
	.string "RIRIKA: Bienvenido al FOOD FOOD.\p"
	.string "¿Has visto a mi hija RIKA? Ha\n"
	.string "salido con una cesta de bolas de\l"
	.string "arroz y no ha vuelto...$"

ShellsTown_Restaurante_Text_RirikaGracias:
	.string "RIRIKA: ¡Vuelve cuando quieras!\n"
	.string "Aquí siempre habrá comida para ti.$"

ShellsTown_Restaurante_Text_RirikaFin:
	.string "RIRIKA: ¡Qué banquete! ¡ZORO se ha\n"
	.string "comido él solo diez platos!$"

ShellsTown_Restaurante_Text_Rika:
	.string "RIKA: El señor ZORO no es malo.\n"
	.string "Se dejó atar para salvarme...\p"
	.string "¡HELMEPPO iba a soltar a su\n"
	.string "perro contra mí!$"

ShellsTown_Restaurante_Text_RikaFin:
	.string "RIKA: ¡Cuando sea mayor, haré las\n"
	.string "bolas de arroz con sal, no con\l"
	.string "azúcar! ¡Jijiji!$"

ShellsTown_Restaurante_Text_KobyCome:
	.string "KOBY: ¡Qué bien huele! Siéntate,\n"
	.string "LUFFY. ¡Me muero de hambre!$"

ShellsTown_Restaurante_Text_KobyBase:
	.string "KOBY: Las espadas de ZORO están\n"
	.string "en la base, al norte del pueblo.\p"
	.string "¡Ten mucho cuidado, LUFFY!$"

ShellsTown_Restaurante_Text_KobyEspadas:
	.string "KOBY: ¡¿Ya tienes las espadas?!\n"
	.string "¡Corre al patio, deprisa!$"

ShellsTown_Restaurante_Text_Barra:
	.string "MENÚ DEL DÍA\n"
	.string "Arroz con pescado y pan recién hecho.\p"
	.string "Huele de maravilla...$"
