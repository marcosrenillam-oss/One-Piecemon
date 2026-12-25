# guarda en heartgold/laminas solo las casillas de muñecos de las láminas del usuario
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import munecos as m
from PIL import Image

def guardar(origen, nombre):
    im = Image.open(origen).convert('RGB')
    k = im.width / 1400
    out = Image.new('RGB', im.size, (253, 248, 236))
    for lam, cols, filas, (w, h) in m.DS.values():
        if lam != nombre:
            continue
        for x in cols:
            for y in filas:
                if y is None:
                    continue
                c = (round((x - w / 2) * k), round((y - h / 2) * k), round((x + w / 2) * k), round((y + h / 2) * k))
                out.paste(im.crop(c), c[:2])
    out.save(os.path.join(m.LAMINAS, nombre + '.webp'), lossless=True)

for origen, nombre in zip(sys.argv[1::2], sys.argv[2::2]):
    guardar(origen, nombre)
