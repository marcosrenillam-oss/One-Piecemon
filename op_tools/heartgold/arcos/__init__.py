"""Los arcos de los paquetes 28 en adelante, cada uno en su módulo (a28.py, a29.py…).

Un arco es una isla entera descrita con datos: su sitio en la carta, su plano, sus interiores, su gente
(muñecos, sprites de combate y diálogos), sus combates, sus técnicas y sus jefes. Este módulo los junta
y cada fichero del juego (islas, gente, combate, muñecos, música…) coge de aquí lo suyo.

Las cajas de las figuras de cada lámina están en heartgold/datos/arcos/NN.json; las técnicas de todos
los personajes, en heartgold/datos/arcos_tecnicas.json, sacadas de las tablas de cada paquete.
"""
import glob
import importlib
import json
import os
import re
import textwrap

AQUI = os.path.dirname(os.path.abspath(__file__))
DATOS = os.path.join(AQUI, "..", "..", "..", "heartgold", "datos")
LAMINAS = os.path.join(AQUI, "..", "..", "..", "heartgold", "laminas")
ARRIBA, ABAJO, IZQUIERDA, DERECHA = 0, 1, 2, 3
QUIETO, MIRA = 0, 2
MIRADAS = {"arriba": ARRIBA, "abajo": ABAJO, "izq": IZQUIERDA, "der": DERECHA}

# interiores del juego que sirven de molde: (mapa, salida, sitios donde cabe gente, música, fondo de combate)
MOLDES = {
    "taberna": ("MAP_CELADON_RESTAURANT", (5, 11), ((8, 4), (2, 6), (10, 9), (5, 4), (7, 9)), "SEQ_GS_C_KIKYOU", "BUILDING_1"),
    "casa": ("MAP_NEW_BARK_SOUTHWEST_HOUSE", (4, 8), ((5, 5), (8, 5), (3, 6)), "SEQ_GS_C_ENJU", "BUILDING_1"),
    "teatro": ("MAP_ECRUTEAK_DANCE_THEATER", (7, 17), ((7, 12), (11, 13), (4, 10), (9, 10), (7, 6)), "SEQ_GS_C_TAMAMUSHI", "BUILDING_1"),
    "choza": ("MAP_AZALEA_CHARCOAL_KILN", (4, 9), ((7, 5), (3, 5), (5, 4)), "SEQ_GS_C_KUCHIBA", "BUILDING_1"),
    "santuario": ("MAP_DRAGONS_DEN_SHRINE", (6, 19), ((6, 11), (4, 13), (8, 13)), "SEQ_GS_D_SHINTO", "BATTLE_CASTLE"),
    "camarote": ("MAP_SS_AQUA_CAPTAIN_ROOM", (9, 11), ((6, 5), (4, 7), (11, 8)), "SEQ_GS_C_ASAGI", "BUILDING_1"),
    "almacen": ("MAP_GOLDENROD_TUNNEL_WAREHOUSE", (28, 4), ((25, 6),), "SEQ_GS_D_AJITO", "BUILDING_1"),
    "cafe": ("MAP_OLIVINE_CAFE", (5, 10), ((8, 4), (2, 6), (7, 7), (9, 8)), "SEQ_GS_C_TOKIWA", "BUILDING_1"),
    "botiquin": ("MAP_SS_AQUA_1F_NORTHWEST_ROOMS", (9, 11), ((4, 5), (10, 5)), "SEQ_GS_C_ENJU", "BUILDING_1"),
    "literas": ("MAP_SS_AQUA_1F_NORTHEAST_ROOMS", (9, 11), ((6, 4), (3, 7), (11, 7)), "SEQ_GS_C_HANADA", "BUILDING_1"),
    "laboratorio": ("MAP_NEW_BARK_ELMS_LAB_1F", (4, 14), ((6, 6), (9, 6), (5, 9)), "SEQ_GS_UTSUGI_RABO", "BUILDING_1"),
    "azotea": ("MAP_BELL_TOWER_ROOF", (15, 24), ((15, 17), (13, 16), (17, 16)), "SEQ_GS_D_CHAMPROAD", "MOUNTAIN"),
    "posada": ("MAP_VIOLET_POKECENTER_1F", (8, 19), ((6, 14), (13, 10)), "SEQ_GS_C_ENJU", "BUILDING_1"),
}


def linea(texto, ancho=30):
    """Parte un diálogo en renglones que caben en el cuadro."""
    return textwrap.wrap(" ".join(texto.replace("'", "’").split()), ancho, break_on_hyphens=False)


