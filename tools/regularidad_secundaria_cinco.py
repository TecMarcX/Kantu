"""Gráficos de regularidad, equivalencia y cambio para quinto de secundaria."""

from functools import lru_cache as recordar
from pathlib import Path as Ruta
from math import sqrt as raiz, log as logaritmo
import json
from figures import SVG, ink as tinta, gray as gris, white as blanco

azul, verde, violeta, ocre = "#2157a4", "#06725e", "#6742a7", "#98420e"
celeste, menta, lila, crema = "#deedff", "#d7f4ea", "#f0e7ff", "#ffedcd"
colores = [azul, verde, violeta, ocre]
fondos = [celeste, menta, lila, crema]
linea = "#b9cbd7"


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g11mar.json"
    return {int(ficha["id"][-2:]): ficha for ficha in json.loads(ruta.read_text("utf8"))}


def _decimal(valor):
    return str(valor).replace(".", ",").replace("-", "−")


def _nota(d, texto):
    d.box(38, 198, 644, 40, tinta, 10)
    d.text(360, 225, texto, 20, blanco, True, 625)


def _titulo(d, texto):
    d.text(360, 47, texto, 23, tinta, True, 632)


def _columnas(d, cabecera, filas, nota, marcas=()):
    alto = 158 / (len(filas) + 1)
    ancho = 632 / len(cabecera)
    for i, fila in enumerate([cabecera, *filas]):
        assert len(fila) == len(cabecera)
        for j, v in enumerate(fila):
            x, y = 44 + j * ancho, 26 + alto * i
            resaltado = (i, j) in marcas
            d.box(
                x,
                y,
                ancho - 4,
                alto - 3,
                tinta if i == 0 else menta if resaltado else fondos[0] if i % 2 else "#f1f5f8",
                5,
            )
            d.text(
                x + (ancho - 4) / 2,
                y + alto / 2 + 5,
                v,
                min(21, alto * 0.56),
                blanco if i == 0 else verde if resaltado else tinta,
                True,
                ancho - 15,
            )
    _nota(d, nota)


def _serie(nombre, detalle, regla, desde=None, hasta=None, modo="curva", marcas=()):
    """Tramo de curva, nivel de comparación o serie de pares observados."""
    return (nombre, detalle, regla, desde, hasta, modo, marcas)


def _puntos(nombre, detalle, pares):
    return _serie(nombre, detalle, list(pares), modo="puntos")


def _secuencia(nombre, detalle, regla, desde, hasta):
    return _puntos(nombre, detalle, [(x, regla(x)) for x in range(desde, hasta + 1)])


def _nivel(nombre, valor):
    return _serie(nombre, "y = " + _decimal(valor), lambda x: valor, modo="nivel")


def _escala(inicio, fin, paso=1):
    return list(range(inicio, fin + 1, paso))


def _detalle(d, centro, texto):
    # Ubicación explícita del exponente para visores que no disponen de esas letras elevadas.
    for simbolo, letra in [("ˣ", "x"), ("ᵗ", "t"), ("ⁿ", "n")]:
        if simbolo in texto:
            prefijo, sufijo = texto.split(simbolo)
            anclaje = 597 + len(prefijo) * 4.7 - 6
            d.text(anclaje - 2, centro, prefijo, 19, tinta, True, 139, "end")
            d.text(anclaje + 4, centro - 9, letra, 15, tinta, True, 16)
            if sufijo:
                d.text(anclaje + 12, centro, sufijo, 19, tinta, True, 64, "start")
            return
    d.text(597, centro, texto, 19, tinta, True, 171)


