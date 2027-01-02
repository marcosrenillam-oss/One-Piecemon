"""Arco 38: Isla Concordia, de diseño propio. Un puerto abajo, una escalinata que corta el acantilado y,
arriba, la ciudad blanca donde se reúnen los reyes, con sus jardines y su palacio."""
from arcos.obra import Obra

CLAVE, NOMBRE, CARTA = "concordia", "Isla Concordia", (5, 55)
MUSICA, FONDO = "SEQ_GS_C_FUSUBE", "BATTLE_CASTLE"
JEFES = "lucci_0 | Lucci | Lucci"
BARCOS = [("marina", 30, 88, ["Un buque de escolta.", "Brilla tanto que molesta."])]


def plano(I):
    o = Obra(I)
    p = o.p
    o.isla(64, 46, 58, 42, semilla=71, playa=2, onda=0.05)
    # ---- el acantilado que separa el puerto de la ciudad alta
    o.mancha(64, 30, 52, 29, "M", 12, 0.04)
    o.mancha(64, 28, 45, 22, "#", 12, 0.03)
    o.caja(60, 46, 69, 70, "#")
    # ---- la ciudad alta: el palacio en medio, villas a los lados y jardines de setos
    o.grande(I.PALACIO, 64.5, 15.5, (58, 9, 71, 21), "palacio", (63, 21))
    o.grande(I.VILLA_VERDE, 38, 21, (31, 13, 44, 24))
    o.grande(I.VILLA_VERDE, 92, 21, (85, 13, 98, 24))
    o.pon(I.ESTATUA_BLANCA, (57, 24), (71, 24), (57, 30), (71, 30), (57, 36), (71, 36))
    o.fuente(64, 32)
    for x0 in (30, 78):
        o.caja(x0, 29, x0 + 20, 43, ".")
        o.caja(x0 + 9, 29, x0 + 11, 43, "#")
        o.caja(x0, 35, x0 + 20, 37, "#")
        for a, b in ((x0 + 1, 30), (x0 + 12, 30), (x0 + 1, 38), (x0 + 12, 38)):
            o.caja(a, b, a + 7, b + 4, "F")
    o.faroles((52, 27), (76, 27), (52, 44), (76, 44), (58, 50), (70, 50), (58, 60), (70, 60))
    o.bancos((36, 27), (92, 27), (55, 41), (73, 41))
    p.casa(I.CASA_BLANCA, 25, 33, "posada")
    p.casa(I.CASA_BLANCA, 105, 33, "consejo")
    p.casa(I.CASA_BLANCA, 104, 41)
    p.casa(I.CASA_BLANCA, 26, 41)
    # ---- el puerto de tejas rojas
    o.mancha(64, 74, 34, 7, "#", 6, 0.03)
    for x, k, modelo, nombre in ((36, 72, I.CASA_TEJA_ROJA, "cantina"), (45, 70, I.CASA_TEJA_ROJA, None),
                                 (54, 71, I.CASA_TEJA_ROSA, None), (78, 71, I.CASA_TEJA_ROJA, "botica"),
                                 (87, 70, I.CASA_TEJA_ROSA, None), (96, 72, I.CASA_TEJA_ROJA, None)):
        p.casa(modelo, x, k, nombre)
    o.puestos(I.PUESTO_FRUTA, (50, 77))
    o.puestos(I.PUESTO_FLORES, (80, 77))
    o.pon(I.TRONCOS, (40, 78), (90, 78), huella=((0, 0), (1, 0)))
    o.caja(62, 78, 67, 86, "#", solo=".a")
    o.muelle(62, 86, 67, 95)
    o.muelle(44, 82, 48, 92)
    o.muelle(82, 82, 86, 92)
    o.caja(44, 78, 48, 83, "#", solo=".a")
    o.caja(82, 78, 86, 83, "#", solo=".a")
    # ---- las laderas
    o.bosques((12, 54, 30, 68), (98, 54, 116, 68), (38, 60, 56, 66), (72, 60, 92, 66))
    o.hierba((18, 68, 28, 73), (100, 68, 110, 73))
    o.carteles((60, 82), (59, 68), (60, 26), (29, 27), (100, 27))
    o.prado((8, 50, 120, 90), dens=.25)
    return o.fin()


CARTELES = (
    (60, 82, "Isla Concordia. Aquí se viene a hablar. Por turnos."),
    (59, 68, "Ciento doce escalones. Ánimo."),
    (60, 26, "Palacio de la Concordia. Hoy: reyes. No se aceptan autógrafos."),
    (29, 27, "Jardín de Poniente. El césped es rey. No lo pise."),
    (100, 27, "Jardín de Levante. Las rosas muerden si se las insulta."),
)

