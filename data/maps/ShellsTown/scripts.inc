@ =====================================================================
@ Shells Town - Fase 2 (ZORO, HELMEPPO y el capitán MORGAN)
@ VAR_OP_FASE2 = 2: llegada por el muelle con KOBY
@ VAR_OP_FASE2 = 3: el patio (ZORO atado, RIKA y HELMEPPO)
@ VAR_OP_FASE2 = 4: la base está cerrada; toca el restaurante
@ VAR_OP_FASE2 = 7: al salir de la base, MORGAN; ZORO se une
@ VAR_OP_FASE2 = 8: despedida de KOBY en el muelle
@ =====================================================================

ShellsTown_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, ShellsTown_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, ShellsTown_OnFrame
	.byte 0

ShellsTown_OnTransition:
	setflag FLAG_OP_HIDE_SHELLS_KOBY
	setflag FLAG_OP_HIDE_SHELLS_ESCENA
	setflag FLAG_OP_HIDE_SHELLS_MORGAN
	setflag FLAG_OP_HIDE_SHELLS_ZORO_LIBRE
	setflag FLAG_OP_HIDE_SHELLS_HELMEPPO
	setflag FLAG_OP_HIDE_SHELLS_DESPEDIDA
	setflag FLAG_OP_HIDE_SHELLS_ZORO
	setflag FLAG_OP_HIDE_SHELLS_GUARDIA
	call_if_lt VAR_OP_FASE2, 8, ShellsTown_EventScript_MostrarZoro
	call_if_lt VAR_OP_FASE2, 7, ShellsTown_EventScript_MostrarGuardia
	call_if_eq VAR_OP_FASE2, 7, ShellsTown_EventScript_MostrarMorgan
	call_if_eq VAR_OP_FASE2, 8, ShellsTown_EventScript_MostrarDespedida
	end

ShellsTown_EventScript_MostrarZoro::
	clearflag FLAG_OP_HIDE_SHELLS_ZORO
	return

ShellsTown_EventScript_MostrarGuardia::
	clearflag FLAG_OP_HIDE_SHELLS_GUARDIA
	return

ShellsTown_EventScript_MostrarMorgan::
	clearflag FLAG_OP_HIDE_SHELLS_MORGAN
	return

ShellsTown_EventScript_MostrarDespedida::
	clearflag FLAG_OP_HIDE_SHELLS_DESPEDIDA
	return

ShellsTown_OnFrame:
	map_script_2 VAR_OP_FASE2, 7, ShellsTown_EventScript_Morgan
	.2byte 0

@ ------------------- Antes de la Isla de Alvida -------------------

ShellsTown_EventScript_MuelleCerrado::
	lockall
	msgbox ShellsTown_Text_MuelleCerrado, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkDown
	waitmovement 0
	releaseall
	end

@ ------------------- Llegada con KOBY -------------------

ShellsTown_EventScript_Llegada::
	lockall
	call ShellsTown_EventScript_AColumna21
	setobjectxyperm LOCALID_SHELLS_KOBY, 22, 33
	clearflag FLAG_OP_HIDE_SHELLS_KOBY
	addobject LOCALID_SHELLS_KOBY
	applymovement LOCALID_SHELLS_KOBY, Common_Movement_WalkUp
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	applymovement LOCALID_SHELLS_KOBY, Common_Movement_FaceLeft
	waitmovement 0
	msgbox ShellsTown_Text_Llegada1, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Llegada2, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Llegada3, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SHELLS_KOBY, ShellsTown_Movement_KobySeAdelanta
	waitmovement 0
	removeobject LOCALID_SHELLS_KOBY
	setvar VAR_OP_FASE2, 3
	releaseall
	end

@ Coloca a LUFFY en la columna 21 si llegó por la 22 (los pasos del muelle y del muro son de 2)
ShellsTown_EventScript_AColumna21::
	getplayerxy VAR_0x8004, VAR_0x8005
	goto_if_ne VAR_0x8004, 22, ShellsTown_EventScript_AColumna21Fin
	applymovement LOCALID_PLAYER, Common_Movement_WalkLeft
	waitmovement 0
ShellsTown_EventScript_AColumna21Fin::
	return

ShellsTown_Movement_KobySeAdelanta:
	walk_up
	walk_up
	walk_up
	walk_up
	set_invisible
	step_end