def _filas(texto):
    return [f.strip() for f in (texto or "").strip().split("\n") if f.strip() and not f.strip().startswith("#")]


class Arco:
    """Un arco ya leído. De su módulo se usan CLAVE, NOMBRE, CARTA, plano, GENTE, LUCHA, PELEAS…"""

    def __init__(self, mod, hueco, interiores):
        self.mod, self.num = mod, int(mod.__name__[-2:])
        self.clave, self.nombre, self.carta = mod.CLAVE, mod.NOMBRE, mod.CARTA
        self.hueco = hueco                                   # el mapa del juego que ocupa la isla
        self.jefes = [[c.strip() for c in f.split("|")] for f in _filas(getattr(mod, "JEFES", ""))]
        self.nivel = getattr(mod, "NIVEL", None)             # solo las islas sin jefe
        self.figuras = self._figuras()
        self.lucha = self._lucha()
        self.gente, self.cura = self._gente(getattr(mod, "GENTE", ""))
        self.peleas = self._peleas()
        self.interiores = {}
        for clave, (molde, texto) in getattr(mod, "INTERIORES", {}).items():
            gente, cura = self._gente(texto, MOLDES[molde][2])
            self.interiores[clave] = dict(hueco=interiores.pop(0), molde=molde, gente=gente, cura=cura)

    def _figuras(self):
        ruta = os.path.join(DATOS, "arcos", "%02d.json" % self.num)
        figs = json.load(open(ruta)) if os.path.exists(ruta) else {}
        for nombre, opciones in getattr(self.mod, "OPCIONES", {}).items():
            figs[nombre].update(opciones)
        return figs

    def _lucha(self):
        """clave | NOMBRE | alto | papel y media | tipos | personaje de la tabla de técnicas"""
        out = {}
        for f in _filas(getattr(self.mod, "LUCHA", "")):
            c = [x.strip() for x in f.split("|")]
            papel, media = c[3].split()
            out[c[0]] = dict(nombre=c[1], alto=int(c[2]), papel=papel, media=int(media), tipos=c[4].split(),
                             tabla=c[5] if len(c) > 5 and c[5] else c[0], jefe=any(j[0] == c[0] for j in self.jefes))
            assert len(c[1]) <= 10, c[1]
        return out

    def _gente(self, texto, sitios=()):
        """quién x z mirada [quieto] [cura] | lo que dice          (en interiores, sin x z)"""
        gente, cura, sitios = [], [], list(sitios)
        for f in _filas(texto):
            cabeza, dice = f.split("|", 1)
            p = cabeza.split()
            quieto = "quieto" in p
            if "cura" in p:
                cura.append(p[0])
            num = [int(v) for v in p if re.fullmatch(r"-?\d+", v)]
            x, z = num if num else sitios.pop(0)
            mira = next((MIRADAS[v] for v in p if v in MIRADAS), ABAJO)
            gente.append((p[0], x, z, mira, QUIETO if quieto or sitios or not num else MIRA, linea(dice)))
        return gente, tuple(cura)

    def _peleas(self):
        """quién | antes | gana | pierde | vencido"""
        out = {}
        for f in _filas(getattr(self.mod, "PELEAS", "")):
            c = [x.strip() for x in f.split("|")]
            out[c[0]] = [linea(x) for x in c[1:5]]
        return out


def _cargar():
    huecos = json.load(open(os.path.join(DATOS, "huecos_mapa.json")))
    fuera, dentro = huecos["exteriores"], list(huecos["interiores"])
    arcos = []
    for ruta in sorted(glob.glob(os.path.join(AQUI, "a[0-9][0-9].py"))):
        mod = importlib.import_module("arcos." + os.path.basename(ruta)[:-3])
        arcos.append(Arco(mod, fuera[len(arcos)], dentro))
    # primero las de la historia, en orden; las islas sueltas (sin jefe), al final
    return sorted(arcos, key=lambda a: (not a.jefes, a.num))


LISTA = _cargar()
POR_CLAVE = {a.clave: a for a in LISTA}
FIGURAS, LUCHA = {}, {}
for _a in LISTA:
    for _n, _f in _a.figuras.items():
        assert _n not in FIGURAS, "figura repetida: " + _n
        FIGURAS[_n] = _f
    for _n, _l in _a.lucha.items():
        assert _n not in LUCHA, "luchador repetido: " + _n
        LUCHA[_n] = dict(_l, arco=_a.num)
