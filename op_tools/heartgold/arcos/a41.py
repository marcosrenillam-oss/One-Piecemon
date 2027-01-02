"""Arco 41: Isla Robledal, de diseño propio. Tierra de gigantes: peñascos en laberinto a poniente, la aldea
de madera en el centro, la casa del bosque al norte y, pasando el puente, un castillo entre la nieve."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "robledal", "Isla Robledal", (42, 55)
MUSICA, FONDO = "SEQ_GS_C_YOSHINO", "MOUNTAIN"
JEFES = "loki | Loki | Loki"
FONDOS = {"castillo": "BATTLE_CASTLE"}


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(52, 50, 48, 41, semilla=104, playa=2, onda=0.07)
    # ---- el laberinto de peñascos, a poniente
    for x, z, rx, rz, s in ((16, 36, 6, 5, 1), (29, 33, 5, 6, 2), (17, 50, 6, 4, 3), (30, 48, 5, 4, 4), (18, 63, 7, 4, 5),
                            (33, 62, 4, 4, 6)):
        o.mancha(x, z, rx, rz, "M", s, 0.05, solo=".,fFa")
    o.senda([(23, 30), (23, 70)], ":", 3, solo=".,fFa")
    o.senda([(23, 56), (40, 56)], ":", 3, solo=".,fFa")
    o.senda([(23, 42), (40, 42)], ":", 3, solo=".,fFa")
    # ---- la aldea de madera
    o.mancha(57, 54, 17, 12, ":", 7, 0.04)
    for x, k, modelo, nombre in ((47, 48, I.CASA_TEJA_ROJA, "taberna"), (57, 46, I.CHOZA, None), (67, 48, I.CASA_TEJA_ROJA, "escuela"),
                                 (45, 58, I.CHOZA, None), (52, 62, I.CASA_TEJA_ROJA, "posada"), (65, 61, I.CHOZA, "choza")):
        p.casa(modelo, x, k, nombre)
    o.pon(I.TOTEM, (51, 51), (62, 51))
    o.pon(I.TRONCOS, (56, 57), (48, 54), huella=((0, 0), (1, 0)))
    o.pon(I.ANTORCHA, (53, 55), (60, 55))
    # ---- la casa del bosque, en un claro rodeado de árboles
    o.mancha(52, 26, 11, 8, ":", 8, 0.03)
    o.grande(I.VILLA_VERDE, 52, 23, (45, 15, 58, 26), "biblioteca", (51, 26))
    o.pon(I.ESTATUA, (46, 29), (57, 29))
    o.caja(50, 27, 54, 44, ":", solo=".,fF")
    o.bosques((34, 14, 44, 30), (60, 14, 72, 32), (40, 32, 48, 40), (57, 34, 66, 41))
    # ---- el juego de los niños: tocones, troncos y un corro de piedra
    o.mancha(77, 68, 8, 6, "a", 9, 0.04, solo=".,fF")
    o.pon(I.TOCON, (72, 66), (75, 64), (79, 64), (82, 66))
    o.pon(I.TRONCOS, (74, 71), (79, 71), huella=((0, 0), (1, 0)))
    o.senda([(72, 56), (77, 62)], ":", 2, solo=".,fFa")
    # ---- la tierra nevada de levante, con el castillo y una hondonada helada
    o.mancha(108, 42, 18, 28, "n", 12, 0.06)
    o.mancha(108, 29, 10, 6, "p", 13, 0.03)
    o.grande(I.CASTILLO, 108, 23, (101, 15, 116, 27), "castillo", (107, 27))
    o.pon(I.ANTORCHA, (103, 31), (112, 31), (103, 38), (112, 38))
    o.caja(105, 28, 110, 48, "p", solo="n")
    o.mancha(108, 58, 8, 5, "i", 14, 0.04, solo="n")
    o.pinar((92, 24, 99, 40), (116, 30, 124, 52), (96, 50, 102, 62), (112, 62, 120, 68), dens=.6)
    o.senda([(74, 50), (94, 48), (106, 46)], ":", 3, solo=".,fFan")
    o.caja(86, 47, 96, 51, "=", solo="~")
    # ---- el puerto
    o.caja(54, 64, 59, 84, ":", solo=".a,fF")
    o.muelle(54, 82, 59, 95)
    o.bosques((30, 70, 50, 78), (62, 74, 72, 82))
    o.hierba((62, 68, 70, 73), (36, 48, 42, 53), (10, 54, 14, 59))
    o.carteles((52, 80), (55, 42), (38, 58), (84, 46), (70, 62))
    o.prado((4, 10, 92, 90), dens=.3)
    return o.fin()


CARTELES = (
    (52, 80, "Isla Robledal. Mire hacia arriba. Hay vecinos."),
    (55, 42, "Casa del Bosque. Libros de dos metros. Traiga escalera."),
    (38, 58, "Peñascos. Los movió un niño jugando."),
    (84, 46, "Ladera blanca. El rey no recibe: gruñe."),
    (70, 62, "Corro de los pequeños. Estatura mínima: tres hombres."),
)

GENTE = """
gigante_r 62 56 izq quieto | Gigante: ¡Un visitante! Casi te barro con las migas.
gigante_b 50 57 der quieto | Giganta: He hecho estofado. El cuenco es ese. Sí, esa bañera.
gigante_v 54 30 der quieto | Abuelo: En mis tiempos las montañas eran más altas. O yo más bajo.
nino_g 75 67 der | Niño: ¿Eres un muñeco? ¡Mamá, el muñeco habla!
nina_g 79 67 izq | Niña: Te guardo en el bolsillo y te enseño mi casa.
nino_h 73 69 der | Niño: ¡De mayor seré el guerrero más alto! ¡Ya voy por el tejado!
gerd 46 51 der quieto | Gerd: Soy la médica. No te muevas, que te piso la venda.
goldberg 66 52 izq quieto | Goldberg: ¡Yo cocino! El secreto es remover con un remo.
stansen 58 77 der quieto | Stansen: Tu barco es muy mono. ¿Lo usas en la bañera?
ripley 63 45 abajo quieto | Ripley: Mi casa es la última. Se ve desde todas partes.
ange 60 32 izq quieto | Ange: Me escondo cuando vienen de fuera. Hoy no me ha dado tiempo.
colon 76 73 arriba quieto | Colon: ¡Soy el jefe de la pandilla! ¡Tú puedes ser el vigía!
dorry 37 44 der quieto | Dorry: Ya nadie se acuerda de por qué empezó la pelea. ¡Ni falta que hace!
brogy 37 54 der quieto | Brogy: ¡Cien años peleando y seguimos empatados!
"""

INTERIORES = {
    "biblioteca": ("santuario", """