@ ------------------- El patio: ZORO, RIKA y HELMEPPO -------------------

ShellsTown_EventScript_ElPatio::
	lockall
	call ShellsTown_EventScript_AColumna21
	setobjectxyperm LOCALID_SHELLS_KOBY, 21, 13
	clearflag FLAG_OP_HIDE_SHELLS_KOBY
	addobject LOCALID_SHELLS_KOBY
	msgbox ShellsTown_Text_Patio1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, ShellsTown_Movement_LuffyAlMuro
	applymovement LOCALID_SHELLS_KOBY, ShellsTown_Movement_KobyAlMuro
	waitmovement LOCALID_SHELLS_KOBY
	waitmovement LOCALID_PLAYER
	msgbox ShellsTown_Text_Patio2, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Zoro1, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Patio3, MSGBOX_DEFAULT
	closemessage
	@ --- RIKA trepa el muro con bolas de arroz ---
	clearflag FLAG_OP_HIDE_SHELLS_ESCENA
	addobject LOCALID_SHELLS_RIKA
	playse SE_LEDGE
	applymovement LOCALID_SHELLS_RIKA, ShellsTown_Movement_RikaAZoro
	waitmovement 0
	msgbox ShellsTown_Text_Rika1, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Zoro2, MSGBOX_DEFAULT
	closemessage
	@ --- entra HELMEPPO con RIPPER ---
	addobject LOCALID_SHELLS_HELMEPPO
	addobject LOCALID_SHELLS_RIPPER
	playse SE_DOOR
	applymovement LOCALID_SHELLS_HELMEPPO, ShellsTown_Movement_HelmeppoARika
	applymovement LOCALID_SHELLS_RIPPER, ShellsTown_Movement_RipperARika
	waitmovement LOCALID_SHELLS_RIPPER
	waitmovement LOCALID_SHELLS_HELMEPPO
	applymovement LOCALID_SHELLS_RIKA, Common_Movement_FaceRight
	waitmovement 0
	msgbox ShellsTown_Text_Helmeppo1, MSGBOX_DEFAULT
	closemessage
	playse SE_M_VITAL_THROW2
	applymovement LOCALID_SHELLS_HELMEPPO, ShellsTown_Movement_Pisotea
	waitmovement 0
	msgbox ShellsTown_Text_Helmeppo2, MSGBOX_DEFAULT
	closemessage
	@ --- RIPPER lanza a RIKA por encima del muro ---
	applymovement LOCALID_SHELLS_RIPPER, Common_Movement_FaceRight
	waitmovement 0
	playse SE_M_JUMP_KICK
	applymovement LOCALID_SHELLS_RIKA, ShellsTown_Movement_RikaVuela
	waitmovement 0
	removeobject LOCALID_SHELLS_RIKA
	addobject LOCALID_SHELLS_RIKA_FUERA
	applymovement LOCALID_SHELLS_RIKA_FUERA, ShellsTown_Movement_RikaCae
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement LOCALID_SHELLS_RIKA_FUERA
	msgbox ShellsTown_Text_Atrapada, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SHELLS_HELMEPPO, ShellsTown_Movement_HelmeppoSeVa
	applymovement LOCALID_SHELLS_RIPPER, ShellsTown_Movement_RipperSeVa
	waitmovement LOCALID_SHELLS_HELMEPPO
	waitmovement LOCALID_SHELLS_RIPPER
	removeobject LOCALID_SHELLS_HELMEPPO
	removeobject LOCALID_SHELLS_RIPPER
	@ --- LUFFY y ZORO ---
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	msgbox ShellsTown_Text_Zoro3, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Luffy1, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Zoro4, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	msgbox ShellsTown_Text_SaltaMuro, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_FROM_BLACK
	msgbox ShellsTown_Text_Zoro5, MSGBOX_DEFAULT
	applymovement LOCALID_SHELLS_RIKA_FUERA, ShellsTown_Movement_Salta
	waitmovement 0
	msgbox ShellsTown_Text_Rika2, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Koby1, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_SHELLS_RIKA_FUERA
	removeobject LOCALID_SHELLS_KOBY
	setvar VAR_OP_FASE2, 4
	fadescreen FADE_FROM_BLACK
	releaseall
	end

