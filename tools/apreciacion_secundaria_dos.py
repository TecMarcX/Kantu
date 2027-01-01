"""Esquemas de lectura visual para 2.º de secundaria. Los originales se consultan en el atlas y los catálogos."""

from functools import lru_cache as recordar
from json import loads as cargar
from math import cos as coseno, sin as seno, pi
from pathlib import Path as Ruta
from figures import (
    SVG,
    ink as tinta,
    gray as gris,
    blue as azul,
    white as blanco,
    mint as verde,
    gold as amarillo,
    violet as violeta,
)


@recordar(maxsize=1)
def _diagramas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g08ara.json"
    return {
        int(ficha["id"][-2:]): ficha["diagram"] for ficha in cargar(ruta.read_text(encoding="utf-8"))
    }


def aprecia8(clave):
    numero = int(clave)
    datos = _diagramas()[numero]
    grupo = (numero - 1) // 6
    plano = SVG([0, 4, 1, 3, 2, 0, 4][grupo])
    rojo = "#B44142"
    cobre = "#9E5229"
    ocre = "#D89544"
    arena = "#F4D79D"
    marfil = "#FFF4DE"
    cielo = "#DAEDFC"
    menta = "#CAECE0"
    azulino = "#82B0DC"
    sombra = "#533F43"
    grafito = "#304250"
    paleta = [azul, verde, violeta, cobre, rojo, azul, verde][grupo]
    plano.box(18, 14, 318, 235, blanco, 17)
    for orden, apartado in enumerate(datos["items"]):
        alto = 16 + 79 * orden
        plano.box(349, alto, 352, 74, blanco, 15)
        plano.box(
            362,
            alto + 15,
            6,
            44,
            [paleta, verde if paleta != verde else azul, violeta if paleta != violeta else cobre][orden],
            3,
        )
        plano.text(382, alto + 30, apartado["label"], 23, tinta, True, 301, "start")
        plano.text(382, alto + 55, apartado["detail"], 19, gris, False, 302, "start")
    plano.cap("Esquema · " + datos["title"])

    def linea(x, y, u, v, color=tinta, grosor=4):
        plano.line(x, y, u, v, color, grosor)

    def forma(puntos, color, linea="none", grosor=2):
        plano.path("M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in puntos) + " Z", color, linea, grosor)

    def rombo(x, y, ancho, alto, c, borde="none", grosor=2):
        forma([(x - ancho, y), (x, y - alto), (x + ancho, y), (x, y + alto)], c, borde, grosor)

    def cuadro(x, y, ancho, alto, color, borde="none", grosor=2, radio=3):
        plano.box(x, y, ancho, alto, color, radio, borde, grosor)

    def flor(x, y, r):
        for a in range(6):
            t = pi * a / 3
            plano.dot(x + r * 0.61 * coseno(t), y + r * 0.61 * seno(t), r * 0.37, amarillo)
        plano.dot(x, y, r * 0.30, cobre)

    def arco(x, y, ancho, alto, color, grueso):
        plano.path(f"M{x-ancho} {y} Q{x} {y-2*alto} {x+ancho} {y}", "none", color, grueso)

    def varilla(x, y, t, r, color, grosor=4):
        linea(x, y, x + r * coseno(t), y - r * seno(t), color, grosor)

    # Cada imagen destaca una relación formal. Los motivos esquemáticos son propios.
    def trazo(s, c=tinta, g=4):
        plano.path(s, "none", c, g)

    def ojo(x, y, r):
        plano.oval(x, y, r + 2, r * 0.68 + 2, tinta)
        plano.oval(x, y, r, r * 0.68, blanco)
        plano.dot(x, y, r * 0.40, tinta)

    def rostro(x, y, r, c=ocre):
        plano.oval(x, y, r + 3, r * 1.19 + 3, cobre)
        plano.oval(x, y, r, r * 1.19, c)
        for lado in (-1, 1):
            ojo(x + lado * r * 0.43, y - r * 0.22, r * 0.20)
        linea(x - r * 0.27, y + r * 0.46, x + r * 0.27, y + r * 0.46, cobre, 3)

    def perfil(x, y, r, c):
        plano.dot(x, y, r, c, blanco, 2)
        plano.oval(x, y + r * 2.1, r * 1.25 + 2, r * 1.29 + 2, blanco)
        plano.oval(x, y + r * 2.1, r * 1.25, r * 1.29, c)

    def ave(x, y, signo):
        plano.oval(x, y + 28, 43, 35, cobre)
        plano.dot(x + signo * 19, y - 3, 24, ocre)
        plano.dot(x + signo * 24, y - 10, 5, tinta)
        forma([(x + signo * 36, y - 7), (x + signo * 62, y - 2), (x + signo * 36, y + 6)], tinta)
        plano.oval(x - signo * 10, y + 25, 27, 14, arena)

    if numero == 1:
        plano.path(
            "M58 203 Q52 160 108 134 L113 49 H242 L247 134 Q301 160 297 203 L276 226 H79 Z",
            arena,
            cobre,
            4,
        )
        cuadro(102, 39, 149, 17, ocre, cobre)
        for x in [147, 206]:
            ojo(x, 92, 16)
        for x in [104, 250]:
            plano.dot(x, 117, 24, amarillo, cobre, 3)
            plano.dot(x, 117, 12, marfil, cobre, 2)
        trazo("M160 125 Q177 137 194 125", cobre)
        for x in range(100, 278, 37):
            rombo(x, 186, 15, 20, cobre)
    elif numero == 2:
        for x, s in [(109, 1), (244, -1)]:
            trazo(f"M{x-32} 158 Q{x-42} 60 {x} 63 T{x+32} 158", cobre, 9)
            cuadro(x - 13, 39, 26, 41, arena, cobre)
            ave(x, 144, s)
            linea(x - 35, 209, x + 35, 209, tinta)
        for y in range(45, 224, 15):
            linea(177, y, 177, y + 5, gris, 2)
    elif numero == 3:
        forma(
            [(65, 119), (116, 100), (184, 116), (242, 98), (282, 174), (214, 219), (99, 201)],
            arena,
            cobre,
            4,
        )
        for i, c in enumerate((cobre, rojo, verde)):
            trazo(f"M{88+i*22} {168+i*7} Q{169+i*13} 196 {218+i*14} 116", c, 7)
            trazo(f"M{218+i*14} 116 Q{226+i*15} 73 {183+i*13} 48", gris, 3)
        plano.text(265, 72, "?", 33, gris)
    elif numero == 4:
        for x in [104, 247]:
            cuadro(x - 32, 31, 64, 199, arena, cobre, 3)
            rostro(x, 72, 26)
            for i in range(3):
                if x == 104:
                    rombo(x, 117 + 22 * i, 19, 9, cobre)
                else:
                    plano.dot(x, 117 + 22 * i, 9, cobre)
            linea(x - 31, 181, x + 31, 181, cobre, 3)
        plano.arrow(147, 83, 205, 83, verde, 4)
        plano.text(176, 145, "1", 32)
        plano.text(176, 168, "pieza", 16)
    elif numero == 5:
        cuadro(49, 27, 254, 206, marfil, cobre)
        for y in (46, 214):
            for x in range(71, 296, 30):
                rombo(x, y, 12, 9, ocre)
        for x in (81, 272):
            for y in (89, 130, 171):
                rombo(x, y, 18, 16, cobre)
        plano.path("M113 79 Q177 106 241 79 Q177 152 113 79Z", cobre)
        rostro(177, 143, 30, arena)
        linea(139, 187, 215, 187, ocre, 9)
    elif numero == 6:
        cuadro(41, 37, 136, 170, "#FFF6CF")
        cuadro(177, 37, 135, 170, grafito)
        plano.dot(110, 116, 32, amarillo)
        for i in range(12):
            varilla(110, 116, pi * i / 6, 53, ocre, 3)
        plano.dot(110, 116, 30, amarillo)
        plano.dot(243, 116, 43, "#EAF3FC")
        plano.dot(258, 100, 37, grafito)
        plano.text(109, 189, "Oro", 19, cobre)
        plano.text(242, 189, "Plata", 19, blanco)
        plano.text(177, 232, "Ciclos complementarios", 20)
    elif numero in (7, 8, 9, 10, 11):
        if numero == 9:
            trazo(
                "M118 217 Q91 143 98 85 Q124 25 186 39 L222 61 L222 94 L272 132 Q296 147 219 154 L208 198 L119 217",
                cobre,
                9,
            )
            ojo(195, 84, 15)
            trazo("M122 84 L160 67 M154 127 Q178 154 182 176 M177 177 L209 177", ocre)
            plano.arrow(273, 65, 250, 110, verde, 5)
        else:
            colores = (
                [sombra, ocre]
                if numero == 7
                else (
                    [gris, verde]
                    if numero == 8
                    else ([rojo, cobre] if numero == 10 else [cobre, sombra])
                )
            )
            for i, (x, c) in enumerate(zip((103, 252), colores)):
                r = 47 if i == 0 or numero != 7 else 31
                if numero in (7, 10, 11):
                    for s in [-1, 1]:
                        forma(
                            [
                                (x + s * 0.89 * r, 115),
                                (x + s * 1.24 * r, 65 - i * 9),
                                (x + s * 0.3 * r, 105),
                            ],
                            c,
                            c,
                            2,
                        )
                if numero == 8:
                    plano.oval(x, 133, 53, 72, c)
                    for j in range(-40, 49, 8):
                        linea(x + j, 97, x + j, 169, menta, 1.4)
                        linea(x - 39, 133 + j, x + 39, 133 + j, menta, 1.4)
                elif numero == 11:
                    plano.oval(x, 133, r, r * 1.3, c)
                else:
                    plano.oval(x, 133, r, r * 1.21, c)
                for s in [-1, 1]:
                    ojo(x + s * 0.47 * r, 125, 13)
                if numero == 10:
                    plano.oval(x, 158, 24, 16, sombra)
                    for s in [-1, 1]:
                        plano.dot(x + s * 11, 158, 4, blanco)
                        flor(x + s * 36, 144, 14)
                else:
                    trazo(f"M{x-17} 156 Q{x} {170-25*i} {x+17} 156", amarillo, 4)
                if numero == 7:
                    for s in (-1, 1):
                        trazo(f"M{x} 97 Q{x+s*r} 45 {x+s*10} 35", c, 7)
                if numero == 11:
                    linea(x - 59, 216, x + 59, 216, tinta, 6)
                    for s in range(-48, 50, 24):
                        linea(x + s, 217, x + s, 232, tinta, 4)
    elif numero == 12:
        forma([(119, 92), (236, 92), (288, 219), (64, 219)], violeta)
        for y in [143, 183]:
            linea(117 if y == 143 else 98, y, 238 if y == 143 else 257, y, arena, 12)
            for x in (133, 177, 221):
                plano.dot(x, y, 10, rojo)
        for x in range(108, 248, 28):
            flor(x, 81, 22)
        for x in range(136, 221, 28):
            flor(x, 54, 21)
    elif numero == 13:
        for i, x in enumerate([100, 252]):
            cuadro(x - 60, 80, 120, 104, arena, cobre, 3)
            if not i:
                for j, c in enumerate([rojo, amarillo, tinta, rojo, amarillo]):
                    plano.oval(x - 46 + 23 * j, 110, 13, 66, c)
            else:
                for v in range(92, 184, 13):
                    linea(x - 53, v, x + 53, v, cobre, 5)
                for v in range(x - 45, x + 52, 14):
                    linea(v, 84, v, 180, marfil, 5)
            plano.text(x, 218, ["Frente", "Reverso"][i], 21)
    elif numero == 14:
        forma([(150, 29), (223, 59), (251, 222), (87, 222), (105, 104)], cobre)
        for i in range(5):
            linea(145 - i * 6, 47 + 16 * i, 219 + i * 2, 73 + 10 * i, arena, 3)
        cuadro(99, 118, 135, 21, verde)
        for x in range(109, 233, 15):
            linea(x, 138, x, 161, amarillo, 3)
            plano.dot(x, 163, 6, blanco)
    elif numero == 15:
        cuadro(84, 50, 182, 173, arena, cobre, 4, 17)
        for i in range(65, 220, 12):
            linea(91, i, 260, i, cobre, 4)
        for i in range(98, 259, 13):
            linea(i, 55, i, 216, ocre, 4)
        trazo("M97 56 C91 91 182 217 208 187 Q232 171 249 56", sombra, 18)
    elif numero == 16:
        for x in [71, 108]:
            cuadro(x, 45, 19, 123, verde)
            for i in [-7, 2, 11, 19]:
                plano.oval(x + i, 172, 6, 24, rojo if i < 3 else amarillo)
        plano.oval(232, 142, 68, 42, cobre)
        plano.oval(232, 125, 60, 29, marfil)
        for x in range(194, 284, 27):
            rombo(x, 160, 12, 18, rojo if x < 225 else amarillo)
    elif numero == 17:
        for x, r in [(96, 8), (246, 32)]:
            plano.dot(x, 117, 66, arena, cobre, 3)
            rombo(x, 117, r, r, cobre)
            plano.text(x, 218, "Marca pequeña" if r == 8 else "Ampliación", 18, tinta, True, 138)
    elif numero == 18:
        for y, ancho in [(202, 100), (147, 78), (91, 62)]:
            for i in range(-ancho, ancho + 1, 6):
                linea(177 + i * 0.52, y - 52, 177 + i, y, (ocre, cobre, arena)[i % 7 % 3], 5)
            linea(177 - ancho * 0.52, y - 52, 177 + ancho * 0.52, y - 52, cobre, 5)
    elif numero in (19, 20):
        forma([(117, 64), (177, 28), (237, 64), (237, 224), (117, 224)], arena, cobre, 4)
        if numero == 19:
            cuadro(80, 67, 194, 157, marfil, cobre, 4)
            for x in (120, 234):
                for y in (98, 155):
                    flor(x, y, 22)
            arco(177, 219, 47, 42, rojo, 16)
            arco(177, 219, 28, 24, amarillo, 15)
            for y in range(29, 218, 16):
                linea(177, y, 177, y + 8, tinta, 3)
        else:
            for x in [60, 241]:
                cuadro(x, 64, 53, 160, cobre)
            for x in [86, 267]:
                for y in range(87, 211, 37):
                    flor(x, y, 16)
            for y in (94, 169):
                for x in (144, 177, 210):
                    perfil(x, y, 11, verde if y == 94 else cobre)
            linea(119, 138, 234, 138, tinta, 6)
    elif numero == 21:
        forma([(48, 219), (177, 41), (306, 219)], menta, verde, 4)
        for i in range(6):
            for j in range(i + 1):
                plano.oval(177 + 34 * j - 17 * i, 68 + 27 * i, 16, 11, [cobre, azul, ocre][(j + i) % 3])
    elif numero == 22:
        cuadro(67, 57, 217, 151, arena, cobre, 4)
        forma([(50, 55), (177, 21), (300, 55)], cobre)
        for x in [113, 238]:
            plano.dot(x, 96, 26, cobre)
            plano.dot(x, 81, 23, arena)
        for x in range(92, 268, 28):
            rombo(x, 183, 13, 15, cobre)
        for x in (111, 177, 243):
            rombo(x, 141, 25, 18, marfil, cobre)
    elif numero == 23:
        for x in (63, 135):
            perfil(x, 93, 17, grafito)
        trazo("M82 133 L96 152 L116 133", grafito, 5)
        for i in range(5):
            for j in range(5 - i):
                plano.dot(204 + j * 22 + 11 * i, 75 + 23 * i, 12, "none", ocre, 2)
        plano.text(99, 212, "Vacío", 20)
        plano.text(246, 212, "Trama fina", 20)
    elif numero == 24:
        for i, x in enumerate([91, 245]):
            cuadro(x - 42, 114, 84, 78, arena, cobre, 2, 1)
            forma([(x - 42, 114 - i * 22), (x - 4, 68 - i * 31), (x + 42, 114 - i * 22)], rojo)
            cuadro(x + i * 13, 132, 26, 60, verde, radio=0)
        plano.text(90, 223, "Unidad", 19)
        plano.text(244, 223, "Separación", 19)
    elif numero in (25, 26, 27, 28, 29):
        cuadro(69, 28, 217, 208, marfil, cobre, 3)
        for x, largo in [(90, 172), (112, 128)]:
            linea(x, 45 + (x - 90) * 0.6, x + largo, 45 + (x - 90) * 0.6, tinta, 6)
        if numero == 25:
            for x in [105, 179, 251]:
                rombo(x, 132, 24, 37, arena, cobre)
                for i in range(3):
                    linea(x - 22, 189 + i * 7, x + 22, 189 + i * 7, cobre, 2)
        if numero == 26:
            for j in range(9):
                trazo(f"M{102+j*18} 79 q-11 7 -4 16 t-5 15", gris, 2)
            for x in (118, 180, 227):
                perfil(x, 144, 14, cobre)
                linea(x, 179, x - 13, 207, gris, 5)
                linea(x, 179, x + 14, 207, gris, 5)
        if numero == 27:
            for r in range(3):
                for j in range(5 - r):
                    perfil(99 + 19 * r + 39 * j, 92 + 35 * r, 14 + r * 2, [gris, cobre, tinta][r])
        if numero == 28:
            plano.dot(105, 101, 18, amarillo)
            plano.dot(249, 101, 18, grafito)
            plano.dot(256, 95, 15, marfil)
            perfil(170, 141, 18, cobre)
            for i in range(4):
                linea(88, 206 + i * 5, 264, 206 + i * 5, verde, 2)
        if numero == 29:
            for x in [133, 182, 231]:
                perfil(x, 94, 15, cobre)
            for x in range(88, 261, 30):
                cuadro(x, 184, 22, 34, ocre)
                forma([(x - 2, 185), (x + 11, 163), (x + 23, 185)], rojo)
    elif numero == 30:
        cuadro(42, 49, 267, 162, sombra)
        for x, y, r, c in [
            (74, 137, 11, arena),
            (96, 121, 12, ocre),
            (119, 138, 11, cobre),
            (181, 107, 17, marfil),
            (237, 115, 13, arena),
            (268, 106, 14, ocre),
        ]:
            perfil(x, y, r, c)
        cuadro(205, 138, 62, 41, verde)
        linea(52, 192, 297, 192, arena, 4)
    elif numero == 31:
        cuadro(63, 30, 61, 202, arena, cobre, 3)
        for i in range(3):
            y = 68 + 62 * i
            rombo(94, y, 21, 24, [verde, ocre, cobre][i])
        plano.arrow(132, 128, 168, 128, gris, 4)
        cuadro(179, 71, 129, 119, menta)
        for i in range(4):
            y = 92 + [19, 4, 0, 26][i]
            cuadro(181 + i * 32, y, 29, 176 - y, [verde, cobre, azul, ocre][i])
        plano.text(242, 218, "Otro formato", 18)
    elif numero == 32:
        cuadro(37, 48, 281, 167, menta)
        for j in range(3):
            for i in range(6):
                x = 62 + 46 * i
                y = 78 + 53 * j
                rombo(x, y, 21, 22, [cobre, verde, azul, ocre, violeta][(i + j) % 5])
        plano.arrow(51, 98, 292, 98, tinta, 5)
        plano.arrow(132, 60, 132, 204, tinta, 5)
    elif numero == 33:
        for x, y, h in [(44, 69, 130), (90, 81, 118), (230, 81, 118), (270, 69, 130)]:
            cuadro(x, y, 37, h, arena, cobre, 3)
            for j in (1, 2):
                cuadro(x + 9, y + j * 32, 17, 18, verde)
        perfil(174, 101, 34, azul)
        cuadro(99, 145, 59, 66, blanco, cobre, 4)
        for x in range(200, 222, 7):
            linea(x, 160, x + 6, 99, cobre, 4)
    elif numero == 34:
        cuadro(45, 52, 266, 53, amarillo)
        linea(54, 69, 54, 201, cobre)
        linea(301, 69, 301, 201, cobre)
        for x in (103, 254):
            perfil(x, 134, 21, verde)
        perfil(163, 124, 33, rojo)
        forma([(182, 118), (253, 91), (253, 145)], blanco, tinta, 4)
        for j in range(-1, 2):
            linea(268, 119 + j * 13, 279, 119 + j * 19, tinta, 4)
    elif numero == 35:
        cuadro(41, 30, 269, 202, "#164D43")
        for x, y in [(77, 91), (110, 64), (143, 102), (192, 74), (233, 90), (273, 62)]:
            plano.star(x, y, 7, amarillo)
        trazo("M77 91 L110 64 L143 102 L192 74 L233 90 L273 62", blanco, 1.5)
        for x in [105, 173, 239]:
            perfil(x, 173, 15, rojo)
        for x in [82, 189]:
            plano.oval(x, 129, 32, 13, blanco)
            forma([(x - 8, 138), (x + 12, 148), (x + 6, 138)], blanco)
    elif numero == 36:
        cuadro(40, 45, 182, 169, "#EAE6F6")
        for i in (75, 126, 178):
            linea(i, 46, i, 213, blanco, 6)
        for i in (76, 131, 178):
            linea(41, i, 219, i, blanco, 6)
        for j, (x, y) in enumerate([(72, 72), (176, 126), (124, 181)]):
            for xx, yy in [(x, y), (253, 75 + j * 54)]:
                plano.dot(xx, yy, 15, violeta)
                plano.text(xx, yy + 6, j + 1, 18, blanco)
            linea(277, 75 + j * 54, 308, 75 + j * 54, tinta, 4)
    elif numero == 37:
        cuadro(34, 25, 285, 210, arena)
        forma([(35, 145), (97, 89), (155, 70), (312, 69), (318, 221), (34, 225)], cobre)
        for i in range(4):
            x = 104 + 49 * i
            forma([(x - 14, 117), (x + 14, 117), (x + 19, 193), (x - 19, 193)], marfil)
            rostro(x, 107, 15, marfil)
        forma([(36, 190), (308, 187), (318, 233), (36, 233)], ocre)
    elif numero == 38:
        cuadro(47, 43, 262, 177, marfil, cobre, 7)
        for x, y, t, u in [
            (101, 43, 101, 106),
            (101, 136, 101, 220),
            (101, 135, 183, 135),
            (182, 112, 182, 168),
            (183, 112, 308, 112),
            (241, 43, 241, 112),
            (181, 199, 181, 217),
        ]:
            linea(x, y, t, u, cobre, 7)
        plano.text(144, 93, "Patio", 20)
        plano.text(268, 159, "?", 27, azul)
        plano.arrow(213, 187, 188, 187, azul, 4)
    elif numero == 39:
        forma([(67, 126), (304, 43), (304, 210)], arena)
        for i in [43, 94, 146, 210]:
            linea(65, 126, 304, i, cobre, 3)
        for x in [100, 145, 211, 303]:
            alto = (x - 65) * 0.349
            linea(x, 126 - alto, x, 126 + alto, cobre, 3)
        plano.dot(65, 126, 8, rojo)
        plano.text(116, 224, "Punto de fuga", 18)
    elif numero in (40, 41):
        cuadro(41, 37, 275, 181, cielo)
        if numero == 40:
            for x in (176, 260):
                cuadro(x, 75, 37, 73, cobre)
                forma([(x - 3, 75), (x + 18, 47), (x + 39, 75)], sombra)
            cuadro(177, 115, 119, 34, ocre)
            for j in range(3):
                for i in range(6):
                    cuadro(45 + i * 45, 149 + j * 22, 43, 19, arena, gris, 1)
        else:
            for i in range(11):
                x = 54 + 23 * i
                cuadro(x, 122, 18, 86, gris)
                cuadro(x, 121, 11, 86, marfil)
            for x in [75, 225]:
                cuadro(x, 71, 40, 50, marfil, gris)
                forma([(x - 2, 71), (x + 20, 45), (x + 42, 71)], gris)
            cuadro(50, 102, 250, 19, arena, gris)
        linea(40, 219, 315, 219, tinta)
    elif numero == 42:
        cuadro(46, 89, 260, 141, marfil)
        for x, d in [(46, 0), (213, 17)]:
            forma([(x, 48 + d), (x + 92, 72 + d), (x + 92, 152 + d), (x, 132 + d)], cobre)
            forma([(x, 132 + d), (x + 92, 152 + d), (x + 68, 169 + d), (x + 15, 155 + d)], sombra)
            for i in range(5):
                linea(x + 9 + 18 * i, 55 + 4 * i + d, x + 9 + 18 * i, 126 + 4 * i + d, arena, 4)
        cuadro(148, 146, 56, 84, gris)
        plano.arrow(174, 128, 174, 57, verde, 5)
    return plano.out()
