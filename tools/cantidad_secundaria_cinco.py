"""Modelos numéricos y financieros para quinto de secundaria."""

from functools import lru_cache as recordar
from pathlib import Path as Ruta
from math import sqrt as raiz, pi
import json
from figures import SVG, ink as tinta, gray as gris, white as blanco

azul, verde, violeta, ocre = "#2157a4", "#06725e", "#6742a7", "#98420e"
celeste, menta, lila, crema = "#deedff", "#d7f4ea", "#f0e7ff", "#ffedcd"
colores = [azul, verde, violeta, ocre]
fondos = [celeste, menta, lila, crema]
linea = "#b9cbd7"


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g11maq.json"
    return {int(ficha["id"][-2:]): ficha for ficha in json.loads(ruta.read_text("utf8"))}


def _decimal(valor):
    return str(valor).replace(".", ",").replace("-", "−")


def _nota(d, texto):
    d.box(38, 198, 644, 40, tinta, 10)
    d.text(360, 225, texto, 20, blanco, True, 625)


def _titulo(d, texto):
    d.text(360, 47, texto, 23, tinta, True, 632)


def _etiqueta(d, x, y, texto, ancho, color=0):
    d.box(x - ancho / 2, y - 20, ancho, 40, fondos[color], 9)
    d.text(x, y + 7, texto, 21, colores[color], True, ancho - 10)


def _recta(d, titulo, a, b, puntos, nota, marcas=0):
    """Puntos a escala. Un círculo hueco indica un extremo excluido."""
    _titulo(d, titulo)
    paso = 540 / (b - a)

    def pos(x):
        return 90 + (x - a) * paso

    d.line(54, 122, 662, 122, gris, 3)
    d.arrow(645, 122, 673, 122, gris, 3)
    if marcas:
        for j in range(marcas + 1):
            x = 90 + 540 * j / marcas
            d.line(x, 112, x, 132, gris, 2)
    for i, (x, tipo, rotulo) in enumerate(puntos):
        color = colores[i % 4]
        alto = 84 if i % 2 == 0 else 163
        d.line(pos(x), alto + 8 if alto < 122 else alto - 20, pos(x), 122, color, 2)
        d.dot(pos(x), 122, 8, blanco if tipo == "abierto" else color, color, 3)
        d.text(pos(x), alto + 5, rotulo, 21, color, True, 135)
    _nota(d, nota)


def _pasos(d, titulo, fases, nota):
    _titulo(d, titulo)
    for i, (a, b) in enumerate(fases):
        x = 145 + i * 215
        d.box(x - 93, 68, 186, 107, fondos[i], 14)
        d.text(x, 106, a, 21, colores[i], True, 171)
        d.text(x, 148, b, 25, tinta, True, 172)
        if i < 2:
            d.arrow(x + 95, 121, x + 118, 121, gris, 3)
    _nota(d, nota)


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


def _barras(d, titulo, series, tope, nota):
    _titulo(d, titulo)
    alto = 126 / len(series)
    for i, (nombre, valor, etiqueta) in enumerate(series):
        y = 60 + (i + 0.5) * alto
        assert 0 <= valor <= tope
        d.text(193, y + 7, nombre, 20, tinta, True, 155, "end")
        d.box(210, y - 13, 304, 26, "#edf2f6", 4)
        d.box(210, y - 13, 304 * valor / tope, 26, colores[i % 4], 4)
        d.text(531, y + 7, etiqueta, 21, colores[i % 4], True, 155, "start")
    _nota(d, nota)


def _partes(d, titulo, valores, nota):
    _titulo(d, titulo)
    total = sum(v for v, _, _ in valores)
    x = 48
    for i, (v, n, t) in enumerate(valores):
        ancho = 624 * v / total
        d.box(x, 75, ancho, 36, colores[i], 0)
        x += ancho
        a = (i + 0.5) * 624 / len(valores) + 48
        d.dot(a - 87, 145, 6, colores[i])
        d.text(a + 3, 145, n, 20, colores[i], True, 168)
        d.text(a, 173, t, 21, tinta, True, 180)
    _nota(d, nota)


