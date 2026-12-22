IslaAlvida_MapScripts::
	.byte 0

IslaAlvida_EventScript_Cartel::
	msgbox IslaAlvida_Text_Cartel, MSGBOX_SIGN
	end

IslaAlvida_EventScript_BoteCoby::
	msgbox IslaAlvida_Text_BoteCoby, MSGBOX_SIGN
	end

IslaAlvida_EventScript_Muelle::
	msgbox IslaAlvida_Text_Muelle, MSGBOX_SIGN
	end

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

IslaAlvida_Text_Muelle:
	.string "Aquí fondea el barco de la\n"
	.string "capitana ALVIDA.\p"
	.string "Hay barriles y cajas de víveres\n"
	.string "listos para subir a bordo.$"
