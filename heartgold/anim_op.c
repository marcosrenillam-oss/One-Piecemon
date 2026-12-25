
// ---- One-Piecemon: animaciones propias de cada técnica ----
// efectos.py añade este código al final de battle_hp_bar.c (overlay de combate), junto con las
// tablas sFx (dibujos), sCell/sAnim y sMov (qué dibujo y qué movimiento usa cada técnica).
#include "constants/sndseq.h"

#include "battle/battle_message_structs.h"

#include "pokepic.h"
#include "sprite_system.h"
#include "sys_task_api.h"
#include "unk_02005D10.h"

#define OP_RES      61000
#define OP_SPR_FX   8
#define OP_SPR_ESTR 3
#define OP_SPR_BRZ  10
#define OP_SPR      (OP_SPR_FX + OP_SPR_ESTR + OP_SPR_BRZ)
#define OP_FX       0
#define OP_ESTR     1
#define OP_BRZ      2
#define OP_ROT      (-4843) // unos 27 grados: la recta que une a los dos luchadores

typedef struct OpAnim {
    SpriteSystem *sys;
    SpriteManager *mgr;
    PaletteData *pltt;
    Pokepic *a;
    Pokepic *d;
    SysTask *task;
    const OpMov *m;
    ManagedSprite *spr[OP_SPR];
    u8 visto[OP_SPR];
    u8 cargado[3];
    u8 cuadros;
    u8 enemigo;
    u8 activo;
    s16 t, dur;
    s16 ax, ay, dx, dy; // centros de los dos
    s16 a0x, a0y, a0w, a0h, d0x, d0y;
    s16 mira; // +1 si ataca nuestro bando, -1 si ataca el rival
} OpAnim;

static OpAnim sOp;

static int OpL(int a, int b, int k, int n) {
    if (k <= 0) {
        return a;
    }
    if (k >= n) {
        return b;
    }
    return a + (b - a) * k / n;
}

static int OpSin(int grados, int radio) {
    grados %= 360;
    if (grados < 0) {
        grados += 360;
    }
    return (GF_SinDeg(grados) * radio) >> FX32_SHIFT;
}

static int OpCos(int grados, int radio) {
    return OpSin(grados + 90, radio);
}

// pone un sprite este fotograma: sx, sy en tanto por ciento; rot en unidades del motor
static void OpPon(int i, int x, int y, int cuadro, int sx, int sy, int rot, BOOL espejo) {
    ManagedSprite *s = sOp.spr[i];
    if (s == NULL) {
        return;
    }
    ManagedSprite_SetPositionXY(s, x, y);
    if (i < OP_SPR_FX && sOp.cuadros > 1) {
        ManagedSprite_SetAnim(s, cuadro % sOp.cuadros);
    }
    ManagedSprite_SetAffineScale(s, (espejo ? -sx : sx) / 100.0f, sy / 100.0f);
    ManagedSprite_SetAffineZRotation(s, (u16)rot);
    sOp.visto[i] = TRUE;
}

// el efecto de la técnica, mirando hacia donde ataca
static void OpFxS(int i, int x, int y, int cuadro, int escala, int rot) {
    OpPon(i, x, y, cuadro, escala, escala, rot, sOp.mira < 0);
}

static void OpEstrella(int i, int x, int y, int escala) {
    OpPon(OP_SPR_FX + i, x, y, 0, escala, escala, 0, FALSE);
}

// el brazo de goma: tramos desde (x0, y0) hasta (x1, y1)
static void OpBrazo(int desde, int cuantos, int x0, int y0, int x1, int y1) {
    int k;
    int largo = x1 - x0;
    int n;
    if (largo < 0) {
        largo = -largo;
    }
    n = largo / 24 + 1;
    if (n > cuantos) {
        n = cuantos;
    }
    for (k = 0; k < n; k++) {
        OpPon(OP_SPR_FX + OP_SPR_ESTR + desde + k, x0 + (x1 - x0) * (2 * k + 1) / (2 * n),
            y0 + (y1 - y0) * (2 * k + 1) / (2 * n), 0, 100, 100, OP_ROT, FALSE);
    }
}

static void OpAtacante(int x, int y) {
    Pokepic_SetAttr(sOp.a, POKEPIC_XOFFSET, sOp.a0x + x);
    Pokepic_SetAttr(sOp.a, POKEPIC_YOFFSET, sOp.a0y + y);
}

