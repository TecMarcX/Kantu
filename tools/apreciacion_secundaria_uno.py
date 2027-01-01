"""Esquemas de lectura visual para 1.º de secundaria. Los originales se consultan en el atlas y los catálogos."""

from functools import lru_cache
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


@lru_cache(maxsize=1)
def _diagramas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g07ara.json"
    return {
        int(ficha["id"][-2:]): ficha["diagram"] for ficha in cargar(ruta.read_text(encoding="utf-8"))
    }


def mirada7(clave):
    numero = int(clave)
    datos = _diagramas()[numero]
    grupo = (numero - 1) // 6
    plano = SVG([0, 4, 1, 3, 2, 0][grupo])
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
    paleta = [azul, verde, violeta, cobre, rojo, azul][grupo]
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

    if numero in [1, 2, 4]:
        oscuro = numero == 2
        fondo = sombra if oscuro else ("#DBD1C8" if numero == 1 else "#DCE3E8")
        claro = arena if oscuro else (marfil if numero == 1 else blanco)
        cuadro(92, 26, 170, 209, fondo, radio=10)
        plano.path("M104 233 L108 197 Q116 159 165 151 L208 158 Q239 174 244 233 Z", grafito)
        forma([(145, 149), (210, 164), (197, 223)], rojo if oscuro else blanco)
        plano.oval(175, 102, 54, 67, grafito)
        plano.oval(182, 110, 44, 54, claro)
        if oscuro:
            plano.path("M176 56 Q111 80 157 163 L175 151 L167 112 Z", sombra)
            plano.path("M147 132 Q179 112 220 132 Q192 212 147 132", grafito)
        elif numero == 4:
            plano.path("M184 57 Q260 104 196 161 L172 124 L195 107 Z", "#667583")
            for x, y in [(94, 25), (246, 25), (94, 213), (246, 213)]:
                linea(x, y, x + 16, y, verde, 5)
                linea(x, y, x, y + 16, verde, 5)
        else:
            plano.path("M138 102 Q160 85 177 59 L219 83 L210 57 L163 47 Q120 58 138 102", grafito)
            plano.arrow(64, 76, 100, 87, cobre)
            plano.arrow(287, 193, 244, 182, azul)
        for x in [166, 203]:
            plano.dot(x, 103 if not oscuro else 108, 4, tinta)
        if numero != 1:
            for i, c in enumerate(
                [claro, ocre if oscuro else "#B5BFC6", sombra if oscuro else "#657480", grafito]
            ):
                cuadro(42, 65 + 35 * i, 32, 32, c, gris, 1)
    elif numero == 3:
        plano.oval(107, 87, 39, 48, arena)
        plano.path("M65 117 Q40 59 78 41 Q124 19 147 65 Q92 63 95 110 Z", sombra)
        plano.dot(131, 87, 4, sombra)
        linea(119, 218, 246, 156, verde, 7)
        for x in range(155, 219, 12):
            plano.dot(x, 88 + (x - 130) * 0.57, 3, violeta)
        plano.arrow(152, 101, 215, 137, violeta, 4)
        plano.arrow(137, 194, 205, 161, verde, 4)
        flor(254, 151, 29)
    elif numero == 5:
        cuadro(43, 42, 269, 178, menta)
        for i in range(12):
            for j in range(9):
                plano.oval(
                    52 + 22 * i + (i + 2 * j) % 6,
                    49 + j * 20 + ((i + 2) * (j + 3)) % 8,
                    4 + (i + j) % 5,
                    4,
                    verde if (i + j) % 3 else azul,
                )
        cuadro(98, 71, 161, 132, tinta, radio=18)
        for i in range(6):
            for j in range(5):
                plano.dot(118 + 24 * i, 87 + 24 * j, 6, blanco)
        linea(96, 155, 257, 141, arena, 14)
        linea(100, 132, 247, 170, ocre, 12)
    elif numero == 6:
        linea(104, 46, 104, 221, tinta, 6)
        plano.oval(104, 57, 10, 19, gris)
        linea(84, 221, 124, 221, tinta)
        plano.dot(180, 76, 21, ocre)
        linea(180, 108, 180, 165, azul, 27)
        linea(180, 160, 149, 222, gris, 15)
        linea(180, 160, 206, 222, gris, 15)
        plano.arrow(165, 110, 50, 86, rojo, 7)
        plano.arrow(195, 110, 293, 46, rojo, 7)
    elif numero == 7:
        cuadro(39, 39, 276, 181, sombra)
        for x in [67, 285]:
            for y in [65, 191]:
                rombo(x, y, 23, 21, ocre, sombra, 2)
        rombo(177, 130, 134, 93, rojo, amarillo, 3)
        rombo(177, 130, 113, 77, marfil)
        plano.oval(177, 131, 60, 53, cobre)
        for x in [148, 206]:
            plano.oval(x, 121, 24, 17, blanco)
            plano.dot(x, 121, 9, tinta)
        linea(156, 154, 198, 154, marfil, 9)
    elif numero == 8:
        forma([(42, 90), (131, 39), (131, 227), (42, 182)], arena, cobre)
        forma([(131, 39), (307, 88), (307, 186), (131, 227)], ocre, cobre)
        for x, r in [(75, 19), (161, 24), (213, 20), (255, 16), (288, 11)]:
            arco(x + 2, 155, r, r * 1.6, cobre, 8)
            arco(x, 150, r, r * 1.6, marfil, 5)
        linea(131, 39, 131, 227, sombra, 6)
    elif numero == 9:
        cuadro(39, 52, 277, 154, marfil)
        cuadro(147, 34, 58, 190, arena, cobre)
        for i in range(4):
            cuadro(156, 46 + i * 45, 39, 31, ocre, cobre, 2)
        for j in range(2):
            y = 81 + 77 * j
            plano.path(f"M140 {y} q-88 -40 -82 7 q3 34 45 13 q13 -16 -10 -18", "none", cobre, 10)
            for k in range(29):
                t = k / 28
                x = 212 + 83 * seno(t * pi * 0.8)
                if k < 14:
                    plano.dot(x, y - 24 * seno(2 * pi * t), 3, rojo)
                else:
                    a = pi * (k - 14) / 14
                    plano.dot(271 + 22 * coseno(a * 1.5), y + 2 + 22 * seno(a * 1.5), 3, rojo)
    elif numero == 10:
        for j in range(2):
            cuadro(32, 49 + 90 * j, 289, 76, arena)
            for i in range(5):
                x = [53, 107, 161, 215, 269][i] if j == 0 else [53, 92, 162, 201, 271][i]
                cuadro(x, 64 + 90 * j, 31, 48, cobre)
                cuadro(x + 5, 70 + 90 * j, 26, 42, ocre)
    elif numero == 11:
        forma(
            [
                (34, 46),
                (318, 27),
                (314, 124),
                (283, 98),
                (264, 177),
                (190, 198),
                (165, 189),
                (107, 224),
                (34, 215),
            ],
            "#AD9076",
        )
        forma([(48, 111), (85, 78), (268, 66), (272, 153), (46, 178)], sombra)
        for i, x in enumerate([65, 131, 197]):
            y = 133 - 9 * i
            cuadro(x, y, 52, 33, arena, rojo)
            forma([(x - 4, y), (x + 26, y - 23), (x + 56, y)], marfil, rojo)
            plano.dot(x + 26, y - 9, 4, cobre)
            cuadro(x + 19, y + 8, 14, 25, cobre)
    elif numero == 12:
        cuadro(34, 46, 282, 172, cielo)
        cuadro(34, 154, 282, 64, menta)
        cuadro(135, 140, 61, 40, "#8F795A")
        for i in range(4):
            for x in (36, 232):
                cuadro(x, 63 + 40 * i, 82, 39, arena, cobre, 1)
        forma([(112, 63), (138, 63), (124, 224), (99, 224)], ocre)
        forma([(214, 63), (240, 63), (253, 224), (227, 224)], ocre)
        cuadro(91, 32, 173, 38, cobre)
        plano.arrow(177, 95, 177, 142, verde)
    elif numero == 13:
        for i, x in enumerate([40, 185]):
            cuadro(x, 64, 128, 128, arena, cobre, 5)
            if i == 0:
                for a in range(3):
                    for b in range(3):
                        rombo(x + 24 + 40 * a, 88 + 40 * b, 19, 19, "none", cobre, 3)
            else:
                for t in [0, 1, 2, 3]:
                    s = 13 * t
                    for m in [-1, 1]:
                        plano.path(
                            f"M{x+6+s} {70 if m==1 else 186} L{x+64} {128-m*s} L{x+122-s} {70 if m==1 else 186}",
                            "none",
                            cobre,
                            3,
                        )
                linea(x + 7, 71, x + 122, 185, cobre)
                linea(x + 122, 71, x + 7, 185, cobre)
    elif numero in (14, 15):
        for i, x in enumerate([43, 187]):
            abierto = numero == 15 and i == 0
            if numero == 15:
                arco(x + 62, 108, 51, 71, cobre, 7)
            forma(
                [(x, 102), (x + 124, 102), (x + 107, 204), (x + 17, 204)],
                blanco if abierto else arena,
                cobre,
                4,
            )
            plano.oval(x + 62, 102, 62, 12, ocre)
            if abierto:
                for a in range(3):
                    for b in range(3):
                        rombo(x + 30 + a * 32, 130 + 28 * b, 15, 13, "none", cobre, 4)
            else:
                for j in range(8):
                    y = 119 + j * 11
                    if i == 1 and numero == 14:
                        plano.path(f"M{x+14} {y} l24 -6 24 7 24 -7 24 6", "none", cobre, 3)
                    else:
                        linea(x + 12 + j, y, x + 112 - j, y, ocre, 3)
    elif numero == 16:
        cuadro(41, 34, 273, 194, verde)
        cuadro(54, 49, 85, 72, marfil)
        cuadro(54, 136, 85, 76, menta)
        forma(
            [
                (156, 72),
                (204, 61),
                (218, 81),
                (236, 61),
                (282, 72),
                (301, 144),
                (274, 150),
                (270, 211),
                (169, 211),
                (164, 150),
                (142, 144),
            ],
            grafito,
        )
        for x in [164, 272]:
            for j in range(5):
                plano.dot(x, 84 + j * 8, 4, amarillo if j % 2 else rojo)
    elif numero == 17:
        for i, x in enumerate([101, 252]):
            for j in range(17):
                varilla(
                    x,
                    150,
                    0.13 + j * (pi - 0.26) / 16,
                    63,
                    amarillo if i or j not in [7, 8] else grafito,
                    9,
                )
            plano.dot(x, 150, 39, grafito)
            plano.dot(x, 150, 23, blanco)
            cuadro(x - 53, 150, 106, 45, blanco)
            plano.path(f"M{x-32} 152 q20 115 64 0", "none", cobre, 3)
    elif numero == 18:
        for x, y, color in [(106, 146, "#B28866"), (240, 110, "#AD593E")]:
            plano.oval(x, y, 56, 70, color)
            for i in [-1, 1]:
                plano.oval(x + i * 25, y - 11, 15, 11, sombra)
                for j in range(3):
                    plano.dot(x + i * 28, y + 10 + 8 * j, 2.8, marfil)
            forma([(x, y - 46), (x - 10, y + 10), (x + 14, y + 10)], arena)
            arco(x, y + 37, 18, 7, sombra, 5)
    elif numero == 19:
        for i, x in enumerate([38, 186]):
            cuadro(x, 55, 129, 155, sombra if i == 0 else blanco, sombra)
            cuadro(x + 10, 65, 109, 135, rojo if i == 0 else blanco, sombra)
            for j in range(3):
                for a in [-1, 1]:
                    centro = x + 64 + 24 * a
                    rombo(centro, 89 + 43 * j, 19, 18, amarillo if i == 0 else blanco, sombra, 2)
                    plano.dot(centro, 89 + 43 * j, 4, sombra)
    elif numero == 20:
        cuadro(54, 38, 244, 182, marfil)
        for j in range(6):
            x = 62 + 39 * j
            plano.path(f"M{x} 71 v-23 h27 v16 h-14 v-8", "none", cobre, 4)
        rombo(111, 140, 46, 47, arena, rojo, 3)
        for x in [95, 127]:
            rombo(x, 141, 11, 10, blanco, sombra)
        forma(
            [
                (187, 78),
                (298, 78),
                (298, 223),
                (138, 223),
                (158, 190),
                (143, 178),
                (186, 159),
                (169, 101),
            ],
            blanco,
        )
        for i in range(11):
            plano.dot(192 + i * 9, 88, 3, violeta)
            plano.dot(285, 89 + i * 10, 3, violeta)
        plano.text(228, 159, "?", 50, violeta)
    elif numero == 21:
        for i in range(4):
            x = 76 + 66 * i
            plano.oval(x, 62, 23, 27, arena)
            plano.oval(x, 52, 17, 12, ocre)
            plano.dot(x - 6, 51, 3, tinta)
            plano.dot(x + 6, 51, 3, tinta)
            for a in [-1, 1]:
                linea(x + 13 * a, 80, x + 13 * a, 90, cobre, 6)
        for x in [93, 245]:
            arco(x, 119, 19, 17, cobre, 5)
            plano.oval(x, 133, 48, 19, ocre)
            plano.dot(x - 40, 121, 16, arena)
            plano.dot(x - 46, 119, 3, tinta)
            linea(x + 40, 129, x + 56, 119, cobre, 7)
            for a in [-1, 1]:
                linea(x + 27 * a, 145, x + 27 * a, 157, cobre, 8)
            plano.oval(x, 200, 55, 17, arena)
            linea(x - 26, 200, x + 17, 200, cobre, 7)
            plano.dot(x - 43, 200, 7, ocre)
    elif numero == 22:
        for i in range(4):
            for j in range(3):
                rombo(79 + 65 * i, 58 + 57 * j, 29, 26, "none", azulino)
        for i in reversed(range(4)):
            ancho = 62 + i * 21
            plano.oval(174, 175 + i * 10, ancho, 19 + i * 3, tinta)
            plano.oval(174, 171 + i * 10, ancho, 18 + i * 3, blanco)
        for x in [117, 234]:
            plano.dot(x, 101, 22, marfil, cobre, 5)
        plano.oval(176, 109, 58, 64, cobre)
        plano.oval(176, 119, 46, 44, marfil)
        for x in [155, 196]:
            plano.dot(x, 110, 7, tinta)
        plano.oval(176, 135, 12, 8, cobre)
    elif numero == 23:
        for i in range(4):
            for j in range(4):
                x = 77 + i * 67
                y = 59 + j * 49
                s = 1 if (i + j) % 2 else -1
                forma(
                    [
                        (x + 26 * s, y),
                        (x, y - 16),
                        (x - 16 * s, y - 6),
                        (x - 29 * s, y - 14),
                        (x - 29 * s, y + 14),
                        (x - 16 * s, y + 6),
                        (x, y + 16),
                    ],
                    azul if j % 2 else verde,
                )
                plano.dot(x + 8 * s, y, 4, blanco)
    elif numero == 24:
        for i, r in enumerate([105, 87, 64, 40, 20]):
            plano.dot(176, 132, r, [arena, blanco, cielo, marfil, azul][i], tinta, 2)
        for i in range(16):
            a = pi * i / 8
            x = 176 + coseno(a) * 43
            y = 132 - seno(a) * 43
            varilla(x, y, a, 43, verde, 4)
            plano.dot(176 + coseno(a) * 96, 132 - seno(a) * 96, 5, cobre)
        plano.arrow(176, 132, 248, 101, rojo, 5)
    elif numero == 25:
        cuadro(32, 80, 135, 112, arena)
        cuadro(184, 62, 135, 130, arena)
        for i in range(5):
            color = [amarillo, ocre, rojo, "#952B51", rojo][i]
            plano.path(f"M{46+2*i} {145-i*9} Q78 {55+i*10} {138-i*3} {130+i*9}", "none", color, 13)
            plano.path(
                f"M{196+3*i} {124+i*13} L250 {145-i*11} L{305-i*14} {72+i*25}",
                "none",
                [violeta, azulino, azul, tinta, azul][i],
                10,
            )
        for x, v in [(99, "A"), (251, "B")]:
            plano.text(x, 222, v, 20)
    elif numero == 26:
        linea(103, 35, 246, 35, cobre, 7)
        plano.path("M124 38 H226 V171 Q226 201 270 218 H151 Q125 211 124 173 Z", arena, ocre, 3)
        plano.path("M139 57 L192 93 L149 136 Q189 182 153 196 L198 208", "none", rojo, 13)
        plano.path("M201 54 L175 66 L205 133 Q184 151 201 190 L247 214", "none", verde, 10)
        plano.arrow(78, 50, 78, 193, azul)
        plano.arrow(261, 181, 294, 208, azul)
    elif numero == 27:
        plano.oval(169, 82, 24, 30, arena)
        cuadro(144, 32, 50, 29, marfil, cobre)
        cuadro(144, 48, 50, 12, rojo)
        plano.oval(169, 61, 47, 6, cobre)
        forma([(146, 111), (195, 111), (230, 200), (110, 200)], "#CC4C7C")
        linea(145, 123, 95, 148, ocre, 13)
        linea(194, 123, 244, 148, ocre, 13)
        for i in range(3):
            for j in range(5):
                plano.dot(82 + i * 8, 99 + j * 9, 5, amarillo, cobre, 1)
        forma([(228, 102), (261, 102), (255, 138), (234, 138)], cobre)
        linea(90, 215, 253, 215, sombra, 8)
    elif numero in [28, 29, 30]:
        for k in range(2 if numero != 30 else 1):
            x = 42 + k * 145 if numero != 30 else 78
            ancho = 124 if numero != 30 else 190
            if numero == 28 and k == 1:
                cuadro(x, 41, ancho, 177, grafito)
                linea(x + 16, 201, x + 108, 73, verde, 7)
                flor(x + 67, 124, 34)
                for u, v in [(28, 65), (90, 183), (94, 70), (22, 142)]:
                    flor(x + u, v, 14)
                continue
            fondo = azulino if numero == 29 and k == 0 else grafito if numero == 28 else marfil
            cuadro(x, 90, ancho, 87, fondo, cobre)
            cuadro(x + ancho * 0.25, 80, ancho * 0.5, 106, "#385666" if numero != 30 else menta, cobre)
            if numero == 29 and k == 1:
                for i in range(5):
                    for j in range(4):
                        plano.dot(
                            x + 16 + 23 * i, 103 + 20 * j, 6, [rojo, tinta, verde, amarillo][(i + j) % 4]
                        )
            elif numero == 29:
                arco(x + 61, 120, 26, -28, arena, 6)
            elif numero == 28:
                flor(x + 15, 132, 13)
                flor(x + 108, 132, 13)
                for i in range(3):
                    plano.dot(x + 44 + i * 17, 128, 6, ocre)
                plano.arrow(x + 114, 90, 181, 66, rojo, 3)
            else:
                for i in range(5):
                    xx = x + 23 + i * 36
                    yy = 72 + abs(i - 2) * 23
                    linea(xx, 156, xx, yy, verde, 5)
                    flor(xx, yy, 24)
                linea(x + 48, 206, x + 142, 206, cobre, 2)
                for xx in [x + 48, x + 142]:
                    linea(xx, 202, xx, 210, cobre)
                plano.text(173, 230, "4 cm", 17, cobre)
    elif numero == 31:
        cuadro(34, 53, 283, 118, "#F0EADD")
        for i in range(6):
            linea(36, 62 + 18 * i, 315, 62 + 18 * i, "#DECDB0", 2)
        plano.text(176, 130, "MUSEO", 35, "#746D5E")
        for x in [67, 288]:
            linea(x, 79, x, 196, cobre, 11)
            for a in [0.2, 1, 1.6, 2.2, 2.9]:
                varilla(x, 74, a, 29, verde, 9)
        for x in [123, 235]:
            linea(x, 222, 175, 179, azul, 5)
    elif numero in (32, 33):
        cuadro(37, 85, 277, 117, marfil, cobre)
        cuadro(144, 51, 63, 150, arena, cobre)
        cuadro(155, 119, 41, 83, grafito)
        for x in [54, 228]:
            if numero == 32:
                cuadro(x, 111, 68, 59, cielo, ocre)
                plano.oval(
                    x + 22, 183 - (x % 5) * 3, 24 if x < 100 else 18, 36 if x < 100 else 25, verde
                )
            else:
                for j in range(2):
                    cuadro(x + 37 * j, 107, 29, 82, gris)
                    cuadro(x + 37 * j + 4, 123, 21, 28, azulino)
        if numero == 32:
            for j in range(19):
                linea(175, 29 + j * 11, 175, 33 + j * 11, rojo, 3)
            linea(39, 211, 305, 211, gris)
        else:
            plano.dot(176, 59, 28, blanco, grafito, 5)
            linea(176, 59, 176, 40, gris)
            linea(176, 59, 189, 65, gris)
            cuadro(95, 89, 161, 25, blanco)
            plano.text(176, 107, "DESAMPARADOS", 15, tinta)
    elif numero == 34:
        forma([(36, 136), (310, 34), (310, 228), (36, 150)], cielo)
        for x, w in [(63, 22), (109, 34), (168, 48), (242, 61)]:
            y = 137 - (x - 32) * 0.29
            cuadro(x, y, w, w * 1.33, cobre, sombra)
            for j in range(3):
                cuadro(x + 2 + j * w * 0.3, y + 3, w * 0.26, w * 0.74, marfil, sombra, 1)
        linea(35, 139, 310, 227, gris, 4)
        linea(35, 139, 310, 36, gris, 4)
        plano.dot(35, 139, 6, rojo)
    elif numero == 35:
        cuadro(33, 42, 289, 183, cielo)
        cuadro(82, 79, 155, 91, arena)
        cuadro(197, 101, 109, 66, marfil)
        for x in [102, 136, 170, 230, 267]:
            cuadro(x, 113, 20, 31, sombra)
        plano.path("M49 133 Q109 170 222 138 L222 184 Q101 212 49 169 Z", sombra)
        cuadro(35, 195, 285, 31, menta)
        plano.path("M49 133 Q109 170 222 138", "none", rojo, 5)
        linea(82, 79, 238, 79, cobre)
    elif numero == 36:
        cuadro(116, 28, 119, 207, marfil, cobre)
        for j in range(4):
            y = 49 + 48 * j
            for i in range([3, 2, 4, 2][j]):
                x = 134 + i * 26
                plano.dot(x, y - 6, 7, ocre)
                forma(
                    [(x - 10, y + 19), (x, y), (x + 10, y + 19)], [verde, cobre, azul, rojo][(i + j) % 4]
                )
            linea(118, y + 24, 233, y + 24, cobre, 3)
        for i in range(4):
            linea(251, 49 + 48 * i, 275, 49 + 48 * i, azul, 4)
        linea(275, 49, 275, 193, azul, 4)
    return plano.out()
