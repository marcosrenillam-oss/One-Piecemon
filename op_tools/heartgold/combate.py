#!/usr/bin/env python3
"""Combates de One-Piecemon en HeartGold: personajes (en huecos de especie), sus técnicas
(en huecos de movimiento, con la animación del movimiento del que toman el sitio), sprites,
iconos y altura en pantalla. Se ejecuta sobre la carpeta de pokeheartgold:

    python3 combate.py CARPETA

Los datos salen de las láminas del usuario (tabla de técnicas de Luffy) y de lo ya definido
para Esmeralda."""
import json
import os
import re
import struct
import sys

import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import nsbmd
import combate_sprites as CS
import textos_combate

NORMAL, LUCHA, ACERO, AGUA, SINIESTRO = 0, 1, 8, 11, 17      # TYPE_*
FISICO, ESTADO = 0, 2

# técnica: clave -> (movimiento que cede el sitio, nombre, tipo, potencia, precisión, PP, extra, descripción)
# extra: None (golpe normal), "multi", "flinch", "prio", "crit" o "igual" (conserva el efecto del donante)
TECNICAS = {
    "pistol": ("MACH_PUNCH", "Goma Pistol", LUCHA, 40, 100, 30, "prio", "Estira el brazo y\ngolpea antes que\nnadie."),
    "gatling": ("COMET_PUNCH", "Goma Gatling", LUCHA, 18, 100, 20, "multi", "Lluvia de puños:\ngolpea de 2 a 5\nveces."),
    "bazooka": ("MEGA_PUNCH", "Goma Bazooka", LUCHA, 85, 90, 15, None, "Estira los dos\nbrazos y golpea\ncon fuerza."),
    "bullet": ("HEADBUTT", "Goma Bullet", LUCHA, 70, 100, 15, "flinch", "Embiste como una\nbala. Puede hacer\nretroceder."),
    "jetpistol": ("BULLET_PUNCH", "Jet Pistol", LUCHA, 75, 100, 15, "prio", "Un Pistol a toda\nvelocidad. Golpea\nprimero."),
    "whip": ("LOW_KICK", "Goma Whip", LUCHA, 65, 100, 20, None, "Barre al rival\ncon la pierna\nestirada."),
    "rocket": ("TAKE_DOWN", "Goma Rocket", NORMAL, 80, 95, 15, None, "Sale disparado\ncontra el rival\ncomo un cohete."),
    "stamp": ("STOMP", "Goma Stamp", LUCHA, 75, 100, 15, "flinch", "Pisotón elástico.\nPuede hacer\nretroceder."),
    "balloon": ("PROTECT", "Goma Balloon", NORMAL, 0, 0, 10, "igual", "Se hincha como\nun globo y frena\nel golpe."),
    "sling": ("BODY_SLAM", "Goma Sling", NORMAL, 85, 100, 15, None, "Rebota y carga\ncon mucho más\nimpulso."),
    "gigant": ("HAMMER_ARM", "Gigant Pistol", LUCHA, 120, 85, 10, None, "Un Pistol con el\npuño gigante."),
    "cannon": ("SKY_UPPERCUT", "Goma Cannon", LUCHA, 90, 90, 15, None, "Golpe con gran\nretroceso de los\nbrazos."),
    "hammer": ("BRICK_BREAK", "Goma Hammer", LUCHA, 85, 95, 15, None, "Martillazo\nelástico de mucho\npoder."),
    "elephant": ("DYNAMIC_PUNCH", "Elephant Gun", LUCHA, 120, 85, 10, None, "Puñetazo enorme\ncubierto de Haki."),
    "kong": ("CLOSE_COMBAT", "Kong Gun", LUCHA, 125, 85, 10, None, "Golpe potentísimo\ncon Haki."),
    "hydra": ("ARM_THRUST", "Goma Hydra", LUCHA, 25, 100, 10, "multi", "Golpes desde\nvarios lados: de\n2 a 5 veces."),
    "meteor": ("METEOR_MASH", "Goma Meteor", LUCHA, 130, 85, 5, None, "Sube y cae con un\ngolpe elástico\ntremendo."),
    "kingkong": ("SUPERPOWER", "King Kong Gun", LUCHA, 140, 90, 5, None, "Un Kong Gun aún\nmás colosal."),
    "tornado": ("ROLLING_KICK", "Goma Tornado", LUCHA, 110, 95, 10, None, "Gira el cuerpo y\ngolpea como un\ntorbellino."),
    "sky": ("JUMP_KICK", "Goma Sky", NORMAL, 115, 95, 10, "crit", "Salta por el aire\ny ataca desde\narriba."),
    "bajrang": ("FOCUS_PUNCH", "Bajrang Gun", LUCHA, 150, 90, 5, None, "El puñetazo final,\ngigantesco y\ndevastador."),
    # rivales
    "tajo": ("SLASH", "Tajo", ACERO, 40, 100, 35, "crit", "Un tajo directo."),
    "empujon": ("POUND", "Empujón", NORMAL, 35, 100, 35, None, "Aparta al rival\nde un empujón."),
    "intimidar": ("GROWL", "Intimidar", NORMAL, 0, 100, 30, "igual", "Baja el Ataque\ndel rival."),
    "guardia": ("HARDEN", "Guardia", NORMAL, 0, 0, 30, "igual", "Sube su Defensa."),
    "mazazo": ("BONE_CLUB", "Mazazo", NORMAL, 45, 90, 25, None, "Golpea con la\nmaza."),
    "barrido": ("SLAM", "Barrido", NORMAL, 55, 90, 20, None, "Barre con todas\nsus fuerzas."),
    "hachazo": ("METAL_CLAW", "Hachazo", ACERO, 55, 95, 25, None, "Un golpe seco con\nla mano de hacha."),
    "fuerte": ("STRENGTH", "Golpe fuerte", LUCHA, 65, 100, 15, None, "Un puñetazo con\ntodo su peso."),
}
EFECTO_DE = {None: "POUND", "multi": "COMET_PUNCH", "flinch": "HEADBUTT", "prio": "MACH_PUNCH", "crit": "KARATE_CHOP"}

