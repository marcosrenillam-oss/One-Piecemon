"""Escritor de mapas para HeartGold: diccionarios NNS, listas de dibujo de la GPU de DS,
modelos NSBMD formados por caras con textura, BDHC plano y NARC."""
import struct

u16 = lambda d, o: struct.unpack_from("<H", d, o)[0]
u32 = lambda d, o: struct.unpack_from("<I", d, o)[0]


# ------------------------------------------------------------------- NARC
def narc_leer(d):
    assert d[:4] == b"NARC"
    off = u16(d, 12)
    n = u16(d, off + 8)
    ents = [struct.unpack_from("<II", d, off + 12 + 8 * i) for i in range(n)]
    o = off + u32(d, off + 4)
    fnt = d[o:o + u32(d, o + 4)]
    base = o + len(fnt) + 8
    return [d[base + a:base + b] for a, b in ents], fnt


def narc_escribir(miembros, fnt):
    datos, ents = bytearray(), []
    for m in miembros:
        a = len(datos)
        datos += m
        ents.append((a, len(datos)))
        datos += b"\xff" * (-len(datos) % 4)
    fatb = struct.pack("<4sIHH", b"BTAF", 12 + 8 * len(ents), len(ents), 0)
    fatb += b"".join(struct.pack("<II", *e) for e in ents)
    fimg = struct.pack("<4sI", b"GMIF", 8 + len(datos)) + bytes(datos)
    cuerpo = fatb + fnt + fimg
    return struct.pack("<4sHHIHH", b"NARC", 0xFFFE, 0x0100, 16 + len(cuerpo), 16, 3) + cuerpo


# ------------------------------------------------------- diccionario NNS
def _bit(nombre, i):
    return (nombre[i >> 3] >> (i & 7)) & 1


def _patricia(nombres):
    """Árbol patricia que usa NNS_G3dGetResDataByName: nodos [bit, izq, der, índice]."""
    nodos = [[127, 0, 0, 0]]
    for idx, nom in enumerate(nombres):
        # busca el nodo más parecido
        p, x = 0, nodos[0][1]
        while nodos[p][0] > nodos[x][0]:
            p, x = x, nodos[x][2] if _bit(nom, nodos[x][0]) else nodos[x][1]
        otro = nombres[nodos[x][3]] if x else bytes(16)
        d = 127
        while d > 0 and _bit(nom, d) == _bit(otro, d):
            d -= 1
        p, x, lado = 0, nodos[0][1], 1
        while nodos[p][0] > nodos[x][0] and nodos[x][0] > d:
            lado = 2 if _bit(nom, nodos[x][0]) else 1
            p, x = x, nodos[x][lado]
        nuevo = len(nodos)
        nodos.append([d, x if _bit(nom, d) else nuevo, nuevo if _bit(nom, d) else x, idx])
        nodos[p][lado] = nuevo
    return nodos


def diccionario(entradas):
    """entradas: [(nombre str, bytes de dato de tamaño fijo)]"""
    n = len(entradas)
    elem = len(entradas[0][1])
    nombres = [e[0].encode().ljust(16, b"\0")[:16] for e in entradas]
    arbol = b"".join(struct.pack("<4B", *nodo) for nodo in _patricia(nombres))
    datos = struct.pack("<HH", elem, 4 + elem * n) + b"".join(e[1] for e in entradas)
    ref = 8 + len(arbol)
    total = ref + len(datos) + 16 * n
    return struct.pack("<BBHHH", 0, n, total, 8, ref) + arbol + datos + b"".join(nombres)


# ------------------------------------------------- lista de dibujo (GPU DS)
_NORMAL_ARRIBA = 0x1FF << 10


def lista_dibujo(caras):
    """caras: [[((x,y,z) en unidades de mundo, (s,t) en téxeles) x4], ...]
    La normal se manda una vez y los vértices a la misma altura usan VTX_XZ (la mitad de bytes):
    el juego solo reserva unos 60 KB para el modelo de cada trozo de mapa."""
    cmds = [(0x40, [1]), (0x21, [_NORMAL_ARRIBA])]
    ultima_y = None
    for cara in caras:
        for (x, y, z), (s, t) in cara:
            cmds.append((0x22, [(int(round(s * 16)) & 0xFFFF) | ((int(round(t * 16)) & 0xFFFF) << 16)]))
            vx, vy, vz = (int(round(v / 64 * 4096)) & 0xFFFF for v in (x, y, z))
            if vy == ultima_y:
                cmds.append((0x26, [vx | (vz << 16)]))
            else:
                cmds.append((0x23, [vx | (vy << 16), vz]))
                ultima_y = vy
    cmds.append((0x41, []))
    out = bytearray()
    for i in range(0, len(cmds), 4):
        grupo = cmds[i:i + 4]
        out += bytes([c for c, _ in grupo] + [0] * (4 - len(grupo)))
        for _, ps in grupo:
            for p in ps:
                out += struct.pack("<I", p)
    return bytes(out)


