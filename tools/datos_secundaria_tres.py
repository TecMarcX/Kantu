"""Gráficos de datos e incertidumbre para tercero de secundaria."""

import json
from math import cos as coseno, sin as seno, pi
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from collections import Counter as Conteo
from figures import (
    SVG,
    ink as tinta,
    gray as gris,
    mint as verde,
    blue as azul,
    violet as violeta,
    gold as dorado,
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
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g09mad.json"
    return {int(f["id"][-2:]): f for f in json.loads(ruta.read_text(encoding="utf8"))}


def _cifra(n):
    return f"{n:g}".replace(".", ",")


def _regla(d, desde, hasta, abajo, arriba, marcas, rotulo):
    for valor in marcas:
        y = abajo - (abajo - arriba) * (valor - marcas[0]) / (marcas[-1] - marcas[0])
        d.line(desde, y, hasta, y, cuadricula if valor != marcas[0] else tinta, 1.7)
        d.text(desde - 10, y + 6, _cifra(valor), 17, gris, True, 49, "end")
    d.line(desde, abajo, desde, arriba, tinta, 2)
    d.text(desde, 36, rotulo, 18, tinta, True, 460, "start")


def _valor(texto):
    return float(str(texto).replace(" ", "").replace(",", ".").replace("−", "-"))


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


def _segmentos(d, grupos, titulo, subtitulo):
    d.text(360, 40, titulo, 22)
    paso = 164 / len(grupos)
    for i, (nombre, primero, segundo) in enumerate(grupos):
        y = 61 + (i + 0.5) * paso
        x = 200 + 390 * primero / (primero + segundo)
        d.text(182, y + 6, nombre, 18, tinta, True, 155, "end")
        d.box(200, y - 18, x - 200, 36, azul, 1)
        d.box(x, y - 18, 590 - x, 36, verde, 1)
        d.text((200 + x) / 2, y + 6, primero, 18, blanco)
        d.text((590 + x) / 2, y + 6, segundo, 18, blanco)
        d.text(631, y + 7, primero + segundo, 19, gris)
    d.text(360, 239, subtitulo, 18, gris, True, 644)


def _serie(d, datos, titulos, unidad, referencia=None, franja=None):
    # El ancho de todos los tramos numéricos es el mismo, incluso si falta un valor en una serie.
    conjunto = [v for lista in datos for v in lista]
    minimo, maximo = min(conjunto), max(conjunto)
    if franja:
        minimo = min(minimo, franja[0])

    def x(v):
        return 146 + 492 * (v - minimo) / (maximo - minimo)

    d.text(360, 36, unidad, 21)
    for i, lista in enumerate(datos):
        y = 131 if len(datos) == 1 else 99 + i * 102
        color = [azul, verde][i]
        d.text(79, y - 7, titulos[i], 18, color, True, 100)
        centro = sum(lista) / len(lista) if referencia is None else referencia
        if franja:
            d.box(x(franja[0]), y - 71, x(franja[1]) - x(franja[0]), 71, menta, 2)
        d.line(128, y, 656, y, tinta, 2)
        d.line(x(centro), y - 53 if len(datos) > 1 else y - 69, x(centro), y, violeta, 3)
        for valor, frecuencia in Conteo(lista).items():
            for j in range(frecuencia):
                d.dot(x(valor), y - 10 - j * 16, 7.3, color, blanco, 1)
        for valor in sorted(set([*lista, centro] + (list(franja) if franja else []))):
            d.line(x(valor), y, x(valor), y + 4, tinta, 1.8)
            d.text(x(valor), y + 23, _cifra(valor), 17, violeta if valor == centro else gris)
    if len(datos) == 1:
        d.text(360, 203, "Media de " + _cifra(centro), 21, violeta)
        d.text(360, 232, "Cada punto representa una observación", 17, gris)


def _histograma(d, filas, inicio, paso, eje, unidad):
    valores = [int(f[-1]) for f in filas]
    maximo = max(valores)
    _regla(d, 72, 666, 193, 68, [0, maximo / 2, maximo], eje)
    ancho = 594 / len(valores)
    for i, v in enumerate(valores):
        alto = 125 * v / maximo
        x = 72 + i * ancho
        d.box(x, 193 - alto, ancho, alto, menta if i % 2 else celeste, 0, verde if i % 2 else azul, 2)
        d.text(x + ancho / 2, 184 - alto, v, 18)
    for i in range(len(filas) + 1):
        d.text(72 + i * ancho, 215, inicio + i * paso, 17, gris)
    d.text(369, 240, unidad, 18, gris)


def _poligono(d, filas, comparar):
    techo = 16 if comparar else 8
    _regla(
        d,
        67,
        663,
        192,
        63,
        [0, techo / 2, techo],
        "Ámbitos de asistencia" if comparar else "Equipos en el intervalo",
    )
    for z in range(2 if comparar else 1):
        color = [azul, verde][z]
        if comparar:
            d.dot(440 + 121 * z, 34, 6, color)
            d.text(482 + 121 * z, 40, 2015 + 10 * z, 19, color)
        puntos = []
        for i, f in enumerate(filas):
            x = 89 + 551 * i / (len(filas) - 1)
            y = 192 - 129 * int(f[z + 1 if comparar else 2]) / techo
            puntos.append((x, y))
            if z == 0:
                d.text(x, 215, f[0 if comparar else 1], 17)
        for p, q in zip(puntos, puntos[1:]):
            d.line(*p, *q, color, 3)
        for i, punto in enumerate(puntos):
            d.dot(*punto, 7 if z == 0 else 4.8, color, blanco, 1)
            if not comparar:
                d.text(punto[0], punto[1] - 12, filas[i][2], 18, azul)
    d.text(355, 240, "Marca de clase en %" if comparar else "Marca de clase en minutos", 18, gris)


def _casillas(d, rotulos, selecciones, titulo, nota):
    d.text(360, 42, titulo, 21, tinta, True, 622)
    for i, (nombre, serie) in enumerate(rotulos):
        y = 64 + (143 / len(rotulos)) * (i + 0.5)
        d.text(169, y + 6, nombre, 18, tinta, True, 144, "end")
        ancho = 477 / len(serie)
        for j, valor in enumerate(serie):
            activo = j in selecciones[i]
            x = 183 + j * ancho
            d.box(x, y - 16, ancho - 4, 32, verde if activo else celeste, 5)
            d.text(x + ancho / 2 - 2, y + 6, valor, 17, blanco if activo else tinta, True, ancho - 8)
    d.text(360, 236, nota, 18, gris, True, 638)


def _ramas(d, titulo, inicial, pares, respuestas):
    d.text(360, 42, titulo, 22, tinta, True, 644)
    for j, p in enumerate(pares):
        y = 90 + 101 * j
        d.arrow(209, 143, 266, y, gris, 3)
        d.arrow(433, y, 479, y, gris, 3)
        _panel(d, 350, y, p, 151, menta, verde)
        _panel(d, 588, y, respuestas[j], 195, fondo_oro, ocre)
    _panel(d, 113, 143, inicial, 171)


def _cuadrados(d, valores):
    m = sum(valores) / len(valores)
    d.text(360, 38, "Cada área es el cuadrado del desvío", 21)
    factor = 82 / max(abs(v - m) for v in valores)
    for i, v in enumerate(valores):
        x = 120 + 160 * i
        lado = abs(v - m) * factor
        d.text(x, 75, f"{_cifra(v)} − {_cifra(m)}", 19)
        d.box(
            x - lado / 2,
            176 - lado,
            lado,
            lado,
            celeste if v < m else menta,
            0,
            azul if v < m else verde,
            2,
        )
        d.text(x, 211, _cifra((v - m) ** 2), 21, tinta)
    d.text(360, 240, "Media de los datos = " + _cifra(m), 17, gris)


def _rejilla(d, titulo, etiquetas, condicion, nota):
    d.text(360, 40, titulo, 20)
    for j, t in enumerate(etiquetas):
        d.text(211 + j * 86, 74, t, 17)
    for i in range(4):
        y = 84 + 31 * i
        d.text(154, y + 21, "Sector " + str(i + 1), 16, gris, True, 104, "end")
        for j in range(len(etiquetas)):
            x = 170 + j * 86
            activo = condicion(i, j)
            d.box(x, y, 82, 27, verde if activo else celeste, 4)
            d.text(x + 41, y + 19, "Sí" if activo else "No", 16, blanco if activo else tinta)
    d.text(360, 235, nota, 18, gris)


def datos9(clave):
    n = int(clave)
    ficha = _fichas()[n]
    filas = ficha["table"]["rows"]
    d = SVG([0, 1, 2, 3, 4, 0, 1, 2, 3][(n - 1) // 6])
    d.box(19, 13, 682, 239, blanco, 18)
    if n == 1:
        d.text(360, 51, "Uso de computadoras · ejercicio 2024", 23)
        d.box(60, 97, 600, 60, verde, 4)
        d.box(60, 97, 600 * 0.931, 60, azul, 3)
        d.text(316, 136, "93,1 % utilizó", 25, blanco)
        d.line(639, 162, 639, 187, verde, 3)
        d.text(645, 211, "6,9 % no utilizó", 19, verde, True, 236, "end")
        d.text(62, 211, "Encuesta Económica Anual 2025", 18, gris, True, 339, "start")
    elif n == 2:
        _bandas(
            d,
            [(x, _valor(v), v + " %") for x, v in filas],
            100,
            "Uso por tipo de computadora en 2024",
            "Cada barra tiene una escala de 0 a 100 %",
        )
    elif n == 3:
        _bandas(
            d,
            [
                ("A · Ilustrada", 0.5, "0,5"),
                ("A · Escrita", 3.5, "3,5"),
                ("B · Ilustrada", 3.5, "3,5"),
                ("B · Escrita", 0.5, "0,5"),
            ],
            4,
            "Promedio por formato en dos repartos",
            "Aclaraciones por partida · escala de 0 a 4",
        )
    elif n == 4:
        d.text(360, 46, "Decisión de quien observa en segundo lugar", 20)
        for i, nombre in enumerate(["Sí", "No"]):
            d.text(309 + 184 * i, 79, nombre, 19)
            d.text(185, 120 + i * 62, "Primero, " + nombre.lower(), 17)
            for j in range(2):
                x = 252 + j * 184
                y = 87 + i * 62
                d.box(x, y, 134, 53, menta if i == j else fondo_oro, 7)
                d.text(x + 67, y + 35, filas[i][j + 1], 23, verde if i == j else ocre)
        d.text(360, 237, "Acuerdos en la diagonal, 4 + 2 = 6", 19, verde)
    elif n == 5:
        _segmentos(
            d,
            [(t, int(a), int(b)) for t, a, b in filas],
            "Doscientas invitaciones en la simulación",
            "Azul, respuestas · Verde, sin respuesta",
        )
    elif n == 6:
        _ramas(
            d,
            "Dos poblaciones distintas",
            "Año 2025",
            ["Registro", "Encuesta"],
            ["401 790 inscritos", "88,1 % matrícula"],
        )
    elif n == 7:
        _casillas(
            d,
            [("Original", "ABBCDE"), ("Corregida", "ABCDEF")],
            [{1, 2}, {1, 5}],
            "Comparación de los códigos B y F",
            "B tiene dos filas y F ninguna antes de corregir",
        )
    elif n == 8:
        _casillas(
            d,
            [("Código", [r[1] for r in filas]), ("Intento", range(1, 7))],
            [{0, 2, 5}] * 2,
            "Se conserva la primera aparición de cada código",
            "Los intentos 1, 3 y 6 completan la muestra",
        )
    elif n == 9:
        for j, titulo in enumerate(["Seis pares posibles", "Dos pares admitidos"]):
            x = 203 + j * 312
            d.text(x, 47, titulo, 21)
            puntos = [(x - 81, 87), (x + 81, 87), (x + 81, 205), (x - 81, 205)]
            for k, p in enumerate(puntos):
                for l in range(k + 1, 4):
                    if j == 0 or (k, l) in [(0, 1), (2, 3)]:
                        d.line(*p, *puntos[l], verde if j else azul, 3)
            for k, p in enumerate(puntos):
                d.dot(*p, 20, menta if j else celeste)
                d.text(p[0], p[1] + 7, "ABCD"[k], 20)
    elif n == 10:
        _casillas(
            d,
            [("Inicio " + r[0], r[1].split(", ")) for r in filas],
            [set(), set(), set(range(6)), set()],
            "Salto de cuatro en cada recorrido",
            "En verde, la selección que empieza en 3",
        )
    elif n == 11:
        _casillas(
            d,
            [("Día " + str(i + 1), [30, 60, 90]) for i in range(4)],
            [{2}] * 4,
            "Mañana, tarde y noche en ese orden",
            "Las cuatro casillas verdes forman el recorrido nocturno",
        )
    elif n == 12:
        for i, titulo in enumerate(["Dos salas completas", "Cinco por sala"]):
            x = 105 + 316 * i
            d.text(x + 100, 47, titulo, 20)
            for sala in range(4):
                d.text(x - 21, 88 + sala * 38, "ABCD"[sala], 18)
                for estante in range(10):
                    elegido = sala in (0, 2) if i == 0 else (estante + int(sala in (1, 2))) % 2 == 0
                    d.box(x + estante * 23, 68 + sala * 38, 18, 27, verde if elegido else celeste, 4)
        d.text(360, 237, "En verde, 20 estantes elegidos en cada plan", 18, gris)
    elif n == 13:
        _regla(d, 73, 662, 191, 66, [0, 50, 100], "Tasa en %")
        for i, (t, a, b) in enumerate(filas):
            x = 172 + 195 * i
            for j, v in enumerate([a, b]):
                h = 1.25 * _valor(v)
                centro = x + (-33 if j == 0 else 33)
                d.box(centro - 30, 191 - h, 60, h, [azul, verde][j], 0)
                d.text(centro, 185 - h, v, 17)
            d.text(x, 217, t, 18)
        d.text(435, 38, "Matrícula", 18, azul)
        d.text(585, 38, "Asistencia", 18, verde)
    elif n == 14:
        _histograma(d, filas, 82, 2, "Ámbitos", "Tasa de asistencia en % · 2025")
    elif n == 15:
        _poligono(d, filas, True)
    elif n == 16:
        _histograma(d, filas, 2, 3, "Pedidos", "Libros por pedido · se incluye el límite inferior")
    elif n == 17:
        _poligono(d, filas, False)
    elif n == 18:
        _serie(d, [[4, 4, 5, 5], [1, 1, 8, 8]], ["A", "B"], "Piezas por estuche · media común de 4,5")
    elif n == 19:
        _segmentos(
            d,
            [("Paradas", 3, 7), ("Libros", 24, 28)],
            "Proporción aportada por turno",
            "Azul, mañana · Verde, tarde · Total al extremo derecho",
        )
    elif n == 20:
        d.text(360, 46, "Faltantes y excedentes respecto de nueve", 21)
        for i in range(5):
            d.box(86 + 111 * i, 71, 103, 46, celeste, 5, azul, 2)
            d.text(137 + 111 * i, 101, "−3", 22, azul)
        for i in range(15):
            d.box(86 + 37 * i, 150, 29, 38, menta, 5)
            d.text(100 + 37 * i, 175, "+1", 16, verde)
        d.text(360, 226, "Cinco faltantes de 3 y quince excedentes de 1", 19)
    elif n == 21:
        _bandas(
            d,
            [
                (a + (" acierto" if a == "1" else " aciertos"), int(f), f + " rondas")
                for a, f, p in filas
            ],
            4,
            "Rondas por cantidad de aciertos",
            "Escala de 0 a 4 rondas",
        )
    elif n == 22:
        _bandas(
            d,
            [(a, _valor(b), b + " %") for a, b in filas],
            100,
            "Asistencia neta a secundaria en 2025",
            "Escala de 0 a 100 % · la barra nacional usa su propia base",
        )
    elif n == 23:
        _regla(d, 77, 662, 186, 63, [400, 450, 500, 550], "Miles de inscripciones")
        puntos = [
            (107 + 130 * i, 186 - 123 * (_valor(v) / 1000 - 400) / 150)
            for i, (anio, v) in enumerate(filas)
        ]
        for p, q in zip(puntos, puntos[1:]):
            d.line(*p, *q, verde, 3)
        for (x, y), (anio, v) in zip(puntos, filas):
            d.dot(x, y, 6, verde)
            d.text(x, y - 12, v, 17)
            d.text(x, 208, anio, 17)
        d.text(362, 238, "Las etiquetas de los puntos muestran conteos exactos", 17, gris)
    elif n == 24:
        d.text(360, 43, "Diferencias respecto de 100 tarjetas", 21)
        d.line(59, 165, 661, 165, gris, 2)
        for i, (dato, delta) in enumerate(filas):
            x = 110 + 125 * i
            valor = _valor(delta)
            d.box(x - 24, 165 - max(0, valor) * 9, 48, abs(valor) * 9, verde if valor > 0 else ocre, 2)
            d.text(x, (156 - valor * 9) if valor > 0 else (185 - valor * 9), delta, 18)
            d.text(x, 235, dato, 18, gris)
    elif n == 25:
        _cuadrados(d, [1, 3, 5, 7])
    elif n == 26:
        _casillas(
            d,
            [("Una vez", [2, 2, 6, 6]), ("Dos veces", [2, 2, 6, 6] * 2)],
            [{2, 3}, {2, 3, 6, 7}],
            "Mismas proporciones de doses y seises",
            "16 entre 4 y 32 entre 8 dan la misma varianza",
        )
    elif n == 27:
        _serie(d, [[4, 4, 10, 10]], ["Árboles"], "Cuatro parcelas · distancia de tres a la media")
    elif n == 28:
        _cuadrados(d, [1, 2, 3, 4])
    elif n == 29:
        _serie(d, [[2, 5, 5, 5, 5, 8]], ["Paquetes"], "Cuatro observaciones coinciden con la media")
    elif n == 30:
        _ramas(
            d,
            "Dos formas de dividir la suma de cuadrados",
            "Suma de 8",
            ["Divisor 3", "Divisor 2"],
            ["Raíz de 8/3", "Raíz de 4"],
        )
    elif n == 31:
        _serie(
            d,
            [[2, 5, 5, 8], [2, 2, 8, 8]],
            ["Sala A", "Sala B"],
            "Préstamos por jornada · media común de 5",
        )
    elif n == 32:
        _serie(
            d,
            [[3, 5, 7, 9], [7, 9, 11, 13]],
            ["Antes", "Después"],
            "Fichas por lote · la línea morada indica la media",
        )
    elif n == 33:
        _casillas(
            d,
            [("Paquetes", [2, 2, 4, 4]), ("Tarjetas", [12, 12, 24, 24])],
            [set(), set(range(4))],
            "Pedidos equivalentes, seis tarjetas por paquete",
            "Las distancias se multiplican por seis al convertir a tarjetas",
        )
    elif n == 34:
        _serie(
            d, [[2, 2, 2], [8, 8, 8]], ["Taller A", "Taller B"], "Kits por mesa · media conjunta de 5", 5
        )
    elif n == 35:
        _serie(
            d,
            [[3, 3, 3, 3, 8]],
            ["Solicitudes"],
            "Intervalo cerrado de 2 a 6 solicitudes",
            franja=(2, 6),
        )
    elif n == 36:
        _bandas(
            d,
            [(t, _valor(v), v) for t, v in filas],
            4000,
            "Nacimientos inscritos en cuatro ámbitos en 2025",
            "Escala de 0 a 4 000 inscripciones",
        )
    elif n == 37:

        def extremo(i):
            return f"{208+105*coseno(i*pi/3-pi/2):.1f} {133+105*seno(i*pi/3-pi/2):.1f}"

        for i in range(6):
            color = azul if i < 3 else verde if i < 5 else ocre
            d.path(f"M208 133L{extremo(i)}A105 105 0 0 1 {extremo(i+1)}Z", color, blanco, 2)
            d.text(
                208 + 65 * coseno((i + 0.5) * pi / 3 - pi / 2),
                139 + 65 * seno((i + 0.5) * pi / 3 - pi / 2),
                i + 1,
                17,
                blanco,
            )
        for i, (color, rotulo) in enumerate(
            [(azul, "Azul · 3/6"), (verde, "Verde · 2/6"), (ocre, "Naranja · 1/6")]
        ):
            d.box(377, 57 + 65 * i, 27, 27, color, 5)
            d.text(509, 78 + 65 * i, rotulo, 21, color)
    elif n == 38:
        _casillas(
            d,
            [("Pares", range(1, 13)), ("Múltiplos de 3", range(1, 13)), ("Unión", range(1, 13))],
            [
                {i - 1 for i in range(1, 13) if v(i)}
                for v in (lambda i: i % 2 == 0, lambda i: i % 3 == 0, lambda i: i % 2 == 0 or i % 3 == 0)
            ],
            "Las tarjetas 6 y 12 se cuentan una sola vez",
            "Verde, números que cumplen la condición de cada fila",
        )
    elif n == 39:
        d.box(70, 35, 580, 190, blanco, 10, gris, 2)
        d.dot(294, 127, 85, "none", azul, 3)
        d.dot(425, 127, 85, "none", verde, 3)
        d.text(279, 114, "Solo dibujo", 18, azul)
        d.text(442, 114, "Solo audio", 18, verde)
        for x, t in [(277, 14), (359, 8), (443, 10)]:
            d.text(x, 145, t, 22)
        d.text(568, 114, "Ninguno", 17, gris)
        d.text(568, 145, 8, 21)
        d.text(120, 78, "Total", 18)
        d.text(120, 110, "40", 24)
    elif n == 40:
        _casillas(
            d,
            [("4 de 15", [""] * 15), ("5 de 15", [""] * 15), ("6 de 20", [""] * 20)],
            [set(range(4)), set(range(5)), set(range(6))],
            "Cada rectángulo representa un diseño completo",
            "El objetivo exacto del 30 % solo se logra en la fila inferior",
        )
    elif n == 41:
        for i in range(6):
            x = 107 + 101 * i
            d.box(x - 42, 58, 84, 132, fondo_oro, 9, ocre, 1.5)
            if i == 0:
                d.dot(x, 124, 28, azul)
            elif i < 3:
                d.path(f"M{x} 91l-31 62h62Z", verde)
            else:
                d.box(x - 26, 98, 52, 52, violeta, 0)
            d.text(x, 219, i + 1, 18, gris)
        d.text(360, 41, "Cada tarjeta ocupa una de seis posibilidades", 19)
    elif n == 42:
        d.text(360, 45, "Umbrales de comunicación acordados en el aula", 21)
        for inicio, final, color in [(0.5, 0.8, azul), (0.8, 0.95, verde), (0.95, 1, ocre)]:
            d.box(70 + 1160 * (inicio - 0.5), 94, 1160 * (final - inicio), 45, color, 0)
        for i, v in enumerate([0.5, 0.8, 0.95, 1]):
            x = 70 + 1160 * (v - 0.5)
            d.line(x, 89, x, 146, tinta, 2)
            d.text(x, 76, _cifra(v), 17)
        for j, t in enumerate(["Probable", "Muy probable", "Casi seguro"]):
            d.dot(88 + 200 * j, 185, 9, [azul, verde, ocre][j])
            d.text(169 + 200 * j, 192, t, 18)
        d.text(360, 228, "El valor 1 queda reservado para un suceso seguro", 18, gris)
    elif n == 43:
        _casillas(
            d,
            [("Par", range(1, 7)), ("Múltiplo de 3", range(1, 7)), ("Ambos", range(1, 7))],
            [{1, 3, 5}, {2, 5}, {5}],
            "Un lanzamiento de un dado equilibrado",
            "Solo el 6 pertenece a los dos sucesos",
        )
    elif n == 44:
        _casillas(
            d,
            [("Caja A", ["E"] * 4 + [""] * 6), ("Caja B", ["E"] * 6 + [""] * 4)],
            [set(range(4)), set(range(6))],
            "Las diez tarjetas moradas de cada caja",
            "E indica estrella · 4 de 10 frente a 6 de 10",
        )
    elif n == 45:
        _rejilla(
            d,
            "Montaña en los sectores 1, 2 y 3 · río en dos tarjetas",
            ["Río", "Río", "Otra", "Otra", "Otra"],
            lambda i, j: i < 3 and j < 2,
            "Seis de veinte pares cumplen ambas condiciones",
        )
    elif n == 46:
        _ramas(
            d,
            "Amarilla en la segunda extracción",
            "5 azules, 3 amarillas",
            ["Sale azul", "Sale amarilla"],
            ["3 de 7 amarillas", "2 de 7 amarillas"],
        )
    elif n == 47:
        _rejilla(
            d,
            "Sol según el sector de giro y la ficha elegida",
            ["Ficha 1", "Ficha 2", "Ficha 3", "Ficha 4"],
            lambda i, j: j < (2 if i < 3 else 3),
            "Caja A en sectores 1 a 3 · caja B en el sector 4",
        )
    elif n == 48:
        _casillas(
            d,
            [("A", range(1, 9)), ("B", range(1, 9))],
            [{0, 1}, {6, 7}],
            "Dos sucesos sin resultados comunes",
            "El cruce vale cero y el producto vale 1/16",
        )
    elif n == 49:
        d.text(360, 43, "Asignación de los diez dígitos del simulador", 20)
        for j, rotulo in enumerate(["Antes", "Después"]):
            d.text(105, 101 + j * 77, rotulo, 18)
            for i in range(10):
                x = 178 + i * 51
                color = [azul, verde, ocre, gris][i % 4] if j == 0 or i < 8 else blanco
                d.box(x - 22, 71 + j * 77, 44, 46, color, 6, gris, 1)
                d.text(x, 101 + 77 * j, i, 20, tinta if color == blanco else blanco)
        d.text(360, 231, "Los dígitos 8 y 9 indican que se debe repetir el intento", 17, gris)
    elif n == 50:
        _bandas(
            d,
            [
                (
                    a + (" señal" if a == "1" else " señales"),
                    int(f),
                    f + (" caso" if f == "1" else " casos"),
                )
                for a, f in filas
            ],
            30,
            "Casos por cantidad de señales en tres giros",
            "Escala de 0 a 30 secuencias · 64 casos en total",
        )
    elif n == 51:
        d.text(360, 48, "Coincidencia entre uso de computadoras e internet", 20)
        d.line(75, 142, 631, 142, azul, 8)
        for valor, nombre, alto in [
            (87, "Límite inferior", 1),
            (87.4209, "Producto hipotético", -1),
            (93.1, "Límite superior", 1),
        ]:
            x = 75 + 556 * (valor - 87) / 6.1
            d.dot(x, 142, 8, violeta if alto < 0 else verde)
            d.line(x, 142 + alto * 9, x, 142 + alto * 26, gris, 2)
            alineacion = "start" if x < 300 else "end"
            d.text(
                x,
                149 + alto * 43,
                "87,42 % aprox." if alto < 0 else _cifra(valor) + " %",
                18,
                tinta,
                True,
                195,
                alineacion,
            )
            d.text(x, 149 + alto * 68, nombre, 17, gris, True, 240, alineacion)
    elif n == 52:
        _bandas(
            d,
            [
                ("Aula A", 60, "60 %"),
                ("Aula B", 37.5, "37,5 %"),
                ("Conjunto", 42, "42 %"),
                ("Modelo", 40, "40 %"),
            ],
            100,
            "Verde en la simulación y en el modelo",
            "Todas las barras usan una escala de 0 a 100 %",
        )
    elif n == 53:
        _segmentos(
            d,
            [("Población", 80, 20), ("Muestra", 10, 10)],
            "La misma cuota no implica el mismo peso",
            "Azul, cerámica · Verde, tejido · Total al extremo derecho",
        )
    elif n == 54:
        _serie(d, [[3, 5, 3, 5], [2, 6, 2, 6]], ["A", "B"], "Activaciones por bloque · centro en 4")
    d.cap(ficha["diagram"]["title"])
    return d.out()