def _bandas(d, titulo, limites, filas, nota):
    _titulo(d, titulo)
    menor, mayor = limites

    def pos(n):
        return 206 + 420 * (n - menor) / (mayor - menor)

    for i, (nombre, a, b, cierra, fin) in enumerate(filas):
        y = 75 + 42 * i
        color = colores[i]
        d.text(161, y + 7, nombre, 20, tinta, True, 123, "end")
        d.line(204, y, 629, y, linea, 2)
        d.line(pos(a), y, pos(b), y, color, 5)
        for x, solido in [(a, cierra), (b, fin)]:
            d.dot(pos(x), y, 7, color if solido else blanco, color, 3)
    for v in sorted({u for _, a, b, _, _ in filas for u in (a, b)}):
        d.text(pos(v), 188, _decimal(v), 17, gris, True, 70)
    _nota(d, nota)


def _malla(d, inicio, fin, marcas, resaltar, titulo, nota):
    _titulo(d, titulo)
    paso = 576 / (fin - inicio)
    d.line(72, 113, 648, 113, gris, 3)
    for j in range(inicio, fin + 1):
        x = 72 + paso * (j - inicio)
        color = verde if j in resaltar else azul
        d.line(x, 102, x, 125, gris, 3)
        d.dot(x, 113, 8, blanco if not j in marcas else color, color, 3)
        d.text(x, 159, j, 20, color, True, min(66, paso))
    _nota(d, nota)


