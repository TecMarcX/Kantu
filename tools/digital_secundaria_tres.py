"""Cálculos, diseños y simulaciones de proyectos digitales en tercero de secundaria."""

import json
from math import sin as seno, cos as coseno, radians as radianes
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g09trd.json"
    return {int(f["id"][-2:]): f for f in json.loads(ruta.read_text(encoding="utf-8"))}


def _simbolo(p, x, y, s, t=70):
    if not icono(p, x, y, s, t):
        p.text(x, y + 9, s, 31, azul, True, t + 34)


def _pie(p, s):
    p.box(34, 191, 652, 47, tinta, 12)
    p.text(360, 222, s, 21, blanco, True, 625)


def _tramos(p, partes, simbolos, conectar):
    for i, (parte, simbolo) in enumerate(zip(partes, simbolos)):
        x = 138 + 222 * i
        p.box(x - 99, 25, 198, 212, fondos[i], 15)
        p.dot(x, 79, 43, blanco)
        _simbolo(p, x, 79, simbolo, 57)
        p.lines(x, 149, parte["label"], 185, 50, 22, colores[i], True, 2)
        p.lines(x, 203, parte["detail"], 178, 55, 21, tinta, False, 2)
        if i and conectar:
            p.arrow(x - 124, 80, x - 98, 80, gris, 4)


def _seleccion(p, n, tabla):
    resaltado, expresion = {
        1: ([1], "=REDONDEAR(A2*B2;2)     →     S/ 9,96"),
        2: ([1], "=REDONDEAR.MAS(A2/B2;0)     →     12 paquetes"),
        3: ([1], "95 = 8 × 11 + 7     ·     Quedan 7 lápices"),
        4: ([3, 4], "=MAX(B2:B5)-MIN(B2:B5)     →     157,50 mm"),
        5: ([3, 5], "=MEDIANA(B2:B6)     →     5 minutos"),
        6: ([1], "=REDONDEAR((B2-A2)*1440;0)     →     45 minutos"),
        7: ([1, 2, 3], "=SUMA.PRODUCTO(B2:B4;C2:C4)     →     S/ 31"),
        8: ([1, 4], "Norte y al menos 20 cuadernos     ·     2 lotes"),
        9: ([1, 4], "Papel recibido     ·     6 + 4 = 10 kg"),
        10: ([1, 3, 5], "Ruta A por la mañana     ·     18 entre 3 = 6 minutos"),
        11: ([2, 4, 6], "=MAX.SI.CONJUNTO(C2:C7;B2:B7;2026)     →     6,76 m³/s"),
        12: ([2, 4], '=SI(Y(A2<=90;B2<=20);"Listo";"Revisar")'),
        13: ([3], "=BUSCARV(D2;$A$2:$B$4;2;0)     ·     D2 contiene T12"),
        14: ([2], "30 × 4 − 38 = 82 soles     ·     Se alcanza la meta"),
        15: ([1, 4], "Centro y Cuento     ·     12 + 7 = 19 libros"),
        16: ([1, 2, 3], "Norte por la mañana o Sur por la tarde     ·     14 litros"),
        17: ([1, 3], "Este     ·     2 mediciones y 3 campos ocupados"),
        18: ([2, 3, 4], "Del día 2 al 4     ·     Máximo de 12 km"),
        19: ([1, 3, 4, 6], "Suman al menos 30 confirmados     ·     3A y 3C"),
        20: ([1, 2], "Códigos distintos     ·     007 y 7"),
        21: ([1, 2], "Resumen por proyecto     ·     13 piezas y 3 revisiones"),
        40: ([3], "Último turno     ·     3 personas y 4 plazas"),
        42: ([1, 2], "Conservación del total     ·     20 + 12 = 18 + 14"),
        54: ([3], "La siguiente atención corresponde a T. Luego irá R."),
        55: ([2], "Mejor puntaje entre las partidas completas     ·     92"),
        56: ([3], "La segunda llegada produce el primer desacuerdo."),
    }[n]
    filas = [tabla["headers"], *tabla["rows"]]
    h = min(45, 161 / len(filas))
    margen = 105 - h * len(filas) / 2
    pesos = [max(10, len(t)) for t in tabla["headers"]]
    if n in (8, 9, 10, 12, 15, 16, 17, 18, 19, 20, 21, 40, 42, 54, 55, 56):
        pesos = [max(8, max(len(f[j]) for f in filas)) for j in range(len(filas[0]))]
    if n == 11:
        pesos = [23, 10, 11]
    for i, f in enumerate(filas):
        x = 38
        for j, t in enumerate(f):
            ancho = 646 * pesos[j] / sum(pesos)
            fondo = azul if i == 0 else fondos[1] if i in resaltado else "#eef2f7"
            p.box(x, margen + i * h, ancho - 2, h - 1.5, fondo, 3)
            if n == 17 and i == 5 and j == 1:
                t = ""
            p.text(
                x + ancho / 2 - 1,
                margen + (i + 0.5) * h + min(8, h * 0.23),
                t,
                min(24, h * 0.75),
                blanco if not i else verde if i in resaltado else tinta,
                i == 0 or i in resaltado,
                ancho - 13,
            )
            x += ancho
    _pie(p, expresion)


