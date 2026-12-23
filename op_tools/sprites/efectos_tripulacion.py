#!/usr/bin/env python3
"""Efectos de las técnicas de la tripulación de Shanks (LUCKY ROUX, BENN BECKMAN, YASOPP,
BONK PUNCH y MONSTER) a partir de los paneles de efectos de las láminas del usuario
(op_tools/sprites/referencias/<nombre>_completo.webp, fondo oscuro).

Genera en graphics/battle_anims/sprites/onepiece/ un png + pal por efecto y los da de alta
en el juego (se puede volver a ejecutar; reescribe los bloques marcados):
  include/constants/battle_anim.h   ANIM_TAG_OP_LK_* / ANIM_TAG_OP_BN_*
  include/op_battle_anims.h         OP_PIEZA(...) (gráficos, paleta y plantilla)
  src/data/battle_anim.h            BATTLE_ANIMATION(...)
  src/op_battle_anims.c             gráficos y plantillas gOPLk*/gOPBn*SpriteTemplate
Todos miran a la derecha: OP_AnimLineal los voltea cuando ataca el rival.
"""
import os, re, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import desde_lamina as L
import efectos_shanks as ES
import fase2_efectos as F2

RAIZ = ES.RAIZ
REF = os.path.join(RAIZ, "op_tools/sprites/referencias")
LK = os.path.join(REF, "lucky_roux_completo.webp")
BN = os.path.join(REF, "benn_completo.webp")
YA = os.path.join(REF, "yasopp_completo.webp")
BK = os.path.join(REF, "bonk_completo.webp")
MO = os.path.join(REF, "monster_completo.webp")
SC = os.path.join(REF, "senor_costa_completo.webp")
HG = os.path.join(REF, "higuma_completo.webp")
DEST = ES.DEST
TRANSP = ES.TRANSP

