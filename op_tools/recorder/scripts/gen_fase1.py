#!/usr/bin/env python3
"""Genera fase1.txt: partida completa del prólogo (Fase 1) para el grabador.
Uso: python3 gen_fase1.py > fase1.txt"""
l = []
n = [0]
face = ['DOWN']

def shot():
    l.append('shot s%03d' % n[0]); n[0] += 1

def textos(k, w=70):
    """Pulsa A k veces, dejando w frames para leer cada cuadro de texto."""
    for _ in range(k):
        l.extend(['press A', 'wait %d' % w]); shot()

def andar(d, casillas):
    extra = 8 if face[0] != d else 0
    face[0] = d
    l.append('hold %s %d' % (d, casillas * 16 + extra)); l.append('wait 6'); shot()

# Título y menú
l += ['wait 300', 'press START', 'wait 240', 'shot titulo', 'press START', 'wait 90', 'shot menu', 'press A', 'wait 150']
# Escena 1: el bar de Makino
textos(47)
l.append('wait 60')
andar('RIGHT', 1); andar('DOWN', 5); l.append('wait 90')
# Escenas 2 y 3: Higuma en el pueblo y el Señor de la Costa (+ casa de Luffy)
textos(57)
# Salir de casa
andar('RIGHT', 1); andar('DOWN', 4); l.append('wait 90'); shot()
# Visita a la casa del pescador
andar('RIGHT', 5); andar('DOWN', 5); andar('RIGHT', 5); andar('UP', 1); l.append('wait 90'); shot()
andar('UP', 2); andar('RIGHT', 2); andar('UP', 2); andar('RIGHT', 1); l.append('wait 20')
textos(4)
andar('DOWN', 2); andar('LEFT', 2); andar('DOWN', 3); l.append('wait 90'); shot()
# Al bote
andar('LEFT', 3); andar('DOWN', 2); l.append('press DOWN 4'); l.append('wait 30'); shot()
# Bote, combate y final
textos(46, w=60)
l.append('wait 120'); shot()
print('\n'.join(l))