def _punto(x, y, r, a):
    return x + r * coseno(radianes(a)), y - r * seno(radianes(a))


def _diseno(p, n):
    if n == 22:
        for i in range(3):
            p.box(102 + 65 * i, 167 - 40 * (i + 1), 50, 40 * (i + 1), colores[i], 2)
        p.text(454, 137, "Grada", 91, tinta, True, 330)
        _pie(p, "3 barras de 10 y 2 espacios de 3     ·     Ancho de 36")
    elif n == 23:
        p.box(192, 34, 336, 144, fondos[4], 2, pardo, 2)
        p.box(216, 58, 288, 96, azul, 2)
        p.text(360, 115, "72 × 24", 32, blanco)
        p.text(120, 111, "6", 27, pardo)
        p.arrow(143, 106, 206, 106, pardo, 4)
        p.text(595, 110, "6", 27, pardo)
        p.arrow(573, 106, 516, 106, pardo, 4)
        _pie(p, "Marco de 84 × 36 con margen de 6 por cada lado")
    elif n == 24:
        for i, x in enumerate([191, 529]):
            p.box(x - 149, 26, 298, 154, fondos[1], 15)
            p.dot(x, 103, 67.5, azul)
            p.dot(x, 103, 37.5, blanco if not i else fondos[1])
        _pie(p, "Tapa blanca a la izquierda     ·     Abertura a la derecha")
    elif n == 25:
        p.path("M70 152 Q276 179 360 107 Q444 35 650 62", "none", azul, 8)
        p.line(276, 179, 444, 35, verde, 3)
        for x, y in [(70, 152), (360, 107), (650, 62)]:
            p.dot(x, y, 10, blanco, azul, 5)
        for x, y in [(276, 179), (444, 35)]:
            p.dot(x, y, 8, verde)
        p.text(187, 70, "Nodos", 24, azul)
        p.arrow(146, 78, 88, 134, azul, 3)
        p.text(525, 151, "Controles alineados", 22, verde)
        _pie(p, "El nodo central conserva su posición y se ajusta la curva.")
    elif n == 26:
        for i, (x, d) in enumerate([(199, 15), (523, 50)]):
            p.box(x - 96, 29, 96 - d / 2, 114, azul, 3)
            p.box(x + d / 2, 29, 96 - d / 2, 114, azul, 3)
            p.text(x, 173, ["Hueco de 3 px", "Hueco de 10 px"][i], 21, tinta)
        _pie(p, "Al reducir a un quinto     ·     0,6 px y 2 px")
    elif n == 27:
        for i, x in enumerate([143, 360, 577]):
            p.box(x - 97, 34, 194, 190, "#edf1f6", 17)
            p.text(x, 199, ["Lectura", "Muestra", "Orientación"][i], 22, tinta, True, 180)
        p.path(
            "M143 142 Q112 122 83 135 V65 Q116 55 143 74 Q170 55 203 65 V135 Q174 122 143 142Z",
            blanco,
            tinta,
            6,
        )
        p.line(143, 74, 143, 142, tinta, 5)
        p.box(306, 65, 108, 83, blanco, 2, tinta, 9)
        p.arrow(523, 105, 632, 105, tinta, 10)
    elif n == 28:
        p.box(65, 66, 307.2, 76.8, fondos[1], 0)
        p.box(65, 66, 76.8, 76.8, verde, 6)
        p.box(167.4, 78.8, 204.8, 51.2, azul, 5)
        p.text(269.8, 112, "Nombre", 24, blanco)
        p.box(434, 29, 204.8, 153.6, fondos[1], 0)
        p.box(498, 29, 76.8, 76.8, verde, 6)
        p.box(434, 131.4, 204.8, 51.2, azul, 5)
        p.text(536.4, 165, "Nombre", 24, blanco)
        _pie(p, "Horizontal 96 × 24    y    apilada 64 × 48")
    elif n == 29:
        for i in range(5):
            x = 72 + i * 120
            p.box(x, 40, 96, 96, fondos[0], 0, azul, 2)
            p.path(f"M{x+48} 55 l33 33 -33 33 -33 -33Z", verde)
            p.text(x, 169, i * 10, 21, azul)
        p.text(648, 169, "48", 21, lila)
        _pie(p, "Coordenadas de inicio y fin     ·     Cada hueco mide 2")
    elif n == 30:
        p.dot(175, 130, 104, fondos[0])
        for i in range(8):
            a = i * 45
            x, y = _punto(175, 130, 103, a)
            p.line(175, 130, x, y, blanco, 3)
            puntos = [
                _punto(175, 130, radio, a + angulo) for radio, angulo in [(20, 22.5), (89, 9), (89, 36)]
            ]
            p.path(
                "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in puntos) + "Z",
                azul if i % 2 == 0 else verde,
            )
            x, y = _punto(175, 130, 72, a + (16 if i % 2 == 0 else 29))
            p.dot(x, y, 5, "#ffe591")
        for i, s in enumerate(["8 sectores de 45°", "2 sectores por pareja", "4 parejas de 90°"]):
            p.text(486, 77 + i * 60, s, 27, colores[i], True, 353)
    elif n == 31:
        p.box(93, 25, 240, 160, pardo, 0)
        p.box(109, 41, 208, 128, fondos[0], 0)
        p.text(213, 113, "26 × 16", 28, tinta)
        for i, s in enumerate(["Exterior de 30 × 20", "Grosor de 2", "Interior de 26 × 16"]):
            p.text(513, 60 + i * 51, s, 23, colores[i], True, 288)
        _pie(p, "Área del marco     ·     600 − 416 = 184")
    elif n == 32:
        p.box(113, 36, 126, 140, fondos[0], 0, azul, 3)
        p.path("M113 36 H239 L218 176 H134Z", fondos[4], pardo, 3)
        p.box(134, 36, 84, 140, fondos[1], 0, verde, 3)
        for i, s in enumerate(
            [
                "Exterior     ·     Radio de 9 cm",
                "Interior     ·     Radio de 6 cm",
                "Altura común     ·     20 cm",
            ]
        ):
            p.text(467, 60 + i * 53, s, 24, colores[i], True, 374)
        _pie(p, "Corte del modelo entre dos cilindros de referencia")
    elif n == 33:
        for x in (216, 504):
            p.line(x, 171, x, 27, azul, 9)
            p.line(x, 171, 360, 171, verde, 9)
            p.dot(x, 171, 10, pardo)
        p.path("M216 27 A144 144 0 0 1 360 171 A144 144 0 0 1 504 27", "none", lila, 3)
        p.text(139, 55, "(0, 6)", 23, azul)
        p.text(582, 55, "(12, 6)", 23, azul)
        p.text(360, 36, "90° y −90°", 23, lila)
        _pie(p, "Hojas cerradas en verde y abiertas en azul")
    elif n == 34:
        for i, x in enumerate([174, 526]):
            for fila in (0, 1):
                for col in (0, 1):
                    p.box(x - 75 + 76 * col, 26 + 76 * fila, 73, 73, fondos[i], 9)
                    p.text(x - 38 + 76 * col, 76 + 76 * fila, 3 if fila else 1 + i, 36, colores[i])
            p.text(x, 218, ["A · 8 cubos", "B · 10 cubos"][i], 25, colores[i])
        p.text(360, 75, "Detrás", 19, gris)
        p.text(360, 147, "Delante", 19, gris)
    elif n == 35:
        p.dot(209, 129, 86, fondos[0], azul, 2)
        for i, a in enumerate([150, 270, 30]):
            x, y = _punto(209, 129, 86, a)
            p.line(209, 129, x, y, colores[i], 6)
            p.dot(x, y, 15, colores[i])
            p.text(
                488,
                77 + i * 57,
                ["Marcada · 150°", "Segunda · 270°", "Tercera · 30°"][i],
                26,
                colores[i],
            )
        p.dot(209, 129, 9, tinta)