robin_32 | Robin: Aquí los libros pesan más que yo. Pasamos la página entre tres.
ange | Ange: Ese no lo leas de noche.
"""),
    "castillo": ("teatro", """
harald | Retrato: (Un rey enorme mira al mar. El marco ocupa toda la pared.)
"""),
    "taberna": ("taberna", """
usopp_32 | Usopp: ¡Por fin! ¡La tierra de los guerreros! ¡No me tiemblan las piernas, es emoción!
gigante_n | Gigante: ¡Otra jarra! ¡Cuidado, que nadas!
"""),
    "escuela": ("teatro", """
nina_g | Niña: Hoy toca contar hasta mil. Con los dedos de toda la clase.
"""),
    "posada": ("posada", """
gerd cura | Gerd: La cama más pequeña que tengo es un cajón. Duerme tranquilo.
"""),
    "choza": ("choza", """
gigante_b | Giganta: Tejo un gorro. Cuarenta ovejas. Todavía falta la borla.
"""),
}

LUCHA = """
loki | LOKI | 94 | fuerte 160 | rayo haki
loki_d | LOKI | 92 | fuerte 168 | sombra rayo | loki
shamrock | SHAMROCK | 84 | rapido 156 | acero sombra
gunko | GUNKO | 84 | rapido 142 | cielo acero
gunko_p | GUNKO | 88 | magico 156 | sombra | imu
killingham_k | KILLINGHAM | 90 | magico 150 | sombra normal | killingham
sommers | SOMMERS | 82 | tanque 146 | planta veneno
gaban | GABAN | 82 | fuerte 154 | acero haki
ragnir | RAGNIR | 84 | rapido 142 | hielo
gigante_r | GIGANTE | 94 | tanque 116 | lucha | giant_guard
"""

PELEAS = """
loki | Loki: ¿Sabes cuánto hace que nadie sube a saludarme? ¡Cien truenos! | Loki: ¡Jajaja! ¡Ahora sí hay tormenta! | Loki: Pequeño y ruidoso. Me caes bien. | Loki: Si oyes un trueno, es que me río.
shamrock | Shamrock: Te pareces a alguien. No recuerdo si me caía bien. | Shamrock: ...Ya recuerdo. Me caía mal. | Shamrock: Arrodillado quedas mejor. | Shamrock: No vuelvas a mirarme así.
gunko | Gunko: Flecha hacia delante. Tú, hacia atrás. | Gunko: ¿Por qué... me suena esta canción? | Gunko: Dirección correcta. | Gunko: Tarareo algo. No sé de dónde lo saqué.
killingham_k | Killingham: Duerme. Lo que sueñes, lo suelto. | Killingham: He soñado que perdía. | Killingham: Bonita pesadilla. | Killingham: No cuentes ovejas cerca de mí.
sommers | Sommers: Las rosas son para mirar. Las espinas, para ti. | Sommers: ¡Me he pinchado! | Sommers: Qué jardín tan bonito. | Sommers: Estoy podando.
gaban | Gaban: Dos hachas y muchas canas. ¿Qué te da más miedo? | Gaban: ¡Ja! Tienes la misma mirada que un viejo amigo. | Gaban: Te falta mar. | Gaban: Saluda a los míos si los ves.
hajrudin | Hajrudin: ¡Un guerrero saluda con el puño! | Hajrudin: ¡Así se saluda! | Hajrudin: ¡Con ganas, hombre! | Hajrudin: ¡Mi barco va detrás del tuyo! Con cuidado de no pisarlo.
ragnir | (La ardilla te huele el sombrero y enseña los dientes.) | (La ardilla se hace una bola.) | (La ardilla brinca de alegría.) | (Duerme con la cola por manta.)
"""
GENTE += """
loki 108 33 abajo quieto | Loki: ¡Eh, hormiga! ¡Más alto, que no te oigo!
shamrock 104 44 der quieto | Shamrock: Aquí termina tu paseo.
gunko 88 49 izq quieto | Gunko: Nadie cruza el puente. Lo dice la flecha.
killingham_k 101 46 abajo quieto | Killingham: Qué ojeras. Justo lo que buscaba.
sommers 48 44 der quieto | Sommers: Cuidado dónde pisas. Acabo de plantar.
gaban 24 68 arriba quieto | Gaban: Busco setas. También busco pelea, si sale.
hajrudin 56 72 abajo quieto | Hajrudin: ¡Recién llegado! ¡Bienvenido! ¡En guardia!
ragnir 108 56 arriba quieto | (Una ardilla de hielo del tamaño de una casa.)
"""
FASES = {"loki": [("loki_d", "Loki: ¡Que tiemblen las nubes!")],
         "gunko": [("gunko_p", "(A Gunko se le encienden los ojos. Esa no es su voz.)")]}
SALVAJES = ("gigante_r",)

RECUERDOS = [("prado", [("luffy", 92, 178, 2, 12), ("usopp_32", 172, 178, 2, 0)], "Medirse con un roble", [
    "Había un roble en mi pueblo. Cada verano me hacía una marca en el tronco.",
    "Usopp: La mía estaba más alta. Bueno, me subí a una piedra."])]