def _algebra(d, n):
    if n == 1:
        _columnas(
            d,
            ["Registro", "Razón", "Simplificación"],
            [["Avance", "−18 / 42", "−3 / 7"], ["Retroceso", "30 / (−70)", "−3 / 7"]],
            "Los productos cruzados coinciden en 1260.",
            [(1, 2), (2, 2)],
        )
    elif n == 2:
        _columnas(
            d,
            ["Múltiplo", "Parte entera", "Parte decimal"],
            [
                ["1000x", "127", "0,27 periódico"],
                ["10x", "1", "0,27 periódico"],
                ["Diferencia", "126", "0"],
            ],
            "990x = 126   •   x = 7/55",
            [(1, 2), (2, 2)],
        )
    elif n == 3:
        _recta(
            d,
            "Últimas diezmilésimas antes del medio metro",
            0.4997,
            0.5,
            [(0.4997, "", "0,4997"), (0.4998, "", "0,4998"), (0.4999, "", "0,4999"), (0.5, "", "0,5")],
            "Con infinitos nueves tras el 4 se obtiene exactamente 0,5.",
        )
    elif n == 4:
        _malla(
            d,
            24,
            35,
            range(25, 35),
            [29, 30],
            "Numeradores con denominador 60",
            "Desde 25 hasta 34 hay diez posiciones interiores.",
        )
    elif n == 5:
        _recta(
            d,
            "Fracciones a escala entre dos vecinas",
            0.4,
            3 / 7,
            [(0.4, "abierto", "2/5"), (5 / 12, "", "5/12"), (3 / 7, "abierto", "3/7")],
            "7(5p − 2q) + 5(3q − 7p) = q ≥ 7 + 5",
        )
    elif n == 6:
        _recta(
            d,
            "Milésimas cercanas a las dos raíces",
            1.413,
            1.419,
            [(raiz(2), "abierto", "√2"), (1.415, "", "1,415"), (raiz(2.01), "abierto", "√2,01")],
            "1,415² = 2,002225   •   Entre 2 y 2,01",
            6,
        )
    elif n == 7:
        d.dot(153, 107, 75, celeste, azul, 4)
        d.line(78, 107, 228, 107, azul, 4)
        d.text(153, 96, "3,7 m", 22, azul)
        d.text(456, 63, "48 circunferencias", 24, tinta)
        _etiqueta(d, 456, 110, "48 × 3,7 × π = 177,6π", 342, 1)
        d.text(456, 166, "177,6π > 557,946 m", 22, violeta)
        _nota(d, "El rollo de 557,80 m no alcanza.")
    elif n == 8:
        for x, a, t, c in [(65, 55, "55 × 55", 0), (219, 34, "34 × 55", 1)]:
            d.box(x, 31, a * 2.8, 154, fondos[c], 0, colores[c], 3)
            d.text(x + a * 1.4, 116, t, 21, colores[c], True, a * 2.8 - 12)
        d.text(502, 72, "89/55 y 55/34", 24, tinta)
        _etiqueta(d, 502, 125, "Diferencia de 1/1870", 296, 2)
        _nota(d, "El panel completo mide 89 cm por 55 cm.")
    elif n == 9:
        _barras(
            d,
            "Ganancias sobre S/ 1000 en un año",
            [
                ("Anual", 80, "S/ 80,00"),
                ("Semestral", 81.6, "S/ 81,60"),
                ("Continua", 83.287, "S/ 83,29"),
            ],
            85,
            "Cada barra parte de cero. La tasa nominal es 8 %.",
        )
    elif n == 10:
        _columnas(
            d,
            ["Elemento", "Medida en cm", "Potencia sexta"],
            [["Abertura", "√17", "17³ = 4913"], ["Arista", "Raíz cúbica de 70", "70² = 4900"]],
            "4913 > 4900   •   El espacio ideal sí basta.",
            [(1, 2)],
        )
    elif n == 11:
        _pasos(
            d,
            "Diferencia de longitudes en centímetros",
            [("Diagonal", "√10001"), ("Suma", "√10001 + 100"), ("Recíproco", "< 1/200")],
            "(√10001 − 100) × (√10001 + 100) = 1",
        )
    elif n == 12:
        _recta(
            d,
            "Intervalo que redondea a 3,15",
            3.145,
            3.155,
            [
                (3.145, "", "3,145"),
                (3.146, "abierto", "3,146"),
                (3.148, "abierto", "3,148"),
                (3.155, "abierto", "3,155"),
            ],
            "3,146 < √2 + √3 < 3,148   •   Basta para fijar centésimas.",
            10,
        )
    elif n == 13:
        for x, y, largo, alto, t, c in [
            (47, 34, 225, 104, "ab", 0),
            (272, 34, 65, 104, "bu", 1),
            (47, 138, 225, 45, "av", 1),
            (272, 138, 65, 45, "uv", 2),
        ]:
            d.box(x, y, largo, alto, fondos[c], 0, colores[c], 2)
            d.text(x + largo / 2, y + alto / 2 + 7, t, 22, colores[c])
        d.text(515, 65, "(a + u)(b + v)", 24, tinta)
        d.text(515, 109, "ab + av + bu + uv", 24, violeta)
        d.text(515, 162, "uv = 0,2 × 0,1 = 0,02", 21, verde)
        _nota(d, "Esquema sin escala. El rectángulo de la esquina sí aporta área.")
    elif n == 14:
        _columnas(
            d,
            ["Producción por hora", "Minutos por unidad", "Extremo"],
            [["24", "60/24 = 2,5", "Excluido"], ["30", "60/30 = 2", "Incluido"]],
            "Al aumentar la producción baja el tiempo por unidad.",
            [(2, 2)],
        )
    elif n == 15:
        _columnas(
            d,
            ["Fundas", "Costo máximo", "Saldo de S/ 780"],
            [["55", "S/ 771,50", "Sobran S/ 8,50"], ["56", "S/ 784,00", "Faltan S/ 4,00"]],
            "Incluye S/ 84 de transporte y S/ 12,50 por funda.",
            [(1, 1), (1, 2)],
        )
    elif n == 16:
        _bandas(
            d,
            "Temperaturas admitidas en grados Celsius",
            (-11, -8),
            [("Filtro local", -11, -8, 1, 0), ("Convertido", -10, -8, 0, 1), ("Ambos", -10, -8, 0, 0)],
            "Salinas, −9,2 °C, queda dentro de las dos bandas.",
        )
    elif n == 17:
        _columnas(
            d,
            ["Estación", "Cambio en °C", "Cambio en °F"],
            [
                ["Lambayeque", "+7,5", "+13,50"],
                ["Reque", "+7,3", "+13,14"],
                ["Diferencia", "0,2", "0,36"],
            ],
            "Para cambios se multiplica por 1,8 sin sumar 32.",
            [(3, 1), (3, 2)],
        )
    elif n == 18:
        _recta(
            d,
            "Valores reales compatibles, en centímetros",
            90,
            110,
            [(90, "", "90"), (99, "", "99"), (110, "", "110")],
            "La lectura dista 9 cm del mínimo y 11 cm del máximo.",
            20,
        )


