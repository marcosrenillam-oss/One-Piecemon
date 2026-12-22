@ =====================================================================
@ Villa Foosha (exterior) - Prólogo, escenas 2, 3 y 5
@ VAR_OP_PROLOGO = 1: Higuma en la villa
@ VAR_OP_PROLOGO = 2: la orilla (Señor de la Costa, el brazo, el sombrero)
@ VAR_OP_PROLOGO = 4: despedida, combate y partida en balsa
@ =====================================================================

VillaFoosha_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, VillaFoosha_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, VillaFoosha_OnFrame
	.byte 0

VillaFoosha_OnTransition:
	setflag FLAG_OP_HIDE_FOOSHA_HIGUMA
	setflag FLAG_OP_HIDE_FOOSHA_SHANKS
	setflag FLAG_OP_HIDE_FOOSHA_SEA_KING
	setflag FLAG_OP_HIDE_FOOSHA_MAKINO
	setflag FLAG_OP_HIDE_FOOSHA_BOAT
	setflag FLAG_OP_HIDE_FOOSHA_RED_FORCE
	call_if_lt VAR_OP_PROLOGO, 3, VillaFoosha_EventScript_MostrarBarco
	call_if_eq VAR_OP_PROLOGO, 1, VillaFoosha_EventScript_MostrarHiguma
	call_if_eq VAR_OP_PROLOGO, 2, VillaFoosha_EventScript_MostrarOrilla
	call_if_eq VAR_OP_PROLOGO, 4, VillaFoosha_EventScript_MostrarDespedida
	call_if_eq VAR_OP_PROLOGO, 4, VillaFoosha_EventScript_MostrarBote
	end

VillaFoosha_EventScript_MostrarHiguma::
	clearflag FLAG_OP_HIDE_FOOSHA_HIGUMA
	return

VillaFoosha_EventScript_MostrarBarco::
	clearflag FLAG_OP_HIDE_FOOSHA_RED_FORCE
	return

VillaFoosha_EventScript_MostrarOrilla::
	clearflag FLAG_OP_HIDE_FOOSHA_SHANKS
	clearflag FLAG_OP_HIDE_FOOSHA_SEA_KING
	return

VillaFoosha_EventScript_MostrarDespedida::
	clearflag FLAG_OP_HIDE_FOOSHA_MAKINO
	clearflag FLAG_OP_HIDE_FOOSHA_SEA_KING
	return

VillaFoosha_EventScript_MostrarBote::
	clearflag FLAG_OP_HIDE_FOOSHA_BOAT
	return

VillaFoosha_OnFrame:
	map_script_2 VAR_OP_PROLOGO, 1, VillaFoosha_EventScript_Higuma
	map_script_2 VAR_OP_PROLOGO, 2, VillaFoosha_EventScript_Orilla
	.2byte 0

@ ------------------- Escena 2: Higuma en la villa -------------------

