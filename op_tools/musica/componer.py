#!/usr/bin/env python3
"""Música original de One-Piecemon (no usa melodías de nadie).

Escribe los MIDI en sound/songs/midi/ y el voicegroup sound/voicegroups/onepiece.inc
(acordeón, guitarra, flauta, silbato, pizzicato, cuerdas, trompetas, tuba, timbales
y batería, con las muestras que ya trae el juego).

  mus_sailing.mid    -> «Mar del East Blue»      (intro, título)
  mus_littleroot.mid -> «Villa Foosha»            (el pueblo y las casas)
  mus_dewford.mid    -> «Taberna del Partys Bar»  (el bar de Makino)
  mus_vs_wild.mid    -> «¡Al abordaje!»           (combates)

Uso: python3 op_tools/musica/componer.py
"""
import os, re, struct

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
MIDI = os.path.join(RAIZ, "sound/songs/midi")
PPQ = 96

# ------------------------------------------------------------------ instrumentos (programa GM)
DRUMS, PIANO, ACORDEON, GUITARRA, BAJO, PIZZ, ARPA, TIMBAL, CUERDAS, TROMPETA, TUBA, TROMPA, OBOE, FLAUTA, SILBATO = \
    0, 1, 21, 24, 33, 45, 46, 47, 48, 56, 58, 60, 68, 73, 78
SQ = "\tvoice_square_1 60, 0, 0, 2, 0, 0, 15, 0"
VOCES = {
    DRUMS: "\tvoice_keysplit_all voicegroup_emerald_drumset_1",
    PIANO: "\tvoice_keysplit voicegroup_piano_keysplit, keysplit_piano",
    ACORDEON: "\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_accordion, 255, 0, 255, 165",
    GUITARRA: "\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_nylon_str_guitar, 255, 249, 25, 76",
    BAJO: "\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_fingered_bass, 255, 253, 0, 149",
    PIZZ: "\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_pizzicato_strings, 255, 216, 0, 165",
    ARPA: "\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_harp, 255, 242, 51, 242",
    TIMBAL: "\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_timpani, 255, 246, 0, 226",
    CUERDAS: "\tvoice_keysplit voicegroup_strings_keysplit, keysplit_strings",
    TROMPETA: "\tvoice_keysplit voicegroup_trumpet_keysplit, keysplit_trumpet",
    TUBA: "\tvoice_keysplit voicegroup_tuba_keysplit, keysplit_tuba",
    TROMPA: "\tvoice_keysplit voicegroup_french_horn_keysplit, keysplit_french_horn",
    OBOE: "\tvoice_directsound 60, 0, DirectSoundWaveData_sd90_classical_oboe, 255, 0, 255, 165",
    FLAUTA: "\tvoice_directsound 60, 0, DirectSoundWaveData_sc88pro_flute, 255, 0, 255, 165",
    SILBATO: "\tvoice_directsound 60, 0, DirectSoundWaveData_sd90_classical_whistle, 255, 0, 255, 127",
}
# batería (voicegroup_emerald_drumset_1)
BOMBO, CAJA, PALMAS, CAJA2, TOM_G, TOM_M, PLATILLO, PANDERETA = 36, 38, 39, 40, 41, 45, 49, 54

NOTAS = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def nota(n):
    m = re.fullmatch(r"([A-G])([#b]?)(-?\d)", n)
    v = NOTAS[m.group(1)] + {"#": 1, "b": -1, "": 0}[m.group(2)]
    return 12 * (int(m.group(3)) + 1) + v


def frase(texto):
    """'A4:1 D5:0.5 r:1 [D4,F#4]:2' -> [(notas, beats)]"""
    out = []
    for tok in texto.split():
        n, d = tok.rsplit(":", 1)
        if n == "r":
            out.append(([], float(d)))
        elif n.startswith("["):
            out.append(([nota(x) for x in n[1:-1].split(",")], float(d)))
        else:
            out.append(([nota(n)], float(d)))
    return out


ACORDES = {"": [0, 4, 7], "m": [0, 3, 7], "7": [0, 4, 7, 10], "m7": [0, 3, 7, 10]}


