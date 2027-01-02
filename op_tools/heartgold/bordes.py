"""Los bordes del terreno, con las piezas de transición del propio juego: el camino, la playa y el huerto
se funden con la hierba (road01_r, beach01_r, grass02_r) y la tierra baja al mar mojándose (swave_un).

Cada pieza de 32x32 del juego trae un borde recto (columnas 0-15) y las dos esquinas redondeadas
(columnas 16-31: arriba, una esquina de hierba; abajo, una esquina de camino). Se ponen centradas en las
esquinas de las casillas; la orilla y el bordillo de las plazas, a lo largo de cada canto.
"""
import math

HIERBA = ".,fFTtvrhH"
MAR = "~RA"
CUALQUIERA = "B=dD"             # casas y muelles: lo que haya al lado manda
ENCIMA = 0.25                   # sobre el suelo

# capa -> (textura de borde, letras de dentro, letras de fuera)
CAPAS = (("grass02_r", ",H", ".fFTtvrh:#ab"), ("road01_r", ":b", HIERBA), ("beach01_r", "a", HIERBA),
         ("op_barena", "c", "sZ"), ("op_bnieve", "p", "nz"))
# orillas: letras de tierra -> [(textura, distancia al canto donde empieza (hacia tierra, negativa), lado)]
ORILLAS = ((HIERBA, (("beach01_r", -16, False), ("swave_un", -5, True))), ("a:b", (("swave_un", -5, True),)),
           ("sZc", (("op_oarena", -5, True),)), ("nzp", (("op_onieve", -5, True),)))
PLAZA = "#"
USADAS = {"grass02_r", "road01_r", "beach01_r", "swave_un", "fieldkk01_r", "grass01_a", "road01_sub", "beach_sub", "etc_a"}


def azar(x, z, n=0):
    """Siempre lo mismo para la misma casilla."""
    h = (x * 73856093 ^ z * 19349663 ^ n * 83492791) & 0xFFFFFFFF
    h = (h ^ h >> 13) * 1274126177 & 0xFFFFFFFF
    return ((h ^ h >> 16) & 0xFFFF) / 65536


def _ruido(x, z):
    """Manchas suaves de unas ocho casillas."""
    def s(a, b):
        return azar(a, b, 7)
    fx, fz = x / 6.0, z / 6.0
    ix, iz = math.floor(fx), math.floor(fz)
    u, v = fx - ix, fz - iz
    u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
    return ((s(ix, iz) * (1 - u) + s(ix + 1, iz) * u) * (1 - v)
            + (s(ix, iz + 1) * (1 - u) + s(ix + 1, iz + 1) * u) * v)