ShellsTown_Movement_LuffyAlMuro:
	walk_up
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	face_up
	step_end

ShellsTown_Movement_KobyAlMuro:
	walk_up
	walk_up
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	face_up
	step_end

ShellsTown_Movement_RikaAZoro:
	walk_right
	walk_right
	face_up
	step_end

ShellsTown_Movement_HelmeppoARika:
	walk_left
	walk_left
	walk_left
	walk_down
	walk_down
	walk_down
	face_left
	step_end

ShellsTown_Movement_RipperARika:
	delay_16
	delay_16
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_down
	walk_down
	walk_down
	walk_down
	face_right
	step_end

ShellsTown_Movement_Pisotea:
	jump_in_place_left
	jump_in_place_left
	jump_in_place_left
	step_end

ShellsTown_Movement_RikaVuela:
	jump_2_down
	set_invisible
	step_end

ShellsTown_Movement_RikaCae:
	jump_in_place_up
	face_right
	step_end

ShellsTown_Movement_HelmeppoSeVa:
	walk_up
	walk_up
	walk_up
	walk_right
	walk_right
	walk_right
	set_invisible
	step_end

ShellsTown_Movement_RipperSeVa:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	set_invisible
	step_end

ShellsTown_Movement_Salta:
	jump_in_place_up
	jump_in_place_up
	step_end

@ ------------------- La base, cerrada hasta pasar por el restaurante -------------------

ShellsTown_EventScript_BaseCerrada::
	lockall
	applymovement LOCALID_SHELLS_GUARDIA, Common_Movement_FaceLeft
	waitmovement 0
	msgbox ShellsTown_Text_BaseCerrada, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_WalkDown
	waitmovement 0
	releaseall
	end

ShellsTown_EventScript_Guardia::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 5, ShellsTown_EventScript_GuardiaAsustado
	msgbox ShellsTown_Text_Guardia, MSGBOX_DEFAULT
	release
	end

ShellsTown_EventScript_GuardiaAsustado::
	msgbox ShellsTown_Text_GuardiaAsustado, MSGBOX_DEFAULT
	release
	end

@ ------------------- El capitán MORGAN; ZORO se une -------------------

