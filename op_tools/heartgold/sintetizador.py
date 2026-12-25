#!/usr/bin/env python3
"""Toca las canciones de musica.py fuera del juego, con las muestras, envolventes y volúmenes de los
bancos de la consola, para poder oírlas y comprobar niveles. Es una aproximación, no el chip real."""
import math
import os
import struct
import wave

import numpy as np

import musica

FRECUENCIA = 32728
CUADRO = 64 * 2728 / 33513982.0          # cada cuánto actualiza la consola las envolventes (s)

_PASOS = [7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 19, 21, 23, 25, 28, 31, 34, 37, 41, 45, 50, 55, 60, 66, 73, 80,
          88, 97, 107, 118, 130, 143, 157, 173, 190, 209, 230, 253, 279, 307, 337, 371, 408, 449, 494, 544,
          598, 658, 724, 796, 876, 963, 1060, 1166, 1282, 1411, 1552, 1707, 1878, 2066, 2272, 2499, 2749,
          3024, 3327, 3660, 4026, 4428, 4871, 5358, 5894, 6484, 7132, 7845, 8630, 9493, 10442, 11487, 12635,
          13899, 15289, 16818, 18500, 20350, 22385, 24623, 27086, 29794, 32767]
_SALTO = [-1, -1, -1, -1, 2, 4, 6, 8]


def _adpcm(b):
    pred, idx = struct.unpack_from("<hB", b, 0)
    idx = max(0, min(88, idx))
    out = []
    for byte in b[4:]:
        for n in (byte & 15, byte >> 4):
            paso = _PASOS[idx]
            dif = paso >> 3
            if n & 1:
                dif += paso >> 2
            if n & 2:
                dif += paso >> 1
            if n & 4:
                dif += paso
            pred = max(-32767, pred - dif) if n & 8 else min(32767, pred + dif)
            idx = max(0, min(88, idx + _SALTO[n & 7]))
            out.append(pred)
    return np.array(out, np.float32) / 32768.0


class Banco:
    def __init__(self, sdat, banco):
        self.s = sdat
        r = sdat.registro(2, banco)
        self.bn = sdat.ficheros[struct.unpack_from("<H", sdat.d, r)[0]]
        self.wars = [struct.unpack_from("<H", sdat.d, r + 4 + 2 * k)[0] for k in range(4)]
        self.muestras = {}

    def zona(self, programa, nota):
        bn = self.bn
        assert programa < struct.unpack_from("<I", bn, 0x38)[0]
        tipo = bn[0x3C + 4 * programa]
        off = struct.unpack_from("<H", bn, 0x3D + 4 * programa)[0]
        if not tipo:
            return None
        if tipo == 16:
            lo, hi = bn[off], bn[off + 1]
            if not lo <= nota <= hi:
                return None
            off += 2 + 12 * (nota - lo) + 2
        elif tipo == 17:
            topes = [t for t in bn[off:off + 8] if t]
            k = next((i for i, t in enumerate(topes) if nota <= t), len(topes) - 1)
            off += 8 + 12 * k + 2
        return struct.unpack_from("<HHBBBBB", bn, off)

    def muestra(self, war, indice):
        clave = (self.wars[war], indice)
        if clave not in self.muestras:
            r = self.s.registro(3, clave[0])
            w = self.s.ficheros[struct.unpack_from("<H", self.s.d, r)[0]]
            o = struct.unpack_from("<I", w, 0x3C + 4 * indice)[0]
            fmt, bucle, hz, _tm, ini, largo = struct.unpack_from("<BBHHHI", w, o)
            crudo = w[o + 12:o + 12 + (ini + largo) * 4]
            if fmt == 2:
                datos, ini_m = _adpcm(crudo), (ini - 1) * 8
            elif fmt == 1:
                datos, ini_m = np.frombuffer(crudo, "<i2").astype(np.float32) / 32768.0, ini * 2
            else:
                datos, ini_m = np.frombuffer(crudo, np.int8).astype(np.float32) / 128.0, ini * 4
            self.muestras[clave] = (datos, bucle, max(0, ini_m), hz)
        return self.muestras[clave]


def _db(v):
    return -90.0 if v <= 0 else max(-90.0, 40.0 * math.log10(v / 127.0))


def _caida(x):
    if x == 127:
        return 0xFFFF
    if x == 126:
        return 0x3C00
    return 2 * x + 1 if x < 50 else 0x1E00 // (126 - x)


