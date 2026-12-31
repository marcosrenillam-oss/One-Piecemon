"""Las técnicas del archipiélago (paquete 27): salen de la tabla del propio paquete (nombre, nivel y
tipo de efecto de cada una); aquí se les pone tipo, potencia, descripción y animación."""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
DATOS = os.path.join(AQUI, "..", "..", "heartgold", "datos", "sabaody_tecnicas.json")
# personaje de la tabla -> clave en el juego ("drake" ya es otro, el teniente de la fortaleza)
CLAVE = {"drake": "x_drake"}

# nombres de más de 16 letras, que no caben en el botón
CORTOS = {
    "Apertura de fortaleza": "Abrir fortaleza", "Aperturas laterales": "Troneras lado", "Apoyo de tripulantes": "Apoyo a bordo",
    "Armonía de impacto": "Gran armonía", "Atracción en arco": "Arco imantado", "Atracción magnética": "Imán",
    "Barrido de espantapájaros": "Barrido de paja", "Barrido de fuerza": "Gran barrido", "Barrido de montura": "Barrido a lomos",
    "Barrido magnético": "Barrido imán", "Bloqueo con hojas": "Bloqueo de hojas", "Bloqueo de chasis": "Chasis firme",
    "Bloqueo reforzado": "Bloqueo firme", "Brazo de chatarra reforzado": "Brazo blindado",
    "Cambio de edad temporal": "Cambio de edad", "Cambio de instrumento": "Otro instrumento",
    "Cambio de posición en área": "Cambio en área", "Carga de alosaurio": "Carga dino", "Carrera de alosaurio": "Carrera dino",
    "Chatarra en suspensión": "Chatarra al aire", "Cobertura de fortaleza": "Fortín", "Cobertura de jinetes": "Cubren jinetes",
    "Control de edad final": "Dominio de edad", "Corte de cámara quirúrgica": "Corte cirujano", "Corte de precisión": "Corte preciso",
    "Corte de práctica": "Corte de tanteo", "Corte de seis espadas": "Seis espadas", "Corte del veterano": "Tajo veterano",
    "Corte dentro de ROOM": "Corte en ROOM", "Corte descendente": "Tajo abajo", "Corte luminoso circular": "Aro de luz",
    "Cruce hacha-espada": "Hacha y espada", "Defensa combinada": "Defensa a dos", "Defensa de aperturas": "Cubre troneras",
    "Defensa de armadura": "Armadura dura", "Descarga de efecto": "Gran salva", "Descarga de piezas": "Lluvia de hierro",
    "Descarga luminosa": "Descarga de luz", "Descarga simbólica": "Salva", "Destello de campo": "Gran destello",
    "Embestida de montura": "Embiste a lomos", "Escaneo de objetivo": "Fijar objetivo", "Final de percusión": "Traca final",
    "Finta del veterano": "Finta vieja", "Golpe de empuñadura": "Pomo", "Golpe de hacha simbólico": "Hachazo",
    "Golpe de práctica": "Golpe de tanteo", "Goma no So (forma de paja)": "Goma no So", "Guardia agrandada": "Guardia enorme",
    "Guardia con hacha": "Guardia de hacha", "Guardia de alosaurio": "Guardia dino", "Guardia de armadura": "Guardia Haki",
    "Guardia de chasis": "Guardia metálica", "Guardia de espada": "Guardia y filo", "Guardia de jinete": "Guardia a lomos",
    "Guardia reforzada": "Guardia férrea", "Haki del conquistador": "Haki del rey", "Impacto agrandado": "Impacto enorme",
    "Impacto de espantapájaros": "Impacto de paja", "Instrumento corporal": "Instrumento vivo",
    "Intercambio de posiciones": "Intercambio", "Intercambio rápido": "Cambio veloz", "Lanzamiento de chatarra": "Lanza chatarra",
    "Lectura de cartas": "Echar cartas", "Lectura de riesgo": "Ver el riesgo", "Llamada de Motobaro": "Llama Motobaro",
    "Marca de objetivo": "Marcar blanco", "Mordida de práctica": "Mordisco", "Onda de edad (propuesta)": "Onda de edad",
    "Onda de gran radio": "Onda enorme", "Onda de presencia": "Onda de aura", "Orden a tripulación": "Orden a bordo",
    "Orden de apoyo doble": "Orden doble", "Orden de peces voladores": "Peces al vuelo", "Paso de observación (RPG)": "Paso vidente",
    "Patada de impulso": "Patada impulso", "Patada luminosa doble": "Doble luz", "Percusión circular": "Redoble circular",
    "Postura defensiva": "En guardia", "Presión de presencia": "Gran presión", "Protección de máscara": "Máscara firme",
    "Provisión de muñecos": "Más muñecos", "Proyectil de práctica": "Tiro de tanteo", "Puño de chatarra gigante": "Puño chatarra",
    "Puño doble de chatarra": "Doble chatarra", "Puño magnético final": "Puño imán final", "ROOM estabilizado": "ROOM estable",
    "Rayo de precisión": "Rayo preciso", "Reacción de intimidación": "Se revuelve", "Recuperación de ritmo": "Recobrar ritmo",
    "Red simbólica de equipo": "Red de equipo", "Reducción de movilidad": "Frenar al rival", "Refuerzo de equipo": "Refuerzo",
    "Repliegue de equipo": "Repliegue a una", "Repliegue de grupo": "Retirada a una", "Repliegue espacial": "Salto de ROOM",
    "Repulsión de metal": "Repeler metal", "Secuencia de cortes": "Ráfaga de tajos", "Secuencia de notas": "Escala",
    "Tinta de práctica": "Chorro de tinta", "Torbellino de hojas": "Torbellino", "Transferencia de daño": "Pasar el daño",
    "Troneras de fortaleza": "Troneras", "Reserva de paja": "Reserva de paja",
}
# tipo elemental de quien pega sin filo ni puño (ondas, proyectiles…)
TIPO_DE = {"law": "haki", "kid": "acero", "killer": "acero", "bonney": "haki", "hawkins": "sombra", "x_drake": "tierra",
           "urouge": "tierra", "apoo": "normal", "bege": "acero", "rayleigh": "haki", "kizaru": "rayo",
           "sentomaru": "lucha", "pacifista": "rayo", "duval": "normal", "hatchan": "mar", "motobaro": "tierra",
           "bepo": "lucha"}
