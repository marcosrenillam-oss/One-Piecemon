VillaFoosha_CasaAldeano_MapScripts::
	.byte 0

VillaFoosha_CasaAldeano_EventScript_Aldeano::
	msgbox VillaFoosha_CasaAldeano_Text_Aldeano, MSGBOX_NPC
	end

VillaFoosha_CasaAldeano_EventScript_Hija::
	msgbox VillaFoosha_CasaAldeano_Text_Hija, MSGBOX_NPC
	end

VillaFoosha_CasaAldeano_Text_Aldeano:
	.string "Los bandidos de la montaña bajan a\n"
	.string "la villa a molestar de vez en cuando.\p"
	.string "Menos mal que el bar de MAKINO\n"
	.string "siempre tiene la puerta abierta.$"

VillaFoosha_CasaAldeano_Text_Hija:
	.string "¿Es verdad que los piratas del bar\n"
	.string "tienen un barco con cara de dragón?\p"
	.string "¡Papá no me deja ir al puerto\n"
	.string "a verlo!$"