MUNECOS = [n for n, f in FIGURAS.items() if "abajo" in f]
# (quién, isla, nombre que se enseña, bandera, recuerdo)
JEFES = [(j[0], a.clave, j[1], j[2]) for a in LISTA for j in a.jefes]


# ------------------------------------------------------------------ especies
def _huecos():
    """A cada luchador, un hueco de especie que no usa nadie más."""
    libres = json.load(open(os.path.join(DATOS, "huecos_especie.json")))
    libres, reservados = libres[:-9], libres[-9:]
    assert len(LUCHA) <= len(libres), "no quedan huecos de especie"
    for clave, hueco in zip(LUCHA, libres):
        LUCHA[clave]["hueco"] = hueco
    return reservados


RESERVADOS = _huecos()                 # la banda del Nuevo Mundo (combate.py) y el traje de Luffy (vestuario.py)
PAPELES = {"fuerte": (1.05, 1.3, 1.0, .85, .7, .95), "rapido": (.9, 1.05, .8, 1.35, .95, .9),
           "magico": (.95, .7, .9, 1.0, 1.35, 1.1), "tanque": (1.35, 1.0, 1.25, .6, .7, 1.1),
           "normal": (1.0, 1.0, 1.0, 1.0, 1.0, 1.0)}


def especies(tipo):
    """{hueco: entrada} para combate.ESPECIES y los huecos de los jefes."""
    out, jefes = {}, []
    for clave, l in LUCHA.items():
        hueco = l["hueco"]
        stats = tuple(min(255, round(l["media"] * k)) for k in PAPELES[l["papel"]])
        tipos = [tipo[t] for t in l["tipos"]]
        out[hueco] = dict(nombre=l["nombre"], sprite=(clave, "base"), alto=l["alto"], stats=stats,
                          tipos=(tipos[0], tipos[-1]), exp=255 if l["jefe"] else 220, evo=None, icono=None, quien=clave)
        if len(TECNICAS[clave]) > 4:
            out[hueco]["sabe"] = _sabe(clave)
        if l["jefe"]:
            jefes.append(hueco)
    return out, tuple(jefes)


def _sabe(clave):
    """Los cuatro ataques con los que pelea: los tres mejores golpes, de tipos distintos si se puede, y
    uno de apoyo."""
    golpes = sorted((t for t in TECNICAS[clave] if t[3] != "ESTADO"), key=lambda t: -_fuerza(t))
    elegidos = []
    for t in golpes:
        if len(elegidos) < 3 and sum(e[2] == t[2] for e in elegidos) < 2:
            elegidos.append(t)
    elegidos += [t for t in golpes if t not in elegidos][:3 - len(elegidos)]
    apoyo = [t for t in TECNICAS[clave] if t[3] == "ESTADO" and ("sube" in t[7] or "baja" in t[7])]
    return tuple(t[1] for t in elegidos + apoyo[-1:])


def _fuerza(t):
    return t[4] * (3 if "multi" in t[7] else 2 if "doble" in t[7] else 1)


# ------------------------------------------------------------------ técnicas
CORTAS = {"Secuencia": "Serie", "Guardia": "Guardia", "Práctica": "Ataque", "Impulso": "Salto", "Combinación": "Combo",
          "Control": "Control", "Desafío": "Reto", "Dominio": "Dominio", "Reacción": "Reflejo", "Paso": "Paso",
          "Postura": "Pose", "Precisión": "Tino", "Defensa": "Defensa", "Finta": "Finta", "Prueba": "Golpe",
          "Apoyo": "Apoyo", "Ejercicio": "Ataque", "Toque": "Toque", "Movimiento": "Cierre", "Contragolpe": "Réplica",
          "Respuesta": "Réplica", "Cadencia": "Ritmo", "Presión": "Presión", "Refuerzo": "Refuerzo", "Técnica": "Ataque",
          "Ataque": "Ataque", "Cierre": "Cierre", "Ráfaga": "Ráfaga", "Cambio": "Cambio", "Parada": "Parada",
          "Barrido": "Barrido", "Corte": "Corte", "Golpe": "Golpe", "Lanzamiento": "Tiro", "Proyectil": "Tiro"}
SOBRA = re.compile(r"\b(fantástic[oa]s?|fictici[oa]s?|abstract[oa]s?|simbólic[oa]s?|breve|entrenad[oa]|entrenamiento|anime|previas?|"
                   r"combate|táctic[oa]|RPG|propuest[oa]|práctica|avanzad[oa]|cort[oa]|sostenid[oa]|final|de apoyo|de evento)\b")


