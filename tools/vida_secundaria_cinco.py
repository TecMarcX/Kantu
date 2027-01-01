"""Diagramas de seres vivos y sostenibilidad para 5.º de secundaria."""

import json
import re
from functools import lru_cache as recordar
from pathlib import Path as Ruta

from figures import SVG, gray as gris, ink as tinta, white as blanco

acentos = ("#185791", "#0b6d56", "#67439f")
fondos = ("#e9f3ff", "#e7f5ed", "#f3eefb")
procesos = {1, 3, 6, 11, 12, 13, 16, 21, 22, 23, 24}


@recordar(1)
def _diagramas():
    ruta = Ruta(__file__).resolve().parents[1] / "content" / "peru" / "series"
    fichas = json.loads((ruta / "g11ctv.json").read_text(encoding="utf-8"))
    return {ficha["id"][-2:]: ficha["diagram"] for ficha in fichas}


def _renglones(lienzo, partes):
    for pos, parte in enumerate(partes):
        y = 84 + 78 * pos
        color, fondo = acentos[pos], fondos[pos]
        lienzo.box(32, y, 656, 65, fondo, 12)
        lienzo.box(32, y + 5, 5, 55, color, 2)
        lienzo.lines(141, y + 34, parte["label"], 181, 48, 22, color, True, 2)
        lienzo.line(245, y + 13, 245, y + 52, color, 1)
        lienzo.lines(463, y + 34, parte["detail"], 412, 48, 21, tinta, False, 2)


def _proceso(lienzo, partes):
    for pos, parte in enumerate(partes):
        x = 32 + 229 * pos
        color, fondo = acentos[pos], fondos[pos]
        lienzo.box(x, 88, 198, 212, fondo, 15)
        lienzo.box(x + 18, 110, 23, 5, color, 2)
        etiqueta = parte["label"]
        if " " in etiqueta:
            lienzo.lines(x + 99, 147, etiqueta, 167, 58, 23, color, True, 2)
        else:
            lienzo.text(x + 99, 154, etiqueta, 23, color, True, 167)
        lienzo.line(x + 20, 178, x + 178, 178, color, 1.5)
        lienzo.lines(x + 99, 235, parte["detail"], 164, 93, 21, tinta, False, 4)
        if pos < 2:
            lienzo.path(f"M{x + 205} 187 l12 9 -12 9", l=gris, lw=2.5)


def _altura(lienzo, partes):
    # La escala baja a cero para comparar alturas y diferencias de pendientes.
    datos = [tuple(map(int, re.findall(r"\d+", p["detail"]))) for p in partes[:2]]
    eje_y = 256
    escala = 5
    for cm in (0, 10, 20, 30):
        y = eje_y - cm * escala
        lienzo.text(72, y + 5, cm, 16, gris)
        lienzo.line(95, y, 589, y, "#d2dfe7", 1)
    lienzo.text(71, 83, "cm", 16, gris)
    for pos, (x, rotulo) in enumerate(zip((217, 457), ("Ambiente 1", "Ambiente 2"))):
        lienzo.text(x, 285, rotulo, 20, tinta)
        for grupo, valor in enumerate(datos[pos]):
            y = eje_y - valor * escala
            if pos:
                anterior = eje_y - datos[0][grupo] * escala
                lienzo.line(217, anterior, x, y, acentos[grupo], 4)
            lienzo.dot(x, y, 6, acentos[grupo])
            desplazamiento = -34 if pos == 0 else 34
            desplazamiento_y = 11 if valor < datos[pos][1 - grupo] else -5
            lienzo.text(
                x + desplazamiento, y + desplazamiento_y, valor, 17, acentos[grupo]
            )
    for i, rotulo in enumerate(("Grupo A", "Grupo B")):
        lienzo.dot(598, 116 + i * 36, 5, acentos[i])
        lienzo.text(645, 122 + i * 36, rotulo, 17, acentos[i])


def _condicional(lienzo, partes):
    inicial = partes[0]["detail"].split(" · ")
    for pos, nombre in enumerate(inicial):
        x = 77 + 146 * pos
        pertenece = nombre != "aa"
        color = acentos[1] if nombre in ("Aa", "aA") else acentos[0]
        fondo = fondos[1] if nombre in ("Aa", "aA") else fondos[0]
        if not pertenece:
            color, fondo = "#9a412e", "#faece6"
        lienzo.box(x, 110, 118, 120, fondo, 11)
        lienzo.text(x + 59, 160, nombre, 30, color)
        lienzo.text(x + 59, 205, "compatible" if pertenece else "se excluye", 16, color)
    lienzo.box(103, 254, 514, 51, "#e7f5ed", 10)
    lienzo.text(360, 285, partes[2]["detail"], 22, acentos[1], True, 472)


def _dias(lienzo, partes):
    inicios_y_fines = [
        tuple(map(int, re.findall(r"\d+", p["detail"]))) for p in partes[:2]
    ]
    minimo = min(inicio for inicio, _ in inicios_y_fines)
    maximo = max(fin for _, fin in inicios_y_fines)
    ancho = 45
    inicio_x = 176
    for dia in range(minimo, maximo + 1):
        x = inicio_x + (dia - minimo) * ancho
        lienzo.text(x + 20, 120, dia, 17, gris)
        comun = all(inicio <= dia <= fin for inicio, fin in inicios_y_fines)
        if comun:
            lienzo.box(x - 2, 131, ancho, 139, fondos[2], 2)
        for grupo, (inicio, fin) in enumerate(inicios_y_fines):
            color = acentos[grupo] if inicio <= dia <= fin else "#e5ecf1"
            lienzo.box(x, 148 + 69 * grupo, ancho - 5, 43, color, 5)
    for grupo in range(2):
        lienzo.text(
            95, 176 + 69 * grupo, partes[grupo]["label"], 20, acentos[grupo], True, 107
        )
    lienzo.text(360, 299, partes[2]["detail"], 20, acentos[2])


def _oxigeno(lienzo, partes):
    lienzo.text(504, 91, "Oxígeno disuelto (mg/L)", 18, gris)
    for pos, parte in enumerate(partes):
        rotulo, valor = parte["detail"].rsplit(" · ", 1)
        cantidad = int(valor.split()[0])
        y = 116 + 64 * pos
        lienzo.text(59, y + 26, parte["label"], 22, acentos[pos])
        lienzo.text(181, y + 26, rotulo, 17, tinta, True, 189)
        lienzo.box(308, y, 310, 41, fondos[pos], 7)
        lienzo.box(308, y, 31 * cantidad, 41, acentos[pos], 7)
        lienzo.text(646, y + 27, cantidad, 20, acentos[pos])
    lienzo.text(308, 313, "0", 15, gris)
    lienzo.text(618, 313, "10", 15, gris)
    lienzo.line(308, 293, 618, 293, "#ccd9df", 1)


especiales = {4: _altura, 7: _condicional, 15: _dias, 19: _oxigeno}


def vida_cinco(clave):
    datos = _diagramas()[clave]
    lienzo = SVG(1)
    lienzo.box(16, 16, 688, 312, blanco, 19, "#c4d6d0", 1)
    lienzo.lines(360, 50, datos["title"], 630, 48, 28, tinta, True, 2)
    numero = int(clave)
    dibujo = especiales.get(numero, _proceso if numero in procesos else _renglones)
    dibujo(lienzo, datos["items"])
    return lienzo.out()