static void OpRival(int x, int y) {
    Pokepic_SetAttr(sOp.d, POKEPIC_XOFFSET, sOp.d0x + x);
    Pokepic_SetAttr(sOp.d, POKEPIC_YOFFSET, sOp.d0y + y);
}

static void OpTemblor(int t, int desde, int hasta, int fuerza) {
    if (t >= desde && t < hasta) {
        OpRival((t & 2) ? fuerza : -fuerza, 0);
    } else if (t == hasta) {
        OpRival(0, 0);
    }
}

static void OpDestello(Pokepic *pic, int color) {
    Pokepic_StartPaletteFade(pic, 10, 0, 0, color);
}

// golpe: sacudida, fogonazo blanco y estrella de impacto
static void OpImpacto(int t, int cuando, int x, int y) {
    if (t == cuando) {
        OpDestello(sOp.d, 0x7FFF);
        PlaySE(SEQ_SE_DP_W004);
    }
    if (t >= cuando && t < cuando + 8) {
        OpEstrella(0, x, y, 60 + (t - cuando) * 14);
    }
    OpTemblor(t, cuando, cuando + 10, 4);
}

static void OpDibuja(void) {
    int t = sOp.t;
    int ax = sOp.ax, ay = sOp.ay, dx = sOp.dx, dy = sOp.dy, mira = sOp.mira;
    int fx = ax + mira * 26, fy = ay - mira * 13; // delante del que ataca
    int cuadro = (t / 4) % (sOp.cuadros ? sOp.cuadros : 1);
    int k, u, x, y, v;

    switch (sOp.m->patron) {
    case 'g': // golpe cuerpo a cuerpo: el efecto va hasta el rival
        if (t < 8) {
            OpAtacante(mira * t * 2, -mira * t);
        } else if (t < 16) {
            OpAtacante(mira * (16 - t) * 2, -mira * (16 - t));
        }
        if (t >= 4 && t < 13) {
            OpFxS(0, OpL(fx, dx - mira * 10, t - 4, 8), OpL(fy, dy + mira * 4, t - 4, 8), 0, 100, 0);
        } else if (t >= 13 && t < 26) {
            OpFxS(0, dx - mira * 8, dy + mira * 3, sOp.cuadros - 1, 112 + ((t & 4) ? 8 : 0), 0);
        }
        OpImpacto(t, 12, dx, dy);
        break;

    case 't': // tajo sobre el rival
        if (t < 6) {
            OpAtacante(mira * t * 2, -mira * t);
        } else if (t < 12) {
            OpAtacante(mira * (12 - t) * 2, -mira * (12 - t));
        }
        if (t == 6) {
            PlaySE(SEQ_SE_DP_W015);
        }
        if (t >= 6 && t < 26) {
            OpFxS(0, dx, dy, (t - 6) / 3 < sOp.cuadros ? (t - 6) / 3 : sOp.cuadros - 1, t < 11 ? 190 - (t - 6) * 14 : 120, 0);
        }
        OpImpacto(t, 10, dx, dy);
        break;

    case 'x': // tres tajos cruzados
        for (k = 0; k < 3; k++) {
            u = t - 4 - k * 8;
            if (u == 0) {
                PlaySE(SEQ_SE_DP_W015);
                OpDestello(sOp.d, 0x7FFF);
            }
            if (u >= 0 && u < 10) {
                OpPon(k, dx + (k - 1) * 10, dy + (k == 1 ? 8 : -6), u / 3, u < 3 ? 150 : 110, u < 3 ? 150 : 110,
                    k == 1 ? 0 : (k == 0 ? 3000 : -3000), (k == 1) != (mira < 0));
                OpEstrella(k, dx + (k - 1) * 14, dy + (k - 1) * 6, 45 + u * 6);
            }
        }
        OpTemblor(t, 4, 30, 3);
        break;

    case 'b': // brazo de goma: sale, pega y vuelve
    case 'B': // los dos brazos a la vez
        u = t < 10 ? t : (t < 20 ? 10 : 30 - t);
        v = sOp.m->patron == 'B' ? 2 : 1;
        if (t == 0) {
            PlaySE(SEQ_SE_DP_W029);
        }
        if (t < 6) {
            OpAtacante(-mira * t, mira * t / 2);
        } else if (t < 12) {
            OpAtacante(mira * (t - 6) * 2, -mira * (t - 6));
        } else if (t == 30) {
            OpAtacante(0, 0);
        }
        if (t < 30) {
            for (k = 0; k < v; k++) {
                int sep = v == 2 ? (k == 0 ? -13 : 13) : 0;
                x = OpL(fx, dx - mira * 8, u, 10);
                y = OpL(fy, dy + mira * 4, u, 10) + sep;
                OpBrazo(k * (OP_SPR_BRZ / v), OP_SPR_BRZ / v, fx - mira * 8, fy + mira * 4 + sep / 2, x - mira * 16, y + mira * 8);
                OpFxS(k, x, y, (t >= 10 && t < 22) ? sOp.cuadros - 1 : cuadro % (sOp.cuadros > 1 ? sOp.cuadros - 1 : 1),
                    (t >= 10 && t < 14) ? 125 : 100, OP_ROT);
            }
        }
        OpImpacto(t, 10, dx, dy);
        break;

    case 'M': // lluvia de puños de goma
    case 'm': // ráfaga de golpes
        for (k = 0; k < 6; k++) {
            u = t - k * 4;
            x = dx + ((k * 29) % 31) - 15 - mira * 6;
            y = dy + ((k * 17) % 33) - 16;
            if (u >= 0 && u < 10) {
                OpFxS(k, OpL(fx + ((k * 13) % 17) - 8, x, u, 6), OpL(fy + ((k * 23) % 25) - 12, y, u, 6),
                    u >= 6 ? sOp.cuadros - 1 : 0, 90, OP_ROT);
                if (sOp.m->patron == 'M' && u < 8) {
                    OpBrazo(k < 2 ? 0 : (k < 4 ? 3 : 6), 3, fx, fy, OpL(fx, x, u, 6) - mira * 20, OpL(fy, y, u, 6) + mira * 10);
                }
            }
            if (u == 6) {
                PlaySE(SEQ_SE_DP_W003);
                OpDestello(sOp.d, 0x7FFF);
            }
            if (u >= 6 && u < 11) {
                OpEstrella(k % 3, x + mira * 8, y, 45 + (u - 6) * 8);
            }
        }
        OpTemblor(t, 6, 32, 3);
        if (t < 28) {
            OpAtacante((t & 4) ? mira * 6 : mira * 2, 0);
        } else if (t == 28) {
            OpAtacante(0, 0);
        }
        break;

    case 'p': // disparo recto
        if (t == 4) {
            PlaySE(SEQ_SE_DP_W055);
        }
        if (t < 4) {
            OpAtacante(-mira * t * 2, mira * t);
        } else if (t < 10) {
            OpAtacante(-mira * (10 - t), mira * (10 - t) / 2);
        }
        if (t >= 4 && t < 18) {
            OpFxS(0, OpL(fx, dx, t - 4, 14), OpL(fy, dy, t - 4, 14), cuadro, 80 + (t - 4) * 3, OP_ROT);
        } else if (t >= 18 && t < 28) {
            OpFxS(0, dx, dy, cuadro, 122 + (t - 18) * 3, OP_ROT);
        }
        OpImpacto(t, 18, dx, dy);
        break;

    case 'a': // lanzamiento en arco que explota
        if (t == 2) {
            PlaySE(SEQ_SE_DP_W055);
        }
        if (t < 6) {
            OpAtacante(-mira * t, -(t * 2));
        } else if (t < 12) {
            OpAtacante(-mira * (12 - t), -((12 - t) * 2));
        }
        if (t < 22) {
            OpFxS(0, OpL(fx, dx, t, 22), OpL(fy, dy, t, 22) - OpSin(t * 180 / 22, 56), cuadro, 90, t * 2600 * mira);
        }
        if (t == 22) {
            PlaySE(SEQ_SE_DP_W153);
            OpDestello(sOp.d, 0x001F);
        }
        if (t >= 22 && t < 36) {
            OpFxS(0, dx, dy, cuadro, 110 + (t - 22) * 8, 0);
            OpEstrella(0, dx - 14, dy - 8, 70 + (t - 22) * 9);
            if (t >= 26) {
                OpEstrella(1, dx + 18, dy + 8, 50 + (t - 26) * 10);
            }
        }
        OpTemblor(t, 22, 34, 5);
        break;

    case 'e': // embestida: el que ataca se lanza y el efecto le sigue
        x = (dx - ax) * 3 / 5;
        y = (dy - ay) * 3 / 5;
        if (t < 6) {
            OpAtacante(-mira * t * 2, mira * t);
        } else if (t < 14) {
            OpAtacante(OpL(-mira * 12, x, t - 6, 8), OpL(mira * 6, y, t - 6, 8));
        } else if (t < 28) {
            OpAtacante(OpL(x, 0, t - 18, 10), OpL(y, 0, t - 18, 10));
        }
        if (t == 6) {
            PlaySE(SEQ_SE_DP_W029);
        }
        if (t >= 6 && t < 15) {
            OpFxS(0, OpL(fx, dx, t - 6, 8), OpL(fy, dy, t - 6, 8), cuadro, 110, OP_ROT);
            if (t >= 9) {
                OpFxS(1, OpL(fx, dx, t - 9, 8), OpL(fy, dy, t - 9, 8), cuadro, 85, OP_ROT);
            }
        } else if (t >= 15 && t < 26) {
            OpFxS(0, dx, dy, sOp.cuadros - 1, 125 + ((t & 4) ? 8 : 0), 0);
        }
        OpImpacto(t, 14, dx, dy);
        break;

    case 'c': // cae desde arriba
        if (t == 2) {
            PlaySE(SEQ_SE_DP_W029);
        }
        if (t < 8) {
            OpAtacante(0, -OpSin(t * 180 / 8, 14));
        }
        if (t >= 2 && t < 16) {
            OpFxS(0, dx - mira * (16 - t), dy - 70 + (t - 2) * (t - 2) * 70 / 196, cuadro, 130, 0);
        } else if (t >= 16 && t < 30) {
            OpFxS(0, dx, dy + 6, sOp.cuadros - 1, 130 + (t - 16) * 2, 0);
        }
        OpImpacto(t, 16, dx, dy + 14);
        if (t >= 16 && t < 26) {
            OpRival((t & 2) ? 4 : -4, (t & 2) ? 4 : 0);
        } else if (t == 26) {
            OpRival(0, 0);
        }
        break;

    case 'z': // salta por los aires y cae sobre el rival
        if (t < 10) {
            OpAtacante(mira * t * 2, -t * 14);
        } else if (t < 24) {
            OpAtacante(mira * 20, -200);
        } else if (t < 34) {
            OpAtacante(mira * (34 - t) * 2, -(34 - t) * 14);
        }
        if (t == 2 || t == 14) {
            PlaySE(SEQ_SE_DP_W029);
        }
        if (t >= 12 && t < 22) {
            OpFxS(0, dx - mira * (22 - t) * 4, dy - (22 - t) * 9, cuadro, 140, mira * 9000);
        } else if (t >= 22 && t < 36) {
            OpFxS(0, dx, dy + 4, sOp.cuadros - 1, 140, 0);
        }
        OpImpacto(t, 22, dx, dy + 8);
        break;

    case 'u': // aura que sube alrededor (mejoras)
        if (t == 0) {
            PlaySE(SEQ_SE_DP_W014);
            OpDestello(sOp.a, 0x7FFF);
        }
        if (t == 20) {
            OpDestello(sOp.a, 0x03FF);
        }
        if (t < 36) {
            for (k = 0; k < 4; k++) {
                u = (t + k * 7) % 28;
                OpFxS(k, ax + OpSin(k * 90 + t * 9, 30), ay + 30 - u * 2, cuadro + k, 80 - u, 0);
            }
            OpAtacante((t & 4) ? 1 : -1, 0);
        } else if (t == 36) {
            OpAtacante(0, 0);
        }
        break;

    case 's': // escudo o guardia delante
        if (t == 2) {
            PlaySE(SEQ_SE_DP_W036);
        }
        if (t >= 2 && t < 36) {
            v = t < 10 ? 40 + (t - 2) * 12 : 130 + OpSin(t * 24, 14);
            OpFxS(0, ax + mira * 20, ay - mira * 10, cuadro, v, 0);
        }
        if (t == 12 || t == 24) {
            OpDestello(sOp.a, 0x7FE0);
        }
        break;

    case 'v': // nube propia: se envuelve en ella
        if (t == 0) {
            PlaySE(SEQ_SE_DP_W016);
        }
        for (k = 0; k < 6; k++) {
            u = t - k * 3;
            if (u >= 0 && u < 24) {
                OpFxS(k, ax + OpSin(k * 61, 30) + (k & 1 ? u : -u) / 2, ay + OpCos(k * 97, 22) - u / 3, cuadro + k,
                    70 + u * 3, 0);
            }
        }
        if (t == 12) {
            OpDestello(sOp.a, 0x7FFF);
        }
        break;

    case 'n': // nube que va hasta el rival y lo envuelve
        if (t == 0) {
            PlaySE(SEQ_SE_DP_W016);
        }
        for (k = 0; k < 6; k++) {
            u = t - k * 4;
            if (u >= 0 && u < 26) {
                x = dx + OpSin(k * 67, 24);
                y = dy + OpCos(k * 113, 18);
                OpFxS(k, OpL(fx, x, u, 14), OpL(fy, y, u, 14), cuadro + k, u < 14 ? 60 + u * 4 : 116 + (u - 14) * 3, 0);
            }
        }
        if (t == 20) {
            OpDestello(sOp.d, 0x6318);
        }
        OpTemblor(t, 22, 36, 2);
        break;

    case 'd': // gesto sobre el rival (intimidar, engañar)
        if (t < 16) {
            OpAtacante(0, -OpSin(t * 45, 6) * ((t < 8) ? 1 : -1));
        } else if (t == 16) {
            OpAtacante(0, 0);
        }
        if (t == 6) {
            PlaySE(SEQ_SE_DP_W043);
            OpDestello(sOp.d, 0x0000);
        }
        if (t >= 4 && t < 32) {
            OpFxS(0, dx, dy - 30 - OpSin(t * 26, 6), cuadro, t < 10 ? 50 + (t - 4) * 14 : 130, 0);
        }
        OpTemblor(t, 16, 28, 2);
        break;

    case 'G': // golpe gigante: crece cargando y arrolla al rival
        if (t == 0) {
            PlaySE(SEQ_SE_DP_W025);
        }
        if (t < 14) {
            OpAtacante((t & 2) ? 2 : -2, 0);
            OpFxS(0, fx - mira * 14, fy + mira * 7, 0, 60 + t * 9, OP_ROT);
        } else if (t < 22) {
            OpAtacante(mira * 10, -mira * 5);
            x = OpL(fx - mira * 14, dx - mira * 10, t - 14, 8);
            y = OpL(fy + mira * 7, dy + mira * 5, t - 14, 8);
            OpFxS(0, x, y, 0, 190, OP_ROT);
            OpBrazo(0, OP_SPR_BRZ, fx - mira * 12, fy + mira * 6, x - mira * 26, y + mira * 13);
        } else if (t < 38) {
            OpAtacante(0, 0);
            OpFxS(0, dx - mira * 10, dy + mira * 5, sOp.cuadros - 1, 190 + ((t & 2) ? 10 : 0), OP_ROT);
            OpBrazo(0, OP_SPR_BRZ, fx - mira * 12, fy + mira * 6, dx - mira * 36, dy + mira * 18);
        }
        if (t == 22) {
            PlaySE(SEQ_SE_DP_W153);
            OpDestello(sOp.d, 0x7FFF);
        }
        if (t >= 22 && t < 32) {
            OpEstrella(0, dx, dy, 90 + (t - 22) * 12);
            OpEstrella(1, dx - 22, dy + 14, 60 + (t - 22) * 6);
        }
        OpTemblor(t, 22, 40, 6);
        break;

    case 'o': // ondas que viajan y crecen
        if (t == 0) {
            PlaySE(SEQ_SE_DP_W013);
        }
        for (k = 0; k < 5; k++) {
            u = t - k * 4;
            if (u >= 0 && u < 18) {
                OpFxS(k, OpL(fx, dx, u, 14), OpL(fy, dy, u, 14), cuadro, 50 + u * 7, OP_ROT);
            }
            if (u == 14) {
                OpDestello(sOp.d, 0x7FFF);
            }
        }
        OpTemblor(t, 14, 34, 4);
        break;

    case 'r': // torbellino alrededor del rival
        if (t == 0 || t == 16) {
            PlaySE(SEQ_SE_DP_W013);
        }
        if (t >= 2 && t < 36) {
            v = t < 24 ? 40 - t : 16;
            for (k = 0; k < 4; k++) {
                OpFxS(k, dx + OpCos(k * 90 + t * 24, v), dy + OpSin(k * 90 + t * 24, v / 2) + 10 - (t & 15), cuadro, 80,
                    (k * 0x4000 + t * 3400) * mira);
            }
        }
        if (t == 12 || t == 24) {
            OpDestello(sOp.d, 0x7FFF);
        }
        if (t >= 24 && t < 32) {
            OpEstrella(0, dx, dy, 60 + (t - 24) * 12);
        }
        OpTemblor(t, 10, 34, 3);
        break;

    case 'w': // sale girando hacia el rival y vuelve
        if (t == 2) {
            PlaySE(SEQ_SE_DP_W013);
        }
        if (t < 34) {
            u = t < 16 ? t : (t < 22 ? 16 : 38 - t);
            OpFxS(0, OpL(fx, dx, u, 16), OpL(fy, dy, u, 16), cuadro, 120, t * 5200 * mira);
        }
        OpImpacto(t, 16, dx, dy);
        break;

    case 'l': // lluvia de proyectiles sobre el rival
        for (k = 0; k < 7; k++) {
            u = t - k * 4;
            x = dx + ((k * 37) % 61) - 30;
            y = dy + ((k * 11) % 21) - 6;
            if (u >= 0 && u < 10) {
                OpFxS(k, x - mira * (10 - u) * 3, OpL(y - 80, y, u, 10), cuadro, 80, mira * 5000);
            } else if (u >= 10 && u < 15) {
                OpEstrella(k % 3, x, y, 40 + (u - 10) * 10);
            }
            if (u == 10) {
                PlaySE(SEQ_SE_DP_W004);
                OpDestello(sOp.d, 0x7FFF);
            }
        }
        OpTemblor(t, 10, 38, 3);
        break;

    case 'k': // estalla sobre el rival
        if (t == 4) {
            PlaySE(SEQ_SE_DP_W153);
        }
        if (t < 8) {
            OpAtacante(mira * t, -mira * t / 2);
        } else if (t == 8) {
            OpAtacante(0, 0);
        }
        if (t >= 4 && t < 30) {
            v = t < 14 ? 30 + (t - 4) * 16 : 175 + OpSin(t * 40, 15);
            OpFxS(0, dx, dy, (t - 4) / 5 < sOp.cuadros ? (t - 4) / 5 : sOp.cuadros - 1, v, 0);
        }
        if (t == 10 || t == 20) {
            OpDestello(sOp.d, 0x001F);
        }
        if (t >= 10 && t < 20) {
            OpEstrella(0, dx - 16, dy + 10, 50 + (t - 10) * 8);
        }
        if (t >= 16 && t < 26) {
            OpEstrella(1, dx + 18, dy - 12, 50 + (t - 16) * 8);
        }
        OpTemblor(t, 10, 30, 4);
        break;

    case 'h': // se hincha como un globo
        if (t == 2) {
            PlaySE(SEQ_SE_DP_W014);
        }
        v = t < 14 ? 256 + t * 9 : (t < 28 ? 382 + OpSin(t * 40, 10) : OpL(382, 256, t - 28, 8));
        Pokepic_SetAttr(sOp.a, POKEPIC_AFFINEW, sOp.a0w * v / 256);
        Pokepic_SetAttr(sOp.a, POKEPIC_AFFINEH, sOp.a0h * v / 256);
        if (t >= 14 && t < 30) {
            OpFxS(0, ax + mira * 22, ay - mira * 11, cuadro, 130 + OpSin(t * 36, 12), 0);
        }
        break;

    case 'F': // técnica final: carga, gran disparo y estallido
    default:
        if (t == 0) {
            PlaySE(SEQ_SE_DP_W025);
            OpDestello(sOp.a, 0x001F);
        }
        if (t == 12) {
            OpDestello(sOp.a, 0x7FFF);
        }
        if (t < 22) {
            OpAtacante((t & 2) ? 3 : -3, 0);
            for (k = 0; k < 4; k++) {
                v = 52 - t * 2 - k * 2;
                if (v > 8) {
                    OpFxS(1 + k, ax + OpCos(k * 90 + t * 14, v), ay + OpSin(k * 90 + t * 14, v), cuadro, 45, 0);
                }
            }
            OpFxS(0, fx, fy, 0, 40 + t * 6, OP_ROT);
        } else if (t < 32) {
            if (t == 22) {
                PlaySE(SEQ_SE_DP_W029);
            }
            OpAtacante(mira * 14, -mira * 7);
            x = OpL(fx, dx, t - 22, 10);
            y = OpL(fy, dy, t - 22, 10);
            OpFxS(0, x, y, 0, 190, OP_ROT);
            OpBrazo(0, OP_SPR_BRZ, fx - mira * 8, fy + mira * 4, x - mira * 28, y + mira * 14);
        } else if (t < 56) {
            if (t == 32) {
                OpAtacante(0, 0);
            }
            OpFxS(0, dx, dy, sOp.cuadros - 1, t < 46 ? 190 + ((t & 2) ? 16 : 0) : 190 - (t - 46) * 16, 0);
            if (((t - 32) % 6) == 0) {
                PlaySE(SEQ_SE_DP_W153);
                OpDestello(sOp.d, (t & 4) ? 0x7FFF : 0x001F);
            }
            for (k = 0; k < 3; k++) {
                u = (t - 32 + k * 4) % 12;
                OpEstrella(k, dx + OpSin((t / 12 + k) * 131, 30), dy + OpCos((t / 12 + k) * 79, 22), 40 + u * 12);
            }
        }
        OpTemblor(t, 32, 58, 7);
        break;
    }
}