def _plano(d, titulo, eje_x, eje_y, *series, guia=None, banda=None, rotulos_y=None):
    """Ejes lineales con marcas declaradas en las mismas unidades de la ficha."""
    izq, der, arriba, abajo = 93, 477, 60, 207
    a, b = eje_x[0], eje_x[-1]
    c, e = eje_y[0], eje_y[-1]

    def horizontal(x):
        return izq + (der - izq) * (x - a) / (b - a)

    def vertical(y):
        return abajo - (abajo - arriba) * (y - c) / (e - c)

    d.text((izq + der) / 2, 39, titulo, 19, tinta, True, 440)
    if banda:
        empieza, termina = banda
        d.box(
            horizontal(empieza),
            arriba,
            horizontal(termina) - horizontal(empieza),
            abajo - arriba,
            "#e2f8eb",
            0,
        )
    for y in eje_y:
        yy = vertical(y)
        d.line(izq, yy, der, yy, gris if y == 0 else linea, 2 if y == 0 else 1)
        d.text(izq - 12, yy + 6, rotulos_y[y] if rotulos_y else _decimal(y), 17, tinta, True, 58, "end")
    for x in eje_x:
        xx = horizontal(x)
        d.line(xx, arriba, xx, abajo, gris if x == 0 else linea, 2 if x == 0 else 1)
        d.text(xx, 234, _decimal(x), 17, tinta, True, 60)
    if guia is not None:
        for y in range(arriba, abajo, 11):
            d.line(horizontal(guia), y, horizontal(guia), min(abajo, y + 5), ocre, 2.4)
    salto = min(97, 212 / len(series))

    def punto(x, y, color, hueco=False, radio=5.8):
        if a <= x <= b and c - 1e-7 <= y <= e + 1e-7:
            d.dot(
                horizontal(x),
                vertical(y),
                radio,
                blanco if hueco else color,
                color if hueco else blanco,
                2.4 if hueco else 1.1,
            )

    for i, (nombre, detalle, regla, desde, hasta, modo, marcas) in enumerate(series):
        color = colores[i]
        centro = 133 + (i - (len(series) - 1) / 2) * salto
        alto = min(80, salto - 5)
        d.box(505, centro - alto / 2, 184, alto, fondos[i], 9)
        d.text(597, centro - (7 if alto < 54 else 9), nombre, 18, color, True, 172)
        _detalle(d, centro + (15 if alto < 54 else 18), detalle)
        if modo == "puntos":
            for x, y in regla:
                punto(x, y, color, radio=4.2 if len(regla) > 17 else 5.8)
            continue
        inicial = a if desde is None else desde
        final = b if hasta is None else hasta
        if modo == "nivel":
            yy = vertical(regla(0))
            for xx in range(izq, der, 15):
                d.line(xx, yy, min(der, xx + 8), yy, color, 2.5)
            continue
        if modo == "escalones":
            for x in range(inicial, final):
                d.line(
                    horizontal(x), vertical(regla(x)), horizontal(x + 1), vertical(regla(x)), color, 3
                )
                punto(x + 1, regla(x), color, True)
                punto(x, regla(x), color)
            punto(final, regla(final), color)
            continue
        trazos = []
        curso = False
        for j in range(241):
            x = inicial + (final - inicial) * j / 240
            y = regla(x)
            if y < c - 1e-9 or y > e + 1e-9:
                curso = False
                continue
            trazos.append(("L" if curso else "M") + f"{horizontal(x):.2f} {vertical(y):.2f}")
            curso = True
        if trazos:
            d.path(" ".join(trazos), "none", color, 3.2)
        for x in marcas:
            punto(x, regla(x), color)


def _coronas(d):
    _titulo(d, "El borde suma dos filas y dos columnas más cortas")
    for centro, lado in [(131, 3), (360, 5), (589, 7)]:
        for fila in range(lado):
            for col in range(lado):
                color = azul if fila in (0, lado - 1) else verde if col in (0, lado - 1) else "#cbd9ed"
                d.box(centro + (col - lado / 2) * 18, 121 + (fila - lado / 2) * 18, 16, 16, color, 2)
        d.text(centro, 220, f"{lado*2} + {(lado-2)*2} = {4*lado-4}", 21, tinta, True, 195)


def _sucesiones(d, n):
    if n == 1:
        _plano(
            d,
            "Etapa y cantidad de rombos",
            _escala(0, 6),
            _escala(0, 90, 15),
            _secuencia("Acumulados", "2n(n + 1)", lambda x: 2 * x * (x + 1), 1, 6),
            _secuencia("Nuevos", "4n", lambda x: 4 * x, 1, 6),
        )
    elif n == 2:
        _plano(
            d,
            "Semana y cobertura en porcentaje",
            _escala(0, 12, 2),
            [0, 25, 50, 75, 100],
            _secuencia("Cobertura", "100n/(n + 2)", lambda x: 100 * x / (x + 2), 1, 12),
            _nivel("Meta", 80),
            guia=9,
        )
    elif n == 3:
        _plano(
            d,
            "Rapidez en km/h y tiempo en minutos",
            _escala(8, 24, 2),
            [40, 55, 70, 85, 100, 115],
            _secuencia("Duración", "15 + 720/n", lambda x: 15 + 720 / x, 8, 24),
            _nivel("Umbral", 55),
            banda=(19, 24),
        )
    elif n == 4:
        _plano(
            d,
            "Semana y costo en soles",
            _escala(1, 9),
            [30, 40, 50, 60, 70, 80, 90],
            _secuencia("Costo", "2n² − 22n + 100", lambda x: 2 * x * x - 22 * x + 100, 1, 9),
            _nivel("Mínimo", 40),
            banda=(5, 6),
        )
    elif n == 5:
        _plano(
            d,
            "Posición del registro y piezas",
            _escala(1, 12),
            [0, 6, 12, 18, 24],
            _puntos("Primer turno", "3k + 1", [(2 * k - 1, 3 * k + 1) for k in range(1, 7)]),
            _puntos("Segundo turno", "3k + 5", [(2 * k, 3 * k + 5) for k in range(1, 7)]),
        )
    elif n == 6:
        _plano(
            d,
            "Ronda y puntuación",
            _escala(1, 4),
            [0, 2, 4, 6, 8],
            _puntos("Inicio común", "2, 4 y 6", [(1, 2), (2, 4), (3, 6)]),
            _puntos("A en ronda 4", "8 puntos", [(4, 8)]),
            _puntos("B en ronda 4", "2 puntos", [(4, 2)]),
        )
    elif n == 7:
        _plano(
            d,
            "Paso y nivel de brillo",
            _escala(0, 6),
            [0, 20, 40, 60, 80, 90],
            _nivel("Valor estable", 80),
            _secuencia("Indicador", "80 − 64/2ⁿ", lambda x: 80 - 64 / 2**x, 0, 6),
        )
    elif n == 8:
        _plano(
            d,
            "Versión y residuo en gramos",
            _escala(0, 8),
            [0, 25, 50, 75, 100, 120],
            _secuencia("Residuo", "12 + 96(3/4)ⁿ", lambda x: 12 + 96 * 0.75**x, 0, 8),
            _nivel("Meta", 50),
            _nivel("Parte fija", 12),
        )
    elif n == 9:
        _columnas(
            d,
            ["Paso", "Valor anterior", "Mitad", "Más 11"],
            [
                ["1 a 2", "10", "5", "16"],
                ["2 a 3", "16", "8", "19"],
                ["3 a 4", "19", "9,5", "20,5"],
                ["4 a 5", "20,5", "10,25", "21,25"],
            ],
            "Los aumentos se reducen a la mitad en cada paso.",
            [(4, 3)],
        )
    elif n == 10:
        _plano(
            d,
            "Ronda y puntaje",
            _escala(0, 6),
            [40, 45, 50, 55, 60, 65, 70],
            _nivel("Objetivo", 50),
            _secuencia("Marcador", "50 + 16(−1/2)ⁿ", lambda x: 50 + 16 * (-0.5) ** x, 0, 6),
        )
    elif n == 11:
        _coronas(d)
    elif n == 12:
        _plano(
            d,
            "Turno y cantidad de personas en espera",
            _escala(0, 7),
            [-10, 0, 10, 20, 25],
            _puntos("Sin ajuste", "Saldos negativos", [(x, 23 - 5 * x) for x in range(5, 8)]),
            _secuencia("Fila ajustada", "Mínimo cero", lambda x: max(0, 23 - 5 * x), 0, 7),
        )


