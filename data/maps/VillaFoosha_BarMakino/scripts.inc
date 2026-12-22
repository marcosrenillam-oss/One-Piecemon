@ =====================================================================
@ Bar de Makino (Villa Foosha) - Prólogo, escena 1
@ VAR_OP_PROLOGO = 0: narración, Shanks, la Fruta Goma Goma y Higuma
@ =====================================================================

VillaFoosha_BarMakino_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, VillaFoosha_BarMakino_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, VillaFoosha_BarMakino_OnFrame
	.byte 0

VillaFoosha_BarMakino_OnTransition:
	setrespawn HEAL_LOCATION_VILLA_FOOSHA
	setflag FLAG_OP_HIDE_BAR_HIGUMA
	call_if_ne VAR_OP_PROLOGO, 0, VillaFoosha_BarMakino_EventScript_HideCrew
	call_if_eq VAR_OP_PROLOGO, 0, VillaFoosha_BarMakino_EventScript_ShowCrew
	call VillaFoosha_BarMakino_EventScript_ShowMakino
	end

VillaFoosha_BarMakino_EventScript_HideCrew::
	setflag FLAG_OP_HIDE_BAR_CREW
	return

VillaFoosha_BarMakino_EventScript_ShowCrew::
	clearflag FLAG_OP_HIDE_BAR_CREW
	return

VillaFoosha_BarMakino_EventScript_ShowMakino::
	clearflag FLAG_OP_HIDE_BAR_MAKINO
	return

VillaFoosha_BarMakino_OnFrame:
#if OP_VITRINA
	map_script_2 VAR_OP_PROLOGO, 0, OP_Vitrina_EventScript
#endif
	map_script_2 VAR_OP_PROLOGO, 0, VillaFoosha_BarMakino_EventScript_Prologo
	.2byte 0