VillaFoosha_EventScript_Higuma::
	lockall
	playbgm MUS_ENCOUNTER_MAGMA, FALSE
	applymovement LOCALID_FOOSHA_HIGUMA, Common_Movement_FaceUp
	waitmovement 0
	msgbox VillaFoosha_Text_HigumaInsulta, MSGBOX_DEFAULT
	playse SE_PIN
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox VillaFoosha_Text_LuffyRetira, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, VillaFoosha_Movement_LuffyAtaca
	waitmovement 0
	playse SE_M_COMET_PUNCH
	waitse
	msgbox VillaFoosha_Text_HigumaAgarra, MSGBOX_DEFAULT
	closemessage
	addobject LOCALID_FOOSHA_MAKINO_PUEBLO
	playse SE_DOOR
	applymovement LOCALID_FOOSHA_MAKINO_PUEBLO, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox VillaFoosha_Text_MakinoGrita, MSGBOX_DEFAULT
	closemessage
	addobject LOCALID_FOOSHA_SHANKS_PUEBLO
	addobject LOCALID_FOOSHA_BENN_PUEBLO
	applymovement LOCALID_FOOSHA_SHANKS_PUEBLO, VillaFoosha_Movement_ShanksLlega
	applymovement LOCALID_FOOSHA_BENN_PUEBLO, VillaFoosha_Movement_ShanksLlega
	waitmovement LOCALID_FOOSHA_SHANKS_PUEBLO
	waitmovement LOCALID_FOOSHA_BENN_PUEBLO
	applymovement LOCALID_FOOSHA_HIGUMA, Common_Movement_FaceLeft
	applymovement LOCALID_FOOSHA_BANDIDO_1, Common_Movement_FaceLeft
	applymovement LOCALID_FOOSHA_BANDIDO_2, Common_Movement_FaceLeft
	waitmovement 0
	msgbox VillaFoosha_Text_ShanksLlega, MSGBOX_DEFAULT
	closemessage
	playse SE_BANG
	waitse
	msgbox VillaFoosha_Text_BennDispara, MSGBOX_DEFAULT
	closemessage
	playse SE_M_SUPERSONIC
	fadescreen FADE_TO_WHITE
	removeobject LOCALID_FOOSHA_HIGUMA
	removeobject LOCALID_FOOSHA_BANDIDO_1
	removeobject LOCALID_FOOSHA_BANDIDO_2
	removeobject LOCALID_FOOSHA_SHANKS_PUEBLO
	removeobject LOCALID_FOOSHA_BENN_PUEBLO
	removeobject LOCALID_FOOSHA_MAKINO_PUEBLO
	setflag FLAG_OP_HIDE_FOOSHA_HIGUMA
	msgbox VillaFoosha_Text_BombaHumo, MSGBOX_DEFAULT
	closemessage
	setvar VAR_OP_PROLOGO, 2
	warpsilent MAP_VILLA_FOOSHA, 12, 25
	waitstate
	releaseall
	end

VillaFoosha_Movement_ShanksLlega:
	walk_right
	walk_right
	walk_right
	walk_right
	step_end

VillaFoosha_Movement_LuffyAtaca:
	walk_fast_down
	walk_in_place_faster_down
	walk_in_place_faster_down
	step_end

@ ---------- Escena 3: el Señor de la Costa, el brazo y el sombrero ----------

