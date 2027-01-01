"""Apoyos para la lectura comparada de cuarto de secundaria."""

import json
from pathlib import Path as Ruta
from functools import lru_cache as recordar

from figures import (
    SVG,
    ink as tinta,
    blue as azul,
    mint as verde,
    gold as oro,
    white as blanco,
    violet as violeta,
    gray as gris,
)


@recordar(1)
def _fichas():
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g10col.json"
    return {int(ficha["id"][-2:]): ficha for ficha in json.loads(ruta.read_text(encoding="utf-8"))}


colores = (azul, verde, violeta)
claros = ("#eaf2ff", "#e1f6ed", "#f1eaff")
pardo = "#92511b"


def _recuadro(lienzo, rotulo, explicacion):
    lienzo.box(31, 178, 658, 62, tinta, 14)
    lienzo.lines(159, 209, rotulo, 230, 55, 22, oro, True, 2)
    lienzo.line(284, 191, 284, 227, "#718a9b", 2)
    lienzo.lines(484, 209, explicacion, 380, 56, 22, blanco, True, 2)


def _doble(lienzo, partes, numero):
    # Las dos páginas muestran evidencias distintas antes de formular un vínculo.
    for i, parte in enumerate(partes[:2]):
        centro = 198 + 324 * i
        x = centro - 157
        lienzo.box(x, 31, 314, 130, colores[i], 10)
        lienzo.box(x + 5, 22, 304, 130, claros[i], 8)
        lienzo.box(x + 25, 43, 22, 8, colores[i], 3)
        lienzo.text(centro + 12, 55, parte["label"], 21, colores[i], True, 231)
        lienzo.line(x + 25, 68, x + 289, 68, colores[i], 1.7)
        lienzo.lines(centro, 108, parte["detail"], 273, 76, 23, tinta, True, 3)
    lienzo.line(360, 46, 360, 146, "#b4c7d9", 3)
    if numero in (1, 3, 5, 8, 9, 11, 12, 23, 24, 25, 26, 39, 41, 43, 48) or numero > 48:
        for centro in (198, 522):
            lienzo.line(centro, 160, centro, 177, gris, 3)
    _recuadro(lienzo, partes[2]["label"], partes[2]["detail"])


def _hojas(lienzo, partes, referencia):
    lienzo.box(34, 24, 652, 43, tinta, 10)
    lienzo.text(360, 53, referencia, 22, blanco, True, 622)
    for i, parte in enumerate(partes):
        x = 35 + i * 220
        lienzo.box(x, 80, 210, 157, claros[i], 10)
        lienzo.path(f"M{x+17} 77 h21 v27 l-10.5 -7 l-10.5 7 Z", colores[i])
        lienzo.lines(x + 111, 122, parte["label"], 187, 46, 20, colores[i], True, 2)
        lienzo.line(x + 39, 149, x + 171, 149, colores[i], 1.5)
        lienzo.lines(x + 105, 192, parte["detail"], 189, 78, 21, tinta, True, 3)


def _sucesion(d, partes):
    for i, p in enumerate(partes):
        x = 136 + i * 224
        if i < 2:
            d.arrow(x + 36, 54, x + 188, 54, gris, 3)
        d.dot(x, 54, 26, colores[i])
        d.text(x, 62, i + 1, 24, blanco)
        d.box(x - 101, 91, 202, 143, claros[i], 12)
        d.lines(x, 120, p["label"], 185, 47, 19, colores[i], True, 2)
        d.line(x - 79, 149, x + 79, 149, colores[i], 2)
        d.lines(x, 191, p["detail"], 178, 78, 21, tinta, True, 3)


def _ficha(d, partes):
    for i, p in enumerate(partes):
        y = 28 + i * 73
        d.box(38, y, 644, 59, claros[i], 9)
        d.box(38, y, 12, 59, colores[i], 4)
        d.text(179, y + 37, p["label"], 23, colores[i], True, 225)
        d.line(308, y + 12, 308, y + 47, colores[i], 2)
        d.text(495, y + 37, p["detail"], 23, tinta, True, 338)


