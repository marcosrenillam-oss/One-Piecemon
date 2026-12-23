@ =====================================================================
@ Isla de Alvida - Fase 2, escena 1 (KOBY y la capitana ALVIDA)
@ VAR_OP_FASE2 = 0: al pisar la orilla, LUFFY se coloca en el claro
@ VAR_OP_FASE2 = 1: KOBY, la banda de ALVIDA y la capitana
@ =====================================================================

IslaAlvida_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, IslaAlvida_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, IslaAlvida_OnFrame
	.byte 0

IslaAlvida_OnTransition:
	setflag FLAG_OP_HIDE_ALVIDA_KOBY
	setflag FLAG_OP_HIDE_ALVIDA_CREW
	setflag FLAG_OP_HIDE_ALVIDA_ALVIDA
	call_if_eq VAR_OP_FASE2, 1, IslaAlvida_EventScript_MostrarEscena
	end

IslaAlvida_EventScript_MostrarEscena::
	clearflag FLAG_OP_HIDE_ALVIDA_KOBY
	clearflag FLAG_OP_HIDE_ALVIDA_CREW
	clearflag FLAG_OP_HIDE_ALVIDA_ALVIDA
	return

IslaAlvida_OnFrame:
	map_script_2 VAR_OP_FASE2, 1, IslaAlvida_EventScript_Escena
	.2byte 0

@ ------------------- Desembarco: LUFFY pisa la isla -------------------

IslaAlvida_EventScript_Desembarco::
	lockall
	msgbox IslaAlvida_Text_Tierra, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	setvar VAR_OP_FASE2, 1
	warpsilent MAP_ISLA_ALVIDA, 18, 13
	waitstate
	releaseall
	end

@ ------------------- Escena: KOBY y ALVIDA -------------------

IslaAlvida_EventScript_Escena::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	msgbox IslaAlvida_Text_DondeEstoy, MSGBOX_DEFAULT
	closemessage
	playse SE_PIN
	applymovement LOCALID_ALVIDA_KOBY, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ALVIDA_KOBY, IslaAlvida_Movement_KobyViene
	waitmovement 0
	msgbox IslaAlvida_Text_Koby1, MSGBOX_DEFAULT
	msgbox IslaAlvida_Text_Luffy1, MSGBOX_DEFAULT
	msgbox IslaAlvida_Text_Koby2, MSGBOX_DEFAULT
	msgbox IslaAlvida_Text_Luffy2, MSGBOX_DEFAULT
	msgbox IslaAlvida_Text_Koby3, MSGBOX_DEFAULT
	closemessage
	@ --- llega la banda de ALVIDA ---
	playbgm MUS_ENCOUNTER_MAGMA, FALSE
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	applymovement LOCALID_ALVIDA_HEPPOKO, IslaAlvida_Movement_Banda
	applymovement LOCALID_ALVIDA_PEPPOKO, IslaAlvida_Movement_Banda
	applymovement LOCALID_ALVIDA_POPPOKO, IslaAlvida_Movement_Banda
	waitmovement LOCALID_ALVIDA_POPPOKO
	msgbox IslaAlvida_Text_Banda1, MSGBOX_DEFAULT
	applymovement LOCALID_ALVIDA_KOBY, Common_Movement_FaceRight
	waitmovement 0
	msgbox IslaAlvida_Text_Luffy3, MSGBOX_DEFAULT
	closemessage
	op_combate SPECIES_OP_HEPPOKO, 4
	msgbox IslaAlvida_Text_Banda2, MSGBOX_DEFAULT
	closemessage
	op_combate SPECIES_OP_PEPPOKO, 4
	msgbox IslaAlvida_Text_Banda3, MSGBOX_DEFAULT
	closemessage
	op_combate SPECIES_OP_POPPOKO, 5
	msgbox IslaAlvida_Text_Banda4, MSGBOX_DEFAULT
	closemessage
	@ --- la capitana en persona ---
	playse SE_M_STRENGTH
	applymovement LOCALID_ALVIDA_ALVIDA, IslaAlvida_Movement_Alvida
	waitmovement 0
	msgbox IslaAlvida_Text_Alvida1, MSGBOX_DEFAULT
	applymovement LOCALID_ALVIDA_KOBY, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox IslaAlvida_Text_Koby4, MSGBOX_DEFAULT
	msgbox IslaAlvida_Text_Luffy4, MSGBOX_DEFAULT
	msgbox IslaAlvida_Text_Koby5, MSGBOX_DEFAULT
	applymovement LOCALID_ALVIDA_ALVIDA, IslaAlvida_Movement_Enfado
	waitmovement 0
	msgbox IslaAlvida_Text_Alvida2, MSGBOX_DEFAULT
	msgbox IslaAlvida_Text_Luffy5, MSGBOX_DEFAULT
	closemessage
	op_combate SPECIES_OP_ALVIDA, 5
	@ --- ALVIDA sale volando ---
	msgbox IslaAlvida_Text_GomaPistola, MSGBOX_DEFAULT
	closemessage
	playse SE_M_MEGA_KICK
	applymovement LOCALID_ALVIDA_ALVIDA, IslaAlvida_Movement_SaleVolando
	waitmovement 0
	removeobject LOCALID_ALVIDA_ALVIDA
	msgbox IslaAlvida_Text_Volando, MSGBOX_DEFAULT
	msgbox IslaAlvida_Text_Banda5, MSGBOX_DEFAULT
	msgbox IslaAlvida_Text_Luffy6, MSGBOX_DEFAULT
	msgbox IslaAlvida_Text_Banda6, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_ALVIDA_HEPPOKO, IslaAlvida_Movement_Huyen
	applymovement LOCALID_ALVIDA_PEPPOKO, IslaAlvida_Movement_Huyen
	applymovement LOCALID_ALVIDA_POPPOKO, IslaAlvida_Movement_Huyen
	waitmovement LOCALID_ALVIDA_POPPOKO
	removeobject LOCALID_ALVIDA_HEPPOKO
	removeobject LOCALID_ALVIDA_PEPPOKO
	removeobject LOCALID_ALVIDA_POPPOKO
	fadedefaultbgm
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	msgbox IslaAlvida_Text_Koby6, MSGBOX_DEFAULT
	msgbox IslaAlvida_Text_Luffy7, MSGBOX_DEFAULT
	msgbox IslaAlvida_Text_Koby7, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_ALVIDA_KOBY
	special HealPlayerParty
	setvar VAR_OP_FASE2, 2
	fadescreen FADE_FROM_BLACK
	msgbox IslaAlvida_Text_RumboNorte, MSGBOX_DEFAULT
	closemessage
	releaseall
	end