def praderas(filas, cuales):
    """Manchas de hierba clara en las praderas lisas (solo cambia el dibujo): '.' -> ','."""
    def letra(x, z):
        t = filas.get((x // 32, z // 32))
        return t[z % 32][x % 32] if t else "~"

    clara = {(x, z) for (cx, cz), t in filas.items() if (cx, cz) in cuales for z in range(32 * cz, 32 * cz + 32)
             for x in range(32 * cx, 32 * cx + 32)
             if t[z % 32][x % 32] == "." and _ruido(x, z) > 0.56
             and all(letra(x + a, z + b) in ".fFTtvrh" for a in (-1, 0, 1) for b in (-1, 0, 1))}
    # fuera las de una casilla de ancho: no caben los bordes
    for _ in range(2):
        clara = {c for c in clara if any(all((c[0] + a + i, c[1] + b + j) in clara for i in (0, 1) for j in (0, 1))
                                         for a in (-1, 0) for b in (-1, 0))}
    return {(cx, cz): ["".join("," if (32 * cx + x, 32 * cz + z) in clara else c for x, c in enumerate(f))
                       for z, f in enumerate(t)] for (cx, cz), t in filas.items()}


_M = 0.4                        # margen de la muestra: en el canto justo la DS coge el punto de al lado


def _dentro(v):
    """De -8..8 en la casilla a 0..16 en la textura, sin llegar al canto."""
    return min(max(v + 8, _M), 16 - _M)


def _cuadro(lz, tex, x0, z0, x1, z1, uv, y):
    """uv: función (x, z) -> (s, t) en coordenadas de la casilla."""
    lz.cara(tex, [((x, y, z), uv(x, z)) for x, z in ((x0, z0), (x0, z1), (x1, z1), (x1, z0))])


def _tramos(sueltos, largo=3):
    """Junta posiciones seguidas: [(inicio, cuántas)]"""
    out = []
    for p in sorted(sueltos):
        if out and out[-1][0] + out[-1][1] == p and out[-1][1] < largo:
            out[-1][1] += 1
        else:
            out.append([p, 1])
    return out


def poner(lz, casilla, ox, oz, suelo, mar, orilla=True):
    """Añade al trozo (lz) los bordes de sus casillas; casilla(x, z) da la letra de cualquiera del mundo."""
    y = suelo + ENCIMA
    X = lambda gx: -256 + 16 * (gx - ox)
    Z = lambda gz: -256 + 16 * (gz - oz)

    # ---- camino, playa y huerto: piezas centradas en las esquinas
    rectos = {}
    for gz in range(oz, oz + 32):
        for gx in range(ox, ox + 32):
            c = [casilla(gx - 1, gz - 1), casilla(gx, gz - 1), casilla(gx - 1, gz), casilla(gx, gz)]
            if c[0] == c[1] == c[2] == c[3]:
                continue
            for k in range(4):                  # casas y muelles: como la casilla de debajo, o la de al lado
                if c[k] in CUALQUIERA:
                    c[k] = next((c[j] for j in (k ^ 2, k ^ 1, k ^ 3) if c[j] not in CUALQUIERA), c[k])
            for tex, dentro, fuera in CAPAS:
                d = [q in dentro for q in c]
                n = sum(d)
                if n in (0, 4) or not all(a or q in fuera for a, q in zip(d, c)):
                    continue
                x, z = X(gx), Z(gz)
                if n == 2 and d[0] != d[3]:     # recto
                    if d[0] == d[2]:            # vertical: dentro al oeste o al este
                        rectos.setdefault((tex, "v", gx, d[1]), set()).add(gz)
                    else:
                        rectos.setdefault((tex, "h", gz, d[2]), set()).add(gx)
                    continue
                esquinas = [(k, d[k] if n != 3 else False) for k in range(4)]
                if n == 3:
                    k = d.index(False)          # esquina de fuera: la pieza la trae abajo a la derecha
                    mx, mz, t0 = k % 2 == 0, k < 2, 0
                elif n == 1:
                    k = d.index(True)           # esquina de dentro: la trae arriba a la izquierda
                    mx, mz, t0 = k % 2 == 1, k >= 2, 16
                else:
                    continue                    # dos en diagonal
                _cuadro(lz, tex, x - 8, z - 8, x + 8, z + 8,
                        lambda a, b, x=x, z=z, mx=mx, mz=mz, t0=t0: (16 + _dentro(x - a if mx else a - x),
                                                                     t0 + _dentro(z - b if mz else b - z)), y)
    for (tex, eje, fijo, hacia), pos in rectos.items():
        for p, n in _tramos(pos):
            if eje == "v":
                x, z0 = X(fijo), Z(p) - 8
                _cuadro(lz, tex, x - 8, z0, x + 8, z0 + 16 * n,
                        lambda a, b, x=x, z0=z0, p=p: (_dentro(a - x if hacia else x - a), b - z0 + 16 * (p % 2)), y)
            else:
                z, x0 = Z(fijo), X(p) - 8
                _cuadro(lz, tex, x0, z - 8, x0 + 16 * n, z + 8,
                        lambda a, b, z=z, x0=x0, p=p: (_dentro(b - z if hacia else z - b), a - x0 + 16 * (p % 2)), y)

    # ---- orillas y bordillos: una tira por canto, cortada en inglete en las esquinas
    def cantos(es_tierra, es_fuera, tiras):
        """tiras: [(textura, p0, p1, u0, u1, atravesada, altura)]; p crece hacia fuera."""
        largos = {}
        for gz in range(oz, oz + 32):
            for gx in range(ox, ox + 32):
                if not es_tierra(casilla(gx, gz)):
                    continue
                # (hacia fuera, a lo largo)
                for dx, dz, ax, az in ((0, 1, 1, 0), (0, -1, 1, 0), (1, 0, 0, 1), (-1, 0, 0, 1)):
                    if not es_fuera(casilla(gx + dx, gz + dz)):
                        continue
                    k = []
                    for s in (-1, 1):           # los dos extremos
                        lado, diag = casilla(gx + s * ax, gz + s * az), casilla(gx + s * ax + dx, gz + s * az + dz)
                        k.append(1 if es_fuera(lado) and es_fuera(diag) else -1 if not es_fuera(diag) and diag not in CUALQUIERA
                                 and not es_fuera(lado) else 0)
                    largos.setdefault((dx, dz, gz if ax else gx), []).append((gx if ax else gz, k[0], k[1]))
        for (dx, dz, fijo), lista in largos.items():
            lista.sort()
            grupos = []
            for p, k0, k1 in lista:
                g = grupos[-1] if grupos else None
                if g and g[0] + g[1] == p and g[3] == 0 and k0 == 0 and g[1] < 3:
                    g[1] += 1
                    g[3] = k1
                else:
                    grupos.append([p, 1, k0, k1])
            for p, n, k0, k1 in grupos:
                ho = dz != 0
                canto = (Z(fijo) + (16 if dz > 0 else 0)) if ho else (X(fijo) + (16 if dx > 0 else 0))
                a0 = X(p) if ho else Z(p)
                a1, s = a0 + 16 * n, dz or dx
                for tex, p0, p1, u0, u1, cruza, yy in tiras:
                    puntos = []
                    for q, u in ((p0, u0), (p1, u1)):
                        for e, kk, sig in ((a0, k0, -1), (a1, k1, 1)):
                            a = e + sig * kk * q
                            uv = (a - a0, u) if cruza else (u, a - a0)
                            puntos.append((((a, yy, canto + s * q) if ho else (canto + s * q, yy, a)),
                                           (uv[0] + 32, uv[1]) if cruza else (uv[0], uv[1] + 32)))
                    v = [puntos[0], puntos[2], puntos[3], puntos[1]]
                    if (s > 0) != ho:           # que mire hacia arriba
                        v.reverse()
                    lz.cara(tex, v)

    if orilla:
        for tierra, tiras in ORILLAS:
            cantos(lambda c, t=tierra: c in t, lambda c: c in MAR,
                   [(tex, p, p + 16, _M, 16 - _M, cruza, y + 0.15 * i) for i, (tex, p, cruza) in enumerate(tiras)])
    cantos(lambda c: c in PLAZA, lambda c: c in HIERBA + "ans", [("fieldkk01_r", 0, 9, 14, 5, False, y + 0.1)])

    # ---- matojos, piedrecitas y plantas de playa: calcos del juego repartidos
    for tz in range(32):
        for tx in range(32):
            gx, gz = ox + tx, oz + tz
            c, r = casilla(gx, gz), azar(gx, gz)
            limpio = lambda: all(casilla(gx + a, gz + b) == c for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            if c in "." and r < 0.16:
                lz.suelo("grass01_a", tx, tz, y=y, tam=16)
            elif c == ":" and r < 0.10 and limpio():
                lz.suelo("road01_sub", tx, tz, y=y, tam=16)
            elif c == "a" and r < 0.05 and limpio():
                lz.suelo("beach_sub", tx, tz, y=y, tam=16)
