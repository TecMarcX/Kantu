"""Esquemas para leer y comparar textos bíblicos en Educación Religiosa de segundo de secundaria."""

from functools import lru_cache as recordar
from json import loads as cargar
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
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g08erb.json"
    return {
        int(ficha["id"][-2:]): ficha["diagram"] for ficha in cargar(ruta.read_text(encoding="utf-8"))
    }


def biblia8(clave):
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
    linea = plano.line
    punto = plano.dot
    flecha = plano.arrow

    def cuadro(x, y, ancho, alto, color, borde="none", grosor=2, radio=6):
        plano.box(x, y, ancho, alto, color, radio, borde, grosor)

    def rotulo(x, y, mensaje, color=tinta, ancho=265, tamano=18):
        plano.text(x, y, mensaje, tamano, color, True, ancho)

    lavanda = "#EEE7FC"

    def tarjeta(x, y, mensaje, ancho=128, color=cielo, borde=azul, tamano=18):
        cuadro(x - ancho / 2, y - 19, ancho, 38, color, borde, 2, 10)
        rotulo(x, y + 6, mensaje, tinta, ancho - 10, tamano)

    def pliego(x, y, marca, tono=azul):
        cuadro(x - 36, y - 39, 72, 78, marfil, tono, 3, 5)
        for i in range(3):
            linea(x - 19, y + 3 + i * 11, x + (11 if i == 2 else 19), y + 3 + i * 11, gris, 3)
        rotulo(x, y - 13, marca, tono, 64, 18)

    def parejas(a, b, c, d):
        for j, (u, v) in enumerate([(a, b), (c, d)]):
            y = 83 + 94 * j
            tarjeta(96, y, u, 116)
            flecha(162, y, 191, y, tinta, 4)
            tarjeta(258, y, v, 116, menta, verde)

    def tres(a, b, c):
        for i, (t, color, borde) in enumerate([(a, cielo, azul), (b, menta, verde), (c, marfil, cobre)]):
            y = 56 + i * 75
            if i:
                flecha(177, y - 48, 177, y - 25, tinta, 4)
            tarjeta(177, y, t, 235, color, borde, 20)

    def gota(x, y, r, color=azul):
        plano.path(
            f"M{x} {y-r*1.6} Q{x+r} {y-r*.14} {x+r} {y+r*.24} A{r} {r} 0 1 1 {x-r} {y+r*.24} Q{x-r} {y-r*.14} {x} {y-r*1.6}Z",
            color,
        )
        punto(x - r * 0.28, y + r * 0.45, r * 0.19, blanco)

    def corazon(x, y, r, color):
        plano.path(
            f"M{x} {y+r} C{x-r*2} {y-r*.38} {x-r*.78} {y-r*1.7} {x} {y-r*.66} C{x+r*.78} {y-r*1.7} {x+r*2} {y-r*.38} {x} {y+r}Z",
            color,
        )

    def carta(x, y):
        cuadro(x - 56, y - 32, 112, 64, marfil, cobre, 3)
        linea(x - 50, y - 26, x, y + 7, cobre, 3)
        linea(x + 50, y - 26, x, y + 7, cobre, 3)
        punto(x, y + 7, 10, rojo)

    def pueblo(x, y):
        for j in [-1, 1, 0]:
            u = x + 45 * j
            v = y + (10 if j else 0)
            cuadro(u - 20, v - 49, 40, 49, [arena, cielo, menta][j + 1], tinta, 2)
            plano.path(f"M{u-23} {v-49}l23 -18l23 18Z", cobre)
            cuadro(u - 5, v - 23, 10, 23, tinta)

    def balanza(x, y):
        linea(x, y - 52, x, y + 45, tinta, 5)
        linea(x - 32, y + 46, x + 32, y + 46, tinta, 6)
        linea(x - 54, y - 39, x + 54, y - 39, tinta, 5)
        punto(x, y - 39, 6, amarillo)
        for i in [-1, 1]:
            u = x + 53 * i
            for j in [-1, 1]:
                linea(u, y - 39, u + j * 23, y + 9, gris, 2)
            plano.path(f"M{u-23} {y+9}q23 38 46 0Z", amarillo, cobre, 2)

    def persona(x, y, color=verde, r=13):
        punto(x, y, r, ocre)
        cuadro(x - r * 1.3, y + r + 4, r * 2.6, r * 1.9, color, radio=7)

    def luna(x, y):
        punto(x, y, 21, marfil)
        punto(x + 9, y - 6, 19, tinta)

    def arbol(x, y):
        linea(x, y - 56, x, y, cobre, 9)
        for dx, dy, tono in [(-18, -54, verde), (17, -50, verde), (0, -75, "#73AE34")]:
            punto(x + dx, y + dy, 27, tono)

    def brote(x, y):
        linea(x, y, x, y - 62, verde, 6)
        plano.path(f"M{x} {y-30}q-46 0 -44 -33q34 -2 44 33Z", verde)
        plano.path(f"M{x} {y-47}q42 0 48 -34q-45 1 -48 34Z", "#73AE34")

    def voces(x, y, tono=azul, signo="?"):
        cuadro(x - 26, y - 24, 52, 43, tono, radio=13)
        plano.path(f"M{x-13} {y+10} l-4 22 l19 -21 Z", tono)
        if signo == "…":
            for j in [-1, 0, 1]:
                punto(x + 11 * j, y, 3, blanco)
        else:
            rotulo(x, y + 5, signo, blanco, 36, 24)

    def comparacion(primero, segundo, dato1, dato2, idea):
        for x, nombre, detalle, c in [(103, primero, dato1, azul), (251, segundo, dato2, verde)]:
            pliego(x, 76, nombre, c)
            rotulo(x, 144, detalle, c, 138, 18)
            linea(x, 156, x, 173, gris, 3)
            linea(x, 173, 177, 173, gris, 3)
        linea(177, 173, 177, 190, gris, 3)
        tarjeta(177, 208, idea, 252, marfil, cobre)

    def montes():
        plano.path("M36 170 L112 64 L156 117 L210 37 L319 170 Z", cielo, azul, 3)
        plano.path("M183 74 L210 37 L240 74 L221 66 L207 76 L198 65 Z", blanco, azul, 2)

    def oveja(x, y):
        for j in [-1, 1]:
            linea(x + 17 * j, y + 9, x + 17 * j, y + 29, tinta, 5)
        for u, v in [(-20, 0), (-7, -12), (9, -12), (20, 0), (4, 11), (-9, 10)]:
            punto(x + u, y + v, 15, arena)
        punto(x + 29, y, 15, tinta)
        punto(x + 34, y - 3, 2.7, blanco)

    def vasija(x, y, r, color):
        plano.path(
            f"M{x-r/2} {y-r*1.15} V{y-r/2} Q{x-r*1.6} {y} {x-r*.65} {y+r} H{x+r*.65} Q{x+r*1.6} {y} {x+r/2} {y-r/2} V{y-r*1.15} Z",
            color,
            cobre,
            3,
        )
        linea(x - r * 0.65, y - r * 1.15, x + r * 0.65, y - r * 1.15, cobre, 7)
        linea(x - r * 0.7, y + r * 0.33, x + r * 0.7, y + r * 0.33, cobre, 3)

    def pan(x, y):
        plano.oval(x, y, 25, 14, ocre)
        for i in [-1, 0, 1]:
            linea(x + i * 11 - 3, y - 4, x + i * 11 + 1, y + 4, marfil, 3)

    if numero == 1:
        persona(67, 94, azul, 17)
        voces(75, 54, azul, "…")
        flecha(109, 102, 140, 102, verde)
        for j, x in enumerate([181, 272]):
            cuadro(x - 26, 61, 52, 91, marfil, cobre, 2)
            for y in (59, 153):
                linea(x - 30, y, x + 30, y, cobre, 8)
            for i in range(3 + j * 2):
                linea(x - 14, 79 + 13 * i, x + 14, 79 + 13 * i, azul, 3)
        rotulo(69, 194, "Voz")
        rotulo(181, 194, "Rollo 1")
        rotulo(272, 194, "Rollo 2")
    elif numero == 2:
        for i in range(4):
            voces(67 + 72 * i, 71, azul, "?")
        flecha(177, 113, 177, 146, verde)
        tarjeta(177, 185, "Petición y confianza", 225, menta, verde, 20)
    elif numero == 3:
        cuadro(43, 39, 268, 94, tinta)
        for x, y in [(80, 82), (127, 58), (217, 62), (275, 97)]:
            plano.star(x, y, 10, amarillo)
        luna(259, 68)
        voces(169, 105, violeta, "Yo")
        pueblo(174, 212)
    elif numero == 4:
        for i, (a, b) in enumerate([("Buscar", "Perder"), ("Callar", "Hablar"), ("Llorar", "Reír")]):
            y = 62 + i * 70
            tarjeta(94, y, a, 119)
            linea(164, y, 190, y, gris, 4)
            tarjeta(259, y, b, 119, menta, verde)
    elif numero == 5:
        for i, nombre in enumerate(["Cielos", "Tierra", "Astros"]):
            y = 61 + 69 * i
            tarjeta(91, y, nombre, 104, cielo, azul)
            flecha(151, y, 183, y, verde, 4)
            tarjeta(252, y, "Estribillo", 124, marfil, cobre, 16)
    elif numero == 6:
        for fila in range(4):
            for j in range(4 - fila):
                punto(60 + fila * 13 + 26 * j, 86 + fila * 24, 12, violeta)
        linea(96, 67, 111, 45, verde, 7)
        plano.oval(80, 52, 21, 9, verde)
        flecha(146, 112, 176, 112, cobre, 4)
        balanza(255, 122)
        rotulo(100, 210, "Frutos", violeta)
        rotulo(252, 210, "Justicia", cobre)
    elif numero == 7:
        for j, c in enumerate([rojo, ocre, amarillo, verde, azul, violeta]):
            r = 122 - 12 * j
            plano.path(f"M{177-r} 166 A{r} {r} 0 0 1 {177+r} 166", "none", c, 10)
        for x in [68, 105, 142]:
            persona(x, 180, verde, 12)
        oveja(247, 193)
    elif numero == 8:
        gota(84, 109, 27)
        persona(173, 104, violeta, 20)
        voces(176, 54, violeta, "…")
        plano.path("M217 132 Q264 84 312 132 Q264 180 217 132Z", cielo, azul, 3)
        punto(265, 132, 13, azul)
        rotulo(77, 207, "Fuente", azul, 86)
        rotulo(173, 207, "Agar", violeta, 80)
        rotulo(266, 207, "Mirada", azul, 86)
    elif numero == 9:
        for i, n in enumerate([50, 45, 40, 30, 20, 10]):
            x = 60 + 46 * i
            cuadro(x - 17, 194 - 2.45 * n, 34, 2.45 * n, azul if i < 3 else verde, radio=4)
            rotulo(x, 184 - 2.45 * n, n, tinta, 39, 19)
        linea(37, 195, 311, 195, tinta, 3)
        rotulo(178, 226, "Cantidades propuestas")
    elif numero == 10:
        persona(72, 100, azul, 18)
        flecha(108, 123, 158, 123, verde, 5)
        for j in range(3):
            persona(193 + 47 * j, 105, [verde, azul, violeta][j], 15)
        rotulo(72, 194, "Moisés", azul, 100)
        rotulo(241, 194, "El pueblo", verde, 140)
    elif numero == 11:
        cuadro(31, 48, 135, 133, marfil)
        cuadro(184, 48, 135, 133, menta)
        plano.path("M35 154 Q90 114 162 158 V177 H35 Z", arena)
        gota(99, 98, 13)
        brote(252, 162)
        rotulo(99, 211, "Desierto", cobre)
        rotulo(252, 211, "Tierra fértil", verde)
    elif numero == 12:
        comparacion("Dt 30", "Rm 10", "Mandamiento", "Fe en Cristo", "Boca y corazón")
    elif numero == 13:
        for i in range(3):
            persona(55 + 35 * i, 118, verde, 11)
        voces(91, 62, verde, "?")
        flecha(145, 130, 187, 130, azul)
        plano.path("M208 86 L231 113 L252 77 L273 113 L300 86 L288 154 H218 Z", amarillo, cobre, 3)
        rotulo(93, 199, "Ancianos", verde)
        rotulo(251, 199, "Un rey", cobre)
    elif numero == 14:
        comparacion("1 Re 19", "Lc 9", "Trabajo real", "Comparación", "Arado y seguimiento")
    elif numero == 15:
        carta(98, 89)
        plano.path("M98 135 V178 H183", "none", azul, 4)
        flecha(143, 178, 187, 178, azul, 5)
        pueblo(245, 173)
        rotulo(98, 48, "Jerusalén", cobre)
        rotulo(247, 218, "Babilonia", verde)
    elif numero == 16:
        for y in [75, 105, 135, 165]:
            for x in [43, 123]:
                plano.path(f"M{x} {y} q12 -13 22 0 t22 0", "none", azul, 5)
        flecha(104, 167, 104, 60, verde, 5)
        cuadro(191, 48, 126, 132, marfil)
        plano.path("M292 59 Q222 73 261 106 T215 172", "none", azulino, 13)
        gota(225, 97, 17)
        rotulo(102, 218, "Paso por el mar", azul, 143)
        rotulo(254, 218, "Agua en tierra", cobre, 136)
    elif numero == 17:
        plano.path("M38 70 Q177 261 316 70 L316 170 L38 170 Z", menta)
        for i in range(5):
            persona(83 + 47 * i, 109 if i % 2 == 0 else 84, [verde, azul][i % 2], 12)
        for y in [42, 59]:
            linea(128, y, 226, y, azulino, 4)
        rotulo(177, 210, "Recobrar la esperanza", verde)
    elif numero == 18:
        linea(81, 167, 85, 101, verde, 9)
        linea(85, 101, 126, 132, verde, 8)
        linea(88, 127, 56, 97, verde, 6)
        cuadro(218, 127, 62, 43, arena, cobre)
        linea(249, 127, 249, 106, tinta, 5)
        plano.path("M249 111 Q212 105 250 41 Q278 104 249 111 Z", amarillo, cobre, 2)
        rotulo(85, 210, "Caña", verde)
        rotulo(248, 210, "Mecha", cobre)
    elif numero == 19:
        plano.path("M42 212 L148 58 L207 58 L312 212 Z", marfil, cobre, 3)
        flecha(177, 187, 177, 77, verde, 6)
        voces(88, 75, azul, "…")
        rotulo(177, 235, "Preparar el camino")
    elif numero == 20:
        linea(97, 115, 231, 182, cobre, 10)
        linea(257, 115, 124, 182, cobre, 10)
        plano.path("M74 93 H280 L248 142 H107 Z", arena, cobre, 3)
        for i in range(8):
            linea(102 + 21 * i, 96, 85 + 23 * i, 77 - 6 * (i % 2), ocre, 5)
        for j in range(-2, 3):
            linea(177 + j * 17, 60 + abs(j) * 2, 177 + j * 29, 34 + abs(j) * 7, ocre, 5)
        rotulo(177, 224, "Un detalle que se repite")
    elif numero == 21:
        plano.star(178, 66, 28, amarillo)
        tarjeta(87, 140, "Jerusalén", 117)
        flecha(153, 140, 198, 140, verde, 5)
        tarjeta(268, 140, "Belén", 110, menta, verde)
        plano.path("M270 167 V207 H110", "none", violeta, 4)
        flecha(112, 207, 59, 207, violeta, 4)
        rotulo(170, 195, "Otra ruta", violeta)
    elif numero == 22:
        cuadro(36, 42, 99, 117, tinta)
        luna(83, 93)
        flecha(150, 118, 184, 118, verde)
        pueblo(257, 146)
        rotulo(84, 202, "Madrugada", tinta, 109)
        rotulo(257, 202, "Aldeas", verde)
    elif numero == 23:
        cuadro(36, 49, 116, 102, tinta)
        luna(84, 86)
        voces(130, 133, violeta, "?")
        for i in range(3):
            y = 75 + 34 * i
            plano.path(f"M189 {y} h83 q35 0 18 -18 q-14 -12 -17 0", "none", verde, 5)
        rotulo(95, 205, "Visita nocturna", tinta, 136)
        rotulo(250, 205, "Viento", verde)
    elif numero == 24:
        cuadro(50, 55, 104, 119, cielo, azul, 2)
        cuadro(75, 89, 55, 56, arena, cobre, 2, 1)
        for x in [85, 101, 117]:
            for y in [85, 140]:
                linea(x, y, x + 3, y + 9, cobre, 3)
        vasija(251, 119, 50, arena)
        rotulo(101, 210, "Remiendo", azul)
        rotulo(253, 210, "Recipiente", cobre)
    elif numero == 25:
        punto(72, 160, 8, cobre)
        flecha(97, 146, 158, 115, verde)
        arbol(239, 175)
        for j in range(2):
            x = 187 + 80 * j
            plano.path(f"M{x-16} 53 q10 -1 16 10 q7 -12 16 -10", "none", tinta, 4)
        rotulo(82, 209, "Grano", cobre)
        rotulo(239, 209, "Ramas", verde)
    elif numero == 26:
        for j, x in enumerate([68, 173, 278]):
            persona(x, 82, azul if j < 2 else verde, 15)
            if j < 2:
                flecha(x, 143, x, 204, gris, 5)
            else:
                linea(x, 143, x, 169, verde, 5)
                flecha(x, 169, 234, 169, verde, 5)
        corazon(209, 169, 14, rojo)
        rotulo(120, 45, "Pasan de largo", gris, 163)
        rotulo(270, 45, "Se acerca", verde, 116)
    elif numero == 27:
        oveja(173, 71)
        for x, nombre, detalle, c in [
            (98, "Mateo", "Los pequeños", azul),
            (252, "Lucas", "Conversión", verde),
        ]:
            flecha(174, 111, x, 144, c, 4)
            rotulo(x, 179, nombre, c, 126, 20)
            rotulo(x, 207, detalle, tinta, 138)
    elif numero == 28:
        for x, alto, ancho in [(85, 54, 66), (246, 93, 118)]:
            cuadro(x - ancho / 2, 186 - alto, ancho, alto, arena, cobre, 2)
            plano.path(f"M{x-ancho/2-6} {186-alto} L{x} {151-alto} L{x+ancho/2+6} {186-alto} Z", cobre)
            cuadro(x - 12, 149, 24, 37, cobre)
        flecha(133, 144, 172, 144, verde)
        voces(126, 58, violeta, "?")
        rotulo(178, 219, "¿Para quién quedará?")
    elif numero == 29:
        for i, x in enumerate([98, 253]):
            persona(x, 134, azul if i == 0 else verde, 16)
            voces(x, 72, azul if i == 0 else verde, "…")
            rotulo(x, 222, ["Comparación", "Petición"][i], tinta, 143)
    elif numero == 30:
        pan(78, 82)
        gota(177, 79, 16)
        cuadro(244, 60, 51, 51, arena, cobre)
        punto(284, 86, 4, cobre)
        for x in [78, 177, 270]:
            linea(x, 127, x, 152, gris, 3)
        linea(78, 152, 270, 152, gris, 3)
        corazon(177, 184, 22, rojo)
        rotulo(177, 230, "Ayuda reconocida", tinta)
    elif numero == 31:
        plano.oval(177, 140, 127, 64, cielo)
        for x, y, c in [
            (80, 121, azul),
            (101, 150, azul),
            (255, 150, verde),
            (277, 121, verde),
            (177, 107, violeta),
        ]:
            persona(x, y, c, 13)
        voces(177, 53, violeta, "?")
        rotulo(177, 228, "Atención en la persona")
    elif numero == 32:
        for x, nombre, cantidad, c in [
            (101, "2 Reyes", "20 panes", azul),
            (254, "Juan", "5 panes", verde),
        ]:
            rotulo(x, 55, nombre, c, 126, 20)
            pan(x, 94)
            rotulo(x, 142, cantidad, c, 132)
            flecha(x, 151, 177, 181, c, 4)
        tarjeta(177, 207, "En ambos sobra", 219, marfil, cobre)
    elif numero == 33:
        cuadro(33, 45, 285, 134, tinta)
        luna(75, 82)
        plano.path("M90 111 L126 155 H235 L265 111 Z", arena, cobre, 3)
        for i in range(4):
            persona(132 + i * 32, 81, [azul, verde][i % 2], 8)
        for j in range(2):
            plano.path(f"M39 {151+j*18} q17 -15 34 0" + (" t34 0" * 7), "none", azulino, 5)
        rotulo(176, 214, "Miedo y reconocimiento")
    elif numero == 34:
        pareceres = ["Juan", "Elías", "Profeta"]
        for i, v in enumerate(pareceres):
            x = 79 + 98 * i
            tarjeta(x, 62, v, 94, cielo, azul, 16)
            flecha(x, 96, 177, 148, gris, 3)
        tarjeta(177, 178, "Pedro dice «Mesías»", 224, menta, verde)
        rotulo(177, 226, "Después hay desacuerdo", cobre)
    elif numero == 35:
        montes()
        for j, x in enumerate([116, 177, 238]):
            persona(x, 127, [azul, violeta, verde][j], 11)
        for i in range(3):
            punto(137 + i * 29, 61 - (i == 1) * 9, 24, lavanda)
        rotulo(167, 62, "Voz", violeta, 65, 19)
        rotulo(176, 214, "Escuchar al Hijo", tinta)
    elif numero == 36:
        parejas("Pregunta", "¿Culpa?", "Testigo", "Responde")
    elif numero == 37:
        vasija(176, 80, 35, arena)
        for x, t, c in [(97, "Valor de venta", azul), (257, "Memoria", verde)]:
            flecha(177, 128, x, 166, c, 4)
            rotulo(x, 205, t, c, 150)
    elif numero == 38:
        cuadro(40, 35, 271, 95, tinta)
        luna(87, 83)
        for i in range(3):
            x = 153 + 53 * i
            plano.star(x, 68, 10, amarillo)
            rotulo(x, 108, i + 1, blanco, 37, 20)
        rotulo(177, 163, "Tres regresos", gris)
        tarjeta(176, 207, "Llega la hora", 195, menta, verde)
    elif numero == 39:
        pliego(89, 91, "Sal 31")
        pliego(264, 91, "Lc 23", verde)
        flecha(135, 91, 208, 91, azul, 5)
        rotulo(177, 166, "Lenguaje de confianza", gris)
        tarjeta(177, 209, "Lucas añade «Padre»", 238, menta, verde)
    elif numero == 40:
        comparacion("Mc 16", "Mt 28", "Silencio", "Anuncio", "Rumbo a Galilea")
    elif numero == 41:
        tres("Petición de Tomás", "Invitación de Jesús", "Respuesta verbal")
    elif numero == 42:
        comparacion("Jn 14", "Flp 2", "Diálogo", "Carta", "Jesús revela al Padre")
    else:
        raise ValueError("Ficha de lectura sin esquema")
    return plano.out()