def _sistemas(d, n):
    if n == 13:
        _plano(
            d,
            "Estudiantes del patio (x) y de salas (y)",
            [0, 9, 18, 27, 36, 45],
            [0, 9, 18, 27, 36, 45],
            _serie("Asistencia", "x + y = 45", lambda x: 45 - x),
            _serie("Tiempo total", "12x + 18y = 648", lambda x: 36 - 2 * x / 3),
            _puntos("Solución", "(27, 18)", [(27, 18)]),
        )
    elif n == 14:
        _plano(
            d,
            "Precios en soles de cinta (x) y monedero (y)",
            [0, 4, 8, 12, 16, 20],
            [0, 5, 10, 15, 20, 25, 30],
            _serie("Día 1", "3x + 2y = 54", lambda x: 27 - 1.5 * x),
            _serie("Día 2", "2x + 5y = 91", lambda x: (91 - 2 * x) / 5),
            _puntos("Precios", "(8, 15)", [(8, 15)]),
        )
    elif n == 15:
        _titulo(d, "Minutos de marcha y pausas de la visita")
        for i, (cortos, largos, pausa) in enumerate([(2, 1, 4), (1, 2, 5), (3, 2, 6)]):
            x = 126
            y = 68 + i * 41
            d.text(77, y + 22, ["A", "B", "Nueva"][i], 18, tinta, True, 74)
            for minutos, j, rotulo in (
                [(16 / 3, 0, "C")] * cortos + [(34 / 3, 1, "L")] * largos + [(pausa, 2, str(pausa))]
            ):
                base = minutos * 12
                d.box(x, y, base - 2, 31, colores[j], 4)
                d.text(x + base / 2, y + 22, rotulo, 18, blanco, True, base - 4)
                x += base
        _nota(d, "C = corto    L = largo    Violeta = pausa en minutos")
    elif n == 16:
        _titulo(d, "Un depósito equivale a doce partes iguales")
        for i, (texto, unidades) in enumerate([("Primero", 2), ("Segundo", 1), ("En conjunto", 3)]):
            d.text(121, 90 + 42 * i, texto, 18, tinta, True, 156)
            for j in range(12):
                d.box(227 + j * 36, 67 + 42 * i, 33, 32, colores[i] if j < unidades else "#d4e3ee", 4)
        _nota(d, "En una hora se suman 2/12 + 1/12 = 3/12.")
    elif n == 17:
        _plano(
            d,
            "Entradas de S/ 11 e ingreso total en soles",
            _escala(42, 47),
            [728, 732, 736, 740, 744, 748],
            _secuencia("Ingreso", "560 + 4n", lambda x: 560 + 4 * x, 42, 47),
            _nivel("Registro", 739),
        )
    elif n == 18:
        _plano(
            d,
            "Papel en kilogramos y costo en soles",
            [0, 50, 100, 150, 200, 250],
            [0, 300, 600, 900, 1200],
            _serie("Modelo", "4,616x", lambda x: 4.616 * x),
            _puntos("Marzo y abril", "100 y 225 kg", [(100, 461.60), (225, 1038.60)]),
            _puntos("Mayo", "92,5 kg", [(92.5, 426.98)]),
        )
    elif n == 19:
        _plano(
            d,
            "Monedas del aula y total en soles",
            _escala(119, 124),
            [1550, 1560, 1570, 1580, 1590, 1600],
            _nivel("Frontera", 1570),
            _secuencia("Aporte", "360 + 10n", lambda x: 360 + 10 * x, 119, 124),
            banda=(122, 124),
        )
    elif n == 20:
        _plano(
            d,
            "Paquetes y total de separadores",
            _escala(7, 13),
            [180, 210, 240, 270, 305, 330],
            _nivel("Mínimo", 210),
            _nivel("Tope excluido", 305),
            _secuencia("Pedido", "17 + 24n", lambda x: 17 + 24 * x, 7, 13),
            banda=(9, 11),
        )
    elif n == 21:
        _plano(
            d,
            "Ventas y saldo en soles",
            _escala(76, 81),
            [-20, -10, 0, 10, 20],
            _nivel("Equilibrio", 0),
            _secuencia("Saldo", "6,66n − 520", lambda x: 6.66 * x - 520, 76, 81),
            guia=520 / 6.66,
        )
    elif n == 22:
        _plano(
            d,
            "Posición y suma de distancias en metros",
            _escala(0, 12, 2),
            [4, 6, 8, 10, 12, 14],
            _serie(
                "Distancia total", "Mínimo 6 m", lambda x: abs(x - 2) + abs(x - 8), marcas=(0, 2, 8, 10)
            ),
            _nivel("Tope", 10),
            banda=(0, 10),
        )
    elif n == 23:
        _plano(
            d,
            "Cajas y costo de traslado en soles",
            _escala(0, 40, 5),
            [0, 20, 40, 60, 80, 100, 120],
            _secuencia("Primer tramo", "18 + 3n", lambda x: 18 + 3 * x, 0, 20),
            _secuencia("Adicionales", "78 + 2(n − 20)", lambda x: 78 + 2 * (x - 20), 21, 40),
            _nivel("Presupuesto", 113),
            guia=37,
        )
    elif n == 24:
        _plano(
            d,
            "Pliegos y cantidad de tarjetas útiles",
            _escala(26, 38, 2),
            [175, 210, 250, 280, 315, 350],
            _secuencia("Mínimo", "7 por pliego", lambda x: 7 * x, 26, 38),
            _secuencia("Máximo", "9 por pliego", lambda x: 9 * x, 26, 38),
            _nivel("Pedido", 250),
            guia=36,
        )