def _pista(p, n):
    if n == 36:
        for i, (marca, cant) in enumerate([("4 pasos por s", 4), ("6 pasos por s", 6)]):
            y = 64 + i * 84
            p.text(127, y + 7, marca, 22, colores[i], True, 168)
            p.line(243, y, 640, y, gris, 3)
            for j in range(cant + 1):
                p.dot(243 + 397 * j / cant, y, 8, colores[i])
        _pie(p, "En un segundo     ·     4 × 3 = 6 × 2 = 12 píxeles")
    elif n == 37:
        for i in range(4):
            y = 53 + i * 53
            for j in range(5):
                p.box(61 + j * 76, y - 24, 68, 47, fondos[i % 2], 8)
            a, b = (95, 399) if i % 2 == 0 else (399, 95)
            p.arrow(a, y, b, y, colores[i % 2], 4)
            if i < 3:
                p.arrow(b, y + 8, b, y + 45, gris, 3)
        p.dot(95, 53, 7, azul)
        p.text(558, 83, "20 casillas", 26, tinta)
        p.text(558, 136, "16 avances", 24, azul)
        p.text(558, 188, "3 descensos", 24, verde)
    elif n == 38:
        for i in range(8):
            x, y = _punto(192, 130, 88, 90 - 45 * i)
            c = verde if i == 1 else azul if i == 6 else gris
            p.dot(x, y, 21, c)
            p.text(x, y + 8, i, 22, blanco)
        p.text(493, 68, "Inicio en 6", 26, azul)
        p.text(493, 128, "19 = 2 × 8 + 3", 26, tinta)
        p.text(493, 184, "6 → 7 → 0 → 1", 26, verde)
    elif n in (39, 48):
        t = [3, 5, 2] if n == 39 else [4, 5, 2]
        x = 56
        for i, v in enumerate(t):
            ancho = 608 * v / sum(t)
            p.box(x, 58, ancho - 3, 77, colores[i], 6)
            p.text(
                x + ancho / 2,
                104,
                (["Ingreso", "Función", "Salida"] if n == 39 else ["Giro", "Pausa", "Giro"])[i],
                25,
                blanco,
                True,
                ancho - 11,
            )
            p.text(x, 165, sum(t[:i]), 22, gris)
            x += ancho
        p.text(x, 165, sum(t), 22, gris)
        _pie(
            p,
            (
                "Un ciclo completo en minutos"
                if n == 39
                else "11 segundos exteriores     ·     6 activos y 5 en pausa"
            ),
        )
    elif n == 41:
        for i, (alto, v) in enumerate([(42, "Inicio"), (50, "Tras desbordar"), (38, "Tras retirar")]):
            x = 136 + 224 * i
            p.box(x - 67, 33, 134, 128, fondos[0], 4)
            p.box(x - 67, 161 - 2.56 * alto, 134, 2.56 * alto, azul, 2)
            p.text(x, 128, str(alto) + " L", 26, blanco)
            p.text(x, 204, v, 23, tinta, True, 201)
            if i == 1:
                p.text(x, 63, "Salen 7 L", 19, blanco)
    elif n == 49:
        for i, v in enumerate([91, 97, 100, 103]):
            x = 84 + (v - 91) * 45
            p.dot(x, 112, 17, colores[i])
            p.text(x, 64, v, 27, colores[i])
            p.text(x, 165, ["Inicio", "Paso 1", "Meta", "Candidata"][i], 21, colores[i])
        p.arrow(112, 112, 327, 112, azul, 4)
        p.arrow(381, 112, 461, 112, verde, 4)
        p.line(519, 112, 592, 112, gris, 3)
        _pie(p, "Se acepta 100 y se detiene el avance.")