static void OpCarga(NARC *narc, int cual, int fx) {
    const OpFx *f = &sFx[fx];
    int id = OP_RES + cual;

    SpriteSystem_LoadCharResObjFromOpenNarcWithHardwareMappingType(sOp.sys, sOp.mgr, narc, f->ncgr, FALSE, NNS_G2D_VRAM_TYPE_2DMAIN, id);
    SpriteSystem_LoadPaletteBufferFromOpenNarc(sOp.pltt, PLTTBUF_MAIN_OBJ, sOp.sys, sOp.mgr, narc, f->ncgr + 1, FALSE, 1, NNS_G2D_VRAM_TYPE_2DMAIN, id);
    SpriteSystem_LoadCellResObjFromOpenNarc(sOp.sys, sOp.mgr, narc, sCell[f->size], FALSE, id);
    SpriteSystem_LoadAnimResObjFromOpenNarc(sOp.sys, sOp.mgr, narc, sAnim[f->size], FALSE, id);
    sOp.cargado[cual] = TRUE;
}

static void OpCrea(int i, int cual, int prioridad) {
    ManagedSpriteTemplate tpl;
    int id = OP_RES + cual;
    int k;

    MI_CpuClear8(&tpl, sizeof(tpl));
    tpl.x = -64;
    tpl.y = -64;
    tpl.drawPriority = prioridad;
    tpl.vram = NNS_G2D_VRAM_TYPE_2DMAIN;
    for (k = 0; k < 4; k++) {
        tpl.resIdList[k] = id;
    }
    sOp.spr[i] = SpriteSystem_NewSprite(sOp.sys, sOp.mgr, &tpl);
    if (sOp.spr[i] != NULL) {
        ManagedSprite_SetAffineOverwriteMode(sOp.spr[i], 2);
        ManagedSprite_SetDrawFlag(sOp.spr[i], FALSE);
    }
}