VillaFoosha_EventScript_Orilla::
	lockall
	playbgm MUS_ABNORMAL_WEATHER, FALSE
	msgbox VillaFoosha_Text_NarracionMar, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_OP_SENOR_COSTA, CRY_MODE_ENCOUNTER
	applymovement LOCALID_FOOSHA_SEA_KING, VillaFoosha_Movement_SeaKingAsomaLento
	waitmovement 0
	waitmoncry
	msgbox VillaFoosha_Text_MonstruoAtaca, MSGBOX_DEFAULT
	closemessage
	playse SE_M_BITE
	showmonpic SPECIES_OP_MORDISCO, 10, 3
	setvar VAR_0x8004, 3
	setvar VAR_0x8005, 3
	setvar VAR_0x8006, 10
	setvar VAR_0x8007, 3
	special ShakeCamera
	waitstate
	playse SE_M_VITAL_THROW2
	msgbox VillaFoosha_Text_Nyam, MSGBOX_DEFAULT
	hidemonpic
	closemessage
	delay 30
	msgbox VillaFoosha_Text_ShanksLargate, MSGBOX_DEFAULT
	closemessage
	playse SE_PIN
	applymovement LOCALID_FOOSHA_SEA_KING, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_FOOSHA_SEA_KING, VillaFoosha_Movement_SeaKingHuye
	waitmovement 0
	removeobject LOCALID_FOOSHA_SEA_KING
	msgbox VillaFoosha_Text_MonstruoHuye, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_FOOSHA_SHANKS, Common_Movement_FaceUp
	waitmovement 0
	msgbox VillaFoosha_Text_LuffyBrazo, MSGBOX_DEFAULT
	msgbox VillaFoosha_Text_ShanksBrazo, MSGBOX_DEFAULT
	msgbox VillaFoosha_Text_LuffyLlora, MSGBOX_DEFAULT
	closemessage
	@ --- La despedida ---
	fadescreen FADE_TO_BLACK
	msgbox VillaFoosha_Text_DiaDespedida, MSGBOX_DEFAULT
	closemessage
	playbgm MUS_SAILING, FALSE
	fadescreen FADE_FROM_BLACK
	msgbox VillaFoosha_Text_ShanksVienes, MSGBOX_DEFAULT
	msgbox VillaFoosha_Text_LuffyPromesa, MSGBOX_DEFAULT
	msgbox VillaFoosha_Text_ShanksSombrero, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_FOOSHA_SHANKS, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	showmonpic SPECIES_OP_SOMBRERO, 10, 3
	playfanfare MUS_OBTAIN_ITEM
	msgbox VillaFoosha_Text_RecibeSombrero, MSGBOX_DEFAULT
	waitfanfare
	hidemonpic
	msgbox VillaFoosha_Text_ShanksAdios, MSGBOX_DEFAULT
	msgbox VillaFoosha_Text_BennAdios, MSGBOX_DEFAULT
	msgbox VillaFoosha_Text_LuckyAdios, MSGBOX_DEFAULT
	msgbox VillaFoosha_Text_YasoppAdios, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_FOOSHA_SHANKS, Common_Movement_FaceDown
	waitmovement 0
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_FOOSHA_SHANKS
	setflag FLAG_OP_HIDE_FOOSHA_SHANKS
	setflag FLAG_OP_HIDE_FOOSHA_SEA_KING
	@ --- El RED FORCE zarpa del muelle ---
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, VillaFoosha_Movement_CamaraPuerto
	waitmovement 0
	fadescreen FADE_FROM_BLACK
	playse SE_SHIP
	applymovement LOCALID_FOOSHA_RED_FORCE, VillaFoosha_Movement_BarcoZarpa
	applymovement LOCALID_CAMERA, VillaFoosha_Movement_CamaraSigueBarco
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement LOCALID_FOOSHA_RED_FORCE
	waitmovement LOCALID_CAMERA
	msgbox VillaFoosha_Text_LuffyGrita, MSGBOX_DEFAULT
	msgbox VillaFoosha_Text_ShanksSeVa, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	special RemoveCameraObject
	removeobject LOCALID_FOOSHA_RED_FORCE
	setflag FLAG_OP_HIDE_FOOSHA_RED_FORCE
	msgbox VillaFoosha_Text_DiezAnos, MSGBOX_DEFAULT
	closemessage
	special OP_SetPlayerMale
	setvar VAR_OP_PROLOGO, 3
	warpsilent MAP_VILLA_FOOSHA_CASA_LUFFY, 3, 4
	waitstate
	releaseall
	end

VillaFoosha_Movement_CamaraPuerto:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_down
	walk_faster_down
	step_end

VillaFoosha_Movement_CamaraSigueBarco:
	delay_16
	delay_16
	walk_slow_right
	walk_slow_right
	walk_slow_right
	walk_slow_right
	walk_slow_right
	walk_slow_right
	step_end

VillaFoosha_Movement_BarcoZarpa:
	walk_slow_right
	walk_slow_right
	walk_slow_right
	walk_slow_right
	walk_slow_right
	walk_slow_right
	walk_slow_right
	walk_slow_right
	walk_slow_right
	walk_slow_right
	step_end

@ El rey marino sube nadando y se gira hacia la pantalla (vista de frente: ojos y colmillos)
VillaFoosha_Movement_SeaKingAsoma:
	jump_in_place_down
	jump_in_place_down
	step_end

VillaFoosha_Movement_SeaKingAsomaLento:
	walk_slow_up
	face_down
	step_end

VillaFoosha_Movement_SeaKingHuye:
	walk_down
	walk_down
	walk_down
	walk_down
	step_end

@ ------------- Escena 5: la despedida, el combate y la balsa -------------

VillaFoosha_EventScript_MakinoOrilla::
	lock
	faceplayer
	msgbox VillaFoosha_Text_MakinoAdios, MSGBOX_DEFAULT
	release
	end