IslaAlvida_Movement_KobyViene:
	walk_right
	walk_right
	walk_right
	walk_down
	face_right
	step_end

IslaAlvida_Movement_Banda:
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

IslaAlvida_Movement_Alvida:
	walk_slow_left
	walk_slow_left
	walk_slow_left
	walk_slow_left
	walk_slow_left
	walk_slow_left
	walk_slow_left
	walk_slow_left
	step_end

IslaAlvida_Movement_Enfado:
	jump_in_place_left
	jump_in_place_left
	step_end

IslaAlvida_Movement_SaleVolando:
	jump_right
	jump_2_right
	jump_2_right
	set_invisible
	step_end

IslaAlvida_Movement_Huyen:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	step_end

@ ------------------- Carteles -------------------

IslaAlvida_EventScript_Cartel::
	msgbox IslaAlvida_Text_Cartel, MSGBOX_SIGN
	end

IslaAlvida_EventScript_BoteCoby::
	goto_if_ge VAR_OP_FASE2, 2, IslaAlvida_EventScript_BoteVacio
	msgbox IslaAlvida_Text_BoteCoby, MSGBOX_SIGN
	end

IslaAlvida_EventScript_BoteVacio::
	msgbox IslaAlvida_Text_BoteVacio, MSGBOX_SIGN
	end

IslaAlvida_EventScript_Muelle::
	msgbox IslaAlvida_Text_Muelle, MSGBOX_SIGN
	end

@ ------------------- Piratas de ALVIDA (combate opcional) -------------------

IslaAlvida_EventScript_PirataA::
	op_rival FLAG_OP_F2_PIRATA_A, SPECIES_OP_PIRATA_A, 5, IslaAlvida_Text_PirataA, IslaAlvida_Text_PirataAFin

IslaAlvida_EventScript_PirataB::
	op_rival FLAG_OP_F2_PIRATA_B, SPECIES_OP_PIRATA_B, 5, IslaAlvida_Text_PirataB, IslaAlvida_Text_PirataBFin

