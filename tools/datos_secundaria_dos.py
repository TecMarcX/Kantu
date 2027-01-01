"""Gráficos de datos e incertidumbre para segundo de secundaria."""

import json
import re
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
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g08mad.json"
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


def _columnas(d, filas, n):
    # La anchura sigue los límites numéricos, incluso en el caso de amplitudes diferentes.
    etiquetas = {
        7: ("Tiras", "Longitud en centímetros"),
        9: ("Paquetes", "Masa en gramos"),
        10: ("Intervenciones", "Duración en segundos"),
        11: ("Trabajos", "Duración en minutos"),
        12: ("Filas con cifra en 2025", "Temperatura media anual en °C"),
        13: ("Búsquedas", "Duración en minutos"),
        14: ("Registros de 2025", "Precipitación anual en milímetros"),
        15: ("Figuras", "Altura en centímetros"),
        16: ("Ámbitos de 2025", "Logro satisfactorio en Matemática (%)"),
        18: ("Casos por minuto", "Duración en minutos"),
        19: ("Casos", "Marcas de clase en segundos"),
    }
    eje, titulo = etiquetas[n]
    intervalos = [list(map(int, re.findall(r"\d+", fila[0]))) for fila in filas]
    valores = [int(fila[1 if n == 11 else -1]) for fila in filas]
    a, b = intervalos[0][0], intervalos[-1][1]

    def x(v):
        return 70 + 600 * (v - a) / (b - a)

    superior = 2 * ((max(valores) + 1) // 2)

    def y(v):
        return 192 - 128 * v / superior

    _regla(d, 70, 670, 192, 64, [0, superior // 2, superior], eje)
    if n in (10, 19):
        d.dot(498, 31, 6, violeta)
        d.text(515, 37, "Centro de clase" if n == 10 else "Polígono", 18, violeta, True, 165, "start")
    if n == 18:
        d.text(668, 36, "Área = casos", 18, violeta, True, 265, "end")
    centros = []
    for k, ((inicio, fin), cuenta) in enumerate(zip(intervalos, valores)):
        medio = (inicio + fin) / 2
        if cuenta:
            d.box(
                x(inicio),
                y(cuenta),
                x(fin) - x(inicio),
                192 - y(cuenta),
                menta if k % 2 else celeste,
                0,
                verde if k % 2 else azul,
                2,
            )
        d.text(x(medio), y(cuenta) - 11, cuenta, 20, tinta)
        if n == 18:
            d.text(
                x(medio),
                y(cuenta / 2) + 6,
                f"{int(filas[k][1])} casos",
                18,
                violeta,
                True,
                x(fin) - x(inicio) - 10,
            )
        if n == 19:
            d.text(x(medio), 214, _cifra(medio), 18, violeta)
        else:
            d.text(x(inicio), 214, inicio, 17, gris)
            if n == 10:
                d.text(x(medio), 214, _cifra(medio), 17, violeta)
        centros.append((x(medio), y(cuenta)))
    if n != 19:
        d.text(x(b), 214, b, 17, gris)
    if n == 19:
        for p, q in zip(centros, centros[1:]):
            d.line(*p, *q, violeta, 4)
    if n in (10, 19):
        for punto in centros:
            d.dot(*punto, 6, violeta, blanco, 1.5)
    d.text(369, 239, titulo, 18, gris)


def _corrimiento(d, filas):
    for j, origen in enumerate([0, 2]):
        izquierda = 55 + 337 * j

        def x(v):
            return izquierda + 288 * v / 14

        _regla(d, izquierda, x(14), 185, 64, [0, 3, 6], f"Casos · inicio en {origen} s")
        for k, fila in enumerate(filas):
            inicio = origen + 4 * k
            total = int(fila[1 + j * 2])
            alto = 121 * total / 6
            d.box(
                x(inicio),
                185 - alto,
                x(inicio + 4) - x(inicio),
                alto,
                [celeste, menta][j],
                0,
                [azul, verde][j],
                2,
            )
            d.text(x(inicio + 2), 175 - alto, total, 18)
            d.text(x(inicio), 207, inicio, 17, gris)
        d.text(x(origen + 12), 207, origen + 12, 17, gris)
        d.text(x(7), 235, "Segundos", 18, gris)


def _poligonos(d, filas, n):
    # Las dos distribuciones comparables comparten origen, escala y marcas.
    if n == 20:
        marcas = [2] + [int(f[1]) for f in filas] + [22]
        series = [[0] + [int(f[-1]) for f in filas] + [0]]
        titulo, eje, techo = "Minutos · marcas de clase", "Maquetas", 6
    elif n == 21:
        marcas = [1, 3, 5, 7]
        series = [[int(f[j]) * 100 / sum(int(g[j]) for g in filas) for f in filas] for j in (1, 2)]
        titulo, eje, techo = "Minutos · marcas de clase", "Porcentaje", 50
    elif n == 22:
        marcas = [int(f[1]) for f in filas]
        series = [[int(f[-1]) for f in filas]]
        titulo, eje, techo = "Gramos · marcas de clase", "Piezas", 8
    elif n == 23:
        marcas = [8.5, 9.5, 10.5, 11.5]
        series = [[int(f[j]) for f in filas] for j in (1, 2)]
        titulo, eje, techo = "Años de estudio · marcas de clase", "Ámbitos", 14
    else:
        marcas = [2022, 2023, 2024, 2025]
        series = [[19.1, 18.4, None, 18.5]]
        titulo, eje, techo = "Año de evaluación", "Nivel satisfactorio (%)", 20
    piso = 18 if n == 24 else 0

    def x(v):
        return 96 + 548 * (v - marcas[0]) / (marcas[-1] - marcas[0])

    def y(v):
        return 188 - 121 * (v - piso) / (techo - piso)

    _regla(d, 69, 674, 188, 67, [piso, (piso + techo) / 2, techo], eje)
    if n == 20:
        d.dot(444, 30, 6, blanco, azul, 3)
        d.text(460, 36, "Puntos de cierre", 18, azul, True, 201, "start")
    if n == 24:
        d.text(668, 36, "Escala de 18 % a 20 %", 17, gris, True, 256, "end")
        d.box(x(2024) - 65, 74, 130, 106, "#f1f4f8", 8)
        d.text(x(2024), 133, "Sin cifra", 19, gris)
    for marca in marcas:
        d.text(x(marca), 213, _cifra(marca), 18, gris)
    d.text(364, 238, titulo, 19, gris)
    for j, valores in enumerate(series):
        color = [azul, violeta][j]

        def simbolo(a, b, hueco=False):
            if j:
                d.box(a - 6, b - 6, 12, 12, color, 1, blanco, 1.5)
            else:
                d.dot(
                    a, b, 6, blanco if hueco else color, color if hueco else blanco, 2 if hueco else 1.5
                )

        if len(series) == 2:
            origen = 390 + 149 * j
            simbolo(origen, 30)
            d.text(
                origen + 15,
                36,
                (["Taller A", "Taller B"] if n == 21 else ["2015", "2025"])[j],
                18,
                color,
                True,
                105,
                "start",
            )
        for a, b, u, v in zip(marcas, marcas[1:], valores, valores[1:]):
            if None not in (u, v):
                d.line(x(a), y(u), x(b), y(v), color, 3.5)
        for k, (m, v) in enumerate(zip(marcas, valores)):
            if v is None:
                continue
            coincide = len(series) > 1 and series[1 - j][k] == v
            if j and coincide:
                continue
            if coincide:
                d.box(x(m) - 9, y(v) - 9, 18, 18, violeta, 1)
            simbolo(x(m), y(v), v == 0)
            if v:
                desfase = -12
                if len(series) > 1 and v < series[1 - j][k]:
                    if y(v) < 162:
                        desfase = 23
                    else:
                        d.text(x(m) + (-18 if k == 0 else 18), y(v) - 4, _cifra(v), 17, color)
                        continue
                d.text(x(m), y(v) + desfase, _cifra(v), 18, tinta if coincide else color)
    if n == 22:
        d.line(x(20), y(5) + 6, x(20), 188, violeta, 2)
        d.text(x(20), 213, "20", 18, violeta)
        d.text(649, 37, "20 g no es una marca", 18, violeta, True, 275, "end")


def _puntos(d, n):
    datos = (
        [4, 5, 5, 6, 6, 7, 30]
        if n == 27
        else [1, 3, 3, 3, 3, 3, 4, 4, 5, 7, 7, 7, 8, 8, 8, 9, 10, 10, 11, 11, 12, 13, 13, 13, 20]
    )

    def x(v):
        return 64 + (v - 1) * 590 / (max(datos) - 1)

    d.text(360, 42, "Cada punto es un turno" if n == 27 else "Cada punto es un ámbito territorial", 21)
    d.line(47, 181, 674, 181, tinta, 2)
    for v in range(1, max(datos) + 1):
        d.line(x(v), 181, x(v), 187, tinta, 1.5)
        if n != 27 or v in [1, 4, 5, 6, 7, 9, 12, 15, 18, 21, 24, 27, 30]:
            d.text(x(v), 205, v, 16, gris)
    for v, cuenta in Conteo(datos).items():
        for j in range(cuenta):
            d.dot(x(v), 165 - 22 * j, 9, violeta if v == (30 if n == 27 else 3) else azul)
    if n == 27:
        d.text(x(9) + 5, 102, "Media de 9 min", 18, verde)
        d.line(x(9), 116, x(9), 179, verde, 2)
        d.text(x(30) - 42, 132, "30 min", 18, violeta)
    d.text(360, 236, "Duración en minutos" if n == 27 else "Provincias por ámbito", 20, gris)


def _franjas(d, datos, titulo, maximo=100):
    d.text(360, 42, titulo, 20)
    alto = 168 / len(datos)
    for i, (rotulo, v, etiqueta) in enumerate(datos):
        y = 56 + (i + 0.5) * alto
        c = [azul, verde, violeta, ocre][i % 4]
        d.text(178, y + 6, rotulo, 18, gris, True, 150, "end")
        d.box(193, y - 11, 368, 22, "#e9eff4", 3)
        d.box(193, y - 11, 368 * v / maximo, 22, c, 3)
        d.text(573, y + 6, etiqueta, 18, c, True, 108, "start")


def _piezas(d, datos):
    for i, (nombre, detalle) in enumerate(datos):
        y = 55 + i * 75
        color = [azul, verde, violeta][i]
        d.box(37, y - 25, 220, 52, color, 12)
        d.text(147, y + 7, nombre, 21, blanco, True, 205)
        d.arrow(270, y, 320, y, color, 3)
        d.box(333, y - 25, 350, 52, [celeste, menta, lila][i], 11)
        d.text(508, y + 7, detalle, 22, tinta, True, 325)


def _tramos(d, n):
    if n == 4:
        v = [0, 3, 11]
        datos = ["Patio", "Fila", "Atención"]
        textos = ["9 h 02", "9 h 05", "9 h 13"]
        d.text(360, 42, "Minutos desde el ingreso al patio", 21)
        for i in range(12):
            t = 75 + 52 * i
            d.line(t, 132, t, 138, tinta, 2)
            d.text(t, 159, i, 16, gris)
        for i, x in enumerate(v):
            t = 75 + 52 * x
            color = [violeta, azul, verde][i]
            if i < 2:
                d.line(t, 125, 75 + 52 * v[i + 1], 125, [violeta, verde][i], 5)
            d.dot(t, 125, 9, color)
            d.text(t, 80, datos[i], 18, color)
            d.text(t, 104, textos[i], 18, gris)
        d.text(153, 206, "3 min", 19, violeta)
        d.text(439, 206, "8 min en fila", 19, verde)
        d.line(75, 181, 230, 181, violeta, 3)
        d.line(231, 181, 647, 181, verde, 3)
    elif n == 8:
        d.text(360, 42, "Seis intervalos de cinco minutos", 21)

        def x(v):
            return 64 + (v - 5) * 19.6

        for j, a in enumerate(range(5, 35, 5)):
            d.box(x(a), 108, 98, 45, celeste if j % 2 == 0 else menta, 0, gris, 1)
            d.text(x(a) + 49, 137, f"[{a}, {a+5})", 17)
        for v in [7, 31]:
            d.line(x(v), 91, x(v), 107, violeta, 2)
            d.dot(x(v), 106, 6, violeta)
            d.text(x(v), 80, str(v) + " min", 19, violeta)
        for v in range(5, 36, 5):
            d.text(x(v), 181, v, 17, gris)
        d.text(360, 222, "El límite izquierdo se incluye y el derecho se excluye", 19, azul)
    else:
        d.text(360, 45, "Cantidad compatible con el porcentaje", 20)

        def x(v):
            return 82 + (v - 54) * 187

        d.line(x(54), 127, x(57), 127, gris, 2)
        d.line(x(54.75), 127, x(56.25), 127, verde, 9)
        for v in [54, 55, 56, 57]:
            d.dot(x(v), 127, 8, azul if v in [55, 56] else gris, blanco, 1.5)
            d.text(x(v), 162, v, 21, azul if v in [55, 56] else gris)
        for v in [54.75, 56.25]:
            d.dot(x(v), 127, 8, verde if v == 54.75 else blanco, verde, 3)
            d.text(x(v), 91, _cifra(v), 19, verde)
        d.text(360, 220, "Dos enteros dentro del intervalo", 19, gris)


def _dados(d, n):
    texto = {
        35: ("Suma igual a 7", "6 de 36 casillas", "Las demás sumas", "30 casillas"),
        38: ("Por lo menos un seis", "11 parejas", "Sin ningún seis", "25 parejas"),
        42: ("Azul mayor", "15 parejas", "Verde mayor", "15 parejas"),
    }[n]
    d.text(201, 34, "Columna · dado verde", 17, verde)
    for i in range(1, 7):
        d.text(44 + 45 * i, 58, i, 17, verde)
        d.text(50, 67 + 26 * i, i, 17, azul)
        for j in range(1, 7):
            if n == 35:
                contenido = i + j
                fondo, color = (azul, blanco) if contenido == 7 else (celeste, tinta)
            elif n == 38:
                contenido = f"({i},{j})"
                fondo, color = (azul, blanco) if 6 in (i, j) else (celeste, tinta)
            else:
                contenido = "A" if i > j else "V" if i < j else "="
                fondo, color = (
                    (azul, blanco) if i > j else (verde, blanco) if i < j else (fondo_oro, ocre)
                )
            d.box(44 + 45 * j - 21, 67 + 26 * i - 17, 42, 24, fondo, 4)
            d.text(44 + 45 * j, 67 + 26 * i, contenido, 15, color)
    d.text(519, 50, "Fila · dado azul", 18, azul)
    for k in range(2):
        d.box(373, 64 + 62 * k, 295, 54, celeste if k == 0 else menta if n == 42 else "#edf2f7", 9)
        d.text(520, 86 + 62 * k, texto[2 * k], 18)
        d.text(520, 108 + 62 * k, texto[2 * k + 1], 18, azul if k == 0 else verde if n == 42 else gris)
    if n == 42:
        d.text(520, 220, "6 empates en la diagonal", 18, ocre)
    elif n == 38:
        d.text(520, 218, "Par de caras · fila y columna", 17, gris)
    else:
        d.text(520, 218, "Cada casilla indica la suma", 17, gris)


def _numeros(d, filas, n):
    if n == 37:
        d.text(360, 43, "Múltiplos en veinte tarjetas", 21)
        for i in range(1, 21):
            x = 62 + (i - 1) % 10 * 66
            y = 86 + (i - 1) // 10 * 53
            color = violeta if i == 15 else azul if i % 3 == 0 else verde if i % 5 == 0 else "#edf2f7"
            d.box(x - 27, y - 21, 54, 42, color, 8)
            d.text(x, y + 7, i, 21, tinta if color == "#edf2f7" else blanco)
        for k, (color, etiqueta) in enumerate(
            [(azul, "Solo de 3"), (verde, "Solo de 5"), (violeta, "De ambos"), (gris, "Ninguno")]
        ):
            d.text(114 + 161 * k, 210, etiqueta, 19, color)
    elif n == 33:
        d.text(360, 41, "Número de caras en tres lanzamientos", 21)
        for k, (caras, ramas, cuenta) in enumerate(filas):
            x = 126 + 157 * k
            d.text(x, 220, caras + " cara" + ("" if k == 1 else "s"), 18, gris)
            for j, numero in enumerate(ramas.split(", ")):
                d.box(x - 62, 154 - j * 46, 124, 37, [azul, verde, violeta, ocre][k], 6)
                d.text(x, 180 - j * 46, numero, 21, blanco)
    elif n == 31 or n == 32:
        d.text(360, 45, "Una actividad en cada sala" if n == 31 else "Decenas y unidades posibles", 21)
        for k, fila in enumerate(filas):
            y = 88 + k * 58
            color = [azul, verde, violeta][k]
            d.box(45, y - 20, 140, 40, color, 8)
            d.text(115, y + 7, ("Sala " if n == 31 else "Empieza en ") + fila[0], 18, blanco, True, 130)
            d.arrow(201, y, 237, y, color, 3)
            for j, v in enumerate(fila[1:]):
                ancho = 430 / (len(fila) - 1)
                d.box(251 + j * ancho, y - 20, ancho - 12, 40, [celeste, menta, lila][k], 8)
                d.text(245 + (j + 0.5) * ancho, y + 7, v, 21)
    elif n == 34:
        for j in range(2):
            x = 83 + j * 332
            d.text(x + 109, 44, ("Sin" if j else "Con") + " devolución", 20)
            for k, a in enumerate("ABC"):
                for l, b in enumerate("ABC"):
                    quitado = j and a == b
                    par = a + b
                    color = celeste if "C" in par else "#ffd8cc"
                    d.box(x + l * 76, 61 + 47 * k, 70, 41, "#f2f5f8" if quitado else color, 6)
                    d.text(
                        x + l * 76 + 35,
                        89 + 47 * k,
                        "—" if quitado else par,
                        20,
                        gris if quitado else tinta,
                    )
            d.text(x + 108, 228, ("2 de 6" if j else "4 de 9") + " con dos rojas", 18, ocre)
    elif n == 36:
        d.text(360, 39, "Tres elecciones entre rojo y azul", 20)
        for i, fila in enumerate(filas):
            y = 73 + 45 * i
            for j, v in enumerate(fila[0].split(" y ") + [fila[1]]):
                x = 92 + 82 * j
                d.dot(x, y, 18, "#b73d3f" if v == "R" else azul)
                d.text(x, y + 6, v, 18, blanco)
            d.arrow(295, y, 345, y, verde, 3)
            d.text(384, y + 6, "Se repite el " + fila[2].lower(), 19, tinta, True, 285, "start")
    elif n == 39:
        for j, (nombre, cantidad) in enumerate([("A · dados", 10), ("B · tarjeta", 9)]):
            x = 65 + 333 * j
            d.text(x + 127, 44, nombre, 21)
            for v in range(72):
                d.box(
                    x + v % 12 * 22,
                    62 + v // 12 * 23,
                    19,
                    20,
                    [azul, verde][j] if v < cantidad else "#e4edf5",
                    3,
                )
            d.text(x + 127, 227, f"{cantidad} de 72", 21, [azul, verde][j])
    elif n == 44:
        for j, (pasado, _, _) in enumerate(filas):
            y = 87 + 99 * j
            for k, v in enumerate(pasado):
                d.dot(63 + 55 * k, y, 22, celeste if v == "C" else menta)
                d.text(63 + 55 * k, y + 7, v, 20, azul if v == "C" else verde)
            for signo, v in [(-1, "C"), (1, "S")]:
                d.line(376, y, 461, y + 24 * signo, gris, 3)
                d.text(500, y + 7 + 24 * signo, v, 21, azul if signo < 0 else verde)
                d.text(594, y + 7 + 24 * signo, "1/2", 20)
        d.text(196, 40, "Historial", 20)
        d.text(549, 40, "Siguiente", 20)
    elif n == 43:
        d.text(360, 44, "Sumas de doce rondas", 21)
        cuentas = Conteo([7, 5, 8, 6, 3, 9, 4, 6, 10, 7, 5, 8])
        d.line(47, 167, 681, 167, tinta, 2)
        for i in range(2, 14):
            x = 65 + 54 * (i - 2)
            d.text(x, 192, i, 18, ocre if i == 13 else tinta)
            for j in range(cuentas[i]):
                d.dot(x, 141 - j * 41, 14, azul)
            if i not in cuentas:
                d.text(x, 143, "0", 22, ocre if i == 13 else gris)
        d.text(360, 226, "Cada punto es una ronda · el máximo posible es 12", 18, gris)
    else:
        resultados = [int(f[j]) for j in [1, 3] for f in filas]
        _regla(d, 69, 670, 192, 66, [0, 12, 24], "Apariciones en 200 rondas")
        d.text(644, 36, "Primos destacados", 18, violeta, True, 218, "end")
        for i, total in enumerate(resultados):
            color = violeta if i in [2, 3, 5, 7] else "#adc6dc"
            x = 100 + i * 60
            y = 192 - total * 126 / 24
            d.box(x - 20, y, 40, 192 - y, color, 0)
            d.text(x, y - 8, total, 17, tinta)
            d.text(x, 216, i, 18, violeta if color == violeta else tinta)
        d.text(360, 238, "Dígito", 17, gris)


def datos8(clave):
    n = int(clave)
    ficha = _fichas()[n]
    filas = ficha["table"]["rows"]
    d = SVG((n - 1) % 5)
    d.box(16, 12, 688, 237, blanco, 14)
    if n in [1, 3, 6, 26]:
        _piezas(d, [(k["label"], k["detail"]) for k in ficha["diagram"]["items"]])
    elif n == 2:
        _franjas(
            d,
            [
                ("Ica, 2024", 7.8, "7,8 mm"),
                ("Ica, 2025", 53.6, "53,6 mm"),
                ("Tacna, 2024", 19.2, "19,2 mm"),
                ("Tacna, 2025", 13.2, "13,2 mm"),
            ],
            "Precipitación anual · escala de 0 a 60 mm",
            60,
        )
    elif n in [4, 8, 45]:
        _tramos(d, n)
    elif n == 5:
        _franjas(
            d,
            [("Sección " + f[0], int(f[2]) / int(f[1]) * 100, f[2] + " de " + f[1]) for f in filas],
            "Proporción de cupos · escala de 0 a 100 %",
        )
    elif n == 17:
        _corrimiento(d, filas)
    elif 7 <= n <= 19:
        _columnas(d, filas, n)
    elif 20 <= n <= 24:
        _poligonos(d, filas, n)
    elif n in (27, 30):
        _puntos(d, n)
    elif n in [25, 28]:
        d.text(
            360,
            44,
            "Carteles por mesa · media de 9" if n == 25 else "Tarjetas por mesa · media de 5",
            20,
        )
        factor = 9 if n == 25 else 11
        for j, fila in enumerate(filas):
            for k, v in enumerate(fila[1:]):
                x = 120 + k * 120 + (j * 44 - 22 if n == 28 else 0)
                d.box(x - 19, 191 - int(v) * factor, 38, int(v) * factor, [azul, verde][j], 0)
                if n == 25:
                    d.text(x, 173, v, 18, blanco)
                else:
                    d.text(x, 183 - int(v) * factor, v, 17)
                if j == 0:
                    d.text(120 + k * 120, 211, "ABCDE"[k], 17)
        d.line(60, 191, 662, 191, tinta, 2)
        altura = 191 - factor * (9 if n == 25 else 5)
        for x in range(60, 660, 18):
            d.line(x, altura, x + 8, altura, ocre, 2)
        if n == 28:
            d.text(180, 235, "Antes", 17, azul)
            d.text(350, 235, "Después", 17, verde)
            d.text(520, 235, "Media", 17, ocre)
        else:
            d.text(360, 236, "Mesa", 18, gris)
    elif n == 29:
        d.text(360, 43, "Cambios de ilustración a texto", 21)
        for j, fila in enumerate(filas):
            y = 80 + 54 * j
            d.text(110, y + 6, "Inicio" if j == 0 else f"{j} cambio" + ("s" if j > 1 else ""), 17)
            x = 205
            for k, v in enumerate(fila[1:]):
                w = int(v) * 15
                d.box(x, y - 19, w, 38, [azul, verde, violeta][k], 0)
                d.text(
                    x + w / 2, y + 6, v + " " + ["ilustr.", "texto", "audio"][k], 17, blanco, True, w - 8
                )
                x += w
        d.text(360, 237, "Total de cada fila · 30 respuestas", 17, gris)
    elif n in (35, 38, 42):
        _dados(d, n)
    elif n == 40:
        _franjas(
            d,
            [("Ámbitos", 20, "20 %"), ("Provincias", 1500 / 196, "≈ 7,65 %")],
            "Probabilidad · escala de 0 a 25 %",
            25,
        )
    elif n == 41:
        _franjas(
            d,
            [("Todas", 30, "30 %"), ("Ilustradas", 75, "75 %"), ("Cuentos", 50, "50 %")],
            "Cuentos ilustrados · escala de 0 a 100 %",
        )
    elif n == 46:
        d.text(360, 43, "Cien rondas · 32 aciertos, 48 fallos y 20 sin dato", 19)
        for j in range(100):
            x = 72 + j % 20 * 30
            y = 79 + j // 20 * 28
            d.box(x - 12, y - 12, 24, 24, verde if j < 32 else gris if j < 80 else fondo_oro, 4)
            d.text(x, y + 6, "A" if j < 32 else "F" if j < 80 else "?", 15, blanco if j < 80 else ocre)
        for i, (titulo, color) in enumerate([("Aciertos", verde), ("Fallos", gris), ("Sin dato", ocre)]):
            d.text(155 + i * 205, 231, titulo, 18, color)
    elif n == 47:
        _franjas(
            d,
            [("Tasa de 35 %", 70, "70 hojas"), ("Tasa de 45 %", 90, "90 hojas")],
            "Consumo previsto · escala de 0 a 100 hojas",
            100,
        )
    else:
        _numeros(d, filas, n)
    d.cap(ficha["diagram"]["title"])
    return d.out()