LUFFY = [(1 if n == 0 else 5 * n, t) for n, t in enumerate(
    ["pistol", "gatling", "bazooka", "bullet", "jetpistol", "whip", "rocket", "stamp", "balloon", "sling", "gigant",
     "cannon", "hammer", "elephant", "kong", "hydra", "meteor", "kingkong", "tornado", "sky", "bajrang"])]

# especie: hueco -> dict. stats = (PS, ATQ, DEF, VEL, AT.ESP, DEF.ESP)
ESPECIES = {
    "BULBASAUR": dict(nombre="LUFFY", sprite=("luffy", "base"), alto=66, stats=(60, 80, 50, 75, 40, 45),
                      tipos=(LUCHA, LUCHA), aprende=LUFFY, evo=(45, "IVYSAUR"), exp=100, icono="luffy"),
    "IVYSAUR": dict(nombre="LUFFY G2", sprite=("luffy", "g2"), alto=66, stats=(70, 105, 60, 115, 50, 60),
                    tipos=(LUCHA, LUCHA), aprende=LUFFY, evo=(65, "VENUSAUR"), exp=140, icono="luffy_g2"),
    "VENUSAUR": dict(nombre="LUFFY G3", sprite=("luffy", "g3"), alto=74, stats=(85, 130, 80, 80, 55, 70),
                     tipos=(LUCHA, LUCHA), aprende=LUFFY, evo=(75, "CHARMANDER"), exp=180, icono="luffy_g3"),
    "CHARMANDER": dict(nombre="LUFFY G4", sprite=("luffy", "g4"), alto=74, stats=(95, 140, 110, 105, 60, 80),
                       tipos=(LUCHA, LUCHA), aprende=LUFFY, evo=(85, "CHARMELEON"), exp=210, icono="luffy_g4"),
    "CHARMELEON": dict(nombre="LUFFY G5", sprite=("luffy", "g5"), alto=74, stats=(110, 150, 110, 130, 90, 100),
                       tipos=(LUCHA, LUCHA), aprende=LUFFY, evo=None, exp=240, icono="luffy_g5"),
    "SQUIRTLE": dict(nombre="HIGUMA", sprite=("higuma", "base"), alto=72, stats=(55, 60, 50, 45, 30, 40),
                     tipos=(NORMAL, ACERO), aprende=[(1, "tajo"), (1, "empujon"), (1, "intimidar"), (5, "guardia")],
                     evo=None, exp=220, icono="higuma"),
    "WARTORTLE": dict(nombre="ALVIDA", sprite=("alvida", "base"), alto=72, stats=(70, 65, 60, 45, 35, 45),
                      tipos=(NORMAL, LUCHA), aprende=[(1, "mazazo"), (1, "empujon"), (1, "intimidar"), (7, "barrido")],
                      evo=None, exp=240, icono="alvida"),
    "BLASTOISE": dict(nombre="MORGAN", sprite=("morgan", "base"), alto=76, stats=(80, 75, 80, 40, 35, 60),
                      tipos=(ACERO, NORMAL), aprende=[(1, "tajo"), (1, "guardia"), (1, "hachazo"), (9, "fuerte")],
                      evo=None, exp=255, icono="morgan"),
}


