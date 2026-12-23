"""Prueba de estilo: interior del PARTYS BAR de Villa Foosha en los dos estilos candidatos
(maquetas, no van en la ROM).

  HGSS: la taberna se monta con piezas oficiales de interiores de HeartGold/SoulSilver
        (pared, estanterías, cuadro, armarios y barra de la casa de Kurt; suelo, mesa,
        sillas y planta de la sala de la Zona Safari), como se monta un mapa en un hack.
  NB2:  el Café Sonata de Ciudad Porcelana (Negro 2/Blanco 2), sin sus NPC.

Los personajes son los de las láminas del usuario (Luffy, Shanks, Lucky Roux, Benn Beckman
y Makino), recortados sin redibujar, a su tamaño de dibujo (unos 32 px).
Uso: python3 op_tools/estilo/bar_prueba.py   (capturas en el scratchpad, no se suben)
"""
import os, sys
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oficial as OF
from oficial import L, R, REF, S, HG, B2, pega, sombra, esc_alto, copia, caja_hgss

OUT = "/tmp/claude-0/s/001809319369/scratchpad/of/"


# ---------------------------------------------------------------- personajes de las láminas
CAJAS = {
    ("shanks", "abajo"): ("shanks_mapa_animaciones", (1283, 247, 1350, 314)),
    ("shanks", "izquierda"): ("shanks_mapa_animaciones", (1003, 247, 1062, 314)),
    ("shanks", "derecha"): ("shanks_mapa_animaciones", (733, 247, 795, 314)),
    ("lucky", "abajo"): ("lucky_roux_mapa", (226, 148, 330, 268)),
    ("lucky", "derecha"): ("lucky_roux_mapa", (882, 148, 978, 270)),
    ("lucky", "izquierda"): ("lucky_roux_mapa", (1208, 148, 1302, 270)),
    ("benn", "abajo"): ("benn_mapa", (250, 203, 342, 342)),
    ("benn", "izquierda"): ("benn_mapa", (1220, 203, 1310, 342)),
    ("benn", "derecha"): ("benn_mapa", (884, 203, 978, 342)),
    ("makino", "abajo"): ("habitantes_1", (336, 254, 424, 442)),
}
ALTO = {"luffy": 31, "shanks": 35, "lucky": 33, "benn": 35, "makino": 30}
_c = {}


def figura(quien, dirx):
    if quien == "luffy":
        return OF.muneco("luffy", dirx)
    k = (quien, dirx)
    if k not in _c:
        lam, caja = CAJAS[k]
        img = Image.open(REF + lam + ".webp").convert("RGB")
        _c[k] = L.recortar(img, caja, None, tolerancia=26, desde_borde=True, huecos=False)
    return _c[k]


