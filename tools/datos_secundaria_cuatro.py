"""Gráficos de datos e incertidumbre para cuarto de secundaria."""

import json
from math import cos as coseno, sin as seno, pi
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import (
    SVG,
    ink as tinta,
    gray as gris,
    mint as verde,
    blue as azul,
    violet as violeta,
    white as blanco,
)

celeste = "#dfeeff"
menta = "#cef3e9"
lila = "#ede5ff"
cuadricula = "#cedbea"
ocre = "#914017"
fondo_oro = "#ffefba"


@recordar(maxsize=1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g10mad.json"
    return {int(f["id"][-2:]): f for f in json.loads(ruta.read_text(encoding="utf8"))}


def _cifra(n):
    return f"{n:g}".replace(".", ",")


def _panel(d, x, y, texto, ancho=184, fondo=celeste, borde=azul, tamano=20):
    d.box(x - ancho / 2, y - 21, ancho, 42, fondo, 10, borde, 2)
    d.text(x, y + 7, texto, tamano, tinta, True, ancho - 16)


def _bandas(d, grupos, tope, titulo, unidad=""):
    d.text(360, 41, titulo, 21, tinta, True, 630)
    alto = 158 / len(grupos)
    for i, (nombre, valor, rotulo) in enumerate(grupos):
        y = 60 + (i + 0.5) * alto
        d.text(180, y + 6, nombre, 19, tinta, True, 150, "end")
        d.box(196, y - 13, 360, 26, cuadricula, 2)
        d.box(196, y - 13, 360 * valor / tope, 26, [azul, verde, violeta, ocre][i % 4], 2)
        d.text(568, y + 7, rotulo, 18, tinta, True, 126, "start")
    d.text(376, 241, unidad or "Escala de 0 a " + _cifra(tope), 17, gris)


colores = [azul, verde, violeta, ocre]
fondos = [celeste, menta, lila, fondo_oro]


def _titulo(d, t):
    d.text(360, 41, t, 21, tinta, True, 638)


def _nota(d, t):
    d.text(360, 236, t, 18, gris, True, 636)


def _cuadro(d, encabezado, filas, nota, marcas=()):
    alto = min(42, 173 / (len(filas) + 1))
    ancho = 634 / len(encabezado)
    margen = 119 - alto * (len(filas) + 1) / 2
    for i, fila in enumerate([encabezado, *filas]):
        for j, t in enumerate(fila):
            fondo = azul if i == 0 else menta if (i, j) in marcas else "#eef3f9"
            color = blanco if not i else verde if (i, j) in marcas else tinta
            x = 43 + j * ancho
            y = margen + i * alto
            d.box(x, y, ancho - 2, alto - 2, fondo, 4)
            d.text(
                x + ancho / 2 - 1, y + alto * 0.5 + 6, t, min(21, alto * 0.71), color, True, ancho - 13
            )
    _nota(d, nota)


def _caminos(d, titulo, raiz, ramas, nota):
    _titulo(d, titulo)
    alto = 150 / len(ramas)
    for i, (t, v) in enumerate(ramas):
        y = 57 + alto * (0.5 + i)
        d.arrow(193, 132, 258, y, gris, 3)
        _panel(d, 355, y, t, 178, fondos[i], colores[i], 19)
        d.arrow(454, y, 479, y, gris, 3)
        _panel(d, 578, y, v, 182, fondos[i], colores[i], 19)
    _panel(d, 116, 132, raiz, 150, celeste, azul, 19)
    _nota(d, nota)


def _orden(d, datos, seleccion, nota, titulo="Posiciones en la lista ordenada"):
    _titulo(d, titulo)
    ancho = 637 / len(datos)
    for i, v in enumerate(datos):
        x = 41.5 + i * ancho + ancho / 2
        k = next((j for j, g in enumerate(seleccion) if i + 1 in g), -1)
        d.text(x, 86, i + 1, 17, gris)
        d.box(x - ancho / 2 + 1, 98, ancho - 2, 50, colores[k] if k >= 0 else "#e9eef3", 6)
        d.text(x, 129, v, 20, blanco if k >= 0 else tinta, True, ancho - 6)
    for i, g in enumerate(seleccion):
        x = 41.5 + ancho * (sum(g) / len(g) - 0.5)
        d.line(x, 149, x, 171, colores[i], 3)
        d.text(x, 196, "Q" + str(i + 1), 20, colores[i])
    _nota(d, nota)


def _cajas(d, grupos, intervalo, titulo):
    _titulo(d, titulo)
    a, b, paso = intervalo

    def x(v):
        return 123 + 521 * (v - a) / (b - a)

    for v in range(a, b + 1, paso):
        d.line(x(v), 56, x(v), 213, cuadricula, 1.8)
        d.text(x(v), 237, v, 17, gris)
    for i, (nombre, cinco) in enumerate(grupos):
        y = 93 + i * 78
        puntos = list(map(x, cinco))
        d.text(74, y + 7, nombre, 19, colores[i], True, 72)
        d.line(puntos[0], y, puntos[-1], y, colores[i], 3)
        for t in [puntos[0], puntos[-1]]:
            d.line(t, y - 12, t, y + 12, colores[i], 4)
        d.box(puntos[1], y - 20, puntos[3] - puntos[1], 40, fondos[i], 0, colores[i], 3)
        d.line(puntos[2], y - 20, puntos[2], y + 20, tinta, 5)


def _ojiva(d, puntos, corte, titulo):
    _titulo(d, titulo)
    tope = puntos[-1][1]

    def x(v):
        return 85 + 550 * v / puntos[-1][0]

    def y(f):
        return 189 - 130 * f / tope

    for f in sorted({0, tope, corte[1]}):
        d.line(85, y(f), 635, y(f), cuadricula, 2)
        d.text(62, y(f) + 6, f, 17, gris)
    for (u, v), (w, z) in zip(puntos, puntos[1:]):
        d.line(x(u), y(v), x(w), y(z), azul, 4)
    for u, v in puntos:
        d.dot(x(u), y(v), 6, azul)
        d.text(x(u), 212, u, 17, tinta)
    u, v = corte
    d.line(85, y(v), x(u), y(v), verde, 3)
    d.line(x(u), y(v), x(u), 189, verde, 3)
    d.dot(x(u), y(v), 7, verde, blanco, 1)
    _nota(d, "Tiempo en minutos · Corte estimado en " + _cifra(u))


def _histograma(d, limites, alturas, titulo, nota):
    _titulo(d, titulo)

    def x(v):
        return 71 + 578 * (v - limites[0]) / (limites[-1] - limites[0])

    maximo = max(alturas)
    d.line(71, 187, 649, 187, tinta, 2)
    for j, v in enumerate(alturas):
        u, w = x(limites[j]), x(limites[j + 1])
        alto = 119 * v / maximo
        if alto:
            d.box(u, 187 - alto, w - u, alto, fondos[j % 2], 0, colores[j % 2], 2)
        d.text((u + w) / 2, 178 - alto, _cifra(v), 18, colores[j % 2])
    for v in limites:
        d.text(x(v), 212, _cifra(v), 17, tinta)
    _nota(d, nota)


def _segmentos(d, titulo, datos, nota):
    _titulo(d, titulo)
    alto = 148 / len(datos)
    for j, (nombre, v, w) in enumerate(datos):
        y = 59 + alto * (j + 0.5)
        final = 197 + 410 * v / (v + w)
        d.text(111, y + 6, nombre, 19, tinta, True, 155)
        d.box(197, y - 17, final - 197, 34, azul, 1)
        d.box(final, y - 17, 607 - final, 34, verde, 1)
        d.text((197 + final) / 2, y + 6, v, 18, blanco, True, final - 202)
        d.text((final + 607) / 2, y + 6, w, 18, blanco, True, 602 - final)
        d.text(656, y + 6, v + w, 18, tinta, True, 68)
    _nota(d, nota)


def _linea(d, puntos, titulo, nota):
    _titulo(d, titulo)
    valores = [p[1] for p in puntos]

    def x(t):
        return 85 + 547 * (t - puntos[0][0]) / (puntos[-1][0] - puntos[0][0])

    def y(v):
        return 168 - 83 * (v - min(valores)) / (max(valores) - min(valores))

    for (u, v), (w, z) in zip(puntos, puntos[1:]):
        d.line(x(u), y(v), x(w), y(z), azul, 4)
    for u, v in puntos:
        d.line(x(u), y(v), x(u), 188, cuadricula, 1.4)
        d.dot(x(u), y(v), 7, verde)
        d.text(x(u), y(v) - 15, _cifra(v), 19, verde)
        d.text(x(u), 209, u, 17, tinta)
    _nota(d, nota)


def _indicadores(d, titulo, encabezados, filas, nota):
    _titulo(d, titulo)
    for i, c in enumerate(encabezados):
        x = 139 + 221 * i
        d.box(x - 102, 59, 204, 144, fondos[i], 11)
        d.text(x, 89, c, 19, colores[i], True, 181)
        for j, f in enumerate(filas[i]):
            d.text(x, 131 + 41 * j, f, 22, tinta, True, 183)
    _nota(d, nota)


def _investigar(d, n):
    if n == 1:
        _segmentos(
            d,
            "Reparto del total de empresas elegidas",
            [("Encuesta", 6719, 6776)],
            "Servicios en azul. Otras actividades en verde.",
        )
    elif n == 2:
        _cuadro(
            d,
            ["Sede", "Registros", "Ideal aprox.", "Cupos"],
            [["Centro", 160, "10,22", 10], ["Norte", 110, "7,03", 7], ["Sur", 90, "5,75", 6]],
            "El último de los 23 cupos va al mayor residuo.",
            [(3, 2), (3, 3)],
        )
    elif n == 3:
        _caminos(
            d,
            "Selección proporcional al tamaño",
            "120 revistas",
            [("Pequeño · 1/4", "1/4 × 1/30"), ("Grande · 3/4", "3/4 × 1/90")],
            "Cada revista tiene 1 oportunidad de 120.",
        )
    elif n == 4:
        _titulo(d, "¿Se supera la mitad de los ochenta puestos?")
        x = lambda v: 64 + v * 7.4
        for i, (v, w) in enumerate([(0, 39), (39, 59), (59, 80)]):
            d.box(x(v), 105, x(w) - x(v), 44, colores[i], 0)
            d.text(x((v + w) / 2), 133, ["39 apoyos", "20 sin dato", "21 rechazos"][i], 18, blanco)
        d.line(x(40), 81, x(40), 171, tinta, 3)
        d.text(x(40), 73, "Mitad · 40", 19, tinta)
        for v in (0, 40, 59, 80):
            d.text(x(v), 195, v, 17, tinta)
        _nota(d, "Apoyo posible entre 39 y 59 de los 80 puestos.")
    elif n == 5:
        _cuadro(
            d,
            ["Día", "7 horas", "13 horas", "Cambio"],
            [
                ["Martes", "14 °C", "20 °C", "+6 °C"],
                ["Miércoles", "16 °C", "20 °C", "+4 °C"],
                ["Jueves", "16 °C", "21 °C", "+5 °C"],
            ],
            "Solo se restan las lecturas del mismo día.",
            [(1, 3), (2, 3), (3, 3)],
        )
    elif n == 6:
        _titulo(d, "Frecuencia de las medias en seis parejas")
        for j, v in enumerate(range(7, 14)):
            x = 97 + 87 * j
            d.text(x, 201, v, 20, tinta)
            for i in range([1, 0, 1, 2, 1, 0, 1][j]):
                d.dot(x, 143 - i * 47, 18, verde if j == 3 else azul)
        d.line(69, 171, 650, 171, gris, 3)
        _nota(d, "Guías por estante. Cada punto representa una pareja.")
    elif n == 7:
        _cuadro(
            d,
            ["Año", "Ene", "Feb", "Mar", "Abr", "May"],
            [["2025", "—", "—", "—", 7, 4], ["2026", 9, 10, 8, 7, 4]],
            "El guion indica ausencia de datos. Verde marca los meses comunes.",
            [(i, j) for i in [1, 2] for j in [4, 5]],
        )
    elif n == 8:
        _bandas(
            d,
            [("Mínimo", 20, "20,0"), ("Promedio", 36.6, "36,6"), ("Máximo", 70.7, "70,7")],
            80,
            "Rímac en setiembre de 2026",
            "Escala común de 0 a 80 UNT",
        )
    elif n == 9:
        _linea(
            d,
            [(1981, 13.8), (1993, 17.6), (2007, 22), (2017, 24.3)],
            "Habitantes por km² en los años censales",
            "La separación horizontal representa años transcurridos.",
        )
    elif n == 10:
        _cuadro(
            d,
            ["Ámbito", "2015", "2025", "Cambio"],
            [
                ["País", "4,7", "2,5", "−2,2"],
                ["Urbano", "6,1", "1,8", "−4,3"],
                ["Rural", "4,1", "8,5", "+4,4"],
            ],
            "Brecha de uso de internet en puntos porcentuales.",
            [(3, 3)],
        )
    elif n == 11:
        _bandas(
            d,
            [("2024", 126766, "126 766"), ("2025", 130271, "130 271"), ("2026", 133802, "133 802")],
            140000,
            "Agua potable producida en setiembre",
            "Escala de 0 a 140 000 miles de m³. Valores preliminares.",
        )
    elif n == 12:
        _cuadro(
            d,
            ["Estación", "Aumento en mm", "Aumento en %"],
            [["Ilave", "62,4", "594,3"], ["Chuquibambilla", "176,0", "580,9"]],
            "La mayor variación de cada columna aparece en verde.",
            [(1, 2), (2, 1)],
        )


def _localizar(d, n):
    if n == 13:
        _orden(
            d,
            ["2,57", "2,82", "4,99", "6,76", "7,92", "9,43", "10,47", "27,20"],
            [[2, 3], [4, 5], [6, 7]],
            "Cada corte se obtiene promediando los dos caudales marcados.",
            "Ocho caudales ordenados en m³/s",
        )
    elif n == 14:
        _orden(
            d,
            [1, 2, 6, 7, 9, 11, 16, 17, 18, 19, 21, 22, 23, 23, 24],
            [[4], [8], [12]],
            "Días de helada. El lugar ocho separa las dos mitades.",
        )
    elif n == 15:
        _orden(
            d,
            [0] * 4 + [1] * 2 + [2] * 3 + [3] * 2 + [4],
            [[3, 4]],
            "Ambas posiciones que definen Q1 tienen cero minutos.",
            "Doce retrasos ordenados en minutos",
        )
    elif n == 16:
        _orden(
            d,
            [1] * 3 + [2] * 6 + [3] * 4 + [4] * 3 + [5] * 4,
            [[5, 6], [10, 11], [15, 16]],
            "Textos por visita. Verde señala las dos posiciones centrales.",
        )
    elif n == 17:
        _caminos(
            d,
            "Primer cuartil de 2, 6, 8, 10 y 18 cm",
            "Dos métodos",
            [("Mitad baja", "(2 + 6)/2 = 4"), ("Inclusivo", "Puesto 2 = 6")],
            "Identifica la regla usada antes de comparar cortes.",
        )
    elif n == 18:
        _orden(d, [3, "x", 9, 10, 13, 15, 17, 21], [[2, 3]], "Para Q1 de ocho minutos, x + 9 = 16.")
    elif n == 19:
        _cajas(
            d,
            [
                ("2025", [1.43, 6.83, 20.925, 38.28, 58.16]),
                ("2026", [1.11, 12.345, 21.215, 48.48, 91.72]),
            ],
            (0, 100, 20),
            "Caudales de noviembre en m³/s",
        )
    elif n == 20:
        _titulo(d, "Caja modificada de caudales en m³/s")
        x = lambda v: 67 + v * 1.464
        d.line(x(2.57), 124, x(66.22), 124, azul, 3)
        for v in [2.57, 66.22]:
            d.line(x(v), 113, x(v), 135, azul, 3)
        d.box(x(8.675), 99, x(53.495) - x(8.675), 50, celeste, 0, azul, 3)
        d.line(x(30.65), 99, x(30.65), 149, tinta, 3)
        d.line(x(120.725), 79, x(120.725), 170, verde, 3)
        d.text(x(120.725), 69, "Cerca · 120,725", 17, verde)
        d.dot(x(385.37), 124, 8, ocre)
        d.text(613, 99, "385,37", 19, ocre)
        for v in [0, 100, 200, 300, 400]:
            d.text(x(v), 199, v, 17, tinta)
        _nota(d, "El bigote alcanza 66,22. El Tigre queda como punto separado.")
    elif n == 21:
        _cajas(
            d,
            [("A", [10, 14, 20, 26, 30]), ("B", [10, 14, 20, 26, 30])],
            (10, 30, 2),
            "Longitud en cm. Las dos cajas coinciden.",
        )
    elif n == 22:
        _ojiva(
            d,
            [(0, 0), (10, 4), (20, 16), (30, 32), (40, 40)],
            (15, 10),
            "Consultas acumuladas y primer cuartil",
        )
    elif n == 23:
        _ojiva(
            d,
            [(0, 0), (5, 18), (10, 42), (20, 66), (30, 80)],
            (17.5, 60),
            "Pedidos acumulados y tercer cuartil",
        )
    elif n == 24:
        _ojiva(
            d,
            [(0, 0), (10, 5), (20, 5), (30, 14), (40, 20)],
            (10, 5),
            "Viajes acumulados y primera llegada al nivel cinco",
        )


def _distribuciones(d, n):
    if n == 25:
        _histograma(
            d,
            [-12, -9, -6, -3, 0],
            [4, 3, 2, 6],
            "Estaciones por intervalo de temperatura",
            "Grados Celsius. Se incluye el límite derecho.",
        )
    elif n == 26:
        _histograma(
            d,
            [0, 2, 6, 14],
            [3, 2.5, 1.5],
            "Altura en pasajeros por minuto de amplitud",
            "Minutos de espera. Las áreas son 6, 10 y 12 pasajeros.",
        )
    elif n == 27:
        _histograma(
            d,
            [0, 100, 200, 300, 400, 500],
            [4, 1, 0, 0, 1],
            "Estaciones por intervalo de precipitación",
            "Milímetros. Las clases vacías aportan cero a la suma.",
        )
    elif n == 28:
        _histograma(
            d,
            [480, 490, 500, 510, 520],
            [6, 12, 9, 3],
            "Paquetes por intervalo de masa",
            "Gramos. La clase con mayor frecuencia empieza en 490.",
        )
    elif n == 29:
        _cuadro(
            d,
            ["Marca", "Frecuencia", "Aporte"],
            [
                ["5 min", 4, 20],
                ["15 min", 6, 90],
                ["25 min", "x", "25x"],
                ["Total", "10 + x", "110 + 25x"],
            ],
            "La frecuencia desconocida interviene en ambas sumas.",
            [(4, 1), (4, 2)],
        )
    elif n == 30:
        _bandas(
            d,
            [("De 8 a 10", 3, "3 L"), ("De 10 a 14", 8, "8 L"), ("De 14 a 20", 9, "9 L")],
            10,
            "Cota del error total aportada por cada clase",
            "Escala de 0 a 10 litros. La suma es 20 litros.",
        )
    elif n == 31:
        _cuadro(
            d,
            ["Marca", "Desvío", "Frecuencia", "Aporte en min²"],
            [[5, "−10", 2, 200], [15, 0, 6, 0], [25, 10, 2, 200]],
            "La suma de cuadrados es 400. El divisor es diez.",
            [(2, 2), (2, 3)],
        )
    elif n == 32:
        _caminos(
            d,
            "Dos maneras de obtener la varianza en L²",
            "8 turnos",
            [("Distancias", "16/8 = 2"), ("Cuadrados", "171 − 169 = 2")],
            "La raíz de la varianza devuelve la medida en litros.",
        )
    elif n == 33:
        _titulo(d, "Cada punto representa un listón en su lote")
        for j, (titulo, a, b) in enumerate(
            [("Lote A", 1.8, 2.2), ("Marcas", 1, 3), ("Lote B", 0.2, 3.8)]
        ):
            y = 94 + 53 * j
            d.text(81, y - 6, titulo, 18, tinta)
            d.line(154, y, 630, y, gris, 2)
            for v in [a, b]:
                for i in range(2):
                    d.dot(154 + v * 119, y - 11 - 18 * i, 8, colores[j])
        for i in range(5):
            d.text(154 + i * 119, 225, str(i) + " cm", 17, gris)
    elif n == 34:
        _cuadro(
            d,
            ["Paquete", "Media", "Desviación", "Variación"],
            [["Pequeño", "100 g", "5 g", "5 %"], ["Grande", "500 g", "10 g", "2 %"]],
            "En verde se señala la menor medida de cada tipo de dispersión.",
            [(1, 2), (2, 3)],
        )
    elif n == 35:
        _cuadro(
            d,
            ["Marca en °C", "Desvío", "Frecuencia", "Aporte en °C²"],
            [["−10,5", "−5", 4, 100], ["−7,5", "−2", 3, 12], ["−4,5", "1", 2, 2], ["−1,5", "4", 6, 96]],
            "La suma 210 entre quince da una varianza de 14 °C².",
            [(i, 3) for i in range(1, 5)],
        )
    elif n == 36:
        _caminos(
            d,
            "Misma suma de cuadrados, diferentes divisores",
            "32 min²",
            [("A · Dividir por 8", "Raíz de 4 = 2"), ("B · Dividir por 16", "Raíz de 2 ≈ 1,41")],
            "La desviación se interpreta en minutos.",
        )
    elif n == 37:
        _cuadro(
            d,
            ["Noviembre de 2026", "Miles de m³", "Error absoluto"],
            [
                ["Repetir 2025", "65 622", 3753],
                ["Repetir aumento", "66 299", 3076],
                ["Dato preliminar", "69 375", "—"],
            ],
            "El error menor corresponde a repetir el aumento anterior.",
            [(2, 2)],
        )
    elif n == 38:
        _cuadro(
            d,
            ["Ventana", "Febrero", "Marzo", "Abril", "Mayo"],
            [["A abril", "593,0", "249,9", "55,4", "—"], ["A mayo", "—", "249,9", "55,4", "35,9"]],
            "Turbiedad en UNT. Los dos meses en verde se conservan.",
            [(1, 2), (1, 3), (2, 2), (2, 3)],
        )
    elif n == 39:
        _bandas(
            d,
            [("Histórico", 76.8, "76,8 mm"), ("2025", 147.9, "147,9 mm"), ("2026", 138.2, "138,2 mm")],
            160,
            "Precipitación de noviembre en Chachapoyas",
            "Una sola escala de 0 a 160 milímetros",
        )
    elif n == 40:
        _titulo(d, "Población urbana en el Perú, en porcentaje")
        _panel(d, 127, 127, "2017 · 82,4 %", 180)
        d.text(127, 79, "Censo", 19, azul)
        d.line(244, 52, 244, 204, gris, 2)
        d.text(463, 79, "Proyecciones", 19, verde)
        for j, t in enumerate(["2018", "2021", "2025"]):
            _panel(d, 338 + 125 * j, 127, t, 110, menta, verde)
            d.text(338 + 125 * j, 185, ["79,7 %", "81,5 %", "83,6 %"][j], 19, verde)
        _nota(d, "La fuente distingue dos tramos con diferente procedencia.")
    elif n == 41:
        _titulo(d, "Uso de internet. Diferencia en puntos porcentuales")
        for i, (titulo, v) in enumerate([("12 a 18", -2.8), ("19 a 24", 0.1), ("60 a más", 9.4)]):
            y = 77 + 52 * i
            d.text(99, y + 8, titulo, 20, tinta)
            x = 375 + v * 22
            d.box(min(375, x), y - 11, abs(v) * 22, 22, colores[i], 0)
            d.text(x + (38 if v > 0 else -38), y + 7, _cifra(v), 19, colores[i])
        d.line(375, 55, 375, 199, gris, 2)
        for v in [-8, 0, 8]:
            d.text(375 + v * 22, 227, v, 18, tinta)
    elif n == 42:
        _cajas(
            d,
            [("A", [8, 9, 10.5, 13, 30]), ("B", [3, 5, 9, 13, 16])],
            (0, 30, 5),
            "Horario de atención. Espera en minutos",
        )


def _azar(d, n):
    if n == 43:
        _segmentos(
            d,
            "Estaciones de Puno en azul y de otros lugares en verde",
            [("Todas", 6, 9), ("15 días o más", 4, 5)],
            "Cada fila representa su propio total de estaciones.",
        )
    elif n == 44:
        _cuadro(
            d,
            ["Lectura", "Renovados", "Sin renovar", "Total"],
            [["Cuentos", 24, 16, 40], ["Otros", 18, 42, 60], ["Total", 42, 58, 100]],
            "Entre las renovaciones, 24 de 42 son de cuentos.",
            [(1, 1), (2, 1), (3, 1)],
        )
    elif n == 45:
        _segmentos(
            d,
            "Tarjetas con estrella en azul y sin ella en verde",
            [("Con borde", 8, 12), ("Sin borde", 12, 18), ("Todo el mazo", 20, 30)],
            "Al inicio las tres tasas coinciden.",
        )
    elif n == 46:
        _cuadro(
            d,
            ["Rutas", "Sol", "Valle"],
            [["Cortas", "90 %", "80 %"], ["Largas", "40 %", "30 %"], ["En conjunto", "45 %", "75 %"]],
            "El liderazgo cambia al reunir las rutas de cada equipo.",
            [(1, 1), (2, 1), (3, 2)],
        )
    elif n == 47:
        _cuadro(
            d,
            ["Etiquetas", "Con alerta", "Sin alerta", "Total"],
            [["Deterioradas", 40, 10, 50], ["En buen estado", 95, 855, 950], ["Total", 135, 865, 1000]],
            "Las alertas de ambos grupos forman el denominador.",
            [(1, 1), (2, 1), (3, 1)],
        )
    elif n == 48:
        _cuadro(
            d,
            ["Turno", "Visitas", "Total", "Probabilidad"],
            [["Mañana", 10, 16, "10/16"], ["Tarde", 0, 4, "0/4 = 0"], ["Noche", 0, 0, "No definida"]],
            "Una condición sin tarjetas no admite un sorteo.",
            [(2, 2), (3, 2)],
        )
    elif n == 49:
        _caminos(
            d,
            "Se extraen dos tarjetas del mismo lugar",
            "9 tarjetas",
            [("Pachacámac", "4/9 × 3/8"), ("Pómac", "3/9 × 2/8"), ("Huacachina", "2/9 × 1/8")],
            "Los tres caminos suman 20/72, que equivale a 5/18.",
        )
    elif n == 50:
        _caminos(
            d,
            "Probabilidad de llegar a una tarjeta con ave",
            "Dos cajas",
            [("Río · 1/4", "1/4 × 1/2 = 1/8"), ("Lago · 3/4", "3/4 × 1/6 = 1/8")],
            "La pista deja dos caminos con el mismo peso.",
        )
    elif n == 51:
        _cuadro(
            d,
            ["Fin de la ronda", "Camino", "Probabilidad"],
            [
                ["Primer turno", "C", "1/3"],
                ["Segundo turno", "O, C", "4/15"],
                ["Tercer turno", "O, O, C", "1/5"],
                ["Sin acierto", "O, O, O", "1/5"],
            ],
            "C indica cacao. O indica otro producto.",
            [(3, 2), (4, 2)],
        )
    elif n == 52:
        _titulo(d, "Dos pasillos y cinco salas. En verde hay fotos.")
        for i, (y, ys) in enumerate([(89, [70, 105]), (177, [140, 175, 210])]):
            d.line(177, 132, 268, y, gris, 3)
            _panel(d, 331, y, "Izq. · 1/2" if not i else "Der. · 1/2", 139)
            for j, z in enumerate(ys):
                d.line(402, y, 518, z, verde if j == 0 else gris, 3)
                d.dot(518, z, 9, verde if j == 0 else gris)
                d.text(577, z + 6, "1/4" if not i else "1/6", 18, tinta)
        _panel(d, 115, 132, "Entrada", 132)
    elif n == 53:
        _titulo(d, "Días de la pareja. En verde los seis pares permitidos.")
        for i in range(1, 6):
            d.text(230 + i * 55, 74, i, 17, gris)
            d.text(244, 82 + i * 25, i, 17, gris)
            for j in range(1, 6):
                d.box(
                    207 + 55 * j,
                    63 + i * 25,
                    47,
                    24,
                    ("#e9eef4" if i >= j else fondo_oro if j == i + 1 else verde),
                    4,
                )
                if j > i:
                    d.text(
                        230 + j * 55,
                        82 + i * 25,
                        str(i) + "-" + str(j),
                        17,
                        ocre if j == i + 1 else blanco,
                    )
        d.text(135, 148, "Día menor", 19, gris)
        d.text(600, 75, "Día mayor", 18, gris)
        _nota(d, "En amarillo, los cuatro pares consecutivos descartados.")
    elif n == 54:
        _indicadores(
            d,
            "Elegir una foto de cada ambiente",
            ["Río", "Laguna", "Bosque"],
            [("5 fotos", "5/10"), ("3 fotos", "3/9"), ("2 fotos", "2/8")],
            "Un orden pesa 1/24. Hay seis órdenes favorables.",
        )
    elif n == 55:
        _titulo(d, "Las columnas muestran las seis parejas que suman siete.")
        for i, rotulo in enumerate(["Rojo", "Azul"]):
            y = 99 + i * 70
            d.text(107, y + 7, rotulo, 21, tinta)
            for j in range(6):
                v = j + 1 if i == 0 else 6 - j
                x = 207 + j * 80
                d.box(x - 30, y - 28, 60, 56, verde if v % 2 == 0 else "#edf2f7", 8)
                d.text(x, y + 8, v, 23, blanco if v % 2 == 0 else tinta)
        _nota(d, "Cada pareja tiene exactamente un número par, marcado en verde.")
    elif n == 56:
        _titulo(d, "Cuatro sectores para Clara y tres para Oscura")

        def punto(j, r):
            angulo = -pi / 2 + 2 * pi * j / 7
            return 186 + r * coseno(angulo), 143 + r * seno(angulo)

        for j in range(7):
            x, y = punto(j, 88)
            u, v = punto(j + 1, 88)
            d.path(f"M186 143 L{x} {y} A88 88 0 0 1 {u} {v}Z", azul if j < 4 else violeta, blanco, 2)
            x, y = punto(j + 0.5, 62)
            d.text(x, y + 7, "C" if j < 4 else "O", 19, blanco)
        d.text(484, 93, "Clara · 4/7 × 3/4 = 3/7", 21, azul)
        d.text(484, 147, "Oscura · 3/7 × 1/6 = 1/14", 21, violeta)
        d.text(484, 201, "Total · 3/7 + 1/14 = 1/2", 21, tinta)
    elif n == 57:
        _cuadro(
            d,
            ["Camino", "Probabilidad", "Con base 125"],
            [
                ["Rojo, Rojo", "9/25", "45/125"],
                ["Rojo, Azul, Rojo", "18/125", "18/125"],
                ["Azul, Rojo, Rojo", "18/125", "18/125"],
            ],
            "Tres maneras de ganar. Probabilidad total de 81/125.",
            [(1, 2), (2, 2), (3, 2)],
        )
    elif n == 58:
        _titulo(d, "Estrellas en cada bloque de veinte sorteos")
        d.line(77, 185, 643, 185, tinta, 2)
        for i, v in enumerate((2, 8, 4, 6, 5, 5)):
            x = 120 + i * 96
            d.box(x - 31, 185 - v * 14, 62, v * 14, colores[i % 2], 3)
            d.text(x, 176 - v * 14, v, 18, colores[i % 2])
            d.text(x, 209, i + 1, 17, tinta)
        _nota(d, "Número de bloque en la secuencia de la simulación")
    elif n == 59:
        _cuadro(
            d,
            ["Franjas", "Operación", "Coincidencias"],
            [[10, "9 × 10 / 24", "3,75"], [12, "9 × 12 / 24", "4,5"], [8, "9 × 8 / 24", "3"]],
            "Solo una de las propuestas produce una cantidad entera.",
            [(3, 2)],
        )
    elif n == 60:
        _cajas(
            d,
            [("Laguna", [4, 5, 7.5, 11, 18]), ("Nevado", [6, 7, 8.5, 12.5, 15])],
            (0, 18, 2),
            "Minutos de espera en los dos módulos",
        )


def datos10(clave):
    """Representa un caso de distribución de datos, muestreo o azar de cuarto grado."""
    n = int(clave)
    ficha = _fichas()[n]
    d = SVG((n - 1) % 5)
    d.box(17, 13, 686, 238, blanco, 18)
    if n <= 12:
        _investigar(d, n)
    elif n <= 24:
        _localizar(d, n)
    elif n <= 42:
        _distribuciones(d, n)
    else:
        _azar(d, n)
    d.cap(ficha["diagram"]["title"])
    return d.out()