def _cuadraticas(d, n):
    if n == 25:
        _plano(
            d,
            "x y altura para tres valores de k",
            _escala(0, 6),
            [-2, 0, 2, 4, 6, 8, 10],
            _serie("k = 16", "Dos raíces", lambda x: 2 * (x - 3) ** 2 - 2, marcas=(2, 4)),
            _serie("k = 18", "Raíz doble", lambda x: 2 * (x - 3) ** 2, marcas=(3,)),
            _serie("k = 20", "Sin raíz real", lambda x: 2 * (x - 3) ** 2 + 2),
            guia=3,
        )
    elif n == 26:
        _plano(
            d,
            "x y valor de la expresión",
            _escala(0, 6),
            [-8, -6, -4, -2, 0, 2, 4],
            _serie("Cuadrática", "x² − 6x + 2", lambda x: x * x - 6 * x + 2, marcas=(3,)),
            _puntos("Raíces", "3 − √7 y 3 + √7", [(3 - raiz(7), 0), (3 + raiz(7), 0)]),
            guia=3,
        )
    elif n == 27:
        _plano(
            d,
            "x y valor de la cuadrática",
            [-2, -1.5, -1, -0.5, 0, 0.5, 1],
            [-6, -3, 0, 3, 6, 9],
            _serie("Perfil", "6x² + 7x − 4", lambda x: 6 * x * x + 7 * x - 4),
            _puntos("Raíz negativa", "x < 0", [((-7 - raiz(145)) / 12, 0)]),
            _puntos("Raíz positiva", "x > 0", [((-7 + raiz(145)) / 12, 0)]),
        )
    elif n == 28:
        _plano(
            d,
            "Tiempo t en horas y valor del polinomio",
            _escala(0, 10, 2),
            [-5, 0, 5, 10, 15, 20],
            _serie("Modelo", "t² − 10t + 20", lambda x: x * x - 10 * x + 20),
            _puntos("Tiempos", "5 − √5 y 5 + √5", [(5 - raiz(5), 0), (5 + raiz(5), 0)]),
            guia=5,
        )
    elif n == 29:
        _plano(
            d,
            "Posibles dimensiones y valor del polinomio",
            _escala(5, 12),
            [-8, -6, -4, -2, 0, 2, 4, 6],
            _serie("Longitud real", "t² − 17t + 65", lambda x: x * x - 17 * x + 65),
            _secuencia("Conteos", "Solo enteros", lambda x: x * x - 17 * x + 65, 5, 12),
        )
    elif n == 30:
        _plano(
            d,
            "Lado en m y área en m², cerca del máximo",
            [7, 8, 9, 9.5, 10, 11, 12],
            [84, 86, 88, 90, 91, 92],
            _serie("Área", "x(19 − x)", lambda x: x * (19 - x)),
            _puntos("Máximo", "Área 90,25 m²", [(9.5, 90.25)]),
            _nivel("Pedido", 91),
            guia=9.5,
        )
    elif n == 31:
        _plano(
            d,
            "Posición y altura en centímetros",
            _escala(-2, 6),
            [0, 2, 4, 6, 8],
            _serie("Remate", "8 − (x − 2)²/2", lambda x: 8 - (x - 2) ** 2 / 2, marcas=(-2, 6)),
            _puntos("Datos", "(2, 8) y (4, 6)", [(2, 8), (4, 6)]),
            guia=2,
        )
    elif n == 32:
        _plano(
            d,
            "Posición x e intensidad simulada",
            _escala(0, 10),
            [6, 9, 12, 15, 18, 21],
            _serie("Indicador", "20 − (x − 5)²/2", lambda x: 20 - (x - 5) ** 2 / 2),
            _puntos("Lecturas", "12, 18 y 12", [(1, 12), (3, 18), (9, 12)]),
            _puntos("Máximo", "(5, 20)", [(5, 20)]),
            guia=5,
        )
    elif n == 33:
        _plano(
            d,
            "Posición en dm y penalización en dm²",
            _escala(0, 12, 2),
            [30, 60, 90, 120, 150, 180, 210],
            _serie("Penalización", "3(x − 5)² + 42", lambda x: 3 * (x - 5) ** 2 + 42),
            _puntos("Comparación", "(4, 45)", [(4, 45)]),
            _puntos("Mínimo", "(5, 42)", [(5, 42)]),
            guia=5,
        )
    elif n == 34:
        _plano(
            d,
            "Ajuste x y penalización ponderada",
            _escala(2, 12),
            [40, 80, 120, 160, 200],
            _serie("Con pesos 3 y 1", "4(x − 6)² + 48", lambda x: 4 * (x - 6) ** 2 + 48),
            _puntos("Punto medio", "(8, 64)", [(8, 64)]),
            _puntos("Óptimo", "(6, 48)", [(6, 48)]),
            guia=6,
        )
    elif n == 35:
        _plano(
            d,
            "Centro en horas y visitas por hora",
            _escala(0, 6),
            _escala(-12, 12, 4),
            _serie("Tasa media", "12 − 4m", lambda x: 12 - 4 * x),
            _puntos("Datos", "(1, 8) y (4, −4)", [(1, 8), (4, -4)]),
            _puntos("Tasa nula", "Centro 3", [(3, 0)]),
        )
    elif n == 36:
        _plano(
            d,
            "Ancho en cm y puntos del diseño",
            _escala(5, 14),
            [75, 80, 84, 90, 96, 100],
            _serie(
                "Puntaje",
                "96 − 3(x − 10)²/4",
                lambda x: 96 - 0.75 * (x - 10) ** 2,
                5,
                13,
                marcas=(6, 10, 13),
            ),
            _nivel("Piso", 84),
            _puntos("Fuera de rango", "14 cm", [(14, 84)]),
            banda=(6, 13),
        )
    elif n == 37:
        _plano(
            d,
            "Posición y altura de cada arco",
            _escala(-6, 6, 2),
            [0, 1, 2, 3, 4, 5],
            _serie("Original", "4 − x²", lambda x: 4 - x * x, -2, 2, marcas=(-2, 2)),
            _serie("Triple de ancho", "4 − x²/9", lambda x: 4 - x * x / 9, -6, 6, marcas=(-6, 6)),
            guia=0,
        )
    elif n == 38:
        _plano(
            d,
            "Posición y altura respecto de y = 2",
            [-2, -1, 0, 1, 2],
            [0, 2, 4, 6, 8],
            _serie("Antes", "x² + 1", lambda x: x * x + 1),
            _serie("Después", "2x²", lambda x: 2 * x * x),
            _nivel("Referencia", 2),
            _puntos("Fijos", "(−1, 2) y (1, 2)", [(-1, 2), (1, 2)]),
        )
    elif n == 39:
        _plano(
            d,
            "Posición x y altura tras los dos cambios",
            _escala(0, 9),
            [0, 2, 4, 6, 8, 10],
            _serie("Trasladar antes", "(x − 6)²/4", lambda x: (x - 6) ** 2 / 4, marcas=(6,)),
            _serie("Ampliar antes", "(x − 3)²/4", lambda x: (x - 3) ** 2 / 4, marcas=(3,)),
        )
    elif n == 40:
        _plano(
            d,
            "Posición x y altura del perfil",
            _escala(0, 6),
            [0, 2, 4, 6, 8, 10, 12],
            _serie("Original", "(x − 1)²/2 + 2", lambda x: (x - 1) ** 2 / 2 + 2, marcas=(1,)),
            _serie("Reflejo", "(x − 5)²/2 + 2", lambda x: (x - 5) ** 2 / 2 + 2, marcas=(5,)),
            _puntos("Punto fijo", "(3, 4)", [(3, 4)]),
            guia=3,
        )
    elif n == 41:
        _plano(
            d,
            "Entrada y altura según la escala",
            _escala(-6, 6, 2),
            _escala(0, 18, 3),
            _serie("Escala horizontal", "x²/4 + 8", lambda x: x * x / 4 + 8, marcas=(0,)),
            _serie("Escala vertical", "x²/4 + 2", lambda x: x * x / 4 + 2, marcas=(0,)),
        )
    elif n == 42:
        _plano(
            d,
            "Cuadro y altura en centímetros",
            _escala(0, 40, 5),
            [100, 150, 200, 250, 300, 350],
            _secuencia("Capturas", "0 a 40", lambda x: 300 - (x - 20) ** 2 / 2, 0, 40),
            _nivel("Máximo", 300),
            guia=20,
        )
    elif n == 43:
        _plano(
            d,
            "Posición y altura en centímetros",
            _escala(0, 12, 2),
            [0, 5, 10, 15, 20],
            _serie("Borde", "18 − (x − 6)²/2", lambda x: 18 - (x - 6) ** 2 / 2, marcas=(6,)),
            _nivel("Cartel", 10),
            _puntos("Límites de base", "x = 2 y x = 10", [(2, 10), (10, 10)]),
            banda=(2, 10),
        )
    elif n == 44:
        _plano(
            d,
            "Abscisa x y altura del perfil",
            _escala(0, 6),
            [-4, 0, 4, 8, 12, 16, 20],
            _serie("Perfil", "x²/2 + 2", lambda x: x * x / 2 + 2),
            _serie("Tangente", "3x − 5/2", lambda x: 3 * x - 2.5),
            _puntos("Contacto", "(3, 13/2)", [(3, 6.5)]),
            guia=3,
        )
    elif n == 45:
        _plano(
            d,
            "Escala y ventaja de A en puntos",
            _escala(0, 12, 2),
            [-15, -10, -5, 0, 4, 8],
            _serie("Ventaja", "[9 − (x − 6)²]/2", lambda x: (9 - (x - 6) ** 2) / 2, marcas=(3, 9)),
            _nivel("Margen", 4),
            _puntos("Justo 4 puntos", "x = 5 y x = 7", [(5, 4), (7, 4)]),
            banda=(5, 7),
        )
    elif n == 46:
        _plano(
            d,
            "Integrantes y penalización",
            _escala(8, 28, 2),
            [0, 4, 8, 12, 16, 20, 24, 28],
            _nivel("Frontera", 16),
            _secuencia("Sin alerta", "11 a 25", lambda x: (x - 18) ** 2 / 4, 11, 25),
            _puntos(
                "Alerta", "8 a 10 y 26 a 28", [(x, (x - 18) ** 2 / 4) for x in [8, 9, 10, 26, 27, 28]]
            ),
        )
    elif n == 47:
        _plano(
            d,
            "Entrada x y altura de los dos perfiles",
            _escala(-2, 5),
            _escala(-5, 30, 5),
            _serie("Perfil f", "x²/2 + 3x + 1", lambda x: x * x / 2 + 3 * x + 1),
            _serie("Perfil g", "x²/2 − x + 9", lambda x: x * x / 2 - x + 9),
            _puntos("Cruce", "(2, 9)", [(2, 9)]),
            guia=2,
        )
    elif n == 48:
        _plano(
            d,
            "Entrada x y salida de ambas expresiones",
            _escala(-4, 8, 2),
            _escala(-6, 6, 2),
            _serie("Raíz principal", "√(x + 4)", lambda x: raiz(x + 4)),
            _serie("Recta", "x − 2", lambda x: x - 2),
            _puntos("Solución", "(5, 3)", [(5, 3)]),
            guia=5,
        )


