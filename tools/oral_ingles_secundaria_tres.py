"""Apoyos de escucha para Inglés de tercero de secundaria.

Los gráficos representan diálogos de práctica. Los tiempos, roles y cantidades
son ficticios salvo cuando las fichas remiten a referencias documentales.
"""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g09ino.json"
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


def _ficha(p, partes, simbolos):
    for i, parte in enumerate(partes):
        y = 59 + i * 74
        p.box(41, y - 31, 638, 62, fondos[i], 14)
        _simbolo(p, 81, y, simbolos[i], 44)
        p.text(123, y + 8, parte["label"], 24, colores[i], True, 216, "start")
        p.line(353, y - 19, 353, y + 19, blanco, 4)
        p.text(374, y + 8, parte["detail"], 23, tinta, True, 283, "start")


def _globos(p, partes, simbolos):
    for i, parte in enumerate(partes):
        x = 58 if i == 1 else 149
        y = 25 + i * 75
        p.box(x, y, 515, 61, fondos[i], 18)
        if i == 1:
            p.path(f"M{x+502} {y+14} l32 21 -32 11Z", fondos[i])
            _simbolo(p, 635, y + 30, simbolos[i], 51)
        else:
            p.path(f"M{x+10} {y+14} l-33 21 33 11Z", fondos[i])
            _simbolo(p, 83, y + 30, simbolos[i], 51)
        p.text(x + 117, y + 38, parte["label"], 22, colores[i], True, 208)
        p.line(x + 232, y + 14, x + 232, y + 47, blanco, 3)
        p.text(x + 373, y + 38, parte["detail"], 21, tinta, True, 257)


def _bifurcar(p, partes, simbolos):
    for i, parte in enumerate(partes[:2]):
        x = 196 + i * 328
        p.box(x - 155, 26, 310, 125, fondos[i], 15)
        _simbolo(p, x - 105, 88, simbolos[i], 64)
        p.lines(x + 37, 61, parte["label"], 208, 54, 24, colores[i], True, 2)
        p.lines(x + 37, 110, parte["detail"], 208, 48, 20, tinta, False, 2)
        p.path(f"M{x} 151 V163 H360 V181", "none", gris, 4)
    p.box(65, 177, 590, 61, tinta, 15)
    _simbolo(p, 110, 207, simbolos[-1], 39)
    p.text(389, 216, partes[-1]["label"] + " · " + partes[-1]["detail"], 24, blanco, True, 494)


def _visitas(p):
    for x, dibujo, titulo in [(119, "🪑", "Our table"), (600, "🏛️", "Main hall")]:
        p.box(x - 76, 23, 152, 152, fondos[1], 15)
        _simbolo(p, x, 81, dibujo, 78)
        p.text(x, 154, titulo, 23, tinta, True, 140)
    p.text(360, 53, "She's gone there", 23, azul, True, 290)
    p.arrow(209, 69, 510, 69, azul, 5)
    p.text(360, 114, "I've been there twice", 22, lila, True, 290)
    p.arrow(209, 130, 510, 130, lila, 4)
    p.arrow(510, 155, 209, 155, lila, 4)
    _pie(p, "La guía está en el salón · Julián ya regresó a la mesa")


def _residencia(p):
    p.text(360, 49, "For three years · Tres años de residencia", 23, tinta, True, 602)
    for i in range(3):
        x = 53 + 206 * i
        p.box(x, 67, 201, 76, fondos[0 if not i else 1], 13)
        _simbolo(p, x + 39, 105, "🚶" if i else "🚌", 52)
        p.text(x + 125, 100, "Año " + str(i + 1), 23, verde if i else azul, True, 106)
        p.text(x + 125, 126, "A pie" if i else "En bus", 19, tinta, False, 106)
    p.dot(259, 166, 7, verde)
    p.arrow(259, 166, 658, 166, verde)
    _pie(p, "Since the start of my second year · A pie desde el año 2")


