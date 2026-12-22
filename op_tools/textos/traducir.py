#!/usr/bin/env python3
"""Traduce al español (y al mundo de One Piece) los textos de menús del juego base.

Cada entrada es (archivo, texto en inglés, texto nuevo) y se sustituye de forma
exacta. Es idempotente: si el texto ya está traducido, no hace nada; si no se
encuentra ninguno de los dos, avisa (puede que el juego base haya cambiado).

Uso: python3 op_tools/textos/traducir.py
"""
import os, sys

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))

S = "src/strings.c"
PM = "src/data/party_menu.h"
OPT = "src/option_menu.c"
PK = "src/pokemon.c"
AB = "src/data/abilities.h"
SAVE = "data/text/save.inc"

T = [
    # ---- menú START (cabe en 7 baldosas de ancho)
    (S, 'gText_MenuPokedex[] = _("RECOMPENSAS")', 'gText_MenuPokedex[] = _("CARTELES")'),
    (S, 'gText_MenuPokemon[] = _("TRIPULACIÓN")', 'gText_MenuPokemon[] = _("NAKAMAS")'),
    (S, 'gText_MenuOptionPokedex[] = _("POKéDEX")', 'gText_MenuOptionPokedex[] = _("CARTELES")'),
    (S, 'gText_MenuOptionPokemon[] = _("POKéMON")', 'gText_MenuOptionPokemon[] = _("NAKAMAS")'),
    (S, 'gText_MenuOptionBag[] = _("BAG")', 'gText_MenuOptionBag[] = _("MOCHILA")'),
    (S, 'gText_MenuOptionSave[] = _("SAVE")', 'gText_MenuOptionSave[] = _("GUARDAR")'),
    (S, 'gText_MenuOptionOption[] = _("OPTION")', 'gText_MenuOptionOption[] = _("OPCIONES")'),
    (S, 'gText_MenuOptionExit[] = _("EXIT")', 'gText_MenuOptionExit[] = _("SALIR")'),
    # ---- palabras sueltas
    (S, 'gText_Pokemon[POKEMON_NAME_LENGTH + 1] = _("POKéMON")', 'gText_Pokemon[POKEMON_NAME_LENGTH + 1] = _("PIRATA")'),
    (S, 'gText_Time[] = _("TIME")', 'gText_Time[] = _("TIEMPO")'),
    (S, 'gText_Name[] = _("NAME")', 'gText_Name[] = _("NOMBRE")'),
    (S, 'gMenuText_Use[] = _("USE")', 'gMenuText_Use[] = _("USAR")'),
    (S, 'gMenuText_Toss[] = _("TOSS")', 'gMenuText_Toss[] = _("TIRAR")'),
    (S, 'gMenuText_Register[] = _("REGISTER")', 'gMenuText_Register[] = _("REGISTRAR")'),
    (S, 'gMenuText_Give[] = _("GIVE")', 'gMenuText_Give[] = _("DAR")'),
    (S, 'gMenuText_Confirm[] = _("CONFIRM")', 'gMenuText_Confirm[] = _("ACEPTAR")'),
    (S, 'gText_Cancel[] = _("CANCEL")', 'gText_Cancel[] = _("SALIR")'),
    (S, 'gText_Cancel2[] = _("CANCEL")', 'gText_Cancel2[] = _("SALIR")'),
    (S, 'gText_None[] = _("NONE")', 'gText_None[] = _("NADA")'),
    (S, 'gText_GoBackPrevMenu[] = _("Go back to the\\nprevious menu.")', 'gText_GoBackPrevMenu[] = _("Volver al menú\\nanterior.")'),
    (S, 'gText_WhatWouldYouLike[] = _("What would you like to do?")', 'gText_WhatWouldYouLike[] = _("¿Qué quieres hacer?")'),
    (S, 'gMenuText_Give2[] = _("GIVE")', 'gMenuText_Give2[] = _("DAR")'),
    (S, 'gText_CloseBag[] = _("CLOSE BAG")', 'gText_CloseBag[] = _("CERRAR")'),
    (S, 'gText_Var1IsSelected[] = _("{STR_VAR_1}\\nis selected.")', 'gText_Var1IsSelected[] = _("Has elegido\\n{STR_VAR_1}.")'),
    (S, 'gText_NoPokemon[] = _("There is no\\nPOKéMON.")', 'gText_NoPokemon[] = _("No tienes\\nnakamas.")'),
    (S, 'gText_MoveVar1Where[] = _("Move the\\n{STR_VAR_1}\\nwhere?")', 'gText_MoveVar1Where[] = _("¿Adónde mueves\\n{STR_VAR_1}?")'),
    (S, 'gText_Var1CantBeHeld[] = _("The {STR_VAR_1} can\'t be held.")', 'gText_Var1CantBeHeld[] = _("No se puede llevar {STR_VAR_1}.")'),
    (S, 'gText_TossHowManyVar1s[] = _("Toss out how many\\n{STR_VAR_1}?")', 'gText_TossHowManyVar1s[] = _("¿Cuántos tiras?\\n{STR_VAR_1}")'),
    (S, 'gText_ThrewAwayVar2Var1s[] = _("Threw away {STR_VAR_2}\\n{STR_VAR_1}.")', 'gText_ThrewAwayVar2Var1s[] = _("Has tirado {STR_VAR_2}\\n{STR_VAR_1}.")'),
    (S, 'gText_ConfirmTossItems[] = _("Is it okay to\\nthrow away {STR_VAR_2}\\n{STR_VAR_1}?")', 'gText_ConfirmTossItems[] = _("¿Seguro que tiras\\n{STR_VAR_2} {STR_VAR_1}?")'),
    (S, 'gText_DadsAdvice[] = _("DAD\'s advice…\\n{PLAYER}, there\'s a time and place for\\leverything!{PAUSE_UNTIL_PRESS}")',
        'gText_DadsAdvice[] = _("El abuelo GARP siempre dice…\\n¡{PLAYER}, cada cosa a su tiempo!{PAUSE_UNTIL_PRESS}")'),
    (S, 'gText_PlayerUsedVar2[] = _("{PLAYER} used the\\n{STR_VAR_2}.{PAUSE_UNTIL_PRESS}")', 'gText_PlayerUsedVar2[] = _("{PLAYER} usó\\n{STR_VAR_2}.{PAUSE_UNTIL_PRESS}")'),
    (S, 'gText_TheField[] = _("the field")', 'gText_TheField[] = _("el mapa")'),
    (S, 'gText_TheBattle[] = _("the battle")', 'gText_TheBattle[] = _("el combate")'),
    (S, 'gText_ReturnToVar1[] = _("Return to\\n{STR_VAR_1}.")', 'gText_ReturnToVar1[] = _("Volver a\\n{STR_VAR_1}.")'),
    # ---- bolsillos de la mochila
    (S, '[POCKET_ITEMS]      = COMPOUND_STRING("ITEMS")', '[POCKET_ITEMS]      = COMPOUND_STRING("OBJETOS")'),
    (S, '[POCKET_POKE_BALLS] = COMPOUND_STRING("POKé BALLS")', '[POCKET_POKE_BALLS] = COMPOUND_STRING("REDES")'),
    (S, '[POCKET_TM_HM]      = COMPOUND_STRING("TMs & HMs")', '[POCKET_TM_HM]      = COMPOUND_STRING("TÉCNICAS")'),
    (S, '[POCKET_BERRIES]    = COMPOUND_STRING("BERRIES")', '[POCKET_BERRIES]    = COMPOUND_STRING("COMIDA")'),
    (S, '[POCKET_KEY_ITEMS]  = COMPOUND_STRING("KEY ITEMS")', '[POCKET_KEY_ITEMS]  = COMPOUND_STRING("TESOROS")'),
    # ---- tienda
    (S, 'gText_ShopBuy[] = _("BUY")', 'gText_ShopBuy[] = _("COMPRAR")'),
    (S, 'gText_ShopSell[] = _("SELL")', 'gText_ShopSell[] = _("VENDER")'),
    (S, 'gText_ShopQuit[] = _("QUIT")', 'gText_ShopQuit[] = _("SALIR")'),
    (S, 'gText_SoldOut[] = _("SOLD OUT")', 'gText_SoldOut[] = _("AGOTADO")'),
    (S, 'gText_InBagVar1[] = _("IN BAG: {STR_VAR_1}")', 'gText_InBagVar1[] = _("TIENES: {STR_VAR_1}")'),
    (S, 'gText_QuitShopping[] = _("Quit shopping.")', 'gText_QuitShopping[] = _("Dejar de comprar.")'),
    # ---- menú de la tripulación
    (S, 'gText_ChoosePokemon[] = _("Choose a POKéMON.")', 'gText_ChoosePokemon[] = _("Elige a un nakama.")'),
    (S, 'gText_MoveToWhere[] = _("Move to where?")', 'gText_MoveToWhere[] = _("¿Adónde lo mueves?")'),
    (S, 'gText_TeachWhichPokemon[] = _("Teach which POKéMON?")', 'gText_TeachWhichPokemon[] = _("¿A quién se la enseñas?")'),
    (S, 'gText_UseOnWhichPokemon[] = _("Use on which POKéMON?")', 'gText_UseOnWhichPokemon[] = _("¿Con quién lo usas?")'),
    (S, 'gText_GiveToWhichPokemon[] = _("Give to which POKéMON?")', 'gText_GiveToWhichPokemon[] = _("¿A quién se lo das?")'),
    (S, 'gText_DoWhatWithPokemon[] = _("Do what with this {PKMN}?")', 'gText_DoWhatWithPokemon[] = _("¿Qué hacer con él?")'),
    (S, 'gText_CantUseHere[] = _("Can\'t use that here.")', 'gText_CantUseHere[] = _("Aquí no se puede usar.")'),
    (S, 'gText_RestoreWhichMove[] = _("Restore which move?")', 'gText_RestoreWhichMove[] = _("¿Qué técnica recuperas?")'),
    (S, 'gText_DoWhatWithItem[] = _("Do what with an item?")', 'gText_DoWhatWithItem[] = _("¿Qué hacer con el objeto?")'),
    (S, 'gText_NoPokemonForBattle[] = _("No POKéMON for battle!")', 'gText_NoPokemonForBattle[] = _("¡No queda nadie en pie!")'),
    (S, 'gText_ChoosePokemon2[] = _("Choose a POKéMON.")', 'gText_ChoosePokemon2[] = _("Elige a un nakama.")'),
    (S, 'gText_NotEnoughHp[] = _("Not enough HP…")', 'gText_NotEnoughHp[] = _("No tiene PS suficientes…")'),
    (S, 'gText_ChoosePokemonCancel[] = _("Choose POKéMON or CANCEL.")', 'gText_ChoosePokemonCancel[] = _("Elige a un nakama o SALIR.")'),
    (S, 'gText_ChoosePokemonConfirm[] = _("Choose POKéMON and confirm.")', 'gText_ChoosePokemonConfirm[] = _("Elige a un nakama y acepta.")'),
    (S, 'gText_MoveItemWhere[] = _("Move item to where?")', 'gText_MoveItemWhere[] = _("¿Adónde mueves el objeto?")'),
    (S, 'gText_AlreadyHoldingOne[] = _("{STR_VAR_1} is already holding\\none {STR_VAR_2}.")', 'gText_AlreadyHoldingOne[] = _("{STR_VAR_1} ya lleva\\n{STR_VAR_2}.")'),
    (S, 'gText_NoUse[] = _("No use.")', 'gText_NoUse[] = _("No sirve de nada.")'),
    (S, 'gText_OnlyPkmnForBattle[] = _("That\'s your only\\nPOKéMON for battle.")', 'gText_OnlyPkmnForBattle[] = _("¡Es el único nakama\\nque puede luchar!")'),
    (PM, '[MENU_SUMMARY]         = {COMPOUND_STRING("SUMMARY"),', '[MENU_SUMMARY]         = {COMPOUND_STRING("FICHA"),'),
    (PM, '[MENU_SWITCH]          = {COMPOUND_STRING("SWITCH"),', '[MENU_SWITCH]          = {COMPOUND_STRING("CAMBIAR"),'),
    (PM, '[MENU_ITEM]            = {COMPOUND_STRING("ITEM"),', '[MENU_ITEM]            = {COMPOUND_STRING("OBJETO"),'),
    (PM, '[MENU_TAKE_ITEM]       = {COMPOUND_STRING("TAKE"),', '[MENU_TAKE_ITEM]       = {COMPOUND_STRING("QUITAR"),'),
    (PM, '[MENU_MOVE_ITEM]       = {COMPOUND_STRING("MOVE"),', '[MENU_MOVE_ITEM]       = {COMPOUND_STRING("MOVER"),'),
    (PM, '[MENU_SHIFT]           = {COMPOUND_STRING("SHIFT"),', '[MENU_SHIFT]           = {COMPOUND_STRING("CAMBIAR"),'),
    (PM, '[MENU_SEND_OUT]        = {COMPOUND_STRING("SEND OUT"),', '[MENU_SEND_OUT]        = {COMPOUND_STRING("¡AL FRENTE!"),'),
    # ---- ficha del personaje
    (S, 'gText_Attack3[] = _("ATTACK")', 'gText_Attack3[] = _("ATAQUE")'),
    (S, 'gText_Defense3[] = _("DEFENSE")', 'gText_Defense3[] = _("DEFENSA")'),
    (S, 'gText_SpAtk4[] = _("SP. ATK")', 'gText_SpAtk4[] = _("AT. ESP.")'),
    (S, 'gText_SpDef4[] = _("SP. DEF")', 'gText_SpDef4[] = _("DEF. ESP.")'),
    (S, 'gText_Speed2[] = _("SPEED")', 'gText_Speed2[] = _("VELOC.")'),
    (S, 'gText_HP4[] = _("HP")', 'gText_HP4[] = _("PS")'),
    (S, 'gText_OTSlash[] = _("OT/")', 'gText_OTSlash[] = _("CAP./")'),
    (S, 'gText_TypeSlash[] = _("TYPE/")', 'gText_TypeSlash[] = _("TIPO/")'),
    (S, 'gText_Power[] = _("POWER")', 'gText_Power[] = _("POTENCIA")'),
    (S, 'gText_Accuracy2[] = _("ACCURACY")', 'gText_Accuracy2[] = _("PRECISIÓN")'),
    (S, 'gText_Status[] = _("STATUS")', 'gText_Status[] = _("ESTADO")'),
    (S, 'gText_ExpPoints[] = _("EXP. POINTS")', 'gText_ExpPoints[] = _("PUNTOS EXP.")'),
    (S, 'gText_NextLv[] = _("NEXT LV.")', 'gText_NextLv[] = _("SIG. NIVEL")'),
    (S, 'gText_Switch[] = _("SWITCH")', 'gText_Switch[] = _("CAMBIAR")'),
    (S, 'gText_PkmnInfo[] = _("POKéMON INFO")', 'gText_PkmnInfo[] = _("FICHA PIRATA")'),
    (S, 'gText_PkmnSkills[] = _("POKéMON SKILLS")', 'gText_PkmnSkills[] = _("ESTADÍSTICAS")'),
    (S, 'gText_BattleMoves[] = _("BATTLE MOVES")', 'gText_BattleMoves[] = _("TÉCNICAS")'),
    (S, 'gText_ContestMoves[] = _("CONTEST MOVES")', 'gText_ContestMoves[] = _("ESPECTÁCULO")'),
    (S, 'gText_Profile[] = _("PROFILE")', 'gText_Profile[] = _("PERFIL")'),
    # ---- combate: atrapar
    ("src/battle_message.c", 'COMPOUND_STRING("{B_EFF_NAME_WITH_PREFIX} was squeezed by {B_SCR_NAME_WITH_PREFIX2}!")', 'COMPOUND_STRING("¡{B_SCR_NAME_WITH_PREFIX2} oprime a {B_EFF_NAME_WITH_PREFIX}!")'),
    ("src/battle_message.c", 'COMPOUND_STRING("{B_EFF_NAME_WITH_PREFIX} was wrapped by {B_SCR_NAME_WITH_PREFIX2}!")', 'COMPOUND_STRING("¡{B_SCR_NAME_WITH_PREFIX2} atrapó a {B_EFF_NAME_WITH_PREFIX}!")'),
    ("src/battle_message.c", '[STRINGID_PKMNHURTBY]                           = COMPOUND_STRING("{B_ATK_NAME_WITH_PREFIX} is hurt by {B_BUFF1}!")', '[STRINGID_PKMNHURTBY]                           = COMPOUND_STRING("¡{B_BUFF1} hiere a {B_ATK_NAME_WITH_PREFIX}!")'),
    ("src/battle_message.c", '[STRINGID_PKMNFREEDFROM]                        = COMPOUND_STRING("{B_ATK_NAME_WITH_PREFIX} was freed from {B_BUFF1}!")', '[STRINGID_PKMNFREEDFROM]                        = COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} se libró de {B_BUFF1}!")'),
    ("src/battle_message.c", '[STRINGID_PKMNGOTFREE]                          = COMPOUND_STRING("{B_ATK_NAME_WITH_PREFIX} was freed from {B_BUFF1}!")', '[STRINGID_PKMNGOTFREE]                          = COMPOUND_STRING("¡{B_ATK_NAME_WITH_PREFIX} se libró de {B_BUFF1}!")'),
    # ---- tarjeta del jugador (cartel de SE BUSCA) y guardar
    (S, 'gText_TrainerCardName[] = _("NAME: ")', 'gText_TrainerCardName[] = _("NOMBRE: ")'),
    (S, 'gText_TrainerCardMoney[] = _("MONEY")', 'gText_TrainerCardMoney[] = _("BERRIES")'),
    (S, 'gText_TrainerCardPokedex[] = _("POKéDEX")', 'gText_TrainerCardPokedex[] = _("CARTELES")'),
    (S, 'gText_TrainerCardTime[] = _("TIME")', 'gText_TrainerCardTime[] = _("TIEMPO")'),
    (S, 'gText_Var1sTrainerCard[] = _("{STR_VAR_1}\'s TRAINER CARD")', 'gText_Var1sTrainerCard[] = _("CARTEL DE {STR_VAR_1}")'),
    (S, 'gText_Summary[] = _("SUMMARY")', 'gText_Summary[] = _("FICHA")'),
    (S, 'gText_Summary2[] = _("SUMMARY")', 'gText_Summary2[] = _("FICHA")'),
    (S, 'gText_Yes2[] = _("YES")', 'gText_Yes2[] = _("SÍ")'),
    (S, 'gText_Yes3[] = _("YES")', 'gText_Yes3[] = _("SÍ")'),
    (S, 'gText_Cancel3[] = _("CANCEL")', 'gText_Cancel3[] = _("SALIR")'),
    (S, 'gText_SavingPlayer[] = _("PLAYER")', 'gText_SavingPlayer[] = _("PIRATA")'),
    (S, 'gText_SavingBadges[] = _("BADGES")', 'gText_SavingBadges[] = _("MEDALLAS")'),
    (S, 'gText_SavingPokedex[] = _("POKéDEX")', 'gText_SavingPokedex[] = _("CARTELES")'),
    (S, 'gText_SavingTime[] = _("TIME")', 'gText_SavingTime[] = _("TIEMPO")'),
    (SAVE, '"Would you like to save the game?$"', '"¿Quieres guardar la partida?$"'),
    (SAVE, '"There is already a saved file.\\n"\n\t.string "Is it okay to overwrite it?$"',
           '"Ya hay una partida guardada.\\n"\n\t.string "¿Quieres sobrescribirla?$"'),
    (SAVE, '"SAVING…\\n"\n\t.string "DON\'T TURN OFF THE POWER.$"', '"GUARDANDO…\\n"\n\t.string "NO APAGUES LA CONSOLA.$"'),
    (SAVE, '"{PLAYER} saved the game.$"', '"{PLAYER} guardó la partida.$"'),
    # ---- opciones
    (OPT, 'gText_Option[]             = _("OPTION")', 'gText_Option[]             = _("OPCIONES")'),
    (OPT, '{SHADOW LIGHT_GREEN}SLOW")', '{SHADOW LIGHT_GREEN}BAJA")'),
    (OPT, '{SHADOW LIGHT_GREEN}MID")', '{SHADOW LIGHT_GREEN}MEDIA")'),
    (OPT, '{SHADOW LIGHT_GREEN}FAST")', '{SHADOW LIGHT_GREEN}ALTA")'),
    (OPT, '{SHADOW LIGHT_GREEN}ON")', '{SHADOW LIGHT_GREEN}SÍ")'),
    (OPT, '{SHADOW LIGHT_GREEN}OFF")', '{SHADOW LIGHT_GREEN}NO")'),
    (OPT, '{SHADOW LIGHT_GREEN}SHIFT")', '{SHADOW LIGHT_GREEN}CAMBIO")'),
    (OPT, '{SHADOW LIGHT_GREEN}SET")', '{SHADOW LIGHT_GREEN}FIJO")'),
    (OPT, '{SHADOW LIGHT_GREEN}TYPE")', '{SHADOW LIGHT_GREEN}TIPO")'),
    (OPT, '[MENUITEM_TEXTSPEED]   = COMPOUND_STRING("TEXT SPEED")', '[MENUITEM_TEXTSPEED]   = COMPOUND_STRING("TEXTO")'),
    (OPT, '[MENUITEM_BATTLESCENE] = COMPOUND_STRING("BATTLE SCENE")', '[MENUITEM_BATTLESCENE] = COMPOUND_STRING("ANIMACIONES")'),
    (OPT, '[MENUITEM_BATTLESTYLE] = COMPOUND_STRING("BATTLE STYLE")', '[MENUITEM_BATTLESTYLE] = COMPOUND_STRING("ESTILO")'),
    (OPT, '[MENUITEM_SOUND]       = COMPOUND_STRING("SOUND")', '[MENUITEM_SOUND]       = COMPOUND_STRING("SONIDO")'),
    (OPT, '[MENUITEM_BUTTONMODE]  = COMPOUND_STRING("BUTTON MODE")', '[MENUITEM_BUTTONMODE]  = COMPOUND_STRING("BOTONES")'),
    (OPT, '[MENUITEM_FRAMETYPE]   = COMPOUND_STRING("FRAME")', '[MENUITEM_FRAMETYPE]   = COMPOUND_STRING("MARCO")'),
    (OPT, '[MENUITEM_CANCEL]      = COMPOUND_STRING("CANCEL")', '[MENUITEM_CANCEL]      = COMPOUND_STRING("SALIR")'),
    # ---- habilidad de Luffy
    (AB, '.name = _("Iron Fist"),', '.name = _("Cuerpo Goma"),'),
    (AB, '.description = COMPOUND_STRING("Powers up punching moves."),', '.description = COMPOUND_STRING("Golpes de goma más fuertes."),'),
]

