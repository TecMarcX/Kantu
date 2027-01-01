"""Inglés oral de segundo de secundaria.

Apoyos visuales para reconocer acciones, contrastar información y orientarse.
Los horarios, planos de feria y calle, nombres de archivos y cupos son ficticios.
"""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar
from figures import SVG, ink as tinta, white as blanco, gray as gris, B as fondos, drawicon as icono

azul, verde, lila, rojo, pardo = "#245cac", "#08755d", "#6f49ad", "#b6412a", "#915215"
colores = [azul, verde, lila, rojo, pardo]


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g08ino.json"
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


def _numeros(p):
    for i, (numero, tono, contar, objeto, clave) in enumerate(
        [
            (13, "thir-TEEN", "one · three", "boxes", "📦"),
            (30, "THIR-ty", "three · zero", "rulers", "📏"),
        ]
    ):
        x = 194 + i * 331
        p.box(x - 152, 23, 304, 157, fondos[i], 12)
        _simbolo(p, x - 95, 69, clave, 58)
        p.text(x + 44, 79, tono, 33, colores[i], True, 181)
        p.text(x, 122, f"{numero} {objeto}", 26)
        p.text(x, 158, contar, 23, gris, False)
    _pie(p, "Mayúsculas = sílaba destacada al contrastar las cifras")


def _simultaneas(p):
    p.box(40, 35, 640, 150, fondos[2])
    p.text(350, 55, "4:00", 22, lila)
    p.box(75, 71, 396, 45, azul)
    p.box(222, 125, 404, 45, verde)
    p.line(351, 64, 351, 180, tinta, 3)
    p.text(205, 100, "She was explaining", 23, blanco, True, 234)
    p.text(490, 155, "They were taking notes", 22, blanco, True, 241)
    _pie(p, "Coinciden a las cuatro · duración sin precisar")


def _reloj(p, x, y, hora, minutos):
    from math import sin, cos, pi

    p.dot(x, y, 47, blanco, tinta, 3)
    for n in range(12):
        a = n * pi / 6
        p.dot(x + 39 * sin(a), y - 39 * cos(a), 2 if n % 3 else 3, gris)
    for cantidad, longitud, color, grosor in [
        ((hora + minutos / 60) / 12, 23, tinta, 6),
        (minutos / 60, 34, azul, 4),
    ]:
        a = cantidad * 2 * pi
        p.line(x, y, x + longitud * sin(a), y - longitud * cos(a), color, grosor)
    p.dot(x, y, 4.2, tinta)


def _horarios(p, n):
    datos = {
        17: [(10, 0, "Fin de la práctica"), (10, 30, "Encuentro"), (12, 0, "Salida de Pía")],
        19: [(10, 0, "Original"), (11, 0, "Hoy")],
    }[n]
    for i, (hora, minutos, etiqueta) in enumerate(datos):
        x = 141 + i * 219
        p.box(x - 96, 25, 192, 211, fondos[i])
        _reloj(p, x, 91, hora, minutos)
        p.text(x, 178, f"{hora}:{minutos:02d}", 27, colores[i])
        p.text(x, 214, etiqueta, 21, tinta, True, 175)
    if n == 19:
        p.box(491, 25, 192, 211, fondos[2])
        _simbolo(p, 587, 87, "🚆", 77)
        p.text(587, 175, "Platform", 23, lila)
        p.text(587, 216, "4", 31)


def _galeria(p):
    for i, leyenda in enumerate(["Sin filtro", "Montañas"]):
        y = 64 + 79 * i
        p.text(119, y + 8, leyenda, 23, colores[i], True, 151)
        for j in range(5):
            x = 248 + 96 * j
            oculto = i and j in (1, 3)
            p.box(
                x - 41,
                y - 36,
                82,
                72,
                blanco if oculto else fondos[i],
                10,
                gris if oculto else blanco,
                2,
            )
            if not oculto:
                _simbolo(p, x, y, "🏖️" if j in (1, 3) else "⛰️", 52)
            else:
                p.text(x, y + 5, "oculta", 17, gris)
    _pie(p, "Clear the filter · Las dos playas vuelven a verse")