VillaFoosha_BarMakino_EventScript_Prologo::
	lockall
	@ Mientras el resto de la villa no existe aún en la historia, preparamos las banderas
	setflag FLAG_OP_HIDE_FOOSHA_SHANKS
	setflag FLAG_OP_HIDE_FOOSHA_SEA_KING
	setflag FLAG_OP_HIDE_FOOSHA_MAKINO
	setflag FLAG_OP_HIDE_FOOSHA_BOAT
	msgbox VillaFoosha_BarMakino_Text_Narracion, MSGBOX_DEFAULT
	closemessage
	delay 20
	@ --- Luffy quiere ser pirata ---
	msgbox VillaFoosha_BarMakino_Text_LuffyLlevame, MSGBOX_DEFAULT
	applymovement LOCALID_BAR_SHANKS, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	msgbox VillaFoosha_BarMakino_Text_ShanksRie, MSGBOX_DEFAULT
	applymovement LOCALID_BAR_LUCKY_ROUX, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	msgbox VillaFoosha_BarMakino_Text_LuckyRoux, MSGBOX_DEFAULT
	applymovement LOCALID_BAR_YASOPP, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	msgbox VillaFoosha_BarMakino_Text_Yasopp, MSGBOX_DEFAULT
	msgbox VillaFoosha_BarMakino_Text_ShanksZumo, MSGBOX_DEFAULT
	msgbox VillaFoosha_BarMakino_Text_LuffyEnfadado, MSGBOX_DEFAULT
	@ --- La cicatriz bajo el ojo ---
	msgbox VillaFoosha_BarMakino_Text_LuffyMirad, MSGBOX_DEFAULT
	closemessage
	showmonpic SPECIES_OP_NAVAJA_ESCENA, 10, 3
	playse SE_M_CUT
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 6
	setvar VAR_0x8007, 3
	special ShakeCamera
	waitstate
	msgbox VillaFoosha_BarMakino_Text_Cicatriz, MSGBOX_DEFAULT
	hidemonpic
	closemessage
	playse SE_PIN
	applymovement LOCALID_BAR_SHANKS, Common_Movement_ExclamationMark
	applymovement LOCALID_BAR_MAKINO, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox VillaFoosha_BarMakino_Text_ShanksIdiota, MSGBOX_DEFAULT
	msgbox VillaFoosha_BarMakino_Text_LuffyDuele, MSGBOX_DEFAULT
	msgbox VillaFoosha_BarMakino_Text_MakinoTirita, MSGBOX_DEFAULT
	closemessage
	@ --- La fruta ---
	applymovement LOCALID_PLAYER, VillaFoosha_BarMakino_Movement_LuffyAlCofre
	waitmovement 0
	playse SE_M_HEAL_BELL
	showmonpic SPECIES_OP_FRUTA_GOMA, 10, 3
	msgbox VillaFoosha_BarMakino_Text_Fruta, MSGBOX_DEFAULT
	hidemonpic
	playse SE_M_BITE
	waitse
	msgbox VillaFoosha_BarMakino_Text_FrutaComida, MSGBOX_DEFAULT
	closemessage
	playse SE_PIN
	applymovement LOCALID_BAR_SHANKS, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_BAR_SHANKS, Common_Movement_FaceUp
	waitmovement 0
	msgbox VillaFoosha_BarMakino_Text_ShanksFruta, MSGBOX_DEFAULT
	applymovement LOCALID_PLAYER, Common_Movement_FaceDown
	waitmovement 0
	playse SE_M_DIZZY_PUNCH
	showmonpic SPECIES_OP_LUFFY_GOMA, 10, 3
	setvar VAR_0x8004, 2
	setvar VAR_0x8005, 0
	setvar VAR_0x8006, 8
	setvar VAR_0x8007, 2
	special ShakeCamera
	waitstate
	msgbox VillaFoosha_BarMakino_Text_LuffyGoma, MSGBOX_DEFAULT
	hidemonpic
	closemessage
	delay 20
	@ --- Llegan los bandidos de Higuma ---
	playse SE_DOOR
	clearflag FLAG_OP_HIDE_BAR_HIGUMA
	addobject LOCALID_BAR_HIGUMA
	addobject LOCALID_BAR_BANDIDO_1
	addobject LOCALID_BAR_BANDIDO_2
	playbgm MUS_ENCOUNTER_MAGMA, FALSE
	applymovement LOCALID_BAR_HIGUMA, VillaFoosha_BarMakino_Movement_HigumaEntra
	applymovement LOCALID_BAR_BANDIDO_1, VillaFoosha_BarMakino_Movement_BandidoEntra
	applymovement LOCALID_BAR_BANDIDO_2, VillaFoosha_BarMakino_Movement_BandidoEntra
	waitmovement LOCALID_BAR_HIGUMA
	waitmovement LOCALID_BAR_BANDIDO_2
	msgbox VillaFoosha_BarMakino_Text_HigumaSake, MSGBOX_DEFAULT
	msgbox VillaFoosha_BarMakino_Text_MakinoNoHay, MSGBOX_DEFAULT
	applymovement LOCALID_BAR_SHANKS, Common_Movement_FaceDown
	waitmovement 0
	msgbox VillaFoosha_BarMakino_Text_ShanksBotella, MSGBOX_DEFAULT
	closemessage
	playse SE_GLASS_FLUTE
	applymovement LOCALID_BAR_HIGUMA, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	playse SE_BANG
	msgbox VillaFoosha_BarMakino_Text_HigumaRompe, MSGBOX_DEFAULT
	msgbox VillaFoosha_BarMakino_Text_ShanksSeRie, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_BAR_HIGUMA, VillaFoosha_BarMakino_Movement_HigumaSale
	applymovement LOCALID_BAR_BANDIDO_1, VillaFoosha_BarMakino_Movement_BandidoSale
	applymovement LOCALID_BAR_BANDIDO_2, VillaFoosha_BarMakino_Movement_BandidoSale
	waitmovement LOCALID_BAR_HIGUMA
	waitmovement LOCALID_BAR_BANDIDO_2
	playse SE_DOOR
	removeobject LOCALID_BAR_HIGUMA
	removeobject LOCALID_BAR_BANDIDO_1
	removeobject LOCALID_BAR_BANDIDO_2
	setflag FLAG_OP_HIDE_BAR_HIGUMA
	fadedefaultbgm
	msgbox VillaFoosha_BarMakino_Text_TripulacionRie, MSGBOX_DEFAULT
	applymovement LOCALID_BAR_SHANKS, Common_Movement_FaceUp
	waitmovement 0
	msgbox VillaFoosha_BarMakino_Text_LuffyCobarde, MSGBOX_DEFAULT
	msgbox VillaFoosha_BarMakino_Text_ShanksSonrie, MSGBOX_DEFAULT
	closemessage
	@ --- Pasan unos días ---
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_BAR_SHANKS
	removeobject LOCALID_BAR_BENN
	removeobject LOCALID_BAR_LUCKY_ROUX
	removeobject LOCALID_BAR_YASOPP
	removeobject LOCALID_BAR_MARINERO
	removeobject LOCALID_BAR_VIGIA
	removeobject LOCALID_BAR_ARTILLERO
	removeobject LOCALID_BAR_GRUMETE
	setflag FLAG_OP_HIDE_BAR_CREW
	msgbox VillaFoosha_BarMakino_Text_DiasDespues, MSGBOX_DEFAULT
	closemessage
	setvar VAR_OP_PROLOGO, 1
	fadescreen FADE_FROM_BLACK
	releaseall
	end