def _exponenciales(d, n):
    if n == 49:
        _plano(
            d,
            "Ronda y total de fichas",
            _escala(0, 6),
            _escala(0, 1200, 200),
            _puntos("Modelo", "18 · 2ᵗ", [(x, 18 * 2**x) for x in (0, 1, 3, 4, 6)]),
            _puntos("Observaciones", "72 y 576", [(2, 72), (5, 576)]),
        )
    elif n == 50:
        _plano(
            d,
            "Capas e intensidad que se transmite",
            _escala(0, 7),
            [0, 50, 105, 150, 200, 250],
            _nivel("Umbral", 105),
            _secuencia("Intensidad", "250(0,8)ⁿ", lambda x: 250 * 0.8**x, 0, 7),
            guia=4,
        )
    elif n == 51:
        _plano(
            d,
            "Segundos y área coloreada",
            _escala(0, 60, 15),
            _escala(0, 48, 12),
            _serie("Área", "Se duplica en 15 s", lambda x: 3 * 2 ** (x / 15), marcas=(0, 15, 30, 60)),
            _puntos("A los 45 s", "Área de 24", [(45, 24)]),
        )
    elif n == 52:
        _plano(
            d,
            "Horas y valor numérico de cada modelo",
            [0, 0.5, 1, 1.5, 2, 2.5, 3],
            [0, 80, 160, 240, 320],
            _serie("Animación", "Área continua", lambda x: 40 * 2**x),
            _serie("Vitrina", "Imágenes", lambda x: 40 * 2**x, modo="escalones"),
            _puntos("A las 2,5 h", "160 y 226,27 aprox.", [(2.5, 160), (2.5, 160 * raiz(2))]),
            guia=2.5,
        )
    elif n == 53:
        _plano(
            d,
            "Instante relativo y ancho en unidades",
            _escala(-3, 0),
            _escala(400, 1000, 100),
            _secuencia("Ancho", "512 · 0,8ᵗ", lambda x: 512 * 0.8**x, -3, 0),
            _nivel("Inicial", 1000),
        )
    elif n == 54:
        _plano(
            d,
            "Ciclo y cantidad de imágenes nuevas",
            _escala(1, 4),
            [0, 50, 100, 150, 200, 250, 300],
            _secuencia("Aumentos", "80, 120, 180, 270", lambda x: 80 * 1.5 ** (x - 1), 1, 4),
            _nivel("Umbral", 200),
        )
    elif n == 55:
        _plano(
            d,
            "Abscisa x y altura de la curva",
            _escala(-2, 5),
            _escala(-6, 6, 2),
            _serie("Curva", "f(x − 2) − 4", lambda x: 2 ** (x - 2) - 4),
            _nivel("Asíntota", -4),
            _puntos("Interceptos", "−15/4 y 4", [(0, -15 / 4), (4, 0)]),
        )
    elif n == 56:
        _plano(
            d,
            "x y valores de los dos reflejos",
            _escala(-2, 2),
            _escala(-9, 9, 3),
            _serie("Entrada opuesta", "(1/3)ˣ", lambda x: 3**-x, marcas=(0,)),
            _serie("Salida opuesta", "−(3ˣ)", lambda x: -(3**x), marcas=(0,)),
        )
    elif n == 57:
        _plano(
            d,
            "Horas y valor de cada marcador",
            [0, 0.5, 1, 1.5, 2],
            _escala(0, 160, 40),
            _serie("g comprimida", "f(2t)", lambda x: 10 * 4**x, marcas=(0, 1.5)),
            _serie("h ampliada", "2f(t)", lambda x: 20 * 2**x, marcas=(0, 2)),
            _nivel("Meta", 80),
            _puntos("Encuentro", "(1, 40)", [(1, 40)]),
        )
    elif n == 58:
        _plano(
            d,
            "Entrada x y lectura F(x)",
            _escala(-2, 3),
            [0, 3, 6, 9, 12, 15, 18, 21],
            _serie("Lectura", "3 + 2 · 2ˣ", lambda x: 3 + 2 * 2**x),
            _nivel("Asíntota", 3),
            _puntos("Tres puntos", "5, 11 y 19", [(0, 5), (2, 11), (3, 19)]),
        )
    elif n == 59:
        _plano(
            d,
            "Entrada x y alturas de dos transformaciones",
            _escala(-3, 3),
            _escala(0, 45, 9),
            _serie("Traslación", "3 + 4 · 2ˣ", lambda x: 3 + 4 * 2**x, marcas=(0,)),
            _serie("Escala vertical", "12 + 4 · 2ˣ", lambda x: 12 + 4 * 2**x, marcas=(0,)),
        )
    elif n == 60:
        _plano(
            d,
            "Segundos y porcentaje exacto cerca del techo",
            _escala(5, 9),
            [97, 97.5, 98, 98.5, 99, 99.5, 100],
            _nivel("Techo", 100),
            _nivel("Se muestra 100", 99.5),
            _secuencia("Indicador", "100 − 80/2ᵗ", lambda x: 100 - 80 / 2**x, 5, 9),
            guia=8,
        )
    elif n == 61:
        _plano(
            d,
            "Entrada x y exponentes en base 2",
            _escala(0, 7),
            _escala(-4, 20, 4),
            _serie("Desde 8", "3x − 3", lambda x: 3 * x - 3),
            _serie("Desde 4", "2x + 2", lambda x: 2 * x + 2),
            _puntos("Igualdad", "(5, 12)", [(5, 12)]),
            guia=5,
        )
    elif n == 62:
        _titulo(d, "El total de 1053 se reparte en 13 partes iguales")
        for j in range(13):
            i = 0 if j == 0 else 1 if j < 4 else 2
            d.box(48 + j * 48, 75, 45, 57, colores[i], 5)
            d.text(70 + j * 48, 110, "81", 18, blanco, True, 40)
        for x, t, c in [(70, "81", azul), (167, "243", verde), (456, "729", violeta)]:
            d.text(x, 169, t, 22, c, True, 130)
        _nota(d, "81 + 3 × 81 + 9 × 81 = 1053 puntos")
    elif n == 63:
        _plano(
            d,
            "Variable auxiliar u y valor del polinomio",
            _escala(0, 10),
            [-10, -5, 0, 5, 10, 15, 20],
            _serie("Cuadrática", "u² − 10u + 16", lambda x: x * x - 10 * x + 16),
            _puntos("u = 2", "x = 1", [(2, 0)]),
            _puntos("u = 8", "x = 3", [(8, 0)]),
        )
    elif n == 64:
        _plano(
            d,
            "Paso n y fracción de la unidad",
            _escala(2, 5),
            [0, 1 / 32, 1 / 16, 3 / 32, 1 / 8],
            _serie("Umbral", "1/32", lambda x: 1 / 32, modo="nivel"),
            _secuencia("Salidas", "Desde el paso 2", lambda x: 2 ** (1 - 2 * x), 2, 5),
            guia=4,
            rotulos_y={0: "0", 1 / 32: "1/32", 1 / 16: "1/16", 3 / 32: "3/32", 1 / 8: "1/8"},
        )
    elif n == 65:
        _plano(
            d,
            "Segundos y factor acumulado",
            _escala(0, 6),
            [0, 1, 2, 3, 4, 5],
            _serie("Modelo", "1,3ᵗ", lambda x: 1.3**x, marcas=(4, 5)),
            _nivel("Triple", 3),
            _puntos("Cruce", "4,19 s aprox.", [(logaritmo(3) / logaritmo(1.3), 3)]),
        )
    elif n == 66:
        _plano(
            d,
            "Ciclo y cociente A/B",
            _escala(0, 5),
            [0, 1, 2, 3, 4],
            _nivel("Empate", 1),
            _secuencia("Cociente", "2ⁿ/8", lambda x: 2**x / 8, 0, 5),
            guia=3,
        )
    elif n == 67:
        _plano(
            d,
            "Registro y porcentaje de personas adultas",
            [2023, 2024, 2025],
            [40, 45, 50, 55, 60, 65],
            _puntos("Informe", "2025 a julio", [(2023, 44.2), (2024, 50.3), (2025, 63.2)]),
            _serie("Recta", "56,4 % en 2025", lambda x: 44.2 + 6.1 * (x - 2023)),
            _serie("Exponencial", "57,24 % aprox.", lambda x: 44.2 * (50.3 / 44.2) ** (x - 2023)),
        )
    elif n == 68:
        _plano(
            d,
            "Noviembres y caudal medio en m³/s",
            [2025, 2026, 2027],
            [0, 7, 14, 21, 28, 35],
            _serie("Escenario lineal", "16,06 en 2027", lambda x: 2.8 + 6.63 * (x - 2025)),
            _serie("Factor fijo", "31,76 aprox.", lambda x: 2.8 * (9.43 / 2.8) ** (x - 2025)),
            _puntos("Registros", "2025 y 2026", [(2025, 2.8), (2026, 9.43)]),
            guia=2026,
        )
    elif n == 69:
        _plano(
            d,
            "Índice mensual y energía en kWh",
            _escala(-1, 2),
            _escala(63000, 71000, 2000),
            _serie(
                "Cuadrática",
                "Abril a junio",
                lambda x: 846 * x * x + 628 * x + 64165.5,
                marcas=(-1, 0, 1, 2),
            ),
            _puntos("Marzo real", "69 971 kWh", [(-1, 69971)]),
        )
    elif n == 70:
        _columnas(
            d,
            ["Error en m³", "Mayo", "Junio", "Suma"],
            [["Prolongar", "463", "569", "1032"], ["Promediar", "154", "183,5", "337,5"]],
            "Mismos meses de control y menor error total al promediar.",
            [(2, 3)],
        )
    elif n == 71:
        _plano(
            d,
            "Ronda y títulos digitalizados",
            _escala(0, 6),
            [0, 175, 350, 525, 700, 875, 1050],
            _nivel("Capacidad", 700),
            _secuencia("Con tope", "Hasta 700", lambda x: min(60 * 2**x, 700), 0, 6),
            _puntos("Sin tope", "960 en ronda 4", [(4, 960)]),
        )
    elif n == 72:
        _plano(
            d,
            "Etapa n y ventaja de la exponencial en piezas",
            _escala(1, 5),
            [-1, 0, 2, 4, 6, 8],
            _puntos("Exponencial", "Ventaja positiva", [(1, 1), (5, 7)]),
            _puntos("Gana n²", "Diferencia −1", [(3, -1)]),
            _puntos("Empates", "n = 2 y n = 4", [(2, 0), (4, 0)]),
        )


def regularidad11(clave):
    """Representación matemática de la ficha, por su código de dos cifras."""
    n = int(clave)
    d = SVG((n - 1) % 5)
    d.box(17, 13, 686, 238, blanco, 18)
    if n <= 12:
        _sucesiones(d, n)
    elif n <= 24:
        _sistemas(d, n)
    elif n <= 48:
        _cuadraticas(d, n)
    else:
        _exponenciales(d, n)
    d.cap(_fichas()[n]["diagram"]["title"])
    return d.out()
