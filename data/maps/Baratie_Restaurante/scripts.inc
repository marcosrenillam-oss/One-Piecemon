Baratie_Restaurante_MapScripts::
	.byte 0

Baratie_Restaurante_EventScript_Barra::
	msgbox Baratie_Restaurante_Text_Barra, MSGBOX_SIGN
	end

Baratie_Restaurante_EventScript_Cocina::
	msgbox Baratie_Restaurante_Text_Cocina, MSGBOX_SIGN
	end

Baratie_Restaurante_Text_Barra:
	.string "La barra del BARATIE. Huele a guiso\n"
	.string "de mar y a pan recién hecho.$"

Baratie_Restaurante_Text_Cocina:
	.string "COCINA\n"
	.string "Prohibido el paso a los clientes.$"