ShellsTown_EventScript_Morgan::
	lockall
	playbgm MUS_ENCOUNTER_AQUA, FALSE
	getplayerxy VAR_0x8004, VAR_0x8005
	call_if_eq VAR_0x8005, 10, ShellsTown_EventScript_SaleDeLaPuerta
	applymovement LOCALID_PLAYER, ShellsTown_Movement_LuffyAlPatio
	waitmovement 0
	msgbox ShellsTown_Text_Morgan1, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Luffy2, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Zoro6, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Luffy3, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Zoro7, MSGBOX_DEFAULT
	closemessage
	@ --- LUFFY suelta a ZORO y le da sus espadas ---
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_SHELLS_ZORO
	clearflag FLAG_OP_HIDE_SHELLS_ZORO_LIBRE
	addobject LOCALID_SHELLS_ZORO_LIBRE
	playse SE_M_CUT
	fadescreen FADE_FROM_BLACK
	msgbox ShellsTown_Text_Zoro8, MSGBOX_DEFAULT
	closemessage
	givemon SPECIES_OP_ZORO, 8
	playfanfare MUS_OBTAIN_ITEM
	msgbox ShellsTown_Text_ZoroSeUne, MSGBOX_DEFAULT
	waitfanfare
	closemessage
	@ --- los marines atacan ---
	msgbox ShellsTown_Text_Morgan2, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SHELLS_MARINE_D, Common_Movement_WalkRight
	waitmovement 0
	applymovement LOCALID_SHELLS_MARINE_A, Common_Movement_WalkRight
	waitmovement 0
	op_combate SPECIES_OP_MARINE_A, 7
	msgbox ShellsTown_Text_MarineCae, MSGBOX_DEFAULT
	closemessage
	op_combate SPECIES_OP_MARINE_D, 8
	playse SE_M_DOUBLE_SLAP
	applymovement LOCALID_SHELLS_MARINE_A, ShellsTown_Movement_MarineKO
	applymovement LOCALID_SHELLS_MARINE_D, ShellsTown_Movement_MarineKO
	waitmovement LOCALID_SHELLS_MARINE_D
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_SHELLS_MARINE_A
	removeobject LOCALID_SHELLS_MARINE_D
	fadescreen FADE_FROM_BLACK
	msgbox ShellsTown_Text_MarinesHuyen, MSGBOX_DEFAULT
	closemessage
	@ ZORO le da un respiro a LUFFY antes del capitán
	special HealPlayerParty
	@ --- el capitán en persona ---
	applymovement LOCALID_SHELLS_MORGAN, ShellsTown_Movement_MorganAvanza
	waitmovement 0
	msgbox ShellsTown_Text_Morgan3, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Luffy4, MSGBOX_DEFAULT
	closemessage
	op_combate SPECIES_OP_MORGAN, 8
	playse SE_M_MEGA_KICK
	applymovement LOCALID_SHELLS_MORGAN, ShellsTown_Movement_MorganCae
	waitmovement 0
	msgbox ShellsTown_Text_MorganCae, MSGBOX_DEFAULT
	closemessage
	removeobject LOCALID_SHELLS_MORGAN
	@ --- HELMEPPO intenta una última jugada ---
	clearflag FLAG_OP_HIDE_SHELLS_HELMEPPO
	addobject LOCALID_SHELLS_HELMEPPO_FIN
	applymovement LOCALID_SHELLS_HELMEPPO_FIN, ShellsTown_Movement_HelmeppoVuelve
	waitmovement 0
	msgbox ShellsTown_Text_Helmeppo3, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SHELLS_ZORO_LIBRE, ShellsTown_Movement_ZoroTajo
	waitmovement 0
	playse SE_M_CUT
	applymovement LOCALID_SHELLS_HELMEPPO_FIN, ShellsTown_Movement_HelmeppoKO
	waitmovement 0
	msgbox ShellsTown_Text_HelmeppoKO, MSGBOX_DEFAULT
	removeobject LOCALID_SHELLS_HELMEPPO_FIN
	fadedefaultbgm
	msgbox ShellsTown_Text_Libres, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Zoro9, MSGBOX_DEFAULT
	closemessage
	@ --- banquete en el FOOD FOOD ---
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_SHELLS_ZORO_LIBRE
	special HealPlayerParty
	msgbox ShellsTown_Text_Banquete, MSGBOX_DEFAULT
	closemessage
	setvar VAR_OP_FASE2, 8
	clearflag FLAG_OP_HIDE_SHELLS_DESPEDIDA
	addobject LOCALID_SHELLS_KOBY_RECLUTA
	addobject LOCALID_SHELLS_RIPPER_MUELLE
	addobject LOCALID_SHELLS_MARINE_B_MUELLE
	addobject LOCALID_SHELLS_RIKA_MUELLE
	fadescreen FADE_FROM_BLACK
	releaseall
	end

ShellsTown_EventScript_SaleDeLaPuerta::
	applymovement LOCALID_PLAYER, Common_Movement_WalkDown
	waitmovement 0
	return

ShellsTown_Movement_LuffyAlPatio:
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	face_left
	step_end

ShellsTown_Movement_MarineKO:
	jump_in_place_left
	jump_in_place_left
	face_down
	step_end

ShellsTown_Movement_MorganAvanza:
	walk_slow_right
	walk_slow_right
	walk_slow_right
	walk_slow_right
	walk_slow_right
	step_end

ShellsTown_Movement_MorganCae:
	jump_left
	jump_in_place_left
	set_invisible
	step_end

ShellsTown_Movement_HelmeppoVuelve:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	step_end

ShellsTown_Movement_ZoroTajo:
	walk_fast_left
	walk_fast_left
	walk_fast_left
	step_end

ShellsTown_Movement_HelmeppoKO:
	jump_left
	jump_in_place_left
	set_invisible
	step_end

@ ------------------- Despedida de KOBY en el muelle -------------------

ShellsTown_EventScript_Despedida::
	lockall
	call ShellsTown_EventScript_AColumna21
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	msgbox ShellsTown_Text_Koby2, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Luffy5, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_Koby3, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement 0
	msgbox ShellsTown_Text_Ripper1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SHELLS_RIPPER_MUELLE, ShellsTown_Movement_Saludo
	applymovement LOCALID_SHELLS_MARINE_B_MUELLE, ShellsTown_Movement_Saludo
	applymovement LOCALID_SHELLS_KOBY_RECLUTA, ShellsTown_Movement_SaludoKoby
	waitmovement LOCALID_SHELLS_KOBY_RECLUTA
	msgbox ShellsTown_Text_Rika3, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, ShellsTown_Movement_AlMuelle
	waitmovement 0
	fadescreen FADE_TO_BLACK
	setvar VAR_OP_FASE2, 9
	msgbox ShellsTown_Text_Zarpan, MSGBOX_DEFAULT
	msgbox ShellsTown_Text_FinFase2, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_FROM_BLACK
	releaseall
	end