VillaFoosha_EventScript_Bote::
	goto_if_lt VAR_OP_PROLOGO, 4, VillaFoosha_EventScript_BoteNoHay
	lock
	goto_if_ge VAR_OP_PROLOGO, 5, VillaFoosha_EventScript_BoteFinDemo
	msgbox VillaFoosha_Text_BotePregunta, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, VillaFoosha_EventScript_BoteNo
	closemessage
	playmoncry SPECIES_OP_SENOR_COSTA, CRY_MODE_ENCOUNTER
	applymovement LOCALID_FOOSHA_SEA_KING, VillaFoosha_Movement_SeaKingAsoma
	waitmovement 0
	waitmoncry
	playse SE_PIN
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox VillaFoosha_Text_VuelveMonstruo, MSGBOX_DEFAULT
	closemessage
	setwildbattle SPECIES_OP_SENOR_COSTA, 4
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, VillaFoosha_EventScript_GanaCombate
	msgbox VillaFoosha_Text_NoHuir, MSGBOX_DEFAULT
	applymovement LOCALID_FOOSHA_SEA_KING, Common_Movement_WalkDown
	waitmovement 0
	release
	end

VillaFoosha_EventScript_GanaCombate::
	removeobject LOCALID_FOOSHA_SEA_KING
	setflag FLAG_OP_HIDE_FOOSHA_SEA_KING
	msgbox VillaFoosha_Text_PistolaFinal, MSGBOX_DEFAULT
	msgbox VillaFoosha_Text_MakinoBuenViaje, MSGBOX_DEFAULT
	closemessage
	playbgm MUS_SAILING, FALSE
	msgbox VillaFoosha_Text_ReyPiratas, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	setvar VAR_OP_PROLOGO, 5
	setflag FLAG_OP_HIDE_FOOSHA_MAKINO
	removeobject LOCALID_FOOSHA_MAKINO_ORILLA
	msgbox VillaFoosha_Text_FinPrologo, MSGBOX_DEFAULT
	closemessage
	@ LUFFY se sube a la balsa y sale al mar (al aparecer sobre el agua, navega)
	setflag FLAG_OP_HIDE_FOOSHA_BOAT
	warpsilent MAP_VILLA_FOOSHA, 12, 29
	waitstate
	release
	end

VillaFoosha_EventScript_BoteNoHay::
	end

VillaFoosha_EventScript_BoteNo::
	msgbox VillaFoosha_Text_BoteNo, MSGBOX_DEFAULT
	release
	end

@ Después del prólogo: la balsa sigue en la orilla para volver a zarpar
VillaFoosha_EventScript_BoteFinDemo::
	msgbox VillaFoosha_Text_BoteFinDemo, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, VillaFoosha_EventScript_BoteNo
	closemessage
	setflag FLAG_OP_HIDE_FOOSHA_BOAT
	warpsilent MAP_VILLA_FOOSHA, 12, 29
	waitstate
	release
	end

@ ------------------------------- NPCs -------------------------------

VillaFoosha_EventScript_Alcalde::
	lock
	faceplayer
	goto_if_ge VAR_OP_PROLOGO, 3, VillaFoosha_EventScript_AlcaldeMayor
	msgbox VillaFoosha_Text_AlcaldeNino, MSGBOX_DEFAULT
	release
	end

VillaFoosha_EventScript_AlcaldeMayor::
	msgbox VillaFoosha_Text_AlcaldeMayor, MSGBOX_DEFAULT
	release
	end

VillaFoosha_EventScript_Aldeana::
	msgbox VillaFoosha_Text_Aldeana, MSGBOX_NPC
	end

VillaFoosha_EventScript_Nino::
	msgbox VillaFoosha_Text_Nino, MSGBOX_NPC
	end

VillaFoosha_EventScript_Pescador::
	msgbox VillaFoosha_Text_Pescador, MSGBOX_NPC
	end

VillaFoosha_EventScript_Molinera::
	msgbox VillaFoosha_Text_Molinera, MSGBOX_NPC
	end

VillaFoosha_EventScript_NinoCapitan::
	msgbox VillaFoosha_Text_NinoCapitan, MSGBOX_NPC
	end

VillaFoosha_EventScript_NinaGrumete::
	msgbox VillaFoosha_Text_NinaGrumete, MSGBOX_NPC
	end