# nombre: (lámina, caja, ancho, alto, fondo oscuro)
EFECTOS = {
    # LUCKY ROUX
    "lk_disparo":   (LK, (218, 88, 268, 120), 32, 32, True),    # disparo de pistola (4)
    "lk_escopeta":  (LK, (658, 82, 730, 122), 64, 32, True),    # disparo potente (6)
    "lk_impacto":   (LK, (298, 155, 352, 197), 32, 32, True),   # impacto de bala (5)
    "lk_humo":      (LK, (693, 152, 748, 195), 32, 32, True),   # humo y pólvora (6)
    "lk_onda":      (LK, (205, 232, 247, 275), 32, 32, True),   # onda de impacto (5)
    "lk_carga":     (LK, (433, 238, 497, 270), 64, 32, True),   # carga / embestida (4)
    "lk_choque":    (LK, (703, 235, 750, 272), 32, 32, True),   # choque de cuerpo (5)
    "lk_rafaga":    (LK, (198, 312, 250, 347), 32, 32, True),   # ráfaga de disparos (5)
    "lk_polvo":     (LK, (448, 308, 505, 347), 32, 32, True),   # polvo / escombros (5)
    "lk_derribo":   (LK, (268, 393, 320, 430), 32, 32, True),   # derribo por el peso (5)
    "lk_mira":      (LK, (370, 390, 425, 442), 32, 32, True),   # mira (efectos extra)
    "lk_explosion": (LK, (505, 385, 567, 432), 32, 32, True),   # explosión (efectos extra)
    "lk_cura":      (LK, (588, 380, 647, 435), 32, 32, True),   # cruces verdes (efectos extra)
    "lk_fuego":     (LK, (663, 383, 732, 435), 32, 32, True),   # fuego rojo (efectos extra)
    "lk_carne":     (LK, (1070, 414, 1104, 448), 32, 32, False),  # la carne (interacciones)
    # BENN BECKMAN
    "bn_disparo":   (BN, (218, 84, 270, 120), 32, 32, True),    # disparo de pistola (5)
    "bn_precision": (BN, (653, 82, 737, 120), 64, 32, True),    # disparo de precisión (5)
    "bn_observacion": (BN, (280, 155, 342, 207), 32, 32, True), # Haki de Observación (4)
    "bn_conquistador": (BN, (628, 155, 685, 205), 32, 32, True),  # Haki del Conquistador (5)
    "bn_presion":   (BN, (290, 230, 342, 277), 32, 32, True),   # intimidación / presión (5)
    "bn_viento":    (BN, (683, 240, 747, 277), 64, 32, True),   # corte de viento (6)
    "bn_impacto":   (BN, (290, 310, 350, 359), 32, 32, True),   # impacto / explosión (5)
    "bn_destello":  (BN, (355, 398, 392, 437), 32, 32, True),   # destello / crítico (4)
    "bn_aura":      (BN, (538, 383, 582, 442), 32, 32, True),   # aura de Haki (5)
    "bn_humo":      (BN, (170, 398, 220, 437), 32, 32, True),   # humo tras el disparo (5)
    # YASOPP ("Secuencia de impacto", "Secuencia de movimiento", "Efectos característicos")
    "ya_fogonazo":  (YA, (167, 805, 240, 851), 32, 32, True),   # fogonazo (impacto 3)
    "ya_impacto":   (YA, (247, 804, 326, 851), 32, 32, True),   # impacto de bala (4)
    "ya_bala":      (YA, (336, 805, 422, 851), 64, 32, True),   # bala de fuego (5)
    "ya_estela":    (YA, (793, 805, 881, 851), 64, 32, True),   # estela de movimiento (5)
    "ya_mira":      (YA, (60, 940, 137, 1003), 32, 32, True),   # mira
    "ya_ojo":       (YA, (198, 938, 318, 1006), 64, 32, True),  # ojo de halcón
    "ya_foco":      (YA, (372, 940, 462, 1006), 32, 32, True),  # foco / marca
    "ya_ondas":     (YA, (513, 944, 648, 1004), 64, 32, True),  # ondas (esquiva)
    "ya_estelar":   (YA, (676, 938, 860, 1005), 64, 32, True),  # tiro estelar
    # BONK PUNCH ("VFX de impacto", "VFX de movimiento", "Efectos característicos")
    "bk_impacto":   (BK, (229, 891, 291, 930), 32, 32, True),   # impacto (4)
    "bk_golpe":     (BK, (367, 891, 451, 930), 64, 32, True),   # impacto grande (6)
    "bk_estela":    (BK, (360, 979, 445, 1005), 64, 32, True),  # estela de movimiento (5)
    "bk_ondas":     (BK, (492, 892, 606, 940), 64, 32, True),   # ondas del puño
    "bk_polvo":     (BK, (611, 890, 714, 940), 64, 32, True),   # polvo y rocas
    "bk_escombros": (BK, (721, 890, 819, 940), 64, 32, True),   # escombros
    "bk_roca":      (BK, (488, 950, 582, 1010), 32, 32, True),  # roca
    "bk_estallido": (BK, (583, 950, 700, 1010), 64, 32, True),  # estallido del suelo
    "bk_rojo":      (BK, (712, 950, 827, 1008), 64, 32, True),  # estallido rojo
    # MONSTER ("VFX de impacto", "VFX de movimiento", "Efectos característicos")
    "mo_chispa":    (MO, (885, 604, 957, 659), 32, 32, True),   # impacto (2)
    "mo_impacto":   (MO, (985, 602, 1068, 659), 32, 32, True),  # impacto (3)
    "mo_golpe":     (MO, (1092, 602, 1189, 659), 64, 32, True), # impacto grande (4)
    "mo_estela":    (MO, (893, 717, 995, 757), 64, 32, True),   # estela de movimiento
    "mo_tajo":      (MO, (1111, 708, 1186, 762), 32, 32, True), # arco del salto / zarpazo
    "mo_huella":    (MO, (797, 821, 875, 878), 32, 32, True),   # huella
    "mo_espiral":   (MO, (897, 823, 970, 878), 32, 32, True),   # mareo
    "mo_nube":      (MO, (989, 823, 1077, 878), 32, 32, True),  # nube de polvo
    "mo_salto":     (MO, (1093, 830, 1196, 877), 64, 32, True), # saltos
    # SEÑOR DE LA COSTA ("Secuencia de salpicadura", "de mordisco", "de onda de agua")
    "sc_gota":      (SC, (178, 817, 251, 858), 32, 32, True),   # salpicadura (3)
    "sc_salpica":   (SC, (337, 804, 415, 858), 32, 32, True),   # salpicadura (5)
    "sc_fauces":    (SC, (631, 798, 710, 861), 64, 64, True),   # fauces abiertas (3)
    "sc_cierra":    (SC, (797, 798, 881, 861), 64, 64, True),   # fauces cerradas (5)
    "sc_ola":       (SC, (351, 950, 478, 990), 64, 32, True),   # onda de agua (3)
    "sc_oleaje":    (SC, (683, 935, 869, 995), 64, 32, True),   # onda de agua (5)
    # HIGUMA ("Secuencia de impacto", "Secuencia de movimiento", "Efectos característicos")
    "hg_tajito":    (HG, (186, 806, 240, 852), 32, 32, True),   # corte (3)
    "hg_tajo":      (HG, (346, 799, 419, 853), 32, 32, True),   # corte (5)
    "hg_rafaga":    (HG, (532, 815, 610, 850), 32, 32, True),   # desplazamiento (2)
    "hg_carrera":   (HG, (801, 803, 878, 853), 32, 32, True),   # desplazamiento (5)
    "hg_media":     (HG, (37, 941, 174, 999), 64, 32, True),    # media luna
    "hg_destello":  (HG, (214, 938, 301, 1004), 32, 32, True),  # destello
    "hg_corte":     (HG, (337, 940, 483, 995), 64, 32, True),   # corte en el aire
    "hg_polvo":     (HG, (501, 942, 674, 1004), 64, 32, True),  # golpe y polvo
    "hg_viento":    (HG, (687, 942, 869, 999), 64, 32, True),   # tajo de viento
}
CONTORNO = {"lk_onda": (56, 64, 104), "lk_carga": (56, 64, 104), "bn_viento": (56, 64, 104),
            "ya_estela": (56, 64, 104), "ya_ondas": (56, 64, 104), "bk_estela": (56, 64, 104),
            "mo_estela": (56, 64, 104), "mo_tajo": (56, 64, 104),
            "lk_humo": (72, 72, 88), "bn_humo": (72, 72, 88)}