def _torneos(p):
    for i, (titulo, cantidad, valor) in enumerate(
        [
            ("Tournaments", 4, "Participó"),
            ("Finals", 2, "Llegó a la final"),
            ("Wins", 1, "Ganó una final"),
        ]
    ):
        y = 60 + i * 72
        p.box(36, y - 30, 648, 60, fondos[i], 12)
        p.text(60, y + 8, titulo, 23, colores[i], True, 169, "start")
        for j in range(cantidad):
            p.dot(268 + j * 46, y, 17, colores[i])
            p.text(268 + j * 46, y + 7, j + 1, 20, blanco)
        p.text(557, y + 7, valor, 21, tinta, True, 208)


def _fechas(p, n):
    actos = {
        16: [
            ("15 de julio", "July fifteenth", "Firma del acta", "📝"),
            ("28 de julio", "July twenty-eighth", "Proclamación", "📣"),
            "Lima, 1821 · Dos hechos en fechas distintas",
        ],
        17: [
            ("1821", "Eighteen twenty-one", "Ceremonia pública", "🏛️"),
            ("1904", "Nineteen oh four", "Cuadro de Lepiani", "🖼️"),
            "La escena corresponde a un hecho de 83 años antes",
        ],
        18: [
            ("1790", "Announcement", "Prospecto", "📜"),
            ("Enero de 1791", "First issue", "Primer número", "📰"),
            "Twice a week · Dos veces por semana",
        ],
    }
    *pares, pie = actos[n]
    for i, (fecha, frase, accion, simbolo) in enumerate(pares):
        x = 185 + 350 * i
        p.box(x - 144, 25, 288, 151, fondos[i], 16)
        p.text(x, 61, fecha, 29, colores[i], True, 255)
        p.text(x, 99, frase, 23, tinta, True, 262)
        _simbolo(p, x - 108, 139, simbolo, 37)
        p.text(x + 22, 146, accion, 20, tinta, False, 211)
    p.arrow(337, 98, 383, 98, gris, 5)
    _pie(p, pie)


def _directo(p):
    p.line(128, 132, 591, 132, azul, 9)
    for i, (lugar, dib) in enumerate([("Terminal", "🚌"), ("Market", "🏪"), ("Museum", "🏛️")]):
        x = 128 + 232 * i
        _simbolo(p, x, 70, dib, 75)
        p.dot(x, 132, 13, blanco, azul, 6)
        p.text(x, 174, lugar, 22, tinta, True, 200)
    _pie(p, "Una parada en el mercado · El mismo bus hasta el museo")


def _horario(p):
    p.line(100, 110, 620, 110, gris, 5)
    for minuto, etiqueta, color, arriba in [
        (0, "Salida", azul, True),
        (35, "Cierre", rojo, False),
        (40, "Llegada", azul, True),
        (45, "Inicio", verde, False),
    ]:
        x = 100 + minuto * 11.55
        p.dot(x, 110, 9, color)
        p.text(x, 60 if arriba else 148, etiqueta, 22, color, True, 110)
        p.text(
            x, 88 if arriba else 175, "10:00" if minuto == 45 else f"9:{minuto+15}", 20, tinta, True, 110
        )
    _pie(p, "El tren llega 5 minutos después del cierre")


def _peso(p):
    _simbolo(p, 107, 93, "🧳", 95)
    p.text(415, 56, "Límite de cabina del ejemplo · 8 kg", 23, tinta, True, 487)
    for i in range(9):
        x = 195 + 54 * i
        p.box(x, 81, 48, 53, verde if i < 8 else rojo, 8)
        p.text(x + 24, 116, i + 1, 25, blanco)
    p.text(411, 169, "1 recuadro = 1 kg", 20, tinta, True, 480)
    _pie(p, "Cabe en el cajón y excede el peso máximo en 1 kg")