VillaFoosha_BarMakino_Movement_LuffyAlCofre:
	face_up
	delay_16
	step_end

VillaFoosha_BarMakino_Movement_HigumaEntra:
	walk_up
	walk_up
	walk_up
	step_end

VillaFoosha_BarMakino_Movement_BandidoEntra:
	delay_16
	walk_up
	walk_up
	step_end

VillaFoosha_BarMakino_Movement_HigumaSale:
	walk_down
	walk_down
	walk_down
	step_end

VillaFoosha_BarMakino_Movement_BandidoSale:
	walk_down
	walk_down
	step_end

@ ---------------------- NPCs normales ----------------------

VillaFoosha_BarMakino_EventScript_Makino::
	lock
	faceplayer
	goto_if_ge VAR_OP_PROLOGO, 3, VillaFoosha_BarMakino_EventScript_MakinoCura
	msgbox VillaFoosha_BarMakino_Text_MakinoNino, MSGBOX_DEFAULT
	release
	end

VillaFoosha_BarMakino_EventScript_MakinoCura::
	msgbox VillaFoosha_BarMakino_Text_MakinoDescansa, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox VillaFoosha_BarMakino_Text_MakinoListo, MSGBOX_DEFAULT
	call_if_eq VAR_OP_PROLOGO, 4, VillaFoosha_BarMakino_EventScript_MakinoPuerto
	release
	end

VillaFoosha_BarMakino_EventScript_MakinoPuerto::
	msgbox VillaFoosha_BarMakino_Text_MakinoPuerto, MSGBOX_DEFAULT
	return

VillaFoosha_BarMakino_EventScript_Shanks::
	msgbox VillaFoosha_BarMakino_Text_ShanksNPC, MSGBOX_NPC
	end

@ ---------------------------- Textos ----------------------------

VillaFoosha_BarMakino_Text_Narracion:
	.string "Riqueza, fama, poder...\p"
	.string "Gol D. Roger, el Rey de los Piratas,\n"
	.string "lo consiguió todo en este mundo.\p"
	.string "Sus últimas palabras antes de\n"
	.string "morir lanzaron a todos al mar:\p"
	.string "“¿Mi tesoro? Si lo queréis, es\n"
	.string "vuestro. ¡Buscadlo! ¡Lo dejé todo\l"
	.string "en ese lugar!”\p"
	.string "Así comenzó la Gran Era\n"
	.string "de los Piratas...\p"
	.string "EAST BLUE. VILLA FOOSHA.\n"
	.string "Hace muchos años...$"

VillaFoosha_BarMakino_Text_LuffyLlevame:
	.string "LUFFY: ¡SHANKS! ¡Llévame contigo\n"
	.string "en tu próximo viaje!\p"
	.string "¡Ya no soy un crío! ¡Quiero ser\n"
	.string "pirata como vosotros!$"