def simbolo(nombre):
    """lk_mira -> LkMira (para gBattleAnimSpriteGfx_OP_LkMira y gOPLkMiraSpriteTemplate)."""
    return "".join(p.capitalize() for p in nombre.split("_"))


def tag(nombre):
    return "ANIM_TAG_OP_" + nombre.upper()


def bloque(texto, ini, fin, nuevo, ancla, antes=False):
    """Pone 'nuevo' entre las marcas ini/fin; la primera vez, junto a la línea 'ancla'."""
    if ini in texto:
        i = texto.index(ini)
        j = texto.index(fin, i) + len(fin)
        return texto[:i] + ini + nuevo + fin + texto[j:]
    k = texto.index(ancla)
    if not antes:
        k += len(ancla)
    return texto[:k] + ini + nuevo + fin + texto[k:]


def registrar(hechos):
    # constantes: van detrás del último efecto de Shanks y ANIM_TAG_COUNT apunta al último
    p = os.path.join(RAIZ, "include/constants/battle_anim.h")
    t = open(p).read()
    base = int(re.search(r"#define ANIM_TAG_OP_SH_BARCO\s+\(ANIM_SPRITES_START \+ (\d+)\)", t).group(1))
    nuevo = "".join("#define %-40s(ANIM_SPRITES_START + %d)\n" % (tag(n), base + 1 + i) for i, n in enumerate(hechos))
    t = bloque(t, "// ONE PIECE TRIPULACION BEGIN\n", "// ONE PIECE TRIPULACION END\n", nuevo,
               "#define ANIM_TAG_COUNT", antes=True)
    t = re.sub(r"#define ANIM_TAG_COUNT(\s+)GET_TRUE_SPRITE_INDEX\(\w+ \+ 1\)",
               r"#define ANIM_TAG_COUNT\1GET_TRUE_SPRITE_INDEX(%s + 1)" % tag(hechos[-1]), t)
    open(p, "w").write(t)

    p = os.path.join(RAIZ, "include/op_battle_anims.h")
    t = open(p).read()
    t = bloque(t, "// ONE PIECE TRIPULACION BEGIN\n", "// ONE PIECE TRIPULACION END\n",
               "".join("OP_PIEZA(%s)\n" % simbolo(n) for n in hechos), "OP_PIEZA(ShBarco)\n")
    open(p, "w").write(t)

    p = os.path.join(RAIZ, "src/data/battle_anim.h")
    t = open(p).read()
    tam = {(32, 32): "0x200", (64, 32): "0x400", (64, 64): "0x800"}
    nuevo = "".join("    BATTLE_ANIMATION(%s, gBattleAnimSpriteGfx_OP_%s, %s, gBattleAnimSpritePal_OP_%s),\n"
                    % (tag(n), simbolo(n), tam[EFECTOS[n][2:4]], simbolo(n)) for n in hechos)
    ancla = re.search(r"    BATTLE_ANIMATION\(ANIM_TAG_OP_SH_BARCO,[^\n]*\n", t).group(0)
    t = bloque(t, "    // ONE PIECE TRIPULACION BEGIN\n", "    // ONE PIECE TRIPULACION END\n", nuevo, ancla)
    open(p, "w").write(t)

    p = os.path.join(RAIZ, "src/op_battle_anims.c")
    t = open(p).read()
    gfx = "".join(
        'const u32 gBattleAnimSpriteGfx_OP_%s[] = INCGFX_U32("graphics/battle_anims/sprites/onepiece/%s.png", ".4bpp.smol");\n'
        'const u16 gBattleAnimSpritePal_OP_%s[] = INCGFX_U16("graphics/battle_anims/sprites/onepiece/%s.pal", ".gbapal");\n'
        % (simbolo(n), n, simbolo(n), n) for n in hechos)
    ancla = re.search(r"const u16 gBattleAnimSpritePal_OP_ShBarco\[\][^\n]*\n", t).group(0)
    t = bloque(t, "// ONE PIECE TRIPULACION GFX BEGIN (op_tools/sprites/efectos_tripulacion.py)\n",
               "// ONE PIECE TRIPULACION GFX END\n", gfx, ancla)
    pl = "".join("PLANTILLA(gOP%sSpriteTemplate, %s, %dx%d, OP_AnimLineal);\n"
                 % (simbolo(n), tag(n), EFECTOS[n][2], EFECTOS[n][3]) for n in hechos)
    ancla = re.search(r"PLANTILLA\(gOPShBarcoSpriteTemplate[^\n]*\n", t).group(0)
    t = bloque(t, "// ONE PIECE TRIPULACION PLANTILLAS BEGIN\n", "// ONE PIECE TRIPULACION PLANTILLAS END\n", pl, ancla)
    open(p, "w").write(t)