def _evidencia(d, numero, ficha):
    filas = ficha["table"]["rows"]
    if numero == 10:
        d.text(360, 43, "Salidas tardías de 40 programadas cada día", 21, tinta)
        d.line(57, 177, 666, 177, gris, 2)
        for i, (dia, cuenta, accion) in enumerate(filas):
            x = 114 + i * 123
            color = azul if i == 0 else verde if i == 1 else violeta
            altura = int(cuenta) * 8
            d.box(x - 31, 177 - altura, 62, altura, color, 3)
            d.text(x, 167 - altura, cuenta, 20, color)
            d.text(x, 202, dia, 18, tinta)
            d.text(x, 228, "Campaña" if i > 2 else accion, 17, color, True, 116)
    elif numero == 15:
        d.text(360, 38, "Pobreza monetaria en el Perú · INEI", 22, tinta)
        for i, (anio, valor) in enumerate(filas):
            y = 67 + i * 43
            d.text(100, y + 21, anio, 21, tinta)
            d.box(164, y, 391, 29, claros[0], 3)
            d.box(164, y, 391 * _numero(valor) / 35, 29, azul if i == 0 else verde, 3)
            d.text(621, y + 22, valor, 21, tinta)
        d.text(164, 59, "0 %", 16, gris)
        d.text(555, 59, "35 %", 16, gris)
    elif numero == 21:
        d.text(358, 45, "Puntos del mapa literario de Vallejo", 21, tinta)
        for i, (punto, lugar, fecha) in enumerate(filas):
            y = 80 + i * 44
            d.box(46, y - 19, 628, 38, claros[i % 3], 8)
            d.dot(77, y, 17, colores[i % 3])
            d.text(77, y + 6, punto, 18, blanco)
            d.text(305, y + 7, lugar, 19, tinta, True, 374)
            d.text(578, y + 7, fecha, 19, colores[i % 3])
    elif numero == 35:
        d.text(360, 42, "Trilce II · Una diferencia en el último cierre", 21, tinta)
        for i, (termino, *_) in enumerate(filas):
            y = 78 + i * 44
            d.box(33, y - 20, 213, 39, claros[0], 6)
            d.text(139, y + 6, f"{termino} {termino}", 19, azul)
            d.arrow(261, y, 286, y, gris, 3)
            for j in range(4):
                distinto = i == 3 and j == 3
                d.box(301 + j * 97, y - 20, 92, 39, violeta if distinto else claros[2], 5)
                d.text(
                    347 + j * 97,
                    y + 6,
                    "nombrE" if distinto else termino.lower(),
                    18,
                    blanco if distinto else violeta,
                )
    elif numero in (13, 14):
        d.text(
            360,
            47,
            (
                "Uso de internet · INEI, 2024"
                if numero == 13
                else "Usos entre empresas conectadas · INEI, 2024"
            ),
            22,
            tinta,
        )
        for i, fila in enumerate(filas):
            y = 76 + i * 51
            nombre = (
                ("Empresas", "Personal en su labor")[i]
                if numero == 13
                else ("Correo", "Información", "Operaciones bancarias")[i]
            )
            d.text(242, y + 22, nombre, 19, tinta, True, 207, "end")
            d.box(258, y, 320, 30, claros[i], 4)
            d.box(258, y, 3.2 * _numero(fila[-1]), 30, colores[i], 4)
            d.text(634, y + 23, fila[-1], 20, colores[i])
        d.text(
            360,
            229,
            (
                "Los sujetos y las condiciones son distintos"
                if numero == 13
                else "Cada porcentaje usa la misma base de empresas"
            ),
            18,
            gris,
        )
    elif numero in (16, 18):
        d.text(
            360,
            40,
            (
                "Tasas netas en secundaria · INEI, Perú"
                if numero == 16
                else "Agua dentro de la vivienda · INEI, 2025"
            ),
            21,
        )
        for j, rotulo in enumerate(ficha["table"]["headers"][1:]):
            d.dot(207 + j * 233, 65, 7, colores[j])
            d.text(292 + j * 233, 72, rotulo, 17, colores[j])
        for i, fila in enumerate(filas if numero == 16 else filas[:1]):
            for j, valor in enumerate(fila[1:]):
                y = 85 + i * 77 + j * 34
                if j == 0:
                    d.text(137, y + 39, fila[0], 20, tinta, True, 194)
                d.box(252, y, 311, 29, claros[j], 3)
                d.box(252, y, 3.11 * _numero(valor), 29, colores[j], 3)
                d.text(623, y + 23, valor, 21, colores[j])
        if numero == 18:
            d.lines(
                360,
                199,
                "El dato identifica la conexión. ¿Qué faltaría medir para hablar de calidad y continuidad?",
                580,
                72,
                20,
                tinta,
                True,
                3,
            )


def _numero(cifra):
    return float(cifra.replace("%", "").replace(",", "."))


def _fechas(d, numero):
    if numero == 17:
        d.text(360, 51, "Copal Sacha · Escenario respecto de la lluvia anual", 21)
        d.text(360, 88, "Banda del mapa, periodo 2030–2065", 18, gris)
        d.box(134, 122, 452, 24, claros[1], 4)
        d.line(134, 134, 586, 134, verde, 5)
        for x, valor in ((134, "−5 %"), (360, "0 %"), (586, "+5 %")):
            d.dot(x, 134, 9, azul)
            d.text(x, 177, valor, 21, tinta)
        d.text(360, 222, "El intervalo no fija el inicio de las lluvias", 18, pardo)
    else:
        d.text(360, 53, "Estantes después de retirar duplicados", 21)
        for i in range(2):
            for j in range(12):
                d.box(78 + j * 48, 82 + i * 52, 40, 38, azul if 12 * i + j < 20 else claros[1], 5)
                d.text(98 + j * 48, 109 + i * 52, "5", 18, blanco if 12 * i + j < 20 else verde)
        d.text(360, 208, "100 libros nuevos   +   20 espacios sobrantes", 21, tinta)
        d.text(360, 235, "Supuesto de dos estantes completamente libres", 17, gris)


def lectura10(clave):
    numero = int(clave)
    ficha = _fichas()[numero]
    esquema = ficha["diagram"]
    partes = esquema["items"]
    d = SVG((numero - 1) % 5)
    d.box(16, 12, 688, 238, blanco, 17)
    if numero in (7, 17):
        _fechas(d, numero)
    elif numero in (10, 13, 14, 15, 16, 18, 21, 35):
        _evidencia(d, numero, ficha)
    elif numero in (1, 3, 5, 8, 9, 11, 12, 23, 24, 25, 26, 39, 41, 43, 48) or numero > 48:
        _doble(d, partes, numero)
    elif 25 <= numero <= 48 and numero not in (27, 28, 31, 36, 40, 42, 45):
        _hojas(d, partes, ficha["sections"][0]["title"])
    elif numero in (2, 4, 6, 20, 27, 28, 31, 36, 40, 42, 45):
        _sucesion(d, partes)
    else:
        _ficha(d, partes)
    d.cap(esquema["title"])
    return d.out()