# tipo_vfx -> (letra de la animación propia en anim_op.c, descripciones que se van turnando)
LOOK = {
    "corte": ("t", ("Un tajo limpio.", "Corta de arriba abajo.", "Un filo certero.")),
    "doble": ("x", ("Dos golpes seguidos.", "Uno y otro a la vez.")),
    "rafaga": ("m", ("Una ráfaga sin pausa.", "Golpea varias veces.")),
    "impacto": ("g", ("Un golpe directo.", "Pega con todo el peso.", "No frena al llegar.")),
    "escudo": ("s", ("Se pone a cubierto.", "Aguanta lo que venga.")),
    "velocidad": ("u", ("Se mueve sin avisar.", "Cuesta seguirle.")),
    "lightstep": ("u", ("Se vuelve un destello.", "Aparece en otro sitio.")),
    "cura": ("u", ("Toma aire y se repone.",)),
    "command": ("u", ("Da la orden a los suyos.", "Los suyos responden.")),
    "age": ("n", ("La edad del rival baila.", "El reloj le pasa factura.")),
    "sound": ("o", ("Una onda que retumba.", "El ritmo golpea.", "Suena y sacude.")),
    "onda": ("o", ("Barre todo a la vez.", "Una sacudida amplia.")),
    "pressure": ("o", ("Una presión que aplasta.", "Se nota en el aire.")),
    "light": ("p", ("Un haz cegador.", "Luz que quema.")),
    "laser": ("p", ("Un rayo recto.", "Carga y dispara.")),
    "proyectil": ("a", ("Dispara desde lejos.", "Lanza y revienta.")),
    "red": ("l", ("Atrapa las piernas.",)),
    "room": ("v", ("Abre su espacio.",)),
    "swap": ("d", ("Cambia las posiciones.",)),
    "metal": ("u", ("Atrae hierro suelto.",)),
    "metalhit": ("g", ("Golpea con chatarra.", "Hierro a toda fuerza.")),
    "straw": ("v", ("La paja carga el daño.",)),
    "form": ("h", ("Cambia de cuerpo.",)),
    "fortress": ("s", ("Abre sus troneras.",)),
    "paw": ("p", ("Un golpe de aire.",)),
    "fuego": ("p", ("Un soplo ardiente.",)),
}
SUBIDAS = ({"sube": "evasion"}, {"sube": "velocidad"})


