#!/usr/bin/env python3
"""Traduce al español los mensajes de combate más habituales (src/battle_message.c).

Reescribe por nombre: cada entrada es el identificador (sText_X o STRINGID_X) y el
texto nuevo. Es idempotente: se puede ejecutar cuantas veces se quiera.

Uso: python3 op_tools/textos/combate_es.py
"""
import os
import re
import sys

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
F = os.path.join(RAIZ, "src/battle_message.c")

A = "{B_ATK_NAME_WITH_PREFIX}"
D = "{B_DEF_NAME_WITH_PREFIX}"
SC = "{B_SCR_NAME_WITH_PREFIX}"
E = "{B_EFF_NAME_WITH_PREFIX}"

# Textos sueltos: static const u8 sText_X[] = _("...");
SUELTOS = {
    "sText_GoPkmn2": "¡Adelante, {B_BUFF1}!",
    "sText_DoItPkmn": "¡Te toca, {B_BUFF1}!",
    "sText_GoForItPkmn": "¡A por ellos, {B_BUFF1}!",
    "sText_BeCarefulPkmn": "¡Cuidado, {B_PLAYER_MON1_NAME}!",
    "sText_JustALittleMorePkmn": "¡Un poco más! ¡Aguanta, {B_BUFF1}!",
    "sText_YourFoesWeakGetEmPkmn": "¡Está débil! ¡Remátalo, {B_BUFF1}!",
    "sText_PkmnSwitchOut": "¡{B_BUFF1}, cambio! ¡Vuelve!",
    "sText_PkmnThatsEnough": "¡{B_BUFF1}, ya basta! ¡Vuelve!",
    "sText_PkmnComeBack": "¡{B_BUFF1}, vuelve!",
    "sText_PkmnOkComeBack": "¡Bien, {B_BUFF1}! ¡Vuelve!",
    "sText_PkmnGoodComeBack": "¡Buen trabajo, {B_BUFF1}! ¡Vuelve!",
    "sText_Trainer1WantsToBattle": "¡{B_TRAINER1_NAME_WITH_CLASS} quiere pelea!\\p",
    "sText_Trainer1SentOutPkmn": "¡{B_TRAINER1_NAME_WITH_CLASS} saca a {B_OPPONENT_MON1_NAME}!",
    "sText_Trainer1SentOutPkmn2": "¡{B_TRAINER1_NAME_WITH_CLASS} saca a {B_BUFF1}!",
    "sText_Trainer1WithdrewPkmn": "¡{B_TRAINER1_NAME_WITH_CLASS} retira a {B_BUFF1}!",
    "sText_PlayerDefeatedLinkTrainerTrainer1": "¡Has derrotado a {B_TRAINER1_NAME_WITH_CLASS}!\\p",
    "sText_OpponentMon1Appeared": "¡Aparece {B_OPPONENT_MON1_NAME}!\\p",
    "sText_TwoWildPkmnAppeared": "¡{B_OPPONENT_MON1_NAME} y {B_OPPONENT_MON2_NAME} te cierran el paso!\\p",
    "gText_DefendersStatRose": "¡{B_BUFF1} de " + D + " subió{B_BUFF2}!",
    "gText_PkmnsXPreventsSwitching": "¡{B_BUFF1} no deja cambiar gracias a {B_LAST_ABILITY}!\\p",
}

