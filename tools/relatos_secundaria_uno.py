"""Esquemas para leer y comparar textos bíblicos en Educación Religiosa de primero de secundaria."""

from functools import lru_cache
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


@lru_cache(maxsize=1)
def _diagramas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g07erb.json"
    return {
        int(ficha["id"][-2:]): ficha["diagram"] for ficha in cargar(ruta.read_text(encoding="utf-8"))
    }


def relatos7(clave):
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
    linea = plano.line
    punto = plano.dot
    flecha = plano.arrow

    def cuadro(x, y, ancho, alto, color, borde="none", grosor=2, radio=6):
        plano.box(x, y, ancho, alto, color, radio, borde, grosor)

    def rotulo(x, y, mensaje, color=tinta, ancho=265, tamano=18):
        plano.text(x, y, mensaje, tamano, color, True, ancho)

    lavanda = "#EEE7FC"
    rosas = "#FFE7DC"

    def tarjeta(x, y, mensaje, ancho=128, color=cielo, borde=azul, tamano=18):
        cuadro(x - ancho / 2, y - 19, ancho, 38, color, borde, 2, 10)
        rotulo(x, y + 6, mensaje, tinta, ancho - 10, tamano)

    def pliego(x, y, marca, tono=azul):
        cuadro(x - 32, y - 39, 64, 78, marfil, tono, 3, 5)
        for i in range(3):
            linea(x - 19, y + 3 + i * 11, x + (11 if i == 2 else 19), y + 3 + i * 11, gris, 3)
        rotulo(x, y - 13, marca, tono, 56, 18)

    def unir(a, b, c, invertido=False):
        for x in (103, 251):
            if invertido:
                flecha(177, 112, x, 154, verde, 4)
            else:
                flecha(x, 97, 177, 139, verde, 4)
        y = 185 if invertido else 65
        tarjeta(103, y, a, 137)
        tarjeta(251, y, b, 137, menta, verde)
        tarjeta(177, 70 if invertido else 183, c, 218, marfil, cobre, 22)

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

    if numero == 1:
        pliego(91, 76, "Lc")
        pliego(265, 76, "Hch", verde)
        flecha(94, 126, 142, 166, azul, 4)
        flecha(261, 126, 212, 166, verde, 4)
        tarjeta(177, 196, "Teófilo", 172, marfil, cobre, 21)
    elif numero == 2:
        for i, t in enumerate(["Abrahán", "David", "Destierro", "Cristo"]):
            y = 48 + i * 56
            if i:
                linea(90, y - 39, 90, y - 16, gris, 3)
                rotulo(57, y - 21, "14", verde, 42, 17)
            punto(90, y, 11, amarillo if i == 2 else azul)
            plano.text(117, y + 7, t, 22, tinta, True, 190, "start")
        rotulo(244, 83, "generaciones", verde, 145, 16)
    elif numero == 3:
        for i, x in enumerate([62, 282]):
            punto(x, 78, 17, amarillo, cobre, 2)
        flecha(91, 78, 249, 78, cobre, 5)
        rotulo(177, 55, "Día tras día", cobre)
        cuadro(36, 116, 282, 107, tinta)
        luna(69, 168)
        luna(281, 168)
        flecha(100, 168, 244, 168, amarillo, 5)
        rotulo(177, 206, "Noche tras noche", blanco)
    elif numero == 4:
        rotulo(177, 41, "¿Qué riesgo se evita?")
        for i, (a, b) in enumerate([("Versículo 4", "Imitar"), ("Versículo 5", "Creerse sabio")]):
            x = 103 + i * 148
            tarjeta(x, 84, a, 129)
            flecha(x, 115, x, 149, gris, 4)
            tarjeta(x, 181, b, 137, marfil, cobre)
    elif numero == 5:
        for i, (x, t) in enumerate([(78, "Pablo"), (176, "Silvano"), (274, "Timoteo")]):
            persona(x, 49, [azul, verde, violeta][i], 10)
            rotulo(x, 100, t, tinta, 89, 17)
        carta(177, 150)
        rotulo(177, 221, "A Tesalónica", verde, 256, 23)
    elif numero == 6:
        unir("Mateo 6", "Lucas 11", "Pan y perdón")
    elif numero == 7:
        for j in range(2):
            if j == 0:
                rotulo(177, 46, "Días que se corresponden", tinta)
            for i in range(3):
                x = 88 + i * 89
                if j:
                    linea(x, 100, x, 142, gris, 2)
                punto(x, 82 + j * 79, 19, [azul, verde][j])
                rotulo(x, 89 + j * 79, str(i + 3 * j + 1), blanco, 33, 21)
        rotulo(177, 219, "Día 7 · Descanso", cobre)
    elif numero == 8:
        arbol(177, 147)
        linea(58, 147, 296, 147, verde, 4)
        for x in (104, 251):
            brote(x, 146)
        tarjeta(104, 194, "Cultivar", 130, menta, verde)
        tarjeta(251, 194, "Guardar", 130, marfil, cobre)
    elif numero == 9:
        cuadro(35, 27, 283, 92, tinta)
        luna(88, 72)
        for x, y in [(149, 70), (214, 49), (239, 89), (291, 61)]:
            plano.star(x, y, 13)
        plano.path("M125 191L113 138L147 160L177 130L207 160L241 138L229 191Z", amarillo, cobre, 3)
        linea(126, 182, 228, 182, cobre, 3)
        rotulo(177, 224, "Corona de dignidad", tinta)
    elif numero == 10:
        tres("¿Dónde estás?", "Miedo y escondite", "Acción reconocida")
    elif numero == 11:
        for i, t in enumerate(["Babel", "Jerusalén"]):
            y = 84 + 100 * i
            rotulo(92, y + 5, t, tinta, 118)
            if i == 0:
                punto(183, y, 10, cobre)
                for v in [-21, 21]:
                    flecha(202, y, 288, y + v, cobre, 4)
            else:
                for v in [-21, 21]:
                    flecha(173, y + v, 276, y, verde, 4)
                punto(295, y, 10, verde)
        rotulo(238, 43, "Dispersión", cobre, 170)
        rotulo(238, 227, "Comprensión", verde, 170)
    elif numero == 12:
        balanza(123, 114)
        punto(70, 117, 4, rojo)
        gota(257, 112, 29)
        rotulo(122, 209, "Un grano", tinta, 124)
        rotulo(257, 209, "Rocío", azul, 99)
    elif numero == 13:
        parejas("Abrán", "Abrahán", "Saray", "Sara")
    elif numero == 14:
        tres("Clamor del pueblo", "Alianza recordada", "Moisés, enviado")
    elif numero == 15:
        for i, c in enumerate([verde, rojo, amarillo]):
            plano.fruit(129 + i * 49, 96, 29, c)
        plano.path("M78 104H276L242 177H112Z", arena, cobre, 3)
        for y in [123, 141, 159]:
            linea(78 + (y - 104) * 0.47, y, 276 - (y - 104) * 0.47, y, cobre, 2)
        for j in [-1, 0, 1]:
            linea(177 + j * 48, 109, 177 + j * 39, 172, cobre, 3)
        rotulo(177, 215, "Frutos que hacen memoria")
    elif numero == 16:
        for i in range(7):
            x = 58 + 39 * i
            punto(x, 87, 17, verde if i == 6 else azul)
            rotulo(x, 94, str(i + 1), blanco, 29, 19)
        linea(44, 124, 268, 124, azul, 3)
        rotulo(155, 157, "Trabajo", azul, 189)
        flecha(292, 118, 292, 177, verde, 4)
        rotulo(224, 208, "Descanso", verde, 154, 21)
    elif numero == 17:
        cuadro(54, 57, 246, 120, menta, verde, 3)
        cuadro(89, 82, 176, 69, arena, cobre, 2)
        for i in range(5):
            linea(104 + 36 * i, 93, 104 + 36 * i, 140, cobre, 4)
        rotulo(177, 40, "Campo visto de arriba")
        flecha(83, 206, 83, 164, verde, 4)
        rotulo(201, 215, "Borde reservado", verde, 190, 18)
    elif numero == 18:
        rotulo(177, 47, "Lugar de oración")
        cuadro(97, 67, 160, 83, marfil, cobre, 3, 1)
        cuadro(149, 96, 56, 54, cobre, radio=1)
        for i in [112, 225]:
            cuadro(i, 83, 16, 67, arena, cobre, 2, 2)
        for j in range(3):
            linea(92 - 10 * j, 150 + j * 7, 262 + 10 * j, 150 + j * 7, gris, 4)
        flecha(44, 202, 96, 173, verde, 4)
        rotulo(186, 216, "Desde otro pueblo", verde, 200, 18)
    elif numero == 19:
        persona(177, 103, azul, 19)
        plano.path("M66 102 Q85 180 174 183 Q269 180 288 102", "none", verde, 15)
        corazon(177, 53, 18, rojo)
        rotulo(177, 222, "Un pueblo como un hijo")
    elif numero == 20:
        cuadro(41, 42, 269, 142, menta)
        plano.path("M61 100 Q121 159 173 100 T294 111", "none", azul, 26)
        for x, y in [(93, 121), (130, 119), (196, 82), (251, 78)]:
            linea(x, y, x + 14, y - 1, blanco, 3)
        rotulo(177, 219, "Un cauce continuo", azul, 235, 20)
    elif numero == 21:
        for j in range(3):
            for i in range(j + 1):
                gota(77 + 59 * j, 95 + 33 * i - 14 * j, 10, ocre)
        rotulo(279, 104, "?", cobre, 60, 48)
        flecha(79, 165, 266, 165, verde, 5)
        rotulo(87, 206, "¿Cuánto?", cobre, 115, 19)
        rotulo(246, 206, "¿Cómo vivir?", verde, 139, 19)
    elif numero == 22:
        cuadro(71, 144, 65, 37, cobre)
        brote(104, 143)
        balanza(238, 115)
        rotulo(103, 214, "Retoño", verde, 108)
        rotulo(240, 214, "Justicia", cobre, 121)
    elif numero == 23:
        rotulo(177, 59, "Imagen del corazón")
        corazon(95, 126, 38, gris)
        corazon(259, 126, 38, rojo)
        flecha(145, 126, 205, 126, verde, 4)
        rotulo(95, 207, "Piedra", gris, 110)
        rotulo(259, 207, "Carne", rojo, 110)
    elif numero == 24:
        pueblo(177, 111)
        rotulo(177, 154, "Belén", cobre, 123, 22)
        tarjeta(103, 203, "Miqueas 5", 136)
        tarjeta(251, 203, "Mateo 2", 136, menta, verde)
    elif numero == 25:
        for i, t in enumerate(["Ana", "María"]):
            x = 107 + 141 * i
            rotulo(x, 50, t, [azul, verde][i], 100, 21)
            flecha(x, 165, x, 79, [azul, verde][i], 8)
            linea(x - 30, 177, x + 30, 177, gris, 3)
        rotulo(177, 218, "Cambios de posición")
    elif numero == 26:
        rotulo(177, 52, "Galilea", cobre, 160, 23)
        for j, grupo_fila in enumerate(
            [("Anuncios", "Tiempo", "Reino"), ("Respuestas", "Cambiar", "Confiar")]
        ):
            y = 89 + j * 79
            rotulo(177, y, grupo_fila[0], tinta)
            for i, accion in enumerate(grupo_fila[1:]):
                tarjeta(106 + 142 * i, y + 33, accion, 131, [cielo, menta][j], [azul, verde][j])
    elif numero == 27:
        rotulo(177, 54, "Mateo 5", tinta, 183, 21)
        for i in range(8):
            x = 51 + 36 * i
            cuadro(x - 16, 101, 32, 43, azul if i in (0, 7) else verde)
            rotulo(x, 128, str(i + 3), blanco, 28, 18)
        plano.path("M51 92V75H303V92", "none", azul, 3)
        plano.path("M87 154V170H267V154", "none", verde, 3)
        rotulo(177, 201, "Seis versículos interiores", verde)
        rotulo(177, 229, "Dos extremos en presente", azul)
    elif numero == 28:
        unir("Dt 6", "Lv 19", "Marcos 12")
    elif numero == 29:
        tarjeta(98, 128, "Juan", 104)
        tarjeta(256, 128, "Jesús", 104, menta, verde)
        flecha(101, 84, 253, 84, azul, 4)
        flecha(253, 172, 101, 172, verde, 4)
        rotulo(177, 60, "Llevan la pregunta", azul)
        rotulo(177, 208, "Encargo de contar", verde)
    elif numero == 30:
        cuadro(43, 56, 148, 110, menta, verde, 3)
        for x, y in [(72, 92), (126, 103), (100, 131), (157, 140), (257, 90), (278, 135)]:
            plano.oval(x, y, 19, 12, arena)
            punto(x + 15, y - 6, 8, cobre)
            for j in [-8, 8]:
                linea(x + j, y + 10, x + j, y + 16, cobre, 3)
        rotulo(117, 204, "Un redil", verde, 137)
        rotulo(259, 204, "Otras ovejas", cobre, 132)
    elif numero == 31:
        unir("Gramática", "Título en Juan", "Verbo", True)
    elif numero == 32:
        unir("Profetas", "Hijo", "Dios habla", True)
    elif numero == 33:
        carta(177, 125)
        rotulo(177, 54, "Tradición recibida", azul)
        flecha(76, 67, 111, 103, azul, 4)
        flecha(235, 152, 276, 183, verde, 4)
        rotulo(177, 214, "Carta a Corinto", verde)
    elif numero == 34:
        for j in range(5):
            for i in range(3):
                marcado = (j, i) in [(0, 0), (2, 1), (4, 2)]
                punto(
                    61 + 31 * j,
                    79 + 43 * i,
                    11,
                    verde if marcado else cielo,
                    verde if marcado else azulino,
                    2,
                )
        flecha(208, 122, 237, 122, verde, 5)
        pliego(280, 122, "Jn", verde)
        rotulo(177, 217, "Seleccionar con un propósito")
    elif numero == 35:
        arbol(177, 144)
        linea(103, 145, 251, 145, cobre, 3)
        for x in [103, 251]:
            linea(x, 145, x, 167, cobre, 3)
        tarjeta(103, 192, "Génesis 17", 138)
        tarjeta(251, 192, "Gálatas 3", 138, menta, verde)
    elif numero == 36:
        rotulo(177, 49, "Una ciudad renovada")
        punto(224, 110, 36, amarillo)
        pueblo(177, 167)
        linea(68, 181, 286, 181, verde, 4)
        rotulo(177, 220, "Jerusalén", azul, 191, 22)
    return plano.out()
