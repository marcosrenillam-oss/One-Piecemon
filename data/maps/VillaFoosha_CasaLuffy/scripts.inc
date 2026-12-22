@ Casa de Luffy - Prólogo, escena 4 (VAR_OP_PROLOGO = 3): diez años después

VillaFoosha_CasaLuffy_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, VillaFoosha_CasaLuffy_OnFrame
	.byte 0

VillaFoosha_CasaLuffy_OnFrame:
	map_script_2 VAR_OP_PROLOGO, 3, VillaFoosha_CasaLuffy_EventScript_Despierta
	.2byte 0

VillaFoosha_CasaLuffy_EventScript_Despierta::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceDown
	waitmovement 0
	msgbox VillaFoosha_CasaLuffy_Text_Despierta, MSGBOX_DEFAULT
	givemon SPECIES_OP_LUFFY, 5
	setflag FLAG_SYS_POKEMON_GET
	playfanfare MUS_OBTAIN_ITEM
	msgbox VillaFoosha_CasaLuffy_Text_Tripulacion, MSGBOX_DEFAULT
	waitfanfare
	msgbox VillaFoosha_CasaLuffy_Text_Consejo, MSGBOX_DEFAULT
	closemessage
	setvar VAR_OP_PROLOGO, 4
	releaseall
	end

VillaFoosha_CasaLuffy_Text_Despierta:
	.string "LUFFY: ¡Por fin! ¡Hoy cumplo\n"
	.string "diecisiete años!\p"
	.string "Llevo diez años entrenando...\n"
	.string "¡Hoy me hago a la mar!$"

VillaFoosha_CasaLuffy_Text_Tripulacion:
	.string "¡MONKEY D. LUFFY se une a\n"
	.string "la TRIPULACIÓN!$"

VillaFoosha_CasaLuffy_Text_Consejo:
	.string "Pulsa START y elige NAKAMAS\n"
	.string "para ver a tu tripulación.\p"
	.string "LUFFY combate él mismo. ¡Recluta\n"
	.string "compañeros por el camino!$"