def _posta(p):
    for i, parte in enumerate(["Primer tramo", "Segundo tramo"]):
        x = 191 + 338 * i
        p.box(x - 150, 26, 300, 149, fondos[i], 14)
        p.text(x, 61, parte, 24, colores[i], True, 275)
        p.text(x, 100, "Azul toma ventaja" if not i else "Corren igual de rápido", 21, tinta, True, 275)
        p.text(x, 149, "Azul por delante · 2 s", 22, azul, True, 266)
    p.arrow(347, 106, 374, 106, gris, 4)
    _pie(p, "As fast as · Igual rapidez en el segundo tramo")


def _natacion(p):
    for i, (valor, titulo) in enumerate([(55, "School record"), (57, "Winner"), (58, "Personal best")]):
        x = 138 + 222 * i
        p.box(x - 98, 26, 196, 151, fondos[i], 17)
        p.text(x, 66, titulo, 23, colores[i], True, 176)
        p.text(x, 125, str(valor) + " s", 44, tinta, True, 169)
        p.text(x, 160, ["Récord", "Ganador", "Óscar"][i], 21, colores[i], True, 166)
    _pie(p, "A igual distancia, el menor tiempo indica mayor rapidez")


def _goles(p):
    for i, (nombre, color, gol, veces) in enumerate([("Reds", rojo, 6, 1), ("Blues", azul, 3, 3)]):
        y = 86 + 65 * i
        p.box(39, y - 27, 642, 54, fondos[3 if not i else 0], 10)
        p.text(104, y + 8, nombre, 23, color, True, 102)
        for j in range(gol):
            p.dot(220 + 37 * j, y, 12, color)
        for j in range(veces):
            p.box(508 + 48 * j, y - 13, 26, 26, color, 4)
    p.text(316, 46, "Goles en total", 21, tinta, True, 244)
    p.text(569, 46, "Partidos con gol", 21, tinta, True, 210)
    _pie(p, "Cada círculo representa 1 gol · Cada cuadrado, 1 partido")


def _barras(p, n):
    filas = [("Before", 30, 1), ("Now", 10, 1)] if n == 29 else [("Football", 60, 2), ("Drawing", 30, 5)]
    unidad = 12 if n == 29 else 2.4
    for i, (nombre, periodo, veces) in enumerate(filas):
        y = 66 + 78 * i
        p.text(111, y + 8, nombre, 23, colores[i], True, 128)
        for j in range(veces):
            tamano = periodo * unidad
            x = 198 + tamano * j
            p.box(x, y - 26, tamano - 2, 52, colores[i], 8)
            p.text(x + tamano / 2 - 1, y + 8, periodo, 23, blanco)
        p.text(619, y + 8, str(periodo * veces) + " min", 22, tinta, True, 114)
    _pie(
        p,
        (
            "Trayecto de ida · Ahora tarda 20 minutos menos"
            if n == 29
            else "Minutos semanales · Cada bloque es una sesión"
        ),
    )


def _grabacion(p):
    for i, (dia, dato) in enumerate(
        [("Wednesday", "Grabación"), ("Thursday", "Apertura"), ("Friday", "Emisión")]
    ):
        x = 140 + 220 * i
        p.box(x - 98, 31, 196, 105, fondos[i], 16)
        p.text(x, 70, dia, 24, colores[i], True, 175)
        p.text(x, 111, dato, 21, tinta, True, 171)
    p.arrow(141, 160, 344, 160, azul, 4)
    p.arrow(579, 160, 376, 160, lila, 4)
    _pie(p, "«Tomorrow» el miércoles · «Yesterday» el viernes")


def _libros(p):
    p.text(360, 53, "Thirty copies · Pedido de 30 ejemplares", 23, tinta, True, 610)
    for i in range(30):
        color = verde if i < 13 else (azul if i < 23 else pardo)
        p.box(46 + 21 * i, 78, 18, 53, color, 3)
    for x, texto, color, ancho in [
        (178, "13 recibidos", verde, 239),
        (425, "10 ofrecidos", azul, 192),
        (603, "7 en duda", pardo, 139),
    ]:
        p.text(x, 166, texto, 22, color, True, ancho)
    _pie(p, "Faltan 17 · Si llegan 10, quedarán 7 pendientes")