D = "{DYNAMIC 0}{DYNAMIC 2}{DYNAMIC 1}{DYNAMIC 5}"
for en, es in (("met at", "conocido a"), ("hatched at", "nacido a"), ("obtained in a trade.", "llegó en un intercambio."),
               ("probably met at", "conocido quizá a"), ("met somewhere at", "conocido en algún lugar a")):
    T.append((S, '_("%s nature,\\n%s' % (D, en), '_("Carácter %s,\\n%s' % (D, es)))
T.append((S, 'gText_XNature[] = _("%s nature")' % D, 'gText_XNature[] = _("Carácter %s")' % D))

# naturalezas (carácter)
NAT = {"Hardy": "Fuerte", "Lonely": "Huraño", "Brave": "Audaz", "Adamant": "Firme", "Naughty": "Pícaro",
       "Bold": "Osado", "Docile": "Dócil", "Relaxed": "Plácido", "Impish": "Agitado", "Lax": "Flojo",
       "Timid": "Miedoso", "Hasty": "Activo", "Serious": "Serio", "Jolly": "Alegre", "Naive": "Ingenuo",
       "Modest": "Modesto", "Mild": "Afable", "Quiet": "Manso", "Bashful": "Tímido", "Rash": "Alocado",
       "Calm": "Sereno", "Gentle": "Amable", "Sassy": "Grosero", "Careful": "Cauto", "Quirky": "Raro"}
for en, es in NAT.items():
    T.append((PK, '.name = COMPOUND_STRING("%s"),' % en, '.name = COMPOUND_STRING("%s"),' % es))


def main():
    cache, avisos, hechos = {}, 0, 0
    for f, viejo, nuevo in T:
        ruta = os.path.join(RAIZ, f)
        s = cache.setdefault(ruta, open(ruta, encoding="utf-8").read())
        if viejo in s:
            cache[ruta] = s.replace(viejo, nuevo, 1)
            hechos += 1
        elif nuevo not in s:
            print("AVISO: no encontrado en %s: %s" % (f, viejo[:70]))
            avisos += 1
    for ruta, s in cache.items():
        open(ruta, "w", encoding="utf-8").write(s)
    print("Traducciones aplicadas: %d (avisos: %d)" % (hechos, avisos))
    return avisos


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
