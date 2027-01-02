#!/usr/bin/env python3
"""Los barcos que navegan por el océano: se dibujan a partir de los mismos modelos 3D que están
amarrados en los puertos (barcos3d.py), vistos con la cámara del juego y pasados a muñeco de 64x64."""
import os
import sys

import numpy as np
from PIL import Image

import barcos3d
import nsbmd
import vista
from munecos import guardar16

# muñeco -> (barco de barcos3d, largo en píxeles)
NAVES = {"nave_marina": ("marina", 58), "nave_pesca": ("pesquero", 42), "nave_pirata": ("bezan", 60),
         "nave_negra": ("mihawk", 44)}


def _triangulos(datos):
    tex = nsbmd.texturas(datos, nsbmd.u32(datos, 20))
    vistas, tris = {}, []
    for t, p, cara in vista.modelo_caras(datos):
        if (t, p) not in vistas:
            vistas[t, p] = vista.decodificar(tex[0], tex[1], t, p) if t in tex[0] and p in tex[1] else None
        for a in ((0, 1, 2), (0, 2, 3))[:len(cara) - 2]:
            tris.append((vistas[t, p], [cara[j] for j in a]))
    return tris


def _girar(tris, cuartos):
    """Gira el barco sobre el agua en cuartos de vuelta."""
    c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][cuartos % 4]
    return [(t, [((c * v[0] + s * v[2], v[1], -s * v[0] + c * v[2]), uv) for v, uv in cara]) for t, cara in tris]


def _cuadro(tris, escala, lado=64, k=4):
    """Una vista del barco, a cuatro veces su tamaño y reducida después."""
    marca = (255, 0, 254)
    zona = lado / escala
    grande = np.array(vista.pintar(tris, lado * k, lado * k, -zona / 2, -zona * 0.74, k * escala))
    vacio = grande.sum(2) == 0
    a = np.where(vacio, 0, 255).astype(np.uint8)
    rgba = np.dstack([grande, a])
    im = Image.fromarray(rgba, "RGBA")
    # color medio de lo pintado, sin mezclar con el vacío
    pre = np.array(im).astype(float)
    pre[..., :3] *= pre[..., 3:] / 255
    bloques = pre.reshape(lado, k, lado, k, 4).mean((1, 3))
    alfa = bloques[..., 3:] / 255
    color = np.where(alfa > 0, bloques[..., :3] / np.maximum(alfa, 1e-6), 0)
    return color, alfa[..., 0] >= 0.5


def _contorno(color, hay):
    """El filo oscuro de los muñecos del juego, por dentro de la silueta."""
    p = np.pad(hay, 1)
    dentro = p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]
    color = color.copy()
    color[hay & ~dentro] *= 0.42
    return color


def hacer(destino):
    modelos, _ = nsbmd.narc_leer(open(os.path.join(destino, "files", "a", "0", "4", "0"), "rb").read())
    orden = list(barcos3d.BARCOS)
    carpeta = os.path.join(destino, "files", "fielddata", "field_sprites", "npc")
    for muneco, (barco, largo) in NAVES.items():
        tris = _triangulos(modelos[barcos3d.HUECOS[orden.index(barco)]])
        xs = [v[0][0] for _, c in tris for v in c]
        escala = largo / (max(xs) - min(xs))
        # siempre de costado, que es la vista de las láminas: arriba, abajo, izquierda, derecha
        vistas = [_cuadro(_girar(tris, q), escala) for q in (0, 2, 0, 2)]
        cuadros = []
        for color, hay in vistas:
            color = _contorno(color, hay)
            hay[:2] = hay[-2:] = False
            for baja in (0, 1):                       # el cabeceo: un punto arriba y abajo
                cuadros.append((np.roll(color, baja, 0), np.roll(hay, baja, 0)))
        color = np.concatenate([c for c, _ in cuadros])
        hay = np.concatenate([h for _, h in cuadros])
        puntos = Image.fromarray(color[hay].clip(0, 255).astype(np.uint8)[None])
        q = puntos.quantize(15, Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        pal = q.getpalette()[:45]
        idx = np.zeros(hay.shape, np.uint8)
        idx[hay] = np.array(q)[0] + 1
        guardar16(idx, [tuple(pal[3 * c:3 * c + 3]) for c in range(len(pal) // 3)],
                  os.path.join(carpeta, "op_%s.png" % muneco))
    print("naves: %d" % len(NAVES))


if __name__ == "__main__":
    hacer(sys.argv[1])