VillaFoosha_EventScript_MarineroViejo::
	msgbox VillaFoosha_Text_MarineroViejo, MSGBOX_NPC
	end

VillaFoosha_EventScript_Chicken::
	msgbox VillaFoosha_Text_Chicken, MSGBOX_NPC
	end

VillaFoosha_EventScript_Hombre::
	msgbox VillaFoosha_Text_Hombre, MSGBOX_NPC
	end

VillaFoosha_EventScript_Pescador2::
	msgbox VillaFoosha_Text_Pescador2, MSGBOX_NPC
	end

VillaFoosha_EventScript_Cartel::
	msgbox VillaFoosha_Text_Cartel, MSGBOX_SIGN
	end

VillaFoosha_EventScript_CartelColubo::
	msgbox VillaFoosha_Text_CartelColubo, MSGBOX_SIGN
	end

@ ------------------------------ Textos ------------------------------

VillaFoosha_Text_HigumaInsulta:
	.string "HIGUMA: ¡Vaya, si es el mocoso\n"
	.string "del bar!\p"
	.string "¿Has visto la cara de tu amigo\n"
	.string "SHANKS? ¡Ja, ja! ¡Qué cobarde!\p"
	.string "Los piratas sois todos unos\n"
	.string "gallinas.$"

VillaFoosha_Text_LuffyRetira:
	.string "LUFFY: ¡Retira lo que has dicho!\n"
	.string "¡SHANKS no es ningún cobarde!$"

VillaFoosha_Text_HigumaAgarra:
	.string "¡LUFFY se lanza a por HIGUMA!\p"
	.string "HIGUMA: ¿Qué es esto? ¡Tus brazos\n"
	.string "se estiran como gomas!\p"
	.string "¡Ja! ¡Un monstruo de feria!\n"
	.string "Te voy a dar una lección...$"

VillaFoosha_Text_MakinoGrita:
	.string "MAKINO: ¡LUFFY! ¡Que alguien\n"
	.string "ayude! ¡Soltadlo, por favor!$"

VillaFoosha_Text_ShanksLlega:
	.string "SHANKS: Eh... Ya me parecía que\n"
	.string "había demasiado jaleo.\p"
	.string "Puedes tirarme sake o reírte de\n"
	.string "mí, y no me enfado.\p"
	.string "Pero nadie... ¡NADIE! hace daño\n"
	.string "a mis amigos.$"

VillaFoosha_Text_BennDispara:
	.string "BENN BECKMAN acabó con todos los\n"
	.string "bandidos de un solo golpe.$"

VillaFoosha_Text_BombaHumo:
	.string "HIGUMA: ¡Maldita sea!\p"
	.string "¡HIGUMA lanzó una bomba de humo\n"
	.string "y huyó al mar con LUFFY!$"

VillaFoosha_Text_NarracionMar:
	.string "HIGUMA llevó a LUFFY mar adentro\n"
	.string "en un bote y lo tiró al agua.\p"
	.string "Pero entonces... ¡surgió el SEÑOR\n"
	.string "DE LA COSTA y se tragó a HIGUMA!\p"
	.string "LUFFY no podía nadar... ¡SHANKS se\n"
	.string "lanzó al mar para salvarlo!$"

VillaFoosha_Text_MonstruoAtaca:
	.string "El SEÑOR DE LA COSTA abrió las\n"
	.string "fauces sobre los dos...$"

VillaFoosha_Text_Nyam:
	.string "¡¡ÑAAAM!!\p"
	.string "...$"

VillaFoosha_Text_ShanksLargate:
	.string "SHANKS: Lárgate.$"

VillaFoosha_Text_MonstruoHuye:
	.string "¡El monstruo marino huyó aterrado\n"
	.string "ante la mirada de SHANKS!$"

VillaFoosha_Text_LuffyBrazo:
	.string "LUFFY: ¡SHANKS!\n"
	.string "¡¡TU BRAZO!!$"

VillaFoosha_Text_ShanksBrazo:
	.string "SHANKS: No pasa nada.\n"
	.string "Solo es un brazo.\p"
	.string "Lo importante es que tú estás\n"
	.string "bien, LUFFY.$"