def _constantes(phg, fichero, prefijo):
    s = open(os.path.join(phg, "include", "constants", fichero)).read()
    return {m[1]: int(m[2]) for m in re.finditer(r"#define %s(\w+)\s+(\d+)" % prefijo, s)}


def _narc(phg, ruta):
    p = os.path.join(phg, ruta)
    datos, fnt = nsbmd.narc_leer(open(p, "rb").read())
    return p, list(datos), fnt


def _textos(phg, numero, cambios):
    p = os.path.join(phg, "files", "msgdata", "msg", "msg_%s.json" % numero)
    d = json.load(open(p))
    for i, texto in cambios.items():
        d["messages"][i]["en_US"] = texto
    json.dump(d, open(p, "w"), ensure_ascii=False, indent=2)


def movimientos(phg, ids):
    ruta, tabla, fnt = _narc(phg, "files/poketool/waza/waza_tbl.narc")
    original = list(tabla)
    nombres, mayus, desc = {}, {}, {}
    for donante, nombre, tipo, potencia, precision, pp, extra, texto in TECNICAS.values():
        m = ids[donante]
        e = bytearray(original[m])
        efecto, cat, _, _, _, _, prob, rango, prio = struct.unpack_from("<HBBBBBBHb", e, 0)
        if extra != "igual":
            ref = original[ids[EFECTO_DE[extra]]]
            efecto, prob, prio = struct.unpack_from("<H", ref, 0)[0], ref[7], struct.unpack_from("<b", ref, 10)[0]
            cat, rango = FISICO, 0
            if extra == "flinch":
                prob = 20
        struct.pack_into("<HBBBBBBHb", e, 0, efecto, cat, potencia, tipo, precision, pp, prob, rango, prio)
        tabla[m] = bytes(e)
        nombres[m], mayus[m] = nombre, nombre.upper()
        desc[m] = [linea + "\n" for linea in texto.split("\n")]
    open(ruta, "wb").write(nsbmd.narc_escribir(tabla, fnt))
    _textos(phg, "0750", nombres)
    _textos(phg, "0751", mayus)
    _textos(phg, "0749", desc)