VillaFoosha_BarMakino_Text_ShanksRie:
	.string "SHANKS: ¡Ja, ja, ja! ¿Tú, pirata?\n"
	.string "Si solo tienes siete años.\p"
	.string "Ser pirata no es un juego, LUFFY.$"

VillaFoosha_BarMakino_Text_LuckyRoux:
	.string "LUCKY ROUX: ¡Ñam! Venga, capitán,\n"
	.string "el chaval tiene agallas...$"

VillaFoosha_BarMakino_Text_Yasopp:
	.string "YASOPP: ¡Un pirata necesita buena\n"
	.string "puntería! ¿Sabes disparar, LUFFY?$"

VillaFoosha_BarMakino_Text_ShanksZumo:
	.string "SHANKS: Toma, LUFFY, un zumito.\n"
	.string "Invita la casa.$"

VillaFoosha_BarMakino_Text_LuffyEnfadado:
	.string "LUFFY: ¡No te rías de mí! ¡Algún\n"
	.string "día seré un pirata mejor que tú!$"

VillaFoosha_BarMakino_Text_LuffyMirad:
	.string "LUFFY: ¡No soy ningún crío!\n"
	.string "¡Os lo voy a demostrar! ¡Mirad!$"

VillaFoosha_BarMakino_Text_Cicatriz:
	.string "¡LUFFY se clavó un cuchillo\n"
	.string "justo debajo del ojo!$"

VillaFoosha_BarMakino_Text_ShanksIdiota:
	.string "SHANKS: ¡¿Pero qué haces,\n"
	.string "pedazo de idiota?!$"

VillaFoosha_BarMakino_Text_LuffyDuele:
	.string "LUFFY: ¡Ja! ¡No me ha dolido nada!\p"
	.string ". . . . . .\n"
	.string "¡AAAAY, CÓMO DUELEEE!$"

VillaFoosha_BarMakino_Text_MakinoTirita:
	.string "MAKINO: ¡Ay, LUFFY! Te va a quedar\n"
	.string "cicatriz... Ven, que te curo.$"

VillaFoosha_BarMakino_Text_Fruta:
	.string "Hay un cofre en la barra...\n"
	.string "¡Dentro hay una fruta muy rara!\p"
	.string "LUFFY: Tengo hambre...\n"
	.string "¡Me la como!$"

VillaFoosha_BarMakino_Text_FrutaComida:
	.string "¡ÑAM! ¡ÑAM!\p"
	.string "LUFFY: ¡Puaj! ¡Qué asco!\n"
	.string "¡Sabe fatal!$"

VillaFoosha_BarMakino_Text_ShanksFruta:
	.string "SHANKS: ¡¿Te has comido ESO?!\p"
	.string "¡Era una Fruta del Diablo!\n"
	.string "¡La FRUTA GOMA GOMA!\p"
	.string "Ahora tu cuerpo es de goma...\n"
	.string "¡y nunca más podrás nadar!$"

VillaFoosha_BarMakino_Text_LuffyGoma:
	.string "LUFFY se estira la mejilla...\n"
	.string "¡BOIIING!\p"
	.string "LUFFY: ¡¿QUÉÉÉ?!\n"
	.string "¡Me estiro como un chicle!$"

VillaFoosha_BarMakino_Text_HigumaSake:
	.string "HIGUMA: Somos bandidos de la\n"
	.string "montaña. Queremos sake.\p"
	.string "Diez barriles. ¡Rápido!$"

VillaFoosha_BarMakino_Text_MakinoNoHay:
	.string "MAKINO: Lo siento mucho...\n"
	.string "Se nos ha acabado el sake.$"

VillaFoosha_BarMakino_Text_ShanksBotella:
	.string "SHANKS: Vaya, perdona. Nos lo\n"
	.string "hemos bebido todo nosotros.\p"
	.string "Toma, quédate esta botella.\n"
	.string "Aún no la he abierto.$"

VillaFoosha_BarMakino_Text_HigumaRompe:
	.string "¡CRASH! HIGUMA ha roto la botella\n"
	.string "en la cabeza de SHANKS.\p"
	.string "HIGUMA: ¡Mi recompensa es de ocho\n"
	.string "millones de berries, pirata!\p"
	.string "Una botella no basta para mí.\n"
	.string "¡Cobarde!$"