def _envolvente(ataque, caida, sosten, suelta, dura, n):
    """Ganancia por muestra: como la consola, en pasos de 5,2 ms y en 1/128 de decibelio*10."""
    tabla = [0, 1, 5, 14, 26, 38, 51, 63, 73, 84, 92, 100, 109, 116, 123, 127, 132, 137, 143]
    tasa = 255 - ataque if ataque < 0x6D else tabla[127 - ataque]
    env, fase, cuadros = -92544, 0, []
    fin_nota = dura / CUADRO
    nivel = int(_db(sosten) * 10) * 128
    k = 0
    while k * CUADRO * FRECUENCIA < n:
        if k >= fin_nota:
            fase = 3
        if fase == 0:
            env = -((-env * tasa) >> 8)
            if env == 0:
                fase = 1
        elif fase == 1:
            env -= _caida(caida)
            if env <= nivel:
                env, fase = nivel, 2
        elif fase == 3:
            env -= _caida(suelta)
        cuadros.append(env)
        if env <= -92544 and fase == 3:
            break
        k += 1
    db = np.array(cuadros, np.float32) / 128.0 / 10.0
    x = np.arange(min(n, int(len(cuadros) * CUADRO * FRECUENCIA)))
    return np.power(10.0, np.interp(x, np.arange(len(db)) * CUADRO * FRECUENCIA, db) / 20.0)


def toca(sdat, c, num, vueltas=1):
    banco = Banco(sdat, struct.unpack_from("<H", sdat.d, sdat.registro(0, num[c["seq"][0]]) + 4)[0])
    pistas, largo = musica.partes(c)
    tick = 60.0 / c["bpm"] / 48.0
    total = int(largo * vueltas * tick * FRECUENCIA)
    mezcla = np.zeros((total + FRECUENCIA, 2), np.float32)
    for prog, vol, pan, notas in pistas:
        for vuelta in range(vueltas):
            for ini, dura, nota, fuerza in notas:
                z = banco.zona(prog, nota)
                assert z, "el instrumento %d no tiene la nota %d" % (prog, nota)
                wav, war, base, a, d, s, r = z
                datos, bucle, ini_bucle, hz = banco.muestra(war, wav)
                razon = 2.0 ** ((nota - base) / 12.0) * hz / FRECUENCIA
                if prog == musica.BATERIA:
                    razon = hz / FRECUENCIA
                n = FRECUENCIA * 2 if bucle else int(len(datos) / razon)
                env = _envolvente(a, d, s, r, dura * tick if prog != musica.BATERIA else 0.6, n)
                pos = np.arange(len(env)) * razon
                if bucle:
                    vuelta_larga = len(datos) - ini_bucle
                    pos = np.where(pos < len(datos), pos, ini_bucle + np.mod(pos - ini_bucle, vuelta_larga))
                else:
                    pos = pos[pos < len(datos) - 1]
                voz = np.interp(pos, np.arange(len(datos)), datos) * env[:len(pos)]
                voz *= 10 ** ((_db(fuerza) + _db(vol) + _db(c["volumen"])) / 20.0)
                i0 = int((vuelta * largo + ini) * tick * FRECUENCIA)
                voz = voz[:len(mezcla) - i0]
                p = pan / 127.0
                mezcla[i0:i0 + len(voz), 0] += voz * math.cos(p * math.pi / 2)
                mezcla[i0:i0 + len(voz), 1] += voz * math.sin(p * math.pi / 2)
    return mezcla[:total]


def escribe_wav(ruta, mezcla, ganancia):
    with wave.open(ruta, "wb") as f:
        f.setnchannels(2)
        f.setsampwidth(2)
        f.setframerate(FRECUENCIA)
        f.writeframes((np.clip(mezcla * ganancia, -1, 1) * 32767).astype("<i2").tobytes())


def escucha(phg, salida):
    os.makedirs(salida, exist_ok=True)
    sdat = musica.Sdat(musica._ruta_sdat(phg))
    num = musica.numeros(phg)
    mezclas = {nombre: toca(sdat, c, num) for nombre, c in musica.CANCIONES.items()}
    ganancia = 0.9 / max(np.abs(m).max() for m in mezclas.values())      # misma para todas
    for nombre, m in mezclas.items():
        escribe_wav(os.path.join(salida, nombre + ".wav"), m, ganancia)
        print("%-10s %5.1f s  pico %.2f  medio %.3f" % (nombre, len(m) / FRECUENCIA,
              np.abs(m).max(), float(np.sqrt((m ** 2).mean()))))
