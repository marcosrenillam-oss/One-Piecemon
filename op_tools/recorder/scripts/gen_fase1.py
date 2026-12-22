#!/usr/bin/env python3
"""Genera fase1.txt: partida completa del prólogo (Fase 1) para el grabador,
con el recorrido por la Villa Foosha rediseñada (bar, casas, muelle y playa).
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

def entrar():
    l.append('wait 100'); shot()
    face[0] = 'UP'

def salir():
    l.append('wait 100'); shot()
    face[0] = 'DOWN'

# Arranque completo: aviso, amanecer en el mar, bandera, título y menú
l += ['wait 150', 'shot aviso', 'wait 150', 'shot amanecer', 'wait 150', 'shot pan',
      'wait 150', 'shot bandera', 'wait 650', 'shot titulo', 'press START', 'wait 90', 'shot menu', 'press A', 'wait 150']
# Escena 1: el PARTYS BAR (incluye la escena de la cicatriz)
textos(53)
l.append('wait 60')
andar('RIGHT', 1); andar('DOWN', 5); salir()
# Escenas 2 y 3: Higuma en la plaza, el Señor de la Costa (con el mordisco) y el Red Force (+ casa de Luffy)
textos(68)
# Salir de casa de Luffy (cama junto a la pared, mesa en el centro)
andar('DOWN', 3); andar('RIGHT', 1); andar('DOWN', 2); salir()
# Nuevos vecinos: el marinero retirado y los niños que juegan a piratas
andar('RIGHT', 4); l.append('wait 20')
textos(5)
andar('UP', 7); l.append('hold LEFT 8'); l.append('wait 20'); face[0] = 'LEFT'
textos(3)
# La hierba del huerto: aparece un enemigo (marine o bandido) y Luffy pelea
# (el azar es determinista: PASOS_HIERBA se ajusta para que el enemigo salte en el último paso;
#  con SONDA=1 se dan muchos pasos con una foto tras cada uno para averiguarlo)
import os
PASOS_HIERBA = int(os.environ.get('PASOS_HIERBA', '7'))
pasos = [('UP', 30), ('UP', 20), ('DOWN', 20), ('LEFT', 20), ('UP', 20)] + [('DOWN', 16), ('UP', 16)] * 20
for i, (d, f) in enumerate(pasos[:PASOS_HIERBA]):
    l.append('hold %s %d' % (d, f)); l.append('wait 10')
    if os.environ.get('SONDA'):
        l.append('shot paso%02d' % i)
if os.environ.get('SONDA'):
    print('\n'.join(l)); raise SystemExit
face[0] = 'UP'
l.append('wait 60'); shot()
for _ in range(36):              # A: LUCHAR -> Pistola Goma -> textos, hasta ganar
    l.extend(['press A', 'wait 54']); shot()
l.append('wait 60'); shot()
andar('RIGHT', 1); andar('DOWN', 2)
andar('DOWN', 7)
# Paseo por el pueblo hasta la casa del pescador
andar('LEFT', 8); andar('DOWN', 6); andar('RIGHT', 4); andar('UP', 1); entrar()
andar('UP', 2); andar('RIGHT', 2); andar('UP', 1); l.append('wait 20')
textos(4)
andar('DOWN', 1); andar('LEFT', 2); andar('DOWN', 3); salir()
# Visita al PARTYS BAR (Makino cura al equipo)
andar('LEFT', 13); andar('UP', 10); entrar()
andar('UP', 3); andar('RIGHT', 1); andar('UP', 1); l.append('wait 20')
textos(2)                    # hablar + cerrar 'siéntate y come algo'
l.append('wait 260'); shot()  # fundido + fanfarria de curación
textos(2)                    # 'listo' + 'bajo al puerto'
andar('DOWN', 1); andar('LEFT', 1); andar('DOWN', 4); salir()
# Bajar al puerto: el muelle
andar('DOWN', 14); andar('RIGHT', 6); andar('DOWN', 4); l.append('wait 60'); shot()
andar('UP', 4); andar('LEFT', 13); l.append('wait 20'); shot()
# Al bote
l.append('press DOWN 4'); l.append('wait 30'); shot()
textos(57, w=60)
l.append('wait 160'); shot()
# Ronda 4: LUFFY zarpa en la balsa y sale al MAR DEL ESTE por el sur del puerto
def navegar(d, casillas, cada=4):
    """En la balsa se va al doble de rápido (8 fotogramas por casilla)."""
    extra = 8 if face[0] != d else 0
    face[0] = d
    while casillas > 0:
        n = min(cada, casillas); casillas -= n
        l.append('hold %s %d' % (d, n * 8 + extra)); extra = 0; shot()
    l.append('wait 6')

face[0] = 'DOWN'
navegar('DOWN', 5); l.append('wait 40'); shot()     # entra en el mapa del mar (cartel EAST BLUE)
navegar('DOWN', 10)                                # la corriente del norte lo atrapa
for _ in range(int(os.environ.get('VUELTA', '10'))):   # el remolino lleva la balsa alrededor de los islotes
    l.append('wait 60'); shot()
navegar('RIGHT', 39)                               # al este: la corriente del East Blue no deja pasar
l.append('wait 30'); shot()
textos(3)
navegar('LEFT', 31); navegar('UP', 15)               # de vuelta a la playa de Foosha
andar('UP', 2)                                     # salta a tierra
l.append('wait 60'); shot()
print('\n'.join(l))