ShellsTown_Movement_Saludo:
	face_left
	jump_in_place_left
	step_end

ShellsTown_Movement_SaludoKoby:
	delay_16
	jump_in_place_right
	jump_in_place_right
	step_end

ShellsTown_Movement_AlMuelle:
	walk_down
	walk_down
	face_up
	step_end

@ ------------------- Vecinos -------------------

ShellsTown_EventScript_Ukkari::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_EventScript_UkkariLibre
	release
	op_rival FLAG_OP_F2_UKKARI, SPECIES_OP_UKKARI, 7, ShellsTown_Text_Ukkari, ShellsTown_Text_UkkariFin

ShellsTown_EventScript_UkkariLibre::
	msgbox ShellsTown_Text_UkkariLibre, MSGBOX_DEFAULT
	release
	end

ShellsTown_EventScript_Pescador::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_EventScript_PescadorFin
	msgbox ShellsTown_Text_Pescador, MSGBOX_DEFAULT
	release
	end

ShellsTown_EventScript_PescadorFin::
	msgbox ShellsTown_Text_PescadorFin, MSGBOX_DEFAULT
	release
	end

ShellsTown_EventScript_Carpintero::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_EventScript_CarpinteroFin
	msgbox ShellsTown_Text_Carpintero, MSGBOX_DEFAULT
	release
	end

ShellsTown_EventScript_CarpinteroFin::
	msgbox ShellsTown_Text_CarpinteroFin, MSGBOX_DEFAULT
	release
	end

ShellsTown_EventScript_Vendedora::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_EventScript_VendedoraFin
	msgbox ShellsTown_Text_Vendedora, MSGBOX_DEFAULT
	release
	end

ShellsTown_EventScript_VendedoraFin::
	msgbox ShellsTown_Text_VendedoraFin, MSGBOX_DEFAULT
	release
	end

ShellsTown_EventScript_Costurera::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_EventScript_CostureraFin
	msgbox ShellsTown_Text_Costurera, MSGBOX_DEFAULT
	release
	end

ShellsTown_EventScript_CostureraFin::
	msgbox ShellsTown_Text_CostureraFin, MSGBOX_DEFAULT
	release
	end

ShellsTown_EventScript_Nino::
	lock
	faceplayer
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_EventScript_NinoFin
	msgbox ShellsTown_Text_Nino, MSGBOX_DEFAULT
	release
	end

ShellsTown_EventScript_NinoFin::
	msgbox ShellsTown_Text_NinoFin, MSGBOX_DEFAULT
	release
	end

ShellsTown_EventScript_ZoroAtado::
	msgbox ShellsTown_Text_PatioZoro, MSGBOX_SIGN
	end

@ ------------------- Carteles -------------------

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
	goto_if_ge VAR_OP_FASE2, 8, ShellsTown_EventScript_PatioVacio
	msgbox ShellsTown_Text_PatioZoro, MSGBOX_SIGN
	end

ShellsTown_EventScript_PatioVacio::
	msgbox ShellsTown_Text_Patio, MSGBOX_SIGN
	end

@ ------------------- Textos -------------------

ShellsTown_Text_MuelleCerrado:
	.string "LUFFY: ¡Mmm! Ese pueblo huele\n"
	.string "a comida...\p"
	.string "Pero el remolino me empuja hacia\n"
	.string "la isla del sur. ¡Allá voy!$"

ShellsTown_Text_Llegada1:
	.string "KOBY: ¡SHELLS TOWN! ¡Aquí está la\n"
	.string "153.ª base de la MARINA!\p"
	.string "Aquí empezará mi carrera de\n"
	.string "marine... ¡Qué nervios!$"

ShellsTown_Text_Llegada2:
	.string "LUFFY: ¿Y ese ZORO? ¿De verdad\n"
	.string "está aquí?$"

