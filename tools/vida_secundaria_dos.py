"""Apoyos de segundo para funciones vitales, evolución, ciclos y energía.
Las barras comparten una escala en cada esquema. Los modelos de estructuras
son cualitativos y no reproducen tamaños anatómicos a escala.
"""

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
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g08ctv.json"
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
        if simbolo == "N₂":
            p.text(x - 4, 85, "N", 31, azul)
            p.text(x + 12, 93, "2", 20, azul)
        elif simbolo == "botón":
            p.line(x, 66, x, 108, verde, 4)
            p.oval(x, 73, 16, 22, hierba)
            p.oval(x, 66, 12, 16, blanco)
        elif simbolo in ("inicio", "maduro"):
            alto = 18 if simbolo == "inicio" else 34
            p.line(x, 42, x, 71, verde, 6)
            p.oval(x, 80, alto * 0.58, alto, verde if simbolo == "inicio" else pardo)
            p.oval(x, 80, alto * 0.48, alto - 3, hierba if simbolo == "inicio" else oro)
            for factor in (-0.22, 0.22):
                eje = x + factor * alto
                p.path(
                    f"M{x} {82-alto} Q{2*eje-x} 80 {x} {78+alto}",
                    "none",
                    verde if simbolo == "inicio" else pardo,
                    2,
                )
        else:
            _simbolo(p, x, 77, simbolo, 69)
        p.lines(x, 140, objeto["label"], 179, 46, 20, colores[i], True, 2)
        p.lines(x, 195, objeto["detail"], 178, 70, 19, tinta, True, 3)
        if i and conectar:
            p.arrow(x - 119, 91, x - 101, 91, gris, 3)


def _comparar(p, filas, pie):
    for i, (simbolo, titulo, detalle) in enumerate(filas):
        x = 196 + 328 * i
        p.box(x - 154, 24, 308, 151, fondos[i], 14)
        _simbolo(p, x - 95, 99, simbolo, 73)
        p.lines(x + 46, 64, titulo, 181, 61, 23, colores[i], True, 2)
        p.lines(x + 46, 126, detalle, 181, 82, 20, tinta, True, 3)
    _pie(p, pie)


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