def acorde(simb, octava=3):
    m = re.fullmatch(r"([A-G][#b]?)(m7|m|7|)", simb)
    raiz = nota(m.group(1) + str(octava))
    return [raiz + i for i in ACORDES[m.group(2)]]


class Cancion:
    def __init__(self, tempo):
        self.ev = []          # (tick, orden, bytes)
        self.tempo = tempo
        self.fin = 0

    def canal(self, ch, prog, vol, pan=64):
        self.ev += [(0, 0, bytes([0xC0 | ch, prog])), (0, 0, bytes([0xB0 | ch, 7, vol])),
                    (0, 0, bytes([0xB0 | ch, 10, pan]))]

    def poner(self, ch, notas, inicio, beats, vel=96, gate=0.92):
        t0 = int(round(inicio * PPQ)); t1 = t0 + max(1, int(round(beats * PPQ * gate)))
        for n in notas:
            self.ev.append((t0, 2, bytes([0x90 | ch, n, vel])))
            self.ev.append((t1, 1, bytes([0x80 | ch, n, 0])))
        self.fin = max(self.fin, int(round((inicio + beats) * PPQ)))

    def melodia(self, ch, texto, inicio=0.0, vel=100, gate=0.9, transp=0):
        t = inicio
        for notas, d in frase(texto):
            if notas:
                self.poner(ch, [n + transp for n in notas], t, d, vel, gate)
            t += d
        return t

    def guardar(self, ruta, compas):
        total = max(self.fin, 1)
        total = -(-total // int(compas * PPQ)) * int(compas * PPQ)
        us = int(60_000_000 / self.tempo)
        ev = [(0, -2, b"\xff\x51\x03" + us.to_bytes(3, "big")), (0, -1, b"\xff\x06\x01["),
              (total, 9, b"\xff\x06\x01]")] + self.ev
        ev.sort(key=lambda e: (e[0], e[1]))
        datos, ant = bytearray(), 0
        for t, _, b in ev:
            datos += vlq(t - ant) + b
            ant = t
        datos += vlq(0) + b"\xff\x2f\x00"
        with open(ruta, "wb") as f:
            f.write(b"MThd" + struct.pack(">IHHH", 6, 0, 1, PPQ))
            f.write(b"MTrk" + struct.pack(">I", len(datos)) + datos)


def vlq(v):
    out = [v & 0x7F]
    v >>= 7
    while v:
        out.append(0x80 | (v & 0x7F)); v >>= 7
    return bytes(reversed(out))


# ------------------------------------------------------------------ «Mar del East Blue» (6/8, Re mayor)
def mar_del_east_blue():
    c = Cancion(108)
    c.canal(0, ACORDEON, 100, 60); c.canal(1, FLAUTA, 70, 76); c.canal(2, TUBA, 92, 64)
    c.canal(3, GUITARRA, 80, 44); c.canal(4, DRUMS, 70); c.canal(5, CUERDAS, 50, 84)
    mel = ("A4:1 D5:0.5 D5:1 E5:0.5  F#5:1 E5:0.5 D5:1.5  B4:1 D5:0.5 G5:1 F#5:0.5  E5:1.5 r:0.5 C#5:0.5 E5:0.5 "
           "F#5:1 A5:0.5 A5:1 F#5:0.5  D5:1 F#5:0.5 B4:1.5  G5:1 F#5:0.5 E5:1 C#5:0.5  D5:3 "
           "B4:1 C#5:0.5 D5:1 B4:0.5  G4:1 B4:0.5 D5:1.5  A4:1 F#4:0.5 A4:1 D5:0.5  E5:1.5 E5:0.5 F#5:0.5 G5:0.5 "
           "A5:1 F#5:0.5 D5:1 F#5:0.5  G5:1 E5:0.5 B4:1 G5:0.5  F#5:1 E5:0.5 C#5:1 E5:0.5  D5:2 r:1")
    c.melodia(0, mel, vel=104)
    c.melodia(1, " ".join(mel.split()[27:]), inicio=24, vel=80, transp=12)   # la flauta dobla la 2.ª mitad
    acs = ["D", "D", "G", "A", "D", "Bm", ("G", "A"), "D", "Bm", "G", "D", "A", "D", "G", "A", "D"]
    for b, a in enumerate(acs):
        t = b * 3
        pares = a if isinstance(a, tuple) else (a, a)
        for k, s in enumerate(pares):
            ac = acorde(s, 3)
            c.poner(2, [ac[0] - 12], t + 1.5 * k, 1.4, 100)                          # tuba
            arp = [ac[0], ac[1], ac[2]]
            for j in range(3):
                c.poner(3, [arp[j] + 12], t + 1.5 * k + 0.5 * j, 0.5, 70 + 10 * (j == 0))  # guitarra
        c.poner(5, acorde(pares[0], 4), t, 3, 60, gate=1.0)                          # colchón de cuerdas
        c.poner(4, [BOMBO], t, 0.5, 90); c.poner(4, [PANDERETA], t + 1.5, 0.5, 60)
        c.poner(4, [PANDERETA], t + 2.5, 0.5, 40)
    c.guardar(os.path.join(MIDI, "mus_sailing.mid"), 3)


# ------------------------------------------------------------------ «Villa Foosha» (vals, Sol mayor)
def villa_foosha():
    c = Cancion(138)
    c.canal(0, FLAUTA, 96, 64); c.canal(1, ACORDEON, 64, 80); c.canal(2, BAJO, 90, 64)
    c.canal(3, PIZZ, 78, 48); c.canal(4, CUERDAS, 44, 84); c.canal(5, DRUMS, 40)
    mel = ("D5:1 G5:1 B5:1  A5:2 G5:1  E5:1 G5:1 C6:1  B5:2 r:1  B5:1 A5:1 G5:1  E5:1.5 F#5:0.5 G5:1 "
           "A5:1.5 G5:0.5 F#5:1  D5:2 r:1  D5:1 G5:1 B5:1  D6:1.5 C6:0.5 B5:1  C6:1 E5:1 G5:1  Eb5:2 G5:1 "
           "D5:1 G5:1 B5:1  A5:1.5 B5:0.5 A5:1  G5:3  r:3")
    c.melodia(0, mel, vel=100, gate=0.95)
    contra = ("B4:3 C5:3 C5:3 D5:3 B4:3 C5:3 D5:3 F#4:3 B4:3 F4:3 E4:3 Eb4:3 B4:3 C5:1.5 F#4:1.5 B4:3 D5:3")
    c.melodia(1, contra, vel=70, gate=1.0)
    acs = ["G", "G", "C", "G", "Em", "Am", "D", "D", "G", "G7", "C", "Cm", "G", "D", "G", "G"]
    for b, a in enumerate(acs):
        t = b * 3
        ac = acorde(a, 3)
        c.poner(2, [ac[0] - 12], t, 1, 100)
        c.poner(2, [ac[2] - 12], t + 2, 1, 80)
        c.poner(3, [n + 12 for n in ac[:3]], t + 1, 1, 70)
        c.poner(3, [n + 12 for n in ac[:3]], t + 2, 1, 60)
        c.poner(4, acorde(a, 4)[:3], t, 3, 60, gate=1.0)
        c.poner(5, [PANDERETA], t, 0.5, 40)
    c.guardar(os.path.join(MIDI, "mus_littleroot.mid"), 3)


# ------------------------------------------------------------------ «Taberna del Partys Bar» (giga, La menor)
def taberna():
    c = Cancion(168)
    c.canal(0, ACORDEON, 104, 60); c.canal(1, SILBATO, 60, 84); c.canal(2, TUBA, 96, 64)
    c.canal(3, PIZZ, 84, 40); c.canal(4, DRUMS, 78); c.canal(5, GUITARRA, 72, 90)
    mel = ("A4:0.5 C5:0.5 E5:0.5 A5:1 E5:0.5  C5:0.5 B4:0.5 A4:0.5 E4:1.5  G4:0.5 B4:0.5 D5:0.5 G5:1 D5:0.5 "
           "B4:0.5 D5:0.5 G4:0.5 B4:1.5  A4:0.5 C5:0.5 F5:0.5 A5:1 F5:0.5  E5:0.5 G5:0.5 C5:0.5 E5:1.5 "
           "D5:0.5 F5:0.5 A5:0.5 F5:0.5 E5:0.5 D5:0.5  E5:0.5 G#5:0.5 B5:0.5 E5:1.5 "
           "A5:0.5 G5:0.5 E5:0.5 A5:1 E5:0.5  C5:0.5 D5:0.5 E5:0.5 A4:1.5  C5:0.5 E5:0.5 G5:0.5 C6:1 G5:0.5 "
           "B5:0.5 A5:0.5 G5:0.5 D5:1.5  C5:0.5 F5:0.5 A5:0.5 C6:1 A5:0.5  B5:0.5 G5:0.5 D5:0.5 B4:1.5 "
           "C5:0.5 B4:0.5 A4:0.5 G#4:1.5  A4:3")
    fin = c.melodia(0, mel, vel=106, gate=0.85)
    c.melodia(0, mel, inicio=fin, vel=106, gate=0.85)
    c.melodia(1, mel, inicio=fin, vel=70, gate=0.85, transp=12)       # el silbato se une en la repetición
    acs = ["Am", "Am", "G", "G", "F", "C", "Dm", "E", "Am", "Am", "C", "G", "F", "G", ("Am", "E"), "Am"] * 2
    for b, a in enumerate(acs):
        t = b * 3
        pares = a if isinstance(a, tuple) else (a, a)
        for k, s in enumerate(pares):
            ac = acorde(s, 3)
            c.poner(2, [ac[0] - 12 if k == 0 else ac[2] - 24], t + 1.5 * k, 1.0, 104)
            for j in (0.5, 1.0):
                c.poner(3, [n + 12 for n in ac], t + 1.5 * k + j, 0.4, 72)
            c.poner(5, [n + 12 for n in ac], t + 1.5 * k, 0.4, 60)
        c.poner(4, [BOMBO], t, 0.5, 100); c.poner(4, [PANDERETA], t + 1.5, 0.5, 80)
        c.poner(4, [PANDERETA], t + 1, 0.5, 46); c.poner(4, [PANDERETA], t + 2.5, 0.5, 46)
        if b % 2 == 1:
            c.poner(4, [PALMAS], t + 1.5, 0.5, 80)
    c.guardar(os.path.join(MIDI, "mus_dewford.mid"), 3)


# ------------------------------------------------------------------ «¡Al abordaje!» (combate, Mi menor)
def al_abordaje():
    c = Cancion(168)
    c.canal(0, TROMPETA, 104, 64); c.canal(1, CUERDAS, 74, 84); c.canal(2, BAJO, 104, 64)
    c.canal(3, TIMBAL, 90, 50); c.canal(4, DRUMS, 92); c.canal(5, TROMPA, 70, 40); c.canal(6, ACORDEON, 62, 96)
    intro = "E4:0.5 E4:0.5 r:0.5 E4:0.5 G4:0.5 B4:0.5 D5:0.5 D#5:0.5"
    mel = ("E5:0.75 E5:0.25 G5:0.5 B5:0.5 A5:1 G5:1  F#5:0.5 G5:0.5 F#5:0.5 E5:0.5 B4:2 "
           "C5:0.75 E5:0.25 G5:0.5 C6:0.5 B5:1 A5:1  D5:0.5 F#5:0.5 A5:0.5 D6:0.5 C6:1 A5:1 "
           "B5:1.5 A5:0.5 G5:1 F#5:1  G5:0.5 F#5:0.5 E5:0.5 D5:0.5 E5:2 "
           "C5:0.5 E5:0.5 G5:0.5 E5:0.5 C6:1 G5:1  B4:0.5 D#5:0.5 F#5:0.5 B5:0.5 A5:1 F#5:1 "
           "A5:1 C6:1 E6:1.5 D6:0.5  C6:1 G5:1 E5:1.5 G5:0.5  F#5:1 A5:1 D6:1.5 C6:0.5  B5:2 E5:2 "
           "A5:0.5 B5:0.5 C6:1 B5:0.5 A5:0.5 G5:1  E5:0.5 F#5:0.5 G5:1 A5:0.5 B5:0.5 C6:1 "
           "B5:1 A5:0.5 G5:0.5 F#5:1 D#5:1  B4:0.5 B4:0.5 r:0.5 B4:0.5 D#5:0.5 F#5:0.5 A5:0.5 B5:0.5")
    c.melodia(0, intro, vel=96, gate=0.8)
    c.melodia(0, mel, inicio=4, vel=108, gate=0.88)
    c.melodia(6, " ".join(mel.split()[44:]), inicio=4 + 32, vel=76, gate=0.85, transp=-12)
    acs = ["Em", "Em", "C", "D", "Em", "Em", "C", "B", "Am", "C", "D", "Em", "Am", "C", "B", "B"]
    for k in range(8):                                                        # compás de entrada
        c.poner(2, [nota("E2")], k * 0.5, 0.45, 110)
    c.poner(4, [CAJA], 3, 0.25, 90); c.poner(4, [CAJA], 3.25, 0.25, 100)
    c.poner(4, [CAJA], 3.5, 0.25, 110); c.poner(4, [CAJA], 3.75, 0.25, 120)
    for b, a in enumerate(acs):
        t = 4 + b * 4
        ac = acorde(a, 3)
        for k in range(8):
            c.poner(2, [ac[0] - 12 + (12 if k % 4 == 3 else 0)], t + k * 0.5, 0.45, 108)
        c.poner(1, acorde(a, 4)[:3], t, 4, 70, gate=1.0)
        for k in (0, 1.5, 2, 3):
            c.poner(5, [n for n in ac[:3]], t + k, 0.4 if k != 0 else 1.0, 80)
        if b % 2 == 0:
            c.poner(3, [ac[0] - 12], t, 1, 100)
        for k in range(4):
            c.poner(4, [BOMBO if k % 2 == 0 else CAJA], t + k, 0.5, 112 if k % 2 == 0 else 104)
            c.poner(4, [PANDERETA], t + k + 0.5, 0.25, 50)
        if b % 2 == 1:
            c.poner(4, [BOMBO], t + 2.5, 0.5, 96)
        if b % 4 == 0:
            c.poner(4, [PLATILLO], t, 1, 90)
    c.poner(4, [TOM_M], 4 + 15 * 4 + 2, 0.5, 100); c.poner(4, [TOM_G], 4 + 15 * 4 + 3, 0.5, 110)
    c.guardar(os.path.join(MIDI, "mus_vs_wild.mid"), 4)


def voicegroup():
    with open(os.path.join(RAIZ, "sound/voicegroups/onepiece.inc"), "w") as f:
        f.write("voice_group onepiece\n")
        for i in range(128):
            f.write(VOCES.get(i, SQ) + "\n")
    vg = os.path.join(RAIZ, "sound/voice_groups.inc")
    s = open(vg).read()
    if "onepiece.inc" not in s:
        s = s.rstrip("\n") + '\n.include "sound/voicegroups/onepiece.inc"\n'
        open(vg, "w").write(s)
    cfg = os.path.join(MIDI, "midi.cfg")
    s = open(cfg).read()
    for nombre, vol in (("mus_sailing", 90), ("mus_littleroot", 96), ("mus_dewford", 90), ("mus_vs_wild", 88)):
        s = re.sub(r"(?m)^%s\.mid:.*$" % nombre, "%-31s-E -R50 -G_onepiece -V%03d" % (nombre + ".mid:", vol), s)
    open(cfg, "w").write(s)


if __name__ == "__main__":
    voicegroup()
    mar_del_east_blue(); villa_foosha(); taberna(); al_abordaje()
    print("Música: mus_sailing, mus_littleroot, mus_dewford, mus_vs_wild + voicegroup onepiece")
