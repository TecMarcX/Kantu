"""Esquemas de movimientos, tiempos y roles para Educación Física de primero de secundaria."""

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
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g07efm.json"
    return {
        int(ficha["id"][-2:]): ficha["diagram"] for ficha in cargar(ruta.read_text(encoding="utf-8"))
    }


def motricidad7(clave):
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

    def persona(x, y, escala=1, izq=(-57, 42), der=(57, 42), color=azul):
        # Origen central a la altura de los hombros. Los lados corresponden al plano.
        def sitio(u, v):
            return x + u * escala, y + v * escala

        def trazo(a, b, tono, ancho):
            linea(*sitio(*a), *sitio(*b), tono, ancho * escala)

        punto(*sitio(0, -31), 18 * escala, ocre)
        trazo((0, 4), (0, 65), color, 30)
        trazo((-24, 3), (24, 3), color, 12)
        for signo, final in [(-1, izq), (1, der)]:
            trazo((signo * 8, 65), (signo * 16, 114), tinta, 13)
            if final:
                u, v = final
                codo = (signo * 35, (v + 17) / 2)
                trazo((signo * 23, 3), codo, color, 11)
                trazo(codo, final, ocre, 10)
                punto(*sitio(*final), 7.5 * escala, ocre)

    def casillas(inicio, cantidad, ancho=38, origen=42):
        for j in range(cantidad):
            rotulo(origen + (j + 0.5) * ancho, inicio, str(j + 1), gris, ancho - 4)

    def pausa(x, y):
        for i in [-1, 1]:
            linea(x + 5 * i, y - 10, x + 5 * i, y + 10, cobre, 6)

    def recorrido(x, y, movimiento, color=azul):
        if movimiento == "P":
            pausa(x, y)
        else:
            sentido = 1 if movimiento == "D" else -1
            flecha(x - sentido * 16, y, x + sentido * 16, y, color, 4)

    def pista(y, espacios, etiqueta=""):
        paso = 238 / espacios
        linea(57, y, 295, y, gris, 3)
        for i in range(espacios + 1):
            x = 57 + i * paso
            linea(x, y - 7, x, y + 7, gris, 3)
            rotulo(x, y + 30, str(i), gris, paso, 16)
        if etiqueta:
            rotulo(176, y - 34, etiqueta)
        return lambda i: 57 + i * paso

    if numero == 1:
        plano.path("M50 78H175 Q275 78 275 176", "none", azul, 10)
        punto(50, 78, 8, tinta)
        punto(175, 78, 11, amarillo, cobre, 2)
        flecha(275, 156, 275, 209, azul, 8)
        rotulo(102, 58, "Recta", azul)
        rotulo(176, 114, "Unión", cobre)
        rotulo(203, 196, "Curva", azul)
    elif numero == 2:
        for x, extremo, titulo in [(88, (146, 123), "Flexión"), (231, (276, 68), "Extensión")]:
            linea(x, 179, x, 108, azul, 15)
            linea(x, 108, *extremo, verde, 13)
            punto(x, 108, 10, amarillo, tinta, 2)
            punto(*extremo, 9, ocre)
            rotulo(x, 215, titulo, tinta, 128)
        rotulo(151, 52, "Codo", cobre)
        flecha(151, 61, 101, 98, cobre, 3)
    elif numero == 3:
        for i, x in enumerate([96, 256]):
            cuadro(x - 65, 70, 130, 118, cielo, azul)
            punto(x, 128, 7, azul)
            rotulo(x, 56, ["Plano", "Alineado"][i], azul, 132)
            for j, et in enumerate(["M", "L"]):
                dx, dy = ([(0, -38), (39, 0)] if i == 0 else [(-39, 0), (0, -38)])[j]
                punto(x + dx, 128 + dy, 16, [verde, violeta][j])
                rotulo(x + dx, 134 + dy, et, blanco, 28)
        rotulo(176, 222, "M = mural    L = libros")
    elif numero == 4:
        for i, altura in enumerate([6, 5, 3]):
            x = 48 + i * 96
            y = 191 - altura * 18
            cuadro(x, y, 68, altura * 18, arena, cobre)
            for columna in range(3):
                for fila in range(altura):
                    punto(x + 15 + columna * 18, y + 10 + fila * 18, 3, ocre)
            if i:
                flecha(x + 33, 54, x + 33, y - 8, verde, 5)
            rotulo(x + 34, 218, str(altura) + " cm", cobre, 75)
        linea(37, 192, 316, 192, gris, 3)
    elif numero == 5:
        rotulo(176, 48, "Desde arriba", azul)
        plano.path("M88 73V99 Q88 127 122 127H230Q264 127 264 99V73", "none", azul, 7)
        punto(88, 73, 7, azul)
        flecha(264, 96, 264, 69, azul, 5)
        rotulo(176, 169, "De lado · nivel buscado", verde)
        linea(51, 214, 299, 214, gris, 4)
        flecha(78, 195, 274, 195, verde)
    elif numero == 6:
        for x, c, t in [(94, marfil, "Cara clara"), (258, tinta, "Reverso")]:
            cuadro(x - 43, 58, 86, 119, c, gris, 2)
            flecha(x, 150, x, 86, azul if c == marfil else amarillo, 7)
            rotulo(x, 206, t, tinta, 121)
        flecha(148, 119, 201, 119, verde, 5)
        rotulo(176, 39, "El mismo borde al frente", verde)
    elif numero == 7:
        casillas(57, 5, 56, 37)
        for i, m in enumerate("IPPDI"):
            x = 65 + 56 * i
            if m == "P":
                cuadro(x - 16, 81, 32, 32, arena, cobre)
            else:
                punto(x, 97, 17, menta, verde, 2)
            recorrido(x, 155, m)
        rotulo(176, 217, "Tres gestos y dos esperas")
    elif numero == 8:
        punto(176, 129, 83, cielo, azul, 2)
        flecha(176, 129, 240, 129, azul, 9)
        flecha(176, 129, 176, 65, verde, 6)
        punto(176, 129, 8, tinta)
        rotulo(176, 40, "N · Mural", verde)
        rotulo(292, 134, "E", azul, 30, 24)
        rotulo(176, 232, "S · Biblioteca")
        rotulo(50, 134, "O", gris, 34, 24)
        rotulo(176, 165, "Frente al este", azul, 122)
    elif numero == 9:
        for j, serie in enumerate(["IID", "DDI"]):
            y = 59 + j * 91
            rotulo(176, y, ["Original", "Lados invertidos"][j], tinta)
            for i, m in enumerate(serie):
                recorrido(85 + i * 91, y + 35, m, [azul, verde][j])
        for i, t in enumerate(["Abrir", "Curva", "Señalar"]):
            rotulo(85 + 91 * i, 224, t, gris, 85, 16)
    elif numero == 10:
        casillas(61, 8, 32, 56)
        for i, et in enumerate(["D", "I"]):
            rotulo(43, 117 + i * 65, et, tinta, 25)
        for i in range(8):
            for j in range(2):
                cuadro(57 + i * 32, 82 + j * 65, 29, 50, cielo if not j else menta)
        for x in [56, 184]:
            cuadro(x + 1, 82, 93, 50, azul)
            cuadro(x + 97, 147, 29, 50, verde)
            rotulo(x + 47, 113, "3", blanco, 45)
            rotulo(x + 111, 178, "1", blanco, 18)
        rotulo(176, 229, "Dos bloques de cuatro tiempos")
    elif numero == 11:
        for i, x in enumerate([116, 238]):
            cuadro(x - 43, 62, 86, 136, [cielo, menta][i])
            for y in [83, 140]:
                linea(x - 31, y, x + 31, y, gris, 3)
            rotulo(x, 225, ["Señalar", "Guiar"][i], [azul, verde][i], 116)
        punto(116, 83, 13, amarillo, tinta, 2)
        punto(238, 176, 13, verde)
        flecha(238, 156, 238, 83, verde)
        for x in range(136, 224, 12):
            punto(x, 83, 3, rojo)
        rotulo(176, 43, "Igual altura de llegada")
    elif numero == 12:
        casillas(62, 6, 39, 81)
        for j, nombre in enumerate(["Sara", "Luis"]):
            rotulo(57, 110 + 60 * j, nombre, tinta, 47)
            for i in range(6):
                x = 83 + i * 39
                cuadro(
                    x, 79 + 60 * j, 36, 47, [azul, verde][j] if 1 + 2 * j <= i <= 3 + 2 * j else cielo
                )
        cuadro(196, 69, 43, 126, "none", rojo, 4)
        rotulo(176, 224, "Coinciden en la cuenta 4", rojo)
    elif numero == 13:
        punto(176, 55, 16, amarillo, tinta, 2)
        for x, u in [(80, 145), (272, 207)]:
            flecha(x, 190, u, 74, verde, 8)
            punto(x, 190, 13, ocre)
        for y in range(82, 185, 12):
            punto(176, y, 2.6, azulino)
        rotulo(176, 229, "Una referencia frontal")
    elif numero == 14:
        cuadro(59, 99, 185, 107, menta, verde)
        punto(146, 160, 15, tinta)
        flecha(146, 43, 146, 123, azul, 6)
        flecha(168, 160, 205, 138, verde)
        for i, x in enumerate([90, 213, 293]):
            punto(x, 134, 11, verde if i == 1 else blanco, gris, 2)
            rotulo(x, 191, ["A", "B", "C"][i], tinta, 35)
        rotulo(176, 231, "Zona cercana · salida derecha")
    elif numero == 15:
        for i, x in enumerate([101, 249]):
            linea(x - 48, 66, x + 48, 66, azul, 5)
            flecha(x, 75, x, 111, azul, 4)
            for j in range(2):
                y = 121 + (1 - i) * 21 * j
                cuadro(x - 39 + 42 * j, y, 35, 58, [ocre, arena][j], cobre, 2, 14)
            rotulo(x, 225, ["A · Desnivel", "B · Alineados"][i], tinta, 135)
    elif numero == 16:
        sitio = pista(156, 6)
        for i in [0, 3, 6]:
            punto(sitio(i), 156, 10, azul if i == 3 else verde)
        flecha(sitio(3), 101, sitio(0), 101, verde)
        flecha(sitio(3), 101, sitio(6), 101, verde)
        for x in [117, 235]:
            rotulo(x, 79, "3", azul)
        rotulo(176, 222, "Espera en el punto medio")
    elif numero == 17:
        for j, blanca in enumerate([3, 6]):
            y = 88 + 100 * j
            sitio = pista(y, 9)
            for i, c in [(2, rojo), (8, azul), (blanca, blanco)]:
                punto(sitio(i), y, 11, c, tinta, 2)
            rotulo(176, y - 41, "Referencia en " + str(blanca))
            flecha(sitio(blanca), y - 32, sitio(blanca), y - 14, verde, 3)
    elif numero == 18:
        casillas(64, 4, 44, 122)
        for j, etiqueta in enumerate(["Voz", "Tarjeta"]):
            rotulo(80, 108 + 58 * j, etiqueta, tinta, 74)
            for i in range(4):
                cuadro(124 + i * 44, 78 + 58 * j, 40, 45, verde if i == 2 else cielo)
            rotulo(232, 107 + 58 * j, "YA", blanco, 33, 17)
        rotulo(176, 222, "La misma orden en 3")
    elif numero == 19:
        linea(99, 201, 99, 57, gris, 5)
        linea(99, 201, 243, 201, gris, 5)
        punto(99, 201, 10, tinta)
        plano.path("M243 201 A144 144 0 0 0 99 57", "none", azul, 7)
        plano.path("M99 81 A120 120 0 0 1 219 201", "none", verde, 6)
        flecha(131, 61, 104, 57, azul, 4)
        flecha(216, 169, 219, 197, verde, 4)
        rotulo(79, 51, "B", azul, 32, 22)
        rotulo(271, 209, "A", verde, 32, 22)
        rotulo(129, 226, "Bisagra", gris)
    elif numero == 20:
        for j, x in enumerate([99, 250]):
            persona(x, 86, 0.86, (-30, 37), (30, 37), [verde, azul][j])
            cuadro(x - 26, 103, 52, 36, arena, cobre)
            for n in range(2 + 2 * j):
                punto(x + (n - (1 + 2 * j) / 2) * 20, 205, 7, [verde, azul][j])
            rotulo(x, 233, ["2 tiempos", "4 tiempos"][j], tinta, 117)
    elif numero == 21:
        for j, x in enumerate([96, 252]):
            persona(
                x,
                91,
                0.88,
                *([(-65, 11), (65, 11)] if j == 0 else [(-12, 51), (12, 51)]),
                [verde, violeta][j],
            )
            rotulo(x, 223, ["Apertura", "Recogida"][j], tinta, 124)
    elif numero == 22:
        for i, y in enumerate([84, 180]):
            punto(60, y, 12, azul)
            punto(60, y, 5, blanco)
            y2 = y - 42 * i
            linea(69, y, 274, y2, verde, 3)
            cuadro(260, y2 - 14, 39, 28, amarillo, cobre)
            punto(171, y + 14 * i, 24, violeta)
            punto(171, y + 14 * i, 10, blanco)
            rotulo(162, y - 37 if i == 0 else 235, ["Vista obstruida", "Entrada visible"][i])
    elif numero == 23:
        for i, (c, et, ini, num) in enumerate(
            [(azul, "Gota", 0, 1), (verde, "Buscar", 1, 2), (violeta, "Señalar", 3, 3)]
        ):
            y = 52 + i * 55
            rotulo(76, y + 27, et, tinta, 82)
            for j in range(6):
                cuadro(126 + 31 * j, y, 27, 39, c if ini <= j < ini + num else cielo)
        casillas(227, 6, 31, 124)
    elif numero == 24:
        for j, t in enumerate(["Empezar", "Aclarar", "Cerrar"]):
            y = 64 + 67 * j
            cuadro(58, y - 25, 55, 50, [menta, marfil, cielo][j])
            if j == 0:
                punto(85, y, 13, "none", verde, 5)
            if j == 1:
                rotulo(85, y + 10, "?", cobre, 30, 32)
            if j == 2:
                linea(71, y, 99, y, azul, 5)
            flecha(129, y, 177, y, tinta, 4)
            rotulo(246, y + 6, t, [verde, cobre, azul][j], 119)
    elif numero == 25:
        persona(98, 110, 0.8, (-58, 45), (65, -24), azul)
        persona(261, 110, 0.8, (-65, -24), (58, 45), verde)
        for x, m, c in [(150, 1, azul), (209, -1, verde)]:
            plano.path(f"M{x} 91 q{m*22} -5 {m*11} -34 l{-m*29} 5 q20 12 0 28Z", cielo, c, 2)
        plano.path("M101 64 Q139 17 161 45", "none", azul, 4)
        plano.path("M192 45 Q243 28 254 65", "none", verde, 4)
        rotulo(98, 227, "1 y 2", azul, 77)
        rotulo(261, 227, "3 y 4", verde, 77)
    elif numero == 26:
        for i, y in enumerate([68, 170]):
            for lado in [-1, 1]:
                x = 176 + lado * 61
                punto(x, y, 13, azul if lado == -1 else verde)
                sentido = lado * (1 - 2 * i)
                flecha(x + sentido * 19, y, x + sentido * 57, y, rojo, 5)
            rotulo(176, y + 43, ["Apertura", "Punto común"][i])
    elif numero == 27:
        for i, d in enumerate([2, 6, 2]):
            y = 68 + i * 64
            for j in range(7):
                punto(140 + 24 * j, y, 4, azulino)
            for lado in [-1, 1]:
                punto(212 + lado * d * 12, y, 11, violeta)
            linea(212 - 12 * d, y, 212 + 12 * d, y, violeta)
            rotulo(82, y + 5, str(d) + " cuadros", tinta, 86, 16)
    elif numero == 28:
        casillas(60, 4, 54, 87)
        for i in range(4):
            cuadro(92 + i * 54, 81, 47, 53, cielo)
            cuadro(92 + i * 54, 145, 47, 53, verde if i in (0, 2) else menta)
            if i in (0, 2):
                punto(115 + i * 54, 171, 7, blanco)
        rotulo(56, 112, "A", azul, 26)
        rotulo(56, 178, "B", verde, 26)
        flecha(103, 108, 286, 108, azul, 7)
        rotulo(176, 228, "Acción continua y dos gestos")
    elif numero == 29:
        rotulo(176, 50, "Dos cuadros de margen")
        cuadro(136, 77, 80, 101, menta, verde)
        for x in range(7):
            linea(56 + x * 40, 190, 56 + x * 40, 203, gris, 2)
        linea(56, 197, 296, 197, tinta, 2)
        flecha(56, 128, 136, 128, azul, 7)
        flecha(296, 128, 216, 128, azul, 7)
        for x in [56, 296]:
            punto(x, 128, 13, azul)
        rotulo(176, 230, "Seis cuadros entre centros", tinta, 278)
    elif numero == 30:
        persona(101, 96, 0.88, (-9, 30), (9, 30), gris)
        persona(232, 96, 0.88, (-10, 30), (71, 0), verde)
        flecha(257, 74, 310, 74, verde, 4)
        rotulo(101, 227, "Escuchar", gris, 110)
        rotulo(232, 227, "Señalar", verde, 110)
    elif numero == 31:
        rotulo(174, 46, "Amplitud del recorrido")
        for i, h in enumerate([10, 41, 5]):
            y = 83 + i * 61
            plano.path(f"M45 {y} q32 {-h} 64 0 t64 0 t64 0 t64 0", "none", [azul, verde, azulino][i], 8)
            punto(45, y, 7, tinta)
            punto(301, y, 7, tinta)
    elif numero == 32:
        for i, x in enumerate([101, 251]):
            punto(x, 122, 18, verde)
            d = 25 if i == 0 else 47
            for signo in [-1, 1]:
                a = x + d * signo
                plano.path(f"M{a} 73 q{24*signo} 47 0 98", "none", ocre, 11)
            rotulo(x, 210, ["Cuidar", "Mostrar"][i], tinta, 107)
        flecha(137, 45, 213, 45, verde, 4)
    elif numero == 33:
        for j in range(3):
            y = 42 + j * 59
            rotulo(71, y + 27, str(j + 1), cobre, 33, 22)
            for i in range(3):
                cuadro(
                    99 + i * 68, y, 66, 44, amarillo if i <= j else marfil, cobre if i <= j else arena
                )
        rotulo(175, 228, "Superficie visible")
    elif numero == 34:
        cuadro(42, 48, 269, 146, menta)
        plano.path("M59 161 Q82 48 145 119 T239 86", "none", verde, 15)
        punto(59, 161, 11, tinta)
        punto(273, 78, 23, amarillo, cobre, 3)
        flecha(170, 163, 223, 142, tinta, 4)
        rotulo(88, 219, "Inicio", tinta, 83)
        rotulo(273, 219, "Puesto", cobre, 84)
    elif numero == 35:
        casillas(60, 4, 67, 42)
        for i, m in enumerate("DPIP"):
            cuadro(45 + i * 67, 86, 60, 64, marfil if m == "P" else cielo)
            if m == "P":
                punto(75 + i * 67, 118, 10, cobre)
            else:
                recorrido(75 + i * 67, 118, m)
        for j, t in enumerate(["Der.", "Pausa", "Izq.", "Pausa"]):
            rotulo(75 + 67 * j, 185, t, tinta, 65, 16)
        rotulo(176, 225, "Una cuenta por símbolo", verde)
    elif numero == 36:
        casillas(60, 8, 34, 40)
        for j, (et, c) in enumerate(
            [("Buscar", azul), ("Buscar", azul), ("Hallar", verde), ("Avisar", violeta)]
        ):
            x = 41 + 68 * j
            cuadro(x, 84, 65, 102, [cielo, cielo, menta, "#EFE8FD"][j])
            rotulo(x + 32, 173, et, c, 62, 16)
            if j < 2:
                recorrido(x + 32, 117, "ID"[j])
            elif j == 2:
                punto(x + 32, 117, 12, verde)
            else:
                flecha(x + 32, 136, x + 32, 102, violeta)
        rotulo(176, 222, "Dos cuentas en cada tramo")
    return plano.out()
