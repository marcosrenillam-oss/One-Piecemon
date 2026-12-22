#!/usr/bin/env python3
"""Guion del grabador para el paseo de la vitrina (include/config/op_vitrina.h con
OP_VITRINA y OP_VITRINA_PASEO a 1): LUFFY anda y corre por el bar con sus 5 formas.
Uso: python3 gen_paseo.py > paseo.txt"""
l = ['rec off', 'wait 150', 'wait 150', 'wait 150', 'wait 150', 'wait 650', 'press START', 'wait 90',
     'press A', 'wait 150', 'wait 200', 'rec on']
for i in range(230):
    l += ['wait 10', 'shot p%03d' % i]
print('\n'.join(l))