def especies(phg, numeros, movs):
    base = os.path.join(phg, "files", "poketool", "personal")
    datos = json.load(open(os.path.join(base, "personal.json")))
    for hueco, esp in ESPECIES.items():
        d = datos["baseStats"][numeros[hueco]]
        assert d["species"] == hueco, (d["species"], hueco)
        d["hp"], d["atk"], d["def"], d["speed"], d["spatk"], d["spdef"] = esp["stats"]
        tipos = {0: "TYPE_NORMAL", 1: "TYPE_FIGHTING", 8: "TYPE_STEEL"}
        d["types"] = [tipos[t] for t in esp["tipos"]]
        assert esp["exp"] <= 255, (hueco, "la experiencia que da cabe en un byte")
        d["expYield"] = esp["exp"]
        d["abilities"] = ["ABILITY_KEEN_EYE", "ABILITY_NONE"]
        d["genderRatio"] = 0
        d["tms"], d["hms"] = [], []
    json.dump(datos, open(os.path.join(base, "personal.json"), "w"), indent=2)

    evo = json.load(open(os.path.join(base, "evo.json")))
    propias = {"SPECIES_" + h for h in ESPECIES}
    evo["evoTable"] = [e for e in evo["evoTable"] if e["baseSpecies"] not in propias]
    for hueco, esp in ESPECIES.items():
        if esp["evo"]:
            evo["evoTable"].append(dict(baseSpecies="SPECIES_" + hueco,
                                        evos=[dict(method="EVO_LEVEL", param=esp["evo"][0],
                                                   target="SPECIES_" + esp["evo"][1])]))
    evo["evoTable"].sort(key=lambda e: numeros.get(e["baseSpecies"][8:], 9999))
    json.dump(evo, open(os.path.join(base, "evo.json"), "w"), indent=2)

    ruta, tabla, fnt = _narc(phg, "files/poketool/personal/wotbl.narc")
    for hueco, esp in ESPECIES.items():
        lista = [movs[TECNICAS[t][0]] | (nivel << 9) for nivel, t in esp["aprende"]]
        assert len(lista) <= 21
        lista.append(0xFFFF)
        if len(lista) % 2:
            lista.append(0)
        tabla[numeros[hueco]] = struct.pack("<%dH" % len(lista), *lista)
    open(ruta, "wb").write(nsbmd.narc_escribir(tabla, fnt))

    _textos(phg, "0237", {numeros[h]: e["nombre"] for h, e in ESPECIES.items()})
    _textos(phg, "0238", {numeros[h]: "{COLOR 255}%s{COLOR 0}" % e["nombre"] for h, e in ESPECIES.items()})


def _paleta_jasc(ruta):
    lineas = open(ruta).read().split("\n")
    return [tuple(map(int, x.split())) for x in lineas[3:3 + int(lineas[2])] if x.strip()]


def iconos(phg, numeros):
    """Los iconos de 32x32 (dos fotogramas) ya dibujados para Esmeralda, pasados a la paleta de
    iconos que el juego le da a cada hueco."""
    carpeta = os.path.join(phg, "files", "poketool", "icongra", "poke_icon")
    pal = _paleta_jasc(os.path.join(carpeta, "poke_icon_00000000.pal"))
    s = open(os.path.join(phg, "src", "pokemon_icon_idx.c")).read()
    cuerpo = s[s.index("sPokemonPalNoBySpeciesAndForm[] = {"):]
    asignada = [int(x) for x in re.findall(r"^\s*(\d+),", cuerpo[:cuerpo.index("};")], re.M)]
    for hueco, esp in ESPECIES.items():
        n = numeros[hueco]
        im = Image.open(os.path.join(AQUI, "..", "..", "graphics", "pokemon", "onepiece", esp["icono"], "icon.png"))
        idx = np.array(im)
        origen = np.array(im.getpalette()[:48]).reshape(16, 3)
        destino = np.array(pal[16 * asignada[n]:16 * asignada[n] + 16])
        mapa = [0] + [1 + int(((destino[1:] - origen[i]) ** 2).sum(1).argmin()) for i in range(1, 16)]
        ruta = os.path.join(carpeta, "poke_icon_%08d.png" % (n + 7))
        fuera = Image.open(ruta)
        nuevo = Image.fromarray(np.array(mapa, np.uint8)[idx], "P")
        nuevo.putpalette(fuera.getpalette())
        nuevo.save(ruta, bits=4)