ShellsTown_Text_Llegada3:
	.string "KOBY: Dicen que lo tienen atado\n"
	.string "en el patio de la base...\p"
	.string "¡Es un demonio con tres espadas!\n"
	.string "¡Ni se te ocurra acercarte!$"

ShellsTown_Text_Patio1:
	.string "KOBY: ¡Espera, LUFFY! ¡No vayas\n"
	.string "hacia el patio de la base!$"

ShellsTown_Text_Patio2:
	.string "LUFFY: ¿Ese es ZORO?\n"
	.string "Pues no parece tan malo...$"

ShellsTown_Text_Zoro1:
	.string "ZORO: ...Eh, vosotros.\n"
	.string "Dejad de mirarme.\p"
	.string "Si me desatáis, os lo pagaré.\n"
	.string "Ya cazaré a algún pirata...$"

ShellsTown_Text_Patio3:
	.string "KOBY: ¡No le hagas caso! ¡Si lo\n"
	.string "sueltas, nos matará a todos!$"

ShellsTown_Text_Rika1:
	.string "¿?: ¡Señor ZORO! ¡Le he hecho\n"
	.string "bolas de arroz!\p"
	.string "Lleva días sin comer...$"

ShellsTown_Text_Zoro2:
	.string "ZORO: ...Lárgate, niña.\n"
	.string "Te vas a meter en un lío.$"

ShellsTown_Text_Helmeppo1:
	.string "HELMEPPO: ¡Vaya, vaya! Bolas de\n"
	.string "arroz para el prisionero...\p"
	.string "¡Ñam! ¡PUAJ! ¡Están dulces!\n"
	.string "¡Les has echado azúcar!$"

ShellsTown_Text_Helmeppo2:
	.string "HELMEPPO: Según las órdenes de mi\n"
	.string "padre, el capitán MORGAN...\p"
	.string "quien ayude a un criminal será\n"
	.string "ejecutado. ¡RIPPER, tírala fuera!$"

ShellsTown_Text_Atrapada:
	.string "¡RIKA sale volando por encima del\n"
	.string "muro...!\p"
	.string "LUFFY: ¡Te tengo!\p"
	.string "¿?: ¡Ay! G-gracias... Me llamo\n"
	.string "RIKA...$"

ShellsTown_Text_Zoro3:
	.string "ZORO: ...¿Y tú qué miras?\n"
	.string "¿Quién eres?$"

ShellsTown_Text_Luffy1:
	.string "LUFFY: Soy MONKEY D. LUFFY.\n"
	.string "¡Voy a ser el REY DE LOS PIRATAS!\p"
	.string "Y he decidido que vas a ser mi\n"
	.string "primer compañero.$"

ShellsTown_Text_Zoro4:
	.string "ZORO: ¿Pirata, yo? ¡Ni hablar!\p"
	.string "HELMEPPO me prometió que si\n"
	.string "aguanto un mes aquí atado, me\l"
	.string "soltará. Tengo algo que cumplir.$"

ShellsTown_Text_SaltaMuro:
	.string "LUFFY salta el muro y le da la\n"
	.string "bola de arroz aplastada a ZORO...\p"
	.string "ZORO se la come de un bocado,\n"
	.string "con barro y todo.$"

ShellsTown_Text_Zoro5:
	.string "ZORO: ¡Cof, cof! Oye, tú.\n"
	.string "Dile a la niña...\p"
	.string "...que estaba muy rica.$"

ShellsTown_Text_Rika2:
	.string "RIKA: ¡¡Se la ha comido!!\p"
	.string "¡Mi mamá tiene el restaurante\n"
	.string "FOOD FOOD! ¡Venid a comer!$"

ShellsTown_Text_Koby1:
	.string "KOBY: ¡Comida! Vamos, LUFFY.\n"
	.string "Está en la calle de abajo.$"

ShellsTown_Text_BaseCerrada:
	.string "MARINE: ¡Alto ahí! Los civiles\n"
	.string "no pueden entrar en la base.\p"
	.string "¡Vete antes de que se entere el\n"
	.string "capitán MORGAN!$"

ShellsTown_Text_Guardia:
	.string "MARINE: Hago guardia en la puerta\n"
	.string "de la base. Órdenes del capitán.\p"
	.string "Si no hago bien mi trabajo, el\n"
	.string "capitán MORGAN me...$"

