"""Modelos para tercero. Las medidas se representan a escala dentro de cada
gráfico numérico. Los cortes geológicos y dibujos biológicos son esquemáticos.
"""

from math import cos as coseno, sin as seno, radians as radianes
import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
oro, hierba, agua = "#f9b529", "#87cb61", "#9ed8ec"
celeste, menta, lavanda, coral, crema = fondos
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g09ctv.json"
    return {int(f["id"][-2:]): f for f in json.loads(ruta.read_text(encoding="utf-8"))}


def _numero(n):
    return str(n).replace(".", ",")


def _simbolo(p, x, y, s, t=70):
    if not icono(p, x, y, s, t):
        p.text(x, y + 9, s, 31, azul, True, t + 34)


def _pie(p, s):
    p.box(34, 191, 652, 47, tinta, 12)
    p.text(360, 222, s, 21, blanco, True, 625)


def _tramos(p, datos, simbolos, conectar=True):
    for i, (objeto, simbolo) in enumerate(zip(datos, simbolos)):
        x = 138 + 222 * i
        p.box(x - 99, 26, 198, 210, fondos[i], 14)
        _simbolo(p, x, 77, simbolo, 69)
        p.lines(x, 140, objeto["label"], 179, 46, 20, colores[i], True, 2)
        p.lines(x, 195, objeto["detail"], 178, 70, 19, tinta, True, 3)
        if i and conectar:
            p.arrow(x - 119, 91, x - 101, 91, gris, 3)


def _barras(p, encabezado, filas, series):
    p.text(360, 40, encabezado, 23)
    escala = 410 / max(max(v[1:]) for v in filas)
    alto = 141 / len(filas)
    for i, (nombre, *valores) in enumerate(filas):
        y = 51 + (i + 0.5) * alto
        p.text(161, y + 7, nombre, 20, tinta, True, 129, "end")
        ancho = alto * 0.8 / len(valores)
        for j, v in enumerate(valores):
            centro = y + (j - (len(valores) - 1) / 2) * ancho
            p.box(180, centro - ancho * 0.42, 410, ancho * 0.84, fondos[j], 3)
            if v > 0:
                p.box(180, centro - ancho * 0.42, v * escala, ancho * 0.84, colores[j], 3)
            p.text(611, centro + 5, _numero(v), min(20, ancho + 2), colores[j], True, 62, "start")
    p.line(179, 54, 179, 191, gris, 2)
    for j, nombre in enumerate(series):
        x = 85 + 285 * j
        p.box(x, 213, 24, 19, colores[j], 4)
        p.text(x + 33, 230, nombre, 19, tinta, True, 239, "start")


def _cromosoma(p, x, y, c, doble=True, largo=16):
    p.line(x - 6 if doble else x, y - largo, x + 6 if doble else x, y + largo, c, 5)
    if doble:
        p.line(x + 6, y - largo, x - 6, y + largo, c, 5)
    p.dot(x, y, 3.5, tinta)


def _orillas(p, pares, marcas, tope):
    ancho = 444 / tope
    for j in range(tope + 1):
        x = 184 + j * ancho
        p.text(x, 43, j, 18, gris)
        p.line(x, 53, x, 227, "#ebeff6", 2)
    for j, ((a, b), rotulo) in enumerate(zip(pares, marcas)):
        y = 79 + 60 * j
        p.text(160, y + 6, rotulo, 21, colores[j], True, 123, "end")
        inicio = 184 + ancho * a
        fin = 184 + ancho * b
        p.box(inicio, y - 16, fin - inicio, 32, fondos[j], 16, colores[j], 2)
        for x in (inicio, fin):
            p.dot(x, y, 6, colores[j])


def _bisagra(p, angulos, etiquetas, largos):
    for j, (a, etiqueta) in enumerate(zip(angulos, etiquetas)):
        x = 360 + (j - (len(angulos) - 1) / 2) * 215
        p.box(x - 102, 24, 204, 211, fondos[j], 15)
        eje = x - 4
        for t, l in [(0, largos[0]), (a, largos[1])]:
            p.line(eje, 139, eje + l * coseno(radianes(t)), 139 - l * seno(radianes(t)), colores[j], 13)
        p.dot(eje, 139, 9, oro, tinta, 2)
        p.text(x, 181, str(a) + "°", 25, colores[j])
        p.text(x, 217, etiqueta, 19, tinta, True, 191)