# ------------------------------------------------------------------ NSBMD
def modelo(nombre, grupos, info_base, nodos):
    """grupos: [dict(mat, tex, plt, bloque, caras)]. info_base/nodos: cabecera copiada de un mapa."""
    # reparte en trozos para no pasar el tamaño de una lista de dibujo
    piezas = []
    for i, g in enumerate(grupos):
        for k in range(0, len(g["caras"]), 400):
            piezas.append((i, g["caras"][k:k + 400]))
    n_m, n_s = len(grupos), len(piezas)

    sbc = bytearray([0x26, 0, 0, 0, 0, 0x02, 0, 1, 0x0B])
    for s, (m, _) in enumerate(piezas):
        sbc += bytes([0x04, m, 0x05, s])
    sbc += bytes([0x2B, 0x01])
    sbc += b"\0" * (-len(sbc) % 4)

    # materiales
    bloques = []
    for g in grupos:
        b = bytearray(g["bloque"])
        struct.pack_into("<I", b, 12, u32(b, 12) | 0xC0)     # las dos caras
        bloques.append(bytes(b))
    mat_dic_len = len(diccionario([(g["mat"], bytes(4)) for g in grupos]))
    tex_nombres = sorted({g["tex"] for g in grupos})
    plt_nombres = sorted({g["plt"] for g in grupos})
    tex_len = len(diccionario([(t, bytes(4)) for t in tex_nombres]))
    plt_len = len(diccionario([(t, bytes(4)) for t in plt_nombres]))
    off_tex = 4 + mat_dic_len
    off_plt = off_tex + tex_len
    listas = bytearray()
    base_listas = off_plt + plt_len

    def asigna(nombres, clave):
        ents = []
        for t in nombres:
            ids = [i for i, g in enumerate(grupos) if g[clave] == t]
            ents.append((t, struct.pack("<HBB", base_listas + len(listas), len(ids), 0)))
            listas.extend(ids)
        return diccionario(ents)

    tex_dic = asigna(tex_nombres, "tex")
    plt_dic = asigna(plt_nombres, "plt")
    listas += b"\0" * (-(base_listas + len(listas)) % 4)
    pos = base_listas + len(listas)
    offs = []
    for b in bloques:
        offs.append(pos)
        pos += len(b)
    mat_dic = diccionario([(g["mat"], struct.pack("<I", o)) for g, o in zip(grupos, offs)])
    seccion_mat = struct.pack("<HH", off_tex, off_plt) + mat_dic + tex_dic + plt_dic + bytes(listas) + b"".join(bloques)

    # formas
    dls = [lista_dibujo(c) for _, c in piezas]
    shp_dic_len = len(diccionario([("polygon%d" % i, bytes(4)) for i in range(n_s)]))
    cab, cuerpo, offs = bytearray(), bytearray(), []
    ini_dl = shp_dic_len + 16 * n_s
    for i, dl in enumerate(dls):
        pos_cab = shp_dic_len + 16 * i
        offs.append(pos_cab)
        cab += struct.pack("<HHIII", 0, 16, 5, ini_dl + len(cuerpo) - pos_cab, len(dl))
        cuerpo += dl
    shp_dic = diccionario([("polygon%d" % i, struct.pack("<I", o)) for i, o in enumerate(offs)])
    seccion_shp = shp_dic + bytes(cab) + bytes(cuerpo)

    info = bytearray(info_base)
    info[4], info[5] = n_m, n_s
    todas = [c for g in grupos for c in g["caras"]]
    struct.pack_into("<HHHH", info, 16, min(65535, 4 * len(todas)), min(65535, len(todas)), 0,
                     min(65535, len(todas)))
    cab_len = 20 + len(info) + len(nodos)
    o_sbc = cab_len
    o_mat = o_sbc + len(sbc)
    o_shp = o_mat + len(seccion_mat)
    total = o_shp + len(seccion_shp)
    mdl = struct.pack("<5I", total, o_sbc, o_mat, o_shp, total) + bytes(info) + nodos + bytes(sbc) + seccion_mat + seccion_shp

    dic_len = len(diccionario([(nombre, bytes(4))]))
    mdl0_dic = diccionario([(nombre, struct.pack("<I", 8 + dic_len))])
    mdl0 = b"MDL0" + struct.pack("<I", 8 + dic_len + len(mdl)) + mdl0_dic + mdl
    return struct.pack("<4sHHIHHI", b"BMD0", 0xFEFF, 2, 20 + len(mdl0), 16, 1, 20) + mdl0


# ------------------------------------------------------------------- BDHC
def bdhc_plano(altura):
    """Suelo plano de 32x32 casillas a la altura dada."""
    f = lambda v: int(round(v * 4096))
    out = b"BDHC" + struct.pack("<6H", 2, 1, 1, 1, 1, 1)
    out += struct.pack("<2i", f(-256), f(-256)) + struct.pack("<2i", f(256), f(256))
    out += struct.pack("<3i", 0, f(1), 0)
    out += struct.pack("<i", f(-altura))
    out += struct.pack("<4H", 0, 1, 0, 0)
    out += struct.pack("<iHH", f(256), 1, 0)
    out += struct.pack("<H", 0)
    return out


