"""Arco 42: Isla Escamas, de diseño propio. Una isla de paso en el East Blue: un pueblo de pescadores al
sur, la casa del abuelo en la ladera y, tras la sierra, la caleta donde anidan los dragones."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "escamas", "Isla Escamas", (43, 1)
MUSICA, FONDO = "SEQ_GS_C_KOGANE", "GENERAL"
NIVEL = 37
BARCOS = [("marina", 96, 86, ["Un buque de guerra.", "Huele a asado, no a pólvora."])]


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(62, 50, 50, 38, semilla=121, playa=3, onda=0.07)
    # ---- la sierra que esconde la caleta del norte, con un paso a cada lado
    o.mancha(62, 36, 34, 6, "M", 3, 0.06)
    o.senda([(82, 28), (82, 46)], ":", 3, solo=".,fFaM")
    o.senda([(40, 28), (40, 46)], ":", 3, solo=".,fFaM")
    # ---- la caleta de los nidos: arena, rocas y una poza
    o.mancha(62, 22, 30, 9, "a", 4, 0.05, solo=".,fF:")
    o.mancha(62, 20, 7, 3, "~", 5, 0.05, solo="a")
    o.pon(I.ROCA_PARDA, (46, 19), (52, 25), (74, 19), (80, 23))
    o.pon(I.TRONCOS, (56, 26), (68, 26), huella=((0, 0), (1, 0)))
    # ---- el pueblo, junto al puerto
    o.mancha(62, 65, 21, 11, ":", 7, 0.04)
    for x, k, modelo, nombre in ((50, 60, I.CASA_TEJA_ROJA, "posada"), (61, 58, I.CASA_AZUL, None), (73, 60, I.CASA_TEJA_ROJA, "taberna"),
                                 (48, 70, I.CASA_AZUL, None), (77, 70, I.CASA_TEJA_ROJA, None)):
        p.casa(modelo, x, k, nombre)
    o.fuente(62, 66)
    o.faroles((55, 64), (69, 64), (55, 72), (69, 72))
    o.puestos(I.PUESTO_FRUTA, (67, 69))
    # ---- la casa del abuelo, en la ladera de poniente
    o.mancha(28, 52, 9, 7, ":", 8, 0.04)
    p.casa(I.CHOZA, 28, 50, "choza")
    o.pon(I.TOTEM, (23, 52), (33, 52))
    o.senda([(28, 55), (40, 55), (40, 46)], ":", 3)
    o.senda([(40, 55), (48, 64)], ":", 3)
    o.senda([(82, 46), (82, 64), (78, 64)], ":", 3)
    # ---- puerto
    o.caja(60, 74, 65, 88, ":", solo=".a,fF")
    o.muelle(60, 82, 65, 95)
    o.bosques((86, 48, 100, 66), (18, 60, 34, 72), (44, 48, 54, 56), (64, 46, 78, 56))
    o.hierba((34, 62, 42, 68), (86, 68, 94, 73), (20, 42, 27, 46))
    o.carteles((58, 79), (38, 47), (84, 47), (31, 54))
    o.prado((10, 10, 114, 84), dens=.3)
    return o.fin()


CARTELES = (
    (58, 79, "Isla Escamas. Pescado fresco. Dragones, no preguntar."),
    (38, 47, "Paso de la sierra. Cuidado con lo que cae del cielo."),
    (84, 47, "Caleta. Prohibido llevarse recuerdos con cáscara."),
    (31, 54, "Bollos al vapor. El cocinero es lento. Muy lento."),
)

GENTE = """
apis 66 62 izq quieto | Apis: ¡No escondo nada! ¿Un dragón? ¿Qué dragón? Je, je...
pescador 58 76 der | Pescador: Hoy pica poco. Algo grande espanta a los peces.
aldeana_a 52 67 der | Vecina: Por las noches se oyen ronquidos en la caleta.
aldeano_a 74 66 izq | Vecino: Los de la Marina se han comido todo el puerto.
marine_g 63 84 izq quieto | Marinero: El comodoro no cabe en el camarote. Duerme en cubierta.
hardy 61 84 der quieto | Hardy: Firmes. Apunte su nombre y el motivo de la visita.
dragon_cr 56 23 der quieto | (La cría te mordisquea el sombrero. Le gusta.)
"""

INTERIORES = {
    "taberna": ("cafe", """
pescador | Pescador: Mi abuelo decía que la isla entera era un nido.
aldeano_a | Vecino: Sopa de cangrejo. Repite, que invita la casa.
"""),
    "posada": ("posada", """
aldeana_a cura | Posadera: Camas limpias y desayuno. A dormir todos.
"""),
    "choza": ("choza", """
bokuden | Bokuden: Siéntate. Los bollos están casi listos. Llevo tres horas con ellos.
apis | Apis: Abuelo, cuéntalo corto, por favor.
"""),
}

LUCHA = """
ryu | RYU | 92 | tanque 100 | cielo fuego | 42:sennenryu
eric | ERIC | 82 | rapido 104 | cielo acero
nelson | NELSON | 88 | tanque 96 | fuego acero
"""
PELEAS = """
ryu | (El viejo dragón levanta la cabeza. Quiere probarte.) | (El dragón cierra los ojos, satisfecho.) | (El dragón resopla y te da un empujón amable.) | (Ronca. Le salen anillos de humo.)
eric | Eric: El viento corta, ¿sabes? Mira. | Eric: Hoy no sopla a mi favor. | Eric: Ni te ha despeinado. Te ha cortado. | Eric: Ya cobraré en otro puerto.
nelson | Nelson: ¡Estoy comiendo! ¡Nadie me interrumpe el postre! | Nelson: ¡Se me ha caído la tarta! | Nelson: Traedme otro plato. | Nelson: Con hambre no se pelea.
"""
GENTE += """
ryu 66 22 abajo quieto | (Un dragón viejísimo de alas verdes descansa junto a la poza.)
eric 82 36 abajo quieto | Eric: Por aquí no pasa nadie. Cosas de negocios.
nelson 62 78 arriba quieto | Nelson: ¿Eso que llevas es un bocadillo?
"""

RECUERDOS = [("prado", [("luffy", 92, 178, 2, 12), ("apis", 172, 178, 2, 0)], "Un huevo enorme", [
    "De pequeño encontré un huevo y lo llevé bajo el sombrero tres días.",
    "Apis: ¿Y qué salió? Un pato. Me siguió todo el verano."])]
