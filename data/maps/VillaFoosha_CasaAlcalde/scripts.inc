VillaFoosha_CasaAlcalde_MapScripts::
	.byte 0

VillaFoosha_CasaAlcalde_EventScript_Anciana::
	msgbox VillaFoosha_CasaAlcalde_Text_Anciana, MSGBOX_NPC
	end

VillaFoosha_CasaAlcalde_EventScript_Nieto::
	msgbox VillaFoosha_CasaAlcalde_Text_Nieto, MSGBOX_NPC
	end

VillaFoosha_CasaAlcalde_Text_Anciana:
	.string "Mi marido, WOOP SLAP, es el alcalde\n"
	.string "de la villa.\p"
	.string "Se pasa el día gritando que los\n"
	.string "piratas son un peligro...$"

VillaFoosha_CasaAlcalde_Text_Nieto:
	.string "El abuelo WOOP SLAP dice que los\n"
	.string "piratas solo traen problemas.\p"
	.string "Pero luego se ríe con sus historias\n"
	.string "cuando cree que nadie le mira.$"