def _ruedas(p, n):
    if n == 43:
        for i, (a, b) in enumerate([(30, 50), (42, 38)]):
            x = 175 + 337 * i
            p.dot(x, 66, 29, fondos[i], colores[i], 3)
            p.dot(x, 66, 7, colores[i])
            p.path(f"M{x-30} {66+1.7*a} V66 a30 30 0 0 1 60 0 V{66+1.7*b}", "none", gris, 4)
            p.dot(x - 30, 66 + 1.7 * a, 6, rojo)
            p.box(x + 7, 66 + 1.7 * b, 46, 29, colores[i], 5)
            p.text(x - 65, 74 + 0.9 * a, a, 22, tinta)
            p.text(x + 65, 74 + 0.9 * b, b, 22, tinta)
            p.text(x + 98, 57, ["Inicio", "Final"][i], 19, colores[i])
        _pie(p, "La rueda queda fija     ·     30 + 50 = 42 + 38")
    elif n == 44:
        for i, x in enumerate([165, 548]):
            y = 143 - 36 * i
            p.line(x - 83, 34, x + 83, 34, gris, 7)
            p.dot(x, y, 28, fondos[i], colores[i], 3)
            p.path(f"M{x-30} 34 V{y} a30 30 0 0 0 60 0 V34", "none", tinta, 5)
            p.dot(x, y, 6, verde)
            p.text(x + 80, y + 8, ["140", "122"][i], 23, tinta)
        p.arrow(323, 145, 323, 108, verde, 4)
        p.text(361, 80, "Sube 18 px", 22, verde)
        _pie(p, "Cada tramo de soporte se acorta 18 píxeles.")
    elif n == 45:
        for i, (cuenta, fuerza, d) in enumerate([(2, "4", 6), (4, "2", 12), (6, "8/6", 18)]):
            x = 139 + 223 * i
            p.box(x - 99, 25, 198, 153, fondos[i], 12)
            p.text(x, 61, str(cuenta) + " tramos", 22, colores[i])
            p.text(x, 110, fuerza + " N", 29, tinta)
            p.text(x, 153, str(d) + " m", 23, tinta)
        _pie(p, "Fuerza por recorrido     ·     24 J en los tres modelos")
    elif n == 46:
        for i, x in enumerate([165, 555]):
            p.dot(x, 103, 63, fondos[i], colores[i], 5)
            p.dot(x, 103, 7, colores[i])
            p.line(x, 103, x, 40 + i * 126, colores[i], 5)
            p.dot(x, 40 + i * 126, 11, rojo)
        p.arrow(264, 105, 456, 105, gris, 5)
        p.text(360, 82, "2,5 vueltas", 24, lila, True, 181)
        _pie(p, "La marca acaba en el punto opuesto al inicial.")
    elif n == 47:
        # Los dos segmentos de cinta son tangentes exteriores comunes.
        for x, r, c in [(176, 29.6, azul), (505, 74, verde)]:
            p.dot(x, 105, r, blanco, c, 4)
        razon = (74 - 29.6) / 329
        seno_normal = (1 - razon**2) ** 0.5
        for signo in [-1, 1]:
            p.line(
                176 - 29.6 * razon,
                105 + signo * 29.6 * seno_normal,
                505 - 74 * razon,
                105 + signo * 74 * seno_normal,
                tinta,
                4,
            )
        for x, r, c in [(176, 4, azul), (505, 10, verde)]:
            p.dot(x, 105, 17, c)
            p.text(x, 112, r, 20, blanco)
        p.text(336, 112, "Radios", 21, gris)
        _pie(p, "Radio 4 con cinco vueltas y radio 10 con dos")