ShellsTown_Text_GuardiaAsustado:
	.string "MARINE: ¡E-es el del sombrero de\n"
	.string "paja! ¡No he visto nada!$"

ShellsTown_Text_Morgan1:
	.string "MORGAN: Así que tú eres el pirata\n"
	.string "que pegó a mi hijo...\p"
	.string "¡Soy el capitán MORGAN, el del\n"
	.string "hacha de mano! ¡Aquí mando yo!\p"
	.string "¡Marines! ¡Ejecutad a ZORO ahora\n"
	.string "mismo, y después al del sombrero!$"

ShellsTown_Text_Luffy2:
	.string "LUFFY: ¡ZORO! ¡Tengo tus tres\n"
	.string "espadas!\p"
	.string "Si las coges, serás de mi\n"
	.string "tripulación.$"

ShellsTown_Text_Zoro6:
	.string "ZORO: ...Eres un tipo muy raro.\p"
	.string "Está bien. Prefiero ser pirata\n"
	.string "que morir aquí.\p"
	.string "Pero te lo advierto: voy a ser el\n"
	.string "mejor espadachín del mundo.$"

ShellsTown_Text_Luffy3:
	.string "LUFFY: ¡Genial! ¡El REY DE LOS\n"
	.string "PIRATAS necesita al mejor\l"
	.string "espadachín del mundo!$"

ShellsTown_Text_Zoro7:
	.string "ZORO: Ja... Entonces date prisa\n"
	.string "y quítame estas cuerdas.$"

ShellsTown_Text_Zoro8:
	.string "ZORO: Muévete un poco, capitán.\n"
	.string "¡Santoryu!$"

ShellsTown_Text_ZoroSeUne:
	.string "¡RORONOA ZORO se ha unido a la\n"
	.string "tripulación!$"

ShellsTown_Text_Morgan2:
	.string "MORGAN: ¡¿A qué esperáis?!\n"
	.string "¡¡Acabad con ellos!!$"

ShellsTown_Text_MarineCae:
	.string "MARINE: ¡Aaah! ¡Son demasiado\n"
	.string "fuertes! ¡Ayudadme!$"

ShellsTown_Text_MarinesHuyen:
	.string "Los marines salen corriendo...\n"
	.string "¡Nadie quiere pelear por MORGAN!\p"
	.string "LUFFY y ZORO recuperan el aliento.$"

ShellsTown_Text_Morgan3:
	.string "MORGAN: Inútiles... Lo haré yo\n"
	.string "mismo.\p"
	.string "¡Os partiré en dos con mi hacha!$"

ShellsTown_Text_Luffy4:
	.string "LUFFY: ¡Tú no eres un marine!\n"
	.string "¡Eres un abusón!$"

ShellsTown_Text_MorganCae:
	.string "LUFFY: ¡¡GOMU GOMU NO... LÁTIGO!!\p"
	.string "¡El capitán MORGAN cae derrotado!$"

ShellsTown_Text_Helmeppo3:
	.string "HELMEPPO: ¡Q-quietos! ¡Mi padre es\n"
	.string "el capitán! ¡Os ordeno que...!$"

ShellsTown_Text_HelmeppoKO:
	.string "¡ZORO deja K.O. a HELMEPPO con\n"
	.string "un solo golpe!$"

ShellsTown_Text_Libres:
	.string "MARINES: ¡¡Bieeen!!\n"
	.string "¡Somos libres del capitán MORGAN!$"

ShellsTown_Text_Zoro9:
	.string "ZORO: ...Me muero de hambre.$"

ShellsTown_Text_Banquete:
	.string "En el restaurante FOOD FOOD, el\n"
	.string "pueblo celebra un gran banquete.\p"
	.string "KOBY decide quedarse en SHELLS\n"
	.string "TOWN y alistarse en la MARINA.\p"
	.string "La tripulación come y descansa.\n"
	.string "¡Todos están como nuevos!$"

ShellsTown_Text_Koby2:
	.string "KOBY: ¡LUFFY! ¡Me han aceptado en\n"
	.string "la MARINA! Empiezo de recluta.\p"
	.string "Algún día seré almirante... Y\n"
	.string "entonces seremos enemigos.$"