# -------------------------------------------------------------- land data
def land_data(permisos, edificios, nsbmd_bytes, bdhc):
    perm = struct.pack("<1024H", *permisos)
    bld = b"".join(struct.pack("<I9i2I", mid, int(x * 4096), int(y * 4096), int(z * 4096), 0, 0, 0,
                               *[int((e[0] if e else 1) * 4096)] * 3, 0, 0) for mid, x, y, z, *e in edificios)
    cab = struct.pack("<4I", len(perm), len(bld), len(nsbmd_bytes), len(bdhc))
    return cab + struct.pack("<HH", 0x1234, 0) + perm + bld + nsbmd_bytes + bdhc


# ------------------------------------------------------------- texturas (BTX)
_BPP = {1: 8, 2: 2, 3: 4, 4: 8, 6: 8, 7: 16}
_COLORES = {1: 32, 2: 4, 3: 16, 4: 256, 6: 8}


def _entradas(d, o):
    n = d[o + 1]
    ref = o + u16(d, o + 6)
    elem, nom = u16(d, ref), ref + u16(d, ref + 2)
    return [(d[nom + 16 * i:nom + 16 * i + 16].rstrip(b"\0").decode("latin1"),
             d[ref + 4 + elem * i:ref + 4 + elem * (i + 1)]) for i in range(n)]


def texturas(d, o):
    """Lee un bloque TEX0 que empieza en o: ({nombre: (parámetro, extra, datos)}, {nombre: (bandera, datos)})"""
    tdic, tdat = o + u16(d, o + 14), o + u32(d, o + 20)
    pdic, pdat = o + u16(d, o + 52), o + u32(d, o + 56)
    ptam = u32(d, o + 48) << 3
    tex = {}
    for n, e in _entradas(d, tdic):
        param, extra = struct.unpack_from("<II", e, 0)
        fmt = (param >> 26) & 7
        assert fmt in _BPP and fmt != 7, "formato de textura no contemplado: %d (%s)" % (fmt, n)
        tam = (8 << ((param >> 20) & 7)) * (8 << ((param >> 23) & 7)) * _BPP[fmt] // 8
        ini = tdat + ((param & 0xFFFF) << 3)
        tex[n] = (param, extra, d[ini:ini + tam])
    ents = [(n, u16(e, 0) << 3, u16(e, 2)) for n, e in _entradas(d, pdic)]
    cortes = sorted({off for _, off, _ in ents} | {ptam})
    plt = {}
    for n, off, bandera in ents:
        fin = next((c for c in cortes if c > off), off + 32)
        plt[n] = (bandera, d[pdat + off:pdat + min(fin, off + 512)])
    return tex, plt


def btx_escribir(tex, plt, primeras=(), palabras=()):
    """'primeras' (texturas) y 'palabras' (paletas) van delante, en ese orden: así quedan siempre en el
    mismo sitio de la memoria de vídeo."""
    datos, t_ents = bytearray(), []
    for n in sorted(tex, key=lambda n: (primeras.index(n) if n in primeras else 999, n)):
        param, extra, px = tex[n]
        t_ents.append((n, struct.pack("<II", (param & ~0xFFFF) | (len(datos) >> 3), extra)))
        datos += px
        datos += b"\0" * (-len(datos) % 8)
    pals, p_ents, vistos = bytearray(), [], {}
    for n in sorted(plt, key=lambda n: (palabras.index(n) if n in palabras else 999, n)):
        bandera, col = plt[n]
        if col not in vistos:
            pals += b"\0" * (-len(pals) % 16)
            vistos[col] = len(pals)
            pals += col
        p_ents.append((n, struct.pack("<HH", vistos[col] >> 3, bandera)))
    pals += b"\0" * (-len(pals) % 8)
    tdic, pdic = diccionario(t_ents), diccionario(p_ents)
    o_tdic = 60
    o_pdic = o_tdic + len(tdic)
    o_tdat = o_pdic + len(pdic)
    o_tdat += -o_tdat % 8
    o_pdat = o_tdat + len(datos)
    total = o_pdat + len(pals)
    cab = b"TEX0" + struct.pack("<I", total)
    cab += struct.pack("<IHHHHI", 0, len(datos) >> 3, o_tdic, 0, 0, o_tdat)
    cab += struct.pack("<IHHHHII", 0, 0, o_tdic, 0, 0, o_pdat, o_pdat)
    cab += struct.pack("<IHHHHI", 0, len(pals) >> 3, 0, o_pdic, 0, o_pdat)
    assert len(cab) == 60
    cuerpo = cab + tdic + pdic
    cuerpo += b"\0" * (o_tdat - len(cuerpo)) + bytes(datos) + bytes(pals)
    return struct.pack("<4sHHIHHI", b"BTX0", 0xFEFF, 1, 20 + len(cuerpo), 16, 1, 20) + cuerpo