def _celula(p, i):
    if i == 1:
        p.text(360, 45, "Este hacia la derecha · Distancias en mm", 22)
        for j, (a, b, nombre) in enumerate(
            [(0, 9, "Agua · +9"), (0, 4, "Célula · +4"), (9, 4, "Relativo · −5")]
        ):
            y = 86 + 55 * j
            p.text(178, y + 6, nombre, 20, colores[j], True, 145, "end")
            p.arrow(221 + a * 48, y, 221 + b * 48, y, colores[j], 6)
            p.dot(221 + a * 48, y, 6, colores[j])
        for j in (0, 4, 9):
            p.text(221 + j * 48, 233, j, 20, tinta)
    elif i == 2:
        _orillas(p, [(1, 4), (1, 6), (3, 6)], ["Inicio", "Extensión", "Retracción"], 7)
    elif i == 3:
        p.oval(360, 139, 263, 56, menta)
        p.oval(360, 139, 81, 20, verde)
        for a in range(4):
            x = 195 + 110 * a
            p.text(x, 43, "Zona " + "ABCD"[a], 20, colores[a])
            for k in range(6):
                xx = x - 42 + 16 * k
                yy = 139 - 56 * (1 - ((xx - 360) / 263) ** 2) ** 0.5
                p.path(f"M{xx} {yy} q{20-14*a} -14 {24-16*a} -35", "none", colores[a], 4)
        p.arrow(150, 212, 570, 212, gris, 3)
        p.text(360, 237, "La onda recorre las zonas", 18)
    elif i == 4:
        for j in range(2):
            x = 57 + 335 * j
            p.oval(x + 82, 105, 73, 43, fondos[j])
            p.dot(x + 83, 105, 15, colores[j])
            if j == 0:
                for a in range(26):
                    t = radianes(a * 360 / 26)
                    p.line(
                        x + 82 + 73 * coseno(t),
                        105 + 43 * seno(t),
                        x + 82 + 90 * coseno(t),
                        105 + 58 * seno(t),
                        azul,
                        3,
                    )
                p.text(x + 209, 105, "Cilios", 23, azul)
            else:
                p.path("M547 105 C580 40 620 170 664 92", "none", verde, 5)
                p.text(x + 209, 59, "Flagelo", 23, verde)
        _pie(p, "Muchas prolongaciones cortas o una larga")
    elif i == 5:
        p.oval(172, 117, 86, 41, celeste)
        p.dot(173, 118, 17, azul)
        for j in range(9):
            x = 112 + 15 * j
            y = 117 - 41 * (1 - ((x - 172) / 86) ** 2) ** 0.5
            for t in [-1, 1]:
                p.line(x, 117 + t * (117 - y), x + 8, 117 + t * (136 - y), azul, 3)
            x = 384 + j * 32
            p.box(x, 97, 30, 65, menta, 5)
            p.dot(x + 15, 134, 8, verde)
            p.line(x + 14, 96, x + 25, 75, verde, 4)
        p.arrow(114, 40, 230, 40, azul, 4)
        p.box(384, 40, 286, 25, agua, 7)
        p.arrow(425, 52, 612, 52, azul, 4)
        p.line(383, 165, 674, 165, verde, 4)
        p.text(175, 216, "Avanza el organismo", 22, azul)
        p.text(526, 216, "Se desplaza la capa", 22, verde)
    elif i == 7:
        _orillas(p, [(2, 6), (2, 9), (5, 9)], ["Inicio", "Extensión", "Acortamiento"], 10)
    elif i == 8:
        _bisagra(p, [135, 85], ["Inicio", "Después"], (90, 60))
    elif i == 9:
        _bisagra(p, [140, 95, 130], ["Inicio", "Flexión", "Extensión"], (77, 86))
    elif i == 10:
        for j, (s, t) in enumerate([("🐟", "Anchoveta"), ("🐬", "Delfín")]):
            x = 185 + j * 340
            _simbolo(p, x - 40, 87, s, 84)
            p.text(x, 159, t, 23, colores[j])
            if j == 0:
                p.oval(x + 62, 79, 7, 45, azul)
                p.arrow(x + 43, 80, x + 6, 80, gris, 3)
                p.arrow(x + 81, 80, x + 117, 80, gris, 3)
            else:
                p.oval(x + 62, 79, 45, 7, verde)
                p.arrow(x + 62, 60, x + 62, 29, gris, 3)
                p.arrow(x + 62, 97, x + 62, 130, gris, 3)
        _pie(p, "Cola vista desde atrás · Eje de oscilación")
    elif i == 11:
        _simbolo(p, 355, 103, "🦑", 108)
        p.arrow(278, 114, 77, 169, azul)
        p.arrow(432, 98, 633, 43, verde)
        p.text(148, 94, "Chorro", 23, azul)
        p.text(568, 139, "Reacción", 23, verde)
        _pie(p, "Los impulsos tienen sentidos opuestos")
    elif i == 12:
        for j, (v, t) in enumerate([(4, "Aire"), (-1, "Ave en el aire"), (3, "Ave y suelo")]):
            x = 150 + 210 * j
            p.arrow(x, 165 if v > 0 else 45, x, 165 - v * 31 if v > 0 else 45 - v * 31, colores[j])
            p.text(x + 51, 117, "+4" if j == 0 else ("−1" if j == 1 else "+3"), 24, colores[j])
            p.text(x, 211, t, 21, tinta)
        p.text(354, 240, "Cambios de altura en metros por segundo", 17, gris)
    elif i == 14:
        for j in range(2):
            x = 195 + j * 335
            p.oval(x, 96, 143, 62, fondos[j])
            for k in range(6):
                _cromosoma(p, x + 34 * (k - 2.5), 96, colores[j], j, 24)
            p.text(x, 187, ("G1 · 6 moléculas", "G2 · 12 moléculas")[j], 21, colores[j])
        p.text(360, 230, "6 cromosomas en ambos momentos", 21)
    elif i == 15:
        x = 60
        for k, (t, h) in enumerate([("G1", 8), ("S", 6), ("G2", 4), ("M", 2)]):
            p.text(x, 59, (x - 60) // 30, 20)
            p.box(x, 75, 30 * h, 67, colores[k], 0)
            p.text(x + 15 * h, 118, t, 26, blanco)
            p.text(x + 15 * h, 174, f"{h} h", 20, colores[k])
            x += 30 * h
        p.text(x, 59, 20, 20)
        _pie(p, "Hora 16 · Dentro de G2, después de la copia")
    elif i == 16:
        p.oval(360, 119, 226, 87, menta)
        for y in (66, 119, 172):
            for x in [179, 541]:
                p.line(x, 119, 360, y, gris, 2)
                p.dot(x, 119, 8, verde)
            _cromosoma(p, 360, y, lila)
        p.text(88, 125, "Polo", 21, verde)
        p.text(633, 125, "Polo", 21, verde)
        p.text(360, 232, "Metafase · Alineación central", 22)
    elif i == 17:
        for j in range(3):
            x = 139 + j * 220
            p.oval(x, 113, 100, 78, fondos[j])
            for t in (-1, 1):
                if j == 2:
                    p.oval(x + t * 44, 113, 39, 53, blanco)
                for k in range(4):
                    if j == 0 and t > 0:
                        continue
                    _cromosoma(
                        p,
                        x + (0 if j == 0 else t * (35 + 15 * (k % 2))),
                        68 + k * 30,
                        colores[j],
                        not j,
                        10,
                    )
            p.text(x, 225, ["4 duplicados", "8 separados", "4 por núcleo"][j], 21, colores[j])
    elif i == 18:
        p.path(
            "M60 106 C60 14 155 16 192 80 C229 16 324 14 324 106 C324 198 229 196 192 132 C155 196 60 198 60 106",
            celeste,
            azul,
            3,
        )
        p.box(392, 37, 265, 138, menta, 4, verde, 3)
        for x in [121, 262, 451, 595]:
            p.dot(x, 106, 21, lila)
        p.line(524, 85, 524, 127, verde, 7)
        for a, b in [(29, 65), (183, 147)]:
            p.arrow(192, a, 192, b, rojo, 4)
        for a, b in [(86, 48), (126, 164)]:
            p.arrow(524, a, 524, b, rojo, 4)
        p.text(192, 225, "Surco animal", 23, azul)
        p.text(524, 225, "Placa vegetal", 23, verde)
    elif i == 19:
        for j, (x, filas, paso) in enumerate([(84, 2, 36), (390, 3, 48)]):
            for fila in range(filas):
                for c in range(5):
                    p.box(x + c * paso, 63 + fila * 36, paso - 2, 34, fondos[j], 5, colores[j], 2)
            p.text(x + paso * 2.5, 212, ("10 × 6 = 60", "15 × 8 = 120")[j], 24, colores[j])
        p.text(360, 43, "Área en unidades cuadradas", 20)
    elif i == 20:
        for x, y, t, c in [
            (121, 78, "G1", azul),
            (359, 78, "S", verde),
            (587, 78, "G2", lila),
            (359, 187, "G0", pardo),
        ]:
            p.box(x - 65, y - 30, 130, 60, c, 14)
            p.text(x, y + 9, t, 26, blanco)
        p.arrow(195, 78, 282, 78, azul)
        p.arrow(434, 78, 511, 78, verde)
        p.arrow(145, 115, 278, 182, pardo)
        p.arrow(300, 149, 202, 97, pardo)
        p.text(521, 196, "Pausa reversible", 18, gris)
    elif i == 22:
        p.text(360, 46, "Actividad relativa · P y Q están presentes", 22)
        for j in range(2):
            y = 82 + j * 80
            p.text(121, y + 17, ("Tipo L", "Tipo R")[j], 21)
            for k, g in enumerate("PQ"):
                x = 209 + 228 * k
                alta = j == k
                p.box(x, y - 19, 204, 56, colores[k] if alta else fondos[k], 13)
                p.text(
                    x + 102,
                    y + 16,
                    g + (" · Alta" if alta else " · Baja"),
                    22,
                    blanco if alta else colores[k],
                )
    elif i == 23:
        for j in range(3):
            x = 139 + j * 220
            p.oval(x, 109, 98, 73, celeste)
            for k in range(4 if not j else 2):
                _cromosoma(
                    p,
                    x + (k - 1.5) * 37 if not j else x + (k - 0.5) * 52,
                    109,
                    [verde, rojo, verde, rojo][k],
                    j != 2,
                    32 if (k < 2 if not j else k == 0) else 16,
                )
            p.text(x, 218, ["Antes", "Tras meiosis I", "Tras meiosis II"][j], 20)
        p.text(360, 245, "Se muestra una célula por etapa", 16, gris)
    else:
        raise KeyError(i)


def _herencia(p, i):
    if i == 25:
        for j, simbolos in enumerate(("PMT", "pMt")):
            y = 71 + j * 81
            p.line(92, y, 627, y, fondos[j], 31)
            for k, s in enumerate(simbolos):
                x = 167 + 193 * k
                p.dot(x, y, 26, colores[j])
                p.text(x, y + 8, s, 25, blanco)
                if j:
                    p.text(x, 219, "Locus " + str(k + 1), 20)
    elif i in (27, 30):
        progenitor = i == 27
        for k, x in enumerate((195, 525)):
            rotulo = ("H", "h")[k] if progenitor else "Dd"
            p.box(x - 78, 136, 156, 76, fondos[k], 18)
            p.text(x, 184, rotulo, 32, colores[k])
            if progenitor:
                p.arrow(360, 93, x, 127, colores[k], 4)
            else:
                p.arrow(x, 127, 335 + 50 * k, 88, colores[k], 4)
                p.text(x, 95, "Aporta d", 18, colores[k])
        p.text(360, 72, "Hh" if progenitor else "dd", 35, tinta)
        p.text(360, 236, "Dos posibles gametos" if progenitor else "Dos progenitores moteados", 18, gris)
    elif i in (28, 31, 34):
        if i == 28:
            letras = "TtTt"
            datos = ["TT", "Tt", "tT", "tt"]
            pie = "Borde liso en 3 de 4 combinaciones"
        elif i == 31:
            letras = "RBRB"
            datos = ["RR", "RB", "BR", "BB"]
            pie = "Rojo · Dos combinaciones rosadas · Blanco"
        else:
            letras = "AaBb"
            datos = ["AB · 42", "Ab · 8", "aB · 8", "ab · 42"]
            pie = "Coincidencias en 100 gametos simulados"
        for k in range(2):
            p.text(180, 98 + 58 * k, letras[k], 24)
            p.text(293 + 178 * k, 47, letras[k + 2], 24)
            for j in range(2):
                m = k * 2 + j
                c = (
                    [verde, verde, verde, pardo][m]
                    if i == 28
                    else (
                        [rojo, "#f49cb1", "#f49cb1", blanco][m]
                        if i == 31
                        else [azul, lavanda, lavanda, azul][m]
                    )
                )
                p.box(209 + 178 * j, 60 + 58 * k, 168, 53, c, 7, gris, 1)
                p.text(
                    293 + 178 * j,
                    95 + 58 * k,
                    datos[m],
                    24,
                    blanco if c in [verde, pardo, rojo, azul] else tinta,
                )
        _pie(p, pie)
    elif i == 32:
        for j, (gen, n) in enumerate([("XX", 7), ("XY", 8), ("YY", 5)]):
            x = 148 + 212 * j
            p.box(x - 83, 32, 166, 135, celeste, 17)
            if j != 2:
                p.dot(x - (24 if j else 0), 88, 20, azul)
            if j:
                p.star(x + (25 if j == 1 else 0), 88, 23)
            p.text(x, 146, gen, 22)
            p.text(x, 214, str(n) + " figuras", 21)
    elif i == 33:
        for k, s in enumerate("ABC"):
            p.text(178, 84 + k * 57, s, 21)
            p.text(266 + 125 * k, 43, s, 21)
            for j, t in enumerate("ABC"):
                p.box(
                    210 + j * 125,
                    53 + k * 57,
                    112,
                    48,
                    menta if k == j else celeste if j > k else "#eeeef3",
                    6,
                )
                p.text(
                    266 + j * 125,
                    85 + k * 57,
                    s + t if j >= k else "Repite",
                    20,
                    gris if j < k else tinta,
                )
    else:
        raise KeyError(i)


def _relieve(p, i):
    if i == 37:
        for x, capas in [
            (70, [(30, "Corteza", azul), (115, "Manto", pardo)]),
            (369, [(95, "Litosfera", verde), (50, "Astenosfera", lila)]),
        ]:
            y = 75
            p.text(x + 132, 42, "Composición" if x == 70 else "Comportamiento", 21)
            for alto, n, c in capas:
                p.box(x, y, 264, alto, c, 0)
                p.text(x + 132, y + alto / 2 + 6, n, 19, blanco)
                y += alto
            p.text(x + 132, 241, "Límite a 30 km" if x == 70 else "Límite a 95 km", 17, gris)
    elif i == 39:
        p.path(
            "M50 98 L236 98 L327 54 L360 78 L393 54 L484 98 L670 98 L670 142 L50 142Z", crema, pardo, 3
        )
        for k in (-2, -1, 0, 1, 2):
            x = 360 + k * 132
            p.dot(x, 107, 8, rojo if not k else azul)
            p.text(x, 171, "Eje" if not k else str(abs(k) * 40) + " km", 20)
            p.text(x, 209, str(abs(k) * 2), 22, verde)
        p.text(360, 236, "Edad en millones de años", 17, gris)
        p.arrow(235, 50, 96, 50, azul, 4)
        p.arrow(485, 50, 624, 50, azul, 4)
    elif i in (40, 49):
        p.box(46, 94, 632, 131, crema, 3)
        p.path("M46 65 L256 65 L233 119 L147 100 L46 100Z", agua)
        p.path(
            "M240 120 L290 80 L383 80 L455 40 L515 79 L675 83 L675 125 L338 141Z", "#eec08a", pardo, 2
        )
        p.path("M47 104 L145 104 L245 128 L458 221", "none", azul, 17)
        p.text(135, 51, "Pacífico", 19, azul)
        p.text(147, 151, "Nazca", 20, azul)
        p.arrow(164, 157, 276, 184, azul, 3)
        p.text(572, 111, "Sudamérica", 19, tinta)
        if i == 49:
            for x, y in [(357, 168), (389, 182), (423, 198)]:
                p.arrow(x, y, x + 14, y - 27, verde, 3)
            p.oval(453, 151, 35, 14, rojo)
            p.arrow(453, 144, 453, 64, rojo, 5)
            p.text(575, 170, "Fusión parcial", 19, rojo)
            p.text(536, 203, "Fluidos en verde", 18, verde)
        else:
            p.text(252, 43, "Fosa", 20)
            p.arrow(250, 51, 237, 99, tinta, 3)
            p.text(542, 44, "Andes", 19, pardo)
            p.text(533, 175, "Descenso hacia", 18, azul)
            p.text(559, 198, "el continente", 18, azul)
    elif i == 41:
        for j in range(3):
            y = 113 + 23 * j
            p.path(f"M52 {y} C160 {y+70} 167 {y-126} 320 {y-52}", "none", colores[j], 14)
            p.line(389, y + 27, 524 + j * 12, y + 27, colores[j], 14)
            p.line(489 + j * 12, y - 40, 670, y - 40, colores[j], 14)
        p.line(460, 23, 565, 214, tinta, 4)
        p.arrow(403, 46, 434, 103, rojo, 4)
        p.arrow(635, 202, 607, 151, rojo, 4)
        p.text(182, 233, "Pliegue", 21)
        p.text(538, 233, "Falla inversa", 21)
    elif i == 43:
        for k in range(3):
            x = 142 + k * 220
            p.box(x - 91, 32, 182, 147, fondos[k], 10)
            if k <= 1:
                d = k * 21
                p.path(
                    f"M{x-79} {103-d} C{x-8} {103-d} {x+8} {103+d} {x+79} {103+d}", "none", colores[k], 8
                )
            else:
                p.line(x - 79, 82, x - 4, 82, lila, 8)
                p.line(x + 4, 124, x + 79, 124, lila, 8)
            p.line(x, 38, x, 174, gris, 2)
            p.text(x, 218, ["Inicio", "Deformación", "Salto de 35 cm"][k], 21, colores[k])
    elif i == 44:
        p.line(252, 50, 252, 218, azul, 5)
        p.line(252, 50, 378, 50, verde, 5)
        p.line(252, 218, 378, 50, lila, 5)
        p.dot(252, 50, 7, verde)
        p.star(252, 218, 13, oro)
        p.text(174, 53, "Epicentro", 19, verde)
        p.text(161, 220, "Hipocentro", 19, pardo)
        p.text(316, 39, "9 km", 18, verde)
        p.text(202, 131, "12 km", 20, azul)
        p.text(378, 144, "15 km", 21, lila)
        p.text(445, 55, "Escuela", 20)
    elif i in (45, 47):
        marcas = [0, 8, 16] if i == 45 else [0, 4, 9, 15]
        etiquetas = (
            ["Inicio", "Onda P", "Onda S"] if i == 45 else ["Inicio", "Detección", "Mensaje", "Llegada"]
        )
        p.line(97, 121, 619, 121, gris, 4)
        for k, (t, et) in enumerate(zip(marcas, etiquetas)):
            x = 97 + 522 * t / marcas[-1]
            p.dot(x, 121, 10, colores[k])
            p.text(x, 74, et, 21, colores[k])
            p.text(x, 164, f"{t} s", 22, colores[k])
        _pie(p, "Desfase simulado · 8 segundos" if i == 45 else "Margen simulado · 6 segundos")
    elif i == 50:
        for j in [0, 1]:
            x = 119 + j * 333
            p.box(x, 71, 146, 112, coral, 3)
            p.path(f"M{x} 56 v127 h146 v-127", "none", pardo, 5)
            for k in range(8):
                y = (
                    35 + 30 * (k // 3)
                    if not j and k < 6
                    else 114 + k * 8 if not j else 81 + 34 * (k // 3)
                )
                p.dot(x + 28 + 45 * (k % 3), y, 9 if not j else 13, blanco, rojo, 2)
            p.text(x + 73, 224, ["A · Escape fácil", "B · Gas retenido"][j], 21)
    elif i == 53:
        p.arrow(277, 55, 590, 55, azul, 5)
        p.text(183, 61, "Transporte", 21, azul)
        for k, s in enumerate(["🏘️", "🌋", "🏘️"]):
            _simbolo(p, 139 + k * 222, 132, s, 88)
        p.text(139, 208, "18 km al oeste", 20)
        p.text(360, 208, "Cráter", 20)
        p.text(583, 208, "18 km al este", 20)
    elif i == 55:
        for j in range(24):
            x = 93 + (j % 8) * 76
            y = 61 + 49 * (j // 8)
            p.oval(x, y, 29, 19, gris if j % 4 == 0 else "#f1d6ae")
        _pie(p, "18 claros y 6 oscuros · Conteo simulado")
    elif i == 56:
        p.dot(212, 112, 78, azul)
        p.dot(486, 112, 3.9, azul)
        p.line(134, 112, 290, 112, blanco, 2)
        p.text(212, 222, "4 mm", 22, azul)
        p.text(486, 222, "0,2 mm", 22, azul)
        p.text(486, 58, "Diámetros a escala", 19, gris)
    elif i == 57:
        p.box(65, 80, 590, 141, menta, 2)
        p.path("M65 80 H210 L375 221 H65Z", crema)
        p.box(65, 34, 590, 55, celeste, 1)
        p.line(65, 89, 655, 89, rojo, 4)
        p.line(214, 92, 375, 221, pardo, 3)
        p.text(359, 70, "C · Cubierta horizontal", 22, azul)
        p.text(157, 183, "A · Antigua", 21, pardo)
        p.text(515, 183, "B · Inclinada", 21, verde)
        p.text(506, 119, "Discordancia", 20, rojo)
    elif i == 58:
        for j in range(6):
            p.path(
                f"M55 {48+j*22} q67 27 130 0 t130 0", "none", (pardo if j % 2 == 0 else "#dbc9b0"), 17
            )
        for j in range(4):
            for k in range(7):
                p.box(389 + 39 * k, 31 + 37 * j, 38, 36, crema if (j + k) % 3 else celeste, 12, pardo, 1)
        p.text(184, 220, "Gneis · Bandas", 21)
        p.text(525, 220, "Cuarcita · Granos", 21)
    else:
        raise KeyError(i)


def vida9(clave):
    n = int(clave)
    f = _fichas()[n]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 238, blanco, 16)
    barras = {
        6: (
            "Longitudes del cuerpo recorridas en un segundo",
            [("Célula", 5), ("Pez", 2)],
            ("Escala relativa",),
        ),
        13: ("Volumen en G1 · Unidades relativas", [("Inicio", 12), ("Después", 18)], ("Una célula",)),
        26: (
            "Altura de dos genotipos · cm",
            [("Ambiente A", 40, 50), ("Ambiente B", 55, 55)],
            ("Genotipo J", "Genotipo K"),
        ),
        29: (
            "Casos con marca en series de 12",
            [("Esperado", 3), ("Serie U", 1), ("Serie V", 5)],
            ("Cantidad de casos",),
        ),
        35: (
            "Dos apariencias · Casos por grupo",
            [("Modelo", 180, 60), ("Registro", 182, 58)],
            ("Dominante", "Recesiva"),
        ),
        36: (
            "Apurímac · Variedades informadas por el INIA",
            [("Nativas", 120), ("Del INIA", 230)],
            ("Variedades de papa",),
        ),
        42: (
            "Altitud en metros sobre el nivel del mar",
            [("Cumbre", 1300, 1360), ("Cauce", 700, 715)],
            ("Inicio", "Después"),
        ),
    }
    pasos = {
        21: ("80", "+12", "−9"),
        24: ("🔬", "🌿", "🔄"),
        38: ("🦴", "🌊", "🛰️"),
        46: ("📊", "📍", "📏"),
        48: ("⛰️", "📏", "🏘️"),
        51: ("🏞️", "🌋", "🌊"),
        52: ("📈", "🌋", "⭐"),
        54: ("🌧️", "🪨", "🏞️"),
        59: ("🪨", "🔥", "🌧️"),
        60: ("🌊", "🌋", "📚"),
    }
    if n in barras:
        _barras(p, *barras[n])
    elif n in pasos:
        if n == 21:
            for j, etiqueta in enumerate(("80", "+12", "−9", "= 83")):
                x = 123 + 158 * j
                p.box(x - 68, 43, 136, 90, fondos[j], 14)
                p.text(x, 102, etiqueta, 34, colores[j])
                p.text(x, 185, ["Inicio", "Divisiones", "Pérdidas", "Final"][j], 20)
        else:
            _tramos(p, f["diagram"]["items"], pasos[n], n not in (46, 48, 60))
    elif n < 25:
        _celula(p, n)
    elif n < 37:
        _herencia(p, n)
    else:
        _relieve(p, n)
    p.cap(f["diagram"]["title"])
    return p.out()