ShellsTown_Text_Luffy5:
	.string "LUFFY: ¡Shishishi! Pues yo seré el\n"
	.string "REY DE LOS PIRATAS.\p"
	.string "¡Nos veremos en el mar, KOBY!$"

ShellsTown_Text_Koby3:
	.string "KOBY: ¡Gracias por todo, LUFFY!\n"
	.string "¡Nunca lo olvidaré!$"

ShellsTown_Text_Ripper1:
	.string "RIPPER: Somos marines y no podemos\n"
	.string "despedir a unos piratas...\p"
	.string "Pero sí podemos dar las gracias.\n"
	.string "¡¡Todos, saludad!!$"

ShellsTown_Text_Rika3:
	.string "RIKA: ¡Adiós, LUFFY! ¡Adiós,\n"
	.string "señor ZORO! ¡Volved pronto!$"

ShellsTown_Text_Zarpan:
	.string "LUFFY y ZORO suben a la balsa y\n"
	.string "zarpan de SHELLS TOWN.\p"
	.string "ZORO: Por cierto, capitán...\n"
	.string "¿Sabes navegar?\p"
	.string "LUFFY: ¡Ni idea! ¡Shishishi!$"

ShellsTown_Text_FinFase2:
	.string "¡FIN DE LA FASE 2!\p"
	.string "Próximamente: ORANGE TOWN.$"

ShellsTown_Text_Ukkari:
	.string "UKKARI: ¡Alto! ¡Por orden del\n"
	.string "capitán MORGAN, en este pueblo\l"
	.string "está prohibido sonreír!\p"
	.string "¡Y tú no paras de sonreír!$"

ShellsTown_Text_UkkariFin:
	.string "UKKARI: Bueno... sonreír un poco\n"
	.string "tampoco es tan grave, ¿no?$"

ShellsTown_Text_UkkariLibre:
	.string "UKKARI: ¡Sin MORGAN, por fin puedo\n"
	.string "sonreír en el trabajo! ¡Jejeje!$"

ShellsTown_Text_Pescador:
	.string "PESCADOR: Pago impuestos al capitán\n"
	.string "MORGAN por cada pez que saco...\p"
	.string "Pronto no me quedará ni la caña.$"

ShellsTown_Text_PescadorFin:
	.string "PESCADOR: ¡Hoy pesco gratis!\n"
	.string "¡Gracias, chico del sombrero!$"

ShellsTown_Text_Carpintero:
	.string "CARPINTERO: MORGAN me obliga a\n"
	.string "tallar una estatua gigante suya.\p"
	.string "¡Lleva ya tres meses sin pagarme!$"

ShellsTown_Text_CarpinteroFin:
	.string "CARPINTERO: ¡Esa estatua ya no\n"
	.string "hace falta! Haré mesas para el\l"
	.string "FOOD FOOD, que es más útil.$"

ShellsTown_Text_Vendedora:
	.string "VENDEDORA: Shhh... No hables tan\n"
	.string "alto o te oirá HELMEPPO.\p"
	.string "El hijo del capitán hace lo que\n"
	.string "quiere en este pueblo...$"

ShellsTown_Text_VendedoraFin:
	.string "VENDEDORA: ¡Fruta fresca! ¡Hoy\n"
	.string "regalo una manzana a cada pirata!$"

ShellsTown_Text_Costurera:
	.string "COSTURERA: Coso uniformes para la\n"
	.string "MARINA de día y de noche.\p"
	.string "Pero los marines también tienen\n"
	.string "miedo de su capitán...$"

ShellsTown_Text_CostureraFin:
	.string "COSTURERA: Le estoy haciendo un\n"
	.string "uniforme a KOBY. ¡Le quedará\l"
	.string "un poco grande! Jijiji.$"

ShellsTown_Text_Nino:
	.string "NIÑO: ¿Has visto la estatua del\n"
	.string "capitán? ¡Es enorme y muy fea!$"

ShellsTown_Text_NinoFin:
	.string "NIÑO: ¡De mayor quiero ser pirata\n"
	.string "con tres espadas, como ZORO!$"

ShellsTown_Text_PatioZoro:
	.string "Por encima del muro se ve el\n"
	.string "patio de tierra...\p"
	.string "Un hombre de pelo verde está\n"
	.string "atado a un poste: es ZORO.$"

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