def _medidas(d, n):
    if n == 19:
        _titulo(d, "Perú, proyección para 2025")
        for i, c in enumerate("34350244"):
            d.box(64 + i * 74, 66, 65, 65, celeste if i < 4 else lila, 10)
            d.text(96 + i * 74, 112, c, 34, azul if i < 4 else violeta)
        d.text(212, 167, "4 cifras retenidas", 22, azul)
        d.text(508, 167, "244 de diferencia", 22, violeta)
        _nota(d, "3,435 × 10⁷ representa 34 350 000 habitantes.")
    elif n == 20:
        _barras(
            d,
            "Sector servicios en 2024 · Millones de soles",
            [
                ("Ingresos", 451603, "451 603"),
                ("Ventas netas", 418945, "418 945"),
                ("Diferencia", 32658, "32 658"),
            ],
            451603,
            "La diferencia entre estas partidas no representa una utilidad.",
        )
    elif n == 21:
        for i in range(8):
            d.box(46, 37 + i * 17, 274, 14, azul if i in (0, 7) else menta, 3)
        d.text(183, 111, "250 hojas", 23, tinta)
        d.text(490, 68, "21,5 − 2 × 0,75 = 20 mm", 21, azul)
        d.text(490, 114, "20 mm / 250 = 0,080 mm", 21, verde)
        d.text(490, 158, "80 micrómetros por hoja", 21, violeta)
        _nota(d, "Esquema de una pila con dos cubiertas externas.")
    elif n == 22:
        _malla(
            d,
            0,
            5,
            range(6),
            [0, 5],
            "Primeros cinco ciclos, numerados desde cero",
            "Seis marcas delimitan cinco intervalos de 0,00025 s.",
        )
    elif n == 23:
        d.box(80, 70, 110, 110, celeste, 0, azul, 3)
        d.path("M80 70 l52 -40 h110 l-52 40 Z", menta, verde, 3)
        d.path("M190 70 l52 -40 v110 l-52 40 Z", lila, violeta, 3)
        d.text(135, 132, "2 mm", 23, azul)
        d.text(465, 62, "Volumen de una pieza", 21, tinta)
        _etiqueta(d, 465, 111, "2³ mm³ = 8 × 10⁻⁹ m³", 341, 1)
        d.text(465, 169, "Masa = 2 × 10⁻⁵ kg", 23, violeta)
        _nota(d, "20 mg por pieza   ×   500 piezas   =   10 g")
    elif n == 24:
        _partes(
            d,
            "Capacidad mínima de 240 megabytes",
            [(192, "Cuatro imágenes", "192 MB • 80 %"), (48, "Espacio libre", "48 MB • 20 %")],
            "La reserva es la quinta parte del total.",
        )
    elif n == 25:
        _barras(
            d,
            "Chosica · Volumen equivalente de noviembre",
            [("2025", 67858560, "67 858 560 m³"), ("2026", 70502400, "70 502 400 m³")],
            70502400,
            "La diferencia es 1,02 m³/s durante 2 592 000 segundos.",
        )
    elif n == 26:
        _recta(
            d,
            "Volumen equivalente de un día, en m³",
            430704,
            431568,
            [(430704, "", "430 704"), (431136, "", "431 136"), (431568, "abierto", "431 568")],
            "Media unidad del redondeo equivale a 432 m³ por día.",
        )
    elif n == 27:
        _barras(
            d,
            "Captación simulada sobre 160 m²",
            [
                ("El Salto", 15000.8, "15 000,8 L"),
                ("Matapalo", 12022.4, "12 022,4 L"),
                ("Capacidad", 15000, "15 000,0 L"),
            ],
            15000.8,
            "El primer aporte supera al depósito por solo 0,8 L.",
        )
    elif n == 28:
        _titulo(d, "Modelo de dos superficies · El área dibujada representa litros")
        for x, w, h, v, t, c in [
            (65, 147, 108, "72,90 mm", "1000 m²", 0),
            (212, 441, 108 * 49.4 / 72.9, "49,40 mm", "3000 m²", 1),
        ]:
            d.box(x, 165 - h, w, h, fondos[c], 0, colores[c], 2)
            d.text(x + w / 2, 165 - h / 2 + 7, v, 20, colores[c])
            d.text(x + w / 2, 187, t, 18, tinta)
        _nota(d, "221 100 L entre 4000 m² equivalen a 55,275 mm.")
    elif n == 29:
        _pasos(
            d,
            "Miraflores, Piura · Noviembre de 2026",
            [("Exceso", "23 200 %"), ("Factor total", "1 + 232 = 233"), ("Referencia", "143/233 mm")],
            "Una anomalía de 23 200 % corresponde a 233 veces la base.",
        )
    elif n == 30:
        _columnas(
            d,
            ["Cifras", "2025", "2026", "Recálculo"],
            [["Visibles", "19,1", "36,6", "91,6 %"], ["Prueba", "19,10", "36,61", "91,7 %"]],
            "La variación se recalcula con cada par. El INEI indica 91,7 %.",
            [(2, 3)],
        )
    elif n == 31:
        _partes(
            d,
            "Duración de dos tramos iguales de 36 km",
            [(60, "A 36 km/h", "60 minutos"), (40, "A 54 km/h", "40 minutos")],
            "72 km en 100 minutos   •   Rapidez media de 43,2 km/h",
        )
    elif n == 32:
        _partes(
            d,
            "Tiempo real de la maqueta · 45 segundos",
            [(25, "Tramo inicial", "25 s"), (5, "Pausa", "5 s"), (15, "Último tramo", "15 s")],
            "La pausa agota los 30 s disponibles para la meta original.",
        )
    elif n == 33:
        _titulo(d, "Captura a 60 cuadros por segundo")
        for i in range(31):
            x = 78 + i * 18.8
            d.line(x, 75, x, 126, verde if i in (0, 30) else azul, 6 if i in (0, 30) else 3)
            if i % 5 == 0:
                d.text(x, 159, str(i + 18), 20, tinta)
        _nota(d, "Del cuadro 18 al 48 hay 30 intervalos, es decir, 0,5 s.")
    elif n == 34:
        _bandas(
            d,
            "Ventanas simétricas de tiempo, en segundos",
            (1, 3),
            [("Amplia", 1, 3, 1, 1), ("Breve", 1.5, 2.5, 1, 1)],
            "2 s es el centro de las dos observaciones.",
        )
    elif n == 35:
        _columnas(
            d,
            ["Variación", "Tiempo", "Aceleración"],
            [
                ["10,8 km/h", "0,5 min", "21,6 km/h por min"],
                ["3 m/s", "30 s", "0,1 m/s²"],
                ["10,8 km/h", "1/120 h", "1296 km/h²"],
            ],
            "Tres cocientes equivalentes para la misma simulación.",
            [(2, 2)],
        )
    elif n == 36:
        _bandas(
            d,
            "Diferencia entre máximos posibles, en cm/s²",
            (0, 8),
            [("Margen 2", 0, 8, 1, 1), ("Margen 1", 2, 6, 1, 1)],
            "El intervalo de 2 a 6 excluye el empate.",
        )
    elif n == 37:
        _columnas(
            d,
            ["Tasa de", "Por 100 000", "Base ficticia", "Puntos"],
            [["Junín", "2829", "200 000", "5658"], ["Arequipa", "2273", "300 000", "6819"]],
            "La tasa más alta no necesariamente genera el mayor total.",
            [(1, 1), (2, 3)],
        )
    elif n == 38:
        _recta(
            d,
            "Adultos con una cuenta en el tercer trimestre de 2026",
            45.3,
            69.6,
            [(45.3, "", "45,3 %"), (65.7, "", "65,7 %"), (69.6, "", "69,6 %")],
            "El total nacional está entre las tasas rural y urbana.",
        )
    elif n == 39:
        _titulo(d, "Ocho personas con dos gastos medios por hogar")
        for i in range(8):
            x = 83 + i * 78
            d.dot(x, 104, 33, celeste if i < 2 else menta)
            d.text(x, 111, 600 if i < 2 else 400, 22, azul if i < 2 else verde)
        d.text(119, 167, "2 personas", 19, azul)
        d.text(443, 167, "6 personas", 19, verde)
        _nota(d, "Soles por integrante   •   (2 × 600 + 6 × 400) / 8 = 450")
    elif n == 40:
        _barras(
            d,
            "Ingreso mensual de la simulación",
            [
                ("Inicial", 2000, "S/ 2000"),
                ("Nominal final", 2200, "S/ 2200"),
                ("Real final", 2200 / 1.16, "S/ 1896,55"),
            ],
            2200,
            "Al expresar ambos importes a precios iniciales se pierde 5,17 %.",
        )
    elif n == 41:
        _barras(
            d,
            "Costo ilustrativo de la categoría, en soles",
            [
                ("2020", 150, "150,00"),
                ("2021", 192, "192,00"),
                ("2022", 247.68, "247,68"),
                ("2023", 262.5408, "262,54"),
            ],
            262.5408,
            "Factor final de la cadena   •   1,28 × 1,29 × 1,06 = 1,750272",
        )
    elif n == 42:
        _partes(
            d,
            "Uso del presupuesto en julio de 2025",
            [
                (33.3, "Siempre", "33,3 %"),
                (25, "Casi siempre", "25,0 %"),
                (41.7, "Otras respuestas", "41,7 %"),
            ],
            "Uso frecuente, 58,3 %   •   Casi siempre dentro del grupo, 42,88 %",
        )