static void OpAnim_Fin(void) {
    int i;

    if (!sOp.activo) {
        return;
    }
    for (i = 0; i < OP_SPR; i++) {
        if (sOp.spr[i] != NULL) {
            Sprite_DeleteAndFreeResources(sOp.spr[i]);
            sOp.spr[i] = NULL;
        }
    }
    for (i = 0; i < 3; i++) {
        if (sOp.cargado[i]) {
            SpriteManager_UnloadCharObjById(sOp.mgr, OP_RES + i);
            SpriteManager_UnloadPlttObjById(sOp.mgr, OP_RES + i);
            SpriteManager_UnloadCellObjById(sOp.mgr, OP_RES + i);
            SpriteManager_UnloadAnimObjById(sOp.mgr, OP_RES + i);
            sOp.cargado[i] = FALSE;
        }
    }
    OpAtacante(0, 0);
    OpRival(0, 0);
    Pokepic_SetAttr(sOp.a, POKEPIC_AFFINEW, sOp.a0w);
    Pokepic_SetAttr(sOp.a, POKEPIC_AFFINEH, sOp.a0h);
    sOp.activo = FALSE;
}

static void OpAnim_Tarea(SysTask *task, void *datos) {
    int i;

    for (i = 0; i < OP_SPR; i++) {
        sOp.visto[i] = FALSE;
    }
    if (sOp.t < sOp.dur) {
        OpDibuja();
    }
    for (i = 0; i < OP_SPR; i++) {
        if (sOp.spr[i] != NULL) {
            ManagedSprite_SetDrawFlag(sOp.spr[i], sOp.visto[i]);
        }
    }
    if (++sOp.t > sOp.dur) {
        OpAnim_Fin();
        SysTask_Destroy(task);
        sOp.task = NULL;
    }
}

