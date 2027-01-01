"""Apoyos de escucha para Inglés de cuarto de secundaria.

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
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g10ino.json"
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


def _semana(p, n):
    dias_cortos = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    if n == 1:
        for i, dia in enumerate(dias_cortos):
            x = 84 + 92 * i
            p.box(x - 40, 38, 80, 120, fondos[3] if i == 6 else fondos[1], 10)
            p.text(x, 75, dia, 21, tinta, True, 69)
            p.text(x, 123, "No" if i == 6 else "Yes", 25, rojo if i == 6 else verde, True, 66)
        _pie(p, "Return box · Devolución por la mañana, salvo el domingo")
        return
    filas = [("Usually", [0, 3]), ("This week", range(7))]
    nota = "Lecturas del medidor · Dos veces por semana o a diario"
    for i, dia in enumerate(dias_cortos):
        p.text(228 + 68 * i, 54, dia, 20, tinta, True, 59)
    for fila, (rotulo, dias) in enumerate(filas):
        y = 86 + 59 * fila
        indice = fila
        p.text(180, y + 8, rotulo, 20, colores[indice], True, 141, "end")
        for i in range(7):
            x = 228 + 68 * i
            p.box(x - 29, y - 21, 58, 42, colores[indice] if i in dias else "#edf1f6", 8)
            etiqueta = "Yes"
            p.text(x, y + 7, etiqueta if i in dias else "—", 18, blanco if i in dias else gris, True, 49)
    _pie(p, nota)


def _grupos(p, n):
    datos, nota = {
        3: (
            [("At the loom", 3), ("Only watching", 2)],
            "Five altogether · De cinco personas, tres piden turno.",
        ),
        15: (
            [("One for three", 3), ("No copy yet", 2)],
            "Five people, one copy · Faltan cuatro programas.",
        ),
        52: (
            [("Afternoon", 12), ("Morning", 0)],
            "Respuestas recogidas por turno · Falta consultar la mañana.",
        ),
    }[n]
    paso = 411 / max(cantidad for _, cantidad in datos)
    for i, (etiqueta, cantidad) in enumerate(datos):
        y = 64 + 77 * i
        p.text(196, y + 6, etiqueta, 21, colores[i], True, 165, "end")
        for j in range(cantidad):
            x = 215 + (j + 0.5) * paso
            p.dot(x, y - 13, 8, colores[i])
            p.box(x - 12, y, 24, 21, colores[i], 6)
        if cantidad == 0:
            p.line(234, y, 599, y, gris, 2)
        p.text(660, y + 8, cantidad, 24, colores[i], True, 46)
    _pie(p, nota)


def _franjas(p, n):
    datos, nota = {
        9: (
            [("Last term", 2, 0, "Todo el periodo"), ("This term", 2, 0, "Hasta hoy")],
            "Two plays each · Dos obras por periodo hasta el momento.",
        ),
        11: (
            [("Before", "Vote", "During the meeting"), ("Now", "Vote", "Before the meeting")],
            "El voto se mantiene · Cambia cuándo se decide.",
        ),
        40: (
            [("Original", 7, 3, "7 + 3"), ("New plan", 5, 5, "5 + 5")],
            "Ten minutes · Introducción en azul y preguntas en verde.",
        ),
    }[n]
    for i, (etiqueta, *resto) in enumerate(datos):
        y = 64 + 77 * i
        p.text(180, y + 7, etiqueta, 23, tinta, True, 141, "end")
        if n == 11:
            p.box(203, y - 25, 470, 50, fondos[i], 10)
            p.text(438, y + 8, " · ".join(resto), 22, colores[i], True, 451)
            continue
        a, b, dato = resto
        if n == 9:
            for j in range(a):
                _simbolo(p, 245 + j * 84, y, "🎭", 61)
        else:
            for j in range(a + b):
                p.box(205 + 37 * j, y - 21, 33, 42, colores[int(j >= a)], 3)
                p.text(222 + 37 * j, y + 6, j + 1, 17, blanco, True, 28)
        if n == 9:
            p.text(521, y + 9, dato, 23, colores[i], True, 272)
        else:
            p.text(626, y + 9, dato, 22, tinta, True, 98)
    _pie(p, nota)


def _relojes(p, n):
    momentos, nota = {
        37: (
            [(10, 0, "Demonstration"), (10, 30, "Workshop")],
            "Para asistir a ambas hay que salir antes de las preguntas.",
        ),
        43: (
            [(11, 0, "In use"), (11, 15, "Film ends"), (11, 20, "Pick up")],
            "Five more minutes · Añade el tiempo de guardar el equipo.",
        ),
        44: (
            [(11, 0, "On the lake"), (12, 0, "Noon")],
            "Not until noon · El desembarque no será antes del mediodía.",
        ),
    }[n]
    from math import sin as seno, cos as coseno, pi

    for i, (h, m, nombre) in enumerate(momentos):
        x = 360 + (i - (len(momentos) - 1) / 2) * (325 if n != 43 else 214)
        y = 80
        p.dot(x, y, 54, colores[i])
        p.dot(x, y, 50, blanco)
        for t in range(12):
            a = pi * t / 6
            p.dot(x + 43 * seno(a), y - 43 * coseno(a), 2.4, tinta)
        for a, l, g, c in [(pi * (h + m / 60) / 6, 25, 7, tinta), (pi * m / 30, 36, 4, colores[i])]:
            p.line(x, y, x + l * seno(a), y - l * coseno(a), c, g)
        p.dot(x, y, 5, colores[i])
        p.text(x, 167, f"{h}:{m:02d} · " + nombre, 21, colores[i], True, 204 if n == 43 else 274)
    _pie(p, nota)


def _paquetes(p):
    for x, ancho, nombre, prenda, detalle in [
        (185, 112, "Smaller parcel", "🧣", "Cotton scarves"),
        (527, 192, "Larger parcel", "🛏️", "Blankets"),
    ]:
        p.text(x, 49, nombre, 23, tinta)
        p.box(x - ancho / 2, 61, ancho, 76, "#edd1a2", 7)
        p.box(x - 9, 61, 18, 76, "#b78043", 3)
        p.box(x - 41, 78, 82, 43, blanco, 4)
        _simbolo(p, x, 99, prenda, 36)
        p.text(x, 171, detalle, 22, azul)
    _pie(p, "Dos paquetes distintos · El menor lleva las chalinas.")


def _aviso(p):
    for i, (nombre, rotulo) in enumerate([("Color alone", "Name"), ("Color and text", "Name")]):
        x = 47 + 314 * i
        p.box(x, 25, 300, 151, fondos[i], 10)
        p.text(x + 150, 55, nombre, 22, colores[i])
        p.text(x + 23, 87, rotulo, 19, tinta, True, 248, "start")
        p.box(x + 21, 95, 258, 39, rojo, 5)
        p.box(x + 24, 98, 252, 33, blanco, 4)
        if i:
            p.text(x + 150, 161, "Enter a name", 19, rojo, True, 236)
    _pie(p, "El mensaje escrito también se entiende sin distinguir el rojo.")


def _plano(p, n):
    if n == 28:
        p.box(54, 31, 612, 136, fondos[0], 10)
        p.box(79, 51, 169, 86, azul, 10)
        p.text(164, 103, "Info desk", 22, blanco, True, 152)
        p.arrow(372, 169, 372, 44, verde, 6)
        p.text(523, 104, "Clear walkway", 22, verde, True, 226)
        _pie(p, "To one side · La fila del módulo queda fuera del ingreso.")
        return
    if n == 45:
        p.text(360, 44, "Aisle · Pasillo central", 22, verde, True, 457)
    if n == 38:
        p.box(62, 25, 594, 20, azul, 4)
        p.text(360, 40, "Window", 16, blanco)
    elif n == 53:
        p.box(62, 25, 594, 26, tinta, 5)
        p.text(360, 44, "Stage", 18, blanco)
    for i in range(2):
        for j in range(4):
            x = 72 + 121 * j + (92 if j >= 2 else 0)
            y = 57 + 65 * i
            reservado = (n == 38 and i == 0) or (n == 53 and i == 0 and j in (0, 3))
            p.box(x, y, 106, 53, fondos[1 if reservado else 0], 7)
            if n == 53 and reservado:
                _simbolo(p, x + 53, y + 27, "♿", 39)
            else:
                p.text(
                    x + 53,
                    y + 34,
                    "Reserved" if reservado else "Table" if n == 38 else "Chair",
                    19,
                    verde if reservado else azul,
                    True,
                    96,
                )
    if n == 53:
        p.arrow(661, 62, 661, 170, verde, 4)
    else:
        p.arrow(352, 172, 352, 62, verde, 4)
    _pie(
        p,
        {
            38: "By the window · Mesas de ejemplo junto a la ventana",
            45: "Check the path · Comprobar el paso entre filas antes de abrir",
            53: "Esquema de aula · Mantener libres los espacios reservados",
        }[n],
    )


def _etiquetas(p, n):
    datos, nota = {
        22: (
            [("Title", "Scale", "Final version"), ("Title", "?", "This copy")],
            "La versión final exige la escala junto al título.",
        ),
        32: (
            [("Fabric", "Woven", "First town"), ("Bags", "Sewn", "Second town")],
            "Two places · Un lugar para tejer y otro para coser",
        ),
        33: (
            [("Number", "08", "Número ficticio"), ("Title", "The Lake", "Título ficticio")],
            "El canje solo muestra el número y el título en la tarjeta.",
        ),
        54: (
            [("Spoken", "Today", "Instrucción oral"), ("Printed", "Tomorrow", "Texto impreso")],
            "Calendario propuesto · Falta la confirmación de los equipos.",
        ),
    }[n]
    for j, (campo, valor, rotulo) in enumerate(datos):
        x = 45 + j * 325
        p.box(x, 26, 303, 145, fondos[j], 11)
        p.text(x + 151, 56, rotulo, 21, colores[j], True, 272)
        p.box(x + 12, 78, 279, 72, blanco, 9)
        if n == 22:
            p.text(x + 74, 122, campo, 23, tinta, True, 100)
            p.line(x + 145, 90, x + 145, 139, gris, 2)
            p.text(x + 214, 122, valor, 25, colores[j], True, 103)
        else:
            p.text(x + 151, 106, campo, 21, tinta, True, 259)
            p.text(x + 151, 138, valor, 24, colores[j], True, 259)
    _pie(p, nota)


def _volumen(p):
    p.box(78, 26, 563, 153, tinta, 13)
    p.box(88, 36, 543, 133, fondos[0], 7)
    p.box(213, 61, 294, 61, blanco, 7)
    _simbolo(p, 259, 91, "🔊", 45)
    p.text(397, 100, "Every word", 24, azul, True, 169)
    p.box(124, 141, 474, 13, blanco, 6)
    p.box(124, 141, 177, 13, verde, 6)
    p.dot(301, 147, 11, verde)
    _pie(p, "Turn it down · Bajar el volumen no es apagar el sonido.")


def _indicador(p):
    for i, (etiqueta, dato) in enumerate(
        [("Lack of interest", 50.5), ("Lack of time", 24.6), ("Lack of money", 9)]
    ):
        y = 48 + 54 * i
        p.text(203, y + 6, etiqueta, 21, tinta, True, 171, "end")
        p.box(231, y - 12, dato * 5.6, 24, colores[i], 2)
        p.text(
            244 + dato * 5.6,
            y + 7,
            ("%.1f" % dato).replace(".", ",") + " %",
            20,
            colores[i],
            True,
            88,
            "start",
        )
    p.line(511, 25, 511, 182, gris, 2)
    p.text(597, 164, "50 %", 19, gris, True, 92)
    p.arrow(555, 159, 513, 159, gris, 3)
    _pie(p, "Perú, 2024 · Tres motivos entre quienes no asistieron al teatro")


def oralin10(clave):
    n = int(clave)
    ficha = _fichas()[n]
    partes = ficha["diagram"]["items"]
    simbolos = ficha["iconos"]
    p = SVG((n - 1) % 5)
    p.box(17, 12, 686, 239, blanco, 18)
    if n in (1, 2):
        _semana(p, n)
    elif n in (3, 15, 52):
        _grupos(p, n)
    elif n in (9, 11, 40):
        _franjas(p, n)
    elif n in (37, 43, 44):
        _relojes(p, n)
    elif n in (22, 32, 33, 54):
        _etiquetas(p, n)
    elif n in (28, 38, 45, 53):
        _plano(p, n)
    elif n == 13:
        _volumen(p)
    elif n == 21:
        _paquetes(p)
    elif n == 26:
        _aviso(p)
    elif n == 49:
        _indicador(p)
    elif n in (4, 6, 10, 18, 25, 27, 30, 35, 47, 51):
        _bifurcar(p, partes, simbolos)
    elif n in (5, 14, 19, 20, 23, 24, 29, 31, 46, 50):
        _ficha(p, partes, simbolos)
    elif n in (8, 16, 39, 41, 42, 48):
        _globos(p, partes, simbolos)
    else:
        _tramos(p, partes, simbolos, True)
    p.cap(ficha["diagram"]["title"])
    return p.out()