def _ruta(p):
    p.path("M119 151 L263 63 H453 L600 151", "none", verde, 6)
    p.line(119, 151, 600, 151, rojo, 3)
    for x, y, t in [
        (119, 151, "Entrada"),
        (263, 63, "Patio"),
        (453, 63, "Sala"),
        (600, 151, "Biblioteca"),
    ]:
        p.dot(x, y, 11, tinta)
        p.text(
            x + (-29 if x == 119 else 26 if x == 600 else 0),
            y - 27 if y == 151 else y - 21,
            t,
            21,
            tinta,
            True,
            130,
        )
    for x, y, t in [(169, 91, "3"), (360, 47, "2"), (547, 91, "4"), (358, 140, "11")]:
        p.text(x, y, t, 23, rojo if t == "11" else verde)
    _pie(p, "Por patio y sala, 9 minutos. Por enlace directo, 11.")


def _sorteo(p):
    for i in range(10):
        x = 75 + 63 * i
        c = 0 if i < 5 else 1 if i < 8 else 2
        p.box(x - 27, 43, 54, 64, colores[c], 8)
        p.text(x, 85, i, 26, blanco)
    for i, (x, v) in enumerate([(201, "Relato"), (453, "Poesía"), (610, "Teatro")]):
        p.text(x, 152, v, 24, colores[i])
    _pie(p, "5 de 10 para relato, 3 para poesía y 2 para teatro")