IslaAlvida_EventScript_PirataC::
	op_rival FLAG_OP_F2_PIRATA_C, SPECIES_OP_PIRATA_C, 6, IslaAlvida_Text_PirataC, IslaAlvida_Text_PirataCFin

IslaAlvida_EventScript_PirataD::
	op_rival FLAG_OP_F2_PIRATA_D, SPECIES_OP_PIRATA_D, 6, IslaAlvida_Text_PirataD, IslaAlvida_Text_PirataDFin

@ ------------------- Textos -------------------

IslaAlvida_Text_Tierra:
	.string "¡Tierra a la vista!\n"
	.string "LUFFY salta de la balsa...$"

IslaAlvida_Text_DondeEstoy:
	.string "LUFFY: ¡Uf! Ese remolino me ha\n"
	.string "traído hasta aquí...\p"
	.string "¿Dónde estoy? ¡Tengo un hambre\n"
	.string "que me muero!$"

IslaAlvida_Text_Koby1:
	.string "¿?: ¡¿Q-quién eres?!\p"
	.string "¡No hables tan alto! Si te oyen\n"
	.string "los piratas de ALVIDA...$"

IslaAlvida_Text_Luffy1:
	.string "LUFFY: Soy LUFFY. ¿Y tú?\n"
	.string "¿También eres un pirata?$"

IslaAlvida_Text_Koby2:
	.string "KOBY: Me llamo KOBY...\p"
	.string "Hace dos años me subí al barco\n"
	.string "equivocado... ¡el de ALVIDA!\p"
	.string "Desde entonces soy su grumete.\n"
	.string "Pero yo quiero ser... ¡marine!\p"
	.string "Llevo meses construyendo ese bote\n"
	.string "a escondidas para escapar...$"

IslaAlvida_Text_Luffy2:
	.string "LUFFY: ¡Pues escápate!\p"
	.string "Yo voy a ser el REY DE LOS\n"
	.string "PIRATAS. ¡Shishishi!$"

IslaAlvida_Text_Koby3:
	.string "KOBY: ¡¿El REY DE LOS PIRATAS?!\n"
	.string "¡¿Te has vuelto loco?!\p"
	.string "¡Eso es imposible! ¡Para eso\n"
	.string "tendrías que conseguir el ONE...$"

IslaAlvida_Text_Banda1:
	.string "HEPPOKO: ¡KOBY! ¿Con quién estás\n"
	.string "hablando, inútil?\p"
	.string "PEPPOKO: ¡Un intruso!\p"
	.string "POPPOKO: ¡La capitana ALVIDA nos\n"
	.string "cortará la cabeza! ¡A por él!$"

IslaAlvida_Text_Luffy3:
	.string "LUFFY: ¡KOBY, quédate detrás!\n"
	.string "¡Esto lo arreglo yo!$"

IslaAlvida_Text_Banda2:
	.string "HEPPOKO: ¡Uaaah! ¡Se estira!\n"
	.string "PEPPOKO: ¡Ahora me toca a mí!$"

IslaAlvida_Text_Banda3:
	.string "PEPPOKO: ¡Es de goma!\n"
	.string "POPPOKO: ¡Quita, que voy yo!$"

IslaAlvida_Text_Banda4:
	.string "POPPOKO: ¡No puede ser...!\p"
	.string "LOS TRES: ¡¡CAPITANA ALVIDA!!\n"
	.string "¡¡SOCORROOO!!$"

IslaAlvida_Text_Alvida1:
	.string "ALVIDA: ¿Quién se atreve a armar\n"
	.string "este escándalo en mi isla?\p"
	.string "KOBY... Dime una cosa.\p"
	.string "¿Quién es la mujer más bella de\n"
	.string "todos los mares?$"

IslaAlvida_Text_Koby4:
	.string "KOBY: ¡E-esto...! ¡Es usted,\n"
	.string "capitana ALVIDA, por supuesto!$"

IslaAlvida_Text_Luffy4:
	.string "LUFFY: ¿Quién es esta vieja gorda\n"
	.string "y fea, KOBY?$"

IslaAlvida_Text_Koby5:
	.string "KOBY: ...\p"
	.string "¡Pues sí! ¡¡Es una vieja gorda y\n"
	.string "fea!! ¡¡Yo me voy a unir a la\l"
	.string "MARINA y la voy a detener!!$"

