#!/usr/bin/env python3
"""Las formas de la tripulación de Shanks como especies que evolucionan por nivel (láminas del
usuario op_tools/sprites/referencias/<nombre>_completo.webp, "Formas / Estados"):
  LUCKY ROUX  Base Nv. 1-49 -> Combate 50 -> Máximo 70
  BENN        Base Nv. 1-49 -> Haki 50 -> Haki Avanzado 70
  YASOPP      Base Nv. 1-49 -> Combate 50 -> Haki 70 -> Máximo 85
  BONK PUNCH  Base Nv. 1-49 -> Combate 50 -> Máximo 70
  MONSTER     Base Nv. 1-49 -> Combate 50 -> Máximo 70

Huecos de especie (include/constants/species.h):
  SPECIES_OP_LUCKY_ROUX = MUNCHLAX, _COMBATE = SNORLAX, _MAXIMO = LICKITUNG
  SPECIES_OP_BENN = TAUROS, _HAKI = KANGASKHAN, _HAKI_AV = LAPRAS
  SPECIES_OP_YASOPP = TANGROWTH, _COMBATE = ELECTIVIRE, _HAKI = MAGMORTAR, _MAXIMO = RHYPERIOR
  SPECIES_OP_BONK = TYROGUE, _COMBATE = PERRSERKER, _MAXIMO = MAGNEZONE
  SPECIES_OP_MONSTER = LEAFEON, _COMBATE = GLACEON, _MAXIMO = SYLVEON
Toma la entrada de MANKEY (LUFFY base) como molde, igual que shanks_formas.py, y declara sus
gráficos en src/data/graphics/pokemon.h. Se puede volver a ejecutar.

Estadísticas de la lámina: ATQ, DEF, VEL, ESP (ataque especial) y RES (defensa especial);
los PS no salen en la lámina y se ponen a juego.
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shanks_formas as SF

PERSONAJES = [
    dict(nombre="LUCKY ROUX", simbolo="LuckyRoux", learnset="sOP_LuckyRouxLevelUpLearnset",
         tipos="MON_TYPES(TYPE_FIRE, TYPE_NORMAL), // Fuego / Normal",
         habilidades="{ ABILITY_THICK_FAT, ABILITY_GLUTTONY, ABILITY_SKILL_LINK }",
         alto=24, peso=2600, color="BODY_COLOR_GREEN",
         formas=[
             ("MUNCHLAX", "SPECIES_OP_LUCKY_ROUX", "", "luckyroux", 1, (130, 110, 125, 70, 80, 105), "Comilón",
              "Primer oficial de los Piratas del\n"
              "Pelirrojo. Nunca suelta su pata de\n"
              "carne, ni siquiera en plena pelea.\n"
              "Su barriga para balas y espadas."),
             ("SNORLAX", "SPECIES_OP_LUCKY_ROUX_COMBATE", "Combate", "luckyroux_combate", 50,
              (150, 135, 130, 85, 90, 115), "Tirador",
              "Saca la pistola y se pone serio.\n"
              "Es más rápido de lo que parece y\n"
              "dispara antes de que el rival\n"
              "termine de sacar el arma."),
             ("LICKITUNG", "SPECIES_OP_LUCKY_ROUX_MAXIMO", "Maximo", "luckyroux_maximo", 70,
              (170, 155, 150, 90, 95, 125), "Máximo",
              "Con la capa al viento y el Haki\n"
              "rojo encendido. Protege a toda la\n"
              "tripulación con su cuerpo y no\n"
              "deja ni las migas del rival."),
         ]),
    dict(nombre="BENN", simbolo="Benn", learnset="sOP_BennLevelUpLearnset",
         tipos="MON_TYPES(TYPE_FIRE, TYPE_PSYCHIC), // Fuego / Haki",
         habilidades="{ ABILITY_SNIPER, ABILITY_KEEN_EYE, ABILITY_PRESSURE }",
         alto=20, peso=900, color="BODY_COLOR_GRAY",
         formas=[
             ("TAUROS", "SPECIES_OP_BENN", "", "benn", 1, (95, 115, 100, 105, 85, 90), "Primer Ofic.",
              "Benn Beckman, el segundo de Shanks.\n"
              "Dicen que es el pirata más listo\n"
              "del mar. Con su escopeta no falla\n"
              "un tiro ni a cien metros."),
             ("KANGASKHAN", "SPECIES_OP_BENN_HAKI", "Haki", "benn_haki", 50, (105, 135, 115, 120, 100, 110), "Haki",
              "Su Haki morado le envuelve el\n"
              "abrigo. Lee cada movimiento del\n"
              "rival y dispara justo al hueco\n"
              "que deja."),
             ("LAPRAS", "SPECIES_OP_BENN_HAKI_AV", "HakiAv", "benn_haki_av", 70, (115, 160, 130, 135, 120, 125), "Haki Av.",
              "Domina el Haki de Observación y el\n"
              "del Conquistador. Basta su mirada\n"
              "para que hasta un almirante se lo\n"
              "piense dos veces."),
         ]),
    dict(nombre="YASOPP", simbolo="Yasopp", learnset="sOP_YasoppLevelUpLearnset",
         tipos="MON_TYPES(TYPE_FIRE, TYPE_PSYCHIC), // Fuego / Haki",
         habilidades="{ ABILITY_SNIPER, ABILITY_KEEN_EYE, ABILITY_NO_GUARD }",
         alto=18, peso=750, color="BODY_COLOR_BROWN",
         formas=[
             ("TANGROWTH", "SPECIES_OP_YASOPP", "", "yasopp", 1, (80, 95, 70, 100, 90, 75), "Tirador",
              "El tirador de los Piratas del\n"
              "Pelirrojo. Dicen que le da a una\n"
              "hormiga en el ojo a más de cien\n"
              "metros con su mosquete."),
             ("ELECTIVIRE", "SPECIES_OP_YASOPP_COMBATE", "Combate", "yasopp_combate", 50,
              (90, 115, 80, 115, 105, 85), "Tirador",
              "Con las correas de munición\n"
              "cruzadas y el arma lista. No\n"
              "malgasta ni una bala: cada tiro\n"
              "va justo donde mira."),
             ("MAGMORTAR", "SPECIES_OP_YASOPP_HAKI", "Haki", "yasopp_haki", 70,
              (100, 130, 90, 125, 120, 95), "Haki",
              "Su capa de estrellas ondea y el\n"
              "Haki de Observación le enseña\n"
              "dónde estará el rival antes de\n"
              "que se mueva."),
             ("RHYPERIOR", "SPECIES_OP_YASOPP_MAXIMO", "Maximo", "yasopp_maximo", 85,
              (110, 150, 100, 140, 135, 105), "Máximo",
              "Con la capa dorada y el Haki\n"
              "encendido. Su último disparo\n"
              "cruza el mar entero y nunca\n"
              "jamás falla."),
         ]),
    dict(nombre="BONK PUNCH", simbolo="Bonk", learnset="sOP_BonkLevelUpLearnset",
         tipos="MON_TYPES(TYPE_FIGHTING, TYPE_NORMAL), // Lucha / Normal",
         habilidades="{ ABILITY_IRON_FIST, ABILITY_GUTS, ABILITY_INNER_FOCUS }",
         alto=19, peso=1400, color="BODY_COLOR_BROWN",
         formas=[
             ("TYROGUE", "SPECIES_OP_BONK", "", "bonk", 1, (110, 115, 100, 60, 45, 80), "Puño Muelle",
              "El Puño del Muelle. Un pirata\n"
              "de Shanks que pelea con los\n"
              "puños desnudos. Va siempre con\n"
              "su mono, Monster."),
             ("PERRSERKER", "SPECIES_OP_BONK_COMBATE", "Combate", "bonk_combate", 50,
              (125, 140, 115, 70, 50, 90), "Combate",
              "Con las vendas en los puños y\n"
              "el chaleco abierto. Cada golpe\n"
              "suena como un cañonazo en el\n"
              "puerto."),
             ("MAGNEZONE", "SPECIES_OP_BONK_MAXIMO", "Maximo", "bonk_maximo", 70,
              (140, 165, 135, 75, 55, 105), "Máximo",
              "Con el abrigo de capitán y los\n"
              "guantes de hierro. Su Bonk\n"
              "Supremo hace temblar el suelo\n"
              "de toda la isla."),
         ]),
    dict(nombre="MONSTER", simbolo="Monster", learnset="sOP_MonsterLevelUpLearnset",
         tipos="MON_TYPES(TYPE_NORMAL, TYPE_FIGHTING), // Normal / Lucha",
         habilidades="{ ABILITY_TECHNICIAN, ABILITY_PICKUP, ABILITY_SKILL_LINK }",
         alto=5, peso=120, color="BODY_COLOR_BROWN",
         formas=[
             ("LEAFEON", "SPECIES_OP_MONSTER", "", "monster", 1, (60, 75, 55, 110, 50, 60), "Mono",
              "El mono de Bonk Punch. Siempre\n"
              "va en su hombro y salta sobre\n"
              "los rivales para arañarles la\n"
              "cara."),
             ("GLACEON", "SPECIES_OP_MONSTER_COMBATE", "Combate", "monster_combate", 50,
              (75, 95, 65, 130, 55, 70), "Combate",
              "Con su cinta roja en la frente\n"
              "y muñequeras. Salta de un lado\n"
              "a otro tan rápido que el rival\n"
              "no sabe dónde mirar."),
             ("SYLVEON", "SPECIES_OP_MONSTER_MAXIMO", "Maximo", "monster_maximo", 70,
              (90, 120, 80, 150, 60, 85), "Máximo",
              "Crece enorme y fiero, con la\n"
              "cinta negra y muñequeras de\n"
              "oro. Su furia de mono derriba\n"
              "hasta a un gigante."),
         ]),
]
CONSTANTES = (
    "#define SPECIES_OP_LUCKY_ROUX         SPECIES_MUNCHLAX\n"
    "#define SPECIES_OP_LUCKY_ROUX_COMBATE SPECIES_SNORLAX    // Combate (Nv. 50)\n"
    "#define SPECIES_OP_LUCKY_ROUX_MAXIMO  SPECIES_LICKITUNG  // Máximo (Nv. 70)\n"
    "#define SPECIES_OP_BENN               SPECIES_TAUROS\n"
    "#define SPECIES_OP_BENN_HAKI          SPECIES_KANGASKHAN // Haki (Nv. 50)\n"
    "#define SPECIES_OP_BENN_HAKI_AV       SPECIES_LAPRAS     // Haki Avanzado (Nv. 70)\n")
CONSTANTES2 = (
    "#define SPECIES_OP_YASOPP             SPECIES_TANGROWTH\n"
    "#define SPECIES_OP_YASOPP_COMBATE     SPECIES_ELECTIVIRE // Combate (Nv. 50)\n"
    "#define SPECIES_OP_YASOPP_HAKI        SPECIES_MAGMORTAR  // Haki (Nv. 70)\n"
    "#define SPECIES_OP_YASOPP_MAXIMO      SPECIES_RHYPERIOR  // Máximo (Nv. 85)\n"
    "#define SPECIES_OP_BONK               SPECIES_TYROGUE\n"
    "#define SPECIES_OP_BONK_COMBATE       SPECIES_PERRSERKER // Combate (Nv. 50)\n"
    "#define SPECIES_OP_BONK_MAXIMO        SPECIES_MAGNEZONE  // Máximo (Nv. 70)\n"
    "#define SPECIES_OP_MONSTER            SPECIES_LEAFEON\n"
    "#define SPECIES_OP_MONSTER_COMBATE    SPECIES_GLACEON    // Combate (Nv. 50)\n"
    "#define SPECIES_OP_MONSTER_MAXIMO     SPECIES_SYLVEON    // Máximo (Nv. 70)\n")


def constantes():
    c = open(SF.CONSTANTES).read()
    if "SPECIES_OP_LUCKY_ROUX " not in c:
        ancla = "#define SPECIES_OP_SHANKS_EMPERADOR  SPECIES_PINSIR    // Emperador (Nv. 85)\n"
        assert ancla in c
        c = c.replace(ancla, ancla + CONSTANTES, 1)
    if "SPECIES_OP_YASOPP " not in c:
        ancla = CONSTANTES.split("\n")[-2] + "\n"
        assert ancla in c
        c = c.replace(ancla, ancla + CONSTANTES2, 1)
    open(SF.CONSTANTES, "w").write(c)


def main():
    constantes()
    t = open(SF.ESPECIES).read()
    i, j = SF.bloque(t, "MANKEY")
    molde = t[i:j]
    molde = re.sub(r"        \.evolutions = EVOLUTION\(.*?\),\n", "", molde, flags=re.S)
    molde = re.sub(r"\s*\.eggMoveLearnset = [^\n]*\n", "\n", molde)
    molde = re.sub(r"        OVERWORLD\(.*?        \)\n", "", molde, flags=re.S)
    for P in PERSONAJES:
        formas = P["formas"]
        for n, (hueco, const, suf, carpeta, nivel, st, cat, texto) in enumerate(formas):
            assert len(cat) <= 12, cat
            e = molde.replace("[SPECIES_MANKEY]", "[SPECIES_%s]" % hueco)
            com = "    // ONE PIECE: %s (%s %s, desde el Nv. %d)\n" % (const, P["nombre"], cat.upper(), nivel)
            for campo, v in zip(("baseHP", "baseAttack", "baseDefense", "baseSpeed", "baseSpAttack", "baseSpDefense"), st):
                e = re.sub(r"(\.%s\s*= )\d+" % campo, r"\g<1>%d" % v, e)
            e = re.sub(r"\.types = MON_TYPES\([^)]*\),[^\n]*", ".types = " + P["tipos"], e)
            e = re.sub(r"\.abilities = \{[^}]*\}", ".abilities = " + P["habilidades"], e)
            e = re.sub(r"\.expYield = [^\n]*", ".expYield = %d," % (110 + nivel * 2), e)
            e = re.sub(r'\.speciesName = _\("[^"]*"\)', '.speciesName = _("%s")' % P["nombre"], e)
            e = re.sub(r'\.categoryName = _\("[^"]*"\)', '.categoryName = _("%s")' % cat, e)
            e = re.sub(r"\.height = \d+", ".height = %d" % P["alto"], e)
            e = re.sub(r"\.weight = \d+", ".weight = %d" % P["peso"], e)
            e = re.sub(r"\.bodyColor = \w+", ".bodyColor = " + P["color"], e)
            e = re.sub(r"\.cryId = \w+", ".cryId = CRY_%s" % hueco, e)
            e = re.sub(r"\.natDexNum = \w+", ".natDexNum = NATIONAL_DEX_%s" % hueco, e)
            desc = "\n".join('            "%s"' % l for l in (texto.replace("\n", "\\n\n").split("\n")))
            e = re.sub(r"\.description = COMPOUND_STRING\(\n.*?\),\n", lambda m: ".description = COMPOUND_STRING(\n%s),\n" % desc, e, flags=re.S)
            for simb in ("gMonFrontPic", "gMonBackPic", "gMonPalette", "gMonShinyPalette", "gMonIcon"):
                e = e.replace("%s_OP_Luffy," % simb, "%s_OP_%s%s," % (simb, P["simbolo"], suf))
            e = e.replace("sOP_LuffyLevelUpLearnset", P["learnset"])
            e = re.sub(r"\.frontAnimId = \w+", ".frontAnimId = ANIM_V_SQUISH_AND_BOUNCE", e)
            e = re.sub(r"\.backAnimId = \w+", ".backAnimId = BACK_ANIM_V_SHAKE", e)
            e = re.sub(r"\.backPicSize = MON_COORDS_SIZE\(\d+, \d+\)", ".backPicSize = MON_COORDS_SIZE(64, 64)", e)
            if n + 1 < len(formas):
                sig = formas[n + 1]
                e = e.replace("    },\n", "        .evolutions = EVOLUTION({EVO_LEVEL, %d, %s}),\n    },\n" % (sig[4], sig[1]))
            i, j = SF.bloque(t, hueco)
            viejo = re.search(r"\.iconSprite = gMonIcon_OP_%s%s,\s*\.iconPalIndex = (\d+)" % (P["simbolo"], suf), t[i:j])
            if viejo:                                # la paleta del icono la elige tripulacion_combate.py
                e = re.sub(r"\.iconPalIndex = \d+", ".iconPalIndex = " + viejo.group(1), e)
            k = t.rfind("\n", 0, i - 1) + 1
            if t[k:i].startswith("    // ONE PIECE: SPECIES_OP_"):
                i = k
            t = t[:i] + com + e + t[j:]
    open(SF.ESPECIES, "w").write(t)

    g = open(SF.GRAFICOS).read()
    ancla = '    const u8 gMonIcon_OP_Luffy[] = INCGFX_U8("graphics/pokemon/onepiece/luffy/icon.png", ".4bpp.rlfast");\n'
    assert ancla in g
    g = re.sub(r"    // ONE PIECE: (LUCKY ROUX Y BENN|TRIPULACIÓN DE SHANKS)\n(    const [^\n]*_OP_(LuckyRoux|Benn|Yasopp|Bonk|Monster)[^\n]*\n)+", "", g)
    decl = "    // ONE PIECE: TRIPULACIÓN DE SHANKS\n"
    for P in PERSONAJES:
        for hueco, const, suf, carpeta, *_ in P["formas"]:
            d = "graphics/pokemon/onepiece/%s/" % carpeta
            s = P["simbolo"] + suf
            decl += ('    const u32 gMonFrontPic_OP_%s[] = INCGFX_U32("%sanim_front.png", ".4bpp.smol");\n'
                     '    const u16 gMonPalette_OP_%s[] = INCGFX_U16("%snormal.pal", ".gbapal");\n'
                     '    const u32 gMonBackPic_OP_%s[] = INCGFX_U32("%sback.png", ".4bpp.smol");\n'
                     '    const u16 gMonShinyPalette_OP_%s[] = INCGFX_U16("%sshiny.pal", ".gbapal");\n'
                     '    const u8 gMonIcon_OP_%s[] = INCGFX_U8("%sicon.png", ".4bpp.rlfast");\n') % (
                         s, d, s, d, s, d, s, d, s, d)
    g = g.replace(ancla, ancla + decl, 1)
    open(SF.GRAFICOS, "w").write(g)
    print("LUCKY ROUX, BENN, YASOPP, BONK PUNCH y MONSTER")


if __name__ == "__main__":
    main()