def _finanzas(d, n):
    if n == 43:
        _columnas(
            d,
            ["Plan", "Neto inicial", "Pago final", "Costo anual"],
            [["Río", "S/ 1960", "S/ 2100", "7,14 %"], ["Valle", "S/ 2000", "S/ 2130", "6,50 %"]],
            "El costo relativo se calcula sobre el monto recibido.",
            [(2, 3)],
        )
    elif n == 44:
        _titulo(d, "Cada dos meses se aplica un factor de 1,02")
        for i in range(7):
            x = 84 + 92 * i
            if i < 6:
                d.arrow(x + 8, 101, x + 80, 101, verde, 3)
            d.dot(x, 101, 7, azul)
            d.text(x, 142, str(i * 2), 22, azul)
        d.text(359, 176, "Tiempo en meses", 18, tinta)
        _nota(d, "Seis periodos   •   1,02⁶ equivale a un aumento de 12,62 %.")
    elif n == 45:
        _pasos(
            d,
            "La comisión afecta a todo el saldo",
            [("Inicio", "S/ 4000"), ("Sube 10 %", "S/ 4400"), ("Tras el cargo", "S/ 4312")],
            "La meta crece 7,8 % y el fondo necesita rendir 10 % bruto.",
        )
    elif n == 46:
        _partes(
            d,
            "Precio de lista de S/ 1600",
            [(1400, "Al contado", "S/ 1400"), (200, "Diferencia", "S/ 200")],
            "La rebaja usa 200/1600 y el costo de aplazar usa 200/1400.",
        )
    elif n == 47:
        _columnas(
            d,
            ["Año", "Simple en S/", "Compuesto en S/"],
            [["3", "1165,00", "1157,63"], ["4", "1220,00", "1215,51"], ["5", "1275,00", "1276,28"]],
            "Saldos al céntimo   •   La ventaja cambia de lado en el año 5.",
            [(1, 1), (2, 1), (3, 2)],
        )
    elif n == 48:
        _recta(
            d,
            "Capital inicial en soles",
            500,
            1500,
            [(500, "", "500"), (1000, "", "1000"), (1500, "", "1500")],
            "Sur gana antes del empate y Norte gana tras superar S/ 1000.",
            10,
        )
    elif n == 49:
        _titulo(d, "Cantidad de periodos ganados por cada aporte")
        for i in range(4):
            y = 74 + i * 31
            d.text(102, y + 6, "Mes " + str(i + 1), 18, tinta)
            for j in range(4):
                x = 167 + j * 125
                d.box(x, y - 12, 120, 24, menta if j > i else crema if i == j else "#f3f5f8", 4)
                d.text(
                    x + 60,
                    y + 6,
                    "Ambos" if j > i else "Solo inicio" if j == i else "—",
                    16,
                    verde if j > i else ocre if i == j else gris,
                )
        _nota(d, "Adelantar cada depósito añade un mes de intereses.")
    elif n == 50:
        _columnas(
            d,
            ["Fecha del retiro", "Valor que se resta al mes 3"],
            [["Cierre del mes 1", "S/ 500 × 1,02² = S/ 520,20"], ["Cierre del mes 3", "S/ 500,00"]],
            "Adelantar dos meses el retiro reduce el saldo en S/ 20,20.",
            [(1, 1)],
        )
    elif n == 51:
        _columnas(
            d,
            ["Tipo de gracia", "Pagos en dos meses", "Deuda al cierre"],
            [["Total", "S/ 0", "S/ 3121,20"], ["Parcial", "S/ 120", "S/ 3000"]],
            "La gracia total capitaliza el interés no pagado.",
        )
    elif n == 52:
        _barras(
            d,
            "Intereses por periodo con amortización constante",
            [
                ("Cierre 1", 48, "S/ 48"),
                ("Cierre 2", 36, "S/ 36"),
                ("Cierre 3", 24, "S/ 24"),
                ("Cierre 4", 12, "S/ 12"),
            ],
            48,
            "Cada cuota suma S/ 600 de amortización al interés mostrado.",
        )
    elif n == 53:
        _titulo(d, "Dos pagos iguales de S/ 1210")
        for i, (a, b) in enumerate([(1000, 210), (1100, 110)]):
            y = 74 + i * 66
            d.text(101, y + 22, "Pago " + str(i + 1), 19, tinta)
            for x, w, t, f, c in [
                (166, 465 * a / 1210, a, celeste, azul),
                (166 + 465 * a / 1210, 465 * b / 1210, b, menta, verde),
            ]:
                d.box(x, y, w, 34, f, 0)
                d.text(x + w / 2, y + 24, t, 19, c, True, w - 5)
        _nota(d, "A la izquierda, capital amortizado. A la derecha, interés en soles.")
    elif n == 54:
        _columnas(
            d,
            ["Cierre", "Interés", "Cuota", "Saldo"],
            [
                ["1", "20,00", "346,75", "673,25"],
                ["2", "13,47", "346,75", "339,97"],
                ["3", "6,80", "346,77", "0,00"],
            ],
            "Importes en soles   •   El ajuste final es de dos céntimos.",
            [(2, 1), (3, 2), (3, 3)],
        )
    elif n == 55:
        _columnas(
            d,
            ["Bruto", "Retención", "Neto inmediato"],
            [["S/ 1500", "S/ 0", "S/ 1500"], ["S/ 1550", "S/ 124", "S/ 1426"]],
            "Caso de 2026 con agente retenedor y sin suspensión.",
            [(2, 1)],
        )
    elif n == 56:
        _titulo(d, "Deducción del artículo 45 en el caso estudiado")
        d.line(94, 167, 654, 167, gris, 2)
        d.line(94, 167, 94, 63, gris, 2)
        d.line(94, 167, 494, 76, azul, 4)
        d.line(494, 76, 654, 76, verde, 4)
        d.line(494, 80, 494, 167, linea, 2)
        d.dot(494, 76, 7, verde)
        d.text(70, 83, 24, 18, tinta)
        d.text(94, 188, 0, 17, tinta)
        d.text(494, 188, 120, 17, tinta)
        d.text(238, 94, "20 % de la renta", 19, azul)
        d.text(579, 110, "Tope de 24", 18, verde)
        _nota(d, "Base bruta en el eje horizontal y deducción en el vertical, en UIT.")
    elif n == 57:
        _pasos(
            d,
            "Suma de las categorías de trabajo, en soles",
            [("24 000 + 40 000", "64 000"), ("Restar 38 500", "25 500"), ("Aplicar 8 %", "2040")],
            "Ejercicio 2026   •   Se descuentan las 7 UIT una sola vez.",
        )
    elif n == 58:
        _partes(
            d,
            "La base cambia de 19,5 a 21 UIT",
            [(0.5, "0,5 UIT al 14 %", "0,07 UIT"), (1, "1 UIT al 17 %", "0,17 UIT")],
            "Impuesto adicional   •   0,24 UIT de 2026 equivalen a S/ 1320.",
        )
    elif n == 59:
        _partes(
            d,
            "Precio final con impuesto incluido",
            [(850, "Base rebajada", "S/ 850"), (153, "Impuesto total", "S/ 153")],
            "El impuesto es 18 % de la base y 18/118 del precio final.",
        )
    elif n == 60:
        _titulo(d, "Importe antes y después del ajuste, en soles")
        for i, rotulo in enumerate(["0,80", "0,85", "0,90"]):
            x = 94 + 178 * i
            y = 155 - 39 * i
            d.line(x, y, x + 178, y, colores[i], 4)
            d.dot(x + 178, y, 6, blanco, colores[i], 3)
            d.dot(x, y, 6, colores[i])
            d.text(x + 87, y - 12, rotulo, 19, colores[i])
            d.text(x, 187, rotulo, 18, tinta)
        d.text(628, 187, "0,95", 18, tinta)
        _nota(d, "Cada nivel admite su inicio y excluye el siguiente escalón.")
    elif n == 61:
        _columnas(
            d,
            ["Caso", "Valor hoy", "Valor al mes 2"],
            [
                ["Pedido", "S/ 2047,29", "S/ 2130,00"],
                ["Referencia", "S/ 2000,00", "S/ 2080,80"],
                ["Ventaja", "S/ 47,29", "S/ 49,20"],
            ],
            "Ambas diferencias están relacionadas por el factor 1,02².",
            [(3, 1), (3, 2)],
        )
    elif n == 62:
        _columnas(
            d,
            ["Calendario", "Mes 1", "Mes 2", "Al cierre 2"],
            [["Dividido", "1000", "1060", "2080"], ["Pago único", "0", "2060", "2060"]],
            "Soles   •   El cobro del primer mes gana S/ 20 hasta el segundo.",
            [(1, 3)],
        )
    elif n == 63:
        _columnas(
            d,
            ["Capitalización", "Tasa periódica", "Factor anual"],
            [["Mensual", "1 %", "1,12682503"], ["Bimestral", "2 %", "1,12616242"]],
            "Con S/ 10 000, la diferencia al año se aproxima a S/ 6,63.",
        )
    elif n == 64:
        _pasos(
            d,
            "Plan de conversión a un año, valores supuestos",
            [
                ("S/ 3700 ÷ 3,70", "1000 dólares"),
                ("Gana 2 %", "1020 dólares"),
                ("× 3,85 × 0,99", "S/ 3887,73"),
            ],
            "La alternativa en soles deja S/ 3885 al mismo vencimiento.",
        )
    elif n == 65:
        _columnas(
            d,
            ["Tasas en orden", "Parte inicial al cierre", "Aporte al final"],
            [["3 % y 7 %", "S/ 3306,30", "S/ 856"], ["7 % y 3 %", "S/ 3306,30", "S/ 824"]],
            "El aporte de S/ 800 recibe únicamente la segunda tasa.",
            [(1, 2)],
        )
    elif n == 66:
        _pasos(
            d,
            "Comparar dos pagos en la fecha de vencimiento",
            [
                ("Precio de lista", "S/ 5000"),
                ("Rebaja de 4 %", "S/ 4800"),
                ("Factor 1,02²", "S/ 4993,92"),
            ],
            "Ventaja del pronto pago al mes dos   •   S/ 6,08",
        )
    elif n == 67:
        _recta(
            d,
            "Puntos entre 0,41 y 0,42",
            0.41,
            0.42,
            [
                (0.41, "abierto", "0,41"),
                (0.41 + raiz(2) / 1000, "", "x irracional"),
                (0.415, "", "83/200"),
                (0.42, "abierto", "0,42"),
            ],
            "x = 0,41 + √2/1000   •   El otro punto interior es racional.",
            10,
        )
    elif n == 68:
        _columnas(
            d,
            ["Operación", "Expresión", "Valor"],
            [
                ["Producto", "√12 × √27", "18"],
                ["Suma", "2√3 + 3√3", "5√3"],
                ["Diferencia", "2√3 − 3√3", "−√3"],
            ],
            "La suma y el producto no comparten la misma propiedad.",
            [(1, 2)],
        )
    elif n == 69:
        _recta(
            d,
            "Producto posible de los coeficientes",
            9.751,
            10.251,
            [(9.751, "", "9,751"), (10, "", "10"), (10.251, "", "10,251")],
            "Desde 10, el exponente normalizado pasa de 3 a 4.",
        )
    elif n == 70:
        _recta(
            d,
            "Marcas y centro de la franja, en centímetros",
            47,
            53,
            [(47, "", "47"), (48, "", "48"), (50, "", "50"), (51, "", "51"), (53, "", "53")],
            "48 dista hasta 5 cm de los extremos y 51 dista hasta 4 cm.",
            6,
        )
    elif n == 71:
        _barras(
            d,
            "Dos porcentajes con bases diferentes",
            [
                ("Inicio", 250, "250 puntos"),
                ("Baja de 20 %", 200, "200 puntos"),
                ("Alza de 20 %", 240, "240 puntos"),
            ],
            250,
            "Se pierden 50 puntos, pero solo se recuperan 40.",
        )
    elif n == 72:
        _titulo(d, "Longitud necesaria frente a rollos de 10 metros")
        for i in range(5):
            x = 77 + i * 114
            d.box(x, 81, 112, 58, celeste, 3, azul, 2)
            d.text(x + 56, 118, "10 m", 21, azul)
        d.line(77, 160, 77 + 568 * 14.52 * pi / 50, 160, verde, 7)
        d.text(320, 187, "Longitud del pedido máximo, unos 45,62 m", 18, verde)
        _nota(d, "Con uniones, cinco rollos cubren las doce mesas.")


def cantidad11(clave):
    """Devuelve el esquema de la ficha de cantidad indicada por sus dos cifras finales."""
    n = int(clave)
    d = SVG((n - 1) % 5)
    d.box(17, 13, 686, 238, blanco, 18)
    if n <= 18:
        _algebra(d, n)
    elif n <= 42:
        _medidas(d, n)
    else:
        _finanzas(d, n)
    d.cap(_fichas()[n]["diagram"]["title"])
    return d.out()