def main():
    laminas = {lam: np.array(Image.open(lam).convert("RGB")).astype(int) for lam in (LK, BN, YA, BK, MO, SC, HG)}
    os.makedirs(DEST, exist_ok=True)
    hechas = []
    for nombre, (lam, caja, w, h, oscuro) in EFECTOS.items():
        im = L.reducir(ES.recorta(laminas[lam], caja, oscuro), w, h, margen=1 if nombre in CONTORNO else 0, abajo=False)
        if nombre in CONTORNO:
            im = ES.contorno(im, CONTORNO[nombre])
        pal = L.paleta_croma([im])
        L.guardar(L.indexar(im, pal), TRANSP, pal, os.path.join(DEST, nombre + ".png"))
        L.jasc(os.path.join(DEST, nombre + ".pal"), [TRANSP] + pal)
        hechas.append(im)
    F2.generar()                                  # Fase 2: un efecto por técnica, de su fila de la tabla
    EFECTOS.update(F2.EFECTOS)
    registrar(list(EFECTOS))
    print("efectos de la tripulación:", len(EFECTOS))
    if "--preview" in sys.argv:
        c = Image.new("RGB", (9 * 136, 9 * 80), (150, 190, 230))
        for i, im in enumerate(hechas):
            g = im.resize((im.width * 2, im.height * 2), 0)
            c.paste(g, ((i % 9) * 136, (i // 9) * 80), g)
        c.save(sys.argv[-1])


if __name__ == "__main__":
    main()
