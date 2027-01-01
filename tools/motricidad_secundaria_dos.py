"""Esquemas de movimientos, tiempos y roles para Educación Física de segundo de secundaria."""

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
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g08efm.json"
    return {
        int(ficha["id"][-2:]): ficha["diagram"] for ficha in cargar(ruta.read_text(encoding="utf-8"))
    }


def motriz8(clave):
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

    lila = "#EEE9FC"

    def pausa(x, y, color=cobre):
        for i in [-1, 1]:
            linea(x + 5 * i, y - 10, x + 5 * i, y + 10, color, 6)

    def palma(x, y, radio=1, abierta=True, color=ocre):
        plano.oval(x, y, 18 * radio, 19 * radio, color)
        for i, d in enumerate([-13, -4, 5, 14]):
            fin = ([35, 41, 38, 30] if abierta else [15, 17, 17, 15])[i]
            linea(
                x + radio * d,
                y - 6 * radio,
                x + d * (1.42 if abierta else 1) * radio,
                y - fin * radio,
                color,
                7 * radio,
            )
        linea(
            x - 10 * radio,
            y + 9 * radio,
            x - (26 if abierta else 17) * radio,
            y - 11 * radio,
            color,
            9 * radio,
        )
        cuadro(x - 12 * radio, y + 15 * radio, 24 * radio, 10 * radio, azul, radio=2)

    def eje(y, maximo, inicio=0, base=44, ancho=266):
        sitio = lambda i: base + (i - inicio) * ancho / (maximo - inicio)
        linea(base, y, base + ancho, y, gris, 3)
        for i in range(inicio, maximo + 1):
            x = sitio(i)
            linea(x, y - 6, x, y + 6, gris, 3)
            rotulo(x, y + 27, i, gris, 23, 17)
        return sitio

    def cuadricula(columnas, filas, franja=0):
        paso = min(238 / columnas, 159 / filas)
        izq = 187 - paso * columnas / 2
        arriba = 140 - paso * filas / 2
        for i in range(columnas):
            rotulo(izq + (i + 0.5) * paso, arriba - 12, i + 1, gris, 25)
            for j in range(filas):
                cuadro(
                    izq + i * paso,
                    arriba + j * paso,
                    paso - 2,
                    paso - 2,
                    arena if j == franja - 1 else cielo,
                    radio=2,
                )
        for j in range(filas):
            rotulo(izq - 16, arriba + (j + 0.5) * paso + 5, j + 1, gris, 25)
        return lambda i, j: (izq + (i - 0.5) * paso, arriba + (j - 0.5) * paso)

    def pulsos(y, colores, orden=1, ancho=266, izq=44):
        paso = ancho / len(colores)
        for i, c in enumerate(colores):
            x = izq + i * paso
            cuadro(x, y, paso - 3, 39, c, radio=4)
            rotulo(x + (paso - 3) / 2, y + 26, i + orden, tinta, paso - 5, 18)
        return lambda i: izq + (i - orden + 0.5) * paso - 1.5

    def vertical(x, y, color):
        linea(x, y - 22, x, y + 22, color, 6)

    if numero == 1:
        for i, palabra in enumerate(["Esperar", "Indicar", "Volver"]):
            x = 80 + 97 * i
            cuadro(x - 41, 48, 82, 122, [cielo, menta, cielo][i])
            if i == 1:
                punto(x, 66, 9, verde)
                flecha(x, 132, x, 87, verde, 6)
            else:
                palma(x, 120, 0.88, False)
            linea(x - 26, 146, x + 26, 146, gris, 5)
            rotulo(x, 206, palabra, tinta, 91)
    elif numero == 2:
        cuadro(67, 43, 227, 173, cielo, azul, 3, 18)
        cuadro(132, 136, 88, 68, menta, verde, 2, 15)
        linea(146, 168, 206, 168, verde, 23)
        punto(176, 161, 23, ocre, tinta, 2)
        for x, y, c in [(176, 70, azul), (260, 135, cobre)]:
            punto(x, y, 16, c)
        flecha(176, 130, 176, 97, azul, 4)
        flecha(210, 151, 234, 139, cobre, 4)
        rotulo(176, 237, "Vista superior", gris)
    elif numero == 3:
        for i, (x, y, c, valor) in enumerate(
            [(68, 91, azul, 1), (177, 160, verde, 2), (286, 91, amarillo, 3)]
        ):
            punto(x, y, 29, c)
            rotulo(x, y + 7, valor, tinta if i == 2 else blanco, 40, 23)
        flecha(100, 110, 145, 140, azul)
        flecha(209, 140, 254, 110, verde)
        rotulo(177, 220, "Centro", verde)
    elif numero == 4:
        cuadro(162, 49, 141, 147, menta, radio=14)
        x = eje(163, 8, 4, 45, 256)
        for i, j, c, y in [(4, 6, azul, 85), (6, 7, verde, 119)]:
            punto(x(i), y, 7, c)
            flecha(x(i), y, x(j), y, c)
            rotulo((x(i) + x(j)) / 2, y - 14, "+" + str(j - i), c)
        punto(x(7), 163, 9, cobre)
        rotulo(229, 225, "Meta de 6 a 8", verde)
    elif numero == 5:
        for i, x in enumerate([77, 219]):
            r = x + [23, 9][i]
            a = x + [2, 5][i]
            linea(x, 56, r, 114, azul, 18)
            linea(r, 114, a, 171, verde, 17)
            linea(a, 171, a + 34, 176, tinta, 13)
            for u, v in [(r, 114), (a, 171)]:
                punto(u, v, 9, amarillo, tinta, 2)
        flecha(137, 102, 177, 102, cobre, 4)
        linea(37, 186, 308, 186, gris)
        rotulo(176, 221, "Rodilla y tobillo", gris)
    elif numero == 6:
        cuadro(34, 45, 126, 132, marfil)
        cuadro(182, 45, 136, 132, cielo)
        for x in [96, 278]:
            plano.star(x, 91, 21, cobre)
        palma(96, 127, 0.67, False)
        palma(219, 136, 0.67, False)
        flecha(234, 117, 259, 98, verde, 4)
        rotulo(96, 210, "Estático", cobre)
        rotulo(250, 210, "Dinámico", azul)
    elif numero in (7, 10):
        if numero == 7:
            sitio = cuadricula(5, 3, 3)
            ruta = [(1, 1), (3, 2), (5, 3)]
        else:
            sitio = cuadricula(6, 4)
            ruta = [(2, 3), (4, 1), (6, 3)]
            linea(sitio(1, 1)[0] - 18, sitio(1, 1)[1], sitio(6, 1)[0] + 18, sitio(6, 1)[1], azul, 5)
        for a, b in zip(ruta, ruta[1:]):
            flecha(*sitio(*a), *sitio(*b), cobre, 4)
        for a in ruta:
            punto(*sitio(*a), 7, amarillo, cobre, 2)
    elif numero == 8:
        for y, k, c, nombre in [(95, 2, verde, "Verde"), (196, 6, azul, "Azul")]:
            x = eje(y, 8)
            rotulo(78, y - 40, nombre, c, 68)
            linea(x(k), y - 17, x(k + 2), y - 17, c, 12)
            for j in [k, k + 2]:
                punto(x(j), y - 17, 7, blanco, c, 3)
    elif numero == 9:
        linea(42, 168, 307, 168, tinta, 5)
        for x, c in [(64, cielo), (169, menta), (244, arena)]:
            punto(x, 143, 23, c, gris, 3)
        flecha(62, 86, 158, 86, azul)
        flecha(171, 86, 224, 86, verde)
        palma(290, 122, 0.95)
        rotulo(176, 211, "Avance que se reduce")
    elif numero == 11:
        for i, (x, nombre) in enumerate([(80, "Seguir"), (177, "Seguir"), (274, "Esperar")]):
            cuadro(x - 40, 53, 80, 109, [marfil, menta, lila][i])
            if i == 0:
                plano.star(x, 107, 32, cobre)
            elif i == 1:
                for j in [-1, 0, 1]:
                    vertical(x + 15 * j, 107, verde)
            else:
                punto(x, 107, 23, blanco, violeta, 5)
            rotulo(x, 199, nombre, tinta, 95)
    elif numero == 12:
        for y, nombre, claves, c in [(95, "A", [5, 6, 5], azul), (192, "B", [8, 7, 8], cobre)]:
            cuadro(157, y - 52, 79, 85, menta)
            x = eje(y, 8, 3, 78, 225)
            rotulo(45, y, nombre, tinta, 30, 23)
            for j, v in enumerate(claves):
                punto(x(v), y - 14 - (18 if j == 2 else 0), 8, c)
    elif numero == 13:
        for y, n, c in [(98, 5, violeta), (184, 3, verde)]:
            cuadro(42, y - 25, 270, 51, lila if n == 5 else menta)
            x = eje(y, 5, 1, 63, 228)
            punto(x(n), y, 12, c)
            if n == 3:
                flecha(x(3) + 17, y, x(5) - 5, y, c, 5)
        rotulo(178, 46, "La misma altura al final")
    elif numero == 14:
        for i, (n, c, t) in enumerate([(3, amarillo, "Sol"), (4, cielo, "Libre"), (5, violeta, "Luna")]):
            x = 77 + 99 * i
            cuadro(x - 40, 54, 80, 122, c if n == 4 else marfil)
            rotulo(x, 81, n, tinta, 60, 21)
            if n == 4:
                pausa(x, 126, azul)
            else:
                punto(x, 126, 23, c)
                if n == 5:
                    punto(x + 11, 118, 17, marfil)
            rotulo(x, 211, t)
    elif numero == 15:
        from math import pi, sin as seno, cos as coseno

        for radio, c, etiqueta, divisiones in [(80, verde, "4", 4), (160, azul, "8", 8)]:
            plano.path(f"M 76 {208-radio} A {radio} {radio} 0 0 1 {76+radio} 208", "none", c, 6)
            for j in range(divisiones + 1):
                angulo = j * pi / (2 * divisiones)
                punto(76 + radio * seno(angulo), 208 - radio * coseno(angulo), 6, blanco, c, 3)
            rotulo(76 + radio + 26, 198, etiqueta, c)
        punto(76, 208, 7, tinta)
        rotulo(119, 233, "Centro", gris)
    elif numero == 16:
        cuadro(64, 80, 203, 149, marfil, cobre, 2)
        cuadro(121, 71, 84, 21, cielo, azul, 3)
        cuadro(255, 119, 20, 75, menta, verde, 3)
        punto(163, 156, 17, tinta)
        flecha(163, 132, 163, 103, azul)
        flecha(188, 156, 239, 156, verde)
        rotulo(163, 55, "Ventana", azul)
        rotulo(212, 215, "Mural", verde, 79)
    elif numero == 17:
        for y, longitud, marca, nombre in [(86, 8, 4, "Patio"), (187, 5, 2, "Mesa")]:
            x = eje(y, longitud, 0, 45, 32 * longitud)
            for n, c in [(marca, azul), (2 * marca, verde)]:
                punto(x(n), y, 11, c)
            rotulo(83, y - 26, nombre, tinta, 82)
    elif numero == 18:
        cuadro(40, 65, 68, 91, cielo, azul, 3)
        cuadro(51, 79, 46, 77, blanco)
        flecha(79, 151, 156, 151, azul)
        punto(179, 151, 20, rojo)
        pausa(179, 151, blanco)
        plano.path("M179 125 V68 H278", "none", verde, 5)
        flecha(278, 69, 278, 119, verde, 5)
        punto(278, 151, 22, menta, verde, 4)
        rotulo(178, 208, "Reiniciar tras el aviso")
    elif numero == 19:
        cuadro(70, 117, 245, 56, menta)
        for j in range(1, 6):
            x = 66 + j * 42
            y = 202 - j * 29
            rotulo(50, y + 6, j, gris, 26)
            rotulo(x, 230, j, tinta, 28)
        linea(70, 31, 70, 202, gris, 3)
        linea(70, 202, 314, 202, gris, 3)
        ruta = [(66 + (i + 1) * 42, 202 - h * 29) for i, h in enumerate([1, 3, 5, 3, 2])]
        for a, b in zip(ruta, ruta[1:]):
            linea(*a, *b, azul, 5)
        for i, (x, y) in enumerate(ruta):
            punto(x, y, 10 if i == 3 else 6, amarillo if i == 3 else azul, tinta if i == 3 else azul, 2)
    elif numero == 20:
        cuadro(41, 52, 139, 139, menta)
        linea(41, 181, 313, 181, tinta)
        for i, x in enumerate([75, 145, 215, 285]):
            rotulo(x, 211, i + 1)
            if i > 0:
                punto(x, 83, 20, ocre, cobre, 2)
                linea(x - 17, 83, x + 17, 83, cobre, 2)
                linea(x, 66, x, 100, cobre, 2)
                if i < 3:
                    plano.path(f"M{x} 105 Q{x+32} 248 {x+69} 105", "none", azul, 4)
        rotulo(109, 42, "Zona 1 y 2", verde)
    elif numero == 21:
        punto(75, 132, 23, arena, cobre, 2)
        flecha(106, 132, 147, 132, azul)
        punto(205, 132, 23, amarillo, cobre, 2)
        for i in [-1, 1]:
            linea(205 + i * 32, 109, 205 + i * 32, 157, ocre, 13)
        flecha(226, 99, 267, 59, verde)
        cuadro(275, 34, 35, 35, azul)
        rotulo(178, 210, "Control antes de la salida")
    elif numero == 22:
        linea(58, 57, 294, 57, gris, 11)
        rotulo(176, 42, "Pared")
        punto(166, 157, 21, azul)
        flecha(198, 157, 276, 157, cobre, 5)
        flecha(146, 134, 89, 81, verde, 6)
        rotulo(176, 217, "Cambiar la orientación", azul)
    elif numero == 23:
        for i, nombre in enumerate(["Mar", "Ambos", "Cris"]):
            x = 78 + 99 * i
            cuadro(x - 21, 100, 42, 43, arena, cobre)
            if i != 2:
                linea(x - 37, 121, x - 14, 121, azul, 19)
            if i != 0:
                linea(x + 37, 121, x + 14, 121, verde, 19)
            rotulo(x, 73, i + 1, gris, 40)
            rotulo(x, 188, nombre, tinta, 87)
    elif numero == 24:
        for i, x in enumerate([95, 258]):
            plano.path(
                f"M {x} 175 Q{x+110} 74 {x} 58 Q{x-110} 74 {x} 175", "none", verde if i else azul, 5
            )
            punto(x, 175, 8, tinta)
            if i:
                punto(x, 58, 17, amarillo, cobre, 2)
            rotulo(x, 222, ["Sin disco", "Con disco"][i], tinta, 132)
    elif numero == 25:
        x = pulsos(46, [cielo, cielo, arena, menta, menta])
        flecha(x(1), 149, x(2), 149, azul)
        pausa(x(3), 149)
        palma(x(4) + 4, 152, 0.75)
        palma(x(5), 152, 0.75)
        rotulo(176, 218, "Pausa en el pulso 3")
    elif numero == 26:
        x = pulsos(52, [cielo, cielo, arena, cielo])
        flecha(x(1), 123, x(4), 123, azul)
        palma(x(3), 188, 0.84)
        rotulo(x(1) + 29, 194, "Apertura", cobre, 116)
    elif numero == 27:
        for i, x in enumerate([80, 177, 274]):
            if i == 1:
                flecha(x - 4, 108, x - 38, 108, violeta, 4)
                flecha(x + 4, 108, x + 38, 108, violeta, 4)
            else:
                palma(x - 21, 112, 0.68)
                palma(x + 21, 112, 0.68)
            rotulo(x, 172, ["Inicio", "Buscar", "Regreso"][i], tinta, 90)
            linea(x - 22, 191, x + (39 if i == 2 else 22), 191, verde if i != 1 else violeta, 7)
    elif numero == 28:
        x = pulsos(48, [cielo] * 3 + [arena] + [menta] * 2)
        for y, c in [(130, azul), (183, verde)]:
            for i in range(1, 7):
                if i == 4:
                    plano.star(x(i), y, 21, cobre)
                else:
                    punto(x(i), y, 7, c)
        rotulo(x(4), 228, "Acento", cobre)
    elif numero == 29:
        for i, x in enumerate([78, 177, 276]):
            cuadro(x - 44, 44, 88, 137, [cielo, marfil, menta][i])
            palma(x, [131, 94, 147][i], 0.99, i != 0)
            rotulo(x, 217, ["Recoger", "Abrir", "Bajar"][i], tinta, 91)
        flecha(304, 75, 304, 117, verde, 4)
    elif numero == 30:
        for j, longitud in enumerate([2, 4, 6]):
            x = 75 + 26 * j
            linea(x, 67, x, 77 + 19 * longitud, ocre, 23)
            linea(x, 67, x, 77 + 19 * longitud, amarillo, 17)
            plano.oval(x, 64, 10, 5, cobre)
            y = 64 + 62 * j
            for i in range(longitud):
                cuadro(163 + i * 24, y, 21, 22, menta, verde, 2, 3)
            rotulo(174 + (longitud - 1) * 12, y - 8, longitud, tinta, 30)
        linea(57, 85, 143, 85, cobre, 7)
        rotulo(176, 231, "De menor a mayor", gris)
    elif numero == 31:
        plano.path("M69 153 H163 Q201 153 201 119 V78", "none", azul, 16)
        punto(69, 153, 11, cobre)
        palma(202, 73, 0.76)
        flecha(99, 190, 166, 190, cobre)
        flecha(248, 151, 248, 74, verde)
        rotulo(80, 127, "Punta", cobre)
        rotulo(245, 211, "Mano", verde)
    elif numero == 32:
        for i, x in enumerate([76, 177, 278]):
            punto(x, 111, 40, marfil, cobre, 4)
            palma(x, [112, 150, 186][i], 0.63)
            rotulo(x, 228, ["Dentro", "Borde", "Fuera"][i], tinta, 84)
    elif numero == 33:
        linea(132, 124, 132, 206, verde, 62)
        punto(132, 99, 44, ocre, tinta, 3)
        punto(151, 92, 7, tinta)
        punto(175, 105, 10, ocre)
        plano.path("M83 88 Q92 27 135 38 L170 62 Z", violeta, violeta, 2)
        plano.oval(259, 85, 53, 31, cielo)
        plano.path("M220 95 L199 123 L247 101 Z", cielo)
        for i in range(3):
            punto(237 + 22 * i, 83, 5, azul)
        flecha(188, 175, 253, 175, verde)
        rotulo(248, 210, "Respuesta", verde, 129)
    elif numero == 34:
        x = pulsos(180, [cielo, cielo, lila, lila, menta, menta])
        for i in [1, 2, 5, 6]:
            punto(x(i), 99, 16, arena, cobre, 3)
        cuadro(x(3) - 21, 48, 86, 102, violeta)
        rotulo(176, 106, "Panel", blanco, 74)
        flecha(x(1), 145, x(2), 145, azul, 4)
        flecha(x(5), 145, x(6), 145, verde, 4)
    elif numero == 35:
        for i, (x, ancho) in enumerate([(67, 40), (159, 69), (266, 99)]):
            cuadro(x - ancho / 2, 62, ancho, 111, [lila, cielo, menta][i], paleta, 3, 4)
            for j in range(4 - 2 * i):
                u = x - ancho / 2 + (j + 1) * ancho / (5 - 2 * i)
                linea(u, 70, u, 165, violeta, 4)
            rotulo(x, 210, i + 1)
    elif numero == 36:
        for i, y in enumerate([90, 191]):
            rotulo(176, y - 47, ["Inicial", "Inversa"][i], gris)
            palma([77, 277][i], y + 3, 0.88)
            flecha(154, y, 199, y, verde)
            pausa([277, 77][i], y)
    elif numero == 37:
        for i, x in enumerate([93, 252]):
            cuadro(x - 59, 55, 118, 121, cielo if i == 0 else menta)
            linea(x - 29, 147, x - 29, 102, azul, 5)
            pausa(x - 29, 87, cobre)
            flecha(x - 8, 87, x + 42, 87, verde, 5)
            rotulo(x, 210, ["De pie", "En la mesa"][i], tinta, 129)
    elif numero == 38:
        for i, y in enumerate([63, 163]):
            rotulo(121, y - 8, ["Voz", "Tarjeta"][i], gris)
            x = pulsos(y, [cielo] * 4 + [arena, menta])
            if i:
                cuadro(x(5) - 10, y - 30, 20, 20, cobre, radio=2)
            else:
                rotulo(x(5), y - 9, "Estación", cobre, 98)
    elif numero == 39:
        cuadro(142, 148, 70, 63, arena, cobre, 3)
        cuadro(136, 144, 82, 20, ocre, cobre, 3)
        for i, x in enumerate([78, 275]):
            palma(x, 103, 1, i == 1)
            flecha(x, 142, 134 if i == 0 else 220, 175, azul if i == 0 else verde, 4)
            rotulo(x, 215, ["Guardar", "Mostrar"][i], tinta, 94)
    elif numero == 40:
        for i, (n, c) in enumerate([(8, azul), (4, verde)]):
            y = 67 + i * 100
            rotulo(107, y - 13, f"{n} segundos", c, 132)
            for j in range(n):
                cuadro(43 + j * 33, y, 31, 43, c, radio=4)
            for j in range(5):
                x = 43 + 33 * n * j / 4
                linea(x, y + 47, x, y + 57, tinta, 3)
    elif numero == 41:
        for i, (et, c) in enumerate([("Ruta", verde), ("Pausa", cobre), ("Apoyos", violeta)]):
            y = 63 + 69 * i
            cuadro(60, y - 24, 230, 49, [menta, marfil, lila][i])
            rotulo(137, y + 6, et, tinta, 136, 21)
            if i == 0:
                plano.path("M230 63 L240 75 L261 51", "none", c, 6)
            elif i == 1:
                flecha(224, y, 261, y, c, 5)
            else:
                rotulo(244, y + 9, "?", c, 36, 27)
    elif numero == 42:
        pulsos(60, [cielo] * 4 + [arena] * 2)
        pulsos(158, [arena] + [menta] * 3 + [lila] * 2, 7)
        rotulo(126, 46, "Espera", azul)
        rotulo(257, 46, "Reconocer", cobre, 121)
        rotulo(151, 143, "Apertura", verde)
        pausa(264, 136, violeta)
        rotulo(177, 227, "12 pulsos en total", gris)
    else:
        raise ValueError("Ficha de motricidad sin esquema")
    return plano.out()