VillaFoosha_BarMakino_Text_ShanksSeRie:
	.string "SHANKS: Uy, se ha manchado todo.\n"
	.string "Lo siento, MAKINO. Lo limpio yo.\p"
	.string "HIGUMA: ¡Bah! Panda de gallinas.$"

VillaFoosha_BarMakino_Text_TripulacionRie:
	.string "BENN BECKMAN: ¡Ja, ja, ja!\n"
	.string "¡Menuda pinta, capitán!$"

VillaFoosha_BarMakino_Text_LuffyCobarde:
	.string "LUFFY: ¡¿Por qué no le has\n"
	.string "pegado?! ¡Eres un cobarde!\p"
	.string "¡Un pirata de verdad no deja que\n"
	.string "se rían de él!$"

VillaFoosha_BarMakino_Text_ShanksSonrie:
	.string "SHANKS: Solo era un poco de sake,\n"
	.string "LUFFY. No hace falta pelear.$"

VillaFoosha_BarMakino_Text_DiasDespues:
	.string "Unos días después, la tripulación\n"
	.string "del PELIRROJO salió a navegar...$"

VillaFoosha_BarMakino_Text_MakinoNino:
	.string "MAKINO: SHANKS y los suyos se\n"
	.string "han ido unos días al mar.\p"
	.string "No te metas en líos, LUFFY.$"

VillaFoosha_BarMakino_Text_MakinoDescansa:
	.string "MAKINO: ¡LUFFY! Siéntate y come\n"
	.string "algo, que te veo agotado.$"

VillaFoosha_BarMakino_Text_MakinoListo:
	.string "MAKINO: ¡Listo! Tu tripulación\n"
	.string "está como nueva.$"

VillaFoosha_BarMakino_Text_MakinoPuerto:
	.string "Ahora cierro el bar y bajo\n"
	.string "al puerto a despedirte, ¿vale?$"

VillaFoosha_BarMakino_Text_ShanksNPC:
	.string "SHANKS: ¿Qué pasa, LUFFY?$"

@ ------------- La tripulación de SHANKS en la fiesta -------------

VillaFoosha_BarMakino_EventScript_Marinero::
	msgbox VillaFoosha_BarMakino_Text_Marinero, MSGBOX_NPC
	end

VillaFoosha_BarMakino_EventScript_Vigia::
	msgbox VillaFoosha_BarMakino_Text_Vigia, MSGBOX_NPC
	end

VillaFoosha_BarMakino_EventScript_Artillero::
	msgbox VillaFoosha_BarMakino_Text_Artillero, MSGBOX_NPC
	end

VillaFoosha_BarMakino_EventScript_Grumete::
	msgbox VillaFoosha_BarMakino_Text_Grumete, MSGBOX_NPC
	end

VillaFoosha_BarMakino_Text_Marinero:
	.string "MARINERO: ¡Otra ronda para todos!\n"
	.string "¡Invita el capitán!\p"
	.string "¿Tú? ¿Pirata? ¡Ja, ja, ja!\n"
	.string "Primero aprende a nadar, chaval.$"

VillaFoosha_BarMakino_Text_Vigia:
	.string "VIGÍA: Desde la cofa del RED FORCE\n"
	.string "se ve todo el EAST BLUE.\p"
	.string "Hoy no hay ni una nube...\n"
	.string "ni un barco de la MARINA.$"

VillaFoosha_BarMakino_Text_Artillero:
	.string "ARTILLERO: Con los cañones del\n"
	.string "RED FORCE hundo cualquier cosa.\p"
	.string "Pero el capitán dice que en tierra\n"
	.string "nada de pólvora. ¡Solo grog!$"

VillaFoosha_BarMakino_Text_Grumete:
	.string "GRUMETE: Yo entré en la tripulación\n"
	.string "fregando la cubierta.\p"
	.string "¡Si te portas bien, a lo mejor\n"
	.string "el capitán te deja subir a bordo!$"