def _numeros(p):
    for i, (numero, letras, accion) in enumerate(
        [(15, "Fifteen", "Cifra inicial"), (50, "Fifty", "Cifra confirmada")]
    ):
        x = 192 + 336 * i
        p.box(x - 143, 25, 286, 150, fondos[i], 15)
        p.text(x, 75, numero, 44, colores[i])
        p.text(x, 115, letras, 26, tinta)
        p.text(x, 153, accion, 21, colores[i], True, 261)
    p.arrow(342, 104, 376, 104, gris, 4)
    _pie(p, "El número se confirmó · Falta comprobar el día")


def _mate(p):
    claro, medio, oscuro = "#ffdea1", "#da9733", "#6d3b13"
    p.path("M75 69 Q50 182 178 187 Q306 182 281 69 Z", medio, oscuro, 3)
    p.oval(178, 69, 103, 29, claro)
    p.oval(178, 69, 87, 21, oscuro)
    p.oval(178, 75, 77, 14, medio)
    for altura in (99, 108, 140):
        p.path(f"M80 {altura} Q178 {altura+36} 276 {altura}", "none", oscuro, 3)
    for i in range(5):
        x = 115 + 31.5 * i
        y = 131 - (i - 2) ** 2 * 2
        p.dot(x, y, 4, oscuro)
        p.path(f"M{x-9} {y+6} h18 M{x} {y+6} v8 m-6 6 l6 -6 6 6", "none", oscuro, 3)
    for i, (termino, particular, objetivo) in enumerate(
        [
            ("Dried gourd", "Fruto seco", (271, 62)),
            ("Curved surface", "Superficie curva", (280, 109)),
            ("Carved figures", "Figuras grabadas", (219, 143)),
        ]
    ):
        x, y = objetivo
        altura = 47 + 55 * i
        p.path(f"M{x} {y} L315 {altura} H361", "none", pardo, 2.5)
        p.dot(x, y, 4, pardo)
        p.text(379, altura - 1, termino, 22, pardo, True, 282, "start")
        p.text(379, altura + 22, particular, 20, tinta, False, 282, "start")
    _pie(p, "Esquema del soporte · Observa el detalle real en la lámina")


def _sala(p):
    p.box(100, 26, 520, 49, tinta, 13)
    p.text(360, 59, "Screen · Subtítulos en pantalla", 24, blanco, True, 487)
    for i in range(3):
        y = 94 + 37 * i
        for j in range(7):
            x = 212 + 53 * j
            elegido = i == 0 and 2 <= j <= 4
            p.box(x - 19, y - 8, 38, 22, verde if elegido else fondos[0], 6)
            p.line(x - 20, y + 13, x + 20, y + 13, verde if elegido else azul, 3)
            if elegido:
                p.text(x, y + 8, j - 1, 17, blanco)
    p.text(103, 99, "Front row", 21, verde, True, 130)
    p.arrow(105, 119, 184, 105, verde, 3)
    _pie(p, "Three seats together · Tres lugares contiguos al frente")


def oralin9(clave):
    n = int(clave)
    ficha = _fichas()[n]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    propios = {
        8: _visitas,
        9: _residencia,
        12: _torneos,
        19: _directo,
        20: _horario,
        22: _peso,
        25: _posta,
        26: _natacion,
        28: _goles,
        34: _grabacion,
        35: _mate,
        38: _libros,
        41: _sala,
        45: _numeros,
    }
    if n in propios:
        propios[n](p)
    elif n in (16, 17, 18):
        _fechas(p, n)
    elif n in (29, 30):
        _barras(p, n)
    elif n in (4, 5, 21, 31, 36, 37, 43, 44):
        _bifurcar(p, partes, simbolos)
    elif n in (1, 3, 6, 10, 14, 23, 27, 32, 40, 46):
        _ficha(p, partes, simbolos)
    elif n in (2, 7, 11, 24, 41, 48):
        _globos(p, partes, simbolos)
    else:
        _tramos(p, partes, simbolos, True)
    p.cap(ficha["diagram"]["title"])
    return p.out()