def _repeticion(p):
    for i in range(2):
        y = 65 + 110 * i
        p.text(95, y + 8, ["On", "Off"][i], 27, colores[i])
        for j in range(3):
            x = 218 + 161 * j
            p.box(x - 54, y - 32, 108, 64, fondos[i])
            p.text(x, y + 10, str(j + 1), 29, colores[i])
            if j < 2:
                p.arrow(x + 61, y, x + 100, y, gris, 4)
        if i == 0:
            p.path("M600 65 H632 V121 H218 V110", "none", azul, 4)
            p.arrow(218, 120, 218, 103, azul, 4)
        else:
            p.line(601, y, 623, y, verde, 4)
            p.line(623, y - 20, 623, y + 20, verde, 5)
    p.text(375, 236, "Después del cuadro 3 · reiniciar o detenerse", 20)


def _asientos(p):
    for i, (cantidad, nombre) in enumerate([(8, "Group"), (7, "Seats")]):
        y = 64 + 82 * i
        p.text(111, y + 8, nombre, 25, colores[i], True, 122)
        for j in range(8):
            x = 217 + 62 * j
            p.box(x - 26, y - 28, 52, 56, fondos[i if j < cantidad else 3])
            if j < cantidad:
                _simbolo(p, x, y, "👤" if i == 0 else "🪑", 39)
            else:
                p.text(x, y + 8, "?", 29, rojo)
    _pie(p, "8 personas y 7 asientos · Falta un lugar")


def _feria(p):
    p.box(39, 22, 643, 217, "#eef6ee", 12)
    p.box(60, 38, 167, 76, blanco, 10, gris, 2)
    p.text(143, 85, "Otra mesa", 23)
    p.box(491, 38, 167, 76, azul, 10)
    p.text(574, 85, "Book stand", 23, blanco)
    _simbolo(p, 325, 73, "🌲", 70)
    p.arrow(359, 178, 359, 100, verde, 6)
    p.arrow(361, 91, 481, 91, verde, 6)
    p.text(410, 62, "Right", 22, verde)
    p.text(360, 216, "Entrance", 24)
    p.text(159, 156, "Big tree", 22, tinta)
    p.line(209, 144, 297, 101, gris, 2)
    p.text(537, 180, "Go straight", 21, azul)
    p.text(537, 207, "and turn right.", 21, azul)


def _calle(p):
    for i, s in enumerate(["Bank", "Gallery", "Post office"]):
        x = 141 + i * 219
        p.box(x - 95, 28, 190, 71, fondos[i])
        p.text(x, 72, s, 24, colores[i])
    p.box(34, 108, 652, 51, tinta, 4)
    p.arrow(66, 134, 276, 134, blanco, 4)
    p.box(265, 170, 190, 63, fondos[4])
    p.text(360, 211, "Cafe", 23, pardo)
    p.line(360, 104, 360, 165, blanco, 4)
    p.dot(360, 104, 6, verde)
    p.dot(360, 165, 6, pardo)
    p.text(505, 142, "Across from", 22, blanco)
    p.text(146, 204, "Avance hacia", 20)
    p.text(146, 228, "la derecha", 20)


def _cine(p):
    p.text(372, 49, "40 minutos disponibles", 24, tinta)
    for i, (titulo, duracion) in enumerate([("Aventura", 30), ("Comedia", 35)]):
        y = 87 + 65 * i
        x = 167
        p.text(94, y + 7, titulo, 21, tinta)
        p.box(x, y - 24, 12 * duracion, 48, azul, 2)
        p.text(x + 6 * duracion, y + 9, f"{duracion} min", 23, blanco)
        p.box(x + 12 * duracion, y - 24, 12 * (40 - duracion), 48, verde if i == 0 else rojo, 2)
        p.text(x + 6 * (40 + duracion), y + 8, str(40 - duracion), 23, blanco)
    _pie(p, "Proyección en azul · Al final, minutos para conversar")


def oralin8(clave):
    n = int(clave)
    ficha = _fichas()[n]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    propios = {
        2: _numeros,
        8: _simultaneas,
        21: _galeria,
        25: _repeticion,
        30: _asientos,
        31: _feria,
        32: _calle,
        39: _cine,
    }
    if n in propios:
        propios[n](p)
    elif n in (17, 19):
        _horarios(p, n)
    elif n in (5, 12, 20, 40, 41):
        _bifurcar(p, partes, simbolos)
    elif n in (1, 3, 7, 10, 14, 18, 24, 27, 29, 33, 34, 35, 37, 43, 44):
        _ficha(p, partes, simbolos)
    elif n in (4, 11, 15, 16, 22, 23, 36, 42, 45):
        _globos(p, partes, simbolos)
    else:
        _tramos(p, partes, simbolos, n not in (28,))
    p.cap(ficha["diagram"]["title"])
    return p.out()