# Entradas de gBattleStringsTable: [STRINGID_X] = COMPOUND_STRING("...")
TABLA = {
    "SUPEREFFECTIVETWOFOES": "¡Es muy eficaz contra {B_SCR_NAME_WITH_PREFIX2} y {B_SCR_PARTNER_NAME}!",
    "NOTVERYEFFECTIVETWOFOES": "No es muy eficaz contra {B_SCR_NAME_WITH_PREFIX2} y {B_SCR_PARTNER_NAME}.",
    "NOTVERYEFFECTIVEONDEF": "No es muy eficaz contra {B_SCR_NAME_WITH_PREFIX2}.",
    "SUPEREFFECTIVEONDEF": "¡Es muy eficaz contra {B_SCR_NAME_WITH_PREFIX2}!",
    "MOSTLYINEFFECTIVE": "Apenas le hace nada…",
    "MOSTLYINEFFECTIVEONDEF": "Apenas le hace nada a {B_SCR_NAME_WITH_PREFIX2}.",
    "MOSTLYINEFFECTIVETWOFOES": "Apenas les hace nada a {B_SCR_NAME_WITH_PREFIX2} y {B_SCR_PARTNER_NAME}.",
    "PKMNLEARNEDMOVE": "¡{B_BUFF1} aprendió {B_BUFF2}!{WAIT_SE}\\p",
    "TRYTOLEARNMOVE1": "{B_BUFF1} quiere aprender la técnica {B_BUFF2}.\\p",
    "TRYTOLEARNMOVE2": "Pero {B_BUFF1} ya conoce cuatro técnicas.\\p",
    "TRYTOLEARNMOVE3": "¿Olvidar una técnica para aprender {B_BUFF2}?",
    "PKMNFORGOTMOVE": "{B_BUFF1} olvidó {B_BUFF2}…\\p",
    "STOPLEARNINGMOVE": "{PAUSE 32}¿Dejar que {B_BUFF1} no aprenda {B_BUFF2}?",
    "DIDNOTLEARNMOVE": "{B_BUFF1} no aprendió {B_BUFF2}.\\p",
    "PKMNLEARNEDMOVE2": "¡" + A + " aprendió {B_BUFF1}!",
    "PKMNPROTECTEDITSELF": "¡" + SC + " se protegió!",
    "PKMNPROTECTEDITSELF2": "¡" + A + " se protegió!",
    "ITDOESNTAFFECT": "No afecta a {B_DEF_NAME_WITH_PREFIX2}…",
    "ITDOESNTAFFECTSCR": "No afecta a {B_SCR_NAME_WITH_PREFIX2}…",
    "ITDOESNTAFFECTEFF": "No afecta a {B_EFF_NAME_WITH_PREFIX2}…",
    "PLAYERGOTMONEY": "¡Ganaste {B_BUFF1} berries por la victoria!\\p",
    "PLAYERWHITEOUT": "¡No te quedan nakamas en pie!\\p",
    "PLAYERWHITEOUT2_WILD": "Con las prisas perdiste {B_BUFF1} berries…",
    "PLAYERWHITEOUT2_TRAINER": "Pagaste {B_BUFF1} berries al ganador…",
    "PLAYERWHITEOUT3": "¡La derrota te dejó hecho polvo!",
    "HITXTIMES": "¡Golpeó {B_BUFF1} vez/veces!",
    "PKMNFELLASLEEP": "¡" + E + " se durmió!",
    "PKMNALREADYASLEEP": "¡" + SC + " ya está dormido!",
    "PKMNALREADYASLEEP2": "¡" + A + " ya está dormido!",
    "PKMNWASPOISONED": "¡" + E + " fue envenenado!",
    "PKMNHURTBYPOISON": "¡El veneno resta PS a " + A + "!",
    "PKMNALREADYPOISONED": "¡" + SC + " ya está envenenado!",
    "PKMNBADLYPOISONED": "¡" + E + " fue gravemente envenenado!",
    "PKMNWASBURNED": "¡" + E + " se quemó!",
    "PKMNHURTBYBURN": "¡La quemadura resta PS a " + A + "!",
    "PKMNWASFROZEN": "¡" + E + " se quedó congelado!",
    "PKMNISFROZEN": "¡" + A + " está congelado!",
    "PKMNWASDEFROSTED": "¡" + SC + " se descongeló!",
    "PKMNWASPARALYZED": "¡" + E + " está paralizado! Quizá no pueda moverse.",
    "PKMNISPARALYZED": "¡" + A + " está paralizado y no puede moverse!",
    "PKMNISALREADYPARALYZED": "¡" + SC + " ya está paralizado!",
    "PKMNHEALEDPARALYSIS": "¡" + E + " ya no está paralizado!",
    "STATSWONTINCREASE": "¡{B_BUFF1} de " + SC + " no puede subir más!",
    "STATSWONTDECREASE": "¡{B_BUFF1} de " + SC + " no puede bajar más!",
    "PKMNISCONFUSED": "¡" + A + " está confuso!",
    "PKMNHEALEDCONFUSION": "¡" + A + " ya no está confuso!",
    "PKMNWASCONFUSED": "¡" + E + " se hizo un lío!",
    "PKMNALREADYCONFUSED": "¡" + D + " ya está confuso!",
    "PKMNFLINCHED": "¡" + A + " retrocedió y no pudo atacar!",
    "PKMNREGAINEDHEALTH": A + " recuperó PS.",
    "PKMNHPFULL": "¡" + D + " tiene los PS al máximo!",
    "EFFBATTLERHPFULL": "¡" + E + " tiene los PS al máximo!",
    "PKMNCLAMPED": "¡" + SC + " atenazó a {B_EFF_NAME_WITH_PREFIX2}!",
    "PKMNCRASHED": "¡" + A + " siguió de largo y se estampó!",
    "PKMNGETTINGPUMPED": "¡" + E + " se cuadra y se concentra!",
    "PKMNHITWITHRECOIL": "¡" + A + " se hizo daño con el golpe!",
    "PKMNFASTASLEEP": A + " está profundamente dormido.",
    "PKMNWOKEUP": "¡" + A + " se despertó!",
    "PKMNUNAFFECTED": "¡A " + D + " no le afecta!",
    "PKMNMUSTRECHARGE": "¡" + A + " necesita recuperar el aliento!",
    "PKMNSTOLEITEM": "¡" + A + " robó {B_LAST_ITEM} a {B_BUFF2}!",
    "PKMNFLEDFROMBATTLE": "¡" + A + " huyó del combate!",
    "PKMNSTATUSNORMAL": "¡" + A + " ya está bien!",
    "PKMNHASNOMOVESLEFT": "¡A " + A + " no le quedan técnicas que usar!\\p",
    "PKMNTIGHTENINGFOCUS": "¡" + SC + " se está concentrando!",
    "PKMNWASMADEDROWSY": "¡" + E + " tiene sueño!",
    "PKMNKNOCKEDOFF": "¡" + A + " tiró {B_LAST_ITEM} de {B_EFF_NAME_WITH_PREFIX2}!",
    "PKMNRESTOREDHPUSING": SC + " recuperó PS.",
    "PKMNPREVENTSSTATLOSSWITH": "¡Las características de " + SC + " no bajaron!",
    "PKMNHURTSWITH": "¡{B_BUFF1} de {B_DEF_NAME_WITH_PREFIX2} hirió a " + A + "!",
    "ONEHITKO": "¡KO de un golpe!",
    "WILDPKMNFLED": "{PLAY_SE SE_FLEE}¡{B_BUFF1} salió corriendo!",
    "NORUNNINGFROMTRAINERS": "¡No! ¡Un pirata no huye de un duelo!\\p",
    "CANTESCAPE": "¡No puedes escapar!\\p",
    "CANTESCAPE2": "¡No pudiste escapar!\\p",
    "BUTNOTHINGHAPPENED": "Pero no pasó nada.",
    "BUTITFAILED": "¡Pero falló!",
    "ITHURTCONFUSION": "¡Está tan confuso que se hirió a sí mismo!",
    "STARTEDTORAIN": "¡Empezó a llover!",
    "RAINCONTINUES": "Sigue lloviendo.",
    "RAINSTOPPED": "Dejó de llover.",
    "SUNLIGHTGOTBRIGHT": "¡El sol pega fuerte!",
    "SUNLIGHTFADED": "El sol vuelve a la normalidad.",
    "STATCHANGESGONE": "¡Se anularon todos los cambios de características!",
    "NOPPLEFT": "¡No quedan PP para esta técnica!\\p",
    "BUTNOPPLEFT": "¡Pero no quedaban PP!",
    "PLAYERUSEDITEM": "¡Usaste {B_LAST_ITEM}!",
    "TRAINERBLOCKEDBALL": "¡El rival desvió la red!",
    "DONTBEATHIEF": "¡No seas ladrón!",
    "ITDODGEDBALL": "¡Lo esquivó! ¡A este no se le puede atrapar!",
    "ITISRAINING": "¡Está lloviendo!",
    "PKMNIGNORESASLEEP": "¡" + A + " pasa de órdenes y sigue durmiendo!",
    "PKMNIGNOREDORDERS": "¡" + A + " no hace caso!",
    "PKMNBEGANTONAP": "¡" + A + " se echó una siesta!",
    "PKMNLOAFING": "¡" + A + " está holgazaneando!",
    "PKMNWONTOBEY": "¡" + A + " no obedece!",
    "PKMNTURNEDAWAY": "¡" + A + " se dio la vuelta!",
    "PKMNPRETENDNOTNOTICE": "¡" + A + " hizo como si nada!",
    "TRAINER1USEDITEM": "¡{B_ATK_TRAINER_NAME_WITH_CLASS} usó {B_LAST_ITEM}!",
    "TRAINER1MON1COMEBACK": "{B_TRAINER1_NAME}: ¡{B_OPPONENT_MON1_NAME}, vuelve!",
    "PKMNSITEMRESTOREDHEALTH": "¡" + SC + " recuperó salud con {B_LAST_ITEM}!",
}


def main():
    s = open(F, encoding="utf-8").read()
    avisos = 0
    for nombre, txt in SUELTOS.items():
        pat = re.compile(r'((?:static )?const u8 %s\[\] = _\(")((?:[^"\\]|\\.)*)("\);)' % re.escape(nombre))
        s, n = pat.subn(lambda m: m.group(1) + txt + m.group(3), s, count=1)
        if not n:
            print("AVISO: no encuentro", nombre); avisos += 1
    for sid, txt in TABLA.items():
        pat = re.compile(r'(\[STRINGID_%s\]\s*=\s*COMPOUND_STRING\(")((?:[^"\\]|\\.)*)("\))' % sid)
        s, n = pat.subn(lambda m: m.group(1) + txt + m.group(3), s, count=1)
        if not n:
            print("AVISO: no encuentro STRINGID_" + sid); avisos += 1
    open(F, "w", encoding="utf-8").write(s)
    print("Mensajes de combate: %d sueltos + %d de tabla (%d avisos)" % (len(SUELTOS), len(TABLA), avisos))
    return 1 if avisos else 0


if __name__ == "__main__":
    sys.exit(main())
