"""Apoyos para la lectura comparada de tercero de secundaria."""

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
    ruta = Ruta(__file__).resolve().parents[1] / "content/peru/series/g09col.json"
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
    if numero in (1, 5, 14, 20, 23, 27, 28, 33, 39, 43, 44, 45, 46, 47, 48):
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


def _lectura_cifras(d, n, ficha):
    filas = ficha["table"]["rows"]
    if n == 7:
        for i, (anio, valor, grupo) in enumerate(filas):
            y = 28 + i * 48
            color = azul if i == 0 else verde
            d.text(77, y + 25, anio, 20, color)
            d.box(120, y, 300, 32, claros[0 if i == 0 else 1], 4)
            d.box(120, y, 300 * float(valor.replace(" ", "").replace(",", ".")) / 40000, 32, color, 4)
            d.text(477, y + 24, valor, 19, tinta)
            d.text(613, y + 24, grupo, 19, color)
        d.text(360, 238, "INEI · Cantidades expresadas en miles de personas", 18, gris)
    elif n == 8:
        for i, (grupo, mujeres, hombres) in enumerate(filas):
            for j, (valor, nombre) in enumerate(zip([mujeres, hombres], ["Mujeres", "Hombres"])):
                y = 25 + i * 104 + j * 41
                d.text(270, y + 25, nombre, 18, colores[j], True, 80, "end")
                d.box(282, y, 305, 32, claros[j], 5)
                d.box(282, y, 305 * float(valor.split()[0].replace(",", ".")) / 22, 32, colores[j], 4)
                d.text(640, y + 25, valor, 19, colores[j])
            d.lines(108, 63 + i * 104, grupo, 143, 65, 21, tinta, True, 2)
        d.text(360, 237, "Tasas de analfabetismo en 2025 · INEI", 19, gris)
    elif n == 16:
        d.text(360, 53, "Montaje escolar de 60 segundos", 24)
        x = 60
        for i, (rotulo, cantidad) in enumerate(filas):
            longitud = 10 * int(cantidad)
            d.box(x, 87, longitud, 64, colores[i], 1)
            d.text(x + longitud / 2, 126, cantidad, 23, blanco, True, longitud - 4)
            if i < 2:
                d.line(x + longitud, 80, x + longitud, 158, blanco, 2)
            x += longitud
        for i, p in enumerate(ficha["diagram"]["items"]):
            d.lines(148 + i * 218, 199, p["label"], 193, 60, 20, colores[i], True, 2)
        d.text(360, 236, "La longitud representa la duración de cada tramo", 17, gris)


def _participacion(d):
    d.text(360, 49, "Del formulario al registro válido", 23)
    d.box(58, 71, 604, 49, azul, 7)
    d.text(360, 103, "156 envíos recibidos", 23, blanco)
    d.box(58, 137, 604 * 43 / 156, 50, violeta, 5)
    d.box(58 + 604 * 43 / 156, 137, 604 * 113 / 156, 50, verde, 5)
    d.text(140, 170, "12 + 31", 23, blanco)
    d.text(443, 170, "113 válidos", 23, blanco)
    d.text(360, 224, "43 sin enlace o con dirección equivocada", 19, gris)


def _leyenda(d, partes):
    for i, p in enumerate(partes):
        centro = 148 + 212 * i
        color = ("#33823f", "#cf3627", "#ba6000")[i]
        d.dot(centro, 89, 46, color)
        d.text(centro, 101, p["label"], 34, blanco)
        d.text(centro, 174, p["detail"], 22, tinta, True, 189)
    d.text(360, 226, "Los números identifican lenguas en la leyenda del mapa", 18, gris)


def lectura9(clave):
    n = int(clave)
    ficha = _fichas()[n]
    esquema = ficha["diagram"]
    partes = esquema["items"]
    d = SVG((n - 1) % 5)
    d.box(16, 12, 688, 238, blanco, 17)
    titulos = {
        19: "Sixto Seguil · Escenas del valle del Mantaro",
        22: "CASA · La Imprenta y Editorial Minerva",
        25: "Ricardo Palma · Aceituna, una",
        26: "Abraham Valdelomar · La ciudad sentimental",
        29: "Abraham Valdelomar · El caballero Carmelo",
        30: "Abraham Valdelomar · La tragedia en una redoma",
        31: "Manuel González Prada · ¿Adónde vas tan hermosa?",
        32: "Mariano Melgar · A la soledad",
        34: "César Vallejo · Trilce XVIII",
        35: "Manuel Ascencio Segura · A las muchachas",
        36: "Mariano Melgar · La ballena y el lobo",
        37: "Manuel González Prada · Discurso en el Politeama",
        38: "Manuel González Prada · Conferencia en el Ateneo de Lima",
        40: "José Carlos Mariátegui · La unidad de la América indo-española",
        41: "Siete ensayos · La Advertencia",
        42: "Clorinda Matto · Cuatro conferencias sobre América del Sur",
    }
    if n in (7, 8, 16):
        _lectura_cifras(d, n, ficha)
    elif n == 13:
        _participacion(d)
    elif n == 21:
        _leyenda(d, partes)
    elif n in titulos:
        _hojas(d, partes, titulos[n])
    elif n in (1, 5, 12, 14, 15, 20, 23, 24, 27, 28, 33, 39, 43, 44, 45, 46, 47, 48):
        _doble(d, partes, n)
    elif n in (2, 3, 4, 6, 10, 18):
        _sucesion(d, partes)
    else:
        _ficha(d, partes)
    d.cap(esquema["title"])
    return d.out()
