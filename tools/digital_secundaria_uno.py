"""Esquemas de entornos digitales y algoritmos de primero de secundaria."""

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
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g07trd.json"
    return {
        int(ficha["id"][-2:]): ficha["diagram"] for ficha in cargar(ruta.read_text(encoding="utf-8"))
    }


def digital7(clave):
    numero = int(clave)
    datos = _diagramas()[numero]
    grupo = (numero - 1) // 6
    plano = SVG([0, 4, 1, 3, 2, 0][grupo])
    rojo = "#B44142"
    cobre = "#9E5229"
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

    def tarjeta(x, y, mensaje, ancho=128, color=cielo, borde=azul, tamano=18):
        cuadro(x - ancho / 2, y - 19, ancho, 38, color, borde, 2, 10)
        rotulo(x, y + 6, mensaje, tinta, ancho - 10, tamano)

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

    def lista(filas, anchos, y=38, alto=38, marca=None):
        inicio = 177 - sum(anchos) / 2
        for i, fila in enumerate(filas):
            x = inicio
            for j, (texto, ancho) in enumerate(zip(fila, anchos)):
                fondo = (
                    azul if i == 0 else menta if marca and i in marca else (cielo if i % 2 else marfil)
                )
                cuadro(x, y + i * alto, ancho - 2, alto - 2, fondo, radio=3)
                rotulo(
                    x + ancho / 2 - 1,
                    y + i * alto + alto / 2 + 5,
                    texto,
                    blanco if i == 0 else tinta,
                    ancho - 9,
                    18,
                )
                x += ancho

    def arco(x, y, ancho, alto, tono=cielo):
        cuadro(x, y, ancho, alto, blanco, azul)
        cuadro(x + 3, y + 3, ancho - 6, 18, tono, radio=2)
        for i in range(3):
            punto(x + 11 + i * 11, y + 12, 3, tinta)

    def rombo(y, texto):
        plano.path(f"M177 {y-48}L309 {y}L177 {y+48}L45 {y}Z", marfil, cobre, 3)
        rotulo(177, y + 6, texto, tinta, 204, 19)

    def rama(texto, sino, verdad):
        rombo(87, texto)
        for x, letra, des, borde, fondo in [
            (106, "Sí", verdad, verde, menta),
            (249, "No", sino, cobre, marfil),
        ]:
            flecha(x, 116, x, 181, borde, 3)
            rotulo(x + 21, 154, letra, tinta, 43)
            tarjeta(x, 211, des, 136, fondo, borde)

    def tramo(x, y, ancho, alto, color, etiqueta):
        cuadro(x, y, ancho, alto, color, tinta, 1, 4)
        rotulo(x + ancho / 2, y + alto / 2 + 6, etiqueta, tinta, ancho - 8)

    def camino(inicio, pasos, limite=6):
        for i in range(limite + 1):
            linea(48 + 259 * i / limite, 193, 48 + 259 * i / limite, 43, azulino, 1)
        for i in range(5):
            linea(48, 193 - i * 37.5, 307, 193 - i * 37.5, azulino, 1)
            rotulo(36, 199 - i * 37.5, str(i), gris, 18, 15)
        for i in range(limite + 1):
            rotulo(48 + 259 * i / limite, 217, str(i), gris, 27, 15)
        x, y = inicio
        for i, (u, v) in enumerate(pasos):
            flecha(
                48 + 259 * x / limite,
                193 - y * 37.5,
                48 + 259 * u / limite,
                193 - v * 37.5,
                [azul, verde, violeta][i % 3],
                4,
            )
            x, y = u, v
        punto(48 + 259 * inicio[0] / limite, 193 - inicio[1] * 37.5, 6, tinta)
        punto(48 + 259 * x / limite, 193 - y * 37.5, 6, rojo)

    if numero == 1:
        for j, (porcentaje, letra) in enumerate([("100 %", 20), ("125 %", 25), ("150 %", 30)]):
            y = 55 + 74 * j
            rotulo(89, y + 6, porcentaje, tinta, 93, 20)
            cuadro(152, y - 24, 155, 48, menta if j == 1 else cielo, verde if j == 1 else azul)
            rotulo(229, y + 8, "Reseña", verde if j == 1 else tinta, 145, letra)
    elif numero == 2:
        for j, (nombre, paso) in enumerate([("Menor", 13), ("Mayor", 26)]):
            x = 38 + j * 150
            arco(x, 50, 127, 149)
            for i in range(5):
                linea(x + 12, 84 + i * paso, x + (80 if i == 4 else 116), 84 + i * paso, verde, 4)
            rotulo(x + 63, 226, nombre, tinta, 115)
        rotulo(177, 38, "Interlineado")
    elif numero == 3:
        for j, et in enumerate(["Marcar", "Rodear", "Explicar"]):
            x = 75 + 102 * j
            tarjeta(x, 85, et, 83)
            for i, d in enumerate([16, 26, 12, 20]):
                linea(x - 20 + i * 13, 157 - d, x - 20 + i * 13, 157 + d, azul, 6)
            if j < 2:
                for z in (46, 56):
                    linea(x + z, 136, x + z, 178, cobre, 5)
        rotulo(177, 218, "Dos pausas entre tres acciones")
    elif numero == 4:
        for i, nombre in enumerate(["Mapa", "Ficha", "Volver"]):
            y = 59 + i * 71
            tarjeta(154, y, nombre, 172, menta if i == 1 else cielo, verde if i == 1 else azul)
        cuadro(61, 104, 186, 52, "none", verde, 4, 13)
        flecha(274, 201, 274, 131, cobre, 5)
        rotulo(274, 108, "Atrás", cobre, 69)
    elif numero == 5:
        for j, tono in enumerate(["#E092AD", azulino]):
            x = 99 + 154 * j
            if j:
                plano.path(f"M{x} 56l58 91h-116Z", tono, tinta, 4)
            else:
                punto(x, 102, 48, tono, tinta, 4)
            rotulo(x, 182, ["Círculo", "Triángulo"][j], tinta, 125)
            rotulo(x, 211, ["Parina", "Otra ave"][j], verde, 125)
    elif numero == 6:
        for i in range(5):
            for j in range(5):
                x = 83 + j * 49
                y = 75 + i * 33
                cuadro(x - 23, y - 15, 46, 30, menta if i < 2 or j < 2 else cielo, radio=2)
                if j == 2 and i == 2:
                    cuadro(x - 23, y - 15, 46, 30, marfil, cobre, 3, 4)
                    rotulo(x, y + 6, "C3", cobre, 42)
            rotulo(45, 81 + i * 33, str(i + 1), gris, 21)
            rotulo(83 + 49 * i, 47, "ABCDE"[i], gris, 28)
    elif numero == 7:
        rotulo(177, 57, "007,Atlas,12", azul, 260, 24)
        flecha(177, 76, 177, 112, verde, 4)
        lista(
            [["Código", "Obra", "Cant."], ["007", "Atlas", "12"], ["025", "Cuentos", "6"]],
            [84, 102, 80],
            125,
            33,
        )
    elif numero == 8:
        tres("3 dic. 2026 · Plaza", "30 dic. 2026 · Mercado", "2 ene. 2027 · Jardín")
    elif numero == 9:
        lista(
            [["Hora", "Sala"], ["9", "Bosque"], ["9", "Valle"], ["10", "Costa"], ["10", "Mar"]],
            [83, 149],
            37,
            38,
            {1, 2},
        )
    elif numero == 10:
        lista(
            [
                ["Ficha", "Región", "Ilustración"],
                ["A", "Costa", "Lista"],
                ["B", "Costa", "Pendiente"],
                ["C", "Sierra", "Lista"],
                ["D", "Costa", "Lista"],
            ],
            [66, 92, 113],
            32,
            35,
            {1, 4},
        )
        rotulo(177, 230, "Coinciden A y D", verde)
    elif numero == 11:
        rotulo(177, 57, "Valores enteros permitidos")
        linea(51, 112, 303, 112, tinta, 3)
        for i in range(9):
            punto(53 + 31 * i, 112, 8, verde)
            rotulo(53 + 31 * i, 149, str(i), tinta, 24)
        tarjeta(177, 204, "Fuera de la regla: 9", 222, marfil, cobre)
    elif numero == 12:
        rotulo(177, 54, "Minutos desde la apertura")
        for i in range(6):
            x = 54 + i * 49
            cuadro(x - 21, 88, 42, 58, cielo, azul)
            rotulo(x, 124, str(15 * i), tinta, 37)
            rotulo(x, 171, str(i + 1), verde, 33)
        rotulo(177, 204, "Número de turno", verde)
    elif numero == 13:
        tarjeta(123, 56, "Costa", 143)
        linea(65, 76, 65, 126, azul, 3)
        flecha(65, 126, 103, 126, verde, 3)
        tarjeta(213, 126, "Pantanos de Villa", 190, menta, verde)
        tarjeta(123, 201, "Sierra", 143)
    elif numero == 14:
        rotulo(177, 47, "Numeración de figuras")
        for j, t in enumerate(["Antes", "Después"]):
            y = 100 + 82 * j
            rotulo(78, y + 6, t, tinta, 90)
            for i in range(2 + j):
                x = 151 + 59 * i
                cuadro(
                    x - 23, y - 25, 46, 50, menta if i == j + 1 else cielo, verde if i == j + 1 else azul
                )
                rotulo(x, y + 6, str(i + 1), tinta, 34)
        rotulo(177, 233, "Tumbes pasa de 2 a 3", verde)
    elif numero == 15:
        plano.oval(135, 135, 78, 45, cielo)
        punto(215, 94, 36, menta, verde, 2)
        punto(224, 86, 6, tinta)
        plano.path("M246 88L310 100L246 106Z", amarillo, cobre, 2)
        flecha(252, 55, 303, 55, azul, 4)
        rotulo(221, 42, "Derecha", azul, 111)
        linea(42, 171, 270, 171, azul, 4)
        rotulo(177, 218, "El pico señala a la derecha")
    elif numero == 16:
        for j in range(2):
            x = 39 + 146 * j
            cuadro(x, 49, 128, 151, blanco, tinta)
            cuadro(x + 6, 55, 116, 37, menta, radio=2)
            rotulo(x + 64, 79, "Cabecera", verde, 108)
            for i in range(3):
                linea(x + 12, 113 + 27 * i, x + 116, 113 + 27 * i, gris, 3)
            rotulo(x + 64, 226, "Página " + str(j + 1), tinta, 110)
    elif numero == 17:
        lista(
            [["Fecha fija", "Página"], ["14 ago.", "1"], ["14 ago.", "2"], ["14 ago.", "3"]],
            [144, 110],
            46,
            43,
        )
    elif numero == 18:
        tres("Actualizar sumario", "Créditos en página 8", "Exportar y verificar")
    elif numero == 19:
        rotulo(177, 47, "Un mismo patrón")
        for j, t in enumerate(["Entrada", "Pieza"]):
            x = 40 + 148 * j
            cuadro(x, 81, 126, 113, blanco, azul)
            cuadro(x + 3, 84, 120, 31, cielo, radio=2)
            rotulo(x + 63, 105, "Museo", azul, 105)
            rotulo(x + 63, 166, t, verde, 104)
        rotulo(177, 228, "Contenido propio en cada una")
    elif numero == 20:
        linea(47, 65, 307, 65, azul, 2)
        for j in range(3):
            tramo(47 + 100 * j, 69, 60, 87, cielo, "6")
            if j < 2:
                rotulo(127 + 100 * j, 119, "4", cobre, 32)
        linea(47, 179, 307, 179, tinta, 3)
        for x in (47, 307):
            linea(x, 171, x, 187, tinta, 3)
        rotulo(177, 218, "Ancho total de 26 cm")
    elif numero == 21:
        unir("Sala 3", "Sala 5", "Menú 2")
    elif numero == 22:
        parejas("Enlace", "Archivo", "Incrustado", "Dentro")
    elif numero == 23:
        for j in range(7):
            linea(69 + 36 * j, 57, 69 + 36 * j, 201, azulino, 1)
        for j in range(5):
            linea(69, 57 + 36 * j, 285, 57 + 36 * j, azulino, 1)
        for x, tono in [(141, azul), (249, verde)]:
            plano.path(f"M69 201L{x} 57L285 201Z", "none", tono, 4)
            punto(x, 57, 6, tono)
        rotulo(177, 233, "6 unidades de base")
        rotulo(46, 138, "4", tinta, 25, 22)
        rotulo(177, 40, "Dos vértices posibles")
    elif numero == 24:
        for etiqueta, x, w, tono in [
            ("25", 42, 75, cielo),
            ("50", 117, 150, menta),
            ("15", 267, 45, marfil),
        ]:
            tramo(x, 79, w, 81, tono, etiqueta)
        rotulo(177, 51, "Segundos del ensayo")
        rotulo(177, 208, "25 + 50 + 15 = 90")
    elif numero == 25:
        for y, et in [(36, "Inicio"), (228, "Fin")]:
            plano.oval(177, y, 64, 14, menta)
            rotulo(177, y + 6, et, tinta, 100)
        for y in (75, 188):
            plano.path(f"M91 {y-13}h185l-15 26H76Z", cielo, azul, 2)
            rotulo(177, y + 6, "Leer 3 pasteles" if y == 75 else "Mostrar 48 círculos", azul, 163, 16)
        cuadro(81, 104, 192, 56, marfil, cobre, 2, 0)
        rotulo(177, 126, "Sectores ← 3 × 8")
        rotulo(177, 149, "Círculos ← 24 × 2")
        for y, tope in [(50, 61), (88, 102), (160, 174), (201, 214)]:
            linea(177, y, 177, tope - 3, tinta, 2)
            plano.path(f"M172 {tope-6}L177 {tope}L182 {tope-6}Z", tinta, tinta, 1)
    elif numero == 26:
        cuadro(66, 61, 213, 142, cielo, azul, 4, 0)
        rotulo(172, 44, "36 cm")
        rotulo(172, 137, "Perímetro: 120 cm", azul, 195)
        rotulo(172, 232, "36 cm")
        rotulo(40, 137, "24", tinta, 36)
        rotulo(304, 137, "24", tinta, 36)
    elif numero == 27:
        unir("165 s", "95 s", "260 segundos")
    elif numero == 28:
        for i in range(8):
            x = 44 + 68 * (i % 4)
            y = 34 + 65 * (i // 4)
            cuadro(x, y, 58, 55, cielo, azul)
            for j in range(6):
                punto(x + 13 + 16 * (j % 3), y + 17 + 20 * (j // 3), 5, azul)
        for i in range(5):
            punto(111 + i * 33, 182, 9, cobre)
        rotulo(177, 225, "8 × 6 + 5 = 53")
    elif numero == 29:
        rotulo(177, 52, "Precio inicial de S/ 80")
        for j in range(20):
            cuadro(48 + j * 13, 86, 11, 71, amarillo if j < 3 else verde, radio=2)
        rotulo(67, 186, "15 %", cobre, 66)
        rotulo(202, 186, "85 %", verde, 136)
        rotulo(177, 221, "Ahorro de S/ 12")
    elif numero == 30:
        camino((2, 1), [(5, 1), (5, 3), (4, 3)])
    elif numero == 31:
        rama("¿Costo ≤ 48?", "Calcular falta", "Calcular saldo")
    elif numero == 32:
        rotulo(177, 60, "Cantidad del grupo")
        for j in range(9):
            x = 49 + 32 * j
            punto(x, 119, 14, menta if 0 < j < 8 else marfil, verde if 0 < j < 8 else cobre, 2)
            rotulo(x, 125, str(j + 5), tinta, 26, 16)
        linea(81, 162, 273, 162, verde, 4)
        for x in (81, 273):
            linea(x, 156, x, 168, verde, 4)
        rotulo(177, 202, "Del 6 al 12, incluidos", verde)
    elif numero == 33:
        camino((0, 0), [(x, y) for j in range(1, 5) for x, y in [(2 * j, j - 1), (2 * j, j)]], 8)
    elif numero == 34:
        for j, n in enumerate([4, 6, 8, 10, 12]):
            x = 70 + j * 53
            cuadro(x - 16, 197 - 11 * n, 32, 11 * n, verde, radio=3)
            rotulo(x, 185 - 11 * n, str(n), verde, 44)
            rotulo(x, 221, str(j + 1), tinta, 30)
        rotulo(177, 39, "Tarjetas por mesa")
    elif numero == 35:
        rombo(78, "¿Fichas ≥ 5?")
        flecha(177, 127, 177, 163, verde, 3)
        rotulo(208, 150, "Sí", verde, 36)
        tarjeta(172, 190, "Guardar 5 y contar", 182, menta, verde)
        plano.path("M80 190H36V78", "none", verde, 3)
        flecha(36, 78, 52, 78, verde, 3)
        flecha(307, 79, 307, 205, cobre, 3)
        rotulo(286, 152, "No", cobre, 39)
        rotulo(264, 231, "Informar resto", cobre, 125, 16)
    elif numero == 36:
        for i, n in enumerate([8, 8, 1]):
            x = 45 + 91 * i
            cuadro(x, 52, 80, 131, cielo, azul)
            for j in range(8):
                cuadro(
                    x + 12 + j % 2 * 30,
                    66 + (j // 2) * 27,
                    23,
                    20,
                    verde if j < n else marfil,
                    verde if j < n else cobre,
                    1,
                    3,
                )
            rotulo(x + 40, 215, str(n), tinta, 70, 21)
        rotulo(177, 39, "Tarjetas usadas en cada paquete")
    return plano.out()