// Se llama justo después de arrancar la animación (vacía) de la técnica.
void OpAnim_Lanzar(BattleSystem *battleSystem, MoveAnimation *anim, int narcId);
void OpAnim_Lanzar(BattleSystem *battleSystem, MoveAnimation *anim, int narcId) {
    OpponentData *quien, *rival;
    NARC *narc;
    const OpMov *m = NULL;
    int i, n;

    if (sOp.task != NULL) {
        OpAnim_Fin();
        SysTask_Destroy(sOp.task);
        sOp.task = NULL;
    }
    if (narcId != NARC_a_0_1_0) {
        return;
    }
    for (i = 0; i < (int)NELEMS(sMov); i++) {
        if (sMov[i].move == anim->move) {
            m = &sMov[i];
            break;
        }
    }
    if (m == NULL) {
        return;
    }
    quien = BattleSystem_GetOpponentData(battleSystem, anim->attacker);
    rival = BattleSystem_GetOpponentData(battleSystem, anim->defender);
    if (quien == NULL || quien->pokepic == NULL) {
        return;
    }
    MI_CpuClear8(&sOp, sizeof(sOp));
    sOp.m = m;
    sOp.sys = BattleSystem_GetSpriteSystem(battleSystem);
    sOp.mgr = BattleSystem_GetSpriteManager(battleSystem);
    sOp.pltt = BattleSystem_GetPaletteData(battleSystem);
    sOp.enemigo = quien->battlerType & 1;
    sOp.mira = sOp.enemigo ? -1 : 1;
    sOp.a = quien->pokepic;
    sOp.d = (rival != NULL && rival->pokepic != NULL) ? rival->pokepic : quien->pokepic;
    if (sOp.d == sOp.a) { // técnicas sobre uno mismo mal apuntadas: el contrario
        rival = BattleSystem_GetOpponentData(battleSystem, anim->attacker ^ 1);
        if (rival != NULL && rival->pokepic != NULL) {
            sOp.d = rival->pokepic;
        }
    }
    sOp.ax = Pokepic_GetAttr(sOp.a, POKEPIC_X);
    sOp.ay = Pokepic_GetAttr(sOp.a, POKEPIC_Y);
    sOp.dx = Pokepic_GetAttr(sOp.d, POKEPIC_X);
    sOp.dy = Pokepic_GetAttr(sOp.d, POKEPIC_Y);
    sOp.a0x = Pokepic_GetAttr(sOp.a, POKEPIC_XOFFSET);
    sOp.a0y = Pokepic_GetAttr(sOp.a, POKEPIC_YOFFSET);
    sOp.a0w = Pokepic_GetAttr(sOp.a, POKEPIC_AFFINEW);
    sOp.a0h = Pokepic_GetAttr(sOp.a, POKEPIC_AFFINEH);
    sOp.d0x = Pokepic_GetAttr(sOp.d, POKEPIC_XOFFSET);
    sOp.d0y = Pokepic_GetAttr(sOp.d, POKEPIC_YOFFSET);
    sOp.dur = m->dur;
    sOp.cuadros = sFx[m->fx].frames;
    sOp.activo = TRUE;

    narc = NARC_New(NARC_a_0_1_0, HEAP_ID_BATTLE);
    OpCarga(narc, OP_FX, m->fx);
    OpCarga(narc, OP_ESTR, OP_FX_ESTRELLA);
    n = (m->patron == 'b' || m->patron == 'B' || m->patron == 'M' || ((m->patron == 'G' || m->patron == 'F') && m->brazo));
    if (n && m->brazo) {
        OpCarga(narc, OP_BRZ, m->brazo == 2 ? OP_FX_HAKI : OP_FX_GOMA);
    }
    NARC_Delete(narc);

    for (i = 0; i < OP_SPR_FX; i++) {
        OpCrea(i, OP_FX, 1);
    }
    for (i = 0; i < OP_SPR_ESTR; i++) {
        OpCrea(OP_SPR_FX + i, OP_ESTR, 0);
    }
    if (sOp.cargado[OP_BRZ]) {
        for (i = 0; i < OP_SPR_BRZ; i++) {
            OpCrea(OP_SPR_FX + OP_SPR_ESTR + i, OP_BRZ, 2);
        }
    }
    sOp.task = SysTask_CreateOnMainQueue(OpAnim_Tarea, NULL, 1100);
}