def _opciones(nombre):
    """Formas cada vez más cortas de un nombre de técnica."""
    n = re.sub(r"\s*\(.*?\)", "", nombre).strip()
    yield n
    yield re.sub(r"\s+", " ", SOBRA.sub("", n)).strip()
    cabeza, _, tema = n.partition(" de ")
    cab = CORTAS.get(cabeza.split()[0], cabeza.split()[0])
    tema = re.sub(r"^(?:precisión|fuerza|cierre|guardia|combate|apoyo|control) de ", "", tema or " ".join(cabeza.split()[1:]))
    tema = re.sub(r"\s+", " ", SOBRA.sub("", tema)).strip()
    temas = [tema] + [t.strip() for t in re.split(r" y | e ", tema)]
    palabras = [p for p in re.split(r"[ -]", tema) if p not in ("de", "del", "y", "e", "la", "el", "no", "con", "a", "en")]
    temas += [" ".join(palabras[:2]), " ".join(palabras[-2:])] + sorted(set(palabras), key=lambda p: (-len(p), p))
    for t in temas:
        if t:
            yield "%s %s" % (cab, t)
            yield t[0].upper() + t[1:]
    yield cab


def corto(nombre, usados):
    for intento in _opciones(nombre):
        intento = re.sub(r"(?: de| y| e| del| con)$", "", intento).strip()
        if 3 <= len(intento) <= 16 and intento not in usados:
            return intento
    for intento in _opciones(nombre):
        for cola in (" II", " III", " IV", " V", " VI", " VII"):
            if len(intento + cola) <= 16 and intento + cola not in usados:
                return intento + cola
    for intento in _opciones(nombre):              # una sola palabra larguísima: abreviada
        intento = intento.split()[0][:12].rstrip("aeiouáéíóú") + "."
        if intento not in usados:
            return intento
    raise AssertionError("no cabe: " + nombre)