def _modelo(p, i):
    if i == 1:
        p.oval(185, 105, 96, 64, menta)
        p.dot(184, 105, 17, lila)
        for x in (140, 230):
            for y in (80, 130):
                p.oval(x, y, 19, 10, verde)
        for a in range(3):
            for b in range(4):
                x = 411 + b * 56
                y = 39 + a * 45
                p.box(x, y, 54, 43, menta, 7, verde, 2)
                p.oval(x + 18, y + 19, 11, 6, verde)
                p.dot(x + 35, y + 28, 5, lila)
        p.text(185, 202, "Una célula completa", 22, azul, True, 296)
        p.text(522, 202, "Fragmento de tejido", 22, verde, True, 304)
        p.text(185, 229, "4 cloroplastos", 18, gris)
        p.text(522, 229, "12 células visibles", 18, gris)
    elif i == 2:
        p.box(65, 61, 439, 24, menta, 7, verde, 2)
        for a in range(11):
            x = 66 + 40 * a
            p.box(x, 88, 36, 58, menta, 12, verde, 1.6)
            p.oval(x + 17, 109, 9, 14, verde)
        for a in range(1, 9):
            p.oval(88 + 48 * a, 170 + 8 * (a % 2), 18, 12, hierba)
        for x, ancho in ((65, 165), (279, 225)):
            p.box(x, 198, ancho, 18, menta, 5, verde, 2)
        p.arrow(175, 30, 175, 108, pardo, 4)
        p.text(224, 48, "Luz", 20, pardo)
        p.arrow(255, 235, 255, 154, azul, 5)
        p.text(368, 238, "Dióxido de carbono", 17, azul)
        p.arrow(36, 128, 93, 128, lila, 4)
        p.text(83, 165, "Agua", 17, lila)
        for y, v in [
            (78, "Epidermis"),
            (122, "Empalizada"),
            (171, "Espacios de aire"),
            (211, "Epidermis"),
        ]:
            p.text(594, y, v, 19, tinta, True, 168)
    elif i == 3:
        p.oval(284, 130, 230, 100, verde)
        p.oval(284, 130, 222, 92, menta)
        p.oval(284, 130, 214, 84, blanco)
        p.oval(284, 130, 208, 78, menta)
        for x, y in ((127, 108), (252, 92), (366, 108)):
            for fila in range(4):
                p.oval(x + 43, y + fila * 13, 48, 10, verde)
                p.oval(x + 43, y + fila * 13, 42, 6, hierba)
        p.text(282, 183, "Estroma", 23, verde)
        p.line(418, 112, 526, 87, gris, 2)
        p.lines(603, 80, "Pilas de tilacoides", 143, 60, 20, tinta, True, 2)
        p.line(492, 170, 528, 188, gris, 2)
        p.lines(601, 188, "Doble envoltura", 144, 50, 19, tinta, True, 2)
    elif i == 4:
        # Los subíndices se dibujan aparte en equipos con tipografías básicas.
        for x, v in [
            (143, "6 CO"),
            (210, "+"),
            (256, "6 H"),
            (303, "O"),
            (393, "C"),
            (433, "H"),
            (483, "O"),
            (536, "+"),
            (595, "6 O"),
        ]:
            p.text(x, 48, v, 27)
        for x, v in [(185, "2"), (284, "2"), (411, "6"), (457, "12"), (502, "6"), (624, "2")]:
            p.text(x, 56, v, 18)
        p.arrow(331, 40, 365, 40, verde, 4)
        for j, (elemento, n) in enumerate([("Carbono", 6), ("Hidrógeno", 12), ("Oxígeno", 18)]):
            y = 85 + 41 * j
            p.text(143, y + 7, elemento, 20, tinta, True, 112, "end")
            for k in range(n):
                p.dot(169 + 26 * k, y, 9, colores[j])
            p.text(646, y + 7, str(n), 21, colores[j])
        _pie(p, "La cuenta de átomos es la misma a ambos lados")
    elif i == 7:
        p.oval(178, 115, 104, 65, menta)
        p.dot(156, 114, 39, azul)
        p.oval(233, 115, 20, 14, lila)
        for x, y in ((137, 107), (170, 122), (162, 99), (144, 130)):
            p.dot(x, y, 6, oro)
        from math import cos, sin, pi

        for k in range(14):
            a = 2 * pi * k / 14
            p.dot(519 + 92 * cos(a), 112 + 54 * sin(a), 20, menta, verde, 1.7)
            p.dot(519 + 92 * cos(a), 112 + 54 * sin(a), 6, lila)
        for x, y in ((494, 120), (508, 99), (537, 128), (552, 110)):
            p.dot(x, y, 6, pardo)
        p.text(176, 37, "Vacuola digestiva", 21, azul)
        p.text(518, 30, "Luz intestinal", 21, verde)
        _pie(p, "Dentro de una célula o en una cavidad entre células")
    elif i == 9:
        p.text(360, 42, "Dos perfiles de papel · Longitud del borde", 22)
        p.text(143, 82, "Liso", 21, azul)
        p.line(247, 75, 471, 75, azul, 6)
        p.text(578, 82, "8 cm", 22, azul)
        from math import sqrt

        # Cada tramo del perfil plegado mide tres centímetros a la misma escala.
        altura = sqrt(84**2 - 56**2)
        for x in (247, 359):
            p.line(x, 173, x + 56, 173 - altura, verde, 5)
            p.line(x + 56, 173 - altura, x + 112, 173, verde, 5)
        p.text(143, 145, "Plegado", 21, verde)
        p.text(578, 145, "12 cm", 21, verde)
        _pie(p, "Los pliegues aumentan el borde en un mismo ancho")
    elif i == 10:
        p.text(360, 39, "Una prolongación de la epidermis de la raíz", 22)
        p.box(304, 56, 346, 122, crema, 12)
        for x, y in ((358, 90), (441, 113), (582, 96), (598, 73), (613, 143), (522, 155)):
            p.dot(x, y, 10, agua, azul, 1.5)
        for y in (55, 139):
            p.box(67, y, 234, 38, menta, 8, verde, 2)
        p.path(
            "M67 98 H300 Q339 98 380 117 Q427 130 520 101 Q565 92 568 113 Q559 133 467 139 Q375 153 300 132 H67 Z",
            menta,
            verde,
            3,
        )
        p.oval(115, 115, 21, 11, lila)
        p.text(206, 122, "Célula", 17, verde)
        p.text(478, 76, "Pelo radical", 18, pardo)
        _pie(p, "La extensión celular aumenta el contacto con el suelo")
    elif i == 11:
        for j, (origen, fin, uno, dos) in enumerate(
            [("Hoja madura", "Tubérculo", "🍃", "🥔"), ("Tubérculo", "Brote", "🥔", "🌱")]
        ):
            y = 66 + j * 85
            _simbolo(p, 88, y, uno, 65)
            _simbolo(p, 635, y, dos, 65)
            p.text(203, y + 8, origen, 22, colores[j], True, 147)
            p.arrow(291, y, 441, y, colores[j], 4)
            p.text(522, y + 8, fin, 22, colores[j], True, 138)
            p.text(359, y - 8, "Azúcares", 17, gris)
        _pie(p, "Depósito de reservas y brotación inicial")
    elif i == 14:
        for x, y, titulo, detalle, j in (
            (194, 67, "Ventrículo derecho", "Hacia los pulmones", 0),
            (523, 67, "Pulmones", "Regreso al lado izquierdo", 1),
            (523, 189, "Ventrículo izquierdo", "Hacia el cuerpo", 3),
            (194, 189, "Tejidos", "Regreso al lado derecho", 2),
        ):
            p.box(x - 135, y - 38, 270, 78, fondos[j], 14)
            p.text(x, y - 4, titulo, 21, colores[j], True, 241)
            p.text(x, y + 22, detalle, 17, tinta, True, 240)
        for x, y, x2, y2 in (
            (335, 68, 382, 68),
            (523, 110, 523, 144),
            (383, 189, 335, 189),
            (194, 145, 194, 110),
        ):
            p.arrow(x, y, x2, y2, gris, 3)
    elif i == 16:
        p.text(360, 46, "Agua filtrada · 100 fichas", 24)
        for k in range(100):
            x = 65 + 24 * (k % 25)
            y = 73 + 29 * (k // 25)
            p.dot(x, y, 10, azul if k < 70 else verde if k < 98 else rojo)
        for j, (s, c) in enumerate([("70 vuelven", azul), ("28 vuelven", verde), ("2 salen", rojo)]):
            p.dot(104 + 213 * j, 216, 10, c)
            p.text(125 + 213 * j, 223, s, 20, tinta, True, 160, "start")
    elif i == 18:
        for x, lado, ancho in ((185, 1, 58), (505, 2, 116)):
            y = 182
            a = ancho / 2
            d = ancho * 0.29
            p.box(x - a, y - ancho, ancho, ancho, celeste, 0, azul, 2)
            p.path(f"M{x-a} {y-ancho} l{d} {-d} h{ancho} l{-d} {d} Z", menta, verde, 2)
            p.path(f"M{x+a} {y-ancho} l{d} {-d} v{ancho} l{-d} {d} Z", lavanda, lila, 2)
            p.text(x, y - a + 7, f"{lado} cm", 19, tinta, True, ancho - 6)
            p.text(x + 12, 222, f"{6*lado**2} cm²  /  {lado**3} cm³", 23, tinta)
    elif i == 19:
        _simbolo(p, 68, 116, "☀️", 66)
        for j in range(10):
            p.line(119 + j * 56, 55, 119 + j * 56, 168, "#ccdae1", 1.5)
            p.text(119 + j * 56, 188, str(j), 17, gris)
        for y, fin, c, t in ((85, 2, azul, "A"), (145, 9, verde, "B")):
            p.dot(455, y, 12, tinta)
            p.arrow(455, y, 119 + fin * 56, y, c, 5)
            p.text(455, y - 15, t, 18, tinta)
        p.text(360, 226, "Distancia a la fuente en cuadros", 22)
    elif i == 20:
        for j, (lugar, r) in enumerate([("Biblioteca", 40), ("Patio luminoso", 17)]):
            x = 201 + 317 * j
            p.path(f"M{x-132} 115 Q{x} -28 {x+132} 115 Q{x} 258 {x-132} 115 Z", blanco, tinta, 3)
            p.dot(x, 115, 62, verde)
            p.dot(x, 115, 54, hierba)
            p.dot(x, 115, r, tinta)
            p.dot(x - r * 0.42, 115 - r * 0.42, r * 0.2, blanco)
            p.text(x, 220, lugar, 22, colores[j])
    elif i == 22:
        for x, rotulo, detalle in [
            (140, "Receptor", "Piel"),
            (360, "Médula", "Integración"),
            (580, "Músculo", "Respuesta"),
        ]:
            p.box(x - 90, 119, 180, 102, celeste, 12)
            p.text(x, 158, rotulo, 21, azul)
            p.text(x, 194, detalle, 19, tinta, True, 164)
        for x in (235, 455):
            p.arrow(x, 164, x + 30, 164, gris, 3)
        p.box(241, 26, 238, 45, menta, 11)
        p.text(360, 56, "Hacia el encéfalo", 21, verde)
        p.arrow(360, 114, 360, 78, verde, 3)
    elif i == 25:
        for j in range(4):
            x = 111 + (j % 2) * 100
            y = 67 + (j // 2) * 78
            p.oval(x, y, 41, 33, menta)
            p.dot(x, y, 10, verde)
            x = 405 + (j % 2) * 98
            y = 33 + (j // 2) * 73
            p.box(x, y, 96, 71, celeste, 8, azul, 2)
            p.dot(x + 44, y + 34, 10, azul)
        p.lines(164, 213, "Cuatro organismos unicelulares", 302, 56, 21, verde, True, 2)
        p.lines(504, 213, "Cuatro células de la misma raíz", 308, 56, 21, azul, True, 2)
    elif i == 26:
        for x, grupos, rotulo in (
            (130, [azul], "Gameto"),
            (337, [verde], "Gameto"),
            (574, [azul, verde], "Cigoto"),
        ):
            p.dot(x, 109, 76, celeste if x == 130 else menta if x == 337 else lavanda)
            for j, c in enumerate(grupos):
                for k, largo in enumerate((67, 46, 30)):
                    xx = x + (k - 1) * 39 + (j * 2 - 1) * 8 * (len(grupos) - 1)
                    p.line(xx, 109 - largo / 2, xx, 109 + largo / 2, c, 10)
            p.text(x, 218, f"{rotulo} · {len(grupos)*3}", 21, tinta)
        p.text(232, 117, "+", 33, tinta)
        p.arrow(428, 109, 482, 109, gris, 4)
    elif i == 31:
        for j, (n, a) in enumerate([(30, 12), (50, 20)]):
            x = 85 + j * 326
            for k in range(n):
                p.dot(x + 24 * (k % 10), 49 + 25 * (k // 10), 10, verde if k < a else "#c2d3e0")
            p.text(x + 109, 210, f"{a} de {n} · 40 %", 22, tinta)
    elif i == 33:
        p.oval(164, 112, 117, 64, agua)
        for x, y in ((100, 95), (146, 131), (191, 105), (240, 120)):
            p.dot(x, y, 10, azul)
        p.arrow(297, 112, 368, 112, gris, 4)
        for y in (67, 155):
            p.oval(529, y, 119, 38, agua)
            for x in (475, 565):
                p.dot(x, y, 10, azul if y == 67 else verde)
        p.text(164, 217, "Un humedal", 21)
        p.text(529, 217, "Dos poblaciones aisladas", 21)
    elif i == 36:
        p.dot(302, 121, 98, celeste, azul, 3)
        p.dot(418, 121, 98, "none", verde, 3)
        p.text(245, 78, "X", 21, azul)
        p.text(475, 78, "Y", 21, verde)
        for x, s, c in [(252, "A   C", azul), (360, "B  D", lila), (468, "E   F", verde)]:
            p.text(x, 134, s, 23, c)
        p.text(360, 244, "6 códigos distintos", 19)
    elif i == 37:
        p.text(360, 49, "Biomasa del ecosistema estudiado", 23)
        p.box(60, 94, 600, 52, celeste, 0)
        p.box(60, 94, 90.6, 52, verde, 0)
        p.text(104, 79, "15,1 %", 19, verde)
        p.text(408, 128, "84,9 %", 24, azul)
        _pie(p, "El tramo verde representa al conjunto clave")
    elif i == 38:
        p.text(360, 43, "Cuenca · Unidades de agua", 24)
        p.box(258, 62, 197, 116, menta, 13)
        p.text(356, 112, "Reserva", 22, verde)
        p.text(356, 151, "+20", 28, verde)
        p.text(106, 115, "Lluvia 120", 22, azul)
        p.arrow(177, 112, 246, 112, azul, 4)
        for y, t in ((85, "Vapor 45"), (151, "Río 55")):
            p.arrow(468, y, 537, y, lila, 4)
            p.text(603, y + 7, t, 20, lila)
        _pie(p, "La infiltración del ejemplo queda dentro de la cuenca")
    elif i == 44:
        for d in range(1, 13):
            p.text(163 + d * 41, 44, str(d), 17, gris)
        for r, (etiq, ini, fin, c) in enumerate(
            [
                ("A · Flores", 4, 10, azul),
                ("A · Visitantes", 6, 12, verde),
                ("B · Flores", 1, 5, azul),
                ("B · Visitantes", 4, 10, verde),
            ]
        ):
            y = 61 + r * 47
            p.text(158, y + 20, etiq, 19, tinta, True, 128, "end")
            for d in range(1, 13):
                p.box(145 + d * 41, y, 36, 28, c if ini <= d <= fin else "#e8eff5", 4)
                if (r < 2 and 6 <= d <= 10) or (r >= 2 and 4 <= d <= 5):
                    p.dot(163 + d * 41, y + 14, 6, oro)
    elif i == 45:
        p.text(360, 50, "Intipampa · Potencia instalada en MW", 24)
        p.box(50, 84, 620, 78, verde, 0)
        p.box(50, 84, 620 * 40.7 / 91.7, 78, azul, 0)
        p.text(188, 131, "40,7 previos", 22, blanco)
        p.text(497, 131, "51 adicionales", 22, blanco)
        _pie(p, "Potencia después de la ampliación · 91,7 MW")
    else:
        raise KeyError(i)


def vida8(clave):
    n = int(clave)
    ficha = _fichas()[n]
    esquema = ficha["diagram"]
    partes = esquema["items"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 238, blanco, 16)
    barras = {
        6: (
            "Carbono · Unidades por tramo",
            [("Mañana", 8, 3), ("Mediodía", 12, 5), ("Tarde", 4, 4), ("Noche", 0, 9)],
            ("Fijación", "Liberación"),
        ),
        12: (
            "Comparación dentro de cada serie",
            [("Mayor", 10, 20), ("Menor", 6, 8)],
            ("Dióxido de carbono", "Salida de agua"),
        ),
        32: (
            "Descendientes por adulto",
            [("Valle A", 3, 2), ("Valle B", 1, 2)],
            ("Pico largo", "Pico corto"),
        ),
        39: (
            "Intercambio anual · Unidades de carbono",
            [("Zona A", 30, 42), ("Zona B", 27, 19)],
            ("Captación", "Liberación"),
        ),
        43: (
            "Concentración de dióxido de carbono en ppm",
            [("Hacia 1750", 280), ("2022", 419)],
            ("Referencia del MINEDU",),
        ),
        46: (
            "Energía por tramo · MWh",
            [("Mañana", 10, 10), ("Tarde", 20, 10), ("Noche", 8, 18)],
            ("Sol y viento", "Demanda"),
        ),
        47: (
            "Caudal en m³/s con derivación fija",
            [("Lluvias", 36, 24), ("Estiaje", 15, 3)],
            ("Entrada", "Queda en el río"),
        ),
        48: (
            "Energía ofrecida en kWh por tramo",
            [("Día", 35, 22), ("Noche", 0, 8)],
            ("Plan A", "Plan B"),
        ),
    }
    comparaciones = {
        8: (
            [("🐚", "Concha", "Filtra partículas del agua"), ("🦑", "Pota", "Lleva alimento al pico")],
            "Ambas intercambian gases mediante branquias",
        ),
        13: (
            [("🐟", "Anchoveta", "Oxígeno disuelto en el agua"), ("🐬", "Delfín", "Oxígeno del aire")],
            "En ambos la sangre lleva oxígeno a los tejidos",
        ),
        15: (
            [("💨", "Tráqueas", "Aire hacia los tejidos"), ("💧", "Hemolinfa", "Distribuye nutrientes")],
            "Dos rutas en la mariposa",
        ),
        17: (
            [("🫧", "Paramecio", "Vacuola contráctil"), ("🐟", "Pez de río", "Riñones y branquias")],
            "Regulación del agua interna a escalas distintas",
        ),
        21: (
            [("👂", "Cóclea", "Señales de sonido"), ("🌀", "Conductos", "Cambios de giro")],
            "Dos funciones distintas del oído interno",
        ),
        24: (
            [
                ("🌱", "Tropismo", "Crecimiento orientado"),
                ("🌸", "Nastia", "Apertura de la flor del caso"),
            ],
            "¿Importa la dirección de la luz en cada caso?",
        ),
        30: (
            [("🐢", "Taricaya", "Desarrollo en el huevo"), ("🐋", "Ballena", "Desarrollo con placenta")],
            "En ambos ejemplos la fecundación es interna",
        ),
    }
    secuencias = {
        5: ["🍃", "💨", "⚡"],
        23: ["🌡️", "🧠", "💧"],
        27: ["🌺", "🐝", "🌱"],
        28: ["botón", "inicio", "maduro"],
        29: ["🌿", "🌱", "🔄"],
        34: ["✋", "🐎", "🐋"],
        35: ["🥔", "🍽️", "🌱"],
        40: ["N₂", "🌱", "🍃"],
        41: ["💧", "🐟", "🐦"],
        42: ["30", "10", "40"],
    }
    if n in barras:
        _barras(p, *barras[n])
    elif n in comparaciones:
        _comparar(p, *comparaciones[n])
    elif n in secuencias:
        _tramos(p, partes, secuencias[n], n not in (34, 35, 42))
    else:
        _modelo(p, n)
    p.cap(esquema["title"] if n != 44 else "Puntos amarillos · Días en común")
    return p.out()