VillaFoosha_Text_LuffyLlora:
	.string "LUFFY: ¡¡BUAAAAAAH!!$"

VillaFoosha_Text_DiaDespedida:
	.string "Unos días después, la tripulación\n"
	.string "del PELIRROJO se fue de la villa...\p"
	.string "...para no volver.$"

VillaFoosha_Text_ShanksVienes:
	.string "SHANKS: Bueno, LUFFY, nos vamos.\n"
	.string "¿Sigues queriendo venir?$"

VillaFoosha_Text_LuffyPromesa:
	.string "LUFFY: ¡No! Ya no te lo voy a\n"
	.string "pedir más.\p"
	.string "¡Reuniré mi propia tripulación,\n"
	.string "más fuerte que la tuya!\p"
	.string "¡Encontraré el mayor tesoro del\n"
	.string "mundo!\p"
	.string "¡¡Y SERÉ EL REY DE LOS PIRATAS!!$"

VillaFoosha_Text_ShanksSombrero:
	.string "SHANKS: ¿El Rey de los Piratas?\n"
	.string "Je... Entonces te dejo esto.\p"
	.string "Es mi sombrero de paja. Es muy\n"
	.string "importante para mí.\p"
	.string "Devuélvemelo algún día...\n"
	.string "cuando seas un gran pirata.$"

VillaFoosha_Text_RecibeSombrero:
	.string "¡LUFFY recibió el\n"
	.string "SOMBRERO DE PAJA de SHANKS!$"

VillaFoosha_Text_ShanksAdios:
	.string "SHANKS: Cuídalo bien, LUFFY.$"

VillaFoosha_Text_BennAdios:
	.string "BENN BECKMAN: Hasta la vista,\n"
	.string "chaval. Hazte fuerte.$"

VillaFoosha_Text_LuckyAdios:
	.string "LUCKY ROUX: ¡Y come mucha carne!\n"
	.string "¡Ñam, ñam!$"

VillaFoosha_Text_YasoppAdios:
	.string "YASOPP: Si algún día ves a mi hijo,\n"
	.string "dile que su padre es un gran pirata.$"

VillaFoosha_Text_LuffyGrita:
	.string "LUFFY: ¡¡SHANKS!!\p"
	.string "¡¡Te lo devolveré!!\n"
	.string "¡¡Ya lo verás!!$"

VillaFoosha_Text_ShanksSeVa:
	.string "Y así, SHANKS EL PELIRROJO\n"
	.string "zarpó hacia la GRAND LINE...$"

VillaFoosha_Text_DiezAnos:
	.string "DIEZ AÑOS DESPUÉS...$"

VillaFoosha_Text_MakinoAdios:
	.string "MAKINO: Así que hoy es el día...\p"
	.string "Te he preparado comida para el\n"
	.string "viaje. ¡Ten mucho cuidado, LUFFY!$"

VillaFoosha_Text_BotePregunta:
	.string "Es la balsa de LUFFY.\n"
	.string "¿Zarpar hacia el mar?$"

VillaFoosha_Text_BoteNo:
	.string "Aún no...$"

VillaFoosha_Text_VuelveMonstruo:
	.string "¡¿Eh?! ¡El SEÑOR DE LA COSTA\n"
	.string "ha vuelto!\p"
	.string "LUFFY: ¡Te estaba esperando!\n"
	.string "¡Esta vez me toca a mí!$"

VillaFoosha_Text_NoHuir:
	.string "LUFFY: ¡No pienso huir! ¡Tengo que\n"
	.string "vencerle para salir al mar!$"

VillaFoosha_Text_PistolaFinal:
	.string "LUFFY: ¡Diez años entrenando para\n"
	.string "esto! ¡Ja, ja, ja!$"

VillaFoosha_Text_MakinoBuenViaje:
	.string "MAKINO: ¡LUFFY! ¡Buen viaje!\n"
	.string "¡Vuelve sano y salvo!$"

VillaFoosha_Text_ReyPiratas:
	.string "LUFFY: ¡Allá voy!\p"
	.string "¡¡SERÉ EL REY DE LOS PIRATAS!!$"