GENTE = """
vivi_38 52 34 der | Vivi: ¡Tú! ¡Aquí! Disimula. Soy una princesa muy seria.
cobra_38 52 38 der quieto | Cobra: Las reuniones se ganan escuchando. Y con asientos cómodos.
pell_38 48 26 abajo quieto | Pell: Desde arriba se ve todo. Sobre todo, quién llega tarde.
rebecca_38 76 34 izq quieto | Rebecca: Me han hecho ponerme zapatos. ¡Zapatos!
riku_38 76 38 izq quieto | Riku: Un vecino es un rey al que puedes pedirle sal.
shira_38 84 27 abajo quieto | Shirahoshi: ¡Un bosque de verdad! ¡Y está recortado en cuadraditos!
neptune_38 88 27 izq quieto | Neptune: ¡Jo, jo! Aquí la silla no cabe debajo de mí.
dalton_38 66 62 abajo quieto | Dalton: He subido la escalera dos veces. Me olvidé el discurso.
wapol_38 94 76 izq | Wapol: ¡Mu, ja, ja! Me he comido el menú. El cartón estaba en su punto.
stelly_38 34 26 der quieto | Stelly: Soy el más importante de la mesa. De la mesa de los niños.
charlos_38 68 28 abajo | Charlos: ¡Quiero eso! ¿Qué es? ¡Da igual, lo quiero!
mjosgard 80 36 abajo quieto | Mjosgard: Uno puede cambiar. Cuesta una vida y vale la pena.
koala_38 60 76 der quieto | Koala: Yo no estoy aquí. Y tú tampoco me has visto.
aldeana_a 54 75 abajo | Vecina: Cuando hay reyes en la ciudad, el pan sube. Cada cuatro años.
aldeano_b 74 80 izq | Mozo: He cargado treinta y dos baúles. Treinta eran sombreros.
"""

INTERIORES = {
    "palacio": ("santuario", """
anciano_a | Anciano: Cinco sillas. Ni una más.
anciano_b | Anciano: Estamos reunidos. Siempre estamos reunidos.
"""),
    "consejo": ("teatro", """
anciano_c | Anciano: La siguiente propuesta es no escuchar propuestas.
anciano_d | Anciano: Votos a favor: todos los presentes.
anciano_e | Anciano: Que conste en acta mi bostezo.
"""),
    "posada": ("posada", """
vivi_38 cura | Vivi: Siéntate y descansa. Nadie mira. Los reyes duermen la siesta.
"""),
    "cantina": ("taberna", """
aldeano_b | Mozo: Un brindis por los escalones. Por cada uno.
"""),
    "botica": ("botiquin", """
aldeana_a | Boticaria: Vendo crema para rodillas. Con esa escalera, soy rica.
"""),
}

LUCHA = """
lucci_0 | LUCCI | 84 | rapido 146 | normal haki | 40:lucci
kaku_0 | KAKU | 84 | rapido 132 | acero normal | 40:kaku
karasu | KARASU | 84 | magico 120 | sombra cielo
morley | MORLEY | 90 | tanque 122 | tierra
lindbergh | LINDBERGH | 76 | magico 116 | hielo rayo
belo_betty | BELO BETTY | 80 | rapido 114 | normal fuego
guardia_s | GUARDIA | 78 | normal 104 | acero | holy_guard
"""

PELEAS = """
lucci_0 | Lucci: Traje nuevo. Las garras son las mismas. | Lucci: Bien. Sigues sin aburrirme. | Lucci: Ni una arruga. | Lucci: La paloma te saluda. Yo no.
kaku_0 | Kaku: ¡Cuánto tiempo! ¿Sigues rompiendo barcos? | Kaku: ¡Ja! Eso sí que no lo echaba de menos. | Kaku: Bonito día para saltar tejados. | Kaku: Cuida ese barco, ¿eh?
karasu | Karasu: ...cra... | Karasu: (Muy bajito) Has ganado. He dicho que has ganado. | Karasu: ...cra, cra. | Karasu: (No oyes lo que dice.)
morley | Morley: ¡Cariño, qué tierra tan blandita! | Morley: ¡Ay, qué fuerte eres! | Morley: ¡Hasta el fondo! | Morley: He hecho un túnel al baño.
lindbergh | Lindbergh: ¿Probamos mi último invento? Lo probamos contigo. | Lindbergh: Anotado: no probarlo más. | Lindbergh: ¡Funciona! | Lindbergh: Le falta un tornillo. A mí no.
belo_betty | Belo Betty: ¡Arriba esa cabeza! ¡Y esos puños! | Belo Betty: ¡Así se hace! | Belo Betty: ¡Otra vez, levántate! | Belo Betty: ¡Ánimo para todo el mundo!
"""
GENTE += """
lucci_0 63 27 abajo quieto | Lucci: La reunión es privada.
kaku_0 66 52 abajo quieto | Kaku: Control de sombreros. El tuyo está muy bien.
karasu 18 64 der quieto | Karasu: ...cra...
morley 104 71 izq quieto | Morley: ¡Shhh, cariño! ¡Misión secreta!
lindbergh 46 86 arriba quieto | Lindbergh: Arreglo el muelle. Le pongo ruedas.
belo_betty 84 86 arriba quieto | Belo Betty: ¡Vamos, vamos! ¡Que esa escalera no se sube sola!
"""
SALVAJES = ("guardia_s",)

RECUERDOS = [("vela", [("luffy", 92, 178, 2, 12), ("vivi_38", 172, 178, 2, 0)], "Saludar de espaldas", [
    "Cuando un amigo se queda en tierra, hay quien mira atrás y quien levanta el brazo.",
    "Vivi: Yo miré hasta que el barco fue un punto. Luego seguí mirando el punto."])]