def _cupo(p):
    for i, (q, r) in enumerate([(3, 5), (6, 5), (5, 0)]):
        y = 61 + 71 * i
        p.text(115, y + 8, "Piden " + str(q), 22, tinta)
        for j in range(8):
            p.box(184 + 43 * j, y - 18, 35, 36, azul if j < 8 - r else fondos[1], 5)
        p.text(592, y + 8, str(r) + " libres", 21, verde)
        if i == 1:
            p.text(114, y + 31, "Rechazo", 17, rojo)


def digital9(clave):
    """Dibuja la tabla operativa, la construcción o un estado verificable del modelo."""
    n = int(clave)
    ficha = _fichas()[n]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    if n <= 21 or n in (40, 42, 54, 55, 56):
        _seleccion(p, n, ficha["table"])
    elif n <= 35:
        _diseno(p, n)
    elif n in (36, 37, 38, 39, 41, 48, 49):
        _pista(p, n)
    elif 43 <= n <= 47:
        _ruedas(p, n)
    elif n == 50:
        _ruta(p)
    elif n == 51:
        _sorteo(p)
    elif n == 52:
        _cupo(p)
    elif n == 53:
        _tramos(p, ficha["diagram"]["items"], ficha["iconos"], True)
    else:
        raise ValueError(clave)
    p.cap(ficha["diagram"]["title"])
    return p.out()