VillaFoosha_Text_FinPrologo:
	.string "Y así comenzó la gran aventura\n"
	.string "de MONKEY D. LUFFY...\p"
	.string "FIN DEL PRÓLOGO\p"
	.string "¡Sal al MAR DEL ESTE con tu balsa!\n"
	.string "Las corrientes te llevarán...$"

VillaFoosha_Text_BoteFinDemo:
	.string "Desde aquí se sale al mar.\n"
	.string "¿Zarpar en la balsa de LUFFY?$"

VillaFoosha_Text_AlcaldeNino:
	.string "ALCALDE: ¡LUFFY! ¡No te juntes con\n"
	.string "esos piratas! ¡Son mala gente!$"

VillaFoosha_Text_AlcaldeMayor:
	.string "ALCALDE: ¡Así que te vas a hacer\n"
	.string "pirata! ¡Eres la vergüenza de la\l"
	.string "villa!\p"
	.string "...Ten cuidado ahí fuera, chico.$"

VillaFoosha_Text_Aldeana:
	.string "Dicen que en el mar vive un\n"
	.string "monstruo enorme...\p"
	.string "El SEÑOR DE LA COSTA. ¡No te\n"
	.string "acerques a la orilla!$"

VillaFoosha_Text_Nino:
	.string "¡Yo también quiero ser pirata\n"
	.string "como el del sombrero de paja!$"

VillaFoosha_Text_Pescador:
	.string "GYORU: Hoy el mar está tranquilo.\n"
	.string "Buen día para zarpar.\p"
	.string "Si sales a navegar, lleva comida.\n"
	.string "¡El mar es muy grande, LUFFY!$"

VillaFoosha_Text_CartelColubo:
	.string "MONTE COLUBO\n"
	.string "¡Peligro! Bandidos y fieras.$"

VillaFoosha_Text_Cartel:
	.string "VILLA FOOSHA\n"
	.string "“Un pueblo tranquilo del EAST BLUE”$"

VillaFoosha_Text_Molinera:
	.string "El molino no para ni un día.\n"
	.string "Con esta harina hace MAKINO el pan\l"
	.string "que acompaña a la carne del bar.\p"
	.string "¿Tú comes de todo, verdad, LUFFY?\n"
	.string "Se te nota en la cara.$"

VillaFoosha_Text_NinoCapitan:
	.string "¡Arr! ¡Soy el capitán SHANKS\n"
	.string "y este es mi barco!\p"
	.string "¡Grumete, a toda vela\n"
	.string "rumbo al GRAND LINE!$"

VillaFoosha_Text_NinaGrumete:
	.string "¡Yo no quiero ser grumete!\n"
	.string "¡Quiero ser la capitana!\p"
	.string "...Bueno, vale. Pero mañana\n"
	.string "el barco es mío.$"

VillaFoosha_Text_MarineroViejo:
	.string "MINATOMO: Navegué muchos años\n"
	.string "con la MARINA.\p"
	.string "En el GRAND LINE el tiempo cambia\n"
	.string "en un abrir y cerrar de ojos.\p"
	.string "Y en el mar viven monstruos tan\n"
	.string "grandes como islas: los REYES MARINOS.\p"
	.string "Si de verdad quieres ser pirata,\n"
	.string "primero aprende a nadar, chaval.$"

VillaFoosha_Text_Chicken:
	.string "CHICKEN: ¡LUFFY! ¿Otra vez\n"
	.string "corriendo descalzo por la plaza?\p"
	.string "Pásate por el bar, que MAKINO\n"
	.string "siempre pregunta por ti.$"

VillaFoosha_Text_Hombre:
	.string "Desde que se fueron los bandidos\n"
	.string "de HIGUMA se duerme tranquilo.\p"
	.string "Aunque el MONTE COLUBO sigue\n"
	.string "lleno de fieras. ¡Ni te acerques!$"

VillaFoosha_Text_Pescador2:
	.string "Desde esta roca se pescan\n"
	.string "los mejores peces de FOOSHA.\p"
	.string "Pero si el agua se pone oscura...\n"
	.string "¡corre! Es el SEÑOR DE LA COSTA.$"