def _una(quien, i, total, nivel, nombre, vfx, objetivo):
    """(nivel, nombre, tipo, clase, potencia, precisión, pp, extra, descripción, animación), letra."""
    letra, frases = LOOK[vfx]
    desc = frases[i % len(frases)]
    estado = None
    if vfx == "escudo":
        estado = {"sube": "defensa"} if objetivo == "propio" else {"baja": "defensa"}
        if objetivo != "propio":
            letra, desc = "d", "Le busca el punto flaco."
    elif vfx in ("velocidad", "lightstep"):
        estado = SUBIDAS[i % 2]
    elif vfx == "cura":
        estado = {"curar": 1}
    elif vfx == "command":
        estado = ({"sube": "ataque"}, {"sube": "defensa"})[i % 2]
    elif vfx == "age" and i % 2:
        estado = ({"baja": "ataque"}, {"baja": "velocidad"})[(i // 2) % 2]
    elif vfx == "metal":
        estado = ({"sube": "ataque"}, {"sube": "defensa2"})[i % 2]
    elif vfx == "room":
        estado = {"punteria": 1}
    elif vfx == "straw" or vfx == "fortress":
        estado = {"sube": "defensa2"}
    elif vfx == "form":
        estado = {"sube": "ataque2"}
    elif vfx == "red":
        estado = {"baja": "velocidad"}
    nombre = CORTOS.get(nombre, nombre)
    assert len(nombre) <= 16, nombre
    if estado is not None:
        anim = "rival" if "baja" in estado else "yo"
        return (nivel, nombre, "normal" if vfx not in ("room", "age") else "haki", "ESTADO", 0, 0, 20, estado, desc,
                anim), letra
    fisico = vfx in ("corte", "doble", "rafaga", "impacto", "metalhit", "onda")
    tipo = {"corte": "acero", "impacto": "lucha", "metalhit": "acero", "light": "rayo", "laser": "rayo",
            "fuego": "fuego", "paw": "cielo", "sound": "normal", "pressure": "haki", "swap": "haki",
            "age": "haki"}.get(vfx, TIPO_DE[quien])
    pot = 40 + nivel * 7 // 10                      # de 40 a 110 según cuándo se aprende
    extra = {}
    if vfx == "doble":
        pot, extra = max(30, pot // 2), {"doble": 1}
    elif vfx == "rafaga":
        pot, extra = 25, {"multi": 1}
    elif vfx in ("impacto", "sound") and i % 3 == 0:
        extra = {"flinch": 20}
    final = total == 21 and i == total - 1
    if final:
        pot, letra = max(pot, 120), "F"
    elif letra == "g" and nivel >= 80:
        letra = "G"
    elif letra == "t" and nivel >= 70:
        letra = "x"
    prec = 100 if pot < 90 else 90 if pot < 120 else 85
    pp = 35 if pot <= 40 else 25 if pot <= 60 else 20 if pot <= 80 else 15 if pot <= 100 else 5
    anim = "final" if final else {"corte": "corte", "impacto": "golpe", "metalhit": "golpe"}.get(vfx, "lanza")
    return (nivel, nombre, tipo, "FISICO" if fisico else "ESPECIAL", pot, prec, pp, extra, desc, anim), letra


def cargar():
    """PERSONAJES y PATRONES de todos, y el tipo de efecto de cada técnica (para sus dibujos)."""
    por = {}
    for quien, nivel, nombre, vfx, objetivo in json.load(open(DATOS, encoding="utf-8")):
        por.setdefault(CLAVE.get(quien, quien), []).append((nivel, nombre, vfx, objetivo))
    personajes, patrones, dibujos = {}, {}, {}
    for quien, filas in por.items():
        hechas = [_una(quien, i, len(filas), *f) for i, f in enumerate(filas)]
        personajes[quien] = [t for t, _ in hechas]
        patrones[quien] = "".join(letra for _, letra in hechas)
        dibujos[quien] = [vfx for _, _, vfx, _ in filas]
    return personajes, patrones, dibujos


PERSONAJES, PATRONES, DIBUJOS = cargar()