def sprites(phg, numeros):
    ruta, alturas, fnt = _narc(phg, "files/poketool/pokegra/height.narc")
    for hueco, esp in ESPECIES.items():
        n = numeros[hueco]
        CS.guardar(phg, n, esp["sprite"][0], esp["sprite"][1], esp["alto"])
        carpeta = os.path.join(phg, "files", "poketool", "pokegra", "pokegra", "%04d" % n, "male")
        hueco_abajo = {}
        for cara in ("front", "back"):
            a = np.array(Image.open(os.path.join(carpeta, cara + ".png")))[:, :CS.LADO]
            hueco_abajo[cara] = CS.LADO - 1 - int(np.nonzero((a != 0).any(1))[0].max())
        for k, cara in enumerate(("back", "back", "front", "front")):
            if alturas[4 * n + k]:
                alturas[4 * n + k] = bytes([hueco_abajo[cara]])
    open(ruta, "wb").write(nsbmd.narc_escribir(alturas, fnt))


def sin_entrenador(phg):
    """El protagonista es quien pelea: fuera el dibujo de espaldas del entrenador (Ethan, y su
    copia para los combates en enlace). Cada uno son cinco miembros: el 0 son las celdas y el 4
    el mapa de bits, cifrado."""
    ruta, narc, fnt = _narc(phg, "files/a/0/0/6")
    for dibujo in (0, 15):                  # TRAINER_BACKPIC_ETHAN y ETHAN_2
        celdas = bytearray(narc[5 * dibujo])
        celdas[48:] = bytes(len(celdas) - 48)
        narc[5 * dibujo] = bytes(celdas)
        bits = bytearray(narc[5 * dibujo + 4])
        n = (len(bits) - 48) // 2
        cifra, estado = [0] * n, 0
        for i in range(n - 1, -1, -1):      # el juego descifra de atrás a delante
            cifra[i] = estado & 0xFFFF
            estado = (estado * 0x41C64E6D + 0x6073) & 0xFFFFFFFF
        bits[48:] = struct.pack("<%dH" % n, *cifra)
        narc[5 * dibujo + 4] = bytes(bits)
    open(ruta, "wb").write(nsbmd.narc_escribir(narc, fnt))


def sin_acompanante(phg):
    """En HeartGold el primero del equipo te sigue por el mapa; aquí el primero es el propio
    protagonista, así que nadie va detrás."""
    ruta = os.path.join(phg, "src", "follow_mon.c")
    s = open(ruta).read()
    for firma in ("BOOL FollowMon_IsActive(FieldSystem *fieldSystem) {\n",
                  "BOOL FollowMon_GetPermissionBySpeciesAndMap(int species, u32 mapNo) {\n    BOOL ret;\n"):
        assert s.count(firma) == 1, firma
        s = s.replace(firma, firma + "    return FALSE; // One-Piecemon: sin acompañante\n")
    open(ruta, "w").write(s)


def perder_contra_jefes(phg):
    """Perder contra un jefe vuelve al guion (curados) en vez de mandar al centro Pokémon, que
    aquí no existe."""
    p = os.path.join(phg, "src", "encounter.c")
    s = open(p).read()
    a = "if (encounter->setup->battleType & BATTLE_TYPE_CAN_LOSE) {"
    if a in s:
        assert s.count(a) == 1
        s = s.replace(a, "if ((encounter->setup->battleType & BATTLE_TYPE_CAN_LOSE) // One-Piecemon\n"
                         "                || Save_VarsFlags_CheckFlagInArray(Save_VarsFlags_Get(fieldSystem->saveData), FLAG_ENGAGING_STATIC_POKEMON)) {")
        s = s.replace('#include "constants/game_stats.h"\n', '#include "constants/flags.h"\n#include "constants/game_stats.h"\n')
        open(p, "w").write(s)


def construir(phg):
    numeros = _constantes(phg, "species.h", "SPECIES_")
    movs = _constantes(phg, "moves.h", "MOVE_")
    movimientos(phg, movs)
    especies(phg, numeros, movs)
    sprites(phg, numeros)
    iconos(phg, numeros)
    sin_entrenador(phg)
    sin_acompanante(phg)
    perder_contra_jefes(phg)
    textos_combate.traducir(phg)
    print("combate: %d personajes, %d técnicas" % (len(ESPECIES), len(TECNICAS)))


if __name__ == "__main__":
    construir(sys.argv[1])
