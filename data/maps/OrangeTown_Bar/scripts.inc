OrangeTown_Bar_MapScripts::
	.byte 0

OrangeTown_Bar_EventScript_Nevera::
	msgbox OrangeTown_Bar_Text_Nevera, MSGBOX_SIGN
	end

OrangeTown_Bar_EventScript_Bandera::
	msgbox OrangeTown_Bar_Text_Bandera, MSGBOX_SIGN
	end

OrangeTown_Bar_EventScript_SeBusca::
	msgbox OrangeTown_Bar_Text_SeBusca, MSGBOX_SIGN
	end

OrangeTown_Bar_Text_Nevera:
	.string "Las neveras están llenas de grog\n"
	.string "y de carne. ¡Alguien ha vaciado\l"
	.string "medio bar sin pagar!$"

OrangeTown_Bar_Text_Bandera:
	.string "Una calavera con una nariz roja y\n"
	.string "redonda...\p"
	.string "¡La bandera de los PIRATAS DE BUGGY!$"

OrangeTown_Bar_Text_SeBusca:
	.string "SE BUSCA: BUGGY EL PAYASO\n"
	.string "15.000.000 de berries.$"