def pon(img, quien, dirx, pie_x, pie_y, alto=None, con_sombra=True):
    fig = esc_alto(figura(quien, dirx), alto or ALTO[quien])
    if con_sombra:
        sombra(img, pie_x, pie_y - 1, max(6, fig.width // 3), 3)
    pega(img, fig, pie_x - fig.width // 2, pie_y - fig.height + 1)


# ---------------------------------------------------------------- HGSS: taberna con piezas oficiales
def pieza(src, caja, espejo=False):
    p = src.crop(caja)
    return p.transpose(Image.FLIP_LEFT_RIGHT) if espejo else p


def bar_hgss():
    kurt = Image.open(HG + "kurt.png").convert("RGB")
    safari = Image.open(HG + "safari-pc.png").convert("RGB")
    # en la captura, la cabeza de Kurt tapa la estantería derecha: se completa con la izquierda
    k = np.array(kurt)
    k[58:72, 119:134] = k[58:72, 104:119]
    kurt = Image.fromarray(k)
    im = Image.new("RGB", (256, 192), (0, 0, 0))
    suelo = pieza(safari, (80, 104, 96, 120))               # tablas del suelo (Zona Safari)
    for y in range(30, 192, 16):
        for x in range(0, 256, 16):
            im.paste(suelo, (x, y))
    pared = pieza(kurt, (176, 26, 192, 56))                 # pared de tablones (casa de Kurt)
    for x in range(0, 256, 16):
        im.paste(pared, (x, 0))
    est = pieza(kurt, (102, 32, 150, 72))                   # estanterías de botellas
    im.paste(est, (6, 2))
    im.paste(est, (54, 2))
    im.paste(pieza(kurt, (198, 31, 230, 47)), (156, 6))     # cuadro
    im.paste(pieza(kurt, (214, 50, 246, 74)), (206, 14))    # armarios
    return im


def barra_hgss(im):
    """La barra (tramo recto de la casa de Kurt repetido y la esquina con las espadas)."""
    kurt = Image.open(HG + "kurt.png").convert("RGB")
    tramo = pieza(kurt, (90, 54, 104, 69))
    for x in range(0, 118, 14):
        im.paste(tramo, (x, 50))
    im.paste(pieza(kurt, (72, 54, 90, 97), espejo=True), (116, 50))


def mesa_hgss(im, mx, my, sillas_izq=True):
    safari = Image.open(HG + "safari-pc.png").convert("RGB")
    sillas = pieza(safari, (136, 148, 152, 186))
    im.paste(pieza(safari, (104, 142, 136, 186)), (mx, my))
    im.paste(sillas, (mx + 32, my + 6))
    if sillas_izq:
        im.paste(sillas.transpose(Image.FLIP_LEFT_RIGHT), (mx - 16, my + 6))


# ---------------------------------------------------------------- NB2: Café Sonata sin NPC
def bar_nb2():
    im = OF.abre(B2 + "meloettafes1.png")
    copia(im, (86, 6, 106, 31), 32, 0)              # camarero tras la barra
    copia(im, (116, 24, 138, 56), 30, 0)            # el guitarrista
    copia(im, (72, 26, 92, 58), 60, 0)              # el de negro junto al taburete
    a = np.array(im)                                # el de la derecha: la sala es simétrica
    a[40:78, 164:192] = a[40:78, 63:91][:, ::-1]
    im = Image.fromarray(a)
    # los dos del centro: el suelo es liso con un degradado de luz; cada fila se rellena
    # fundiendo el color de la izquierda con el de la derecha
    a = np.array(im).astype(float)
    x0, x1 = 94, 146
    for y in range(82, 124):
        izq, der = a[y, x0 - 1], a[y, x1]
        for x in range(x0, x1):
            t = (x - x0 + 1) / (x1 - x0 + 1)
            a[y, x] = izq * (1 - t) + der * t
    a = a.astype(np.uint8)
    global _CAJA_NB2
    _CAJA_NB2 = Image.fromarray(a[144:192].copy())   # la caja de texto original de NB2
    a[144:192] = 0                                    # sin diálogo, debajo de la sala no hay nada
    return Image.fromarray(a)


_CAJA_NB2 = None


def caja_nb2(img, lineas):
    img = img.copy(); img.paste(_CAJA_NB2, (0, 144))
    a = np.array(img)
    a[150:188, 6:247] = (250, 250, 250)
    img = Image.fromarray(a)
    for i, t in enumerate(lineas):
        OF.dsfont.texto(img, 14, 153 + 16 * i, t, (82, 82, 90), (190, 190, 198))
    return img


def detras(im, dibuja, hasta_y):
    """Dibuja a alguien detrás de un mueble: solo se queda lo que asoma por encima de hasta_y."""
    t = im.copy()
    dibuja(t)
    im.paste(t.crop((0, 0, 256, hasta_y)), (0, 0))


DIALOGO = ["Shanks: ¡Ja, ja, ja! ¿Pirata tú, Luffy?", "¡Si no aguantas ni un vaso de zumo!"]


# ---------------------------------------------------------------- vídeo: Luffy entra en el bar
_lf = {}


def luffy_paso(dirx, fot):
    if not _lf:
        import luffy_mapa_usuario as LM
        lam = Image.open(REF + "luffy_mapa_4_formas.webp").convert("RGB")
        filas = LM.filas_forma(lam, 110, 442, LM.FILAS4, 3)
        for i, d in enumerate(("abajo", "arriba", "derecha", "izquierda")):
            _lf[d] = [esc_alto(f, ALTO["luffy"]) for f in filas[i]]
    return _lf[dirx][fot]


def fondo_hgss():
    h = bar_hgss()
    pon(h, "makino", "abajo", 62, 58)
    barra_hgss(h)
    detras(h, lambda t: pon(t, "lucky", "abajo", 196, 84, con_sombra=False), 76)
    mesa_hgss(h, 180, 72)
    pon(h, "benn", "abajo", 104, 92)
    mesa_hgss(h, 52, 130)
    return h


def fondo_nb2():
    n = bar_nb2()
    detras(n, lambda t: pon(t, "makino", "abajo", 97, 34, con_sombra=False), 29)
    pon(n, "benn", "derecha", 72, 74)
    detras(n, lambda t: pon(t, "lucky", "abajo", 181, 78, con_sombra=False), 71)
    return n


def cuadro(fondo, shanks, luffy, caja):
    """luffy = (x, y, dir, fotograma); shanks = (x, y); caja: función que pone el texto o None."""
    im = fondo.copy()
    lx, ly, ld, lfot = luffy
    pj = [(ly, lambda: (sombra(im, lx, ly - 1, 10, 3), pega(im, luffy_paso(ld, lfot),
                         lx - luffy_paso(ld, lfot).width // 2, ly - luffy_paso(ld, lfot).height + 1))),
          (shanks[1], lambda: pon(im, "shanks", "izquierda", shanks[0], shanks[1]))]
    for _, f in sorted(pj, key=lambda t: t[0]):
        f()
    return caja(im) if caja else im


def video(ruta):
    import subprocess, tempfile
    from PIL import ImageDraw, ImageFont
    fh, fn = fondo_hgss(), fondo_nb2()
    caja_h = lambda im: (im.paste(caja_hgss(DIALOGO), (0, 143)), im)[1]
    caja_n = lambda im: caja_nb2(im, DIALOGO)
    # recorridos: de la puerta (abajo) hasta Shanks, y se gira hacia él
    rec = {"h": ((128, 200), (128, 128), (152, 126)), "n": ((116, 140), (116, 66), (142, 64))}
    fuente = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    tmp = tempfile.mkdtemp(dir="/tmp/claude-0/s/001809319369/scratchpad")
    n_cuadros = 0
    paso = 1.6
    largo = max(int((r[0][1] - r[1][1]) / paso) for r in rec.values())
    total = largo + 20 + 90
    for i in range(total):
        lados = []
        for clave, fondo, caja in (("h", fh, caja_h), ("n", fn, caja_n)):
            (x0, y0), (x1, y1), sh = rec[clave]
            pasos = int((y0 - y1) / paso)
            if i < pasos:
                y = int(round(y0 - i * paso)); d = "arriba"; fot = (0, 1, 0, 2)[(i // 7) % 4]
            elif i < largo + 10:
                y = y1; d = "arriba"; fot = 0
            else:
                y = y1; d = "derecha"; fot = 0
            c = cuadro(fondo, sh, (x1, y, d, fot), caja if i >= largo + 20 else None)
            lados.append(c.resize((768, 576), Image.NEAREST))
        lienzo = Image.new("RGB", (1568, 640), (24, 20, 18))
        dr = ImageDraw.Draw(lienzo)
        for k, (tit, lado) in enumerate(zip(("HeartGold / SoulSilver", "Negro 2 / Blanco 2"), lados)):
            x = 10 + k * 790
            dr.text((x + 4, 14), tit, font=fuente, fill=(250, 236, 200))
            lienzo.paste(lado, (x, 56))
        lienzo.save(f"{tmp}/{n_cuadros:04d}.png"); n_cuadros += 1
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", f"{tmp}/%04d.png",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", ruta], check=True)


def lamina(h, n, ruta):
    from PIL import ImageDraw, ImageFont
    FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
    FM = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
    FS = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 21)
    M, W = 30, 30 + 2 * (768 + 30)
    im = Image.new("RGB", (W, 1010), (246, 240, 226))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 84), fill=(60, 40, 30))
    d.text((M, 20), "Prueba: interior del PARTYS BAR en los dos estilos", font=FB, fill=(255, 255, 255))
    textos = [("HeartGold / SoulSilver", (176, 140, 30),
               ["Sala montada con piezas oficiales de HGSS (casa de Kurt y Safari).",
                "Pared, estanterías, barra, mesas y sillas: todo sale del juego.",
                "Tus personajes a su tamaño de dibujo, con la caja de texto de HGSS."]),
              ("Negro 2 / Blanco 2", (24, 84, 76),
               ["El Café Sonata de Ciudad Porcelana, tal cual, sin sus personajes.",
                "Sala en perspectiva con luces cálidas: más ambiente de taberna.",
                "Tus personajes a su tamaño de dibujo, con la caja de texto de NB2."])]
    for k, (pant, (tit, color, lineas)) in enumerate(zip((h, n), textos)):
        x = M + k * (768 + 30)
        d.rectangle((x, 104, x + 768, 150), fill=color)
        d.text((x + 12, 112), tit, font=FM, fill=(255, 255, 255))
        im.paste(pant.resize((768, 576), Image.NEAREST), (x, 162))
        d.rectangle((x - 3, 159, x + 770, 740), outline=(60, 40, 30), width=3)
        for i, t in enumerate(lineas):
            d.text((x + 4, 760 + i * 32), "•  " + t, font=FS, fill=(40, 30, 24))
    d.text((M, 900), "Personajes: Luffy, Shanks, Lucky Roux, Benn Beckman y Makino, recortados de tus láminas sin redibujar.",
           font=FS, fill=(40, 30, 24))
    d.text((M, 934), "Escenario, cajas de texto y letra: gráficos oficiales de cada juego. Nada inventado.",
           font=FS, fill=(40, 30, 24))
    im.save(ruta)


def main():
    os.makedirs(OUT, exist_ok=True)
    # --- HGSS
    h = bar_hgss()
    pon(h, "makino", "abajo", 62, 58)
    barra_hgss(h)
    detras(h, lambda t: pon(t, "lucky", "abajo", 196, 84, con_sombra=False), 76)
    mesa_hgss(h, 180, 72)
    pon(h, "benn", "abajo", 104, 92)
    pon(h, "luffy", "derecha", 128, 128)
    pon(h, "shanks", "izquierda", 152, 126)
    mesa_hgss(h, 52, 130)
    h.save(OUT + "bar_hgss_sin.png")
    hc = h.copy(); hc.paste(caja_hgss(DIALOGO), (0, 143))
    hc.save(OUT + "bar_hgss.png")
    # --- NB2
    n = bar_nb2()
    n.save(OUT + "bar_nb2_vacio.png")
    detras(n, lambda t: pon(t, "makino", "abajo", 97, 34, con_sombra=False), 29)
    pon(n, "benn", "derecha", 72, 74)
    pon(n, "luffy", "derecha", 116, 66)
    pon(n, "shanks", "izquierda", 142, 64)
    detras(n, lambda t: pon(t, "lucky", "abajo", 181, 78, con_sombra=False), 71)
    n.save(OUT + "bar_nb2_sin.png")
    n = caja_nb2(n, DIALOGO)
    n.save(OUT + "bar_nb2.png")
    for f in ("bar_hgss", "bar_hgss_sin", "bar_nb2", "bar_nb2_sin"):
        i = Image.open(OUT + f + ".png")
        i.resize((i.width * 3, i.height * 3), Image.NEAREST).save(OUT + f + "_x3.png")
    lamina(Image.open(OUT + "bar_hgss.png"), Image.open(OUT + "bar_nb2.png"),
           R + "/docs/onepiece/sprites/prueba_bar_hgss_nb2.png")
    video(R + "/docs/onepiece/videos/prueba_bar_hgss_nb2.mp4")
    print("hecho")


if __name__ == "__main__":
    main()