IslaAlvida_Text_Alvida2:
	.string "ALVIDA: ¡¡¿QUÉ HAS DICHO?!!\n"
	.string "¡Os voy a aplastar a los dos!$"

IslaAlvida_Text_Luffy5:
	.string "LUFFY: ¡Bien dicho, KOBY!\n"
	.string "¡Ahora déjamela a mí!$"

IslaAlvida_Text_GomaPistola:
	.string "LUFFY: ¡¡GOMU GOMU NO...\n"
	.string "PISTOLA!!$"

IslaAlvida_Text_Volando:
	.string "¡¡ALVIDA sale volando por los\n"
	.string "aires hasta perderse de vista!!$"

IslaAlvida_Text_Banda5:
	.string "HEPPOKO: ¡La... la capitana!\n"
	.string "PEPPOKO: ¡Ha volado!$"

IslaAlvida_Text_Luffy6:
	.string "LUFFY: ¡Eh, vosotros! KOBY quiere\n"
	.string "unirse a la MARINA.\p"
	.string "¡Dejadle marchar y que se lleve\n"
	.string "su bote!$"

IslaAlvida_Text_Banda6:
	.string "LOS TRES: ¡S-sí, señor!\n"
	.string "¡Lo que usted diga, señor!$"

IslaAlvida_Text_Koby6:
	.string "KOBY: ¡LUFFY... gracias!\p"
	.string "Por primera vez en mi vida he\n"
	.string "dicho lo que pensaba.$"

IslaAlvida_Text_Luffy7:
	.string "LUFFY: ¡Shishishi! ¿Y adónde\n"
	.string "vamos ahora?$"

IslaAlvida_Text_Koby7:
	.string "KOBY: Al norte está SHELLS TOWN.\n"
	.string "¡Allí hay una base de la MARINA!\p"
	.string "Y dicen que allí tienen preso a\n"
	.string "ZORO, el cazador de piratas...$"

IslaAlvida_Text_RumboNorte:
	.string "KOBY se sube a la balsa con LUFFY.\p"
	.string "Rumbo al norte: ¡a SHELLS TOWN!$"

IslaAlvida_Text_Cartel:
	.string "ISLA DE ALVIDA\p"
	.string "¡PROHIBIDO EL PASO!\n"
	.string "Territorio de la capitana ALVIDA,\p"
	.string "la mujer más bella de los mares.$"

IslaAlvida_Text_BoteCoby:
	.string "Un bote a medio construir,\n"
	.string "escondido entre los árboles.\p"
	.string "Alguien lleva mucho tiempo\n"
	.string "trabajando en él a escondidas...$"

IslaAlvida_Text_BoteVacio:
	.string "Aquí estaba el bote de KOBY.\n"
	.string "Solo quedan virutas de madera.$"

IslaAlvida_Text_Muelle:
	.string "Aquí fondea el barco de la\n"
	.string "capitana ALVIDA.\p"
	.string "Hay barriles y cajas de víveres\n"
	.string "listos para subir a bordo.$"

IslaAlvida_Text_PirataA:
	.string "PIRATA: ¡Este muelle es de la\n"
	.string "capitana ALVIDA! ¡Lárgate!$"

IslaAlvida_Text_PirataAFin:
	.string "PIRATA: ¡Vale, vale! ¡Me quedo\n"
	.string "aquí vigilando los barriles!$"

IslaAlvida_Text_PirataB:
	.string "PIRATA: ¿Un chaval con sombrero\n"
	.string "de paja? ¡Tú no eres de aquí!$"

IslaAlvida_Text_PirataBFin:
	.string "PIRATA: Pegas más fuerte que la\n"
	.string "maza de la capitana...$"

IslaAlvida_Text_PirataC:
	.string "PIRATA: Estoy de guardia en la\n"
	.string "playa. ¡Nadie pasa sin pelear!$"

IslaAlvida_Text_PirataCFin:
	.string "PIRATA: Creo que voy a cambiar\n"
	.string "de oficio... ¡Pescador, quizá!$"

IslaAlvida_Text_PirataD:
	.string "PIRATA: ¡Ja! ¡Otro grumete para\n"
	.string "fregar la cubierta!$"

IslaAlvida_Text_PirataDFin:
	.string "PIRATA: Tú no eres un grumete...\n"
	.string "¡Eres un monstruo de goma!$"
