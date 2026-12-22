#!/usr/bin/env python3
"""Genera el guion del grabador para la vitrina de pruebas (include/config/op_vitrina.h a 1):
las 5 formas de LUFFY usan sus 21 técnicas contra el Señor de la Costa y, al final,
LUFFY sube al Nv. 45 y despierta el Gear Second.
Uso: python3 gen_vitrina.py > vitrina.txt"""
l = []
n = [0]


def shot(nombre=None):
    l.append('shot %s' % (nombre or 'v%03d' % n[0]))
    n[0] += 1


def menu_accion():
    """Vuelve al menú de acción y deja el cursor en LUCHAR (sin depender de dónde estaba)."""
    l.extend(['press B', 'wait 8', 'press B', 'wait 8', 'press UP', 'press LEFT', 'wait 8'])


def turno(slot):
    menu_accion()
    l.extend(['press A', 'wait 30', 'press UP', 'press LEFT'])     # LUCHAR, cursor a la 1.ª técnica
    if slot in (1, 3): l.append('press RIGHT')
    if slot in (2, 3): l.append('press DOWN')
    l.append('wait 10'); shot()                                    # menú de técnicas
    l.append('press A')
    for w in (24, 24, 24, 24, 24, 24, 30, 30, 40, 60, 80):         # mensaje "usó...", animación e impacto
        l.append('wait %d' % w); shot()
    l.append('wait 520')                                           # Salpicadura del rival y vuelta al menú


def sincronizar(veces=16):
    """La entrada del combate no dura siempre lo mismo: alterna A (pasa el texto o abre LUCHAR)
    y B (vuelve al menú) hasta que seguro que espera una orden en el menú de acción."""
    for _ in range(veces):
        l.extend(['press UP', 'press LEFT', 'press A', 'wait 40', 'press B', 'wait 40'])


def huir():
    menu_accion()
    l.extend(['press DOWN', 'press RIGHT', 'wait 8', 'press A', 'wait 160'])
    shot()


# arranque: aviso, intro, título y "nueva partida"
l += ['wait 150', 'wait 150', 'wait 150', 'wait 150', 'wait 650', 'press START', 'wait 90', 'press A', 'wait 150']
for ronda in range(6):
    l.append('wait 500'); shot(); sincronizar(); shot()   # entrada del combate
    for slot in range(4):
        turno(slot)
    huir()
# última ronda: Pistol al marine, sube al Nv. 45, aprende Gear Second y despierta la forma
l.append('wait 500'); shot(); sincronizar(); shot()
turno(0)
for _ in range(14):
    l += ['press A', 'wait 90']; shot()
for _ in range(16):                                  # escena de transformación
    l.append('wait 60'); shot()
for _ in range(6):
    l += ['press A', 'wait 90']; shot()
print('\n'.join(l))