# tipo_vfx -> (letra de la animación en anim_op.c, tira de laminas/ar_vfx, tipo elemental, frases)
GOLPE, LANZA = "golpe", "lanza"
VFX = {
    "corte": ("t", "corte", "acero", ("Un tajo limpio.", "Corta de arriba abajo.", "Un filo certero.")),
    "doble": ("x", "corte", None, ("Dos golpes seguidos.", "Uno y otro a la vez.")),
    "rafaga": ("m", "impacto", None, ("Una ráfaga sin pausa.", "Golpea varias veces.")),
    "impacto": ("g", "golpe", "lucha", ("Un golpe directo.", "Pega con todo el peso.", "No frena al llegar.")),
    "elastico": ("g", "golpe", "lucha", ("Se estira y golpea.", "Llega más lejos.")),
    "tubo": ("g", "golpe", "acero", ("Un golpe de tubo.",)),
    "weapon": ("t", "arco", "acero", ("El arma hace el resto.",)),
    "scissors": ("x", "corte", "acero", ("Corta como papel.",)),
    "metalhit": ("g", "golpe", "acero", ("Golpea con chatarra.",)),
    "gigante": ("G", "explosion", None, ("Un golpe descomunal.", "Tiembla la isla.")),
    "proyectil": ("a", "explosion", None, ("Dispara desde lejos.", "Lanza y revienta.")),
    "arrow": ("a", "impacto", None, ("Una flecha certera.",)),
    "parts": ("a", "impacto", None, ("Manda sus piezas.",)),
    "onda": ("o", "onda", None, ("Barre todo a la vez.", "Una sacudida amplia.")),
    "musica": ("o", "nube", "normal", ("El ritmo golpea.", "Suena y sacude.")),
    "pressure": ("o", "aura", "haki", ("Una presión que aplasta.", "Se nota en el aire.")),
    "voluntad": ("o", "aura", "haki", ("Su voluntad pesa.",)),
    "shock": ("o", "onda", "haki", ("El aire se sacude.",)),
    "quake": ("o", "stone", "tierra", ("El suelo se parte.",)),
    "gravity": ("o", "sombra", "haki", ("Todo pesa el triple.",)),
    "spin": ("o", "tornado", None, ("Gira como un trompo.",)),
    "paw": ("p", "onda", "cielo", ("Un golpe de aire.",)),
    "reflect": ("p", "light", "rayo", ("Rebota en mil espejos.",)),
    "light": ("p", "light", "rayo", ("Un haz cegador.", "Luz que quema.")),
    "electro": ("p", "electro", "rayo", ("Una descarga viva.", "Chispas al contacto.")),
    "fuego": ("p", "fuego", "fuego", ("Un soplo ardiente.", "Quema de verdad.")),
    "bluefire": ("p", "bluefire", "fuego", ("Llama azul.",)),
    "magma": ("p", "magma", "fuego", ("Roca fundida.",)),
    "water": ("p", "water", "mar", ("Un golpe de agua.", "El mar empuja.")),
    "ice": ("p", "ice", "hielo", ("Frío que corta.", "Todo se hiela.")),
    "diamondhit": ("g", "diamante", "acero", ("Duro como el diamante.",)),
    "poison": ("p", "veneno", "veneno", ("Veneno del bueno.",)),
    "venom": ("p", "veneno", "veneno", ("Quema y envenena.",)),
    "hydra": ("p", "veneno", "veneno", ("Veneno con cabezas.",)),
    "gas": ("p", "gas", "veneno", ("Un gas que marea.",)),
    "vapor": ("p", "humo", "fuego", ("Vapor hirviendo.",)),
    "sand": ("p", "tierra", "tierra", ("Arena a la cara.",)),
    "stone": ("p", "stone", "tierra", ("Pesa como la piedra.",)),
    "heart": ("p", "heart", "haki", ("Flechas de corazón.", "Cuesta resistirse.")),
    "sombra": ("p", "sombra", "sombra", ("La sombra se mueve.",)),
    "plant": ("p", "plant", "planta", ("Brota y atrapa.",)),
    "dragon": ("p", "fuegom", "fuego", ("Aliento de dragón.",)),
    "explosion": ("a", "explosion", "fuego", ("¡Bum!",)),
    "string": ("t", "corte", "haki", ("Hilos que cortan.",)),
    "wax": ("p", "humo", "normal", ("Cera que endurece.",)),
    "bubble": ("p", "onda", "mar", ("Burbujas que empujan.",)),
    "weather": ("p", "rayos", "rayo", ("El cielo obedece.",)),
    "coil": ("l", "aura", None, ("Se enrosca y aprieta.",)),
    "hormone": ("h", "cura", None, ("Una dosis de ánimo.",)),
    "swap": ("d", "onda", "haki", ("Cambia las posiciones.",)),
    "art": ("v", "aura", "haki", ("Pinta lo que quiere.",)),
    "toy": ("v", "heart", "haki", ("Un toque y a jugar.",)),
    "age": ("n", "aura", "haki", ("El reloj pasa factura.",)),
    "straw": ("v", "tierra", "sombra", ("La paja carga el daño.",)),
    "wink": ("v", "heart", "haki", ("Un guiño arrollador.",)),
    # de apoyo
    "escudo": ("s", "escudo", None, ("Se pone a cubierto.", "Aguanta lo que venga.")),
    "barrier": ("s", "escudo", None, ("Nada la atraviesa.",)),
    "armadura": ("s", "aura", None, ("Endurece el cuerpo.",)),
    "diamond": ("s", "diamante", None, ("Piel de diamante.",)),
    "velocidad": ("u", "velocidad", None, ("Se mueve sin avisar.", "Cuesta seguirle.")),
    "lightstep": ("u", "light", None, ("Aparece en otro sitio.",)),
    "invisible": ("u", "humo", None, ("No se le ve llegar.",)),
    "observacion": ("u", "diana", None, ("Ve venir el golpe.",)),
    "cura": ("u", "cura", None, ("Toma aire y se repone.",)),
    "command": ("u", "aura", None, ("Da la orden a los suyos.", "Los suyos responden.")),
    "aura": ("u", "aura", None, ("Su aura crece.",)),
    "form": ("h", "nube", None, ("Cambia de cuerpo.",)),
    "room": ("v", "onda", None, ("Abre su espacio.",)),
    "target": ("v", "diana", None, ("Fija el blanco.",)),
    "red": ("l", "plant", None, ("Atrapa las piernas.",)),
    "cadena": ("l", "stone", None, ("Cadenas al vuelo.",)),
}
APOYO = {"escudo": ({"sube": "defensa"}, {"sube": "defensa2"}), "barrier": ({"sube": "defensa2"},),
         "armadura": ({"sube": "defensa2"}, {"sube": "ataque"}), "diamond": ({"sube": "defensa2"},),
         "velocidad": ({"sube": "evasion"}, {"sube": "velocidad"}), "lightstep": ({"sube": "velocidad"},),
         "invisible": ({"sube": "evasion"},), "observacion": ({"sube": "evasion"}, {"punteria": 1}), "cura": ({"curar": 1},),
         "command": ({"sube": "ataque"}, {"sube": "defensa"}), "aura": ({"sube": "ataque2"},), "form": ({"sube": "ataque2"},),
         "room": ({"punteria": 1},), "target": ({"punteria": 1}, {"baja": "punteria"}), "red": ({"baja": "velocidad"},),
         "cadena": ({"baja": "velocidad"},), "hormone": ({"sube": "ataque"}, {"curar": 1}), "age": ({"baja": "ataque"}, {"baja": "velocidad"}),
         "wink": ({"baja": "ataque"},)}
