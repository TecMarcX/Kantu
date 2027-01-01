"""Diagramas para evaluar proyectos de Educación para el Trabajo en quinto."""

import json
from functools import lru_cache as recordar
from pathlib import Path as Ruta

from figures import SVG, gray as gris, ink as tinta, white as blanco

acentos = ("#1a568f", "#0b6c56", "#67458e")
fondos = ("#e8f1fc", "#e5f5ed", "#f1eafa")
alerta = "#9a4631"


@recordar(1)
def _diagramas():
    carpeta = Ruta(__file__).resolve().parents[1] / "content" / "peru" / "series"
    fichas = json.loads((carpeta / "g11ete.json").read_text(encoding="utf-8"))
    return {ficha["id"][-2:]: ficha["diagram"] for ficha in fichas}


def _resumen(lienzo, partes):
    for i, parte in enumerate(partes):
        y = 83 + 78 * i
        color = acentos[i]
        lienzo.box(33, y, 654, 65, fondos[i], 11)
        lienzo.box(33, y + 5, 5, 55, color, 2)
        lienzo.lines(145, y + 34, parte["label"], 193, 46, 22, color, True, 2)
        lienzo.line(253, y + 11, 253, y + 54, color, 1)
        lienzo.lines(467, y + 34, parte["detail"], 393, 47, 21, tinta, False, 2)


def _avance(lienzo, _):
    base_x = 223
    for i, (rotulo, n) in enumerate(
        (("Entregas", 96), ("Usos", 72), ("Resultados", 60))
    ):
        y = 99 + 63 * i
        lienzo.text(128, y + 24, rotulo, 21, acentos[i])
        lienzo.box(base_x, y, 386, 39, fondos[i], 6)
        lienzo.box(base_x, y, 386 * n / 120, 39, acentos[i], 6)
        lienzo.text(650, y + 25, n, 20, acentos[i])
    lienzo.text(416, 307, "Base común del gráfico: 120 invitaciones", 18, gris)


def _rango(lienzo, _):
    lienzo.text(360, 99, "Porcentaje posible en todo el grupo", 19, tinta)
    x0, tramo, y = 99, 522, 164
    x_60, x_75, x_80 = (x0 + tramo * p for p in (0.60, 0.75, 0.80))
    lienzo.box(x0, y, tramo, 26, "#e8eff2", 12)
    lienzo.box(x_60, y, x_80 - x_60, 26, acentos[0], 6)
    lienzo.line(x_75, 130, x_75, 201, alerta, 3)
    lienzo.text(x_75, 119, "Meta: 75 %", 17, alerta)
    for x, rotulo in (
        (x0, "0 %"),
        (x_60, "60 %"),
        (x_80, "80 %"),
        (x0 + tramo, "100 %"),
    ):
        lienzo.text(x, 223, rotulo, 17, gris)
    lienzo.box(91, 255, 538, 51, fondos[2], 9)
    lienzo.text(
        360,
        286,
        "Los 12 casos pendientes pueden cambiar el resultado",
        19,
        acentos[2],
        True,
        506,
    )


def _cruce(lienzo, rotulos, filas, celdas, pie):
    for i, titulo in enumerate(rotulos):
        lienzo.lines(340 + i * 192, 106, titulo, 166, 49, 20, acentos[i], True, 2)
    for i, nombre in enumerate(filas):
        y = 133 + 69 * i
        lienzo.lines(146, y + 29, nombre, 165, 50, 21, tinta, True, 2)
        for j, cantidad in enumerate(celdas[i]):
            x = 251 + j * 192
            lienzo.box(x, y, 178, 56, fondos[j], 10)
            lienzo.text(x + 89, y + 36, cantidad, 27, acentos[j])
    lienzo.text(360, 293, pie, 18, gris, True, 608)


def _prueba_alerta(lienzo, _):
    _cruce(
        lienzo,
        ("Falla verificada", "Sin falla"),
        ("Con alerta", "Sin alerta"),
        ((4, 1), (4, 31)),
        "Detección: 4 de 8 · Confirmación de las alertas: 4 de 5",
    )


def _valoracion(lienzo, _):
    _cruce(
        lienzo,
        ("Vuelven a usarlo", "No vuelven"),
        ("Satisfechas", "Otras valoraciones"),
        ((20, 16), (6, 8)),
        "Satisfacción: 36 de 50 · Retorno: 26 de 50",
    )


def _mejoras(lienzo, _):
    _cruce(
        lienzo,
        ("Sin recordatorio", "Con recordatorio"),
        ("Sin rótulo nuevo", "Con rótulo nuevo"),
        (("20 / 40", "26 / 40"), ("24 / 40", "32 / 40")),
        "Cada cifra registra pedidos completados en su grupo",
    )


def _semanas(lienzo, _):
    x0 = 164
    y0 = 256
    escala = 6.3
    meta = y0 - 15 * escala
    for tasa in (75, 80, 85, 90, 95, 100):
        y = y0 - (tasa - 75) * escala
        color = alerta if tasa == 90 else gris
        lienzo.text(101, y + 5, f"{tasa} %", 16, color)
        if tasa == 90:
            lienzo.elem(
                "line",
                x1=134,
                y1=y,
                x2=621,
                y2=y,
                stroke=color,
                stroke_width=2,
                stroke_dasharray="6 5",
            )
        else:
            lienzo.line(134, y, 621, y, "#d9e4e8", 1)
    lienzo.text(628, meta + 5, "meta", 17, alerta)
    anterior = None
    for i, valor in enumerate((97.5, 87.5, 85, 95)):
        x = x0 + 142 * i
        y = y0 - (valor - 75) * escala
        if anterior:
            lienzo.line(*anterior, x, y, acentos[0], 3)
        color = alerta if valor < 90 else acentos[0]
        lienzo.dot(x, y, 6, color, blanco, 2)
        etiqueta = f"{valor:g}".replace(".", ",") + " %"
        lienzo.text(x, y - 11 if valor >= 90 else y + 22, etiqueta, 17, color)
        lienzo.text(x, 283, f"Semana {i+1}", 18, tinta)
        anterior = (x, y)
    lienzo.text(
        360, 312, "Dos semanas seguidas debajo de 90 % activan la revisión", 17, alerta
    )


especiales = {
    1: _avance,
    2: _rango,
    4: _prueba_alerta,
    9: _valoracion,
    12: _mejoras,
    15: _semanas,
}


def evaluacion_cinco(clave):
    diagrama = _diagramas()[clave]
    lienzo = SVG(1)
    lienzo.box(16, 16, 688, 312, blanco, 20, "#bfd5cd", 1)
    lienzo.lines(360, 49, diagrama["title"], 628, 45, 27, tinta, True, 2)
    especiales.get(int(clave), _resumen)(lienzo, diagrama["items"])
    return lienzo.out()