FISICOS = ("corte", "doble", "rafaga", "impacto", "elastico", "tubo", "weapon", "scissors", "metalhit", "gigante", "diamondhit",
           "coil", "spin", "stone", "quake")


def _tecnica(clave, tipos, i, total, nivel, nombre, vfx, objetivo, usados):
    letra, tira, tipo, frases = VFX[vfx]
    nombre = corto(nombre, usados)
    usados.add(nombre)
    desc = frases[i % len(frases)]
    if vfx in APOYO:
        estado = APOYO[vfx][i % len(APOYO[vfx])]
        if vfx == "escudo" and objetivo == "rival":
            estado, letra, desc = {"baja": "defensa"}, "d", "Le busca el punto flaco."
        anim = "rival" if "baja" in estado else "yo"
        return (nivel, nombre, "normal", "ESTADO", 0, 0, 20, estado, desc, anim), letra, tira
    tipo = tipo or next((t for t in tipos if t != "normal"), "normal")
    pot, extra = 40 + nivel * 7 // 10, {}
    if vfx in ("doble", "scissors"):
        pot, extra = max(30, pot // 2), {"doble": 1}
    elif vfx == "rafaga":
        pot, extra = 25, {"multi": 1}
    elif vfx in ("fuego", "magma", "bluefire", "venom") and i % 2:
        extra = {"quemar": 15}
    elif vfx == "ice" and i % 2:
        extra = {"congelar": 10}
    elif vfx in ("electro", "light") and i % 2:
        extra = {"paralizar": 15}
    elif vfx in ("poison", "hydra", "gas") and i % 2:
        extra = {"veneno": 25}
    elif i % 3 == 0:
        extra = {"flinch": 20}
    final = total == 21 and i == total - 1
    if final or vfx == "gigante":
        pot = max(pot, 120)
    if final:
        letra = "F"
    elif letra == "g" and nivel >= 80:
        letra = "G"
    elif letra == "t" and nivel >= 70:
        letra = "x"
    prec = 100 if pot < 90 else 90 if pot < 120 else 85
    pp = 35 if pot <= 40 else 25 if pot <= 60 else 20 if pot <= 80 else 15 if pot <= 100 else 5
    anim = "final" if final else "corte" if letra in "tx" else "golpe" if letra in "gG" else "lanza"
    return (nivel, nombre, tipo, "FISICO" if vfx in FISICOS else "ESPECIAL", pot, prec, pp, extra, desc, anim), letra, tira


def _tecnicas():
    tablas = json.load(open(os.path.join(DATOS, "arcos_tecnicas.json"), encoding="utf-8"))
    tecnicas, patrones, tiras = {}, {}, {}
    for clave, l in LUCHA.items():
        num, _, quien = l["tabla"].rpartition(":")
        filas = sorted(tablas[num or str(l["arco"])][quien], key=lambda f: f[0])
        usados = set()
        hechas = [_tecnica(clave, l["tipos"], i, len(filas), f[0], f[1], f[2], f[3], usados) for i, f in enumerate(filas)]
        tecnicas[clave] = [h[0] for h in hechas]
        patrones[clave] = "".join(h[1] for h in hechas)
        tiras[clave] = [h[2] for h in hechas]
    return tecnicas, patrones, tiras


TECNICAS, PATRONES, TIRAS = _tecnicas()


# ------------------------------------------------------------------ dibujos
def _lamina(nombre, cache={}):
    from PIL import Image
    if nombre not in cache:
        cache[nombre] = Image.open(os.path.join(LAMINAS, nombre + ".webp")).convert("RGB")
    return cache[nombre]


def recorta(lam, caja, margen=3, huecos=3):
    """La figura de una caja de la lámina, sin el papel, las motas ni los trozos de las vecinas."""
    import numpy as np
    from PIL import Image
    import sys
    sys.path.insert(0, os.path.join(AQUI, "..", "..", "sprites"))
    import desde_lamina as L
    x0, y0, x1, y1 = caja
    X0, Y0, X1, Y1 = max(0, x0 - margen), max(0, y0 - margen), min(lam.width, x1 + margen), min(lam.height, y1 + margen)
    a = np.array(lam.crop((X0, Y0, X1, Y1))).astype(int)
    borde = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    claros = borde[borde.min(axis=1) > 190]
    papel = np.median(claros if len(claros) > 8 else borde, axis=0)
    dif = np.abs(a - papel).max(axis=2)
    fondo = dif <= 22
    etq, tam = L._componentes(fondo)
    orla = np.zeros(len(tam), bool)
    for v in (etq[0], etq[-1], etq[:, 0], etq[:, -1]):
        orla[v] = True
    orla[0] = False
    vacio = orla[etq] & fondo
    if huecos:                                      # el papel encerrado entre brazos y piernas
        justo = dif <= 12
        etq, tam = L._componentes(justo & ~vacio)
        for i in range(1, len(tam)):
            hueco = etq == i                         # la ropa blanca se parece al papel, pero no es su color
            if tam[i] >= 10 and np.abs(np.median(a[hueco], axis=0) - papel).max() <= huecos:
                vacio |= hueco
    lleno = ~vacio
    etq, tam = L._componentes(lleno)
    dentro = np.zeros(lleno.shape, bool)
    dentro[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = True
    mayor = max(tam[1:]) if len(tam) > 1 else 0
    for i in range(1, len(tam)):
        suya = etq == i
        ys, xs = np.nonzero(suya)
        al_borde = min(xs.min() + X0 - x0, x1 - 1 - xs.max() - X0, ys.min() + Y0 - y0, y1 - 1 - ys.max() - Y0) <= 0
        if (tam[i] < 0.02 * mayor or (suya & dentro).sum() < 0.6 * tam[i]
                or (al_borde and tam[i] < 0.12 * mayor)):      # rótulos y trozos de la figura de al lado
            lleno &= ~suya
    out = Image.fromarray(np.dstack([a.astype(np.uint8), (lleno * 255).astype(np.uint8)]), "RGBA")
    return out.crop(out.getbbox())


def _sin_sombra(im):
    """La sombra gris o azulada que algunas láminas pintan bajo los pies."""
    import numpy as np
    from PIL import Image
    a = np.array(im)
    rgb = a[..., :3].astype(int)
    gris = (rgb.max(2) - rgb.min(2) <= 50) & (rgb.min(2) >= 75) & (rgb.max(2) <= 246) & (a[..., 3] > 0)
    gris[: a.shape[0] - max(3, a.shape[0] // 11)] = False
    a[gris, 3] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


def _sin_rayas(im):
    """La raya del marco de la lámina, cuando pasa rozando la figura."""
    import numpy as np
    from PIL import Image
    a = np.array(im)
    for _ in range(4):                              # los cuatro lados, girando
        lleno = a[..., 3] > 0
        raya = lleno[:3] & ~lleno[3:4] & ~lleno[4:5]
        if lleno[:2].any(0).mean() > 0.7 and raya.any(0).mean() > 0.5:
            a[:3, :, 3] = np.where(lleno[3:4] | lleno[4:5], a[:3, :, 3], 0)
        a = np.rot90(a)
    a = a.copy()
    import desde_lamina as L
    etq, tam = L._componentes(a[..., 3] > 0)        # y la que pasa sin llegar a tocarla
    for i in range(1, len(tam)):
        ys, xs = np.nonzero(etq == i)
        alto, ancho = np.ptp(ys) + 1, np.ptp(xs) + 1
        if min(alto, ancho) <= 5 and max(alto, ancho) >= max(12, 7 * min(alto, ancho)):
            a[etq == i, 3] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


def _mayor(im):
    """Solo la pieza más grande: fuera las rayas y los trozos de la figura de al lado."""
    import numpy as np
    from PIL import Image
    import desde_lamina as L
    a = np.array(im)
    etq, tam = L._componentes(a[..., 3] > 0)
    a[etq != 1 + int(np.argmax(tam[1:])), 3] = 0
    out = Image.fromarray(a, "RGBA")
    return out.crop(out.getbbox())


def pasos(nombre):
    """Los fotogramas de mapa: {dirección: [quieto, paso, paso]}"""
    from PIL import Image
    f = FIGURAS[nombre]
    lam = _lamina(f["lam"])
    out = {}
    for d in ("abajo", "arriba", "izquierda", "derecha"):
        if d not in f:
            continue
        ims = [recorta(lam, c, 3, f.get("huecos", 3)) for c in f[d]]
        if f.get("sombra"):
            ims = [_sin_sombra(i) for i in ims]
        if f.get("mayor"):
            ims = [_mayor(i) for i in ims]
        if len(ims) >= 3:
            quieto = 1 if f.get("quieto", 1) == 1 else 0
            otros = [i for k, i in enumerate(ims[:3]) if k != quieto]
            out[d] = [ims[quieto]] + otros
        elif len(ims) == 2:
            out[d] = [ims[0], ims[1], ims[0]]
        else:                                       # una sola pose: el paso es un bote de un punto
            im = ims[0]
            bote = Image.new("RGBA", (im.width, im.height + max(1, im.height // 28)), (0, 0, 0, 0))
            bote.paste(im, (0, 0))
            out[d] = [im, bote, bote]
    if "izquierda" not in out and "derecha" not in out:      # láminas de frente y espalda: quien esté así no anda
        out["izquierda"] = out["derecha"] = out["abajo"]
    for d, otra in (("izquierda", "derecha"), ("derecha", "izquierda"), ("arriba", "abajo")):
        if d not in out:
            out[d] = [i.transpose(Image.FLIP_LEFT_RIGHT) for i in out[otra]]
    return out


def piezas(nombre):
    """El frente y la espalda de combate."""
    f = FIGURAS[nombre]
    lam = _lamina(f.get("lam_combate", f["lam"]))
    fr, es = (recorta(lam, f[c], f.get("margen", 1), f.get("huecos", 3)) for c in ("frente", "espalda"))
    fr, es = _sin_rayas(fr), _sin_rayas(es)
    if f.get("sombra"):
        fr, es = _sin_sombra(fr), _sin_sombra(es)
    if f.get("mayor"):
        fr, es = _mayor(fr), _mayor(es)
    return fr, es


def tira(quien, n):
    """Los tres fotogramas del efecto n, uno debajo de otro."""
    import numpy as np
    from PIL import Image
    im = np.array(Image.open(os.path.join(LAMINAS, "ar_vfx", TIRAS[quien][n] + ".png")).convert("RGBA"))
    return np.concatenate([im[:, 64 * k:64 * (k + 1)] for k in range(3)], axis=0).copy()


# ------------------------------------------------------------------ la gente de cada mapa
PRIMER_DUELO = 320                     # los flags de los duelos (FLAG_OP_320 en adelante)


def mapas(puertas_del_plano, tope_de):
    """Las entradas de gente.MAPAS de todos los arcos."""
    out, n = {}, PRIMER_DUELO
    def combates(arco, gente, tope):
        nonlocal n
        res = {}
        for q, *_r in gente:
            if q not in arco.peleas:
                continue
            quien = getattr(arco.mod, "COMO", {}).get(q, q)
            hueco = LUCHA[quien]["hueco"] if quien in LUCHA else quien
            menos = 0 if any(j[0] == q for j in arco.jefes) else 1 + len(res) % 3
            res[q] = (hueco, tope - menos, "FLAG_OP_%03d" % n) + tuple(arco.peleas[q])
            n += 1
        return res
    for a in LISTA:
        tope = a.nivel or tope_de(a.clave)
        h = a.hueco
        P = puertas_del_plano(a.clave)
        corto_ = h["guion"].split("_", 3)[-1]
        fases = {q: [(LUCHA[e]["hueco"], linea(t)) for e, t in f] for q, f in getattr(a.mod, "FASES", {}).items()}
        # en el plano de entrada, una casilla; la gente, en coordenadas del plano
        out[a.clave] = dict(eventos=h["eventos"], guion=h["guion"], textos=h["textos"], constantes="event_" + corto_,
                            gente=a.gente, cura=a.cura, combates=combates(a, a.gente, tope), fases=fases,
                            carteles=[(x, z, linea(t)) for x, z, t in getattr(a.mod, "CARTELES", ())],
                            puertas=[(P[c], i["hueco"]["mapa"], 0) for c, i in a.interiores.items()])
        for k, (c, i) in enumerate(a.interiores.items()):
            d = i["hueco"]
            out[a.clave + "_" + c] = dict(eventos=d["eventos"], guion=d["guion"], textos=d["textos"],
                          constantes="event_" + d["guion"].split("_", 3)[-1], gente=i["gente"], cura=i["cura"],
                          combates=combates(a, i["gente"], tope), fases=fases, carteles=[],
                          puertas=[(MOLDES[i["molde"]][1], h["mapa"], k)])
    assert n <= 688, "no quedan flags para duelos"
    return out
